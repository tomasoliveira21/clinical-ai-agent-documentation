# P23 MALADE reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P23. Choi, J., Palumbo, N., Chalasani, P., Engelhard, M. M., Jha, S., Kumar, A., & Page, D. (2024). *MALADE: Orchestration of LLM-powered Agents with Retrieval Augmented Generation for Pharmacovigilance*. **Proceedings of the 9th Machine Learning for Healthcare Conference, PMLR 252**. [Official proceedings](https://proceedings.mlr.press/v252/choi24a.html).
- Official sources: [paper PDF](https://raw.githubusercontent.com/mlresearch/v252/main/assets/choi24a/choi24a.pdf); [authors' implementation](https://github.com/jihyechoi77/malade). PMLR publishes a stable article URL but the PDF is served from its official `mlresearch` repository.
- Year/publication: peer-reviewed MLHC 2024 paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main paper and selected appendix passages reviewed; code and FDA queries not reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: can tool-using RAG agents ground pharmacological risk statements in drug-label evidence, and what does that imply for a patient-specific assistant?
- Review traceability: exploratory P23, provisional **background pharmacovigilance/method candidate** under [protocol 0.1](../prisma/README.md#review-protocol), since evaluation is drug-class/outcome association, not an individual patient's current regimen. Formal run/export, record/report ID, eligibility and student confirmation pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed result claimed.
- Extraction/appraisal: FDA/openFDA **drug labels** are the demonstrated evidence source; MIMIC-IV is used to select representative frequently prescribed drugs within classes, not to test individual patients. English, class-level OMOP outcome labels; no fully synthetic patient test set. Main evidence: Sections 4–6, Tables 1–3 and Appendix B.

## Problem and contribution

Given a drug category and an adverse health outcome, MALADE predicts whether the category increases, decreases or has no known effect on that outcome, with an explanation and confidence score. A DrugFinder selects representative drugs; DrugAgents consult FDA labels; a CategoryAgent summarizes the class-level answer; critics can ask for corrections (Sections 3–4). This is **adverse-event association extraction**, not a drug–drug interaction checker or individualized prescription-safety assessment. Although the architecture could call other tools, the paper's reported evaluation relies on FDA-label text.

## Data and method

The OMOP ground truth spans **10 drug categories × 10 outcomes** in principle, but only sufficiently certain cells enter scoring. The confusion matrices contain **55 evaluated cells**: 2 'decrease', 44 'no effect' and 9 'increase'; uncertain cells are excluded (Section 5.1, Figure 4). The system chooses up to three distinct representative drugs per category using FDA/NDC and prescription-frequency information, then runs label retrieval per drug. A class prediction takes the highest indicated risk from subcategories, which can favor sensitivity but can also amplify a spurious positive (Sections 4–5). Drug-name normalization, brand/generic forms and category coverage affect the answer before any final model reasoning.

The CategoryAgent outputs a three-class label and model-generated confidence. The authors transform those into binary scores for **effect-vs-no-effect** and **increase-vs-other (ADE)** analyses. This is a ranking signal produced by a bespoke mapping, not an empirically calibrated probability that a patient will experience an adverse event (Section 5.2). Rule-based code handles predictable FDA queries and drug-frequency SQL; the LLM handles text and inference, a useful division of labor for this thesis (Section 6).

## Evaluation

With GPT-4o, Table 1 reports **ADE-based AUROC 0.903** and **F1 0.560**; effect-based AUROC **0.883**, F1 **0.600**. GPT-4 Turbo has ADE AUROC **0.851**, F1 **0.556**, and effect AUROC **0.831**, F1 **0.609**. On the 9 positive 'increase' cells, GPT-4o correctly calls **7** and misses **2**; it labels **9 of 44** no-effect cells as increase. GPT-4 Turbo detects **5/9** positives and has **4/44** no-effect cells called increase (Figure 4). The AUROC alone conceals the modest F1 and the tiny number of positive examples.

The ablation is especially important: for GPT-4 Turbo, **without RAG** the confidence-based ADE AUROC is **0.924 with critics / 0.920 without**, higher than **0.851 with both RAG and critics** (Table 2). Thus the paper does *not* empirically show that RAG improves this benchmark's discrimination. Authors retain RAG for access to updatable source text and explanatory citations. Critics raise AUROC slightly when RAG is present (0.825→0.851) but not F1 (both 0.556). A clinician judged **85%** of reviewed CategoryAgent justifications to align with their reasoning (Section 5.4); this is a rationale quality observation, not correctness of 85% of all risk classifications.

## Limitations

**Acknowledged by authors (Sections 5.4–6):** FDA labels omit or underspecify some associations; the model can overread weak evidence or ignore implicit pharmacology; critics can loop, increase latency/cost or enforce wrong rules; early local-model trials had tool-use and instruction-following failures; drug-class normalization still needs manual help. They propose EHR-based causality exploration as future work, not as a demonstrated capability.

**Identified for this thesis:** 55 scored drug-class/outcome cells, only 9 positives and 2 protective cases, do not support broad performance claims for individual prescriptions. FDA label mention is not proof of causality or patient-specific risk, and absence from a label is not proof of no risk. Model confidence is not calibrated patient probability; AUROC evaluates ranking, not a safe alert threshold. The reported OMOP labels may themselves be debated (authors note this), and the no-RAG ablation warns against presenting architecture choices as validated solely by headline score. The paper does not test interaction between *two* active drugs, allergy conflict, renal dosing, pregnancy or dynamic medication status.

## Implications for the thesis

Use MALADE as evidence for **retrieving and citing a pharmacological source** while separating source-backed association from a patient-level alert. A safety claim should also require a verified current-medication list, correct drug/ingredient normalization, time of use, relevant patient factors and an explicit rule or well-supported interaction source. Test false positives and missed positives on synthetic cases and record the exact evidence version/date. Keep deterministic matching and data transformations in code, allow uncertainty when evidence is absent, and evaluate citation support separately from clinical classification. A multi-agent architecture is only warranted if it improves a measured error mode relative to a simpler baseline.

## Further references

- [P25 DDI detection](P25-ddi-detection.md): direct drug–drug interaction task, distinct from MALADE's drug–outcome association.
- [P27 DrugBank 5.0](P27-drugbank-5.md): drug interaction knowledge-base lineage and licensing questions.
- [P19 EHRCon](P19-ehrcon.md): patient-record consistency between notes and structured prescriptions.
