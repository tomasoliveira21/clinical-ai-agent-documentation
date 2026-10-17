"""Validate the exported evidence and operational counts without network access."""
from pathlib import Path
import json,hashlib,gzip,xml.etree.ElementTree as ET,csv,collections

run=Path(__file__).resolve().parents[1]
load=lambda name:json.loads((run/name).read_text())
records=load('records.json');triage=load('triage.json');retrieval=load('retrieval.json');counts=load('flow-counts.json')
ids=load('raw/q1-esearch.json')['esearchresult']['idlist']
assert len(ids)==int(load('raw/q1-esearch.json')['esearchresult']['count'])
assert len(records)==len(ids)==len({r['pmid'] for r in records})==counts['q1_identified']
assert set(ids)=={r['pmid'] for r in records}=={r['pmid'] for r in triage}
raw_ids=[]
for m in load('manifest.json'):
 raw=(run/m['path']).read_bytes();assert hashlib.sha256(raw).hexdigest()==m['sha256']
 if m['path'].endswith('.xml.gz'):
  xml=gzip.decompress(raw);assert hashlib.sha256(xml).hexdigest()==m['uncompressed_sha256']
  root=ET.fromstring(xml)
  raw_ids.extend(n.text for n in root.findall('./PubmedArticle/MedlineCitation/PMID'))
  raw_ids.extend(n.text for n in root.findall('./PubmedBookArticle/BookDocument/PMID'))
assert collections.Counter(raw_ids)==collections.Counter(ids)
for request in load('requests.json'):
 raw=(run/request['path']).read_bytes()
 if request['path'].endswith('.gz'):
  assert hashlib.sha256(raw).hexdigest()==request['stored_sha256']
  assert hashlib.sha256(gzip.decompress(raw)).hexdigest()==request['response_sha256']
 else:assert hashlib.sha256(raw).hexdigest()==request['sha256']
retained={r['pmid'] for r in triage if r['decision']=='retain_or_uncertain'}
assert retained=={r['pmid'] for r in retrieval}
excluded=[r for r in triage if r['decision']=='proposed_exclude']
assert len(excluded)+len(retained)==len(records)
assert len(excluded)==counts['proposed_exclusions']
assert dict(collections.Counter(r['proposed_code'] for r in excluded))==counts['proposed_exclusions_by_code']
assert sum(r['retrieval_status'].startswith('retrieved_fulltext') for r in retrieval)==counts['confirmed_fulltexts_retrieved']
assert counts['confirmed_fulltexts_retrieved']+counts['fulltext_not_confirmed_via_attempted_routes']==len(retrieval)
assert all(r['human_confirmation']=='pending' for r in triage)
assert all(r['final_eligibility']=='pending' and r['human_confirmation']=='pending' for r in load('targeted-assessment.json'))
assert counts['student_personal_reading_count'] is None and counts['final_included_studies'] is None
for name,data in [('title-abstract-triage.csv',triage),('retrieval.csv',retrieval),('targeted-assessment.csv',load('targeted-assessment.json'))]:
 with (run/name).open(newline='') as f:assert len(list(csv.DictReader(f)))==len(data)
print('PASS: complete identifiers/metadata, raw hashes, XML membership, row coverage, count reconciliation and honest pending statuses.')
