# Literature review: start here

Prepared on 28 September 2026. Status: **draft protocol; formal searches and screening have not been performed under this protocol**. Repository text is in English; the project remains a physician-assistance agent using fully synthetic patient histories.

The review should establish what existing work demonstrates, where evidence is limited, and whether the proposed experiment is worth doing. It must allow a conclusion that changes or narrows the thesis; it is not a process for confirming a predetermined novelty claim.

## Workflow and files

| Step | Document | Result |
| --- | --- | --- |
| 1. Define the scope and criteria | [Protocol](protocol.md) | Questions, eligible evidence and exclusion rules |
| 2. Start broad and refine the concepts | [Search strategy](search-strategy.md) | Q0 exploratory query, Q1 core query, thematic branches and platform translations |
| 3. Run and preserve the searches | [Search log](search-log.md) | Exact executed query, date, filters, counts and raw export |
| 4. Deduplicate and select | [Screening log](screening-log.md) | Traceable decisions for records and full-text reports |
| 5. Report the selection process | [PRISMA flow](prisma-flow.md) | Reconciled counts and exclusion reasons |
| 6. Compare the evidence | [Synthesis and gap analysis](synthesis.md) | Common extraction fields, limitations and testable thesis positioning |

[Seed register](seed-register.md) preserves the previously discovered P01-P43 and supplementary S01-S02. [Reading notes](../papers/TEMPLATE.md) remain under `research/papers/`; [literature.md](../literature.md) remains the annotated reference catalogue. Neither is the final included-study list. The [work plan](work-plan.md) sequences the review activities; focused data questions belong in [investigations](../investigations/README.md).

## How the example is used

The supplied `TeseRAGFEUP.pdf`, João Pedro Oliveira Sequeira's *Retrieval-Augmented Generation (RAG) Systems and Large Language Models (LLMs) in Clinical Pharmacology Decision-Making*, is a methodological example with a different research objective. Its Chapter 2, printed pp. 5-10 / PDF pp. 22-27, separates collection, search strings, reference management, criteria and selection; Chapter 3 presents the state of the art. We adopt that organization, not its topic, queries, papers or counts.

The inspected chapter describes a hybrid systematic/exploratory review, without a PRISMA flow diagram or exact counts at each stage. Its approximate totals cannot populate our flow. The supplied PRISMA image provides the selection-stage model; the [official PRISMA 2020 templates](https://www.prisma-statement.org/prisma-2020-flow-diagram) also offer a version including other identification methods, needed if citation searches or previously identified sources contribute studies.

PRISMA is reporting guidance, not a score certifying study quality or proof that a review is systematic. The [PRISMA-S extension](https://doi.org/10.1186/s13643-020-01542-z) informs our search documentation. All criteria and appraisal questions here are project-specific proposals; no claim of complete PRISMA compliance is made.

## What happens to the papers already found?

- Preserve their IDs, citations and four existing analyses.
- Use relevant seeds to check whether the conceptual search misses an important term. A plausible keyword match is not a verified search hit.
- P02, P03 and P04 are provisional core candidates. P01 is a provisional methodological/background reference because its medical-knowledge questions differ from patient-history questions.
- Run the frozen queries and apply the same criteria to both familiar and newly found work. If a seed is actually retrieved, attach its run/record ID. Otherwise, a documented supplementary identification route can supply a candidate; it still needs screening.
- A background reference can remain useful in the dissertation even if excluded from the core review. No paper is automatically included merely because a reading note exists.

## First practical session

Read the protocol and Q0/Q1 definitions, then pilot Q0 and Q1 in an available database. Save the queries and observed counts as pilot runs. Check P02-P04 for missed vocabulary and check a sample of irrelevant results. Revise with a written reason, freeze the version, execute formal searches, and export their complete results. No fixed target such as 20 or 50 papers determines inclusion.

## Later mapping to the dissertation template

The separate `tmdei-dissertation` repository was inspected read-only. A possible later mapping is: `ch1` for the problem and research questions; `ch2` for review methodology and PRISMA; `ch3` for synthesis and research positioning; `appendixA` for complete queries and selection records; `mainbibliography.bib` for exported references. This is a proposed content mapping, not a claim that the generic template already implements it. No template file is changed by this migration.
