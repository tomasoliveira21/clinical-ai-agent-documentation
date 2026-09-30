# Search strategy: broad query to selected evidence

Version 0.1-draft, first drafted 28 September 2026; explanation and platform pairs expanded 30 September 2026. The concept blocks and eligibility scope are unchanged. **All queries below are planned, not executed or validated for retrieval.** This replaces article-by-article keyword suggestions as the review's canonical search design. Exact executed syntax, warnings and counts belong in the [search log](search-log.md).

## Reading the funnel

There are two distinct kinds of narrowing:

1. **Develop the search:** pilot a broad query Q0, then focus on patient records in Q1. Inspect the difference, justify refinements and freeze the actual source-specific queries before the formal review runs.
2. **Select the evidence:** execute the frozen core query, preserve its results, remove duplicates and apply the eligibility criteria to titles/abstracts and full texts. These actual record/report decisions supply the PRISMA counts.

PRISMA reports the selection process; it does not require a series of progressively narrower queries. Q0 is our proposed exploratory step. The [PRISMA flow and screenshot mapping](prisma-flow.md#mapping-to-the-supplied-prisma-image) explain where formal records enter the diagram.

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

This diagram explains the proposed database route, not observed results. Citation searches and previously identified candidates have a separately documented supplementary route in the full [PRISMA working flow](prisma-flow.md). Q2 views do not gate inclusion.

| Stage | Question answered | What changes? | Role in this review |
| --- | --- | --- | --- |
| Q0: `M AND (H OR P)` | Which language-model, retrieval and query approaches address healthcare information? | Broad healthcare terms or patient-record terms can satisfy the context block | Exploratory pilot; discover vocabulary and noise |
| Q1: `M AND P` | Which of those approaches work with patient-specific records? | Require the patient-record context; keep the same method alternatives | Focused pilot, then proposed formal core search after freezing |
| Q2-T: `Q1 AND T` | Which Q1 records explicitly mention temporal concepts? | Add a temporal concept block | Optional thematic view |
| Q2-M: `Q1 AND S` | Which Q1 records explicitly mention medication/allergy concepts? | Add a medication/allergy block | Optional thematic view |
| Eligibility screening | Which retrieved studies actually meet C1-C6? | Assess the content of records and reports against the protocol | Determines final inclusion and exclusion reasons |

The study set follows the research question and eligibility criteria. The goal is not to construct a query whose final results are exactly P01-P04, or to reduce results until a preferred number of papers remains.

## 1. General concepts

The search begins with methods for clinical information tasks, then focuses on patient records. A general query should find alternatives to the proposed solution, including approaches without RAG or agents.

| Block | Meaning | Draft terms |
| --- | --- | --- |
| M | Models, retrieval and relevant query methods | "large language model*", "language model*", LLM, LLMs, "retrieval augmented generation", "retrieval-augmented generation", "question answering", "text-to-SQL", "text to SQL", "information retrieval", "text summar*", "clinical summar*", "tool use", "tool-use", "code generation" |
| H | Broad healthcare context | clinical, medical, biomedical, healthcare, pharmacology |
| P | Patient-record context | "electronic health record*", "electronic medical record*", EHR, EHRs, EMR, EMRs, "clinical record*", "clinical note*", "patient record*", "patient histor*", "clinical document*", "discharge summar*", "clinical summar*" |
| T | Time | longitudinal, temporal, timeline*, "time aware", "multi visit", "medication history" |
| S | Medication/allergy focus | medication*, drug*, prescription*, allerg*, "medication reconciliation", "drug interaction*" |

Including question answering, retrieval, summarization and tool/code terms in M preserves relevant non-LLM methods and benchmark comparators admitted by C2. This broadens the method family deliberately; it does not imply that every QA paper is eligible. Terms and acronyms need pilot inspection for false positives and missed terminology.

## 2. Broad query and refinement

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
 OR "discharge summar*" OR "clinical summar*")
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
 OR "discharge summar*" OR "clinical summar*")
