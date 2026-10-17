# P54 — LongMedBench: long-horizon EHR reasoning

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P54. Xu, Z. et al. (2026). *LongMedBench: Benchmarking Medical Agents for Long-Horizon Clinical Decision-Making*. arXiv:2607.09322v2, submitted manuscript prior to peer review.
- **DOI or official URL:** [arXiv record](https://arxiv.org/abs/2607.09322); [full PDF](https://arxiv.org/pdf/2607.09322).
- **Year and publication:** 2026 preprint; peer-reviewed acceptance not verified.
- **Historical source-check status:** AI-assisted full-paper reading on 1 October 2026; student verification and Zotero link pending.
- **Thesis question:** How should a longitudinal clinical assistant be tested for retrieval, implicit temporal order and decisions that depend on prior visits?
- **Review traceability:** Exploratory P54 under draft protocol v0.1. Provisional **background evaluation candidate** because its underlying MIMIC-IV records are real, whereas the planned thesis implementation uses only synthetic data. Formal search/eligibility and record/report/study IDs pending.
- **Query retrieval:** Web discovery, not a verified Scopus export hit.
- **Extraction/appraisal:** Abstract, §§2–4, Tables 2–5. Paper's sample-count discrepancy flagged below.

## Problem and contribution

LongMedBench turns longitudinal MIMIC-IV histories into an event-stream benchmark with three task families: factual retrieval, temporal ordering, and next-step decision prediction. Its value to this thesis is chiefly the **evaluation taxonomy**. It distinguishes knowing a fact's timestamp from inferring chronology without one, and asks whether historical evidence helps beyond immediate context. The paper does not provide a synthetic corpus for direct use under this thesis's data constraint.

## Data and method

The abstract reports **335 patients**, averaging 19.72 inpatient visits and 44.91 medical events per visit. However, Methods §2.1 says filtering patients with at least 15 hospitalizations yields **355 patients and 6,999 visits**; 6,999/355 ≈ 19.72. Thus the published patient total is internally inconsistent (335 versus 355) and must be reconciled from the authors before citing cohort size. The source is MIMIC-IV admission, pharmacy, laboratory, diagnosis and note data; access and reuse follow MIMIC rules, not an open synthetic-data licence.

The authors create note-level, event-level and current-visit contextual memory. They bound accessible history and keep only events before a reasoning timestamp to prevent future leakage. Factual QA asks for details at explicit dates or relative positions. Temporal tasks include reinserting masked events, ordering five visit summaries **without dates**, and pairing/ordering ten admission/discharge fragments. Decision tasks predict a next action, action argument or discharge possibility. The last group is based on subsequent recorded actions, which are a pragmatic proxy for a reference decision, not proof that the actual clinical action was optimal.

## Evaluation

For factual retrieval, Table 2 compares short/full injected history with Mem0 memory. Qwen-turbo's explicit overall retrieval average falls from **0.88** with the shortest window to **0.42** using the full history; Mem0 scores **0.74** in the explicit setting but **0.33** in relative retrieval. Mem0 is strong on explicit medication retrieval (**0.98**) and weak on imaging (**0.07**). This is not a universal memory-system improvement, and no medication-safety judgment is tested by that number.

For temporal ordering, Table 3 reports best Kendall's τ **0.969** on the timestamp-aided visit-cloze task, but only **0.424** when visits must be ordered from clinical progression cues, and **0.330** when admission and discharge fragments must also be paired. This gap supports testing implicit, not just date-explicit, chronology in synthetic cases.

For long-horizon decisions, Table 4's best reported average is **0.452** for GPT-5-mini with event memory; Table 5 shows a no-history baseline around **0.45**, RAG-event **0.40**, RAG-note **0.44** and Mem0-event **0.44** under its ablation. The authors conclude retrieval/memory gives little consistent decision benefit in this setup. The decision reference is derived from observed subsequent chart events, and scoring context is incomplete for independent clinical appropriateness. Do not interpret the near-baseline score as proof that prior history is clinically unnecessary.

## Limitations

**Acknowledged or visible in paper:** The paper emphasizes task-sensitive memory effects and persistent implicit-time difficulty. It does not present a dedicated clinical safety validation or physician-assistance experiment. Its preprint status and the **335/355 patient-count inconsistency** reduce confidence in unverified cohort details.

**Identified for this thesis:** Real MIMIC data conflict with the synthetic-only implementation plan. Highly selected patients with at least 15 admissions are atypical and may not represent outpatient longitudinal histories. Discharge and next-action labels from observed records can encode local practice rather than ideal care; correctness of action prediction is not equivalent to physician benefit. Model/prompt and event-extraction choices may drive apparent memory effects. The benchmark does not adjudicate active versus stopped medications, interaction false alerts or source-grounded clinical suggestions.

## Implications for the thesis

Borrow the three-level assessment structure in **fully synthetic cases**: (1) locate an event and cite its note, (2) infer medication chronology when dates are indirect or notes conflict, (3) answer a physician-facing risk question using only evidence available at the decision time. Keep future events inaccessible in every test instance. Compare short-context, full-context and retrieved-history variants on identical cases, and measure memory benefit by task. Do not import MIMIC records into the thesis repository; P53 and S01 are more plausible synthetic starting points.

## Further references

1. [P53 Synthetic Hospital](P53-synthetic-hospital.md): open synthetic alternative for longitudinal retrieval.
2. [P03 TIMER](P03-timer.md): clinical temporal instruction benchmark.
3. [P51 RASTeR](P51-raster.md): temporal robustness to noisy retrieved text, without clinical evaluation.
