# P44 — ArchEHR-QA 2025 shared task

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P44. Soni, S., Gayen, S., and Demner-Fushman, D. (2025). *Overview of the ArchEHR-QA 2025 Shared Task on Grounded Question Answering from Electronic Health Records*. BioNLP 2025, pp. 396–405.
- **DOI or official URL:** [ACL Anthology](https://aclanthology.org/2025.bionlp-1.34/); [official PDF](https://aclanthology.org/2025.bionlp-1.34.pdf).
- **Year and publication:** 2025 peer-reviewed workshop shared-task overview.
- **Historical source-check status:** AI-assisted first-pass reading of the official PDF on 1 October 2026; competition data, scoring code and submissions not reproduced; critical verification pending. Zotero link: pending.
- **Thesis question:** How can a record-grounded answer be evaluated separately for correct content and cited patient evidence?
- **Review traceability:** Newly identified exploratory P44 under draft protocol v0.1. Provisional **core benchmark candidate**; not yet formally retrieved or screened. Source/run, record/report/study IDs, eligibility reviewer and decision pending.
- **Query retrieval:** Official publisher discovery, not a verified Scopus Q1 hit.
- **Extraction/appraisal:** Source, dataset, task, baselines, metrics and constraints below; locations refer to PDF pages/sections.

## Problem and contribution

The shared task asks systems to answer a **patient's question** using a clinical-note excerpt and provide sentence-level citations to evidence in that excerpt (§§1–2). This is much closer to evidence-grounded patient-record QA than generic medical-exam RAG. The authors report 29 participating teams and 75 submitted systems; 24 teams supplied system descriptions (§5.1). The intended questioner and answer style differ from the thesis's physician-facing assistant, but the evidence-tracing problem transfers directly.

## Data and method

The task uses **120 cases**: 20 development cases with relevance labels and 100 test cases whose sentence keys were hidden from participants (§3). Each case has a patient-written question, a clinician-rewritten question, an excerpt of clinical notes and sentence labels: *essential*, *supplementary* or *not relevant*. The cases pair public health-forum questions with **real MIMIC-III/IV clinical notes** (§3). Thus this benchmark is related-work evidence and a template for annotation, not an eligible corpus for the thesis's synthetic-only prototype. The task supplies a selected excerpt, so it is not full-record retrieval across years or structured medication history.

Participants combine evidence selection, answer generation, citation assignment and sometimes answer reformulation (§5.3/Table 6). The overview compares architectures but does not isolate these components under a single controlled model/budget. Treat ranking differences as shared-task results, not a causal effect of one design choice.

## Evaluation

Citation **strict** precision/recall/F1 evaluates cited sentences against essential labels; **lenient** counts essential plus supplementary labels (§4.1). Answer-text relevance is assessed against reference answers using BLEU, ROUGE-LSum, SARI, BERTScore, AlignScore and MEDCON. The zero-shot Llama 3.3 70B baseline receives both versions of the question plus the excerpt; up to five formatting-repair prompts are permitted (§4.2). This is not a single-call baseline.

Crucially, the authors report **two evaluation-key versions**. Under preliminary keys, DMIS Lab led with 53.7% overall (§5.2/Table 4); after relevance-key reconciliation and clinician reference answers, LAMAR led with **46.9% overall** and **58.8% strict micro citation F1** (§5.2/Table 5). The ranking changed substantially. Any comparison must specify the reconciled version, metric and denominator. Even a high citation F1 does not establish that a clinical answer is medically correct: it checks selection of labelled sentences. The authors say comprehensive manual assessment of generated answers was not feasible by publication (§Limitations, PDF p. 401).

## Limitations

**Acknowledged by the authors:** Automated scores are proxies and may miss clinical answer quality; complete human assessment of answers and evidence was not performed in the shared-task report (§Limitations). Annotation reconciliation materially shifted ranking (§5.2).

**Identified for this thesis:** The selected note excerpt simplifies retrieval; no structured table, temporal cutoff or longitudinal medication-state task is required. The questions are patient-facing, and data derive from real MIMIC records, unlike the intended fully synthetic Portuguese corpus. A sentence may be relevant yet dated or contradicted elsewhere in a patient's history. The 100-case test set constrains subgroup analysis. Do not claim this leaderboard proves deployment safety.

## Implications for the thesis

Build a small synthetic benchmark that labels **essential, optional and irrelevant** patient-evidence units for each question, preserving their dates and source types. Measure evidence recall and precision separately from answer correctness, groundedness and medical-risk handling. Add cases in which the most recent medication/allergy state overrides an old note. [P05 ALCE](P05-alce.md) and [S02 RAGAs](S02-ragas.md) supply general citation/evaluation comparators; this paper supplies a concrete clinical annotation precedent. The formally selected literature set remains pending.

## Further references

1. [ArchEHR-QA dataset paper](https://www.nature.com/articles/s41597-026-06639-z): inspect dataset construction and annotation agreement before reusing its labels; this is a distinct 2026 report.
2. [WisPerMed shared-task system](https://aclanthology.org/2025.bionlp-share.5/): example of separated evidence selection, generation and citation alignment.
3. [P05 ALCE](P05-alce.md): compare citation and answer-quality metrics outside clinical data.
