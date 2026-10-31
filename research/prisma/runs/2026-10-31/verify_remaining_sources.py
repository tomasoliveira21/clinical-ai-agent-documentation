import json,re
from acquire import get,p
from html.parser import HTMLParser
class Meta(HTMLParser):
 def __init__(self):super().__init__();self.values={}
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='meta' and a.get('name','').startswith('citation_'):self.values.setdefault(a['name'],[]).append(a.get('content',''))
urls={'R1659':'https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html','R1663':'https://proceedings.iclr.cc/paper_files/paper/2024/hash/25f7be9694d7b32d5cc670927b8091e1-Abstract-Conference.html','R1665':'https://aclanthology.org/2022.lrec-1.117/','R1672':'https://proceedings.mlr.press/v252/choi24a.html'}
f=p/'citation-enrichment.json';data=json.loads(f.read_text())
for rid,url in urls.items():
 try:
  raw=get('citation-primary',rid,url,{});m=Meta();m.feed(raw.decode());v=m.values
  print(rid,str(v)[:800],flush=True)
  if v.get('citation_title') and v.get('citation_author'):
   data[rid]={'title':v['citation_title'],'authors':v['citation_author'],'year':v.get('citation_publication_date',v.get('citation_date',['']))[0][:4],'accepted_for_metadata':True,'source':'Official publication page citation meta tags; title and original source URL checked','source_url':url,'doi':v.get('citation_doi',[''])[0]}
 except Exception as e:print(rid,str(e),flush=True)
f.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
