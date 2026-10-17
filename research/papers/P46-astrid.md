# P46 — ASTRID clinical RAG evaluation

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P46. He, Y. V., Chowdhury, M., Joselowitz, J., Higham, A., and Lim, E. (2025). *ASTRID — An Automated and Scalable TRIaD for the Evaluation of RAG-based Clinical Question Answering Systems*. Findings of ACL 2025, pp. 16700–16716.
- **DOI or official URL:** [ACL Anthology](https://aclanthology.org/2025.findings-acl.857/); [official PDF](https://aclanthology.org/2025.findings-acl.857.pdf).
- **Year and publication:** 2025 peer-reviewed conference findings paper.
- **Historical source-check status:** AI-assisted first-pass reading of the official PDF on 1 October 2026; no metric/code reproduction or student review. Zotero link: pending.
- **Thesis question:** How can evaluation distinguish grounded answers, appropriate refusal and clinical relevance in a physician-assistance agent?
- **Review traceability:** New exploratory P46 under draft protocol v0.1. Provisional **background/evaluation candidate**; formal source/run, record/report/study IDs and eligibility decision pending.
- **Query retrieval:** Official paper discovery, not verified Q1/Scopus export retrieval.
- **Extraction/appraisal:** Method, dataset, results and limitations below, with PDF section/table locations.

## Problem and contribution

General RAG metrics can penalize conversational content that does not need factual grounding and fail to distinguish safe refusal from an unhelpful non-answer. ASTRID proposes a clinical evaluation triad: **context relevance (CR), refusal accuracy (RA) and conversational faithfulness (CF)** (§3). Its safety-oriented framework asks whether a question is in scope, whether retrieved information exists and whether the answer is faithful when it makes factual claims. This is a metric-design study, not a patient-history assistant itself.

## Data and method

The authors collected **102 unique questions** from conversations with 120 post-cataract patients at two UK hospitals, generated 306 answer-context triplets with three LLMs, retained 206 conversational triplets, then balanced a 148-triplet perceived-faithfulness set. Adding 90 out-of-scope triplets yielded **238** for metric labeling (§4.1). They also construct a distinct-question subset and clinician-assessment labels. These are real patient utterances and a surgery-specific knowledge base, not synthetic Portuguese longitudinal EHRs. Consent and anonymization are described in §4.1; reuse conditions must be checked independently.

CF excludes ordinary acknowledgments/clarifications from unsupported-claim penalties while judging factual content; RA scores whether refusal matches the clinical scope; CR asks if the retrieved context is relevant (§§3.2, 4). The authors compare the resulting judgments against human annotators and train simple classifiers using metric outputs plus scope to predict clinician-assessed harmfulness, helpfulness and inappropriateness (§4.2). Metric labels are **not** a substitute for clinical outcome follow-up.

## Evaluation

For the study's perceived-faithfulness labels, Figure 5 reports **AUC 0.98** for CF versus **0.83** for a conventional reference-faithfulness metric. Table 1 reports Pearson and Spearman correlations **0.90 versus 0.57**, Kendall **0.84 versus 0.50** (§4.2). These results are on the selected cataract-surgery conversational examples and label definition; they do not quantify clinical factual accuracy of a different agent. Table 2 reports mean F1 about **0.84** for predicting harmfulness and **0.72** for helpfulness with triad-derived features, while the *slightly inappropriate* class performs poorly. Table 3 shows substantial dependence on the judge model, with some small-model CF F1 values near 0.05–0.33 versus 0.69–0.77 for stronger judges. Reporting only the best judge would hide this variability.

The authors reserve a balanced test portion for clinician-label prediction (§4.2.2), but the sample and specialty remain narrow. The first-pass reading did not reproduce prompt sensitivity or inspect all supplemental labeling records.

## Limitations

**Acknowledged by the authors (§Limitations):** Evaluation covers single-turn responses, not extended conversations. Usability, latency, brevity and user satisfaction are not measured. The main real-world use case is ophthalmology post-operative follow-up, limiting clinical transfer.

**Identified for this thesis:** Refusal policy for a *physician-facing* assistant differs from that for a patient-facing telephone assistant: a physician may ask for evidence that the system can summarize while still deferring a treatment decision. CF aligned with human-perceived support does not test whether a cited record is current, whether a medication is active or whether an allergy is confirmed. Real patient questions do not satisfy the synthetic-only prototype input requirement. Judge-model and language sensitivity must be calibrated on Portuguese synthetic cases.

## Implications for the thesis

Include **appropriate abstention/refusal** scenarios alongside positive and negative medication safety cases. Specify a task boundary: the agent can assemble evidence for a physician, state uncertainty and flag a potential issue, while decisions remain with the physician. Measure factual support and context relevance separately, and obtain targeted human review of possible-harm cases. Compare [S02 RAGAs](S02-ragas.md) and [P39 ARES](P39-ares.md): ASTRID supplies a clinical conversation/scope dimension that general RAG triads omit.

## Further references

1. [S02 RAGAs](S02-ragas.md): general reference-free triad ASTRID critiques.
2. [P39 ARES](P39-ares.md): alternative automated RAG evaluation with human calibration.
3. [P44 ArchEHR-QA](P44-archehr-qa-shared-task.md): explicit source-sentence labels for grounded clinical QA.
