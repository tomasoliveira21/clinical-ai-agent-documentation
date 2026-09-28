# Search strategy: broad query to selected evidence

Version 0.1-draft, 28 September 2026. **All queries below are planned, not executed or validated for retrieval.** This replaces article-by-article keyword suggestions as the review's canonical search design. Exact executed syntax, warnings and counts belong in the [search log](search-log.md).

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

**Q0: M AND (H OR P), broad exploratory query.** A database-neutral expanded version is:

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

**Q1: M AND P, proposed core-review query.** Refine the broad context to the P terms above, retaining the whole M block. This removes general medical-knowledge work from the main search focus while preserving patient-record methods and benchmarks. The exact Scopus/PubMed drafts are below. Pilot Q0 and Q1 with the same fields and limits so their differences are interpretable.

**Q2-T = Q1 AND T** and **Q2-M = Q1 AND S** provide focused views of temporal and medication-related work. They are not consecutive requirements: a temporal summarization paper need not mention drugs, and a structured medication question need not use the word longitudinal. Their union is not the definition of all eligible work. Eligible Q1 results outside both views remain eligible.

The intended path is therefore **broad Q0 exploration -> documented Q1 scope refinement -> deduplication -> title/abstract screening -> full-text eligibility -> included studies**, with Q2 views helping thematic analysis. Query refinement happens before the formal set is frozen; screening narrows actual records afterwards. Report pilot hit differences separately from PRISMA exclusion counts.

Do not add `synthetic`, `Portuguese`, `agent`, `RAG`, `longitudinal` and `drug interaction` as simultaneous mandatory terms. That would omit important comparators and could manufacture an apparent gap. Likewise, do not use broad `NOT image`/`NOT multimodal` exclusions: assess the eligible text/structured component during screening.

## 3. Draft platform translations of Q1

**Scopus Advanced Search, title/abstract/keywords:**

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

**PubMed, title/abstract plus the EHR subject heading:**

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
AND ("2018/01/01"[Date - Publication] : "2026/09/28"[Date - Publication])
```

The end date is a draft for today, **not a claim that a search ran today**. Replace it with the actual run date. Inspect Search Details and phrase warnings; document any changes. The controlled-vocabulary term intentionally supplements the text terms and therefore is not an identical field translation of Scopus. [PubMed search help](https://pubmed.ncbi.nlm.nih.gov/help/) explains field tags, phrases and wildcards.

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
