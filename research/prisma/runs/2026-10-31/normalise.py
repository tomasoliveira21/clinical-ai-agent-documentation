from pathlib import Path
import json,re,unicodedata,collections,html
p=Path(__file__).parent
sources=['pubmed','europepmc','arxiv']
def doi(s):return re.sub(r'^https?://(?:dx\.)?doi.org/','',s or '',flags=re.I).lower().strip().rstrip(' .')
def title(s):return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',html.unescape(s or '')).encode('ascii','ignore').decode().lower())
def aid(s):
 m=re.search(r'(\d{4}\.\d{4,5})(?:v\d+)?',s or '');return m[1] if m else ''
raw=[]
for s in sources:
 for r in json.loads((p/(s+'-records.json')).read_text()):
  r['doi']=doi(r.get('doi'));r['abstract']=re.sub('<[^>]+>',' ',r.get('abstract',''));r['abstract']=html.unescape(r['abstract']);r['arxiv_id']=aid(r.get('arxiv_id','') or (r['doi'] if 'arxiv' in r['doi'] else ''))
  if s=='arxiv':r['journal_doi']=r['doi'] if r['doi'] and 'arxiv' not in r['doi'] else '';r['doi']='10.48550/arxiv.'+r['arxiv_id']
  r['alias']='';raw.append(r)
lookup=json.loads((p/'known-lookup-records.json').read_text()) if (p/'known-lookup-records.json').exists() else []
for m in lookup:
 if not m.get('pmid') and m.get('source')=='MED':m['pmid']=m['id']
for x in json.loads((p/'known-enriched.json').read_text()):
 d=doi(x.get('preferred_report_doi') or x.get('verified_doi') or x.get('doi_candidate'));pmid=x.get('core_pmid') or '';match=next((y for y in lookup if (d and doi(y.get('doi'))==d) or (pmid and y.get('pmid')==pmid)),{})
 ar=x.get('lookup_arxiv',{})
 raw.append({'source':'repository','source_id':x['alias'],'alias':x['alias'],'pmid':pmid or match.get('pmid',''),'doi':d,'pmcid':match.get('pmcid',''),'arxiv_id':aid(d) if 'arxiv' in d else '', 'title':match.get('title') or ar.get('title') or x['display_title'],'abstract':re.sub('<[^>]+>',' ',match.get('abstractText','') or ar.get('abstract','')),'year':match.get('pubYear') or ar.get('year',''),'date':match.get('firstPublicationDate') or ar.get('date',''),'types':match.get('pubTypeList',{}).get('pubType',[]),'language':[match.get('language','')],'authors':[a.get('fullName','') for a in match.get('authorList',{}).get('author',[])],'venue':match.get('journalInfo',{}).get('journal',{}).get('title',''),'url':x.get('original_url',''),'note_path':x.get('note_path',''),'note_excerpt':x.get('note_excerpt',''),'prior_retrieval_status':x.get('retrieval_status',''),'prior_verified_title':x.get('verified_title','')})
parent=list(range(len(raw)))
def find(i):
 while parent[i]!=i:parent[i]=parent[parent[i]];i=parent[i]
 return i
def join(i,j):
 a,b=find(i),find(j)
 if a!=b:parent[b]=a
keys={};cross=[]
for i,r in enumerate(raw):
 kk=[]
 for k in ['doi','pmid','arxiv_id']:
  if r.get(k):kk.append((k,r[k]))
 # Exact-title matching only with same nonempty year; no title merging of explicitly different DOIs.
 t=title(r['title']);y=str(r.get('year',''))
 if len(t)>25 and y:kk.append(('title_year',t+'|'+y))
 for k in kk:
  if k in keys:
   j=keys[k]
   if k[0]=='title_year' and r.get('doi') and raw[j].get('doi') and r['doi']!=raw[j]['doi']:continue
   join(i,j);cross.append({'left':i,'right':j,'key_type':k[0],'key':k[1]})
  else:keys[k]=i
groups=collections.defaultdict(list)
for i,r in enumerate(raw):groups[find(i)].append((i,r))
records=[];mapping=[]
for idx,grp in enumerate(groups.values(),1):
 rid=f'R{idx:04d}';rs=[r for _,r in grp]; base=dict(max(rs,key=lambda r:(len(r.get('abstract','')),bool(r.get('pmid')))))
 for field in ['doi','pmid','pmcid','arxiv_id','year','date','venue','url']:
  if not base.get(field):base[field]=next((r[field] for r in rs if r.get(field)),'')
 base['record_id']=rid;base['sources']=sorted(set(r['source'] for r in rs));base['aliases']=sorted(set(r['alias'] for r in rs if r['alias']));base['types']=sorted(set(t for r in rs for t in r.get('types',[])));base['language']=sorted(set(t for r in rs for t in r.get('language',[]) if t));base['source_entries']=[{'source':r['source'],'id':r['source_id'],'raw_index':i} for i,r in grp];base['note_paths']=[r['note_path'] for r in rs if r.get('note_path')];base['note_excerpt']='\n'.join(r.get('note_excerpt','') for r in rs if r.get('note_excerpt'))
 records.append(base)
 for i,r in grp:mapping.append({'record_id':rid,'raw_index':i,'source':r['source'],'source_id':r['source_id'],'alias':r['alias'],'doi':r.get('doi',''),'pmid':r.get('pmid','')})
(p/'source-entries.json').write_text(json.dumps(raw,ensure_ascii=False,indent=2)+'\n');(p/'records.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n');(p/'dedup-crosswalk.json').write_text(json.dumps(mapping,ensure_ascii=False,indent=2)+'\n');(p/'dedup-matches.json').write_text(json.dumps(cross,ensure_ascii=False,indent=2)+'\n')
print('source entries',len(raw),'unique',len(records),'duplicates',len(raw)-len(records),'known aliases',sum(len(r['aliases']) for r in records),'known reports',sum(bool(r['aliases']) for r in records));print('sources',collections.Counter(r['source'] for r in raw))
