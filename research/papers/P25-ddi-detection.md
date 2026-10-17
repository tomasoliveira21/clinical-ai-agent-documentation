# P25 Clinically significant DDI detection reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P25. Sicard, J., Montastruc, F., Achalme, C., et al. (2025). *Can large language models detect drug–drug interactions leading to adverse drug reactions?* **Therapeutic Advances in Drug Safety 16**. DOI: [10.1177/20420986251339358](https://doi.org/10.1177/20420986251339358).
- Official sources: [publisher full text](https://journals.sagepub.com/doi/10.1177/20420986251339358); [PubMed record](https://pubmed.ncbi.nlm.nih.gov/40385316/).
- Year/publication: peer-reviewed, published 16 May 2025.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Full article methods, Tables 1–2, results and limitations consulted; case-level restricted data not inspected.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: do general LLMs distinguish a clinically implicated interaction from a plausible-sounding interaction when several drugs and symptoms appear together?
- Review traceability: exploratory P25, provisional **core safety-evaluation candidate** under [protocol 0.1](../prisma/README.md#review-protocol), subject to the protocol's scope and student decision. Formal run/export, record/report ID and eligibility pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed run hit claimed.
- Extraction/appraisal: **real French pharmacovigilance case summaries**, 82 DDI-positive and 22 DDI-negative adverse-reaction reports; 2022 records, three 2024 chatbot versions; patient-level narrative summaries. The cases are not freely released and cannot be used as this project's synthetic prototype corpus.

## Problem and contribution

The study asks four increasingly demanding questions about each adverse-reaction report: is a DDI implicated; which drugs; whether it is pharmacokinetic (PK) or pharmacodynamic (PD); and its mechanism. The reference cases were assessed by clinical pharmacologists (Methods). This is closer to a physician-assistance safety task than general drug-pair trivia because there are **negative controls with concomitant drugs and an adverse reaction but no adjudicated DDI**. The model must avoid inventing a causal interaction just because several drugs are listed.

## Data and method

From 2022 French National Pharmacovigilance Database reports, the authors include **82 DDI-positive** cases after excluding duplicate drug/mechanism patterns from 137 extracted, plus **22 negative controls** that also list a suspected drug and another medication. Positives contain **37 level-1** relatively evident DDIs and **45 level-2** requiring cross-label or deeper bibliographic reasoning; 31 are PK and 51 PD (Methods, Results). For each report, ChatGPT-4o, Claude 3.5 Sonnet and Gemini 1.5 Flash receive a standardized **French** zero-shot prompt in a fresh conversation, without an explicit interaction flag. Inputs include age, sex, history, medications, clinical course and outcomes when available; evaluations occurred July–September 2024.

This is a deliberately **79% positive** sample (82/104), not the prevalence of clinically important DDIs among routine prescriptions. The outcome is whether a DDI contributed to the reported adverse reaction according to the case record, which is stricter and more causal than a database listing a possible pharmacological interaction.

## Evaluation

The models say that *some* DDI exists in **99%** of positive reports for ChatGPT and **95%** for Claude/Gemini, but that is only the first detection question (Results, Figure 1). Correctly identifying the **interacting drugs** is less reliable: Table 1 has ChatGPT **63/82** positive cases (sensitivity **0.77**) with **7/22** false positives on negatives (specificity **0.68**); Claude **66/82** (0.80) and **8/22** false positives (specificity **0.64**); Gemini **44/82** (0.54) and **14/22** false positives (specificity **0.36**). In this enriched sample, positive predictive values are 0.90, 0.89 and 0.76, but these values will fall if routine-case prevalence is lower.

Correct answers to *all four* questions on positive cases occur in **66% ChatGPT, 68% Claude and 33% Gemini** (Figure 1/Results). Identification and mechanism results are generally better in level 1 than level 2; the easier/harder distinction is based on whether a single product-characteristics source suffices. The article reports that some model explanations contradict their own type assignments. A clinically acceptable answer therefore requires more than a 'DDI present' yes/no. The authors do not evaluate RAG or a versioned drug database, so improvements from these approaches remain untested here.

## Limitations

**Acknowledged by authors (Limitations):** only three chatbot platforms and one zero-shot prompt were studied; stochastic variability and later model updates could change results; cases focus on clinically significant DDIs in pharmacovigilance reports, not routine care. The underlying French case summaries are not public, except possibly by author request.

**Identified for this thesis:** the selected case mix inflates positive predictive value relative to low-prevalence clinical screening; only 22 negative controls make specificity uncertain. The study tests French case summaries rather than European Portuguese synthetic records. It does not disentangle error from drug recognition, temporal overlap, interaction-source retrieval or causal attribution. A reported case adjudication is a strong reference, but synthetic benchmark ground truth should separately label pharmacological interaction, co-exposure and actual suspected adverse reaction. Current-model comparisons require rerunning because these model versions and prompting conditions are time-specific.

## Implications for the thesis

Create synthetic positive and negative scenarios where the same drug pair appears but is not simultaneously active, an adverse event has another cause, or an interaction is possible but not implicated. Include both easy one-source and hard multi-source mechanisms. Measure **specificity/false-alert rate**, positive predictive value at a stated case prevalence, correct drug identification, mechanism consistency and explanation evidence; do not stop at detection sensitivity. Present alerts as clinician-facing hypotheses with source and uncertainty, never as automatic causal diagnoses. This paper supplies a strong reason to study false positives and structured medication timing before claiming a useful safety assistant.

## Further references

- [P24 DrugGPT](P24-druggpt.md): balanced pair-based DDI benchmark, a different task/case mix.
- [P23 MALADE](P23-malade.md): class–outcome association with FDA-label retrieval, not case-level DDI causality.
- [P26 allergy reconciliation](P26-allergy-reconciliation.md): another medication-safety false-alert problem.
