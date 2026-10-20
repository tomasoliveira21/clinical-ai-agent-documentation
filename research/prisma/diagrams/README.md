# PRISMA diagrams

## Refined candidate inventory — 20 October 2026

The current candidate-inventory figure combines **219 PubMed results and 84 previously documented candidates**, merges **14 exact identity overlaps**, and leaves **289 records awaiting screening**. It does not claim that screening, retrieval or eligibility have been completed for the amended set. The earlier broad search remains preserved separately.

![PRISMA 2020 flow diagram - refined search](refined-flow-2026-10-20.png)

[PNG](refined-flow-2026-10-20.png) · [SVG](refined-flow-2026-10-20.svg) · [draw.io](refined-flow-2026-10-20.drawio) · [Mermaid](refined-flow-2026-10-20.mmd)

Counts come from the [reconciled candidate inventory](../query-development/2026-10-20/coverage-summary.json). The [reconciliation note](../query-development/2026-10-20/repository-reconciliation.md) explains the 84-reference register and correction of the initial 280 count. Dashed boxes/arrows show stages pending for this amended selection workflow. Existing reading and access evidence remain in their original registers; they are not silently transferred into new-stage totals.

Regenerate from the repository root with Python 3 and `rsvg-convert`:

```sh
python3 research/prisma/diagrams/create_refined_diagram.py
```

## Historical broad pass — 17 October 2026

The earlier figure reports the original search, automatic exclusion proposals and retrieval operations. Its 1,032 proposed exclusions and 787 retrieved texts must not be reused as counts for the amended candidate inventory.

[PNG](direct-flow-2026-10-17.png) · [SVG](direct-flow-2026-10-17.svg) · [draw.io](direct-flow-2026-10-17.drawio) · [Mermaid](direct-flow-2026-10-17.mmd)

Its generator remains available:

```sh
python3 research/prisma/diagrams/create_diagram.py
```

Both figures use English labels and a two-column layout with blue phase labels. SVG is scalable; draw.io shapes have attached connectors; Mermaid is a text fallback.

Flow structure adapted from [PRISMA 2020 flow diagrams](https://www.prisma-statement.org/prisma-2020-flow-diagram), PRISMA Executive, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Layout and labels were adapted to the actual state of this technical review.
