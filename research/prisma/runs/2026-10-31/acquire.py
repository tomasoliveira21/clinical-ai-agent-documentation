from pathlib import Path
import json,urllib.request,urllib.parse,datetime,hashlib,gzip,time,xml.etree.ElementTree as ET,concurrent.futures,traceback,threading
p=Path(__file__).parent
pr=json.loads((p/'protocol.json').read_text()); lock=threading.Lock()
def get(source,tag,base,params):
 url=base+'?'+urllib.parse.urlencode(params); f=p/'raw'/f'{source}-{tag}.gz'
 if f.exists(): return gzip.decompress(f.read_bytes())
 for n in range(4):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'ThesisEvidenceReview/1.0'}),timeout=75) as r: raw=r.read();status=r.status
   f.write_bytes(gzip.compress(raw,mtime=0))
   log={'source':source,'tag':tag,'url':url,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'http_status':status,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'file':str(f.relative_to(p))}
   with lock:
    with (p/'requests.jsonl').open('a') as out:out.write(json.dumps(log)+'\n')
   return raw
  except Exception as e:
   with lock:
    with (p/'errors.jsonl').open('a') as out:out.write(json.dumps({'source':source,'tag':tag,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'attempt':n+1,'error':str(e),'url':url})+'\n')
   if n==3: raise
   time.sleep(2*(n+1))
def save(s,rows,count):
 assert len(rows)==count,(s,len(rows),count)
 (p/f'{s}-records.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n'); print(s,'COMPLETE',count,flush=True)
def pubmed():
 s='pubmed';q=pr['sources']['PubMed']['query'];base='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'
 j=json.loads(get(s,'search',base+'esearch.fcgi',{'db':'pubmed','term':q,'retmode':'json','retmax':9999}))['esearchresult'];ids=j['idlist']; count=int(j['count']);print(s,'COUNT',count,flush=True);assert count<10000
 rows=[]
 for offset in range(0,len(ids),150):
  time.sleep(.4);root=ET.fromstring(get(s,'fetch-'+str(offset),base+'efetch.fcgi',{'db':'pubmed','id':','.join(ids[offset:offset+150]),'retmode':'xml'}))
  for node in root:
   c=node.find('MedlineCitation')
   if c is None:
    c=node.find('BookDocument');a=c; title=c.findtext('ArticleTitle') or c.findtext('Book/BookTitle') or ''; yr=c.findtext('Book/PubDate/Year') or ''; ids2={v.attrib['IdType']:v.text for v in node.findall('BookDocument/ArticleIdList/ArticleId')}; rows.append({'source':s,'source_id':c.findtext('PMID'),'pmid':c.findtext('PMID'),'doi':ids2.get('doi',''),'title':title,'abstract':'\n'.join(''.join(z.itertext()) for z in c.findall('Abstract/AbstractText')),'year':yr,'types':['Book'],'language':[],'authors':[],'url':'https://pubmed.ncbi.nlm.nih.gov/'+c.findtext('PMID')+'/'}); continue
   a=c.find('Article');ids2={v.attrib['IdType']:v.text for v in node.findall('PubmedData/ArticleIdList/ArticleId')};pd=a.find('Journal/JournalIssue/PubDate');yr=pd.findtext('Year') or (pd.findtext('MedlineDate') or '')[:4]
   rows.append({'source':s,'source_id':c.findtext('PMID'),'pmid':c.findtext('PMID'),'doi':ids2.get('doi',''),'pmcid':ids2.get('pmc',''),'title':''.join(a.find('ArticleTitle').itertext()),'abstract':'\n'.join(''.join(z.itertext()) for z in a.findall('Abstract/AbstractText')),'year':yr,'date':yr,'language':[x.text for x in a.findall('Language')],'types':[''.join(x.itertext()) for x in a.findall('PublicationTypeList/PublicationType')],'authors':[' '.join(filter(None,[x.findtext('ForeName'),x.findtext('LastName'),x.findtext('CollectiveName')])) for x in a.findall('AuthorList/Author')],'venue':a.findtext('Journal/Title'),'url':'https://pubmed.ncbi.nlm.nih.gov/'+c.findtext('PMID')+'/','related_ids':ids2})
 save(s,rows,count)
