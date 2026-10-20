# PRISMA diagram

The English diagram uses a two-column layout with blue phase labels. PNG, SVG and draw.io represent the same workflow; Mermaid is a text fallback. The existing filenames are preserved so links from the research documents remain valid.

![PRISMA 2020 flow diagram - current review status](direct-flow-2026-10-17.png)

- [PNG](direct-flow-2026-10-17.png): insert in OneNote or slides.
- [SVG](direct-flow-2026-10-17.svg): scalable vector figure.
- [draw.io](direct-flow-2026-10-17.drawio): editable boxes with attached connectors.
- [Mermaid](direct-flow-2026-10-17.mmd): equivalent text workflow.

## Evidence and interpretation

Counts are read from the [17 October run](../runs/2026-10-17/flow-counts.json); the reassessment flag count comes from the [subsequent audit](../audits/2026-10-17/audit-summary.json). Replacing the visual style does not change the search, counts or selection decisions.

The 1,032 exclusions remain automatic proposals. The 787 retrieved full texts do not establish critical appraisal. Final eligibility, full-text exclusions and independent included-study counts remain undetermined. Dashed boxes and arrows mark the pending stages. Exploratory Q0 and overlapping supplementary routes are not added to the PubMed flow.

## Regenerate

From the repository root, with Python 3 and `rsvg-convert` available:

```sh
python3 research/prisma/diagrams/create_diagram.py
```

The generator verifies the count reconciliation and writes all four diagram formats. It uses the preserved run/audit snapshots, without rerunning database searches.

Flow structure adapted from [PRISMA 2020 flow diagrams](https://www.prisma-statement.org/prisma-2020-flow-diagram), PRISMA Executive, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Layout and labels were adapted to the current operational status of this review.
