# P08 EHR-RAG reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P08. Lang Cao, Qingyu Chen, and Yue Guo (2026). *EHR-RAG: Bridging Long-Horizon Structured Electronic Health Records and Large Language Models via Enhanced Retrieval-Augmented Generation*.
- Official URL: [arXiv:2601.21340v1](https://arxiv.org/abs/2601.21340); [full text](https://arxiv.org/pdf/2601.21340). The arXiv DOI is `10.48550/arXiv.2601.21340`, not a journal or conference DOI.
- Year and publication: submitted 29 January 2026; **preprint in the consulted source**. Peer review/publication beyond that version was not established in this reading.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main method, results, ablations and Appendices A–C reviewed. Dataset instances, implementation, repeated runs and reported numbers have not been reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how should a physician-assistance system retrieve relevant **early, recent and numeric evidence** from a long dated patient history without assuming that generic text similarity is sufficient?
- Review traceability: previously identified exploratory reference P08. After full-text task inspection, **provisional background retrieval-method candidate**: the evaluated tasks are predictions, outside [protocol 0.1](../prisma/README.md#review-protocol)'s C1 core patient-information-task boundary. Formal query retrieval, record/report IDs, eligibility decision and student confirmation remain pending; see the [seed register](../prisma/README.md#paper-route-register). This is not a completed PRISMA exclusion.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed result or source/run ID claimed.
- Extraction/appraisal: real de-identified EHRSHOT records, English code descriptions, four structured-EHR prediction tasks and classification metrics. Physician question answering, narrative-note grounding, citations, allergy reconciliation and medication-risk alerts are **not tested**.

## Problem and contribution

The authors argue that long structured EHRs can exceed a model's context and that generic RAG may overlook event type, measured values or timing. They propose **EHR-RAG**, a pipeline with three components: event/time-aware hybrid retrieval (ETHER), adaptive iterative retrieval (AIR), and dual-path evidence retrieval/reasoning (DER). The output in this paper is a **predicted class**, not a physician-facing answer to a history question (Sections 1 and 3).

This is relevant as a *nearby method*, especially because it treats a patient record as an ordered event history available by prediction time. It does not settle whether the thesis should use its full multi-step agent design. The paper's prediction results must be kept apart from claims about explainable clinical QA, medication safety or real-world decision support.

## Data and method

All reported experiments use **EHRSHOT**, a benchmark drawn from real, de-identified longitudinal records, not fully synthetic patients. Four tasks are selected: long length of stay, 30-day readmission, acute myocardial infarction and anemia. The first three are binary and anemia has four classes (Section 4.1). Events are mapped from MEDS codes through vocabulary resources to LLM-readable descriptions and serialized as `[time] type - description (value: value)` (Appendix A). That processing is not equivalent to evaluating full free-text clinical notes.

The task formulation uses only events with event time `≤ T` as input (Section 3.1). ETHER groups numeric measurements by indicator, selects relevant indicator trajectories and retains recent values. Other events are serialized in overlapping chunks and ranked by semantic similarity plus a **U-shaped time score** favouring both early and recent events (Section 3.2). This is a design assumption: an important medication stop in the middle of a history could still be downweighted unless semantic retrieval finds it.

AIR asks an LLM whether evidence is sufficient and, if not, refines a retrieval query for a missing aspect, up to a limit. DER searches separately for evidence supporting and opposing an outcome hypothesis, then asks the LLM to compare them (Sections 3.3–3.4). The paper calls the latter *counterfactual evidence*; operationally it retrieves evidence for the negative prediction hypothesis, rather than constructing a causal counterfactual patient.

Appendix A reports a 128,000-token maximum context, 100-event chunks with five-event overlap, up to three iterative retrieval steps, semantic/time weight `α = 0.75`, a 180-day recent window and a 3,650-day early window. Numeric evidence retains up to five recent measurements for each of ten selected indicators. Direct generation receives the most recent 1,000 events; the other baselines have a comparable event-row budget. The authors evaluate GPT-5, Claude-Opus-4.5 and LLaMA-3.1-8B and use the same embedding model for retrieval comparisons. These are historical experimental settings, not requirements for our prototype.

## Evaluation

The LLM baselines are recent-event direct generation, single-pass dense RAG, uniform/random RAG, a frequency-based heuristic and ReAct-style iterative RAG. The paper also plots supervised count-based and CLMBR-feature logistic-regression baselines, but these use varying labelled training amounts and are not an identical zero-shot comparison (Sections 4.2 and 4.6). Metrics are accuracy, macro-F1 and per-class F1. The inspected report does not provide a retriever-recall metric, clinician rating of explanations, calibrated uncertainty, citation-support scoring, or runtime/cost comparison. Exact test-instance denominators and confidence intervals were not found alongside the main tables; these require verification before treating small score differences as robust.

The following **GPT-5 Macro-F1** values are in Tables 1–2 (PDF p. 6). The comparison column is the *best LLM baseline for that task*, so each row may compare with a different method.

| EHRSHOT task | Best LLM-baseline Macro-F1 | EHR-RAG Macro-F1 | Difference (points) |
| --- | ---: | ---: | ---: |
| Long length of stay | 66.52 | 70.15 | +3.63 |
| 30-day readmission | 49.63 | 60.91 | +11.28 |
| Acute myocardial infarction | 59.83 | 76.29 | +16.46 |
| Anemia | 32.39 | 44.07 | +11.68 |

The mean of these **four absolute Macro-F1-point differences is 10.76**. The abstract calls it a 10.76% improvement, but the arithmetic in Tables 1–2 supports **percentage points**, not a relative-percent gain. There is also an internal discrepancy: the Introduction calls the anemia improvement **7.66%**, which matches a *per-class* F1 difference in Table 2, not anemia's Macro-F1 gain of 11.68 points. Use the table's explicitly named metric when comparing results.

On length of stay and anemia, removing ETHER, AIR or DER reduces Macro-F1 in the reported ablation, with the largest anemia drop for removing DER (**44.07 → 38.58**, Table 4, PDF p. 7). That supports the combined design within these two prediction tasks; it does not isolate the same effect for every task, nor prove that each additional LLM call is worthwhile once cost is considered.

**Reporting concern needing clarification.** In the published v1 [Table 3](https://arxiv.org/html/2601.21340v1), the Claude-Opus-4.5 and LLaMA-3.1-8B columns repeat **identical accuracy, macro-F1 and per-class F1 values for all six methods**, including the proposed method. This appears in both the PDF and the arXiv HTML. It could be a table-production error or reflect a deeper reporting issue; without an independent run or correction, the paper's claim of generalisation across these two model backbones should be treated cautiously, not repeated as established.

## Limitations

**Acknowledged or delimited by the authors:** their Impact Statement says the work uses publicly accessible de-identified data, is a research contribution rather than a deployed clinical system and makes no autonomous treatment recommendation. The stated method assumes a prediction-time cutoff and a fixed context. The paper does not present a dedicated limitations section in the inspected v1; absence of discussion is not evidence that these limitations do not exist.

**Identified during reading and transfer to our use case:**

- All four outcomes are **predictions**. The paper does not test answering a physician's question about a patient's documented medication or allergy, nor source-backed alert explanations. Under the current review protocol this is methodological background, even though its retrieval design is relevant.
- EHRSHOT is de-identified **real** data; it cannot be used as this project's synthetic patient corpus. Its code descriptions and US provenance do not establish transfer to Portuguese notes or a versioned drug-knowledge source.
- The U-shaped time prior favours the beginning and end of a record, but status-changing evidence can occur anywhere. Our test must include middle-history discontinuations/refutations and measure whether retrieval finds them.
- Macro-F1 assesses labels, not whether the retrieved evidence is the right evidence or whether a rationale is supported. A correct prediction could be based on a spurious or temporally invalid passage; retrieval and claim support need independent checks.
- The exact test denominator, uncertainty from repeated model runs, cost/latency and public code availability are not established by the inspected report. The duplicate Table 3 columns and anemia-summary mismatch materially weaken confidence in the broader claims until clarified.
- The qualitative case study lists a 23:59 prediction time and some discharge-related retrieved material without individual source timestamps. We cannot independently verify from that narrative alone that every cited event was recorded by T; do not infer leakage, but require auditable event and recording times in our own work.

## Implications for the thesis

The **transferable hypothesis** is narrower than the paper's full framework: a retrieval baseline that preserves event type, numeric units and timestamps, and compares early, middle and recent evidence may help with [CQ01–CQ03](../problem-statement.md). This is a proposed experiment, not a result from EHR-RAG. Test it against simpler alternatives under equal information and model budgets before adopting iterative retrieval or dual-path reasoning.

In fully synthetic cases, define a consultation cutoff T and record both event and documentation times. Create a small set where the decisive medication end, allergy confirmation/refutation or interaction-relevant fact occurs in **the middle** of a long history. Measure reference-evidence recall at fixed budgets, then answer correctness, source support and temporal validity separately in [the evaluation design](../evaluation.md). If dual-path reasoning is tested, include true positive, true negative and indeterminate cases; seeking evidence against a risk should not turn *no documented evidence* into *evidence of safety*.

Do not use the paper's Macro-F1 to justify medication alert effectiveness. First verify the core review's actual search and screening records; the preprint remains a background candidate unless the protocol deliberately expands to prediction-only studies.

## Further references

- [P02 longitudinal clinical summarization](P02-temporal-clinical-summarization.md): compare retrospective prediction with physician-facing summaries and information available at T.
- [P03 TIMER](P03-timer.md): test explicitly whether a retrieval method covers temporal transitions, not only early/recent events.
- [P05 ALCE](P05-alce.md): evaluate support for a final claim separately from retrieval success or a correct class label.


## Direct-source scope check, 17 October 2026

The [new source check](../prisma/runs/2026-10-17/README.md) identifies prediction-only tasks; retain as background under the current core criteria. This is an assistant scope proposal, not a student reading or final eligibility decision. The source remains useful and its original note is preserved.
