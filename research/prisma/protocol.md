# Review protocol

Version: **0.1-draft**, 28 September 2026. Status: proposed before formal execution; not registered or approved by the supervisors. This document makes the current working choices explicit so that search and screening can be piloted. Log amendments below rather than silently changing criteria after seeing results.

## Objective and review questions

Investigate evidence for language-model, retrieval and tool-based assistance in understanding patient-specific clinical records, with particular attention to longitudinal evidence, structured/narrative combinations and medication-related questions. The [project scope](../problem-statement.md) retains physician oversight and fully synthetic patient histories for development and evaluation.

| ID | Review question |
| --- | --- |
| RQ1 | How do existing methods answer questions or produce summaries from patient records using narrative retrieval, structured operations, or their combination? |
| RQ2 | How do they represent and evaluate chronology, changing clinical status, contradictions and information available at a specified time? |
| RQ3 | What evidence supports correctness, source attribution, handling of missing information, and medication/allergy-related assistance? |
| RQ4 | Which data, language and evaluation limitations affect transfer to a physician-facing prototype using synthetic histories, potentially in Portuguese? |

The core review is a qualitative technical evidence synthesis, not a meta-analysis of clinical treatment effects. Broader foundations, pharmacological resources and synthetic-data studies support interpretation in a separately labelled background collection.

## Eligibility for the core review

Apply all applicable criteria at full-text assessment. Do not require every study to contain all thesis components.

| Criterion | Include when | Boundary |
| --- | --- | --- |
| C1: patient-record task | The work uses patient-specific records for question answering, summarization, evidence retrieval, record reconciliation or related physician information tasks | General medical-exam QA, biomedical literature synthesis, molecule analysis and prediction-only tasks are background |
| C2: method or benchmark | It evaluates a language-model/retrieval/tool-assisted approach, or provides and evaluates a benchmark directly supporting those tasks | Generic NLP architecture or an unevaluated dataset announcement alone is insufficient |
| C3: assessable evidence | A full report describes the task, data, method and an empirical evaluation sufficiently to extract findings and limitations | Poor reporting is first clarified where possible; limitations do not automatically invalidate a relevant study |
| C4: publication | Journal, conference or workshop research papers, including identifiable preprints with substantive methods/results | Label preprints and evaluate them separately; editorials, tutorials and reviews normally enter background |
| C5: period | Published from 1 January 2018 through the actual search date | Captures earlier clinical QA benchmarks as well as recent LLM work; older foundations remain eligible as background |
| C6: reading language | Full text in English or Portuguese | Record this practical language restriction and its potential bias |

Real, de-identified and synthetic data are all eligible **as literature**. The synthetic-only requirement applies to our own patient corpus. Portuguese and synthetic data are extraction fields, not mandatory search/inclusion terms. Do not exclude multimodal work merely for mentioning imaging if an eligible text/structured-record task is evaluated separately. Do not use open-access availability, citation count, favourable results or resemblance to the proposed architecture as inclusion criteria.

Standalone entity extraction or note creation from encounter dialogue belongs in background unless it also evaluates an eligible record-understanding task. The date/language choices are pragmatic draft decisions to confirm during piloting. Search without an open-access, subject-area or publication-type filter; screen publication types explicitly. Use date limits in the search and record them. Language is initially assessed during screening to avoid inconsistent database filters.

## Sources and supplementary identification

Proposed core sources: **Scopus** for broad technical/journal coverage, **PubMed** for biomedical coverage, and **IEEE Xplore** for additional engineering coverage. Access has not been verified. **ACL Anthology** targeted searches and citation chasing provide supplementary routes; use **ACM Digital Library** if coverage/access during piloting warrants an additional formal source. ScienceDirect is a publisher platform, not a substitute for all these sources.

Before formal execution, record the actual source roster, fields and query version. If Scopus/IEEE access is unavailable, document the change and coverage limitation before replacing a source. Do not call a restricted web search an exhaustive search of that database. Record arXiv/title/DOI lookups and backward/forward citation searches as supplementary methods, not as a recovered historical database run.

