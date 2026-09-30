# Identification, screening and eligibility log

Status: no formal records entered or decisions completed under protocol 0.1. The [seed register](seed-register.md) is a migration inventory, not a completed screening log. Templates below are intentionally empty; add rows from actual exports or documented supplementary identification.

## Identifiers and counting units

- `RUN-...`: one search or supplementary identification event.
- `REC-0001`: one source entry before deduplication. The same publication can have several records from different sources.
- `REP-0001`: one distinct report/publication after bibliographic matching. Existing P/S labels remain citation aliases, not evidence of inclusion.
- `STU-0001`: one underlying study; assign after checking related reports. A preprint and journal article may belong to the same study.

Do not assume records, reports and studies have identical totals. Retain all source routes, but assign one primary route for the flow so a report identified both by a database and citation chasing is not counted twice as included. Cross-route matches stay documented.

## A. Source records and deduplication

| Record ID | Run ID / source route | Title / DOI / URL | Existing P/S alias | Survivor record / duplicate-of | Report ID | Decision, evidence, reviewer/date |
| --- | --- | --- | --- | --- | --- | --- |

Normalize DOI URLs and case before matching. Confirm title/author/year candidates manually; a similar title is not enough. Distinguish duplicate records of the same report from companion reports or updated publication versions. Preserve raw records rather than deleting their provenance.

## B. Title and abstract screening

| Survivor record | Report ID | Retain / uncertain / exclude | Criterion/reason and brief evidence | Proposed by/date | Confirmed by/date |
| --- | --- | --- | --- | --- | --- |

`Uncertain` proceeds to full-text retrieval. Pending student verification remains pending, even where an AI suggestion exists. Apply the same criteria to familiar and unfamiliar papers.

## C. Retrieval

| Report ID | Primary source route | Retrieval attempts, dates and locations | Retrieved / not retrieved / pending | Local library reference | Reviewer/date |
| --- | --- | --- | --- | --- | --- |

Do not label a report excluded on full text when it was never retrieved. A missing abstract may justify seeking the full text; it does not establish ineligibility. Record the stopping rule/attempts for unsuccessful retrieval.

## D. Full-text eligibility

| Report ID / P/S alias | Study ID | Include / exclude / pending | C1-C6 assessment with section/page | Primary exclusion code if excluded | Reviewer/date and verification | Reading-note link |
| --- | --- | --- | --- | --- | --- | --- |

Use one primary E1-E6 reason from the [protocol](protocol.md), with optional secondary comments. Record publication/preprint versions and which report supplies which evidence. Background citation status is separate: a core exclusion can still be a useful foundation.

## E. Included evidence set

No study has a completed inclusion decision under this protocol yet.

| Study ID | Included report IDs | P/S aliases | Publication status | RQ/theme tags | Extraction/appraisal status | Confirmed by/date |
| --- | --- | --- | --- | --- | --- | --- |

Only confirmed inclusions enter this register. Generate PRISMA totals from sections A-E and the search log after reconciliation. Do not use the number of Markdown notes or items in Zotero as the included-study count.