```

**What exactly narrowed?** In Q0, `clinical`, `medical`, `biomedical`, `healthcare` or `pharmacology` can satisfy the context requirement without any patient-record term. Q1 removes that alternative: a record must now match P. `OR` joins alternatives within each block; `AND` requires both blocks. Asterisks express word variants subject to the database's syntax.

For the same database snapshot, unchanged method/P blocks, fields and filters, every Q1 match should also match Q0: `Q1 = M AND P` implies `Q0 = M AND (H OR P)`. Check this in the pilot rather than assuming displayed totals prove it. Updates to the index or different platform translations can change the observed relationship. Counts across different databases are not nested sets.

Both queries are planned strings, not reconstructions of how the existing references were originally found. Preserve the old references' exploratory provenance.

**Q2-T = Q1 AND T** and **Q2-M = Q1 AND S** provide focused views of temporal and medication-related work. They are not consecutive requirements: a temporal summarization paper need not mention drugs, and a structured medication question need not use the word longitudinal. Their union is not the definition of all eligible work. Eligible Q1 results outside both views remain eligible.

The intended path is therefore **broad Q0 exploration -> documented Q1 scope refinement -> deduplication -> title/abstract screening -> full-text eligibility -> included studies**, with Q2 views helping thematic analysis. Query refinement happens before the formal set is frozen; screening narrows actual records afterwards. Report pilot hit differences separately from PRISMA exclusion counts.

Do not add `synthetic`, `Portuguese`, `agent`, `RAG`, `longitudinal` and `drug interaction` as simultaneous mandatory terms. That would omit important comparators and could manufacture an apparent gap. Likewise, do not use broad `NOT image`/`NOT multimodal` exclusions: assess the eligible text/structured component during screening.

## 3. Draft platform translations of Q0 and Q1

### 3.1 Scopus Advanced Search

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
   OR "discharge summar*" OR "clinical summar*")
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
   OR "discharge summar*" OR "clinical summar*")
)
AND PUBYEAR > 2017 AND PUBYEAR < 2027
```

The upper year is drafted for a 2026 run; update it when running later. Record the actual search date, inspect online-first/future-dated records against the protocol, and do not confuse a publication-year limit with the date the search was executed. See the [official Scopus field guide](https://dev.elsevier.com/sc_search_tips.html).

### 3.2 PubMed

Use title/abstract plus the EHR subject heading. The full P block, including the MeSH alternative, is identical in Q0 and Q1; otherwise the intended nesting would not be preserved.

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
 OR "clinical document*"[tiab] OR "discharge summar*"[tiab]
 OR "clinical summar*"[tiab])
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
 OR "clinical document*"[tiab] OR "discharge summar*"[tiab]
 OR "clinical summar*"[tiab])
