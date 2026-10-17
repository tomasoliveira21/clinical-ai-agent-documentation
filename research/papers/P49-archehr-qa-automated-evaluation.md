# P49 — Automated evaluation of ArchEHR-QA answers

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P49. Soni, S. and Demner-Fushman, D. (2026). *Automated evaluation can distinguish the good and bad AI responses to patient questions about hospitalization*. **npj Digital Medicine 9, 656**.
- **DOI or official URL:** [Journal article](https://www.nature.com/articles/s41746-026-02727-x); [author preprint v2 full PDF](https://arxiv.org/pdf/2510.00436); [arXiv record](https://arxiv.org/abs/2510.00436).
- **Year and publication:** 2026 peer-reviewed journal article; author preprint v2 dated May 2026.
- **Historical source-check status:** AI-assisted first-pass reading of author preprint v2 and final journal metadata/search excerpts on 1 October 2026. Journal full text was not accessible through the research tool; verify any version-specific differences. No metric reproduction or student review. Zotero link: pending.
- **Thesis question:** Which automated metrics meaningfully track human judgements of answer completeness, patient-evidence use and external-knowledge use?
- **Review traceability:** New exploratory P49 under draft protocol v0.1. Provisional **background/evaluation candidate**; uses the ArchEHR-QA dataset family also described in [P44](P44-archehr-qa-shared-task.md) and [P48](P48-archehr-qa-dataset.md). Formal record/report/study linkage and eligibility pending; do not count all three as independent patient datasets.
- **Query retrieval:** Found via official journal/preprint discovery, not a logged Q1 search result.
- **Extraction/appraisal:** Preprint §§Results/Methods/Discussion; journal-version verification pending.

## Problem and contribution

Selecting a RAG answer metric for clinical QA is difficult because ranking systems, judging individual answers and detecting harm are different tasks. This study obtains **2,800 answers** from **28 systems × 100 ArchEHR-QA cases**, then asks whether automated metrics recover human judgements along three dimensions: *answers the question*, *uses the EHR evidence appropriately*, and *uses general medical knowledge appropriately* (abstract and Table 1). It is an evaluation-method paper, not an independent clinical-agent dataset.

## Data and method

Each answer receives three independent assessments by trained medical students, yielding **8,400 judgements per dimension** (§Results). Labels include “partially answers”, “evidence refutes an assertion” and “general knowledge conflicts”, so this scheme is richer than binary citation overlap. The authors aggregate responses to **system-level rankings** using Pyramid and MACE and compare these rankings with citation precision/recall/F1 and answer-text similarity metrics. They compute text metrics against either clinician-authored answers or a proxy made by concatenating essential note sentences with the question. The preprint does not evaluate Portuguese synthetic patient histories or medication-alert outcomes.

## Evaluation

Agreement itself is limited: Table 3 reports three-label Fleiss' kappa **0.347** for answers-question, **0.222** for uses-evidence and **0.159** for uses-knowledge, even with trained annotators. The corresponding exact three-way agreement values are 40.2%, 66.0% and 45.0% (§Results). These numbers caution against treating a single human label as infallible.

Metric choice and reference choice change the result. For system ranking on *answers-question*, BERTScore against **clinician-authored answers** has Kendall τ **0.56** with Pyramid and **0.52** with MACE; SARI against the note-based proxy is **−0.40/−0.43** (§Results/Figure 1). For *uses-evidence*, note-based overlap may be more relevant, and strict citation F1 has only moderate rank correlation (approximately τ 0.33–0.39). A metric can even change sign when reference type changes. The reported outcome is **agreement of rankings across these 28 systems**, not accurate classification of every clinically unsafe answer or validation for another task. The journal article should be checked before formal citation of all numeric estimates.

## Limitations

**Acknowledged in the preprint (§Discussion):** No post-hoc consensus adjudication was done, and trained medical students rather than independent practicing clinicians supplied the three response labels. Judgement ambiguity remains. The work prioritizes system rankings; absolute answer-level labels may require different validation.

**Identified for this thesis:** All systems answer the same 100 English patient-facing hospitalization cases; correlations may shift for physician-facing medication and allergy questions, especially rare harmful mistakes. A rank correlation across 28 systems may mask a dangerous false negative in a single case. Human references from a small synthetic benchmark must be independently specified, and source-based metrics should not treat every clinically relevant sentence as enough to support a claim. This shares the ArchEHR-QA study family with P44/P48.

## Implications for the thesis

Define evaluation axes before choosing metrics: **question answered; patient evidence used without contradiction; external drug knowledge used correctly; temporal/allergy status correct; potential harm and abstention**. Use clinician-authored or carefully expert-reviewed synthetic reference answers for answer quality, and gold evidence IDs for retrieval/citations. Calibrate automated judges on a stratified human-reviewed sample, especially severe-risk and false-alert cases. State when a metric supports system ranking rather than per-answer safety.

## Further references

1. [P48 ArchEHR-QA dataset](P48-archehr-qa-dataset.md): underlying cases and evidence labels.
2. [P44 shared task](P44-archehr-qa-shared-task.md): evaluated systems and revised leaderboard.
3. [P46 ASTRID](P46-astrid.md): complementary clinician-oriented scope/refusal evaluation.
