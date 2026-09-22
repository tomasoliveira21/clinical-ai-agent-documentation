# Research questions and search strategy

## Confirmed project context

The intended agent assists physicians, and all patient records used for development and evaluation are synthetic. The [problem statement](problem-statement.md) defines the initial tasks and a candidate research question. Both longitudinal history review and medication safety remain in scope; the options below concern research emphasis and require discussion with the supervisors. General pharmacological knowledge may come from published sources.

## Scope options for discussion

**Option A, suggested initial focus:** querying synthetic longitudinal histories in Portuguese by combining notes, structured events, and time. Candidate question: does this combination improve factual correctness, evidence retrieval, and citations compared with text-only RAG?

**Option B, with a stronger safety focus:** evidence-based detection of a bounded set of allergies and drug interactions, comparing rules over structured data with LLM-assisted extraction and retrieval. Case selection and labels require explicit pharmacological sources and validation agreed with the supervisors.

The options can be combined, but one should be the main contribution. Generating Portuguese notes can be a means of evaluating the system; making it an additional contribution increases the validation effort.

Prioritising longitudinal queries as the main contribution would involve adjusting the original medication safety scope. This change should be discussed with the supervisors; during this fortnight, the feasibility of both components will be investigated.

Related work already combines EHRs, retrieval, and temporal reasoning. The originality of the intended combination has not yet been established. See the [literature](literature.md).

## Questions guiding exploration

1. Which clinical questions require narrative notes, and which can be answered exactly from structured fields?
2. How should current medication, past medication, negated information, and uncertain allergies be represented?
3. Which synthetic data preserve identity, encounter sequences, and traceable evidence?
4. Which source provides usable interactions, and what information is missing for individual allergies?
5. What measurable improvement would justify an agent rather than a fixed workflow?
6. How can an answer containing citations be distinguished from one actually supported by those citations?

Specify the meaning of “hybrid”: (a) lexical + vector retrieval; (b) text + structured queries; (c) combination with pharmacological rules. These are distinct dimensions and do not all need to be introduced in the same experiment.

## Proposed literature search

Search PubMed, ACL Anthology, and publisher websites; use Google Scholar and, where institutional access is available, Scopus/IEEE Xplore for discovery. Check arXiv for recent work, marking preprints explicitly. Start with 2023–2026 and retain earlier foundational references such as Synthea.

Queries to adapt to each search engine, not yet executed as a systematic protocol:

```text
("electronic health records" OR "clinical notes") AND
("retrieval augmented generation" OR RAG) AND (longitudinal OR temporal)

("synthetic clinical notes" OR "synthetic patients") AND
(longitudinal OR Synthea OR Portuguese)

("drug drug interaction" OR "drug allergy") AND
("clinical decision support" OR "large language model")

("electronic health records") AND (agent OR "tool use") AND evaluation

("retrieval augmented generation") AND (citation OR faithfulness OR evaluation)
```

Include studies with an identifiable task, described data, and an evaluation useful to the thesis. Keep papers using real data as related literature, even when those data will not be used in the project. Exclude duplicates and proposals lacking enough detail to support a conclusion; record the reason. Follow references from core papers and later work citing them.

Record each search: date, engine, exact query, filters, actual observed result count, selected references, and exclusion reasons. Do not retrospectively fill in counts using estimates.

## Initial search record

On 22 September 2026, targeted web discovery and verification of primary pages for papers, datasets, and documentation were performed. Abstracts, metadata, and selected methods/limitations sections were consulted. The lists in this repository result from that screening; they do not constitute an exhaustive bibliographic database search.

After each reading, write down its implications for the thesis. A synthesis should compare studies with each other rather than simply accumulate summaries.