AND ("2018/01/01"[Date - Publication] : "2026/09/30"[Date - Publication])
```

The end date `2026/09/30` is a drafting example, **not a search date**. Replace it with the actual run date in both queries. The earlier unexecuted draft used `2026/09/28`; no historical run is being changed. Inspect Search Details and phrase warnings; document any changes. The controlled-vocabulary term intentionally supplements the text terms and therefore is not an identical field translation of Scopus. [PubMed search help](https://pubmed.ncbi.nlm.nih.gov/help/) explains field tags, phrases and wildcards.

### 3.3 Other sources

**IEEE Xplore / ACM Digital Library:** use the same M AND P concepts with their advanced-search title, abstract and keyword/metadata controls, subject to interface limits. Exact platform syntax remains pending interface validation; the neutral expression is not labelled as a tested command. Log every split query if term limits require several runs, preserve OR coverage, and deduplicate their combined exports. Do not silently drop concepts or use full text for one source while claiming the same fields across all sources.

**ACL Anthology and citation searching:** log each targeted query and its search mechanism as a supplementary route. A web `site:` search does not establish complete Anthology coverage. Citation searches require a seed, direction, source and date. Confirm each candidate in its primary publication record.

## 4. Supporting searches

These maintain background for the dissertation without forcing it into the core patient-record evidence set. No date floor is imposed on foundational background searches; record the actual limits. These are conceptual drafts, requiring platform translation.

| ID | Strand | Draft expression |
| --- | --- | --- |
| BG-R | RAG and agent foundations | ("retrieval augmented generation" OR "retrieval-augmented generation" OR "tool use") AND ("language model*" OR agent*) |
| BG-E | Evidence/citation evaluation | ("language model*" OR "retrieval augmented generation") AND (citation* OR attribution OR faithfulness OR factuality OR abstention) |
| BG-D | Synthetic clinical data | ("synthetic patient*" OR "synthetic clinical note*" OR "synthetic electronic health record*" OR Synthea) AND (longitudinal OR generation OR validation) |
| BG-M | Medication and allergy methods/resources | ("drug interaction*" OR "drug allerg*" OR "medication reconciliation" OR "allergy reconciliation") AND ("clinical decision support" OR "natural language processing" OR "language model*" OR "electronic health record*") |
| BG-P | Portuguese clinical language | (Portuguese OR "European Portuguese" OR "Brazilian Portuguese") AND ("clinical note*" OR "clinical text" OR "electronic health record*") |

Store background searches separately from formal core totals. A potentially eligible core study found here can enter through a documented supplementary route and the same eligibility criteria.

## 5. Seed sensitivity and freeze rule

The existing [seed register](seed-register.md) records conceptual relevance only. P02-P04 should be checked during the pilot because they cover distinct eligible approaches. P01 plausibly belongs in Q0/BG-R, but need not enter Q1. No current seed has a verified hit under these queries.

For each seed check, record `indexed?`, `returned by exact run?`, and `if not, why?`. Check source coverage, terminology, fields and filters before changing terms. Change a query for a justified conceptual omission, not by adding a paper title or authors merely to retrieve a favourite. A title lookup may verify coverage but does not prove the general query retrieved it.

Freeze the source roster, limits and Q1 version after the pilot. Preserve the frozen strings in each run block and export all formal hits. Subsequent refinements require an amendment and, where relevant, a rerun. The final set is determined by eligibility, not a target number of papers.

## 6. Relating the existing papers to the search

| Existing note | Conceptual role | What must still be verified |
| --- | --- | --- |
| P01 MedRAG | Q0 or BG-R background candidate: general medical-knowledge retrieval/QA | Source indexing and exact-run retrieval; core eligibility cannot be assumed |
| P02 longitudinal summarization | Q1 core candidate; potentially relevant to Q2-T | Indexing, returned record and eligibility against C1-C6 |
| P03 TIMER | Q1 core candidate; potentially relevant to Q2-T | Indexing, returned record and eligibility against C1-C6 |
| P04 EHRAgent | Q1 core candidate through structured patient-record questions and tools | Indexing, returned record and eligibility; temporal/medication terms need not be mandatory |

These are expected conceptual relationships, not observed query hits or final inclusion decisions. If a paper is missed, check source coverage and the reason before changing the query. A justified new synonym should represent the concept across studies; do not insert authors, paper titles or system names solely to recover preferred articles. An eligible seed absent from the general search can still be considered through a documented supplementary route.

## 7. Explaining the plan to supervisors

Suggested wording **before execution**:

> We propose to start with Q0 to explore language-model, retrieval and question-answering methods in healthcare. We will then pilot Q1, retaining those methods but requiring a patient-record context, because the thesis concerns a physician working with an individual history. After documenting refinements and freezing the queries, we will execute the formal searches and select studies using the protocol. Temporal and medication branches will help organise the evidence. Previously identified papers will be checked for retrieval and eligibility alongside new results.

After execution, replace this proposal with the actual sources, dates, query versions, counts and decisions from the [search log](search-log.md). Do not write that Q0 retrieved the existing papers unless the recorded run demonstrates it. The [pilot comparison record](search-log.md#q0q1-pilot-comparison) separates query refinement from PRISMA exclusions.
