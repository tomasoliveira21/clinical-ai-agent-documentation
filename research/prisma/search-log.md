# Search execution log

Documentation checked on 30 September 2026: **no formal or pilot database searches executed under protocol 0.1**. Checking methodological sources and reorganizing existing references is not a database search for this review. Empty logs and `pending` counts do not mean a search returned zero records.

## Planned runs

| Planned activity | Query | Purpose | Status |
| --- | --- | --- | --- |
| Broad pilot in an available database | Q0 | Inspect terminology and noise | Not run |
| Focused pilot in the same database | Q1 | Check patient-record coverage and P02-P04 conceptual sensitivity | Not run |
| Core searches in confirmed sources | Frozen Q1, translated per platform | Identify records for the core review | Not run |
| Thematic refinement | Q2-T / Q2-M | Tag and prioritize temporal/medication subsets; not an automatic exclusion step | Not run |
| Supplementary identification | Citation/website/prior-reference routes; BG queries | Find missed core candidates and background material | Not run |

Pilot query revisions are not PRISMA screening exclusions. Do not sum Q0, Q1 and nested Q2 totals into the identified count. Select the formal version and preserve/export its results; if multiple formal runs contribute records, merge their exports and explicitly deduplicate them.

## Q0/Q1 pilot comparison

Use the complete paired strings in the [search strategy](search-strategy.md#3-draft-platform-translations-of-q0-and-q1). Complete one comparison per database after logging both actual pilot runs. All values below are pending because no run is recorded yet.

| Comparison field | Current value / information to record |
| --- | --- |
| Database/platform and date/time | Pending |
| Q0 run ID / Q1 run ID | Pending / pending |
| Identical method block, P block, fields and filters? | Pending; record every difference |
| Displayed Q0 hits / exported Q0 records | Pending / pending |
| Displayed Q1 hits / exported Q1 records | Pending / pending |
| Complete exports, or sampled/truncated records? | Pending; record the exact range and limitation |
| Verified Q1 records also in Q0 | Pending; compare stable record IDs where complete exports are available |
| Records found in Q0 but not Q1 | Pending; inspect examples to explain loss of general-healthcare scope |
| P01-P04 indexing and exact-run matches | Pending; distinguish not indexed, not retrieved and not checked |
| Useful/missing terminology and irrelevant-match examples | Pending; cite record IDs and the matching context |
| Change proposed and concept-based reason | Pending |
| Rerun IDs after any correction | Pending |
| Final source roster, query version and reviewer decision | Pending; do not label the draft frozen yet |

Do not infer record-set differences from a subtraction of displayed totals alone. If Q1 returns records not present in Q0, check translations (including the PubMed MeSH term), filters, query warnings, retrieval completeness and changes to the index. A sample can reveal problems but cannot establish complete coverage.

The Q0-to-Q1 comparison documents **search development**. It does not populate the screenshot's records-excluded box. Under this plan, formal identification starts with records from the frozen Q1 runs. If the design changes so that Q0 also supplies formal records, amend the protocol, preserve those exports and reconcile overlap explicitly; do not relabel pilot totals as formal results after the fact.

## Completed run register

No rows yet. Add one row per actual run, including failed/partial runs.

| Run ID | Date/time + timezone | Source/platform | Query ID/version | Pilot/core/background/supplementary | Status | Displayed hits | Exported records | Export path |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

An interface total may be approximate or larger than the exported set. Record both, any truncation and the retrieval range; do not present partial retrieval as complete. For PRISMA identification use the count of actual records admitted to the review workflow, explaining discrepancies with displayed totals.

## Required detail for each run

Copy this block below the register when executing a run:

```text
Run ID: RUN-YYYYMMDD-SOURCE-01
Reviewer/operator:
Date/time/timezone:
Source/database and platform URL:
Protocol version and query ID:
Purpose: pilot | formal core | supplementary core | background
Exact query as executed (paste the complete string, not only a query ID):
Search fields and platform translation/expansion shown:
Filters, date bounds, publication/language limits:
Sort order and retrieved/exported range:
Displayed result total (exact/approximate):
Exported record count:
Export file(s), format and any checksum available:
Warnings, access constraints, failed or partial retrieval:
Included in core identification ledger: yes | no | pending; reason:
Differences from planned query and reason:
Student verification status:
```

Store actual exports under `exports/` with stable names such as `RUN-YYYYMMDD-SOURCE-01.ris`; preserve the raw export. The folder need not exist before the first export. Do not place placeholder exports or patient data there. Keep full-text PDFs in the reference manager/local library unless redistribution rights have been checked; bibliographic exports may also have provider restrictions.

## Supplementary-source detail

In addition to the block above, record the seed paper/source, backward or forward direction, index/platform, actual date, coverage limit and every candidate considered. An individual title lookup used to obtain a known report is not a broad discovery search. Label previously identified candidates as `pre-protocol exploratory reference, original exact query/count unavailable`; never invent an earlier query or date.

Keep background-only searches in this log with their purpose, but outside the core PRISMA totals. If a background search yields a plausible core candidate, create an explicit supplementary-core identification entry with its actual provenance before screening it.
