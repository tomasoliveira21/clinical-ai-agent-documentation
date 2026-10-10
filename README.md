# Thesis research on clinical history and medication safety

This repository supports research on an agent that assists physicians by querying synthetic clinical histories and presenting evidence for allergy and drug interaction concerns. All patient records used for development and evaluation will be synthetic. The physician retains responsibility for clinical interpretation and decisions.

The repository follows one literature-review strategy: the protocol, queries, selection logs and PRISMA flow in `research/prisma/`. Formal searches and screening under this protocol remain pending. Existing references and AI-assisted paper notes are research inputs awaiting eligibility checks and student verification.

## Start here

1. Read the [problem, scope and clinical questions](research/problem-statement.md).
2. Follow the [review guide](research/prisma/README.md) and [broad-to-focused search strategy](research/prisma/README.md#search-strategy).
3. Execute and document the review using the [work plan](research/prisma/README.md#work-plan), search logs, screening decisions and PRISMA counts.
4. Use the [synthesis matrix](research/prisma/README.md#evidence-synthesis) to connect findings and limitations to the thesis question.
5. Prepare decisions for the supervisors in [meetings](meetings/next-meeting.md).

The supervisors' RDF/OWL/SPARQL, terminology, Portuguese medication-rule and dataset leads are recorded with source checks and open questions in [semantic modelling and medication sources](research/investigations/002-semantic-medication-sources.md).

## Folder guide

| Folder | Contents and purpose |
| --- | --- |
| `docs/` | Source project documents and their provenance |
| `docs/proposal/` | Initial thesis proposal translated into English, with separate scope qualifications |
| `research/` | Problem definition, reference catalogue, dataset/pharmacological-source comparisons, evaluation and provisional design questions |
| `research/prisma/` | Literature search and paper selection: protocol, queries, search/selection logs, PRISMA flow, reference inventory, synthesis and work plan |
| `research/papers/` | Individual critical paper analyses and the reading template, linked to review provenance |
| `research/investigations/` | Focused studies combining sources to answer practical research questions, such as synthetic-data suitability |
| `meetings/` | Supervisor meeting preparation, decisions and follow-up actions |

A paper note explains a study; an investigation resolves a bounded research question; the review synthesis compares the evidence and supports thesis positioning. The [design considerations](research/design-considerations.md) and [evaluation plan](research/evaluation.md) remain research proposals.

## Evidence and current status

The [reference inventory](research/prisma/README.md#paper-route-register) preserves 66 previously identified references. P01 supplies methodological background; P02-P04 are core-review candidates. Reading a paper does not itself establish inclusion in the review, and suggested queries are not evidence of actual retrieval.

Preserve source links, versions and decision provenance. Keep full-text PDFs in the reference library unless redistribution rights permit adding them. No patient corpus is stored here.

The separate `tmdei-dissertation` template remains unchanged. The [review guide](research/prisma/README.md) explains a possible later chapter mapping.
