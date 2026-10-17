from pathlib import Path
import json, re, csv, collections, datetime, hashlib

import argparse
parser=argparse.ArgumentParser(description='Generate labelled automatic proposals, not final eligibility.')
parser.add_argument('--run',required=True)
args=parser.parse_args()
OUT=Path(args.run).resolve()
records=json.loads((OUT/'records.json').read_text())
rules={
 'version':'AUTO-TA-3', 'recorded_before_execution_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'operator':'Reproducible automated triage by assistant; human verification pending',
 'decision_scope':'Proposed title/abstract triage only. Never final full-text eligibility or student reading.',
 'protected_title':r'question.answer|summari[sz]|reconcil|retriev|longitudinal synthesis|patient histor|patient journey|record review|clinical timeline|patient timeline|medication review|deprescrib|allerg|medication.{0,30}(status|discontinu|safety|reconcil|review)|drug.{0,20}(safety|interaction)|patient safety|adverse (drug|event)|medication|drug|agent|clinical reasoning|tabular reasoning',
 'protected_abstract':r'question.answer|summari[sz]ation|reconcil|clinical timeline|patient timeline|longitudinal synthesis',
 'nonprimary_title':r'\breview\b|\bsurvey\b|\bmeta.analysis\b|\bbibliometric\b',
 'review_exception':r'chart review|record review|medication review|review of.{0,20}(record|chart)|retrospective review',
 'explicit_other_task':r'predict|classif|phenotyp|entity recognition|information extraction|data extraction|extracting|extraction of|extraction from|code mapping|coding|concept mapping|normaliz|detection of|identif|detecting|detect |risk stratification|risk assessment|sentiment|de-identif|deidentif|anonymiz|anonymis|privacy|note generation|generating clinical|generating synthetic|synthetic.{0,25}generation|speech.to.text|ambient|documentation|scrib[ei]|annotation|annotating|annotated|named.entit|trial match|trial screen|trial recruit|patient.trial',
 'ordering':['Exact PMID/DOI/title duplicate candidates inspected first; no automatic version collapse',
             'Missing abstracts retained unless explicit nonresearch type',
             'Nonprimary-labelled title without clinical-review exception: proposed E3',
             'Editorial/Comment/Published Erratum: proposed E3',
             'Explicit different task in title and no protected task signal: proposed E4',
             'Everything else retained/uncertain for retrieval'],
 'caveats':'Broad lexical rules can miss mixed empirical reviews and can confuse extraction with fact retrieval. Every proposed exclusion is reversible and requires human audit before final thesis use. No exclusion based solely on missing keywords, unavailable text, model type, language or dataset provenance.'
}
(OUT/'triage-rules.json').write_text(json.dumps(rules,indent=2))
match=lambda pat,s:re.search(pat,s,re.I)
rows=[]
for r in records:
    title=r['title']; types=set(r['publication_types']); evidence=''; rule='AUTO-RETAIN';reason='Ambiguous or potentially eligible; seek original full report'
    decision='retain_or_uncertain';code=''
    if types&{'Editorial','Comment','Published Erratum'}:
        decision='proposed_exclude';code='E3';rule='AUTO-NONRESEARCH-TYPE';evidence='; '.join(sorted(types&{'Editorial','Comment','Published Erratum'}));reason='Explicit nonresearch publication type; student verification pending'
    elif not r['abstract']:
        reason='No abstract; missing information is not an exclusion'
    elif match(rules['nonprimary_title'],title) and not match(rules['review_exception'],title):
        decision='proposed_exclude';code='E3';rule='AUTO-NONPRIMARY-TITLE';evidence=match(rules['nonprimary_title'],title).group();reason='Title signals review/survey/guidance; check for separately eligible original evaluation before confirming'
    elif match(rules['explicit_other_task'],title) and not match(rules['protected_title'],title) and not match(rules['protected_abstract'],r['abstract']):
        decision='proposed_exclude';code='E4';rule='AUTO-OTHER-TASK';evidence=match(rules['explicit_other_task'],title).group();reason='Title names extraction/classification/prediction or another task outside core; mixed-task eligibility needs human verification'
    rows.append({'record_id':r['record_id'],'report_id':'REP-'+r['pmid'],'pmid':r['pmid'],'doi':r['doi'],'title':title,
                 'decision':decision,'proposed_code':code,'rule':rule,'evidence_locator':r['metadata_raw']+' :: '+('PublicationTypeList' if rule=='AUTO-NONRESEARCH-TYPE' else 'ArticleTitle/Abstract'),
                 'matched_evidence':evidence,'rationale':reason,'proposed_by':'assistant automated AUTO-TA-3','human_confirmation':'pending','personal_reading':'not inferred'})
with (OUT/'title-abstract-triage.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
(OUT/'triage.json').write_text(json.dumps(rows,indent=2,ensure_ascii=False))

# Identity checks are metadata operations, not study/version equivalence claims.
groups=collections.defaultdict(list)
for r in records:
    if r['doi']:groups['doi:'+r['doi'].lower().removeprefix('https://doi.org/')].append(r['pmid'])
    norm=re.sub(r'[^a-z0-9]+','',r['title'].lower())
    if norm:groups['title:'+norm].append(r['pmid'])
duplicates={k:v for k,v in groups.items() if len(v)>1}
(OUT/'duplicate-candidates.json').write_text(json.dumps(duplicates,indent=2))
stats={'identified_pubmed':len(records),'unique_pmids':len({r['pmid'] for r in records}),
       'duplicate_candidates':duplicates,'automated_triage_processed':len(rows),
       'proposed_exclusions':sum(r['decision']=='proposed_exclude' for r in rows),
       'proposed_exclusion_codes':dict(collections.Counter(r['proposed_code'] for r in rows if r['proposed_code'])),
       'retained_or_uncertain':sum(r['decision']=='retain_or_uncertain' for r in rows),
       'human_confirmed_decisions':None,'student_reading_count':None}
(OUT/'triage-summary.json').write_text(json.dumps(stats,indent=2))
print(json.dumps(stats,indent=2))
