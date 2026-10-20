from pathlib import Path
import datetime,gzip,hashlib,json,urllib.parse,urllib.request,xml.etree.ElementTree as ET
p=Path(__file__).parent
r=json.loads((p/'query-results.json').read_text())
ids=sorted(set(r['FOCUSED_G']['ids'])|set(r['REFERENCE_IDENTITY_LOOKUP']['ids']),key=int)
url='https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?'+urllib.parse.urlencode({'db':'pubmed','id':','.join(ids),'retmode':'xml'})
with urllib.request.urlopen(url,timeout=45) as response:raw=response.read()
(p/'raw/metadata.xml.gz').write_bytes(gzip.compress(raw,mtime=0))
root=ET.fromstring(raw)
records=[]
for node in root:
 if node.tag == 'PubmedArticle':
  citation=node.find('MedlineCitation');article=citation.find('Article');identifier_path='PubmedData/ArticleIdList/ArticleId'
 elif node.tag == 'PubmedBookArticle':
  citation=node.find('BookDocument');article=citation;identifier_path='BookDocument/ArticleIdList/ArticleId'
 else:
  raise ValueError('Unexpected metadata element: '+node.tag)
 records.append({'pmid':citation.findtext('PMID'),'title':' '.join((article.find('ArticleTitle') if article.find('ArticleTitle') is not None else article.find('Book/BookTitle')).itertext()),'abstract':'\n'.join(''.join(x.itertext()) for x in article.findall('Abstract/AbstractText')),'dois':[x.text for x in node.findall(identifier_path) if x.get('IdType')=='doi'],'publication_types':[''.join(x.itertext()) for x in article.findall('PublicationTypeList/PublicationType')]})
assert {x['pmid'] for x in records}==set(ids),(len(records),len(ids))
(p/'metadata.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
(p/'metadata-request.json').write_text(json.dumps({'url':url,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'sha256_uncompressed':hashlib.sha256(raw).hexdigest(),'records':len(records),'role':'FOCUSED_G plus reference identity lookup; not all records are discovery-query hits'},indent=2)+'\n')
print('Metadata recovered for',len(records),'records; includes reference-only control lookups.')
