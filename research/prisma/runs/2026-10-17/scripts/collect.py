from pathlib import Path
import urllib.request, urllib.parse, json, re, time, hashlib, datetime
import xml.etree.ElementTree as ET

import argparse
parser=argparse.ArgumentParser(description='Collect a new complete PubMed Q1 metadata snapshot; do not overwrite a historical run.')
parser.add_argument('--run',required=True)
parser.add_argument('--guide',required=True)
parser.add_argument('--cutoff',required=True,help='YYYY/MM/DD publication cutoff')
args=parser.parse_args()
OUT=Path(args.run).resolve()
if (OUT/'protocol.json').exists(): raise SystemExit('Use a new output directory to preserve prior evidence.')
RAW = OUT / 'raw'
RAW.mkdir(parents=True, exist_ok=True)
guide=Path(args.guide).read_text()
q0 = re.search(r'#### Exact executed Q0\n\n```text\n(.*?)\n```', guide, re.S).group(1).replace('2026/10/10', args.cutoff)
q1 = re.search(r'#### Exact executed Q1\n\n```text\n(.*?)\n```', guide, re.S).group(1).replace('2026/10/10', args.cutoff)
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()
protocol = {
 'protocol_version':'0.4-new-execution', 'frozen_at_utc':now(),
 'operator':'OpenAI Codex assistant; no student reading or verification inferred',
 'scope':'Structured qualitative technical review; direct PubMed core with explicitly separate supplementary original-source candidates. Not an exhaustive multi-database systematic review.',
 'core_source':'PubMed E-utilities; complete Q1 IDs and metadata export requested',
 'other_sources':'Scopus/IEEE not declared executed; access feasibility recorded separately. Existing bibliography candidates are a supplementary route, not Q1 discoveries without a match.',
 'q0':q0, 'q1':q1, 'publication_bounds':['2018-01-01',args.cutoff],
 'q0_role':'Exploratory count only, never a screening denominator',
 'q1_role':'Core identification set for this assistant-executed pass',
 'screening':'Conservative reproducible automated triage followed by explicit assistant source assessment. All machine decisions retain evidence, rule, uncertainty and human verification status. Missing task/method keywords alone never imply exclusion.',
 'fulltext':'Try PMC/Europe PMC XML, original publisher/author HTML and original PDF. Missing full text remains retrieval pending or not retrieved, not exclusion. Full-text eligibility requires actual source inspection; existing notes alone do not establish it.',
 'eligibility':'C1-C6 and E1-E6 as in active guide. Assess empirically evaluated patient-record QA, summarisation, evidence retrieval or reconciliation. Reviews/background and prediction-only/extraction-only work distinguished; ambiguous abstracts retained.',
 'supplementary':'All 66 existing P/S reference notes logged as a bounded candidate register, regardless of discovery tool. Original provenance retained; no Elicit payloads, counts or decisions imported.',
 'human_status':'All execution and screening by assistant; student reading and approval unrecorded. Counts describe tool/assistant actions only.',
 'stop_rule':'No numeric inclusion target. Complete metadata triage for all exported records. Record every unresolved full-text/eligibility action honestly; never relabel unfinished work as completed.'
}
(OUT/'protocol.json').write_text(json.dumps(protocol,indent=2,ensure_ascii=False))
requests=json.loads((OUT/'requests.json').read_text()) if (OUT/'requests.json').exists() else []
def fetch(url, name, pause=.38):
    path=RAW/name
    if path.exists(): return path.read_bytes()
    for attempt in range(4):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'ThesisResearch/1.0 (public literature metadata; no patient data)'})
            with urllib.request.urlopen(req,timeout=45) as resp:
                data=resp.read(); status=resp.status; ctype=resp.headers.get('Content-Type','')
            path.write_bytes(data)
            requests.append({'utc':now(),'url':url,'path':str(path.relative_to(OUT)),'http_status':status,'content_type':ctype,'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
            (OUT/'requests.json').write_text(json.dumps(requests,indent=2))
            time.sleep(pause); return data
        except Exception as e:
            if attempt==3: raise
            print('Retry',name,str(e),flush=True); time.sleep(2**attempt)

def api(endpoint, **kw):
    return 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/'+endpoint+'?'+urllib.parse.urlencode(kw)

counts={}
for label,q in [('q0',q0),('q1',q1)]:
    raw=fetch(api('esearch.fcgi',db='pubmed',term=q,retmode='json',retmax=9999 if label=='q1' else 0),label+'-esearch.json')
    data=json.loads(raw)['esearchresult']; counts[label]=int(data['count'])
    if label=='q1': ids=data['idlist']; assert len(ids)==counts[label], (len(ids),counts[label])
    print(label,'matches',counts[label],flush=True)
(OUT/'counts.json').write_text(json.dumps(counts,indent=2))

records=[]
def txt(el):return ''.join(el.itertext()).strip() if el is not None else ''
for start in range(0,len(ids),200):
    raw=fetch(api('efetch.fcgi',db='pubmed',id=','.join(ids[start:start+200]),retmode='xml'),f'q1-efetch-{start:05d}.xml')
    tree=ET.fromstring(raw)
    for art in tree.findall('PubmedArticle'):
        med=art.find('MedlineCitation'); article=med.find('Article')
        aid={x.get('IdType'):txt(x) for x in art.findall('./PubmedData/ArticleIdList/ArticleId')}
        records.append({'record_id':'PUBMED-'+txt(med.find('PMID')),'pmid':txt(med.find('PMID')),
         'doi':aid.get('doi','').lower().strip(),'pmcid':aid.get('pmc',''),
         'title':txt(article.find('ArticleTitle')),
         'abstract':'\n'.join((x.get('Label','')+': ' if x.get('Label') else '')+txt(x) for x in article.findall('./Abstract/AbstractText')),
         'publication_types':[txt(x) for x in article.findall('./PublicationTypeList/PublicationType')],
         'languages':[txt(x) for x in article.findall('Language')],
         'journal':txt(article.find('./Journal/Title')),
         'publication_date':txt(article.find('./Journal/JournalIssue/PubDate')),
         'source':'PubMed Q1 direct run '+now()[:10],'metadata_raw':f'raw/q1-efetch-{start:05d}.xml',
         'url':'https://pubmed.ncbi.nlm.nih.gov/'+txt(med.find('PMID'))+'/'})
    for art in tree.findall('PubmedBookArticle'):
        doc=art.find('BookDocument'); aid={x.get('IdType'):txt(x) for x in doc.findall('./ArticleIdList/ArticleId')}
        pmid=txt(doc.find('PMID'))
        records.append({'record_id':'PUBMED-'+pmid,'pmid':pmid,'doi':aid.get('doi','').lower().strip(),
         'pmcid':aid.get('pmc',''),'title':txt(doc.find('ArticleTitle')) or txt(doc.find('./Book/BookTitle')),
         'abstract':'\n'.join(txt(x) for x in doc.findall('./Abstract/AbstractText')),
         'publication_types':['Book/chapter'],'languages':[txt(x) for x in doc.findall('Language')],
         'journal':txt(doc.find('./Book/BookTitle')),'publication_date':txt(doc.find('./Book/PubDate')),
         'source':'PubMed Q1 direct run '+now()[:10],'metadata_raw':f'raw/q1-efetch-{start:05d}.xml',
         'url':'https://pubmed.ncbi.nlm.nih.gov/'+pmid+'/'})
    print('metadata',len(records),'/',len(ids),flush=True)
assert len(records)==len(ids) and len({r['pmid'] for r in records})==len(ids)
(OUT/'records.json').write_text(json.dumps(records,indent=2,ensure_ascii=False))
print('COMPLETE',counts,'records',len(records),flush=True)
