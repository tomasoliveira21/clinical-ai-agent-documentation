# Investigation 005: Direct search, traceable proposals and original-source retrieval

- Date: 17 October 2026.
- Scope: complete direct PubMed metadata export, identity checks, reproducible automated triage proposals, public retrieval attempts and bounded original-source follow-up. Accepted thesis topic unchanged.
- Operator: assistant; no student reading, supervisor approval or final inclusion inferred.
- Evidence: [complete run report](../prisma/runs/2026-10-17/README.md), row-level CSV/JSON ledgers, raw metadata and checksums.

## Result

Q0 returned 14955 matches; Q1 returned 2509, all exported as IDs and metadata. No repeated PMID or nonempty DOI was found. Forty-nine equal-title groups were preserved as possible versions rather than erased. AUTO-TA-3 generated 1032 proposed exclusions and retained 1477 uncertain/potentially eligible candidates. All retained candidates have a public-route retrieval record; 787 full texts were confirmed accessible and 690 were not confirmed through those routes. Retrieval is not critical reading.

The supplementary source register checks 66 pre-existing P/S candidates and five comparators from Investigation 004; 59 full texts were recovered through original sources. Its counts cannot be added to PubMed because exact DOI overlaps and unresolved version relationships exist.

## Scientific consequence

Keep patient-record QA/synthesis/reconciliation distinct from prediction-only tasks, generic medical QA and isolated extraction. P08 and P51 illustrate why temporal/RAG terminology alone does not establish core eligibility. P55 remains important component evidence for medication status. New direct results add useful close comparisons on longitudinal synthesis, deprescribing, sentence-level provenance and real-world summary evaluation; source depth is recorded in the run rather than overstating full appraisal.

## Remaining decisions

The coverage is PubMed plus bounded supplementary candidates, not an exhaustive Scopus/IEEE/ACL search. Scopus/IEEE public API probes without credentials failed; institutional web access remains unknown. Automated exclusions require audit; full-text eligibility, study/version mapping and student-confirmed reading remain separate work. The diagram is an operational progress report, not a completed final PRISMA flow.

Obsolete tool payloads and superseded tool-centred notes were removed from the active tree. [Git provenance](../prisma/provenance.md) records recovery; useful primary-source checks survive separately. No Elicit record or decision feeds this run.
