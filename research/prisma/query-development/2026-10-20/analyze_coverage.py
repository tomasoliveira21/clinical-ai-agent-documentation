"""Reconcile development queries with the complete existing candidate register."""
from pathlib import Path
import argparse,csv,hashlib,json

p=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--reference-register',type=Path,default=(p/'extended-reference-register.json' if (p/'extended-reference-register.json').exists() else p.parent.parent/'runs/2026-10-17/supplementary-source-checks.json'))
a=parser.parse_args()
refs=json.loads(a.reference_register.read_text())
protocol=json.loads((p/'protocol.json').read_text())
results=json.loads((p/'query-results.json').read_text())
metadata=json.loads((p/'metadata.json').read_text())
requests=json.loads((p/'requests.json').read_text())
for name,request in requests.items():
 assert hashlib.sha256((p/'raw'/f'{name}.json').read_bytes()).hexdigest()==request['sha256'],name
for name,result in results.items():
 assert result['count']==len(set(result['ids'])),name
byid={x['pmid']:x for x in metadata}
bydoi={}
for x in metadata:
 for doi in x['dois']:bydoi.setdefault(doi.lower(),set()).add(x['pmid'])
selected='FOCUSED_E'
selected_ids=set(results[selected]['ids'])
assert selected_ids <= byid.keys()
coverage=[]
register={pmid:{'record_id':'PUBMED-'+pmid,'pmid':pmid,'doi':'|'.join(byid[pmid]['dois']),'title':byid[pmid]['title'],'routes':'PubMed FOCUSED_E','aliases':'','eligibility':'pending; not screened in this pilot'} for pmid in results[selected]['ids']}
for ref in refs:
 doi=ref.get('preferred_report_doi',ref.get('verified_doi',ref.get('doi_candidate',''))).lower()
 ids=set(bydoi.get(doi,[]))
 if ref.get('core_pmid'):ids.add(ref['core_pmid'])
 matches=ids&selected_ids
 assert len(matches)<=1,(ref['alias'],'ambiguous identity; resolve manually',matches)
 title=ref.get('verified_title') or (byid[next(iter(ids))]['title'] if ids and next(iter(ids)) in byid else ref.get('note_heading',''))
 row={'alias':ref['alias'],'title':title,'doi':doi,'verified_or_previously_linked_pmids':'|'.join(sorted(ids,key=int))}
 for name,result in results.items():
  if name!='REFERENCE_IDENTITY_LOOKUP':row[name]='|'.join(sorted(ids&set(result['ids']),key=int))
 row['identity_limit']='No PMID verified by this bounded lookup; not proof of absence from PubMed' if not ids else 'Exact DOI lookup and/or previously audited core PMID link'
 coverage.append(row)
 if matches:
  record=register[next(iter(matches))]
  record['routes']+='; existing supplementary register'
  record['aliases']='|'.join(filter(None,[record['aliases'],ref['alias']]))
 else:
  key='DOI-'+doi if doi else 'SUPPLEMENTARY-'+ref['alias']
  if key in register:raise ValueError('Duplicate supplementary DOI needs explicit handling: '+key)
  register[key]={'record_id':key,'pmid':'|'.join(sorted(ids,key=int)),'doi':doi,'title':title,'routes':'Existing supplementary register','aliases':ref['alias'],'eligibility':'pending; not screened in this pilot'}
for name,rows in [('known-reference-coverage.csv',coverage),('candidate-register.csv',list(register.values()))]:
 with (p/name).open('w') as f:
  writer=csv.DictWriter(f,fieldnames=rows[0]);writer.writeheader();writer.writerows(rows)
summary={'status':'proposed bounded technical-review candidate set; not a new completed PRISMA flow','recommended_query':selected,'pubmed_records':len(selected_ids),'existing_supplementary_candidate_entries':len(refs),'entries_before_exact_identity_merging':len(selected_ids)+len(refs),'supplementary_entries_matched_to_query_records':sum(bool(row[selected]) for row in coverage),'candidate_records_after_exact_identity_merging':len(register),'remaining_publication_version_links':'pending; not independent-study counts','entries_with_verified_or_previously_linked_pmids':sum(bool(r['verified_or_previously_linked_pmids']) for r in coverage),'known_entries_retrieved_by_query':{name:sum(bool(row.get(name)) for row in coverage) for name in results if name!='REFERENCE_IDENTITY_LOOKUP'},'all_existing_candidates_preserved':set(r['alias'] for r in refs)=={alias for row in register.values() for alias in row['aliases'].split('|') if alias},'screening_and_final_eligibility':'not performed in this development pilot; prior reading indications unchanged','not_a_formal_recall_estimate':True,'inventory_scope':'84 curated clinical/technical literature candidates; not every bibliography item','raw_identification_exceeds_300':len(selected_ids)+len(refs)>300}
assert summary['all_existing_candidates_preserved']
assert summary['candidate_records_after_exact_identity_merging']<=300
(p/'coverage-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
(p/'recommended-records.json').write_text(json.dumps([byid[pmid] for pmid in results[selected]['ids']],ensure_ascii=False,indent=2)+'\n')
(p/'recommended-query.txt').write_text(protocol['queries'][selected]+'\n')
print(json.dumps(summary,indent=2))
