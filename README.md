# Thesis research on clinical history and medication safety

This repository tracks research on an agent that assists physicians by querying synthetic clinical histories and presenting evidence for allergy and drug interaction concerns. All patient records used for development and evaluation will be synthetic. The physician retains responsibility for clinical interpretation and decisions. The current priority is to identify data, related work, and a research question that can be evaluated.

Initial research prepared on 22 September 2026. This is a targeted screening exercise, not a completed systematic review. Assisted summaries should be checked against the papers before being used in the dissertation.

## Getting started

1. Read the [problem statement and three clinical questions](research/problem-statement.md), together with the [initial proposal](docs/proposal/README.md).
2. Review the completed [AI-assisted MedRAG reading note](research/papers/P01-medrag.md). The [bibliography](research/literature.md) and [reading template](research/papers/TEMPLATE.md) support subsequent papers.
3. Follow the [two-week plan and current progress](research/two-week-plan.md), then compare the [datasets](research/datasets.md) and [pharmacological sources](research/pharmacological-sources.md).
4. Bring the questions and proposals in the [next meeting agenda](meetings/next-meeting.md) to the supervisors.

## Organisation

```text
docs/proposal/   initial proposal in English, provenance, and scope qualifications
research/       questions, searches, papers, datasets, and evaluation
  papers/       one critical reading note per paper
spikes/         short investigations answering a specific question
architecture/   alternatives and decisions supported by research
specs/          verifiable behaviour once the scope stabilises
meetings/       meeting preparation, decisions, and actions
```

A paper note records what a study demonstrates. A spike combines several sources to resolve a question: for example, whether the selected datasets allow medication status to be reconstructed for a particular date. It can produce a document without any code. Architecture translates findings into options; specs then describe behaviour and acceptance criteria.

Example of traceability: paper on temporal reasoning → spike on discontinued medications → decision to preserve time intervals → specification for medication queries at a given date → evaluation scenario.

Use [Zotero](https://www.zotero.org/support/collections_and_tags) for references, PDFs, and reading tags; keep syntheses and decisions here. [Spec Kit](https://github.github.com/spec-kit/) may support a later development phase. At this stage, Markdown and Git are sufficient. An SDD framework is not required to organise research.

## What counts as progress at this stage

Being able to explain what already exists, which data can be used, what remains uncertain, and how a hypothesis could be tested. A finding that rules out a tool or reveals a limitation also counts as progress.

Keep links and data versions; avoid adding large corpora or third-party materials to Git without checking redistribution terms. The original proposal is preserved as an English Markdown translation under `docs/proposal/`; current interpretations and changes are documented separately.