## Selection process

1. **Identify:** preserve complete exports from the formal runs and each supplementary source. Each retrieved entry has a source record ID and run ID.
2. **Deduplicate records:** use normalized DOI first, then verified title/author/year matching. Keep a survivor ID and all provenance. A preprint and a later article can be different reports of one study, not merely duplicate records to delete.
3. **Screen titles/abstracts:** retain, exclude, or uncertain. Uncertain records proceed to retrieval; do not infer absence of a feature from an uninformative abstract.
4. **Retrieve reports:** log retrieval attempts and failures. Not retrieved is a separate outcome from full-text exclusion.
5. **Assess full texts:** decide include, exclude or pending against C1-C6. Record one primary exclusion reason, its evidence/page, reviewer and date. Keep optional secondary reasons outside the count.
6. **Extract and appraise:** link reports to study IDs, use the common matrix and record uncertainty. Only completed inclusion decisions enter the final included-study count.

The planned reviewer is the student. AI may propose metadata, screening or extraction decisions, labelled as such; student confirmation is recorded separately. No second independent reviewer has been assigned. Seek supervisor review of uncertain decisions and a documented sample if available, and report the actual process rather than implying dual independent screening. The 66 existing AI-assisted notes (P01–P64 and S01–S02) remain pending student review; this note count is not a PRISMA inclusion count.

## Exclusion codes

Use the first decisive applicable reason in this order for a single full-text count; save the factual explanation as well.

| Code | Primary reason |
| --- | --- |
| E1 | Outside the predefined publication period |
| E2 | Full-text language outside English/Portuguese |
| E3 | Ineligible report type (e.g. editorial or review rather than primary evidence) |
| E4 | No eligible patient-record task (C1) |
| E5 | No eligible method or evaluated benchmark (C2) |
| E6 | Insufficient methodological/evaluation information to assess the study (C3), after documented checks |

Duplicates are removed before screening, not coded E1-E6. A report that could not be obtained is counted as not retrieved. A relevant method judged unreliable can still be included with a clear appraisal; do not exclude negative findings or choose criteria to preserve favourite papers.

## Appraisal and synthesis

Use the [extraction and synthesis matrix](synthesis.md). Assess data provenance, split/contamination risks, comparability of baselines and information access, validity of metrics, uncertainty, clinician evaluation, reproducibility and transfer limits. This is a transparent technical appraisal checklist, not a validated clinical risk-of-bias instrument or a numerical PRISMA quality score.

Group findings by task and evidence source. Do not pool incompatible scores. Distinguish an author-reported limitation, an unreported feature and our own inference. Include contrary findings and closely related successful systems when assessing whether a research gap remains.

## Amendment log

| Version/date | Change | Reason | Searches/screening affected |
| --- | --- | --- | --- |
| 0.1-draft / 2026-09-28 | Introduced a prospective review protocol and migrated exploratory references as seeds | User requested a query-to-selection process using PRISMA reporting guidance | No formal runs yet; prior references retain their exploratory provenance |
| 0.1-draft / 2026-09-28 | Expanded method terms to cover retrieval, summarization and tool/code approaches; clarified uncertain seed roles | Internal review identified a mismatch between eligible non-LLM comparators and the initial method block | Draft queries only; no executed search or screening changed |
| 0.1-draft / 2026-09-30 | Clarified the generic-to-focused funnel, added paired Q0/Q1 platform drafts, a pilot comparison record and screenshot mapping; refreshed the illustrative PubMed end date | Make the planned search narrowing explainable without implying prior retrieval or screening | Documentation only; concept blocks and eligibility unchanged; no searches executed |

For each future change, specify whether searches must be rerun or earlier screening decisions reassessed. Preserve superseded queries and exports. References: [PRISMA 2020](https://www.prisma-statement.org/prisma-2020) and [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z).
