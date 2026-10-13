# PRISMA review

Updated 13 October 2026. This is the **single Markdown document in `research/prisma/`** for the thesis literature search, paper rationale and selection workflow. The protocol remains a draft. Four corrected Q1 Elicit/PubMed-only windows, automated abstract/full-text screening, 655 extraction rows and an 80-source report have been preserved and audited. Current work uses those committed artefacts offline because the student no longer has an Elicit subscription. Student validation, source-coverage verification, full-text eligibility and final PRISMA counts remain pending. The prototype uses fully synthetic patient histories, but that restriction does **not** exclude studies using real patient data from the literature review.

## How the queries relate to the 66 reading notes

The existing P01–P64 and S01–S02 notes were collected through **earlier exploratory discovery**, before this prospective query protocol. The exact earlier queries and hit counts were not preserved. Therefore, the notes cannot honestly be presented as papers retrieved by the 6 October PubMed pilot or as PRISMA-included studies. Their individual **reason for analysis** and the conceptual query or supplementary route to test are recorded in the [paper-route register](#paper-route-register).

The search narrows in two separate ways:

1. **Search development:** Q0 broadly combines language-model, retrieval and question-answering methods with healthcare or patient-record terms. Q1 keeps the method block but requires patient-record terms. Optional Q2-T and Q2-M views add temporal or medication concepts; Q3 intersects both. These are vocabulary and prioritisation probes.
2. **Study selection:** after validating and freezing the source-specific queries, export the formal results, deduplicate, screen and assess full texts against the [review protocol](#review-protocol). Only those recorded decisions populate the [PRISMA selection flow](#prisma-selection-flow).

| PubMed pilot query, 6 October 2026 | Displayed hits | Meaning |
| --- | ---: | --- |
| Q0: methods AND (healthcare OR patient records) | **14,701** | Generic starting point |
| Q1: methods AND patient records | **2,871** | Superseded 0.1 pilot; corrected 0.2 draft needs a new run |
| Q2-T: Q1 AND temporal terms | **222** | Optional temporal reading view |
| Q2-M: Q1 AND medication/allergy terms | **385** | Optional medication reading view |
| Q3: Q1 AND both thematic blocks | **29** | Very narrow title spot-check, not an inclusion gate |

These are **PubMed displayed hit counts from the superseded 6 October pilot**, not unique eligible papers, screening exclusions or Scopus results. The exact submitted strings, date bounds, limits and caveats appear in the [PubMed pilot](#pubmed-pilot). A 10 October Elicit spot-check exposed an overlapping term in the pilot Q1; see the [amendment](#10-october-2026-query-amendment). These counts must not be presented as yields of the revised query. Q0 to Q1 describes scope refinement; Q1 to included studies requires actual screening. A paper can be scientifically relevant even if Q3 misses it.

The [bibliography](../literature.md) and [individual reading notes](../papers/TEMPLATE.md) contain citations and paper-level analyses. This document explains why each was examined and what must still be verified; it does not retrospectively manufacture search provenance.

## Contents

- [Search strategy and all query families](#search-strategy)
- [Exact PubMed pilot queries and measured totals](#pubmed-pilot)
- [Rationale and conceptual route for every analysed paper](#paper-route-register)
- [Review protocol and eligibility criteria](#review-protocol)
- [PRISMA diagram and count ledger](#prisma-selection-flow)
- [Search execution register](#search-execution-log)
- [Screening and eligibility register](#screening-log)
- [Evidence synthesis and thesis positioning](#evidence-synthesis)
- [Work plan](#work-plan)

## Search strategy

Version 0.2-draft, amended 10 October 2026 to remove a duplicated broad term from the patient-record block. First drafted 28 September 2026; explanation and platform pairs expanded 30 September 2026. The eligibility scope is unchanged. **The PubMed Q0/Q1 pilot was executed on 6 October 2026 with the superseded 0.1 query; a limited-window 0.2 Elicit spot-check followed on 10 October. A direct revised PubMed Q0/Q1 pilot with a 10 October cutoff was executed on 13 October; Scopus/other formal-source completion and confirmed eligibility remain pending.** This replaces article-by-article keyword suggestions as the review's canonical search design. Exact executed syntax and counts are in the [PubMed pilot record](#pubmed-pilot) and [search log](#search-execution-log).

### Reading the funnel

There are two distinct kinds of narrowing:

1. **Develop the search:** pilot a broad query Q0, then focus on patient records in Q1. Inspect the difference, justify refinements and freeze the actual source-specific queries before the formal review runs.
2. **Select the evidence:** execute the frozen core query, preserve its results, remove duplicates and apply the eligibility criteria to titles/abstracts and full texts. These actual record/report decisions supply the PRISMA counts.

PRISMA reports the selection process; it does not require a series of progressively narrower queries. Q0 is our proposed exploratory step. The [PRISMA flow and screenshot mapping](#mapping-to-the-supplied-prisma-image) explain where formal records enter the diagram.

```mermaid
flowchart TD
    Q0["Q0 broad pilot: methods in healthcare or patient records"] --> Q1["Q1 focused pilot: the same methods in patient records"]
    Q1 --> F["Document refinements and freeze the formal queries"]
    F --> R["Execute formal searches and preserve complete exports"]
    R --> D["Deduplicate records"]
    D --> A["Screen titles and abstracts"]
    A --> T["Retrieve reports and assess full-text eligibility"]
    T --> I["Included studies and evidence synthesis"]
    Q1 -.-> QT["Q2-T: optional temporal view"]
    Q1 -.-> QM["Q2-M: optional medication view"]
```

This diagram explains the database route. The superseded 0.1 PubMed pilot observed Q0 = **14,701** hits and Q1 = **2,871** hits with the same 2018-2026 publication-date bounds. These are displayed search totals, not exported or screened records; both queries must be rerun after the [0.2 amendment](#10-october-2026-query-amendment). The [pilot record](#pubmed-pilot) also reports optional temporal and medication views. Citation searches and previously identified candidates have a separately documented supplementary route in the full [PRISMA working flow](#prisma-selection-flow). Q2 views do not gate inclusion.

| Stage | Question answered | What changes? | Role in this review |
| --- | --- | --- | --- |
| Q0: `M AND (H OR P)` | Which language-model, retrieval and query approaches address healthcare information? | Broad healthcare terms or patient-record terms can satisfy the context block | Exploratory pilot; discover vocabulary and noise |
| Q1: `M AND P` | Which of those approaches work with patient-specific records? | Require the patient-record context; keep the same method alternatives | Focused pilot, then proposed formal core search after freezing |
| Q2-T: `Q1 AND T` | Which Q1 records explicitly mention temporal concepts? | Add a temporal concept block | Optional thematic view |
| Q2-M: `Q1 AND S` | Which Q1 records explicitly mention medication/allergy concepts? | Add a medication/allergy block | Optional thematic view |
| Eligibility screening | Which retrieved studies actually meet C1-C6? | Assess the content of records and reports against the protocol | Determines final inclusion and exclusion reasons |

The study set follows the research question and eligibility criteria. The goal is not to construct a query whose final results are exactly P01-P04, or to reduce results until a preferred number of papers remains.

### 1. General concepts

The search begins with methods for clinical information tasks, then focuses on patient records. A general query should find alternatives to the proposed solution, including approaches without RAG or agents.

| Block | Meaning | Draft terms |
| --- | --- | --- |
| M | Models, retrieval and relevant query methods | "large language model*", "language model*", LLM, LLMs, "retrieval augmented generation", "retrieval-augmented generation", "question answering", "text-to-SQL", "text to SQL", "information retrieval", "text summar*", "clinical summar*", "tool use", "tool-use", "code generation" |
| H | Broad healthcare context | clinical, medical, biomedical, healthcare, pharmacology |
| P | Patient-record context | "electronic health record*", "electronic medical record*", EHR, EHRs, EMR, EMRs, "clinical record*", "clinical note*", "patient record*", "patient histor*", "clinical document*", "discharge summar*" |
| T | Time | longitudinal, temporal, timeline*, "time aware", "multi visit", "medication history" |
| S | Medication/allergy focus | medication*, drug*, prescription*, allerg*, "medication reconciliation", "drug interaction*" |

Including question answering, retrieval, summarization and tool/code terms in M preserves relevant non-LLM methods and benchmark comparators admitted by C2. This broadens the method family deliberately; it does not imply that every QA paper is eligible. Terms and acronyms need pilot inspection for false positives and missed terminology.

### 2. Broad query and refinement

**Q0: M AND (H OR P), broad exploratory query.** This is the generic starting query for this thesis: methods for clinical information tasks, before requiring patient-specific records. It is not intended to retrieve every application of AI in medicine. A database-neutral expanded version is:

```text
("large language model*" OR "language model*" OR LLM OR LLMs
 OR "retrieval augmented generation" OR "retrieval-augmented generation"
 OR "question answering" OR "text-to-SQL" OR "text to SQL"
 OR "information retrieval" OR "text summar*" OR "clinical summar*"
 OR "tool use" OR "tool-use" OR "code generation")
AND
(clinical OR medical OR biomedical OR healthcare OR pharmacology
 OR "electronic health record*" OR "electronic medical record*"
 OR EHR OR EHRs OR EMR OR EMRs OR "clinical record*" OR "clinical note*"
 OR "patient record*" OR "patient histor*" OR "clinical document*"
 OR "discharge summar*")
```

**Q1: M AND P, proposed core-review query.** Require the P context block while retaining the entire M block. General medical-knowledge work can still match patient-record terms, so this focuses retrieval rather than proving eligibility. Pilot Q0 and Q1 with the same database, fields and limits. The full database-neutral Q1 is:

```text
("large language model*" OR "language model*" OR LLM OR LLMs
 OR "retrieval augmented generation" OR "retrieval-augmented generation"
 OR "question answering" OR "text-to-SQL" OR "text to SQL"
 OR "information retrieval" OR "text summar*" OR "clinical summar*"
 OR "tool use" OR "tool-use" OR "code generation")
AND
("electronic health record*" OR "electronic medical record*"
 OR EHR OR EHRs OR EMR OR EMRs OR "clinical record*" OR "clinical note*"
 OR "patient record*" OR "patient histor*" OR "clinical document*"
 OR "discharge summar*")
```

**What exactly narrowed?** In Q0, `clinical`, `medical`, `biomedical`, `healthcare` or `pharmacology` can satisfy the context requirement without any patient-record term. Q1 removes that alternative: a record must now match P. `OR` joins alternatives within each block; `AND` requires both blocks. Asterisks express word variants subject to the database's syntax.

For the same database snapshot, unchanged method/P blocks, fields and filters, every Q1 match should also match Q0: `Q1 = M AND P` implies `Q0 = M AND (H OR P)`. Check this in the pilot rather than assuming displayed totals prove it. Updates to the index or different platform translations can change the observed relationship. Counts across different databases are not nested sets.

The paired strings below are the revised 0.2 drafts and have **not** been executed as written. The 6 October PubMed pilot used the 0.1 expressions with `"clinical summar*"` also in P and the end date updated to `2026/10/06`; see the [exact executed queries](#exact-pubmed-queries). They do not reconstruct how the existing references were originally found. Preserve the old references' exploratory provenance.

**Q2-T = Q1 AND T** and **Q2-M = Q1 AND S** provide focused views of temporal and medication-related work. They are not consecutive requirements: a temporal summarization paper need not mention drugs, and a structured medication question need not use the word longitudinal. Their union is not the definition of all eligible work. Eligible Q1 results outside both views remain eligible.

The intended path is therefore **broad Q0 exploration -> documented Q1 scope refinement -> deduplication -> title/abstract screening -> full-text eligibility -> included studies**, with Q2 views helping thematic analysis. Query refinement happens before the formal set is frozen; screening narrows actual records afterwards. Report pilot hit differences separately from PRISMA exclusion counts.

Do not add `synthetic`, `Portuguese`, `agent`, `RAG`, `longitudinal` and `drug interaction` as simultaneous mandatory terms. That would omit important comparators and could manufacture an apparent gap. Likewise, do not use broad `NOT image`/`NOT multimodal` exclusions: assess the eligible text/structured component during screening.

### 3. Draft platform translations of Q0 and Q1

#### 3.1 Scopus Advanced Search

Use title/abstract/keywords and identical publication-year limits for the two pilot runs. These are drafts for interface validation, not executed searches.

**Q0 - generic healthcare-information pilot:**

```text
TITLE-ABS-KEY(
  ("large language model*" OR "language model*" OR LLM OR LLMs
   OR "retrieval augmented generation" OR "retrieval-augmented generation"
   OR "question answering" OR "text-to-SQL" OR "text to SQL"
   OR "information retrieval" OR "text summar*" OR "clinical summar*"
   OR "tool use" OR "tool-use" OR "code generation")
  AND
  (clinical OR medical OR biomedical OR healthcare OR pharmacology
   OR "electronic health record*" OR "electronic medical record*"
   OR EHR OR EHRs OR EMR OR EMRs OR "clinical record*" OR "clinical note*"
   OR "patient record*" OR "patient histor*" OR "clinical document*"
   OR "discharge summar*")
)
AND PUBYEAR > 2017 AND PUBYEAR < 2027
```

**Q1 - patient-record pilot and proposed formal core query:**

```text
TITLE-ABS-KEY(
  ("large language model*" OR "language model*" OR LLM OR LLMs
   OR "retrieval augmented generation" OR "retrieval-augmented generation"
   OR "question answering" OR "text-to-SQL" OR "text to SQL"
   OR "information retrieval" OR "text summar*" OR "clinical summar*"
   OR "tool use" OR "tool-use" OR "code generation")
  AND
  ("electronic health record*" OR "electronic medical record*"
   OR EHR OR EHRs OR EMR OR EMRs OR "clinical record*" OR "clinical note*"
   OR "patient record*" OR "patient histor*" OR "clinical document*"
   OR "discharge summar*")
)
AND PUBYEAR > 2017 AND PUBYEAR < 2027
```

The upper year is drafted for a 2026 run; update it when running later. Record the actual search date, inspect online-first/future-dated records against the protocol, and do not confuse a publication-year limit with the date the search was executed. See the [official Scopus field guide](https://dev.elsevier.com/sc_search_tips.html).

#### 3.2 PubMed

Use title/abstract plus the EHR subject heading. The full P block, including the MeSH alternative, is identical in Q0 and Q1; otherwise the intended nesting would not be preserved. The following strings retain the v0.2 drafting example. A normalised version with end date 10 October was executed in the [13 October direct-source pilot](#direct-pubmed-v02-pilot-13-october-2026). The [6 October pilot](#pubmed-pilot) used v0.1 with a different end date.

**Q0 - generic healthcare-information pilot:**

```text
("large language model*"[tiab] OR "language model*"[tiab]
 OR LLM[tiab] OR LLMs[tiab]
 OR "retrieval augmented generation"[tiab]
 OR "retrieval-augmented generation"[tiab]
 OR "question answering"[tiab] OR "text-to-SQL"[tiab] OR "text to SQL"[tiab]
 OR "information retrieval"[tiab] OR "text summar*"[tiab] OR "clinical summar*"[tiab]
 OR "tool use"[tiab] OR "tool-use"[tiab] OR "code generation"[tiab])
AND
(clinical[tiab] OR medical[tiab] OR biomedical[tiab]
 OR healthcare[tiab] OR pharmacology[tiab]
 OR "Electronic Health Records"[Mesh]
 OR "electronic health record*"[tiab] OR "electronic medical record*"[tiab]
 OR EHR[tiab] OR EHRs[tiab] OR EMR[tiab] OR EMRs[tiab]
 OR "clinical record*"[tiab] OR "clinical note*"[tiab]
 OR "patient record*"[tiab] OR "patient histor*"[tiab]
 OR "clinical document*"[tiab] OR "discharge summar*"[tiab])
AND ("2018/01/01"[Date - Publication] : "2026/09/30"[Date - Publication])
```

**Q1 - patient-record pilot and proposed formal core query:**

```text
("large language model*"[tiab] OR "language model*"[tiab]
 OR LLM[tiab] OR LLMs[tiab]
 OR "retrieval augmented generation"[tiab]
 OR "retrieval-augmented generation"[tiab]
 OR "question answering"[tiab] OR "text-to-SQL"[tiab] OR "text to SQL"[tiab]
 OR "information retrieval"[tiab] OR "text summar*"[tiab] OR "clinical summar*"[tiab]
 OR "tool use"[tiab] OR "tool-use"[tiab] OR "code generation"[tiab])
AND
("Electronic Health Records"[Mesh]
 OR "electronic health record*"[tiab] OR "electronic medical record*"[tiab]
 OR EHR[tiab] OR EHRs[tiab] OR EMR[tiab] OR EMRs[tiab]
 OR "clinical record*"[tiab] OR "clinical note*"[tiab]
 OR "patient record*"[tiab] OR "patient histor*"[tiab]
 OR "clinical document*"[tiab] OR "discharge summar*"[tiab])
AND ("2018/01/01"[Date - Publication] : "2026/09/30"[Date - Publication])
```

The end date `2026/09/30` above is a drafting example, **not the pilot's search date**. The 0.1 pilot used `2026/10/06` in both queries; the exact historical strings remain below. The earlier unexecuted draft used `2026/09/28`. Before a formal run, inspect Search Details and phrase warnings and document any changes. The controlled-vocabulary term intentionally supplements the text terms and therefore is not an identical field translation of Scopus. [PubMed search help](https://pubmed.ncbi.nlm.nih.gov/help/) explains field tags, phrases and wildcards.

#### 3.3 Other sources

**IEEE Xplore / ACM Digital Library:** use the same M AND P concepts with their advanced-search title, abstract and keyword/metadata controls, subject to interface limits. Exact platform syntax remains pending interface validation; the neutral expression is not labelled as a tested command. Log every split query if term limits require several runs, preserve OR coverage, and deduplicate their combined exports. Do not silently drop concepts or use full text for one source while claiming the same fields across all sources.

**ACL Anthology and citation searching:** log each targeted query and its search mechanism as a supplementary route. A web `site:` search does not establish complete Anthology coverage. Citation searches require a seed, direction, source and date. Confirm each candidate in its primary publication record.

### 4. Supporting searches

These maintain background for the dissertation without forcing it into the core patient-record evidence set. No date floor is imposed on foundational background searches; record the actual limits. These are conceptual drafts, requiring platform translation.

| ID | Strand | Draft expression |
| --- | --- | --- |
| BG-R | RAG and agent foundations | ("retrieval augmented generation" OR "retrieval-augmented generation" OR "tool use") AND ("language model*" OR agent*) |
| BG-E | Evidence/citation evaluation | ("language model*" OR "retrieval augmented generation") AND (citation* OR attribution OR faithfulness OR factuality OR abstention) |
| BG-D | Synthetic clinical data | ("synthetic patient*" OR "synthetic clinical note*" OR "synthetic electronic health record*" OR Synthea) AND (longitudinal OR generation OR validation) |
| BG-M | Medication and allergy methods/resources | ("drug interaction*" OR "drug allerg*" OR "medication reconciliation" OR "allergy reconciliation") AND ("clinical decision support" OR "natural language processing" OR "language model*" OR "electronic health record*") |
| BG-P | Portuguese clinical language | (Portuguese OR "European Portuguese" OR "Brazilian Portuguese") AND ("clinical note*" OR "clinical text" OR "electronic health record*") |

Store background searches separately from formal core totals. A potentially eligible core study found here can enter through a documented supplementary route and the same eligibility criteria.

### 5. Seed sensitivity and freeze rule

The existing [seed register](#paper-route-register) records conceptual relevance only. P02-P04 should be checked during the pilot because they cover distinct eligible approaches. P01 plausibly belongs in Q0/BG-R, but need not enter Q1. No current seed has a verified hit under these queries.

For each seed check, record `indexed?`, `returned by exact run?`, and `if not, why?`. Check source coverage, terminology, fields and filters before changing terms. Change a query for a justified conceptual omission, not by adding a paper title or authors merely to retrieve a favourite. A title lookup may verify coverage but does not prove the general query retrieved it.

Freeze the source roster, limits and Q1 version after the pilot. Preserve the frozen strings in each run block and export all formal hits. Subsequent refinements require an amendment and, where relevant, a rerun. The final set is determined by eligibility, not a target number of papers.

### 6. Relating the existing papers to the search

| Existing note | Conceptual role | What must still be verified |
| --- | --- | --- |
| P01 MedRAG | Q0 or BG-R background candidate: general medical-knowledge retrieval/QA | Source indexing and exact-run retrieval; core eligibility cannot be assumed |
| P02 longitudinal summarization | Q1 core candidate; potentially relevant to Q2-T | Indexing, returned record and eligibility against C1-C6 |
| P03 TIMER | Q1 core candidate; potentially relevant to Q2-T | Indexing, returned record and eligibility against C1-C6 |
| P04 EHRAgent | Q1 core candidate through structured patient-record questions and tools | Indexing, returned record and eligibility; temporal/medication terms need not be mandatory |

These are expected conceptual relationships, not observed query hits or final inclusion decisions. If a paper is missed, check source coverage and the reason before changing the query. A justified new synonym should represent the concept across studies; do not insert authors, paper titles or system names solely to recover preferred articles. An eligible seed absent from the general search can still be considered through a documented supplementary route.

### 7. Explaining the plan to supervisors

Suggested wording **after the exploratory PubMed pilot and before formal screening**:

> On 6 October 2026, a PubMed vocabulary pilot returned 14,701 displayed hits for broad Q0 and 2,871 for Q1. A later spot-check showed that the old Q1 could retrieve unrelated cardiology trials because `clinical summar*` appeared in both its method and patient-record blocks. We have corrected the draft and will rerun both searches before reporting a defensible broad-to-focused comparison. These old numbers are retained as an audit trail, not PRISMA counts or yields of the corrected query. The final set will come from exported, deduplicated and screened records. Previously identified papers still need retrieval and eligibility checks.

After formal execution, add the actual sources, dates, query versions, exported counts and decisions from the [search log](#search-execution-log). Do not write that Q0 retrieved the existing papers unless the recorded run demonstrates it. The [pilot comparison record](#q0q1-pilot-comparison) separates query refinement from PRISMA exclusions.

### 10 October 2026 query amendment

An Elicit PubMed-only keyword search using the 0.1 Q1 syntax and the 2018-01-01 to 2022-12-31 date window displayed **363 of 363** results. Its first visible results included drug trials on mavacamten, angiotensin–neprilysin inhibition and dapagliflozin, which are outside the review question. The [mavacamten PubMed abstract](https://pubmed.ncbi.nlm.nih.gov/32871100/) contains “Questionnaire-Clinical Summary Score” but no patient-record AI method. The 0.1 query put `"clinical summar*"` in **both** M and P, allowing that clinical outcome phrase to satisfy both concept blocks. This is a query-design defect; Elicit's displayed result alone does not establish how its backend parsed every field or term.

After removing that term from P and rerunning the same PubMed-only Elicit window, the interface displayed **216 of 216** results (10 October 2026 screenshot). The 147-hit difference is a **query-revision effect**, not a PRISMA screening exclusion. The first visible result, on automated EHR diagnosis in traditional Chinese medicine, uses EHR terminology but still requires title/abstract screening against the thesis criteria. Elicit also displayed “Removed before screening (4)”; its reason has not yet been inspected via “View” and must not be labelled as duplicates or another exclusion category without that check. The “All papers” total mixes this search with older Elicit tabs and is not a formal identification count.

Version **0.2 draft** removes `"clinical summar*"` from P in the database-neutral, Scopus and PubMed draft queries above. It remains in M as a summarisation-method candidate, but P now requires an actual EHR/clinical-note/patient-record term (or PubMed's EHR MeSH heading). The 6 October submitted strings and counts below are preserved exactly as historical 0.1 evidence; they are **superseded for the proposed formal core search**. The Elicit 363 is an exploratory retrieved count, not a PRISMA screened or included count. Do not add the old Elicit result tabs to a formal set merely to preserve their totals.

The corrected direct Q0/Q1 count and four-seed sensitivity pilot were subsequently executed on 13 October, with query translations archived below. Further relevance/coverage validation and formal-source completion remain needed; the corrected pilot does not retrospectively validate all Elicit source memberships. Record the actual query, execution date, platform, complete retrieved/exported totals and duplicates before any PRISMA flow is populated. If Elicit caps a result list at 1,000, partition the *corrected* search into non-overlapping publication-date windows and reconcile duplicates; the displayed 363-window count needs no further split.

### Elicit CSV export audit, 10 October 2026

The user supplied five CSV exports. They are cumulative review snapshots, **not exports restricted to the active search tab**. The `Found in` column preserves the exact query and permits recovery of the four corrected Q1 windows. Do not concatenate these five files: earlier records would be counted repeatedly.

| Supplied filename | Parsed data rows | Contents |
| --- | ---: | --- |
| `Elicit 1.csv` | 1,000 | Initial semantic-question search |
| `Q1_2018-2022.csv.csv` | 1,216 | Semantic search plus the 216-record Q1 window |
| `Q1_2023-2024.csv.csv` | 1,806 | Previous searches plus the 590-record Q1 window |
| `Q1_2025.csv` | 3,646 | All four Q1 windows plus the semantic search |
| `Q1_2026.csv` | 3,646 | Byte-identical to `Q1_2025.csv`; use one snapshot only |

Both final snapshots have SHA-256 `bb83b6604999e3fe` as their first 16 hexadecimal characters. Parsed counts below come from the latest snapshot's `Found in` values, not from its filename or the `Year` column.

| Corrected Q1 publication-date window | Source rows |
| --- | ---: |
| 2018-01-01 to 2022-12-31 | 216 |
| 2023-01-01 to 2024-12-31 | 590 |
| 2025-01-01 to 2025-12-31 | 865 |
| 2026-01-01 to 2026-10-10 | 975 |
| Total Q1 source occurrences | **2,646** |

There are **2,489 distinct nonempty Paper IDs** in Q1: 157 IDs occur twice across date windows, yielding 157 repeated source occurrences. Two additional pairs with different IDs share the same normalized DOI and title: `10.1186/s12911-024-02554-8` and `10.1101/2024.08.11.24311828`. They require report-level confirmation before a final deduplicated count is assigned. Normalized-title matching also reveals candidate preprint/journal-version pairs; these must not all be collapsed automatically into a single report or study.

The complete snapshot contains **3,334 distinct Paper IDs**, reconciling the screenshot's “All papers” count. That collection includes the initial 1,000-record semantic search as well as Q1, and therefore does not define the Q1 review set. The two-year 2025–2026 trial search returned 1,762 displayed hits, whereas the separate windows total 1,840 source occurrences; query-window overlap/version mapping and the index need reconciliation before calling either figure a unique-record total.

The CSV `Status` value “Screened” is an Elicit export label, **not evidence that the thesis eligibility criteria have been assessed**. There are 19 Q1 source occurrences carrying “No abstract or full text”; across the complete snapshot, 17 distinct IDs carry that reason, matching the screenshot's pre-screening removal total. These access flags are not automatically thesis exclusions: seek an abstract or report and record retrieval outcomes before assigning a protocol decision. UI duplicate links/reasons are blank in the provided exports, so the 157 repeated occurrences were identified independently by Paper ID.

The exported `Year` falls outside the assigned window in 390 Q1 occurrences (3, 43, 160 and 184 respectively). Do not delete them using that field alone. For example, Elicit labels the Merlin journal record 2024, but its DOI `10.1038/s41586-026-10181-8` identifies a [2026 Nature publication in PubMed](https://pubmed.ncbi.nlm.nih.gov/41781626/); the export has a separate 2024 preprint record. Verify publication versions and dates in primary records, retain search provenance, and apply the eligibility protocol to each report.

Next action: recover Q1 by its four exact `Found in` strings from one final snapshot, preserve the semantic search as exploratory evidence, retain all source memberships during ID deduplication, review DOI/version candidates, and define the screening criteria before assessing abstracts. The exported files remain at the user-supplied Desktop paths; no original file was overwritten. These audited source counts still do not establish included studies or validated source-wide PubMed coverage.

### Abstract screening export audit

The supplied `Q1_all_periods_before_screening.csv` contains only the four Q1 windows: 2,646 source occurrences, 2,489 distinct Paper IDs and 17 distinct records carrying an access flag. The later `Q1_abstract_screening_results.csv` contains **2,472 rows with distinct Paper IDs**, reconciling 2,489 minus 17. It records Elicit's completed **abstract-only, AI-assisted** screening, not student-confirmed decisions or final review inclusion.

| Automated abstract outcome | Records |
| --- | ---: |
| Include / retain for further assessment | **1,399** |
| Exclude / proposed exclusion | **1,073** |
| Total evaluated | **2,472** |

Of the retained records, **210 have at least one criterion marked `maybe`**; none has a criterion marked `no`. All 1,399 therefore require subsequent eligibility verification, including explicit handling of uncertainty. The export's relevance rating is not a validated quality score or a substitute for eligibility decisions. Do not reduce the set by keeping only the highest 80/150 ratings.

A targeted audit of the export's decisions and explanations found:

- P02 (*Large Language Models with Temporal Reasoning for Longitudinal Clinical Summarization and Prediction*), P03 TIMER, P04 EHRAgent and LongHealth are retained. This is a limited seed spot-check, not evidence of complete search sensitivity.
- The `Target Task` explanations sometimes treat standalone classification, staging, phenotyping or entity extraction as information retrieval/QA. Examples include TNM staging and discharge-diagnosis prediction; these are candidates for decision review, not validated conclusions about the full papers. The existing protocol places standalone extraction in background unless an eligible record-understanding task is evaluated. An explanation of predicted outcomes does not automatically establish a separate eligible task.
- Several language exclusions infer full-text language from the title, journal or brackets rather than verified report metadata/text. Four records have `Language` as their primary exported exclusion reason. Verify them and route unknown full-text language to manual checking; corpus language is not the report's reading language.
- The CogStack record is excluded using a 2017 preprint date although its supplied DOI points to a later journal report. Verify which report/version is being assessed before assigning a date exclusion; other criteria also need checking.

Recommended clarification of `Target Task`, **pending user application and another pilot**:

```text
Does the study evaluate at least one of the following tasks using patient-specific clinical records: answering clinical questions, summarizing records, retrieving evidence to answer patient-specific clinical questions, reconciling records, or reviewing medication/allergy information? Standalone entity extraction, coding, staging, phenotyping/classification, registry data abstraction or outcome prediction does not qualify merely because it extracts information from EHRs. Retain a study if it separately evaluates an eligible task. If the abstract provides insufficient information, mark the criterion as uncertain for full-text verification.
```

Recommended clarification of `Language`, **pending user application**:

```text
Is the report's full text written in English or Portuguese? Assess the language of the report, not the patient data, prompts or corpus. Do not require open access. If full-text language is not established by reliable metadata or the text itself, mark it as uncertain for manual verification rather than excluding it solely from the title or journal name.
```

Save the original automated export, review a sample of retained/excluded/uncertain decisions against these existing scope boundaries, and record any clarified wording and rerun as an amendment. Keep task/period/language uncertainty pending where the abstract is insufficient. Proceed to full-text assessment after that check; the desired 100–150 in-depth readings is a workload-planning target, not an eligibility rule. Proposed exclusion reasons from this export have not yet populated final PRISMA exclusion counts.

### Full-text screening export audit

The supplied `Q1_full_text_screening_results.csv` contains **1,399 rows and distinct Paper IDs**, including the unavailable reports. Its exported `Screening judgement` values are 655 `Include` and 744 `Exclude`, but these must be reconciled with the UI and retrieval status:

| Export interpretation | Records |
| --- | ---: |
| AI-retained after full-text screening | **655** |
| Screened, then excluded by Elicit's current settings | **40** |
| Not screened because full text was unavailable to Elicit | **704** |
| Total candidates from abstract screening | **1,399** |

The 704 unavailable reports have `Exclusion reason = Full text not available`; their criterion cells are exported as `no` across all nine criteria. Those cells are missing-access placeholders, **not assessed failures of language, date, method or task eligibility**. Do not report 744 assessed full-text exclusions or assume these articles cannot be retrieved elsewhere. Record further retrieval attempts separately.

Among the 40 screened exclusions, **19 have at least one `no` criterion and 21 have only `yes`/`maybe` criteria**. The screenshot's “Exclude all” setting for Maybe papers explains the latter group. These 21 uncertain decisions require manual/full-text verification before becoming confirmed exclusions; do not equate uncertainty with established ineligibility. P02, TIMER, EHRAgent and LongHealth remain `Include` in the full-text export. That limited spot-check is not a validation of all 655 decisions.

Next: retain the full export as an audit trail, flag the 704 access cases and 21 uncertainty-only exclusions for follow-up, and configure extraction for the 655 currently retained candidates. Record any later reinstatements and how Elicit's report-limited subset is chosen; automated retention and a final included-study set remain distinct.

### Data extraction export audit

The supplied `Q1_data_extraction_results.csv` contains **655 rows with distinct Paper IDs** and the nine configured extraction fields: Main findings, Outcome measured, Study design, System and method, Data and availability, Temporal reasoning, Medication and allergy support, Ontologies and knowledge representation, and Evidence and limitations. All nine fields are populated for every record; populated text and `Not reported` answers do not establish factual accuracy or complete reporting.

The export also preserves supporting quotes, tables and reasoning in separate columns. Some answer cells contain appended evidence-label text rather than usable page/section citations; retain those source-support columns and verify numerical claims against the report before incorporating them into the thesis. The P02/TIMER/EHRAgent/LongHealth extraction rows are present. This check concerns structure and a limited sample, not validation of all 655 paper analyses.

The synthesis should distinguish general EHR extraction/classification or ambient documentation from the thesis's physician-facing record-understanding task. Focus the initial thematic report on patient-record QA/summarization, temporal reasoning, narrative/structured reconciliation, medication/allergy support, and ontologies/knowledge representation. Keep technical metrics separate from demonstrated clinician benefit, and synthetic patient histories separate from generated questions over real records. A feature marked `Not reported` is a reporting observation, not proof that no system provides it or that the thesis is novel.

Preserve the full extraction export before report generation. The Elicit UI previously indicated a report limited to **80 sources**; record the actual selected-source list and selection mechanism when generating the report rather than implying that a report necessarily synthesizes all 655. The report remains a provisional synthesis awaiting source verification and student critical appraisal.

### Generated report assessment and raw evidence preservation

The committed raw inputs are in [`elicit_files/`](../../elicit_files/). They are consultation evidence and were not modified. The [separate critical report assessment](../investigations/003-elicit-report-assessment.md) matches the PDF's 80 distinct DOI links to 80 extraction rows and records the exact source register, original-source checks, limitations and reading priorities. The report subset contains 69 records labelled 2026, whereas the extraction contains 154/655 labelled 2026. Its selection mechanism is not recorded; report membership must not be treated as final eligibility or an exhaustive state of the art.

P02, TIMER, EHRAgent and LongHealth are retained and extracted but absent from those 80 report DOIs. Restore their task-specific evidence in the derived synthesis. Related preprint/journal reports, opaque Markdown citations, broad architectural claims and differing evaluation denominators require reconciliation before thesis use. The 655 automated retentions, the 80 report sources and the final manually confirmed study set are separate quantities. No source-selection or manual-reading provenance was rewritten to fit the report.

### Offline continuation and current investigation status, 13 October 2026

The [offline audit](../investigations/003-elicit-report-assessment.md#offline-follow-up-on-13-october-2026) reproduces export counts/hashes, records a 13-record diagnostic calibration, distinguishes automated from confirmed decisions, and recovers an existing access-limited longitudinal report. No Elicit rerun or subscription is required. Earlier wording recommending interface reruns is historical; clarified criteria can now be assessed offline without rewriting the raw exports.

The [accepted scope synthesis](../investigations/004-approved-scope-and-comparative-synthesis.md), [sample-based data assessment](../investigations/001-longitudinal-data.md), [Portuguese sources](../investigations/002-semantic-medication-sources.md) and [14-case evaluation specification](../evaluation.md) complete the current bounded resource/design investigations. They do not complete eligibility/appraisal of every search result or a model experiment.

### Direct PubMed v0.2 pilot, 13 October 2026

Executed directly through NCBI E-utilities, without Elicit. Publication bounds were 1 January 2018 through **10 October 2026**, chosen to match the endpoint of the supplied Elicit windows. Execution occurred on 13 October, Europe/Lisbon; clock time was not captured. These are exploratory source/query checks, not frozen formal identification or final screening results.

Endpoint: `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi`, `db=pubmed`, `retmode=json`, `retstart=0`, `retmax=20` for Q0/Q1; PubMed default ordering, no additional language/type filters. The seed checks requested `retmax=50` and returned four IDs. The executed queries below were whitespace-normalised from the v0.2 draft, with only the end date changed. Inspectable `querytranslation` fields and returned sample IDs are recorded below.

| Run ID | Total matches | IDs returned | Meaning |
| --- | ---: | ---: | --- |
| PUBMED-PILOT-20261013-Q0-V02 | 14,821 | 20 | Broad corrected count/sample pilot |
| PUBMED-PILOT-20261013-Q1-V02 | 2,493 | 20 | Corrected patient-record count/sample pilot |
| PUBMED-PILOT-20261013-SEED-INDEX | 4 | 4 | Exact DOI lookup of P02/P03/P04/P17 |
| PUBMED-PILOT-20261013-Q1-SEEDS | 4 | 4 | Intersection of the same DOI set with corrected Q1/date bounds |

#### Exact executed Q0

```text
("large language model*"[tiab] OR "language model*"[tiab] OR LLM[tiab] OR LLMs[tiab] OR "retrieval augmented generation"[tiab] OR "retrieval-augmented generation"[tiab] OR "question answering"[tiab] OR "text-to-SQL"[tiab] OR "text to SQL"[tiab] OR "information retrieval"[tiab] OR "text summar*"[tiab] OR "clinical summar*"[tiab] OR "tool use"[tiab] OR "tool-use"[tiab] OR "code generation"[tiab]) AND (clinical[tiab] OR medical[tiab] OR biomedical[tiab] OR healthcare[tiab] OR pharmacology[tiab] OR "Electronic Health Records"[Mesh] OR "electronic health record*"[tiab] OR "electronic medical record*"[tiab] OR EHR[tiab] OR EHRs[tiab] OR EMR[tiab] OR EMRs[tiab] OR "clinical record*"[tiab] OR "clinical note*"[tiab] OR "patient record*"[tiab] OR "patient histor*"[tiab] OR "clinical document*"[tiab] OR "discharge summar*"[tiab]) AND ("2018/01/01"[Date - Publication] : "2026/10/10"[Date - Publication])
```

#### Exact executed Q1

```text
("large language model*"[tiab] OR "language model*"[tiab] OR LLM[tiab] OR LLMs[tiab] OR "retrieval augmented generation"[tiab] OR "retrieval-augmented generation"[tiab] OR "question answering"[tiab] OR "text-to-SQL"[tiab] OR "text to SQL"[tiab] OR "information retrieval"[tiab] OR "text summar*"[tiab] OR "clinical summar*"[tiab] OR "tool use"[tiab] OR "tool-use"[tiab] OR "code generation"[tiab]) AND ("Electronic Health Records"[Mesh] OR "electronic health record*"[tiab] OR "electronic medical record*"[tiab] OR EHR[tiab] OR EHRs[tiab] OR EMR[tiab] OR EMRs[tiab] OR "clinical record*"[tiab] OR "clinical note*"[tiab] OR "patient record*"[tiab] OR "patient histor*"[tiab] OR "clinical document*"[tiab] OR "discharge summar*"[tiab]) AND ("2018/01/01"[Date - Publication] : "2026/10/10"[Date - Publication])
```

#### Seed query and verified membership

```text
(10.18653/v1/2025.findings-emnlp.1128[AID] OR 10.1038/s41746-025-01965-9[AID] OR 10.18653/v1/2024.emnlp-main.1245[AID] OR 10.1007/s41666-025-00204-w[AID])
```

The intersection query was `(<exact Q1 above>) AND (<seed query above>)`. ESearch returned the same four IDs in both seed runs. ESummary was queried with `db=pubmed`, the union of the 20 Q1 sample IDs and these seed IDs, and `retmode=json`; it confirmed the exact title/DOI identities:

| Note | PMID | Verified DOI | In corrected Q1 |
| --- | --- | --- | --- |
| P02 | [41399802](https://pubmed.ncbi.nlm.nih.gov/41399802/) | `10.18653/v1/2025.findings-emnlp.1128` | Yes |
| P03 TIMER | [41006898](https://pubmed.ncbi.nlm.nih.gov/41006898/) | `10.1038/s41746-025-01965-9` | Yes |
| P04 EHRAgent | [40018366](https://pubmed.ncbi.nlm.nih.gov/40018366/) | `10.18653/v1/2024.emnlp-main.1245` | Yes |
| P17 LongHealth | [40726742](https://pubmed.ncbi.nlm.nih.gov/40726742/) | `10.1007/s41666-025-00204-w` | Yes |

This is four-seed sensitivity, not comprehensive search sensitivity or inclusion confirmation. No phrase/error-warning list was returned. PubMed normalises some spelling/hyphen alternatives into repeated equivalent branches; this is query translation, not a record exclusion.

#### Query translations and sampled IDs

**Q0 actual query translation:**

```text
("large language model*"[Title/Abstract] OR "language model*"[Title/Abstract] OR "LLM"[Title/Abstract] OR "LLMs"[Title/Abstract] OR "retrieval-augmented generation"[Title/Abstract] OR "retrieval-augmented generation"[Title/Abstract] OR "question answering"[Title/Abstract] OR "text to sql"[Title/Abstract] OR "text to sql"[Title/Abstract] OR "information retrieval"[Title/Abstract] OR "text summar*"[Title/Abstract] OR "clinical summar*"[Title/Abstract] OR "tool-use"[Title/Abstract] OR "tool-use"[Title/Abstract] OR "code generation"[Title/Abstract]) AND ("clinical"[Title/Abstract] OR "medical"[Title/Abstract] OR "biomedical"[Title/Abstract] OR "healthcare"[Title/Abstract] OR "pharmacology"[Title/Abstract] OR "Electronic Health Records"[MeSH Terms] OR "electronic health record*"[Title/Abstract] OR "electronic medical record*"[Title/Abstract] OR "EHR"[Title/Abstract] OR "EHRs"[Title/Abstract] OR "EMR"[Title/Abstract] OR "EMRs"[Title/Abstract] OR "clinical record*"[Title/Abstract] OR "clinical note*"[Title/Abstract] OR "patient record*"[Title/Abstract] OR "patient histor*"[Title/Abstract] OR "clinical document*"[Title/Abstract] OR "discharge summar*"[Title/Abstract]) AND 2018/01/01:2026/10/10[Date - Publication]
```

**Q0 returned sample PMIDs:** 42865521, 42864330, 42863903, 42863433, 42863432, 42862883, 42861246, 42861239, 42861221, 42860351, 42860282, 42859883, 42859563, 42859550, 42859266, 42859098, 42857748, 42857695, 42857616, 42857471.

**Q1 actual query translation:**

```text
("large language model*"[Title/Abstract] OR "language model*"[Title/Abstract] OR "LLM"[Title/Abstract] OR "LLMs"[Title/Abstract] OR "retrieval-augmented generation"[Title/Abstract] OR "retrieval-augmented generation"[Title/Abstract] OR "question answering"[Title/Abstract] OR "text to sql"[Title/Abstract] OR "text to sql"[Title/Abstract] OR "information retrieval"[Title/Abstract] OR "text summar*"[Title/Abstract] OR "clinical summar*"[Title/Abstract] OR "tool-use"[Title/Abstract] OR "tool-use"[Title/Abstract] OR "code generation"[Title/Abstract]) AND ("Electronic Health Records"[MeSH Terms] OR "electronic health record*"[Title/Abstract] OR "electronic medical record*"[Title/Abstract] OR "EHR"[Title/Abstract] OR "EHRs"[Title/Abstract] OR "EMR"[Title/Abstract] OR "EMRs"[Title/Abstract] OR "clinical record*"[Title/Abstract] OR "clinical note*"[Title/Abstract] OR "patient record*"[Title/Abstract] OR "patient histor*"[Title/Abstract] OR "clinical document*"[Title/Abstract] OR "discharge summar*"[Title/Abstract]) AND 2018/01/01:2026/10/10[Date - Publication]
```

**Q1 returned sample PMIDs:** 42863433, 42857748, 42856947, 42856654, 42855592, 42853293, 42852445, 42850622, 42849028, 42846468, 42845517, 42842937, 42842900, 42837528, 42835900, 42835277, 42832766, 42832687, 42828363, 42828300.

Inspected the first five Q1 titles via ESummary: a diagnostic-model review (42863433), RxReduce deprescribing (42857748), a hepatocellular-carcinoma review (42856947), immunodeficiency diagnosis from patient-described symptoms (42856654), and pneumatic-retinopexy identification (42855592). These titles illustrate that a record/method query still retrieves reviews and potentially non-eligible tasks. No title-only eligibility decisions were assigned.

The Q1 count of 2,493 is numerically close to the 2,489 Elicit Paper IDs but does not establish identical sets. Query translation, platform behaviour, execution/index date, identifiers and report versions still require record-level matching. The old v0.1 Q1 count of 2,871 and these v0.2 counts cannot be subtracted into a screening exclusion count. Only sample IDs/metadata were retrieved: no complete bibliographic export or final PRISMA count is claimed.

#### Response checksums

| Response | SHA-256 |
| --- | --- |
| `q0-v02` ESearch JSON | `d3e110a22f5a5248bc5c50696398155c6bc8a728ceef2865e7f5f0fd559487a4` |
| `q1-v02` ESearch JSON | `0b873894109ddb8c1177a29f9ea23939ae4d8bc2ced20ba34e3a1d08536fd89b` |
| `seeds` ESearch JSON | `029b5f7c8a11bbcf7693d25ee9fe5cdd7c52e4df661b8954c26b0a4198e1219d` |
| `q1-seeds` ESearch JSON | `9d469a987975b564593cd24fb218b160d09f488843270dfce5d0b1876ebe3503` |

Raw pilot responses are in temporary research storage; exact executed and translated queries, sample IDs and hashes are preserved here. Formal execution requires a frozen source/query roster, complete source exports, deduplication and student-confirmed selection.

## PubMed pilot

This is an **exploratory search-development record**, not a completed PRISMA identification or screening run. The goal was to show what changes when a general healthcare-method query is narrowed to patient records, and to test optional thematic views before choosing a formal search. No historical counts are reconstructed.

### Run conditions and observed counts

- Source: PubMed, queried through NCBI Entrez E-utilities `esearch.fcgi` (`db=pubmed`, `retmode=json`). [E-utilities documentation](https://www.ncbi.nlm.nih.gov/books/NBK25501/).
- Run date: **2026-10-06**, Europe/Lisbon. The exact clock time was not retained.
- Publication-date filter in **every** query: 2018-01-01 through 2026-10-06, inclusive. No additional language or study-type filter was specified.
- Q0, Q1, Q2-T and Q2-M used `retmax=0`, so only displayed hit totals were obtained. Q3 was first counted and then its 29 PubMed IDs/titles were inspected with E-utilities. No RIS/CSV export, abstract screening or full-text assessment was performed.
- The queries use title/abstract fields for text concepts and PubMed's `Electronic Health Records` MeSH heading for the patient-record block. Search Details and exact index translations were not archived. These are reproducible **submitted query strings**, but their match behavior still requires validation before a formal run.

| Run | Scope | Displayed PubMed hits | Relative to Q1 | Interpretation |
| --- | --- | ---: | ---: | --- |
| PUBMED-PILOT-20261006-Q0 | Methods in healthcare **or** patient records | **14,701** | — | Broad vocabulary/noise probe |
| PUBMED-PILOT-20261006-Q1 | Same methods, patient-record context intended | **2,871** | 100% | Superseded 0.1 pilot; overlapping term allowed unrelated trials |
| PUBMED-PILOT-20261006-Q2T | Q1 plus temporal terms | **222** | 7.7% | Optional temporal reading view |
| PUBMED-PILOT-20261006-Q2M | Q1 plus medication/allergy terms | **385** | 13.4% | Optional safety/medication reading view |
| PUBMED-PILOT-20261006-Q3 | Q1 plus **both** thematic blocks | **29** | 1.0% | Small intersection for title spot-check only |

Changing Q0 to Q1 reduced the **displayed total** by 11,830 hits (about 80.5%). This arithmetic difference is **not** a verified record-level exclusion count: complete Q0/Q1 ID sets were not exported and compared. In particular, the table's rows overlap and **must not be summed**. An index update can change counts on a later date.

The 0.1 Q1 was intended as the patient-record candidate but is superseded by the [10 October amendment](#10-october-2026-query-amendment). Requiring both temporal and medication vocabulary reduced that old version to 29 displayed hits, but that would miss relevant work using different wording or addressing only one aspect of the thesis. Thematic terms are useful for prioritising reading and analysing research gaps, **not automatic eligibility gates**.

### Exact PubMed queries

The expressions below were submitted to `esearch.fcgi` as the `term` parameter. Whitespace has been normalised for readability; parentheses, fields, terms and date bounds are preserved. Each expression is complete and can be pasted into PubMed, although live totals may change as its index changes.

#### Q0 — broad healthcare / patient-record pilot

```text
("large language model*"[tiab] OR "language model*"[tiab] OR LLM[tiab] OR LLMs[tiab] OR "retrieval augmented generation"[tiab] OR "retrieval-augmented generation"[tiab] OR "question answering"[tiab] OR "text-to-SQL"[tiab] OR "text to SQL"[tiab] OR "information retrieval"[tiab] OR "text summar*"[tiab] OR "clinical summar*"[tiab] OR "tool use"[tiab] OR "tool-use"[tiab] OR "code generation"[tiab]) AND ((clinical[tiab] OR medical[tiab] OR biomedical[tiab] OR healthcare[tiab] OR pharmacology[tiab]) OR ("Electronic Health Records"[Mesh] OR "electronic health record*"[tiab] OR "electronic medical record*"[tiab] OR EHR[tiab] OR EHRs[tiab] OR EMR[tiab] OR EMRs[tiab] OR "clinical record*"[tiab] OR "clinical note*"[tiab] OR "patient record*"[tiab] OR "patient histor*"[tiab] OR "clinical document*"[tiab] OR "discharge summar*"[tiab] OR "clinical summar*"[tiab])) AND ("2018/01/01"[Date - Publication] : "2026/10/06"[Date - Publication])
```

#### Q1 — patient-record pilot

```text
("large language model*"[tiab] OR "language model*"[tiab] OR LLM[tiab] OR LLMs[tiab] OR "retrieval augmented generation"[tiab] OR "retrieval-augmented generation"[tiab] OR "question answering"[tiab] OR "text-to-SQL"[tiab] OR "text to SQL"[tiab] OR "information retrieval"[tiab] OR "text summar*"[tiab] OR "clinical summar*"[tiab] OR "tool use"[tiab] OR "tool-use"[tiab] OR "code generation"[tiab]) AND ("Electronic Health Records"[Mesh] OR "electronic health record*"[tiab] OR "electronic medical record*"[tiab] OR EHR[tiab] OR EHRs[tiab] OR EMR[tiab] OR EMRs[tiab] OR "clinical record*"[tiab] OR "clinical note*"[tiab] OR "patient record*"[tiab] OR "patient histor*"[tiab] OR "clinical document*"[tiab] OR "discharge summar*"[tiab] OR "clinical summar*"[tiab]) AND ("2018/01/01"[Date - Publication] : "2026/10/06"[Date - Publication])
```

#### Q2-T — temporal view

```text
("large language model*"[tiab] OR "language model*"[tiab] OR LLM[tiab] OR LLMs[tiab] OR "retrieval augmented generation"[tiab] OR "retrieval-augmented generation"[tiab] OR "question answering"[tiab] OR "text-to-SQL"[tiab] OR "text to SQL"[tiab] OR "information retrieval"[tiab] OR "text summar*"[tiab] OR "clinical summar*"[tiab] OR "tool use"[tiab] OR "tool-use"[tiab] OR "code generation"[tiab]) AND ("Electronic Health Records"[Mesh] OR "electronic health record*"[tiab] OR "electronic medical record*"[tiab] OR EHR[tiab] OR EHRs[tiab] OR EMR[tiab] OR EMRs[tiab] OR "clinical record*"[tiab] OR "clinical note*"[tiab] OR "patient record*"[tiab] OR "patient histor*"[tiab] OR "clinical document*"[tiab] OR "discharge summar*"[tiab] OR "clinical summar*"[tiab]) AND (longitudinal[tiab] OR temporal[tiab] OR timeline*[tiab] OR "time aware"[tiab] OR "multi visit"[tiab] OR "medication history"[tiab]) AND ("2018/01/01"[Date - Publication] : "2026/10/06"[Date - Publication])
```

#### Q2-M — medication/allergy view

```text
("large language model*"[tiab] OR "language model*"[tiab] OR LLM[tiab] OR LLMs[tiab] OR "retrieval augmented generation"[tiab] OR "retrieval-augmented generation"[tiab] OR "question answering"[tiab] OR "text-to-SQL"[tiab] OR "text to SQL"[tiab] OR "information retrieval"[tiab] OR "text summar*"[tiab] OR "clinical summar*"[tiab] OR "tool use"[tiab] OR "tool-use"[tiab] OR "code generation"[tiab]) AND ("Electronic Health Records"[Mesh] OR "electronic health record*"[tiab] OR "electronic medical record*"[tiab] OR EHR[tiab] OR EHRs[tiab] OR EMR[tiab] OR EMRs[tiab] OR "clinical record*"[tiab] OR "clinical note*"[tiab] OR "patient record*"[tiab] OR "patient histor*"[tiab] OR "clinical document*"[tiab] OR "discharge summar*"[tiab] OR "clinical summar*"[tiab]) AND (medication*[tiab] OR drug*[tiab] OR prescription*[tiab] OR allerg*[tiab] OR "medication reconciliation"[tiab] OR "drug interaction*"[tiab]) AND ("2018/01/01"[Date - Publication] : "2026/10/06"[Date - Publication])
```

#### Q3 — intersection spot-check

```text
("large language model*"[tiab] OR "language model*"[tiab] OR LLM[tiab] OR LLMs[tiab] OR "retrieval augmented generation"[tiab] OR "retrieval-augmented generation"[tiab] OR "question answering"[tiab] OR "text-to-SQL"[tiab] OR "text to SQL"[tiab] OR "information retrieval"[tiab] OR "text summar*"[tiab] OR "clinical summar*"[tiab] OR "tool use"[tiab] OR "tool-use"[tiab] OR "code generation"[tiab]) AND ("Electronic Health Records"[Mesh] OR "electronic health record*"[tiab] OR "electronic medical record*"[tiab] OR EHR[tiab] OR EHRs[tiab] OR EMR[tiab] OR EMRs[tiab] OR "clinical record*"[tiab] OR "clinical note*"[tiab] OR "patient record*"[tiab] OR "patient histor*"[tiab] OR "clinical document*"[tiab] OR "discharge summar*"[tiab] OR "clinical summar*"[tiab]) AND (longitudinal[tiab] OR temporal[tiab] OR timeline*[tiab] OR "time aware"[tiab] OR "multi visit"[tiab] OR "medication history"[tiab]) AND (medication*[tiab] OR drug*[tiab] OR prescription*[tiab] OR allerg*[tiab] OR "medication reconciliation"[tiab] OR "drug interaction*"[tiab]) AND ("2018/01/01"[Date - Publication] : "2026/10/06"[Date - Publication])
```

### What the 29-title spot-check showed

All 29 Q3 PubMed IDs were retrieved for a **title-only** inspection. For example, PMID [41929324](https://pubmed.ncbi.nlm.nih.gov/41929324/) concerns longitudinal breast-oncology record abstraction, and PMID [36754129](https://pubmed.ncbi.nlm.nih.gov/36754129/) concerns medication changes in clinical narratives: both are plausible reading candidates, not included studies. PMID [42591218](https://pubmed.ncbi.nlm.nih.gov/42591218/) is about a chatbot for medication-assisted treatment standards and illustrates that matching the words does not establish the patient-record use case. The title list also contained different publication versions of a Parkinson's progression study (PMIDs [38480700](https://pubmed.ncbi.nlm.nih.gov/38480700/) and [38405736](https://pubmed.ncbi.nlm.nih.gov/38405736/)), showing why later deduplication matters.

The 29 IDs, in the order returned, were:

```text
42809830 42808638 42696525 42688340 42591218 42396309 42394111
42368306 42259738 42224317 42202288 42158587 42154723 41962624
41929324 41282750 41281051 41275993 40961463 40742451 40676244
40380576 40344205 39205745 38480700 38405736 38252241 37356640
36754129
```

These examples are *possible* candidates or false positives based on titles alone. No inclusion, exclusion, novelty or quality decision is implied. Previously analysed P01-P64/S01-S02 were not checked against these exact results and retain their exploratory provenance.

### Before reporting a PRISMA flow

1. Inspect PubMed Search Details and phrase/field warnings; check seed sensitivity and a sample of irrelevant Q0/Q1 records. Record any reasoned query amendment. Repeat the pilot if changes affect the comparison.
2. Validate the paired translations in Scopus and any other chosen bibliographic indexes. **No Scopus counts were obtained in this pilot.**
3. Freeze the source roster, strings, fields, limits and date; execute and **export complete formal results**. Log the actual records entering identification, deduplicate, screen titles/abstracts, retrieve reports and assess eligibility using the [protocol](#review-protocol).
4. Populate the [PRISMA flow](#prisma-selection-flow) only from those recorded formal and supplementary identification/screening decisions. The 14,701, 2,871, 222, 385 and 29 displayed pilot totals are not PRISMA boxes.

## Paper-route register

Started on 28 September 2026 and extended on 1 October: **64 numbered references (P01-P64) and two supplementary references (S01-S02)**. This inventory preserves earlier exploratory work. It is not a PRISMA search result, a formal screening decision or an included-study count. All formal retrieval and eligibility statuses remain **pending**.

Full citations and links remain in [the bibliography](../literature.md). S01/S02 identify the two supplementary references in the bibliography. P numbers are stable citation aliases; formal source records, reports and studies receive separate IDs in the [screening log](#screening-log).

**Core candidate** means provisionally close to the protocol's patient-record task/method criteria. **Background candidate** supplies foundations, data, knowledge resources or evaluation methods. **Uncertain** needs task clarification. These assignments use the existing bibliography/notes, not a new full-text screening round. The conceptual query/route column indicates a place to investigate, not a verified hit or an instruction to include the paper. Every source, including familiar seeds, must meet the same criteria.

| ID | Provisional role | Conceptual query/route to investigate | Rationale / next check |
| --- | --- | --- | --- |
| [P01](../papers/P01-medrag.md) | Background candidate | Q0 / BG-R | MedRAG evaluates retrieval for medical knowledge QA. Preserve its completed note for retrieval baselines; its task is not patient-history QA. Do not broaden the core question solely to include it. |
| [P02](../papers/P02-temporal-clinical-summarization.md) | Core candidate | Q1 / Q2-T | Directly compares LLM approaches on evolving patient records, including narrative and structured evidence. Extract longitudinal summarization results separately from diagnosis prediction and distinguish retrospective access from as-of-time answering. |
| [P03](../papers/P03-timer.md) | Core candidate | Q1 / Q2-T | Direct patient-timeline instruction tuning and temporal QA evaluation. Relevant even without RAG; a mandatory RAG term would unnecessarily miss this approach. Generated questions do not make its source patients fully synthetic. |
| [P04](../papers/P04-ehragent.md) | Core candidate | Q1 | Agent/tool-based question answering over structured EHRs is a direct comparator for one component of the proposed assistant. Narrative input should not be mandatory if structured-only comparators are part of the research question. |
| [P05](../papers/P05-alce.md) | Background candidate | BG-E | ALCE provides general-domain answer/citation evaluation; retain as an assessment method, not evidence of clinical history performance. |
| [P06](../papers/P06-synthea.md) | Background candidate | BG-D | Synthea establishes synthetic trajectory generation; it informs corpus construction, not the effectiveness of an LLM history assistant. |
| [P07](../papers/P07-aci-bench.md) | Background candidate | BG-D | Aci-bench addresses visit-note generation from dialogue; the present description does not establish multi-visit patient-history reasoning. |
| [P08](../papers/P08-ehr-rag.md) | Background candidate | BG-R / Q1 pilot sensitivity check | Full-text first pass confirms four prediction-only tasks, outside current C1; retain event/time-aware retrieval as methodological background. Formal eligibility remains pending actual source/run and student decision. |
| [P09](../papers/P09-rag.md) | Background candidate | BG-R | Foundational general-purpose RAG method; no patient-record task in the repository description. |
| [P10](../papers/P10-almanac.md) | Background candidate | Q0 / BG-R | Almanac addresses clinical knowledge QA and medical-source retrieval. Retain for clinical RAG evaluation; do not equate knowledge questions with patient-record queries. |
| [P11](../papers/P11-medcpt.md) | Background candidate | BG-R | MedCPT is a biomedical retriever/reranker resource; performance on literature retrieval does not establish patient-note retrieval performance. |
| [P12](../papers/P12-medical-graph-rag.md) | Uncertain | Q1 or BG-R; unresolved | Medical Graph RAG may be a close patient-document/evidence comparator, but the current note does not establish the patient-history input and evaluation task sufficiently. Check the full text before assigning its final review role. |
| [P13](../papers/P13-self-rag.md) | Background candidate | BG-R | Self-RAG supplies a general retrieval/critique method rather than a demonstrated EHR application. |
| [P14](../papers/P14-react.md) | Background candidate | BG-R | ReAct supplies agent/tool-use foundations; its original evaluation is not clinical. |
| [P15](../papers/P15-drugehrqa.md) | Core candidate | Q1 / Q2-M | DrugEHRQA is a directly relevant benchmark for medication questions spanning notes and structured records. Eligibility requires the protocol to admit task/benchmark papers, not just new LLM systems. |
| [P16](../papers/P16-ehrsql.md) | Core candidate | Q1 | EHRSQL is a directly relevant benchmark for structured patient-record questions, temporal expressions and unanswerable questions. Preserve its benchmark role separately from agent effectiveness studies. |
| [P17](../papers/P17-longhealth.md) | Core candidate | Q1 / Q2-T | LongHealth evaluates QA over long clinical documents with fictional physician-authored cases. Inspect cross-document/temporal requirements and synthetic provenance during full reading. |
| [P18](../papers/P18-ehrnoteqa.md) | Core candidate | Q1 / Q2-T | EHRNoteQA requires reasoning across multiple discharge summaries for one patient; its task is close to longitudinal record QA. Real MIMIC data affects prototype reuse, not literature eligibility. |
| [P19](../papers/P19-ehrcon.md) | Core candidate | Q1 | EHRCon addresses consistency across narrative notes and structured tables, a direct benchmark concern for the hybrid-record approach. Label its task as consistency checking rather than full physician-assistant QA. |
| [P20](../papers/P20-emrqa.md) | Core candidate | Q1 / citation search | Patient-record QA benchmark from 2018 may satisfy the evaluated-benchmark criterion. Q1 deliberately includes question answering without requiring an LLM; verify C2/C3 and template-generalization limitations. |
| [P21](../papers/P21-i2b2-temporal-relations.md) | Background candidate | Citation search / temporal background | Clinical temporal-relation annotation/evaluation supplies concepts and measurement methods; its 2013 publication predates the proposed core period. |
| [P22](../papers/P22-context.md) | Background candidate | Citation search / temporal background | ConText provides clinical negation, experiencer and temporal-status handling. Retain as a clinical NLP baseline/precedent; its 2009 publication predates the proposed core period. |
| [P23](../papers/P23-malade.md) | Background candidate | BG-M | MALADE studies RAG/agents for pharmacovigilance associations. It informs the external drug-knowledge component, but the described task is not individualized history-based medication assessment. |
| [P24](../papers/P24-druggpt.md) | Uncertain | BG-M; check patient task | DrugGPT covers pharmacological model collaboration, but the repository does not establish individualized EHR input. Check whether it belongs in the core patient-record review or the drug-knowledge background. |
| [P25](../papers/P25-ddi-detection.md) | Uncertain | BG-M; check patient task | LLM detection of interactions in pharmacovigilance reports is close to the safety question. Verify whether the evaluated unit is a patient's medication/history scenario or a more general textual interaction task. |
| [P26](../papers/P26-allergy-reconciliation.md) | Uncertain | BG-M / possible supplementary core route | Allergy reconciliation is directly relevant, but confirm whether the evaluated method meets C2. Lack of an LLM alone is not an exclusion reason; assess the retrieval/tool-assisted task and methods in the full report. |
| [P27](../papers/P27-drugbank-5.md) | Background candidate | BG-M / resource lookup | DrugBank describes a pharmacological knowledge resource; it does not evaluate the proposed patient-record assistant and its historical licence/version is not current access evidence. |
| [P28](../papers/P28-rxnorm.md) | Background candidate | Resource/citation lookup | RxNorm provides medication normalization terminology; it is not an interaction checker or assistant evaluation. |
| [P29](../papers/P29-ddi-corpus.md) | Background candidate | BG-M | The DDI corpus supports interaction extraction from text. Relation extraction differs from assessment of individual risk using a dated record. |
| [P30](../papers/P30-alert-overrides.md) | Background candidate | BG-M | Medication-alert overrides supply clinical motivation and alert-relevance concerns, rather than comparative LLM evidence. |
| [P31](../papers/P31-asclepius.md) | Background candidate | BG-D | Asclepius informs clinical model/data preparation. Case-report-derived synthetic notes must be distinguished from entirely simulated longitudinal patients. |
| [P32](../papers/P32-synthea-validity.md) | Background candidate | BG-D | Synthea validation informs assumptions and realism checks for the thesis corpus; it is not assistant-performance evidence. |
| [P33](../papers/P33-trimedprompt.md) | Background candidate | BG-D | TriMedPrompt concerns note synthesis, a corpus-generation task. Its use of real source notes is a separate provenance issue for prototype reuse. |
| [P34](../papers/P34-synthetic-ehr-bias.md) | Background candidate | BG-D | Synthetic-EHR quality/bias analysis informs data validation rather than the central history-question task. |
| [P35](../papers/P35-brazilian-portuguese-extraction.md) | Background candidate | BG-P | Portuguese clinical extraction informs language transfer and entity extraction. The described task is narrower than longitudinal QA and uses Brazilian Portuguese. |
| [P36](../papers/P36-european-portuguese-benchmark.md) | Background candidate | BG-P | European Portuguese entity-extraction comparison is useful language/method context; its small study does not establish history-answering effectiveness. |
| [P37](../papers/P37-factscore.md) | Background candidate | BG-E | FActScore offers general-domain claim-support evaluation requiring clinical adaptation. |
| [P38](../papers/P38-ragtruth.md) | Background candidate | BG-E | RAGTruth provides general RAG hallucination data/methods, not direct patient-history validation. |
| [P39](../papers/P39-ares.md) | Background candidate | BG-E | ARES offers general RAG evaluation methods; its role is assessment methodology. |
| [P40](../papers/P40-lost-in-the-middle.md) | Background candidate | BG-R / BG-E | Lost in the Middle motivates evidence-position tests. General long-context findings are not direct patient-record findings. |
| [P41](../papers/P41-attribute-or-abstain.md) | Background candidate | BG-E | Attribute or Abstain informs long-document citation and abstention tests; its benchmark is described as general-domain. |
| [P42](../papers/P42-clinical-summarization.md) | Uncertain | Q1; confirm task | Clinical LLM summarization can be a close comparator if it combines relevant record evidence. Check whether the evaluated inputs/tasks match the review's history-synthesis scope, rather than assuming longitudinal coverage from the title. |
| [P43](../papers/P43-clinical-decision-making.md) | Uncertain | Q1; confirm task | Clinical decision-making with record data may overlap with physician-assistance evaluation. Check the task boundary: diagnostic decision-making and autonomous recommendations should not silently replace the thesis's history/medication-review question. |
| [P44](../papers/P44-archehr-qa-shared-task.md) | Core candidate | Q1 / evidence citation | ArchEHR-QA shared task evaluates grounded answers with sentence citations over real EHR notes; distinguish its 120-case competition subset from broader releases. Same dataset family as P48/P49. |
| [P45](../papers/P45-rgar.md) | Uncertain | Q1 / BG-R | RGAR combines patient-fact and medical-knowledge retrieval; confirm patient record availability, task match and comparative EHRNoteQA result before inclusion. |
| [P46](../papers/P46-astrid.md) | Background candidate | BG-E / Q1 pilot | ASTRID evaluates clinical RAG answers for cataract patient questions, but not longitudinal physician-facing medication assessment. |
| [P47](../papers/P47-heliot.md) | Core candidate | Q2-M / citation route | HELIOT is a close adverse-drug-reaction support comparator with constructed cases. Obtain final full text and verify its real/synthetic cohorts and baselines. |
| [P48](../papers/P48-archehr-qa-dataset.md) | Core candidate | Q1 / citation route | ArchEHR-QA dataset paper describes the broader data and labels. Treat as one dataset family with P44/P49 during study-level synthesis. |
| [P49](../papers/P49-archehr-qa-automated-evaluation.md) | Background candidate | BG-E / citation route | Automated evaluation of ArchEHR-QA responses informs metric validity; it reuses the P44/P48 dataset family. |
| [P50](../papers/P50-medication-safety-copilot.md) | Core candidate | Q2-M / physician-assistance route | Pharmacist-plus-LLM medication review on fictional vignettes is a direct human-assistance comparator. Reconcile abstract/body metrics and check final tables. |
| [P51](../papers/P51-raster.md) | Background candidate | BG-R / temporal route | RASTeR tests temporal evidence filtering on general-domain QA, not clinical histories. |
| [P52](../papers/P52-ckd-medication-benchmark.md) | Core candidate | Q2-M / synthetic benchmark route | Preprint evaluates open-ended medication review on synthetic CKD cases; no clinician or longitudinal comparator. Verify full text and supplement. |
| [P53](../papers/P53-synthetic-hospital.md) | Core candidate | Q1 / BG-D | Synthetic Hospital may provide a ready-made longitudinal corpus and retrieval/summarization tasks. Inspect actual release, licence and medication-state coverage before reuse. |
| [P54](../papers/P54-longmedbench.md) | Uncertain | Q1 / Q2-T | LongMedBench uses real MIMIC histories to test memory and implicit chronology; paper conflicts on patient count and decision labels need appraisal. |
| [P55](../papers/P55-medication-discontinuation.md) | Core candidate | Q2-M / Q2-T | Medication active/discontinued/neither extraction from real EHR snippets closely informs task definition; synthetic implementation and cross-encounter evaluation remain separate. |
| [P56](../papers/P56-clinical-rag-versus-long-context.md) | Core candidate | Q1 / Q2-T | Direct RAG-versus-long-context comparison includes antibiotic timeline and other clinical questions; task-specific gains and retrieval misses require appraisal. |
| [P57](../papers/P57-clinical-hindsight-bias.md) | Core candidate | Q2-T / BG-E | Preprint on hindsight leakage in longitudinal case-derived QA; distinguish real case reports and generated questions from wholly synthetic charts. |
| [P58](../papers/P58-chemotimelines.md) | Core candidate | Q2-M / Q2-T | Two-stage extraction and patient-level treatment timeline normalization; oncology-specific real notes limit direct corpus reuse. |
| [P59](../papers/P59-exprag-discharge-qa.md) | Core candidate | Q1 / Q2-M | EHR-based similar-patient retrieval for discharge medication QA; evaluate separately from same-patient history retrieval and audit feature timing. |
| [P60](../papers/P60-medcache.md) | Core candidate | Q1 / Q2-T / Q2-M | Temporally valid memory and cross-specialty reasoning on real longitudinal MIMIC histories; check synthetic transfer, trained routing and benchmark scope. |
| [P61](../papers/P61-medagentbench.md) | Background candidate | BG-E / agent workflow | Interactive FHIR benchmark informs tool/error evaluation; de-identified real source cases and action tasks differ from synthetic read-only physician support. |
| [P62](../papers/P62-fhir-agentbench.md) | Core candidate | Q1 / BG-E | FHIR QA with source-resource labels, retrieval and answer metrics; real MIMIC records limit corpus reuse, but evaluation design transfers to synthetic cases. |
| [P63](../papers/P63-dual-stream-reconciliation.md) | Core candidate | Q2-M / Q2-T | Dual-stream discrepancy detection informs medication reconciliation; mixed real/synthetic transcripts and generated severity labels require careful transfer. |
| [P64](../papers/P64-amrec.md) | Core candidate | Q2-M | AMREC tests patient-facing medication-list reconciliation; full-text methods/results verification pending, and its mixed signature training material is not a synthetic patient corpus. |
| [S01](../papers/S01-nhs-synthetic-clinical-notes.md) | Background candidate | BG-D | Longitudinal synthetic-note pipeline preprint; inspect patient provenance and generation validation, separately from agent effectiveness. |
| [S02](../papers/S02-ragas.md) | Background candidate | BG-E | RAGAS supports metric design; automated faithfulness scores do not by themselves establish clinical or medication-safety performance. |

### Existing reading notes

AI-assisted first-pass notes now exist for P01–P64 and S01–S02. P02, P03 and P04 remain core candidates, pending the protocol's eligibility decisions. No analysis is discarded. Reading status and review inclusion are separate fields; individual notes identify source-access gaps and further verification needs.

If a formal run retrieves a seed, record the actual run/source entry before deduplication and link its P/S alias. If it is introduced only from this prior-reference inventory or a citation search, record that supplementary route and the real assessment date. The exact original queries and original result counts are unavailable and must not be reconstructed from today's suggested keywords.

A query need not return every seed. Check indexing and terminology before changing it, and record any justified amendment. Papers can remain cited as background even when excluded from the core evidence synthesis.

### Provenance of the initial collection

On 22 September 2026, targeted web discovery and verification of primary pages for papers, datasets and documentation were performed. Abstracts, metadata and selected methods/limitations were consulted. Additional exploratory references were recorded on 27 September. These activities were not an exhaustive bibliographic database search, and their original exact queries/result counts were not preserved as formal review runs. The current search strategy governs all new review searches.

## Review protocol

Version: **0.1-draft**, 28 September 2026. Status: proposed before formal execution; not registered or approved by the supervisors. This document makes the current working choices explicit so that search and screening can be piloted. Log amendments below rather than silently changing criteria after seeing results.

### Objective and review questions

Investigate evidence for language-model, retrieval and tool-based assistance in understanding patient-specific clinical records, with particular attention to longitudinal evidence, structured/narrative combinations and medication-related questions. The [project scope](../problem-statement.md) retains physician oversight and fully synthetic patient histories for development and evaluation.

| ID | Review question |
| --- | --- |
| RQ1 | How do existing methods answer questions or produce summaries from patient records using narrative retrieval, structured operations, or their combination? |
| RQ2 | How do they represent and evaluate chronology, changing clinical status, contradictions and information available at a specified time? |
| RQ3 | What evidence supports correctness, source attribution, handling of missing information, and medication/allergy-related assistance? |
| RQ4 | Which data, language and evaluation limitations affect transfer to a physician-facing prototype using synthetic histories, potentially in Portuguese? |

The core review is a qualitative technical evidence synthesis, not a meta-analysis of clinical treatment effects. Broader foundations, pharmacological resources and synthetic-data studies support interpretation in a separately labelled background collection.

### Eligibility for the core review

Apply all applicable criteria at full-text assessment. Do not require every study to contain all thesis components.

| Criterion | Include when | Boundary |
| --- | --- | --- |
| C1: patient-record task | The work uses patient-specific records for question answering, summarization, evidence retrieval, record reconciliation or related physician information tasks | General medical-exam QA, biomedical literature synthesis, molecule analysis and prediction-only tasks are background |
| C2: method or benchmark | It evaluates a language-model/retrieval/tool-assisted approach, or provides and evaluates a benchmark directly supporting those tasks | Generic NLP architecture or an unevaluated dataset announcement alone is insufficient |
| C3: assessable evidence | A full report describes the task, data, method and an empirical evaluation sufficiently to extract findings and limitations | Poor reporting is first clarified where possible; limitations do not automatically invalidate a relevant study |
| C4: publication | Journal, conference or workshop research papers, including identifiable preprints with substantive methods/results | Label preprints and evaluate them separately; editorials, tutorials and reviews normally enter background |
| C5: period | Published from 1 January 2018 through the actual search date | Captures earlier clinical QA benchmarks as well as recent LLM work; older foundations remain eligible as background |
| C6: reading language | Full text in English or Portuguese | Record this practical language restriction and its potential bias |

Real, de-identified and synthetic data are all eligible **as literature**. The synthetic-only requirement applies to our own patient corpus. Portuguese and synthetic data are extraction fields, not mandatory search/inclusion terms. Do not exclude multimodal work merely for mentioning imaging if an eligible text/structured-record task is evaluated separately. Do not use open-access availability, citation count, favourable results or resemblance to the proposed architecture as inclusion criteria.

Standalone entity extraction or note creation from encounter dialogue belongs in background unless it also evaluates an eligible record-understanding task. The date/language choices are pragmatic draft decisions to confirm during piloting. Search without an open-access, subject-area or publication-type filter; screen publication types explicitly. Use date limits in the search and record them. Language is initially assessed during screening to avoid inconsistent database filters.

### Sources and supplementary identification

Proposed core sources: **Scopus** for broad technical/journal coverage, **PubMed** for biomedical coverage, and **IEEE Xplore** for additional engineering coverage. Access has not been verified. **ACL Anthology** targeted searches and citation chasing provide supplementary routes; use **ACM Digital Library** if coverage/access during piloting warrants an additional formal source. ScienceDirect is a publisher platform, not a substitute for all these sources.

Before formal execution, record the actual source roster, fields and query version. If Scopus/IEEE access is unavailable, document the change and coverage limitation before replacing a source. Do not call a restricted web search an exhaustive search of that database. Record arXiv/title/DOI lookups and backward/forward citation searches as supplementary methods, not as a recovered historical database run.

### Selection process

1. **Identify:** preserve complete exports from the formal runs and each supplementary source. Each retrieved entry has a source record ID and run ID.
2. **Deduplicate records:** use normalized DOI first, then verified title/author/year matching. Keep a survivor ID and all provenance. A preprint and a later article can be different reports of one study, not merely duplicate records to delete.
3. **Screen titles/abstracts:** retain, exclude, or uncertain. Uncertain records proceed to retrieval; do not infer absence of a feature from an uninformative abstract.
4. **Retrieve reports:** log retrieval attempts and failures. Not retrieved is a separate outcome from full-text exclusion.
5. **Assess full texts:** decide include, exclude or pending against C1-C6. Record one primary exclusion reason, its evidence/page, reviewer and date. Keep optional secondary reasons outside the count.
6. **Extract and appraise:** link reports to study IDs, use the common matrix and record uncertainty. Only completed inclusion decisions enter the final included-study count.

The planned reviewer is the student. AI may propose metadata, screening or extraction decisions, labelled as such; student confirmation is recorded separately. No second independent reviewer has been assigned. Seek supervisor review of uncertain decisions and a documented sample if available, and report the actual process rather than implying dual independent screening. The 66 existing AI-assisted notes (P01–P64 and S01–S02) remain pending student review; this note count is not a PRISMA inclusion count.

### Exclusion codes

Use the first decisive applicable reason in this order for a single full-text count; save the factual explanation as well.

| Code | Primary reason |
| --- | --- |
| E1 | Outside the predefined publication period |
| E2 | Full-text language outside English/Portuguese |
| E3 | Ineligible report type (e.g. editorial or review rather than primary evidence) |
| E4 | No eligible patient-record task (C1) |
| E5 | No eligible method or evaluated benchmark (C2) |
| E6 | Insufficient methodological/evaluation information to assess the study (C3), after documented checks |

Duplicates are removed before screening, not coded E1-E6. A report that could not be obtained is counted as not retrieved. A relevant method judged unreliable can still be included with a clear appraisal; do not exclude negative findings or choose criteria to preserve favourite papers.

### Appraisal and synthesis

Use the [extraction and synthesis matrix](#evidence-synthesis). Assess data provenance, split/contamination risks, comparability of baselines and information access, validity of metrics, uncertainty, clinician evaluation, reproducibility and transfer limits. This is a transparent technical appraisal checklist, not a validated clinical risk-of-bias instrument or a numerical PRISMA quality score.

Group findings by task and evidence source. Do not pool incompatible scores. Distinguish an author-reported limitation, an unreported feature and our own inference. Include contrary findings and closely related successful systems when assessing whether a research gap remains.

### Amendment log

| Version/date | Change | Reason | Searches/screening affected |
| --- | --- | --- | --- |
| 0.1-draft / 2026-09-28 | Introduced a prospective review protocol and migrated exploratory references as seeds | User requested a query-to-selection process using PRISMA reporting guidance | No formal runs yet; prior references retain their exploratory provenance |
| 0.1-draft / 2026-09-28 | Expanded method terms to cover retrieval, summarization and tool/code approaches; clarified uncertain seed roles | Internal review identified a mismatch between eligible non-LLM comparators and the initial method block | Draft queries only; no executed search or screening changed |
| 0.1-draft / 2026-09-30 | Clarified the generic-to-focused funnel, added paired Q0/Q1 platform drafts, a pilot comparison record and screenshot mapping; refreshed the illustrative PubMed end date | Make the planned search narrowing explainable without implying prior retrieval or screening | Documentation only; concept blocks and eligibility unchanged; no searches executed |
| 0.2-draft / 2026-10-10 | Removed `"clinical summar*"` from P while preserving it in M; retained exact 0.1 pilot strings and counts | An Elicit spot-check exposed drug-trial false positives where “Clinical Summary Score” satisfied both blocks | Supersedes the 0.1 pilot as a formal-search candidate; rerun Q0/Q1 and thematic views before freezing; no screening decisions existed to reassess |

For each future change, specify whether searches must be rerun or earlier screening decisions reassessed. Preserve superseded queries and exports. References: [PRISMA 2020](https://www.prisma-statement.org/prisma-2020) and [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z).

## PRISMA selection flow

Status updated 13 October 2026: **final-review flow template, not confirmed review results**. `Pending` means not established, not zero. The 6 October count-only pilot and the later Elicit exports are different records. Automated Elicit stage counts are established in the audits above; their admission to a validated formal identification ledger and student-confirmed decisions remain pending. Do not fill the final included-study boxes from the 655 retentions or 80-source report. Preserve interim automated/retrieval outcomes separately.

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

### Mapping to the supplied PRISMA image

The attached image is the **database/register route** of the PRISMA 2020 flow. The repository covers its stages as follows; the labels below do not imply that the work has been completed.

| Box or stage in the image | How this repository will produce it | Current status |
| --- | --- | --- |
| Records identified from databases/registers | Actual formal search exports and run IDs in [search-log.md](#search-execution-log); corrected Q1 source coverage/freeze remains to be finalised | Pending; registers are not planned |
| Records removed before screening | Duplicate mappings and any explicit automation/other removal decisions in [screening-log.md](#screening-log) | Elicit access flags/removals audited; final categories and source record mapping pending |
| Records screened / records excluded | Recorded title/abstract decisions | Pending |
| Reports sought for retrieval / not retrieved | Full-text retrieval attempts and outcomes | Pending |
| Reports assessed for eligibility | Full texts assessed against protocol C1-C6 | Pending |
| Reports excluded, with reasons | One primary E1-E6 reason for each full-text exclusion, with supporting evidence | Pending |
| Studies included / reports of included studies | Final included-report register and report-to-study mapping, feeding [synthesis.md](#evidence-synthesis) | Pending |

**Where are Q0 and Q1?** Their exploratory comparison happens before formal identification, in the [search-development funnel](#reading-the-funnel). The superseded [6 October PubMed pilot](#pubmed-pilot) observed 14,701 Q0 and 2,871 Q1 displayed hits. Under the current plan, rerun corrected 0.2 Q0/Q1, validate and freeze Q1, then execute it to obtain the formal source records. The old arithmetic difference of 11,830 hits is not a PRISMA exclusion count or a result of the corrected query, and the prepared paper notes do not fill the included-studies box.

The screenshot alone has no branch for citation searching or previously identified candidates. If those routes contribute studies, use the official template including other methods, as reflected in the working diagram above. Keep their provenance and deduplicate across routes. The generic-query pilot and the final selection diagram answer different reporting questions.

### Counts to fill from the logs

| Stage / count | Database route | Other-method route | Evidence source |
| --- | --- | --- | --- |
| Source records actually identified | Pending, itemized per source/run | Pending, itemized per method | Search exports and identification log |
| Duplicate source entries removed | Pending | Pending, including cross-route matches assigned here | Survivor/duplicate mappings |
| Removed for another reason before screening | Pending, each reason explicit | Pending, each reason explicit | Individual recorded decisions |
| Marked ineligible by automation before screening | Automated outcomes preserved separately; confirmed pre-screen category pending | Pending | Actual tool rules and decisions, if used |
| Unique records screened / screened out | Pending / pending | Pending / pending if this step is used | Title/abstract decisions |
| Distinct reports sought / not retrieved | Pending / pending | Pending / pending | Retrieval log |
| Reports assessed / excluded on full text | Pending / pending | Pending / pending | Eligibility decisions |
| Included reports | Pending | Pending, unique after cross-route matching | Included evidence register |
| Included studies across both routes | Pending overall | Count distinct study IDs overall | Report-to-study mapping |

No register search is planned at this stage. Report registers as not searched if that remains true; do not use a blank box to suggest a search was performed. If the official other-method diagram omits title/abstract screening, retain any actual screening decisions in the supplementary log and explain the mapping.

### Reconciliation rules

At a completed database stage: records entering screening = identified records minus duplicate records and mutually exclusive pre-screen removals. Screened records = records excluded at title/abstract plus records retained. Any incomplete decisions must be shown separately as pending.

Map retained records to distinct report IDs before counting retrieval; do not assume a record/report one-to-one mapping without checking. Reports sought = reports not retrieved + reports retrieved once retrieval is complete. Reports assessed = full-text reports excluded + reports included once assessment is complete. E1-E6 counts must sum to full-text exclusions, with one primary reason per excluded report.

Deduplicate across all source routes. Give each included report one primary route while retaining all origins. Count reports by unique report IDs and studies by unique study IDs; do not add a preprint and its journal version as two studies without evidence that they describe different studies.

Do not add the hits of nested Q0/Q1/Q2 searches as if disjoint. Pilot searches and background-only collections stay outside core counts unless an explicitly documented identification route admits their records to the workflow. The **66 previously identified references are an inventory**, not 66 screened, eligible or included studies.

### Full-text exclusion summary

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

## Search execution log

Updated 13 October 2026: five exploratory PubMed pilot queries are preserved below. Corrected four-window Elicit keyword exports and automated screening/extraction were subsequently supplied and audited. These are actual artefacts, while complete source-wide coverage, frozen formal-source identification and confirmed eligibility remain unestablished. Keep the 6 October pilot counts distinct from the later exports and final PRISMA counts. `Pending` does not mean a search returned zero records.

### Planned runs

| Planned activity | Query | Purpose | Status |
| --- | --- | --- | --- |
| Broad pilot in PubMed | Q0 | Inspect terminology and noise | Count-only run 6 October 2026; sample and vocabulary checks pending |
| Focused pilot in PubMed | Q1 | Check patient-record coverage and P02-P04 conceptual sensitivity | Count-only run 6 October 2026; seed checks pending |
| Core searches in confirmed sources | Q1 v0.2 draft, translated per platform | Identify records for the core review | Four Elicit/PubMed-only windows exported; direct-source coverage/freeze and additional databases pending |
| Thematic refinement in PubMed | Q2-T / Q2-M, plus Q3 intersection spot-check | Prioritize temporal/medication reading; not an automatic exclusion step | Counts obtained 6 October 2026; 29 Q3 titles inspected |
| Supplementary identification | Citation/website/prior-reference routes; BG queries | Find missed core candidates and background material | Targeted primary-source/resource checks documented on 10/13 October; systematic citation chasing pending |

Pilot query revisions are not PRISMA screening exclusions. Do not sum Q0, Q1 and nested Q2 totals into the identified count. Select the formal version and preserve/export its results; if multiple formal runs contribute records, merge their exports and explicitly deduplicate them.

### Q0/Q1 pilot comparison

The [pilot record](#exact-pubmed-queries) preserves the exact paired PubMed strings actually submitted. Scopus queries in the [search strategy](#31-scopus-advanced-search) remain drafts. Complete one comparison per database; the values below describe only the PubMed count pilot.

| Comparison field | Current value / information to record |
| --- | --- |
| Database/platform and date/time | PubMed via E-utilities, 2026-10-06 Europe/Lisbon; exact time not captured |
| Q0 run ID / Q1 run ID | PUBMED-PILOT-20261006-Q0 / PUBMED-PILOT-20261006-Q1 |
| Identical method block, P block, fields and filters? | Yes in the submitted expressions: identical M and P, title/abstract + EHR MeSH fields, and 2018-01-01 to 2026-10-06 publication dates. Search Details translation was not archived. |
| Displayed Q0 hits / exported Q0 records | **14,701 / none** (count-only) |
| Displayed Q1 hits / exported Q1 records | **2,871 / none** (count-only) |
| Complete exports, or sampled/truncated records? | Neither Q0 nor Q1 was exported. Q3's 29 PubMed IDs/titles were inspected separately. |
| Verified Q1 records also in Q0 | Not verified at the record-ID level; requires complete comparable ID sets |
| Records found in Q0 but not Q1 | Not enumerated; the 11,830-hit difference is only arithmetic on displayed totals |
| P01-P04 indexing and exact-run matches | Not checked in the historical 6 October run. The separate 13 October v0.2 pilot confirms P02/P03/P04 and P17 by exact DOI and PMID |
| Useful/missing terminology and irrelevant-match examples | Historical Q3 spot-check preserved; first five v0.2 Q1 sample titles inspected on 13 October, with reviews/classification candidates still requiring eligibility checks |
| Change proposed and concept-based reason | v0.2 amendment on 10 October removes duplicated patient-record block term; preserve the historical v0.1 pilot and verify corrected source behaviour |
| Rerun IDs after any correction | PUBMED-PILOT-20261013-Q0-V02 / PUBMED-PILOT-20261013-Q1-V02; exact runs below |
| Final source roster, query version and reviewer decision | Pending; do not label the draft frozen yet |

Do not infer record-set differences from a subtraction of displayed totals alone. If Q1 returns records not present in Q0, check translations (including the PubMed MeSH term), filters, query warnings, retrieval completeness and changes to the index. A sample can reveal problems but cannot establish complete coverage.

The Q0-to-Q1 comparison documents **search development**. It does not populate the screenshot's records-excluded box. Under this plan, formal identification starts with records from the frozen Q1 runs. If the design changes so that Q0 also supplies formal records, amend the protocol, preserve those exports and reconcile overlap explicitly; do not relabel pilot totals as formal results after the fact.

### Completed run register

| Run ID | Date/time + timezone | Source/platform | Query ID/version | Pilot/core/background/supplementary | Status | Displayed hits | Exported records | Export path |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PUBMED-PILOT-20261006-Q0 | 2026-10-06, Europe/Lisbon; time not captured | PubMed E-utilities | Q0, v0.1 draft with end date updated | Pilot | Count obtained; no export | 14,701 | 0 | None |
| PUBMED-PILOT-20261006-Q1 | 2026-10-06, Europe/Lisbon; time not captured | PubMed E-utilities | Q1, v0.1 draft with end date updated | Pilot | Count obtained; no export | 2,871 | 0 | None |
| PUBMED-PILOT-20261006-Q2T | 2026-10-06, Europe/Lisbon; time not captured | PubMed E-utilities | Q2-T, exploratory | Pilot | Count obtained; no export | 222 | 0 | None |
| PUBMED-PILOT-20261006-Q2M | 2026-10-06, Europe/Lisbon; time not captured | PubMed E-utilities | Q2-M, exploratory | Pilot | Count obtained; no export | 385 | 0 | None |
| PUBMED-PILOT-20261006-Q3 | 2026-10-06, Europe/Lisbon; time not captured | PubMed E-utilities | Q1 + T + S, exploratory | Pilot | Count obtained; 29 IDs/titles spot-checked, no export | 29 | 0 | None |

Later artefacts/checks are registered separately from the five historical pilot rows:

| Record ID | Date | Source/input | Action and status | Count interpretation |
| --- | --- | --- | --- | --- |
| ELICIT-Q1-20261010-WINDOWS | 10 October | Corrected Q1 Elicit/PubMed-only exports | Four windows and membership audited above; direct-source coverage/freeze pending | 2,646 occurrences / 2,489 Paper IDs from the earlier export audit; not a final report/study count |
| ELICIT-Q1-20261010-SCREEN-EXTRACT | 10 October | Committed abstract/full-text/extraction CSVs | Automated workflow preserved; not student-confirmed decisions | 2,472 abstracts / 1,399 full-text-stage candidates / 655 extraction rows |
| OFFLINE-AUDIT-20261013 | 13 October | The three committed CSVs | Recomputed counts/hashes and targeted calibration; no Elicit call | 13 diagnostic records; not a final inclusion set or estimated error rate |
| RETRIEVAL-20261013-JOURNEYS | 13 October | Existing Elicit record `ss-291996762`; DOI `10.1038/s41591-026-04695-x` | Original publisher text successfully retrieved after Elicit access flag | Same record/report; no new identification counted |
| RESOURCES-20261013-PT-DATA | 13 October | Official Portuguese/regulatory sources and public synthetic files | Targeted resource checks and three patient samples per candidate | Resource investigation, not a formal database export |

Targeted web query examples and exact source URLs/access dates appear in Investigations 001–004. No exhaustive source total or unrecorded Scopus/IEEE search is inferred. Core-source completion or a justified protocol amendment remains outstanding.

Exact strings, run parameters, limitations and the 29 inspected IDs are in the [pilot record](#pubmed-pilot). Here, `0` exported means no bibliographic export was made; it is **not** a zero-hit search or zero formal records after screening.

An interface total may be approximate or larger than the exported set. Record both, any truncation and the retrieval range; do not present partial retrieval as complete. For PRISMA identification use the count of actual records admitted to the review workflow, explaining discrepancies with displayed totals.

### Required detail for each run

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

### Supplementary-source detail

In addition to the block above, record the seed paper/source, backward or forward direction, index/platform, actual date, coverage limit and every candidate considered. An individual title lookup used to obtain a known report is not a broad discovery search. Label previously identified candidates as `pre-protocol exploratory reference, original exact query/count unavailable`; never invent an earlier query or date.

Keep background-only searches in this log with their purpose, but outside the core PRISMA totals. If a background search yields a plausible core candidate, create an explicit supplementary-core identification entry with its actual provenance before screening it.

## Screening log

Status updated 13 October 2026: automated Elicit decisions and a targeted offline calibration exist; final student-confirmed eligibility is not recorded. The [seed register](#paper-route-register) preserves exploratory provenance. The decision templates below remain for confirmed review records; they do not erase the actual automated workflow or replace the [offline register](../investigations/003-elicit-report-assessment.md#targeted-calibration-register). Templates below are intentionally empty; add rows from actual exports or documented supplementary identification.

### Identifiers and counting units

- `RUN-...`: one search or supplementary identification event.
- `REC-0001`: one source entry before deduplication. The same publication can have several records from different sources.
- `REP-0001`: one distinct report/publication after bibliographic matching. Existing P/S labels remain citation aliases, not evidence of inclusion.
- `STU-0001`: one underlying study; assign after checking related reports. A preprint and journal article may belong to the same study.

Do not assume records, reports and studies have identical totals. Retain all source routes, but assign one primary route for the flow so a report identified both by a database and citation chasing is not counted twice as included. Cross-route matches stay documented.

### A. Source records and deduplication

| Record ID | Run ID / source route | Title / DOI / URL | Existing P/S alias | Survivor record / duplicate-of | Report ID | Decision, evidence, reviewer/date |
| --- | --- | --- | --- | --- | --- | --- |

Normalize DOI URLs and case before matching. Confirm title/author/year candidates manually; a similar title is not enough. Distinguish duplicate records of the same report from companion reports or updated publication versions. Preserve raw records rather than deleting their provenance.

### B. Title and abstract screening

| Survivor record | Report ID | Retain / uncertain / exclude | Criterion/reason and brief evidence | Proposed by/date | Confirmed by/date |
| --- | --- | --- | --- | --- | --- |

`Uncertain` proceeds to full-text retrieval. Pending student verification remains pending, even where an AI suggestion exists. Apply the same criteria to familiar and unfamiliar papers.

### C. Retrieval

| Report ID | Primary source route | Retrieval attempts, dates and locations | Retrieved / not retrieved / pending | Local library reference | Reviewer/date |
| --- | --- | --- | --- | --- | --- |

Do not label a report excluded on full text when it was never retrieved. A missing abstract may justify seeking the full text; it does not establish ineligibility. Record the stopping rule/attempts for unsuccessful retrieval.

### D. Full-text eligibility

| Report ID / P/S alias | Study ID | Include / exclude / pending | C1-C6 assessment with section/page | Primary exclusion code if excluded | Reviewer/date and verification | Reading-note link |
| --- | --- | --- | --- | --- | --- | --- |

Use one primary E1-E6 reason from the [protocol](#review-protocol), with optional secondary comments. Record publication/preprint versions and which report supplies which evidence. Background citation status is separate: a core exclusion can still be a useful foundation.

### E. Included evidence set

No study has a completed inclusion decision under this protocol yet.

| Study ID | Included report IDs | P/S aliases | Publication status | RQ/theme tags | Extraction/appraisal status | Confirmed by/date |
| --- | --- | --- | --- | --- | --- | --- |

Only confirmed inclusions enter this register. Generate PRISMA totals from sections A-E and the search log after reconciliation. Do not use the number of Markdown notes or items in Zotero as the included-study count.

## Evidence synthesis

Status updated 13 October 2026: the preserved preliminary synthesis from 66 AI-assisted notes is supplemented by the [accepted-scope comparative investigation](../investigations/004-approved-scope-and-comparative-synthesis.md), primary-source checks and resource findings. This is not the final synthesis of a PRISMA-selected evidence set. Selection, source verification where needed, critical appraisal and student review remain pending.

The next four comparators sharpen the test design. [P56 clinical RAG versus long context](../papers/P56-clinical-rag-versus-long-context.md) finds that retrieval's value differs across imaging, antibiotic timelines and diagnosis and documents missing gold medication mentions; compare architecture conditions per task, including an evidence-oracle diagnostic. [P57 hindsight bias](../papers/P57-clinical-hindsight-bias.md) supports a strict consultation-time cutoff, while [P58 ChemoTimelines](../papers/P58-chemotimelines.md) separates note-level medication/time extraction from patient-level aggregation. [P59 ExpRAG](../papers/P59-exprag-discharge-qa.md) retrieves *other patients* for discharge decisions, a distinct condition that should never be conflated with evidence from the target patient's chart. Together they motivate synthetic cases with dated contradictions, stopped/restarted drugs, held-out future events and clinically similar but treatment-incompatible patients; these hypotheses need formal screening and empirical testing.

[P60 MedCache](../papers/P60-medcache.md) is a close temporal-agent comparator: its patient facts have event and availability times, validity intervals and provenance; its benchmark includes medication transitions and cross-specialty questions. The paper is a preprint using real MIMIC records and a trained, multi-component pipeline. Its main result and separate fixed-seed ablation should not be conflated. For this thesis, test the simpler as-of-time state representation and evidence cutoff first, then evaluate whether routing or multiple agents add value on synthetic cases.

[P61 MedAgentBench](../papers/P61-medagentbench.md) supplies an interactive EHR-agent benchmark and a valuable distinction between read-only queries and actions. Its patient profiles derive from de-identified real records, and the accessible manuscript conflicts on whether POST actions were executed or only checked. It should inform tool-call and time-window validation, not be presented as a fully synthetic corpus or evidence that a medication-support agent is clinically safe.

[P62 FHIR-AgentBench](../papers/P62-fhir-agentbench.md) adds a useful evaluation decomposition: gold resource IDs allow retrieval precision/recall to be measured independently from final-answer correctness, and empty-answer questions are retained. Its MIMIC-derived cases are real de-identified records, so the same labels and no-answer challenges should be recreated on synthetic histories rather than imported into the prototype.

[P63 dual-stream reconciliation](../papers/P63-dual-stream-reconciliation.md) addresses a close problem: newly reported medication use can disagree with an older structured record. Its isolated discrepancy detection falls from 84.4% to 70.8% when upstream memory extraction is included, illustrating why extraction and reconciliation need separate metrics. The study mixes real coaching transcripts with synthetic cases and uses generated severity labels, so only its design lessons—not the entire corpus or a safety-effect claim—transfer to this synthetic physician-support thesis.

[P64 AMREC](../papers/P64-amrec.md) is a close medication-list comparator: it distinguishes imported prescriptions from confirmed, corrected, stopped or newly reported use. The accessible source in this pass was limited to search-indexed medRxiv excerpts; its extraction and dialogue-test figures need full-text verification, and they do not demonstrate physician benefit or alert safety.

### Extraction fields for each eligible study

Use the [paper template](../papers/TEMPLATE.md), adding evidence locations for these fields. `Not reported`, `not applicable` and `not checked` are different values; none should silently become `absent`.

| Dimension | What to extract |
| --- | --- |
| Identity and provenance | Study/report IDs, P/S alias, run/source route, DOI, versions, publication status, eligibility decision |
| Task and intended user | Patient-history QA, summarization, reconciliation or another task; physician assistance versus autonomous decision-making |
| Data | Source, real/de-identified/synthetic provenance, language, patient/encounter/question counts, availability and reuse constraints |
| Evidence inputs | Narrative notes, structured fields, external knowledge, modality boundaries and what each comparator can access |
| Method | Retrieval, structured tools, direct context, tuning, agent planning, memory and preprocessing |
| Time and clinical status | Event versus recording time, consultation cutoff, active/discontinued/refuted information, contradictions |
| Comparisons | Baselines, matching of models/data/budgets, development/test separation, label feedback and contamination risks |
| Outcomes | Answer quality, temporal correctness, source support, missing-information handling, clinician assessment, cost/latency |
| Uncertainty and appraisal | Metric definitions, confidence/repetition, sample size, robustness, code/data availability, reporting limitations |
| Interpretation | Author claims versus demonstrated findings versus our inference; applicability and contrary evidence |

### Preliminary comparison of first-pass notes

Provisional roles below do not replace eligibility. Details and source locations are in the linked notes.

| Paper | Demonstrated task / contribution | Implication for our design | Boundary to preserve |
| --- | --- | --- | --- |
| [P01 MedRAG](../papers/P01-medrag.md) | Medical-knowledge retrieval and QA comparisons | Include appropriate retrieval baselines | Background candidate; not patient-history evidence |
| [P02 longitudinal summarization](../papers/P02-temporal-clinical-summarization.md) | Historical context, direct generation, RAG and event-extraction comparisons | Test the effect of history and representation rather than assuming more context helps | Task/data differ; retrospective access can differ from information available at T |
| [P03 TIMER](../papers/P03-timer.md) | Temporal instruction tuning and evaluation coverage | Design questions spanning multiple dates and evaluate their evidence | Temporal scores do not establish medication safety; patient provenance remains distinct from generated QA |
| [P04 EHRAgent](../papers/P04-ehragent.md) | Structured multi-table QA with code and execution feedback | Compare structured operations with narrative retrieval | Executable code is not a correct answer; memory/scoring protocols affect interpretation |
| [P05 ALCE](../papers/P05-alce.md) | General-domain cited-answer generation and separate correctness/citation metrics | Evaluate each clinical claim's answer correctness and source support separately | Background method only; its NLI metric and results are not validated for Portuguese patient histories |
| [P06 Synthea](../papers/P06-synthea.md) | Synthetic longitudinal EHR generation and early disease-module validation | Consider a versioned synthetic event backbone | Background data method; generation does not validate note quality, interactions or assistant performance |
| [P07 ACI-BENCH](../papers/P07-aci-bench.md) | Fictitious visit dialogue-to-note generation with source-alignment cleaning | Trace synthetic note claims to inputs and audit unsupported details | Encounter-level pairs, not linked multi-visit histories or physician QA |
| [P08 EHR-RAG](../papers/P08-ehr-rag.md) | Structured long-horizon EHR prediction with event/time-aware retrieval | Test time- and event-sensitive retrieval against simpler methods | Background prediction-only preprint; reporting inconsistencies require clarification |

Do not compare the papers' numerical scores directly: their tasks, data and metrics differ. Expand this matrix with all eligible studies, including systems that already address the proposed combination.

The additional first-pass notes sharpen four comparisons without changing formal eligibility: [P15 DrugEHRQA](../papers/P15-drugehrqa.md) and [P19 EHRCon](../papers/P19-ehrcon.md) motivate combined narrative/structured medication and consistency tasks; [P17 LongHealth](../papers/P17-longhealth.md), [P18 EHRNoteQA](../papers/P18-ehrnoteqa.md) and [P40 Lost in the Middle](../papers/P40-lost-in-the-middle.md) motivate long-history and evidence-position tests; [P25 DDI detection](../papers/P25-ddi-detection.md) and [P26 allergy reconciliation](../papers/P26-allergy-reconciliation.md) motivate positive, negative and changed-status safety cases; [P32 Synthea validity](../papers/P32-synthea-validity.md), [P35 Brazilian Portuguese extraction](../papers/P35-brazilian-portuguese-extraction.md) and [P36 European Portuguese benchmark](../papers/P36-european-portuguese-benchmark.md) constrain data and language claims. [P37 FActScore](../papers/P37-factscore.md), [P39 ARES](../papers/P39-ares.md) and [P41 Attribute or Abstain](../papers/P41-attribute-or-abstain.md) suggest separate checks of factual support, retrieval quality and justified abstention. These are design implications, not direct cross-paper effect estimates or evidence of clinical safety.

[S01 NHS synthetic notes](../papers/S01-nhs-synthetic-clinical-notes.md) is a promising longitudinal corpus candidate, subject to raw-file access and scenario-ground-truth checks; [S02 RAGAs](../papers/S02-ragas.md) offers three distinct evaluation dimensions but no clinical safety validation.

The newer close comparators narrow the thesis positioning. [P47 HELIOT](../papers/P47-heliot.md) already studies an LLM-based adverse-reaction decision-support system with synthetic cases, while [P50 pharmacist co-pilot](../papers/P50-medication-safety-copilot.md) tests a human-plus-model mode; neither accessible source establishes benefit for this exact physician-facing longitudinal synthetic workflow. [P52 synthetic CKD medication review](../papers/P52-ckd-medication-benchmark.md) shows that open-ended, context-dependent traps can reveal omissions hidden by simpler questions, but it is a non-peer-reviewed, model-only preprint. [P55 medication discontinuation](../papers/P55-medication-discontinuation.md) makes active/stopped/neither classification and end-to-end error propagation an explicit requirement. A defensible question is therefore whether **dated evidence retrieval plus medication-state reconstruction** helps a physician review synthetic longitudinal cases, with false alerts and unsupported claims measured separately; novelty remains to be tested against formal-search results.

For data and evaluation, [P53 Synthetic Hospital](../papers/P53-synthetic-hospital.md) is a candidate released synthetic longitudinal corpus with graph-linked references, while [P54 LongMedBench](../papers/P54-longmedbench.md) offers a real-data temporal task taxonomy, not directly reusable records. [P44 shared task](../papers/P44-archehr-qa-shared-task.md), [P48 dataset](../papers/P48-archehr-qa-dataset.md), and [P49 automated evaluation](../papers/P49-archehr-qa-automated-evaluation.md) form one ArchEHR-QA dataset family and should not be counted as independent datasets or evidence of individual-answer safety. [P51 RASTeR](../papers/P51-raster.md) motivates dated-distractor tests, but its general-domain, multi-call method has no clinical validation. Before choosing a corpus, inspect licences and sample charts; before choosing an architecture, compare simple full-context, retrieved-context and agent conditions on the same synthetic cases.

### From evidence to a defensible research question

| Candidate issue | Current basis | Evidence still needed | Possible test, if justified |
| --- | --- | --- | --- |
| Narrative and structured evidence may complement each other | P02/P04 address different representations and task settings | Closest combined approaches and matched comparisons; read P15/P19 and other formal-search candidates | Hold synthetic facts/questions/model constant; compare text retrieval, structured tools and combined access |
| Dates and changing status can affect an answer | P02/P03 motivate temporal boundaries and multi-event questions | Evidence on medication discontinuation, allergy confirmation/refutation and timestamp provenance | Cases at explicit T with event and recording dates and known expected status |
| Fluent or executable outputs may still lack support | P01/P04 and P05's general-domain citation evaluation motivate separate checks | Comparable clinical source-support and abstention evaluations, including negative cases | Score facts, citations, temporal status and missing-information handling separately |
| Transfer to synthetic Portuguese histories is uncertain | It is a project constraint, not an established literature gap | Data-generation validity, language-specific work and closest controlled evaluations | Bound claims to reviewed synthetic scenarios; test language/data effects explicitly where feasible |

These are hypotheses to investigate. A failure to retrieve a paper is not proof that no such work exists. A different dataset/language alone does not prove novelty, and synthetic performance does not establish clinical effectiveness.

### Writing the resulting review

Write the methodology chapter from the protocol, executed queries, criteria and reconciled flow. Write the state-of-the-art chapter from task-based comparisons and appraisals, not a sequence of isolated paper summaries.

For each proposed gap, use this chain: **closest studies and source pages -> what they actually evaluate -> remaining uncertainty relevant to our scope -> bounded research question -> comparison and measures that could answer it**. Record evidence that weakens the proposed gap and revise the project if the combination has already been adequately studied.

Keep a claim ledger as the evidence develops:

| Claim ID | Proposed statement | Supporting/contradicting study IDs + pages | Type: finding / author limitation / inference | Confidence and unresolved check | Consequence for thesis scope |
| --- | --- | --- | --- | --- | --- |

The final included set and completed appraisal are still pending. The existing analyses can be reused after traceability and eligibility checks; no rewrite of their scientific content is required merely to adopt this workflow.

## Work plan

Goal: complete the evidence and feasibility decisions within the accepted thesis scope, then freeze independently checked cases and experimental comparisons. The accepted title/topic is preserved; alternative implementation/comparison choices do not reopen it. This plan uses working days and should be adjusted to availability and the actual meeting date.

Current priority: consolidate the existing search/selection artefacts offline, confirm eligibility/source coverage and refine the source-supported synthesis. Resource investigations and an initial case protocol have now been completed. There is no target number of included papers. The working-session schedule is a planning aid; if screening is incomplete by the meeting, report progress and pending work explicitly instead of selecting only enough papers to meet a quota.

### Historical progress as of 6 October 2026

- Completed: reviewed the repository's README and exploration plan against the supplied proposal and the student's clarification.
- Completed: drafted the [six-sentence problem statement and three clinical questions](../problem-statement.md) for an agent assisting physicians using synthetic patient records.
- Completed: added the [initial proposal in English](../../docs/proposal/README.md) with provenance and separate qualifications.
- Completed: prepared the [P01 MedRAG first-pass reading note](../papers/P01-medrag.md), including results verified against the source with their experimental conditions, the authors’ limitations separated from those identified during reading, and implications for the thesis.
- Completed: prepared the [P02 longitudinal clinical summarization reading note](../papers/P02-temporal-clinical-summarization.md), including checked results, temporal evaluation boundaries, limitations, and five candidate questions for synthetic trajectories.
- Completed: prepared the [P03 TIMER reading note](../papers/P03-timer.md), including checked results, supplement review, public resource availability, and six proposed temporal scenarios using fully synthetic histories.
- Completed: prepared the [P04 EHRAgent reading note](../papers/P04-ehragent.md), including checked benchmark results, execution versus answer quality, memory feedback requirements, resource availability and implications for structured tools over synthetic histories.
- Completed: prepared the [P05 ALCE reading note](../papers/P05-alce.md) as background on answer correctness versus citation support; its general-domain scores do not establish clinical performance (30 September 2026).
- Completed: prepared [P06 Synthea](../papers/P06-synthea.md), [P07 ACI-BENCH](../papers/P07-aci-bench.md) and [P08 EHR-RAG](../papers/P08-ehr-rag.md) first-pass notes (1 October 2026). They address synthetic trajectories, note provenance and temporal retrieval respectively; P08's reported cross-model comparison needs clarification.
- Completed: prepared P09–P43 AI-assisted first-pass notes (1 October 2026), with paper-specific source and access limits documented in each file. This expands the exploratory reading record but does not constitute a formal review inclusion decision or the student's own critical appraisal.
- Completed: prepared P44–P64 exploratory notes (1 October 2026), including medication-safety comparators P47/P50/P52/P55/P63/P64, the synthetic longitudinal corpus candidate P53, and temporal/evidence comparisons P56–P62. P44/P48/P49 reuse the ArchEHR-QA dataset family; source-access caveats and preprint status remain in each note.
- Completed: prepared the supplementary [S01 NHS synthetic notes](../papers/S01-nhs-synthetic-clinical-notes.md) and [S02 RAGAs](../papers/S02-ragas.md) first-pass notes (1 October 2026); inspect S01 raw files and independently check evaluation metric settings before use.
- Completed: restructured the research workflow around a [draft PRISMA-oriented protocol](#prisma-review), search/selection logs, a pending flow diagram and the preserved 66-reference seed inventory. A [PubMed count pilot](#pubmed-pilot) compared broad Q0 and focused Q1 on 6 October 2026.
- Historical pending list on 6 October: query/seed validation, other-source piloting, formal selection, student review and raw sample inspection. The 13 October progress table below supersedes the query/seed and sample-inspection items; comprehensive eligibility and model experiments remain outstanding.

These are AI-assisted research outputs, not a record of the student's personal reading or a completed systematic review. P01–P64 and S01–S02 notes remain available; their formal review eligibility is still pending.

### Current progress and next working sessions, 13 October 2026

| Work item | Result now available | Remaining action |
| --- | --- | --- |
| Accepted scope | Formalization transcribed with source hash; operational question and objectives mapped | Agree final bounded clinical coverage without changing the topic |
| Elicit evidence | Frozen committed exports, recomputed counts, 13-record diagnostic register and one recovered report | Student screening/appraisal, version matching and access follow-up across the selected set |
| Source coverage | Direct v0.2 PubMed pilot executed: Q0 14,821 / Q1 2,493, four DOI-matched seeds retrieved; Elicit and additional-source history preserved | Complete record-level coverage/export validation; execute accessible planned sources or document a justified amendment |
| Comparative synthesis | Close studies, limits and H1–H4 hypotheses in Investigation 004 | Verify remaining source/report uncertainties and final literature positioning |
| Synthetic data | Actual sample/file audit for Synthea, NHS Silver and Synthetic Hospital | Pin the final backbone and construct/check Portuguese scenario layers |
| Portuguese medication/semantic sources | Official source families, R01–R03 candidate evidence and six equivalent plain/RDF query outputs | Independent clinical review; national mappings; CPARA distribution/terms; full semantic comparison |
| Evaluation | Fourteen illustrative case cards, reference semantics, outcomes and comparisons | Independent case/narrative adjudication, final split and outcome freeze before implementation |
| Writing/article | Thematic review structure and reproducibility requirements specified | Draft chapters progressively; prepare article around actual experimental results |

No paid Elicit rerun is a prerequisite. Reading priorities guide scheduling, not eligibility quotas. Confirm every ultimately included report, record one primary full-text exclusion reason where applicable, and retain pending retrieval/uncertainty outcomes explicitly. A reviewer sample cannot substitute for final inclusion decisions across the selected set.

### What to bring to the meeting

- The problem and main hypothesis, each in one sentence.
- The search protocol, exact executed queries, current selection counts and unresolved screening work.
- A comparison of assessed papers: task, data, method, metrics, limitations and relevance, labelled by review status.
- A preferred dataset candidate, an alternative, and identified gaps.
- A proposed experimental comparison, with expected outcomes defined before implementation.
- The accepted topic, bounded case coverage, semantic comparison and specific source/clinical-review decisions.

The initial files in this repository help with screening but do not count as completed personal reading. A working prototype is not necessary to demonstrate progress at this meeting.

## Dissertation template mapping

The separate `tmdei-dissertation` template remains unchanged. A later chapter mapping is: `ch1` for the problem and research questions; `ch2` for this search and PRISMA methodology; `ch3` for synthesis and research positioning; `appendixA` for complete queries and selection records; and `mainbibliography.bib` for references. This is a proposal for writing, not a claim that the template already implements it.
