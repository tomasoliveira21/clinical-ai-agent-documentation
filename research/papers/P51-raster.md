# P51 — RASTeR: robust temporal reasoning under noisy retrieval

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P51. Schumacher, D. et al. (2025). *RASTeR: Robust, Agentic, and Structured Temporal Reasoning*. Proceedings of IJCNLP–AACL 2025, 3098–3123.
- **DOI or official URL:** [ACL Anthology paper](https://aclanthology.org/2025.ijcnlp-long.166/); [official PDF](https://aclanthology.org/2025.ijcnlp-long.166.pdf); [author code](https://github.com/danschumac1/RASTeR).
- **Year and publication:** 2025 peer-reviewed conference paper.
- **Historical source-check status:** AI-assisted reading of the official PDF on 1 October 2026, covering method (pp. 3100–3102), datasets/results (pp. 3102–3105), and limitations (p. 3106). Student verification of the full paper and code pending; Zotero link pending.
- **Thesis question:** How should a retrieval-based assistant handle outdated, temporally contradictory or irrelevant passages before answering a time-specific question?
- **Review traceability:** New exploratory P51 under draft protocol v0.1. Provisional **background-method candidate**, not a clinical evaluation; formal search, record/report/study IDs, eligibility decision and reviewer pending.
- **Query retrieval:** Discovered from related temporal-RAG literature; no verified Scopus export hit.
- **Extraction/appraisal:** Data are general-domain temporal QA, not medical records. Main results in Tables 1–2; resource cost and missing graph validation in the Limitations section.

## Problem and contribution

Retrieved text can be irrelevant, stale or date-altered. RASTeR separates assessing the retrieved context from generating an answer: it checks relevance and temporal coherence, builds a temporal knowledge graph (TKG) from usable evidence, optionally corrects dates, and then reasons over the graph. If it deems context unusable, it falls back to the model's parametric knowledge. The authors mention clinical event ordering as a motivation, **but do not evaluate a clinical task**.

## Data and method

The paper evaluates four temporal-QA benchmark families: MenatQA, TimeSensitiveQA, TempReason and UnSeenTimeQA. Examples concern general facts or synthetic logistics problems; none contains longitudinal EHRs or medication decisions. To stress retrieval, the authors replace gold passages with other questions' passages, modify date expressions by rule, remove context, or add distractor passages. This creates controlled noise rather than an end-to-end search over clinical notes.

The context evaluator examines question entities, chronological consistency, date alignment and agreement with model knowledge. A TKG builder converts overlapping 12-sentence chunks into timestamped entity relations; a correction step can infer replacement time spans. An answerer selects graph nodes as support. The paper's own example of falling back to memorized facts is risky for clinical use: if a chart passage conflicts with the model's prior, the system must not silently replace patient evidence with generic assumptions. Any thesis adaptation should retain the original source, expose disagreement and abstain or request review.

## Evaluation

Baselines are few-shot prompting, a structured reasoning prompt and a simpler TKG prompt, across Gemma-3-12B, GPT-4o-mini and Llama-3.1-8B. The main Table 1 reports average answer accuracy across three benchmark families and four context conditions. RASTeR versus the best listed baseline averages **0.294 versus 0.293** for Gemma, **0.311 versus 0.286** for GPT-4o-mini, and **0.238 versus 0.238** for Llama, where the last is a tie with the simple TKG prompt. These are modest aggregate gains, not evidence of broad clinical reliability. On the irrelevant-context-only slice (Table 2), the corresponding RASTeR averages are 0.228, 0.171 and 0.165; the GPT reasoning prompt scores 0.155 overall but beats RASTeR on one TempReason slice.

The paper also reports 75% accuracy with 40 distractors in a needle-in-the-haystack experiment, over 12 percentage points above the next method in that setting (abstract and pp. 3103–3104). This robustness test does not show that dates, graph edges or citations are individually correct. The authors report 3–4 model calls and roughly **4.64×** the tokens of a single prompt per query (limitations/Table 8).

## Limitations

**Acknowledged by authors:** Additional call/token cost; generated temporal graphs were not tested against gold graphs; weaker performance on abstract temporal generalization; future work needed for multi-hop and multiple valid time-dependent answers.

**Identified for this thesis:** No clinician, EHR, medication or patient-safety evaluation. Perturbing dates with regex and drawing an unrelated passage does not recreate subtle clinical contradictions such as medication cessation, renewed prescriptions, historical allergy labels or uncertain onset. A model's parametric knowledge is not a trustworthy substitute for missing or conflicting patient facts. The paper does not establish safe evidence correction or as-of-date status in clinical histories.

## Implications for the thesis

Use this as a **test-design and method inspiration**, not a clinical baseline that has been validated for the thesis. Synthetic cases can place the right medication fact amid dated distractors and obsolete entries. Evaluate retrieval relevance, correct event ordering, answer correctness, explicit uncertainty, source citation and the frequency of invented graph edges separately. Prefer preserving contradictory chart evidence and surfacing it for physician review over automatic replacement from model memory. Compare a simple evidence-filtering baseline before adding multi-agent calls, given the modest main-table gains and cost.

## Further references

1. [P03 TIMER](P03-timer.md): clinical longitudinal time reasoning rather than general-domain QA.
2. [P02 longitudinal summarization](P02-temporal-clinical-summarization.md): event ordering in clinical records.
3. [P39 ARES](P39-ares.md): another evaluation perspective for RAG, with its own scope limits.


## Direct-source scope check, 17 October 2026

The [new source check](../prisma/runs/2026-10-17/README.md) identifies general-domain temporal QA datasets; retain as methodological background. This is an assistant scope proposal, not a student reading or final eligibility decision. The source remains useful and its original note is preserved.
