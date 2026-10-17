from pathlib import Path
import json,re,urllib.request,urllib.error,urllib.parse,hashlib,datetime,concurrent.futures,csv,io
from lxml import html,etree
from pypdf import PdfReader
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--run',required=True)
parser.add_argument('--workdir',required=True)
args=parser.parse_args()
BASE=Path(args.workdir).resolve();OUT=Path(args.run).resolve();CACHE=BASE/'supplementary-cache';CACHE.mkdir(parents=True,exist_ok=True)
rows=json.loads((OUT/'supplementary-candidates.json').read_text());core=json.loads((OUT/'records.json').read_text());bydoi={r['doi']:r for r in core if r['doi']}
for alias,doi,title,url in [
 ('INV004-SAFE','10.1371/journal.pdig.0001174','A medically grounded LLM agent-based tool to detect patient safety events in medical records.','https://journals.plos.org/digitalhealth/article?id=10.1371/journal.pdig.0001174'),
 ('INV004-MIRA','10.1038/s41586-026-10675-5','Towards autonomous medical artificial intelligence agents.','https://www.nature.com/articles/s41586-026-10675-5'),
 ('INV004-PAUSE','10.64898/2026.07.10.26357759','PAUSE-Agents: A Clinician-in-the-Loop Multi-Agent AI Pipeline for ICU-to-Ward Handoff Briefs.','https://www.medrxiv.org/content/10.64898/2026.07.10.26357759v1.full'),
 ('INV004-JOURNEYS','10.1038/s41591-026-04695-x','Computable longitudinal patient journeys from structured and unstructured EHR data.','https://www.nature.com/articles/s41591-026-04695-x'),
 ('INV004-TEMPORAL','10.48550/arXiv.2605.15168','Text Knows What, Tables Know When: Clinical Timeline Reconstruction via Retrieval-Augmented Multimodal Alignment.','https://arxiv.org/html/2605.15168v1')]:
 r=bydoi.get(doi.lower());rows.append(dict(alias=alias,note_path='research/investigations/004-approved-scope-and-comparative-synthesis.md',note_heading=title,doi_candidate=doi,original_url=url,core_pmid=r['pmid'] if r else '',dedup_status='exact_DOI_overlap_with_core' if r else 'supplementary_identity_pending',origin='Existing source-linked comparator matrix, Investigation 004',human_reading='not inferred'))

def request(url):
 req=urllib.request.Request(url,headers={'User-Agent':'ThesisResearch/1.0 (original publication verification)'})
 with urllib.request.urlopen(req,timeout=12) as resp:return resp.read(15000000),resp.url,resp.headers.get('Content-Type','')

def one(r):
 dest=CACHE/(r['alias']+'.json')
 if dest.exists():return json.loads(dest.read_text())
 r=dict(r);r['attempts']=[];r['retrieval_status']='not_retrieved';r['verified_doi']='';r['verified_title']='';r['text_file']='';r['source_format']='';r['sha256']=''
 # Prefer the original ACL article identity over a DOI belonging to a linked dataset.
 acl=re.search(r'aclanthology.org/([^/\s]+)/',r['original_url'])
 if acl:r['doi_candidate']='10.18653/v1/'+acl.group(1)
 candidate=bydoi.get(r['doi_candidate'].lower())
 if candidate:r['core_pmid']=candidate['pmid'];r['dedup_status']='exact_DOI_overlap_with_core'
 pmc=(candidate['pmcid'] if candidate else '')
 if not pmc:
  m=re.search(r'PMC\d+',r['original_url']);pmc=m.group() if m else ''
 urls=[]
 if pmc:urls.append(('xml','https://www.ebi.ac.uk/europepmc/webservices/rest/'+pmc+'/fullTextXML'))
 urls.append(('html',r['original_url']))
 if acl:urls.append(('pdf',r['original_url'].rstrip('/')+'.pdf'))
 for kind,url in urls:
  if not url:continue
  attempt={'url':url,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
  try:
   raw,final,ctype=request(url);attempt.update(http_status=200,final_url=final,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
   ext='pdf' if raw.startswith(b'%PDF') else kind
   target=CACHE/(r['alias']+'.'+ext);target.write_bytes(raw)
   text=''
   if ext=='xml':
    tree=etree.fromstring(raw);body=tree.find('.//body');text=' '.join(body.itertext()) if body is not None else ''
    title=tree.find('.//article-title');r['verified_title']=''.join(title.itertext()) if title is not None else ''
    doi=tree.find('.//article-id[@pub-id-type="doi"]');r['verified_doi']=doi.text if doi is not None else ''
    if len(text)>1000:r['retrieval_status']='retrieved_fulltext_xml'
   elif ext=='pdf':
    pdf=PdfReader(io.BytesIO(raw));text='\n'.join(p.extract_text() or '' for p in pdf.pages);r['pdf_pages']=len(pdf.pages)
    if len(text)>1000:r['retrieval_status']='retrieved_fulltext_pdf'
   else:
    tree=html.fromstring(raw)
    for el in tree.xpath('//script|//style|//nav|//header|//footer'):el.drop_tree()
    for name,field in [('citation_doi','verified_doi'),('citation_title','verified_title')]:
     vals=tree.xpath('//meta[@name="'+name+'"]/@content')
     if vals:r[field]=vals[0]
    text=' '.join(tree.text_content().split())
    r['retrieval_status']='publisher_response_needs_fulltext_check'
    pdfurls=tree.xpath('//meta[@name="citation_pdf_url"]/@content')
    if pdfurls and not any(k=='pdf' and u==pdfurls[0] for k,u in urls):urls.append(('pdf',urllib.parse.urljoin(final,pdfurls[0])))
   if text:
    tf=CACHE/(r['alias']+'.txt');tf.write_text(text);r['text_file']=tf.name;r['text_characters']=len(text)
    r['source_format']=ext;r['sha256']=attempt['sha256'];r['accessed_url']=final
   r['attempts'].append(attempt)
   if r['retrieval_status'].startswith('retrieved_fulltext'):break
  except urllib.error.HTTPError as e:attempt.update(http_status=e.code,error='HTTP '+str(e.code));r['attempts'].append(attempt)
  except Exception as e:attempt['error']=type(e).__name__+': '+str(e)[:160];r['attempts'].append(attempt)
 r['preferred_report_doi']=(r.get('verified_doi') or r['doi_candidate']).lower().removeprefix('https://doi.org/'); r['human_verification']='pending';r['personal_reading']='not inferred';dest.write_text(json.dumps(r,indent=2,ensure_ascii=False));return r

out=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
 for r in pool.map(one,rows):
  out.append(r);print(r['alias'],r['retrieval_status'],r.get('text_characters',0),flush=True)
(OUT/'supplementary-source-checks.json').write_text(json.dumps(out,indent=2,ensure_ascii=False))
print('COMPLETE supplementary',len(out),flush=True)
