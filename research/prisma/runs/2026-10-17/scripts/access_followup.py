from pathlib import Path
import json,urllib.request,urllib.parse,urllib.error,concurrent.futures,datetime,hashlib
from lxml import etree,html
from pypdf import PdfReader
import io
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--run',required=True)
parser.add_argument('--workdir',required=True)
args=parser.parse_args()
BASE=Path(args.workdir).resolve();OUT=Path(args.run).resolve();CACHE=BASE/'supplementary-cache'
rows=json.loads((OUT/'supplementary-source-checks.json').read_text())
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'ThesisResearch/1.0'}),timeout=12) as r:return r.read(15000000),r.url
def one(r):
 if r['retrieval_status'].startswith('retrieved_fulltext'):return r
 doi=r['preferred_report_doi']
 if not doi:return r
 u='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urllib.parse.urlencode({'query':'DOI:"'+doi+'"','format':'json','resultType':'core','pageSize':20})
 attempt={'url':u,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  raw,_=get(u);j=json.loads(raw);(CACHE/(r['alias']+'-epmc.json')).write_bytes(raw);attempt['sha256']=hashlib.sha256(raw).hexdigest()
  candidates=[x for x in j.get('resultList',{}).get('result',[]) if x.get('doi','').lower()==doi]
  for x in candidates:
   if not x.get('pmcid'):continue
   url='https://www.ebi.ac.uk/europepmc/webservices/rest/'+x['pmcid']+'/fullTextXML'
   rr,final=get(url);tree=etree.fromstring(rr);body=tree.find('.//body');text=' '.join(body.itertext()) if body is not None else ''
   if len(text)>1000:
    (CACHE/(r['alias']+'.xml')).write_bytes(rr);(CACHE/(r['alias']+'.txt')).write_text(text)
    r.update(retrieval_status='retrieved_fulltext_xml',text_file=r['alias']+'.txt',source_format='xml',sha256=hashlib.sha256(rr).hexdigest(),text_characters=len(text),accessed_url=final,verified_doi=doi,verified_title=x.get('title',''))
    attempt['fulltext_url']=url;break
 except Exception as e:attempt['error']=type(e).__name__+': '+str(e)[:160]
 r['attempts'].append(attempt);return r
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:rows=list(pool.map(one,rows))
(OUT/'supplementary-source-checks.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False))
print('Supplementary recovered',sum(r['retrieval_status'].startswith('retrieved_fulltext') for r in rows),'/',len(rows),flush=True)

core=json.loads((OUT/'records.json').read_text());priorities=['42875467','42857748','42784988','42761240','42759594','42709992','42691437','42393985','42369494','42217263','42101844','41758155']
direct=[]
for pmid in priorities:
 r=dict(next(x for x in core if x['pmid']==pmid));r['personal_reading']='not inferred';r['route']='PubMed Q1 direct result; not supplementary identification';r['retrieval_status']='not_confirmed_fulltext'
 if (BASE/'source-cache'/(pmid+'.xml')).exists():
  r.update(retrieval_status='retrieved_fulltext_xml',text_file='source-cache/'+pmid+'.txt')
 else:
  cache=BASE/'source-cache'/(pmid+'.html')
  if cache.exists():
   try:
    tree=html.fromstring(cache.read_bytes());urls=tree.xpath('//meta[@name="citation_pdf_url"]/@content')
    for url in urls[:1]:
     raw,final=get(url)
     if not raw.startswith(b'%PDF'):continue
     pdf=PdfReader(io.BytesIO(raw));text='\n'.join(p.extract_text() or '' for p in pdf.pages)
     if len(text)>1000:
      (BASE/'source-cache'/(pmid+'.pdf')).write_bytes(raw);(BASE/'source-cache'/(pmid+'.txt')).write_text(text)
      r.update(retrieval_status='retrieved_fulltext_pdf',text_file='source-cache/'+pmid+'.txt',accessed_url=final,sha256=hashlib.sha256(raw).hexdigest(),pdf_pages=len(pdf.pages))
   except Exception as e:r['access_followup_error']=type(e).__name__+': '+str(e)[:160]
 direct.append(r)
(OUT/'direct-priority-source-checks.json').write_text(json.dumps(direct,indent=2,ensure_ascii=False))
print('Direct priority source checks',[(r['pmid'],r['retrieval_status']) for r in direct],flush=True)
