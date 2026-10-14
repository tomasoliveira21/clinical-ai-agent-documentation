# Evidence-grounded clinical agent thesis research

This repository investigates physician assistance with synthetic longitudinal histories, Portuguese notes and a bounded set of medication/allergy concerns. The [accepted formalization](docs/proposal/accepted-formalization.md) defines the title and objectives. The student reported acceptance on 13 October 2026 and requires preservation of the topic.

## Current research findings

The 13 October investigation uses the committed Elicit artefacts offline. No subscription renewal or paid Elicit run is required. Automated screening/extraction, source verification, student appraisal and final review inclusion are distinct statuses.

- [Accepted scope and comparative synthesis](research/investigations/004-approved-scope-and-comparative-synthesis.md): closest studies, primary hypotheses, semantic/tool comparisons and the scientific article objective.
- [Synthetic-data inspection](research/investigations/001-longitudinal-data.md): actual files and three distinct patients per source; primary recommendation is a Synthea backbone with a checked Portuguese scenario layer.
- [Portuguese sources and candidate rules](research/investigations/002-semantic-medication-sources.md): DGS reconciliation, allergy/CPARA references, SPMS, INFARMED/FNM/CNFT and approved Portuguese-language product evidence.
- [Elicit audit and offline follow-up](research/investigations/003-elicit-report-assessment.md): retained raw exports, corrected interpretation, a targeted calibration register and successful recovery of a previously unavailable report.
- [Evaluation protocol](research/evaluation.md): matched comparisons, outcomes, temporal visibility, independent-reference requirements and 14 illustrative Portuguese case specifications.

The corrected direct PubMed pilot recovered four DOI-matched reference papers; the six-query structured/RDF feasibility check returned equivalent facts and provenance. These checks use no paid Elicit service and are not end-to-end clinical/model experiments.

These are research findings and specifications. The final included-study set, independent clinical/language review, final corpus and measured prototype experiments remain subsequent work. The data inspection is a bounded feasibility audit, not comprehensive clinical validation.

## Start here

1. Read the [accepted topic and operational question](research/problem-statement.md).
2. Use the [single review guide](research/prisma/README.md) for query history, source coverage, logs, selection and current progress.
3. Review the [comparative synthesis](research/investigations/004-approved-scope-and-comparative-synthesis.md) and decisions still requiring student/supervisor input.
4. Check the [data](research/datasets.md), [medication sources](research/pharmacological-sources.md) and [information model](research/design-considerations.md) before implementation.
5. Freeze checked case references and the [experimental protocol](research/evaluation.md) before running model comparisons.

## Repository guide

| Location | Purpose |
| --- | --- |
| `docs/proposal/` | Accepted formalization transcription and preserved initial proposal, with provenance |
| `elicit_files/` | Immutable committed AI-assisted screening/extraction/report inputs |
| `research/prisma/README.md` | Search protocol, history, source and screening logs, synthesis links and progress |
| `research/papers/` | Individual AI-assisted paper notes with source/access and student-review status |
| `research/investigations/` | Bounded, source-linked investigations answering practical research questions |
| `research/` | Problem, data/source decisions, information model and evaluation protocol |

The preserved P01–P64 and S01–S02 inventory contains 66 exploratory notes. It is not a final inclusion count and does not include every additional Elicit reference. The 655 automated extractions and 80 report sources are also separate quantities. Preserve report/study relationships, access outcomes and manual confirmation rather than selecting papers to meet a quota.

Patient corpora and downloaded source snapshots were not added to Git. No real patient data or model experiments were used in the 13 October research pass. The separate dissertation template remains unchanged.

Author: Tomás Oliveira