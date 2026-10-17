# P24 DrugGPT reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P24. Zhou, H., Liu, F., Wu, J., et al. (2026). *A collaborative large language model for drug analysis*. **Nature Biomedical Engineering 10**, 870–881; published online **23 September 2025**. DOI: [10.1038/s41551-025-01471-z](https://doi.org/10.1038/s41551-025-01471-z).
- Official source: [open-access final journal article](https://www.nature.com/articles/s41551-025-01471-z), including links to supplement/source data. Use online date for discovery and 2026 volume for bibliography.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main article methods, data descriptions and result narrative reviewed; numerical table image/supplement and released data not independently audited.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: what drug-related tasks have collaborative, knowledge-grounded LLM systems been tested on, and which tests genuinely cover a patient's medication/allergy context?
- Review traceability: exploratory P24, provisional **core-adjacent drug-analysis candidate** under [protocol 0.1](../prisma/README.md#review-protocol). DDI and MIMIC-DrugQA tasks are close, but the paper is not a longitudinal synthetic EHR assistant evaluation. Formal source/run, record/report ID, eligibility and student confirmation pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed search hit claimed.
- Extraction/appraisal: eleven datasets spanning exam MCQ, drug effects, DDI, adverse events, patient-note questions and general pharmacology; mostly English. Drug knowledge from Drugs.com, NHS and PubMed; **MIMIC-IV is real restricted patient data**. Synthetic prototype data not supplied.

## Problem and contribution

DrugGPT routes a drug-related question through an inquiry-analysis LLM, a knowledge-acquisition LLM using a disease–symptom–drug graph and retrieval from drug resources, and an evidence-generation LLM (Main; Methods). It adds instructions to ground outputs in extracted knowledge and display sources. The five task families are drug choice, dose, adverse reactions, drug–drug interactions and pharmacology QA. This is a broad drug-analysis architecture, but breadth must not be mistaken for validation of patient-specific safety alerts under a changing medication timeline.

## Data and method

Knowledge categories include drug indications, doses, adverse effects, toxicities, food and drug interactions, pharmacodynamics and publication summaries, plus disease-related categories (Methods). The knowledge-acquisition LLaMA-7B component uses soft-prompt tuning with **1,000 examples**, 200 from each of five source datasets; its base parameters stay frozen. The article also describes an InstructGPT-based component, so the claim of 'fewer parameters' is architecture- and comparison-specific, not simply a small local model. The paper uses different prompting or data-handling for different tasks (Methods/Results).

The **DDI-Corpus** test is a deliberately balanced **1,000-pair** yes/no set: 500 positive interactions chosen among common DDIs and 500 constructed negative pairs checked with a drug-interaction checker (Results, dataset 7). This tests pair classification, not whether the patient's drugs were simultaneously active, at the correct dose, or clinically relevant at the consultation time. **MIMIC-DrugQA** contains **1,057** four-choice questions about prescribed medication, each with a real discharge note; the article gives an allergy-avoidance question as example (dataset 10). It is closer to the thesis's patient context, but still MCQ over a single associated note, not a fully synthetic longitudinal record. The **COVID-Moderna** set has 100 interaction and 100 noninteraction examples, likewise balanced (dataset 11). New DrugBank-QA has **213** questions about later-released drugs (dataset 9).

## Evaluation

The article reports DrugGPT ahead of selected baselines on its selected tasks. The result narrative says its accuracy on ADE-Corpus-v2, Drug-Effects and DDI-Corpus exceeds the comparison by **17.3, 39.8 and 29.0 percentage points**, respectively (Results, Table 1 discussion). The exact comparator/denominator for each headline improvement should be taken from Table 1 before citing in a thesis chapter; this pass did not independently transcribe the table image. Two medical experts compare 100 discharge-instruction examples for factuality, completeness, safety and preference; this is *not* a prospective medication-safety study or direct validation of all 11 tasks (Human evaluation, Table 2). Separate unseen-drug splits report DrugGPT-G accuracies **88.9%, 88.4%, 89.5%** on selected class/type/mechanism splits (Results, Table 4), but not on new synthetic patient combinations.

The baselines require care: GPT-4, ChatGPT and Claude-3-Opus were rerun under the authors' settings, whereas **other baseline results were quoted from their own papers** (Results, Comparison). Cross-paper figures may differ in test set, prompt and evaluation. The authors say they balanced most test sets, which changes prevalence and can inflate an accuracy impression for uncommon harmful interactions. They state MIMIC credential restrictions ensure no model-training leakage; restricted access reduces some risk but cannot logically prove all training histories, so treat this as an author claim rather than a verified guarantee.

## Limitations

**Acknowledged/discussed by authors:** unknown baseline training data can contaminate public tests; they add later drug datasets and restricted MIMIC questions to probe transfer. Model outputs can vary between runs, prompting choices matter, and the system's knowledge source coverage influences performance. The article discusses continual learning and evaluation on knowledge-base subsets.

**Identified for this thesis:** balanced DDI pairs and exam questions do not quantify alert false positives at realistic prevalence or distinguish historical from current co-prescriptions. Negative pairs verified by one checker are not a universal absence of interaction. The human comparison is small and on discharge instructions, not drug interaction clinical outcomes. Source display does not itself prove that each assertion is entailed by a cited passage. Knowledge from multiple external sites raises version, provenance and licensing questions for a reproducible prototype. The online journal year (2025) versus volume year (2026) and the mixture of rerun versus quoted baselines must be stated precisely. Exact table-level estimates and supplements remain pending verification before detailed citation.

## Implications for the thesis

Borrow the **task taxonomy** and evidence-routing idea, but evaluate medication checks in a synthetic longitudinal ledger where active status, dose, allergy, renal context and time overlap are known. Report sensitivity and precision or false-alert rate, with a realistic and a balanced case mix, rather than accuracy alone. Compare drug-pair classification against a validated, versioned interaction reference, and grade cited evidence separately. Include both multiple-choice diagnosis of risk and clinician-facing open answers; a system may pass the former while omitting a qualifying condition in the latter. This paper supports a source-backed drug component, not a claim that any proposed assistant is ready to recommend medication.

## Further references

- [P23 MALADE](P23-malade.md): alternative class-level pharmacovigilance agent with a revealing no-RAG ablation.
- [P25 DDI detection](P25-ddi-detection.md): independent interaction-detection evaluation with negative controls.
- [P26 allergy reconciliation](P26-allergy-reconciliation.md): actual allergy-list workflow, distinct from a single-note quiz.
