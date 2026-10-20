from pathlib import Path
import datetime,json,time,urllib.parse,urllib.request,hashlib
p=Path(__file__).parent
protocol=json.loads((p/'protocol.json').read_text())
(p/'raw').mkdir(exist_ok=True)
summary={}
for name,query in protocol['queries'].items():
 target=p/'raw'/f'{name}.json'
 if target.exists():
  raw=target.read_bytes(); url=json.loads((p/'requests.json').read_text())[name]['url']
 else:
  url='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?'+urllib.parse.urlencode({'db':'pubmed','term':query,'retmode':'json','retmax':10000,'sort':'pub date'})
  for attempt in range(3):
   try:
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'ThesisSearchPilot/1.0'}),timeout=45) as response: raw=response.read()
    break
   except Exception:
    if attempt==2:raise
    time.sleep(2)
  target.write_bytes(raw)
  requests=json.loads((p/'requests.json').read_text()) if (p/'requests.json').exists() else {}
  requests[name]={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'url':url,'sha256':hashlib.sha256(raw).hexdigest()}
  (p/'requests.json').write_text(json.dumps(requests,indent=2)+'\n')
 result=json.loads(raw)['esearchresult']
 count=int(result['count']);ids=result['idlist']
 assert len(ids)==count,(name,'incomplete ID export',count,len(ids))
 summary[name]={'count':count,'ids':ids,'warnings':result.get('warninglist',{}),'querytranslation':result.get('querytranslation','')}
 (p/'query-results.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
 print(name,count,'unrecognised phrases=',len(result.get('warninglist',{}).get('quotedphrasesnotfound',[])),flush=True)
 time.sleep(0.4)
