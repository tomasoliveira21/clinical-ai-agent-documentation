# P34 Synthetic EHR quality and bias reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P34. Huang, R., Wu, H., Yuan, Y., et al. (2025). *Evaluation and Bias Analysis of Large Language Models in Generating Synthetic Electronic Health Records: Comparative Study*. **Journal of Medical Internet Research 27**, e65317. [DOI: 10.2196/65317](https://doi.org/10.2196/65317).
- Official source: [JMIR article](https://www.jmir.org/2025/1/e65317/).
- Year/publication: May 2025, peer-reviewed journal article.
- Historical source-check status: partially read through publisher-indexed abstract, Methods/Results/Discussion excerpts; direct article rendering was blocked by the publisher's browser check. AI-assisted first pass; critical verification pending.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: can synthetic EHR generation create systematic demographic distortion even when records look complete?
- Review traceability: exploratory P34, provisional core synthetic-data appraisal candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal run hit and eligibility pending.
- Query retrieval: unverified exploratory reference; no database hit asserted.
- Extraction/appraisal: **140,000 generated records**, 7 LLMs × 20 diseases × 10 prompts × 100 cases. The study compares generated demographic distributions with external disease-related reference distributions; it is not an assessment of this thesis's scenario generator.

## Problem and contribution

Synthetic EHRs may be structurally complete yet encode skewed assumptions about which groups have which diseases. The authors propose an EHR performance score (EPS) for record completeness and statistical parity difference (SPD) for divergence between generated and reference demographic shares. This separates apparent documentation quality from representativeness.

## Data and method

Each of seven models received standardized prompts across 20 diseases and produced 1,000 cases per disease, yielding 20,000 per model and 140,000 total. Extracted demographic attributes underwent rule-based parsing with secondary manual verification; chi-square tests and SPD compared sex and race distributions with chosen real-world disease distributions. EPS focuses on whether expected record elements are present. The reference distribution, prompts and extraction method influence measured bias, so SPD is not a property of the model independent of the task setup.

## Evaluation

The official abstract reports **EPS 96.8 for Yi-34B** versus **63.35 for Qwen-1.8B**, illustrating a completeness difference. Yet some model outputs sharply amplify demographic prevalence: for multiple sclerosis, a Qwen-14B output set was **97.3% female** (973/1,000) versus a **75.78%** reference; for hypertension, Llama 2-13B produced **95.7% male** (957/1,000) versus a **52.17%** reference. These examples are disease/model-specific, not aggregate clinical error rates. Across the tested models, average SPD for Hispanic representation was reported as **−11.93 percentage points** (SD 8.36), with wide heterogeneity for other racial categories. More complete records can therefore still be unrepresentative. These findings do not establish safety or performance of downstream physician assistance.

## Limitations

**Authors' full limitations:** not independently checked because direct publisher rendering was blocked; avoid attributing details from snippets as an exhaustive author list.

**Identified for this thesis:** US-style racial categories and disease prevalence may not map to Portugal. Dataset counts and prompt design do not assess longitudinal event consistency or clinical note truth. Synthetic distributions need not duplicate real prevalence in a deliberately balanced stress-test set; what matters is to state the sampling purpose and avoid confusing a challenge set with a population sample. EPS should not be read as an accuracy percentage for diagnoses or medications.

## Implications for the thesis

Create two clearly labeled synthetic sets: a balanced challenge suite for safety failure modes and, if needed, a prevalence-calibrated simulation for alert burden. Track demographic and clinical-context attributes, compare error rates across relevant strata, and report any intentionally oversampled cases. Require event-level truth checks in addition to completeness or fluency. Because clinical claims about fairness are context dependent, involve supervisors/clinical reviewers in choosing relevant Portuguese strata and acceptable imbalance measures.

## Further references

- [P31 Asclepius](P31-asclepius.md): synthetic-note training with real-note evaluation.
- [P32 Synthea validity](P32-synthea-validity.md): process versus outcome realism.
- [P06 Synthea](P06-synthea.md): baseline simulation approach.
