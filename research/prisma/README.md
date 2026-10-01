# PRISMA literature review: start here

Prepared on 28 September 2026. Status: **draft protocol; formal searches and screening have not been performed under this protocol**. Repository text is in English; the project remains a physician-assistance agent using fully synthetic patient histories.

The review should establish what existing work demonstrates, where evidence is limited, and whether the proposed experiment is worth doing. It must allow a conclusion that changes or narrows the thesis; it is not a process for confirming a predetermined novelty claim.

## Scope of this folder

This folder documents the literature search and selection of papers. Here, databases means bibliographic indexes such as Scopus and PubMed. Prototype datasets are documented in [datasets.md](../datasets.md); patient records do not enter the PRISMA counts. Individual paper analyses remain in [papers](../papers/TEMPLATE.md).

## Understanding the broad-to-focused search

The [search-development funnel](search-strategy.md#reading-the-funnel) starts with **Q0: methods in healthcare or patient records**, then **Q1: the same methods specifically in patient records**. The strategy contains complete generic/focused draft pairs for Scopus and PubMed, an explanation of the exact change and the expected roles of P01-P04. Both queries still need pilot execution.

After piloting and freezing Q1, the formal exports enter deduplication, screening, full-text assessment and inclusion. This second funnel supplies the PRISMA counts. See the [mapping to the supplied image](prisma-flow.md#mapping-to-the-supplied-prisma-image) and the [pilot comparison record](search-log.md#q0q1-pilot-comparison). Existing papers are candidates to check, not a predetermined target result set.

## Workflow and files

| Step | Document | Result |
| --- | --- | --- |
| 1. Define the scope and criteria | [Protocol](protocol.md) | Questions, eligible evidence and exclusion rules |
| 2. Start broad and refine the concepts | [Search strategy](search-strategy.md) | Q0 exploratory query, Q1 core query, thematic branches and platform translations |
| 3. Run and preserve the searches | [Search log](search-log.md) | Exact executed query, date, filters, counts and raw export |
| 4. Deduplicate and select | [Screening log](screening-log.md) | Traceable decisions for records and full-text reports |
| 5. Report the selection process | [PRISMA flow](prisma-flow.md) | Reconciled counts and exclusion reasons |
| 6. Compare the evidence | [Synthesis and gap analysis](synthesis.md) | Common extraction fields, limitations and testable thesis positioning |

[Seed register](seed-register.md) preserves the exploratory P01-P64 and supplementary S01-S02. [Reading notes](../papers/TEMPLATE.md) remain under `research/papers/`; [literature.md](../literature.md) remains the annotated reference catalogue. Neither is the final included-study list. The [work plan](work-plan.md) sequences the review activities; focused data questions belong in [investigations](../investigations/README.md).

## Reporting framework

The [official PRISMA 2020 templates](https://www.prisma-statement.org/prisma-2020-flow-diagram) provide the selection-stage model. Use the version including other identification methods if citation searches or previously identified sources contribute studies. Populate the flow only from documented searches and screening decisions.

PRISMA is reporting guidance, not a score certifying study quality or proof that a review is systematic. The [PRISMA-S extension](https://doi.org/10.1186/s13643-020-01542-z) informs our search documentation. All criteria and appraisal questions here are project-specific proposals; no claim of complete PRISMA compliance is made.

## What happens to the papers already found?

- Preserve their IDs, citations and 66 AI-assisted first-pass analyses; review eligibility is separate.
- Use relevant seeds to check whether the conceptual search misses an important term. A plausible keyword match is not a verified search hit.
- P02, P03 and P04 are provisional core candidates. P01 and P05-P08 are provisional methodological/data-background references: P01 and P05 have no patient-history evaluation; P06-P07 inform synthetic records/notes; P08 evaluates prediction-only tasks.
- Run the frozen queries and apply the same criteria to both familiar and newly found work. If a seed is actually retrieved, attach its run/record ID. Otherwise, a documented supplementary identification route can supply a candidate; it still needs screening.
- A background reference can remain useful in the dissertation even if excluded from the core review. No paper is automatically included merely because a reading note exists.

## First practical session

Read the protocol and Q0/Q1 definitions, then pilot Q0 and Q1 in an available database. Save the queries and observed counts as pilot runs. Check P02-P04 for missed vocabulary and check a sample of irrelevant results. Revise with a written reason, freeze the version, execute formal searches, and export their complete results. No fixed target such as 20 or 50 papers determines inclusion.

## Later mapping to the dissertation template

The separate `tmdei-dissertation` repository was inspected read-only. A possible later mapping is: `ch1` for the problem and research questions; `ch2` for review methodology and PRISMA; `ch3` for synthesis and research positioning; `appendixA` for complete queries and selection records; `mainbibliography.bib` for exported references. This is a proposed content mapping, not a claim that the generic template already implements it. No template file is changed by this migration.
