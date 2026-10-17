# P60 — MedCache: temporally valid memory for clinical agents

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P60. Chan, H. T. (U.), Wu, C., Liu, X., Zheng, B., Shen, L., Chen, J., & Mao, Z. M. (2026). *MedCache: Efficient and Temporally Valid Memory for Longitudinal Clinical Agents*. arXiv:2608.29528v1.
- **Official source:** [arXiv record](https://arxiv.org/abs/2608.29528) and [author PDF](https://arxiv.org/pdf/2608.29528).
- **Year and publication:** 2026 preprint; peer review not established by the consulted version.
- **Historical source-check status:** AI-assisted reading of full author PDF, including methods, Tables 1–7, ablations, external data and limitations, on 1 October 2026; student and code/data availability verification pending.
- **Thesis question:** What patient-memory design keeps medication and other clinical facts valid at a given consultation time, and when does a specialist-agent team help more than one reader?
- **Review traceability:** Exploratory P60 under draft protocol v0.1. Provisional **high-priority core temporal-agent comparator**; formal search, record/report/study IDs, eligibility decision and reviewer pending.
- **Query retrieval:** Targeted web discovery, not a verified Scopus export hit.

## Problem and contribution

Longitudinal agents encounter old, superseded and cross-specialty observations. MedCache separates four decisions: **what goes into patient memory, how it is organized, which parts are retrieved, and whether one or several specialists reason over them**. Its main methodological contribution for this thesis is the explicit patient-state representation: facts carry event and availability times, a validity interval, evidence type and source identifier. At a query time, the system reconstructs medication status and other applicable facts before selecting context. The proposal is closer to the thesis than generic medical RAG, but it is an elaborate system evaluated on retrospective records, not a demonstrated physician-facing safety tool.

## Data and method

The authors build **LEMMA-Bench** from de-identified **MIMIC-IV v3.1** histories: **91 patients**, **1,152 admissions**, mean record span **5.8 years**, and **188 multiple-choice questions** after filtering and expert checks. The categories are 82 evidence retrieval, 46 cross-time aggregation and 60 cross-specialty reasoning. Questions include tracking medication initiation/discontinuation or deciding from a changing lab trajectory. Exact supporting record entries are labelled. The underlying records are **real**, so they do not meet the thesis's synthetic-only corpus constraint; the task taxonomy can nevertheless guide synthetic scenario design.

MedCache converts structured and free-text records to normalized, provenance-linked facts; resolves which are valid as of the question; assigns facts to overlapping specialty views (e.g., potassium is shared); and uses a learned gate to select relevant views. A single reader handles locally answerable questions even when evidence comes from multiple views. A coordinated specialist panel is invoked for decisions needing genuinely different clinical constraints. A deterministic rule checker verifies applicable threshold/arithmetic decisions before a model-based verifier. The gate is trained on query–owner pairs, and the system uses guideline modules and preprocessed facts; it is not an untrained plug-and-play agent.

## Evaluation

The main comparison reports **0.936 overall accuracy** for MedCache on LEMMA-Bench using **8.7k input tokens per question**, versus **0.915** and **31.5k** for the strongest listed baseline ClinicalAgents. This is a **2.1 percentage-point numerical difference**, not evidence of a statistically established or prospective clinical benefit. In a **separate fixed-seed ablation**, full MedCache scores **0.920** (Table 5); do not mix that result with the main comparison. Removing the learned gate lowers the ablation score to **0.766**; removing temporal validity curation lowers it to **0.840**, with the largest category drop in cross-time questions. Both are internal ablations on the same benchmark.

Table 1 shows that conventional RAG scores **0.489 overall**, including only **0.372 cross-time** accuracy, versus 0.705 for raw long context. This does **not** show that RAG in general is clinically inferior: implementations and input construction differ. Table 2 classifies a large fraction of errors as outdated evidence, but these are **fractions of errors**, not percentages of all questions. The learned routing policy reads about **17.3% of memory** and reaches **0.945** in the retrieval-policy analysis (Table 4); that analysis has a different configuration from the main 0.936 result. Cross-backbone tests show a Qwen gain from 0.904 to 0.936, while Mistral ties at 0.920 with fewer tokens. Thus routing's context benefit is more stable than its accuracy benefit.

External checks include eICU data and note QA datasets. The note results are nuanced: MedCache withstands added distractors better, but full context is stronger on the **clean** EHRNoteQA and LongHealth settings. The system's robustness demonstration therefore supports stale/noisy-history handling, not universal superiority. It measures multiple-choice accuracy and some efficiency metrics, not physician acceptance, adverse-event prevention or safe autonomous medication changes.

## Limitations

**Acknowledged:** A small 91-patient, single-source retrospective benchmark; multiple-choice questions; need broader institutional, open-ended, prospective and clinician-reviewed validation. The report is currently a preprint.

**Thesis-specific appraisal:** The exact as-of-time state depends on correct event and availability timestamps and validity intervals. Those fields may be absent or ambiguous in prose; an incorrectly normalized fact can produce a confident but false active medication. Learned specialty routing needs training labels and can hide needed evidence. Multi-agent coordination and guideline modules increase engineering cost. A synthetic prototype should test the underlying temporal-state principle before adopting the complete architecture. An independent gold medication timeline and clinician review are still needed to support safety claims.

## Implications for the thesis

Model each medication event with **event time, note/availability time, state transition, uncertainty and source sentence**. Reconstruct current state at a decision cutoff; retain the prior events required to explain it. First compare simple baselines—chronological full context, lexical/semantic retrieval, and deterministic state aggregation—against a temporally filtered condition on the *same* synthetic questions. Only then test specialty routing or multiple agents if cross-specialty cases justify the cost. Include stale medication lists, a drug stopped and later restarted, missing dates, conflicting notes, and a renal constraint that changes an otherwise similar recommendation. Report evidence recovery, active-state accuracy, false medication suggestions, unresolved-case abstention, clinician assessment and resource use separately.

## Further references

1. [P55 medication discontinuation](P55-medication-discontinuation.md): local active/stopped/neither classification.
2. [P56 RAG versus long context](P56-clinical-rag-versus-long-context.md): task-dependent retrieval gains and missed evidence.
3. [P57 hindsight bias](P57-clinical-hindsight-bias.md): enforce information availability at the simulated decision point.
4. [P58 ChemoTimelines](P58-chemotimelines.md): note-level events and patient-level chronology.
