# PRISMA selection flow and count ledger

Status on 28 September 2026: **template, not review results**. `Pending` means not established, not zero. Counts will be populated only from documented searches and screening decisions.

The supplied image is the PRISMA 2020 databases/registers-only layout. Because the proposed workflow also allows citation searching and identification from prior references, the final report should use the [official template including other methods](https://www.prisma-statement.org/prisma-2020-flow-diagram), or clearly report those supplementary routes separately. The diagram below is a simplified repository working adaptation, not the unmodified official figure. It follows PRISMA 2020 stage concepts; official templates are CC BY 4.0.

```mermaid
flowchart TD
  A[Database records identified: pending] --> B[Remove duplicate records and other documented removals: pending]
  B --> C[Records screened by title and abstract: pending]
  C --> D[Records excluded: pending]
  C --> E[Reports sought for retrieval: pending]
  E --> F[Reports not retrieved: pending]
  E --> G[Reports assessed for eligibility: pending]
  G --> H[Reports excluded with primary reasons E1-E6: pending]
  G --> I[Eligible reports from databases: pending]
  J[Other sources: citation searches and documented previously identified candidates: pending] --> K[Match duplicates across routes and seek reports: pending]
  K --> L[Reports not retrieved: pending]
  K --> M[Reports assessed for eligibility: pending]
  M --> N[Reports excluded with primary reasons E1-E6: pending]
  M --> O[Eligible reports from other methods: pending]
  I --> P[Reconcile report IDs and group related reports into studies]
  O --> P
  P --> Q[Included reports: pending; included studies: pending]
```

## Mapping to the supplied PRISMA image

The attached image is the **database/register route** of the PRISMA 2020 flow. The repository covers its stages as follows; the labels below do not imply that the work has been completed.

| Box or stage in the image | How this repository will produce it | Current status |
| --- | --- | --- |
| Records identified from databases/registers | Actual formal search exports and run IDs in [search-log.md](search-log.md); planned core query is frozen Q1 | Pending; registers are not planned |
| Records removed before screening | Duplicate mappings and any explicit automation/other removal decisions in [screening-log.md](screening-log.md) | Pending; no automated removal performed |
| Records screened / records excluded | Recorded title/abstract decisions | Pending |
| Reports sought for retrieval / not retrieved | Full-text retrieval attempts and outcomes | Pending |
| Reports assessed for eligibility | Full texts assessed against protocol C1-C6 | Pending |
| Reports excluded, with reasons | One primary E1-E6 reason for each full-text exclusion, with supporting evidence | Pending |
| Studies included / reports of included studies | Final included-report register and report-to-study mapping, feeding [synthesis.md](synthesis.md) | Pending |

**Where are Q0 and Q1?** Their exploratory comparison happens before formal identification, in the [search-development funnel](search-strategy.md#reading-the-funnel). Under the current plan, freeze Q1 after piloting and then execute it to obtain the formal source records. Q0 minus Q1 is not a PRISMA exclusion count, and the five prepared paper notes do not fill the included-studies box.

The screenshot alone has no branch for citation searching or previously identified candidates. If those routes contribute studies, use the official template including other methods, as reflected in the working diagram above. Keep their provenance and deduplicate across routes. The generic-query pilot and the final selection diagram answer different reporting questions.

## Counts to fill from the logs

| Stage / count | Database route | Other-method route | Evidence source |
| --- | --- | --- | --- |
| Source records actually identified | Pending, itemized per source/run | Pending, itemized per method | Search exports and identification log |
| Duplicate source entries removed | Pending | Pending, including cross-route matches assigned here | Survivor/duplicate mappings |
| Removed for another reason before screening | Pending, each reason explicit | Pending, each reason explicit | Individual recorded decisions |
| Marked ineligible by automation before screening | Pending; none performed in this task | Pending; none performed in this task | Actual tool rules and decisions, if used |
| Unique records screened / screened out | Pending / pending | Pending / pending if this step is used | Title/abstract decisions |
| Distinct reports sought / not retrieved | Pending / pending | Pending / pending | Retrieval log |
| Reports assessed / excluded on full text | Pending / pending | Pending / pending | Eligibility decisions |
| Included reports | Pending | Pending, unique after cross-route matching | Included evidence register |
| Included studies across both routes | Pending overall | Count distinct study IDs overall | Report-to-study mapping |

No register search is planned at this stage. Report registers as not searched if that remains true; do not use a blank box to suggest a search was performed. If the official other-method diagram omits title/abstract screening, retain any actual screening decisions in the supplementary log and explain the mapping.

## Reconciliation rules

At a completed database stage: records entering screening = identified records minus duplicate records and mutually exclusive pre-screen removals. Screened records = records excluded at title/abstract plus records retained. Any incomplete decisions must be shown separately as pending.

Map retained records to distinct report IDs before counting retrieval; do not assume a record/report one-to-one mapping without checking. Reports sought = reports not retrieved + reports retrieved once retrieval is complete. Reports assessed = full-text reports excluded + reports included once assessment is complete. E1-E6 counts must sum to full-text exclusions, with one primary reason per excluded report.

Deduplicate across all source routes. Give each included report one primary route while retaining all origins. Count reports by unique report IDs and studies by unique study IDs; do not add a preprint and its journal version as two studies without evidence that they describe different studies.

Do not add the hits of nested Q0/Q1/Q2 searches as if disjoint. Pilot searches and background-only collections stay outside core counts unless an explicitly documented identification route admits their records to the workflow. The **45 previously identified references are an inventory**, not 45 screened, eligible or included studies.

## Full-text exclusion summary

Populate only from recorded decisions; no completed exclusions yet.

| Primary code | Database route count | Other-method count | Report IDs / decision links |
| --- | --- | --- | --- |
| E1: period | Pending | Pending | Pending |
| E2: language | Pending | Pending | Pending |
| E3: report type | Pending | Pending | Pending |
| E4: patient-record task | Pending | Pending | Pending |
| E5: method/benchmark | Pending | Pending | Pending |
| E6: insufficient detail | Pending | Pending | Pending |

Before publication, replace pending values from the reconciled logs, report incomplete steps honestly, and render the final official-style diagram with the exact counts. A completed-looking figure is not a substitute for the underlying search and screening records.
