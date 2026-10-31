from pathlib import Path
import json,re,concurrent.futures,difflib,datetime
from acquire import get
p=Path(__file__).parent;rows=json.loads((p/'screened-final.json').read_text());needed=[r for r in rows if r['aliases'] and (not r.get('authors') or not r.get('year')) and r.get('doi') and 'arxiv' not in r['doi']]
result={}
def work(r):
 try:
  raw=get('citation-crossref',r['record_id'],'https://api.crossref.org/works/'+r['doi'],{})
  j=json.loads(raw)['message'];n=lambda s:re.sub('[^a-z0-9]','',s.lower());ratio=difflib.SequenceMatcher(None,n(r['title']),n(' '.join(j.get('title',[])))).ratio()
  return r['record_id'],{'doi':j.get('DOI',''),'title':j.get('title',[]),'authors':[' '.join(filter(None,[a.get('given'),a.get('family'),a.get('name')])) for a in j.get('author',[])],'year':str((j.get('published',{}).get('date-parts') or [['']])[0][0]),'title_similarity':ratio,'accepted_for_metadata':j.get('DOI','').lower()==r['doi'].lower() and ratio>.85}
 except Exception as e:return r['record_id'],{'error':str(e)}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
 for ident,data in ex.map(work,needed):result[ident]=data;print(ident,'OK' if data.get('accepted_for_metadata') else str(data)[:130],flush=True)
(p/'citation-enrichment.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print('DONE',len(result),flush=True)
