# Evidence-grounded clinical agent thesis research

This repository investigates physician assistance with synthetic longitudinal histories, Portuguese notes and bounded medication/allergy concerns. The [accepted formalization](docs/proposal/accepted-formalization.md) defines the unchanged title and objectives.

## Latest supervisor decisions

Updated **30 October 2026**. The student reports acceptance of Synthea as the event backbone, NHS synthetic notes as a documentation-style reference, and independently checked Portuguese notes/cases. The proposed interface now has an optional pre-consultation summary/Q&A module and a main live-consultation module with parallel consultation/history agents, temporal reconciliation, bounded checks, physician review and HL7 export.

Start with the [meeting status and next decisions](docs/meetings/2026-10-30-status.md), [two-module architecture and diagram](research/architecture.md) and [three referenced clinical scenarios for review](research/clinical-scenarios/README.md). These are documented proposals, not implemented modules or clinically validated cases. HL7 FHIR R4 is an export proposal; the receiving format/profile remains to be agreed. The accepted formalization is unchanged.

## Active research workflow

Updated **17 October 2026**. The literature review proceeds through direct database queries, original publications and documented supplementary identification. The [review guide](research/prisma/README.md) is the current operating document. No Elicit account, export or generated report is required.

The repository holds exploratory references and AI-assisted research notes. Their existence and search-result counts do not establish personal reading by the student. Only student-confirmed reading and eligibility entries support those claims; no such aggregate reading total is inferred here. The literature review is still being consolidated. The [current reading/count audit](research/prisma/audits/2026-10-17/README.md) records the student's indication for the 66 reference notes, reconciles the 46-entry source-check table, flags exclusion-rationale problems and links publication versions.

## Start here

1. Read the [accepted topic and research questions](research/problem-statement.md).
2. Follow the [direct-search and review guide](research/prisma/README.md): corrected Q0/Q1, the complete direct run, selection boundaries and a separate student reading log.
3. Use the [comparative synthesis](research/investigations/004-approved-scope-and-comparative-synthesis.md) to prioritise critical reading and examine H1–H4. It records assisted source checks, not a final review or a personal reading list.
4. Check the [synthetic data](research/datasets.md), [Portuguese medication sources](research/pharmacological-sources.md) and [information model](research/design-considerations.md), including the [reproducible RDF/SPARQL pilot and graph](research/semantic-pilot/feasibility/README.md).
5. Review the [three new clinician-review scenarios](research/clinical-scenarios/README.md), alongside the [14 earlier illustrative cards and evaluation plan](research/evaluation.md); obtain independent checking before final experiments.

The [17 October direct run](research/prisma/runs/2026-10-17/README.md) exported 2509 PubMed records, generated labelled automatic triage proposals and recorded public original-source retrieval attempts. These are machine operations, not student reading. The earlier pilot verified specified reference-paper retrieval. A small structured/RDF pilot returned equivalent facts and provenance. Dataset and Portuguese-source investigations support feasibility decisions. These are bounded checks; final literature selection, independent case review, the final corpus and measured model comparisons remain outstanding.

## Repository guide

| Location | Role |
| --- | --- |
| `docs/proposal/` | Accepted scope and preserved initial proposal |
| `docs/meetings/` | Reported supervisor decisions, partial-transcript boundaries and validation priorities |
| `research/architecture.md` / `research/clinical-scenarios/` | Two-module proposal, diagrams and referenced cases awaiting clinical review |
| `research/prisma/README.md` | Active direct-search workflow, execution evidence, selection and student reading logs |
| `research/literature.md` / `research/papers/` | Exploratory inventory and AI-assisted notes with source/access limits |
| `research/investigations/` | Bounded, source-linked scope, data and Portuguese-resource investigations |
| `research/` | Problem, representation choices and experimental protocol |
| `research/prisma/runs/2026-10-17/` | Raw direct-source metadata, queries, hashes, automatic proposals, retrieval and directed source checks |
| `research/prisma/provenance.md` | Git recovery of removed historical tool inputs; no active dependency |

Relevant publications remain candidates regardless of discovery tool. Historical automated totals are not transferred to the active review or described as papers read. No obligation exists to appraise the entire old export collection; every record admitted to a declared formal selection workflow still needs an explicit decision. The [provenance note](research/prisma/provenance.md) records removal of obsolete inputs and Git recovery.

The direct-source execution adds research evidence and changes no personal reading status. Obsolete Elicit payloads were removed from the active checkout and remain recoverable through Git. No external patient corpora or model experiments were added. The nine authored example assertions are now available as a documented reconstruction in the RDF/SPARQL pilot. The original formalization, initial proposal and separate dissertation template remain unchanged.

Author: Tomás Oliveira
