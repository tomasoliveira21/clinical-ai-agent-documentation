"""Validate reconciliation and audit ledgers without reading or altering source publications."""
from pathlib import Path
import json,csv,re,hashlib,collections,xml.etree.ElementTree as ET

OUT=Path(__file__).parent
REPO=OUT.parents[3]
load=lambda name:json.loads((OUT/name).read_text())
def csv_rows(name):
 with (OUT/name).open(newline='') as f:return list(csv.DictReader(f))

summary=load('audit-summary.json');reading=load('paper-reading-and-analysis.json')
notes={p.name.split('-')[0] for p in (REPO/'research/papers').glob('*.md') if re.fullmatch(r'[PS]\d\d-.+\.md',p.name)}
assert len(reading)==len(notes)==66
assert {x['alias'] for x in reading}==notes
assert len([x for x in reading if x['alias'].startswith('P')])==64
assert len([x for x in reading if x['alias'].startswith('S')])==2
assert summary['student_reading_indicated_references']==66
assert summary['student_complete_article_count'] is None
assert all(x['reading_scope'].startswith('não especificado') for x in reading)
assert all(x['note_sections_count']==6 for x in reading)
assert len([x for x in reading if x['current_run_targeted_check']=='yes'])==29
assert 29+5+12==summary['targeted_entries']==46
assert len([x for x in reading if x['current_run_targeted_check']=='no'])==37
lit=(REPO/'research/literature.md').read_text()
assert set(re.findall(r'^\| ([PS]\d\d)\b',lit,re.M))==notes
for x in load('input-manifest.json'):
 assert hashlib.sha256((REPO/x['path']).read_bytes()).hexdigest()==x['sha256']
files=csv_rows('recovered-file-audit.csv');assert len(files)==787
assert len({x['pmid'] for x in files})==787
ex=csv_rows('exclusion-proposal-audit.csv');assert len(ex)==1032
assert len({x['pmid'] for x in ex})==1032
assert sum(bool(x['risk_flags']) for x in ex)==summary['proposals_with_diagnostic_risk_flags']
assert all(x['definitive_exclusion']=='not established' for x in ex)
assert len(csv_rows('diagnostic-case-adjudications.csv'))==10
families=csv_rows('publication-version-families.csv')
assert len(families)==151 and len({x['version_family_id'] for x in families})==75
links=csv_rows('version-links.csv');assert len(links)==76
assert len(csv_rows('equal-title-group-resolution.csv'))==49
assert len(csv_rows('retraction-alerts.csv'))==3
assert summary['independent_studies_count'] is None
assert summary['observed_bibliographic_family_units']==2509-(151-75)==2433
assert len(csv_rows('paper-reading-and-analysis.csv'))==66
print('PASS: bibliography/notes/reading reconciliation, unchanged historical inputs, file-audit coverage, exclusion alerts and version-family counts.')
