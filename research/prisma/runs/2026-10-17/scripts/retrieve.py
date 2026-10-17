from pathlib import Path
import json,csv,urllib.request,urllib.error,xml.etree.ElementTree as ET,hashlib,datetime,time,concurrent.futures
import argparse
parser=argparse.ArgumentParser()
parser.add_argument('--run',required=True)
parser.add_argument('--workdir',required=True)
args=parser.parse_args()
BASE=Path(args.workdir).resolve()
OUT=Path(args.run).resolve()
CACHE=BASE/'source-cache';CACHE.mkdir(parents=True,exist_ok=True)
records=json.loads((OUT/'records.json').read_text())
keep={r['pmid'] for r in json.loads((OUT/'triage.json').read_text()) if r['decision']=='retain_or_uncertain'}
targets=[r for r in records if r['pmid'] in keep]
rows=[]
def one(r):
    key=r['pmid']; meta=CACHE/(key+'.retrieval.json')
    if meta.exists():return json.loads(meta.read_text())
    url=('https://www.ebi.ac.uk/europepmc/webservices/rest/'+r['pmcid']+'/fullTextXML') if r['pmcid'] else ('https://doi.org/'+r['doi'] if r['doi'] else '')
    row={k:r[k] for k in ['record_id','pmid','doi','pmcid','title']}
    row.update({'attempt_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'requested_url':url,'final_url':'','http_status':'','retrieval_status':'not_retrieved_via_selected_routes','source_format':'','sha256':'','cache_file':'','body_characters':0,'limitation':'No institutional access used; failure is not a content exclusion'})
    if not url:row['limitation']='No PMC identifier or DOI in exported metadata; original-source follow-up required'
    else:
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'ThesisResearch/1.0 (public original-source access)'})
            with urllib.request.urlopen(req,timeout=14) as resp:
                raw=resp.read(12000000);row['http_status']=resp.status;row['final_url']=resp.url;ctype=resp.headers.get('Content-Type','')
            row['sha256']=hashlib.sha256(raw).hexdigest()
            if r['pmcid']:
                tree=ET.fromstring(raw); body=tree.find('.//body')
                text=' '.join(body.itertext()) if body is not None else ''
                if len(text)>1000:
                    row.update(retrieval_status='retrieved_fulltext_xml',source_format='JATS XML',body_characters=len(text),limitation='Full text retrieved, not yet critically appraised; no student reading inferred')
                    target=CACHE/(key+'.xml');target.write_bytes(raw);(CACHE/(key+'.txt')).write_text(text)
                else:
                    target=CACHE/(key+'.response');target.write_bytes(raw);row['limitation']='Response did not contain a usable article body'
            else:
                target=CACHE/(key+'.html');target.write_bytes(raw)
                row['source_format']=ctype;row['retrieval_status']='publisher_response_needs_fulltext_check'
                row['limitation']='DOI destination retrieved; landing/abstract/paywall is not assumed full text'
            row['cache_file']=target.name
        except urllib.error.HTTPError as e:row.update(http_status=e.code,limitation='Selected public route returned HTTP '+str(e.code)+'; not a full-text exclusion')
        except Exception as e:row['limitation']=type(e).__name__+': '+str(e)[:180]
    meta.write_text(json.dumps(row,indent=2,ensure_ascii=False));return row
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
    for row in pool.map(one,targets):
        rows.append(row)
        if len(rows)%50==0:print('Retrieval',len(rows),'/',len(targets),'full XML',sum(x['retrieval_status']=='retrieved_fulltext_xml' for x in rows),flush=True)
(OUT/'retrieval.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False))
with (OUT/'retrieval.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
print('COMPLETE',len(rows), {k:sum(r['retrieval_status']==k for r in rows) for k in set(r['retrieval_status'] for r in rows)},flush=True)
