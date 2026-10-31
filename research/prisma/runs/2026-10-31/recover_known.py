from pathlib import Path
import json,re,urllib.parse,xml.etree.ElementTree as ET
from acquire import get
p=Path(__file__).parent; repo=Path('/Users/tomasoliveira21/Desktop/Tese/clinical-ai-agent');known=json.loads((p/'known-references.json').read_text());queries=[];rows=[]
for x in known:
 doi=x.get('preferred_report_doi') or x.get('verified_doi') or x.get('doi_candidate'); title=x.get('verified_title',''); note=''
 if x.get('note_path') and (repo/x['note_path']).exists():note=(repo/x['note_path']).read_text()
 if not title:
  m=re.search(r'\*([^*]{15,})\*',note)
  title=m[1] if m else x.get('note_heading','')
 x['display_title']=title;x['note_excerpt']=note[:3500]
 pmid=x.get('core_pmid') or (re.search(r'pubmed\.ncbi\.nlm\.nih\.gov/(\d+)',x.get('original_url','')) or ['',''])[1]
 q='DOI:"'+doi+'"' if doi else 'TITLE:"'+title.replace('"','')+'"'
 if pmid:q='('+q+' OR EXT_ID:'+pmid+')'
 queries.append({'alias':x['alias'],'query':q,'lookup_only':True,'doi':doi or '', 'pmid':pmid or '', 'title':title})
(p/'known-enriched.json').write_text(json.dumps(known,ensure_ascii=False,indent=2)+'\n')
(p/'known-lookup-queries.json').write_text(json.dumps(queries,ensure_ascii=False,indent=2)+'\n')
for i in range(0,len(queries),12):
 group=queries[i:i+12];q=' OR '.join('('+x['query']+')' for x in group)
 j=json.loads(get('known-lookup',str(i),'https://www.ebi.ac.uk/europepmc/webservices/rest/search',{'query':q,'format':'json','resultType':'core','pageSize':1000}));print('lookup',i,j['hitCount'],flush=True)
 assert j['hitCount']<=1000
 rows+=j['resultList']['result']
(p/'known-lookup-records.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
ids=[]
for x in known:
 text=x.get('original_url','')+' '+x.get('preferred_report_doi','')
 for aid in re.findall(r'(?:arxiv[./](?:abs/|pdf/|html/)?)(\d{4}\.\d{4,5})',text,re.I):
  if aid not in ids:ids.append(aid)
if ids:
 raw=get('known-arxiv','ids','https://export.arxiv.org/api/query',{'id_list':','.join(ids),'max_results':100});(p/'known-arxiv-ids.json').write_text(json.dumps(ids)+'\n')
print('known lookup COMPLETE',len(queries),'entries',len(rows),'arxiv IDs',len(ids),flush=True)
