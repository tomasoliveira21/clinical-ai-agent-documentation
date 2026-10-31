from pathlib import Path
import collections, csv, gzip, hashlib, json, re, zipfile
import xml.etree.ElementTree as ET

p = Path(__file__).resolve().parent
read = lambda f: json.loads((p / f).read_text())
c = read('counts.json')
records = read('screened-final.json')
queue = read('revisao-150.json')
raw = read('source-entries.json')
known = read('known-references.json')
crosswalk = read('dedup-crosswalk.json')
expected_sources = {'pubmed': 225, 'europepmc': 1389, 'arxiv': 159, 'repository': 84}
assert collections.Counter(r['source'] for r in raw) == expected_sources
for source, count in list(expected_sources.items())[:3]:
    exported = read(source + '-records.json')
    assert len(exported) == count
    assert len({r['source_id'] for r in exported}) == count

assert len(raw) == c['identified_entries_total'] == 1857
assert len(records) == c['unique_reports_screened'] == 1711
assert len(raw) - len(records) == c['duplicate_entries_removed'] == 146
assert len({r['record_id'] for r in records}) == len(records)
assert len(crosswalk) == len(raw)
assert {r['raw_index'] for r in crosswalk} == set(range(len(raw)))
assert {r['record_id'] for r in crosswalk} == {r['record_id'] for r in records}

assert len(queue) == len({r['record_id'] for r in queue}) == 150
aliases = {a for r in queue for a in r['aliases']}
assert aliases == {r['alias'] for r in known}
assert len(aliases) == 84
assert {f'P{i:02}' for i in range(1, 65)} | {'S01', 'S02'} <= aliases
assert sum(not r['aliases'] for r in queue) == 66
assert all(r['title'] and r.get('year') and r.get('authors') and r['url'] for r in queue)
assert all(r['abstract'] for r in queue if not r['aliases'])
assert all(r['assistant_decision'].startswith('RETAIN') for r in queue if not r['aliases'])
assert all(not r['human_decision'] and not r['human_exclusion_reason'] for r in records)

ex = [r for r in records if r['assistant_decision'] == 'PROPOSE_EXCLUDE']
bg = [r for r in records if r['assistant_decision'] == 'BACKGROUND_PRESERVED']
ret = [r for r in records if r['assistant_decision'].startswith('RETAIN')]
assert len(ex) == c['assistant_exclusion_proposals']
assert len(bg) == c['background_only_preserved']
assert len(ret) == c['retained_for_eligibility']
assert len(ex) + len(bg) + len(ret) == len(records)
assert dict(collections.Counter(r['criterion'] for r in ex)) == c['assistant_exclusion_reasons']
assert all(r['criterion'] in {'E1', 'E3', 'E4', 'E5'} for r in ex)
assert c['priority_retained'] + c['retained_outside_priority'] == len(ret)
assert sum(r['worklist'] == 'retained_overflow' for r in records) == c['retained_outside_priority']
assert c['final_included_studies'] is None and c['fulltext_eligibility_exclusions'] is None

for filename, expected in [('revisao-150.csv', 150), ('outros-retidos.csv', c['retained_outside_priority']), ('exclusoes-propostas.csv', len(ex)), ('registo-completo.csv', len(records)), ('cobertura-referencias-existentes.csv', 84), ('avaliacao-qualidade-150.csv', 150)]:
    with (p / filename).open(encoding='utf-8-sig', newline='') as f:
        data = list(csv.DictReader(f))
    assert len(data) == expected, (filename, len(data), expected)
    if filename == 'cobertura-referencias-existentes.csv':
        assert {r['alias'] for r in data} == aliases
        assert all(r['directed_query_executed'] == 'True' and r['in_priority_150'] == 'True' for r in data)
assert len(read('known-lookup-queries.json')) == 84
assert (p / 'referencias-150.ris').read_text().count('TY  - ') == 150
assert len(re.findall(r'^@misc\{', (p / 'referencias-150.bib').read_text(), re.M)) == 150

requests = [json.loads(s) for s in (p / 'requests.jsonl').read_text().splitlines()]
for r in requests:
    payload = gzip.decompress((p / r['file']).read_bytes())
    assert hashlib.sha256(payload).hexdigest() == r['sha256'], r['file']
    assert len(payload) == r['bytes']

ns = {'s': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
xlsx = p / 'outputs/prisma-2026-10-31/revisao-literatura-150.xlsx'
with zipfile.ZipFile(xlsx) as z:
    for n, count in [(1, 150), (2, c['retained_outside_priority']), (3, len(ex) - c['priority_proposed_exclusions_preserved'])]:
        root = ET.fromstring(z.read(f'xl/worksheets/sheet{n}.xml'))
        assert int(root.find(".//s:c[@r='B4']/s:v", ns).text) == count
        assert int(root.find(".//s:c[@r='H4']/s:v", ns).text) == 0
        pane = root.find('s:sheetViews/s:sheetView/s:pane', ns)
        assert pane.get('xSplit') == '2' and pane.get('ySplit') == '7'
        assert len(root.findall('s:dataValidations/s:dataValidation', ns)) == 3
        assert not root.findall(".//s:c[@t='e']", ns)
    main = ET.fromstring(z.read('xl/worksheets/sheet1.xml'))
    assert int(main.find(".//s:c[@r='E4']/s:v", ns).text) == 84

for filename in ['README.md', 'metodos-pesquisa.md', 'criterios-e-avaliacao.md']:
    for target in re.findall(r'\]\(([^)]+)\)', (p / filename).read_text()):
        if not target.startswith(('http:', 'https:', '#')):
            assert (p / target.split('#')[0]).exists(), (filename, target)

manifest = p / 'manifest.json'
if manifest.exists():
    for r in read('manifest.json')['files']:
        f = p / r['file']
        assert f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest() == r['sha256'], r['file']

print(f'PASS: three complete exports, {len(raw)} entries, {len(records)} reports, 146 duplicates, 150 priorities, all 84 known references and all 66 P/S references preserved.')
print(f'PASS: {len(ex)} exclusion proposals + {len(bg)} background + {len(ret)} retained; {c["retained_outside_priority"]} retained outside priority queue; no fabricated human decisions or final inclusions.')
print(f'PASS: {len(requests)} archived responses hashed; CSV/RIS/BibTeX, workbook counts, dropdowns, frozen panes, blank human decisions and local links checked.')
