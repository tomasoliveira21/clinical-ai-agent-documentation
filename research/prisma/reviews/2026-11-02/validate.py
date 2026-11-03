from pathlib import Path
import json,csv,hashlib,zipfile,re,urllib.parse,xml.etree.ElementTree as ET
p=Path(__file__).resolve().parent
base=p.parents[1]/'runs/2026-10-31'
if not base.exists():base=Path('/Users/tomasoliveira21/Desktop/Tese/clinical-ai-agent/research/prisma/runs/2026-10-31')
read=lambda f:json.loads((p/f).read_text())
q=read('referencias.json');c=read('counts.json');old=json.loads((base/'revisao-150.json').read_text());known=json.loads((base/'known-references.json').read_text());added={r['record_id'] for r in q if r['selection_origin']=='promoted_from_existing_retained_annex'}
assert len(q)==c['working_references'] and 150<len(q)<200 and len(q)%10!=0
assert len({r['record_id'] for r in q})==len(q)
assert {r['record_id'] for r in old}<={r['record_id'] for r in q}
assert {a for r in q for a in r['aliases']}=={r['alias'] for r in known}
assert {f'P{i:02}' for i in range(1,65)}|{'S01','S02'} <= {a for r in q for a in r['aliases']}
assert len(added)==c['promoted_from_retained_annex']==42
assert all(r['selection_reason'] and r['abstract'] for r in q if r['record_id'] in added)
assert all(r['title'] and r['url'] and r['year'] and r['authors'] for r in q)
assert all(not r['human_decision'] and not r['human_exclusion_reason'] and not r['fulltext_human_status'] for r in q)
assert len({r['doi'].lower() for r in q if r.get('doi')})==sum(bool(r.get('doi')) for r in q)
for file,n in [('referencias-revisao.csv',len(q)),('outros-retidos.csv',c['retained_outside_worklist']),('extracao-e-avaliacao.csv',len(q)),('alteracoes-de-selecao.csv',len(added)+2)]:
 with (p/file).open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
 assert len(rows)==n,(file,len(rows),n)
assert c['retained_in_current_worklist']+c['retained_outside_worklist']==c['source_retained_for_eligibility']==322
assert c['source_assisted_exclusion_proposals']+c['source_background_only']+c['source_retained_for_eligibility']==c['source_deduplicated_reports']==1711
assert c['source_identified_entries']-146==1711
assert not c['new_database_search_executed'] and not c['fulltext_eligibility_complete'] and c['final_included_studies'] is None
requests=[json.loads(s) for s in (base/'requests.jsonl').read_text().splitlines()]
queries=[urllib.parse.parse_qs(urllib.parse.urlparse(r['url']).query)['query'][0] for r in requests if r['source']=='known-lookup']
assert all(any(r['query'] in x for x in queries) for r in json.loads((base/'known-lookup-queries.json').read_text()))
assert (p/'referencias.ris').read_text().count('TY  - ')==len(q)
assert len(re.findall(r'^@misc\{',(p/'referencias.bib').read_text(),re.M))==len(q)
ns={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
with zipfile.ZipFile(p/'outputs/review-2026-11-02/referencias-revisao.xlsx') as z:
 root=ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
 for cell,val in [('B4',len(q)),('F4',84),('I4',0)]:assert int(root.find(f".//s:c[@r='{cell}']/s:v",ns).text)==val
 pane=root.find('s:sheetViews/s:sheetView/s:pane',ns);assert pane.get('xSplit')=='2' and pane.get('ySplit')=='7'
 assert len(root.findall('s:dataValidations/s:dataValidation',ns))==3
 assert not root.findall(".//s:c[@t='e']",ns)
# Check relative documentation links against the staged tree or the existing repository.
for doc in list(p.glob('*.md'))+list((p.parents[2]/'state-of-art').glob('*.md')):
 for target in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
  target=target.strip('<>')
  if target.startswith(('http:','https:','#','/')):continue
  target=target.split('#')[0]
  expected=doc.parent/target
  if not expected.exists():
   prefix=str(p.parents[2]);repo=Path('/Users/tomasoliveira21/Desktop/Tese/clinical-ai-agent/research');expected=Path(str(expected.resolve()).replace(str(Path(prefix).resolve()),str(repo)))
  assert expected.exists(),(doc.name,target,str(expected))
if (p/'manifest.json').exists():
 for r in read('manifest.json')['files']:
  assert hashlib.sha256((p/r['file']).read_bytes()).hexdigest()==r['sha256'],r['file']
print(f'PASS: {len(q)} references; all 84 known and 66 P/S preserved; {len(added)} reasoned additions; 163 other retained records explicit.')
print('PASS: inherited search counts and 84 executed lookup queries; no invented human eligibility/full-text decisions; CSV/RIS/BibTeX and Excel counters, dropdowns and frozen panes verified.')
print('PASS: local documentation links and available manifest checksums.')

assert all(r['assistant_decision'] != 'PROPOSE_EXCLUDE' for r in q)
assert c['current_preserved_references']==len(q)==192
with (p/'exclusoes-propostas-fora-da-lista.csv').open(encoding='utf-8-sig',newline='') as f:
 current_ex=list(csv.DictReader(f))
assert len(current_ex)==1356 and not ({r['record_id'] for r in q}&{r['record_id'] for r in current_ex})
assert 192+len(current_ex)+c['current_pending_outside_preserved_list']==1711
print('PASS: all 192 references preserved; current exclusion register contains only 1356 other reports; 163 remain pending.')