def europepmc():
 s='europepmc';cur='*';rows=[];i=0
 while True:
  j=json.loads(get(s,str(i),'https://www.ebi.ac.uk/europepmc/webservices/rest/search',{'query':pr['sources']['EuropePMC']['query'],'format':'json','resultType':'core','pageSize':1000,'cursorMark':cur}));count=j['hitCount'];print(s,'COUNT',count,'page',i,flush=True)
  for x in j['resultList']['result']:
   rows.append({'source':s,'source_id':x['source']+':'+x['id'],'pmid':x.get('pmid') or (x['id'] if x['source']=='MED' else ''),'doi':x.get('doi',''),'pmcid':x.get('pmcid',''),'title':x.get('title',''),'abstract':x.get('abstractText',''),'year':x.get('pubYear',''),'date':x.get('firstPublicationDate',''),'language':[x.get('language','')],'types':x.get('pubTypeList',{}).get('pubType',[]),'authors':[y.get('fullName','') for y in x.get('authorList',{}).get('author',[])],'venue':x.get('journalInfo',{}).get('journal',{}).get('title',''),'url':'https://europepmc.org/article/'+x['source']+'/'+x['id'],'fulltext_urls':x.get('fullTextUrlList',{}),'first_index_date':x.get('firstIndexDate','')})
  if len(rows)>=count: break
  assert j.get('nextCursorMark') and j['nextCursorMark']!=cur
  cur=j['nextCursorMark'];i+=1
 save(s,rows,count)
def abstract(inv):
 if not inv:return ''
 d={pos:w for w,positions in inv.items() for pos in positions};return ' '.join(d[k] for k in sorted(d))
def openalex():
 s='openalex';cur='*';rows=[];i=0
 while True:
  j=json.loads(get(s,str(i),'https://api.openalex.org/works',{'search':pr['sources']['OpenAlex']['query'],'filter':pr['sources']['OpenAlex']['filter'],'per-page':200,'cursor':cur}));count=j['meta']['count']; print(s,'COUNT',count,'page',i,flush=True)
  for x in j['results']:
   loc=x.get('primary_location') or {};src=loc.get('source') or {}
   rows.append({'source':s,'source_id':x['id'],'pmid':(x.get('ids',{}).get('pmid') or '').rstrip('/').split('/')[-1],'doi':x.get('doi') or '', 'pmcid':(x.get('ids',{}).get('pmcid') or '').rstrip('/').split('/')[-1],'title':x.get('title',''),'abstract':abstract(x.get('abstract_inverted_index')),'year':str(x.get('publication_year','')),'date':x.get('publication_date',''),'language':[x.get('language') or ''],'types':[x.get('type','')],'authors':[z.get('author',{}).get('display_name','') for z in x.get('authorships',[])],'venue':src.get('display_name',''),'url':loc.get('landing_page_url') or x.get('doi') or x['id'],'locations':x.get('locations',[]),'is_retracted':x.get('is_retracted',False),'related_ids':x.get('ids',{})})
  if len(rows)>=count:break
  assert j['meta'].get('next_cursor') and j['meta']['next_cursor']!=cur
  cur=j['meta']['next_cursor'];i+=1;time.sleep(.5)
 save(s,rows,count)
def arxiv():
 s='arxiv';rows=[];i=0;ns={'a':'http://www.w3.org/2005/Atom','o':'http://a9.com/-/spec/opensearch/1.1/','x':'http://arxiv.org/schemas/atom'}
 while True:
  root=ET.fromstring(get(s,str(i),'https://export.arxiv.org/api/query',{'search_query':pr['sources']['arXiv']['query'],'start':i,'max_results':500,'sortBy':'submittedDate','sortOrder':'ascending'})); count=int(root.findtext('o:totalResults',namespaces=ns));print(s,'COUNT',count,'start',i,flush=True)
  for x in root.findall('a:entry',ns):
   ident=x.findtext('a:id',namespaces=ns); aid=ident.split('/abs/')[-1]
   rows.append({'source':s,'source_id':aid,'arxiv_id':aid,'pmid':'','doi':x.findtext('x:doi','',ns),'title':' '.join(x.findtext('a:title','',ns).split()),'abstract':x.findtext('a:summary','',ns).strip(),'year':x.findtext('a:published','',ns)[:4],'date':x.findtext('a:published','',ns)[:10],'language':[],'types':['preprint'],'authors':[z.findtext('a:name',namespaces=ns) for z in x.findall('a:author',ns)],'venue':x.findtext('x:journal_ref','arXiv',ns),'url':ident,'links':[z.attrib for z in x.findall('a:link',ns)]})
  if len(rows)>=count:break
  assert root.findall('a:entry',ns);i=len(rows);time.sleep(3.1)
 save(s,rows,count)
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
  fut={ex.submit(f):f.__name__ for f in [pubmed,europepmc,arxiv]}
  for f in concurrent.futures.as_completed(fut):
   try:f.result()
   except Exception:print('FAILED',fut[f],traceback.format_exc(),flush=True)
