# P20 emrQA reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P20. Pampari, A., Raghavan, P., Liang, J., & Peng, J. (2018). *emrQA: A Large Corpus for Question Answering on Electronic Medical Records*. **EMNLP 2018**, 2357–2368. DOI: [10.18653/v1/D18-1258](https://doi.org/10.18653/v1/D18-1258).
- Official sources: [ACL Anthology record](https://aclanthology.org/D18-1258/); [paper PDF](https://aclanthology.org/D18-1258.pdf); [authors' generation scripts](https://github.com/panushri25/emrQA).
- Year/publication: peer-reviewed EMNLP 2018 paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main paper reviewed; restricted i2b2 data and generation scripts not reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how can patient-specific clinical QA questions, symbolic forms and answer evidence be generated and evaluated without confusing large template-derived datasets with diverse clinician questions?
- Review traceability: exploratory P20, provisional **core benchmark/method candidate** under [protocol 0.1](../prisma/README.md#review-protocol); source/run, record/report IDs, formal eligibility and student confirmation pending.
- Query retrieval: unverified exploratory reference, not a verified Scopus/PubMed search result.
- Extraction/appraisal: **real, access-controlled i2b2** English clinical notes and expert NLP annotations; 2,425 notes; 455,837 question–answer-evidence pairs and 1,295,814 question–logical-form pairs in Table 1 (abstract rounds to 400,000+ and 1 million). No synthetic patient corpus or evaluated RAG agent.

## Problem and contribution

The authors propose reusing existing expert annotations for clinical NLP tasks as a proxy for manually creating hundreds of thousands of patient-record QA examples. They turn physician questions into templates, map each template to an expert-defined medical-event logical form, then instantiate forms with i2b2 annotations and extract source evidence (Sections 3–4). The logical form can identify requested medication dosage, a relation to a condition, a temporal constraint or a comparison with a reference value. This is a **data-generation and baseline** contribution, not proof that the generated questions capture all live clinical needs.

## Data and method

Initial question material includes **976** physician questions, **5,696** expert questions from 71 records and 15 prototypical questions. After entity normalization and expert review, the authors retain **680 question templates**, mapped by a physician to **94 distinct logical-form templates** (Section 4.1–4.2). Template filling uses i2b2 annotations about medications, conditions, tests, smoking, obesity, relations and coreference. Data access is subject to the i2b2 agreement; the public repository contains scripts, not unrestricted patient records (paper footnote, p. 2).

The full annotation line, rather than a single token, is returned as **answer evidence** because clinical context matters (Section 4.3). This is conceptually valuable for citation-backed answers, but a cited line can be outdated or conflict with later notes. The paper's Table 1 counts 455,837 QA evidence pairs, 1,295,814 Q–logical-form pairs and 2,425 notes. Many examples arise from template instantiation on the same records, so pair count is not the count of independent patients or question intents.

Manual review of 105 examples finds temporal reasoning in **18.1%**, arithmetic in **13.3%**, incomplete context in **28.6%**, and medical/world knowledge in **39.0%** (Section 5, Table 4); categories overlap and the sample is small. In 500 sampled generated questions, fewer than 5% have grammatical errors, but that check is only syntax/wording, not answer completeness or clinical validity (Section 4.3). Authors also find about **6%** of cases have possible answers missing because source coreference annotation is incomplete (Section 5).

## Evaluation

For question-to-logical-form mapping, the paper compares two split strategies (Section 6.1, Table 5). **emrQL-1** splits paraphrase templates before instantiation and therefore tests unseen question wording more strongly; **emrQL-2** splits generated instances after instantiation, retaining closer template overlap. The neural exact-form accuracy is **22.4%** on emrQL-1 versus **42.7%** on emrQL-2. These are different split difficulties, not independent improvements. Template/semantic similarity heuristics show substantial normalization errors. The study does not report a patient-disjoint full-corpus split, so these numbers should not be interpreted as new-patient generalization.

For extractive QA, a DrQA reader trained/evaluated on **47,605/9,966** question-evidence pairs reaches **59.2% modified exact match** and **60.6 F1**; class prediction on **1,276/320** instances reaches **36.6%** subset accuracy (Section 6.2, Table 7). The exact-match rule is loosened for long evidence spans, so it is not directly comparable to ordinary SQuAD EM. Macro-averaged temporal/arithmetic logical-form families have **<16% EM**; one Table 6 multi-relation family has **12.6% EM**. These results diagnose task difficulty for the 2018 baselines, not present-day LLM performance or clinical answer quality.

## Limitations

**Acknowledged or quantified by authors:** noisy generated questions remain; i2b2 annotation gaps omit some valid answers; existing template distribution constrains question diversity; model errors increase with paraphrase and relation complexity; generating composite and unanswerable questions is proposed as future work (Sections 4.3, 5–7).

**Identified for this thesis:** a large number of template variants from a small note set risks lexical and patient leakage if split at the wrong level. Evidence extraction is not equivalent to deciding current status after a stop/restart or resolving contradictory note/table entries. The data are real and restricted, incompatible with the prototype's fully synthetic records. The benchmark mainly uses notes, so it does not establish a hybrid structured/narrative agent or medication-safety check. Clinical review of generated content was limited relative to corpus size, and the paper does not independently validate every answer's safety.

## Implications for the thesis

Use emrQA's template-to-logical-form idea to define *ground-truth synthetic questions* with an answer, supporting evidence, patient ID, encounter/time, and an explicit unresolved/absent state. Extend templates for current versus historical drugs, discontinued/restarted medications, allergy confirmed/refuted, conflict, and interaction-risk questions. Split by **patient and template family** when measuring transfer, and report direct lookup separately from temporal or multi-source composition. Combine automatic validation against the synthetic generator's event ledger with clinician review of a targeted sample. Do not claim that sheer generated-QA volume demonstrates clinical robustness.

## Further references

- [P18 EHRNoteQA](P18-ehrnoteqa.md): clinician-curated cross-admission QA and model-ranking validation.
- [P15 DrugEHRQA](P15-drugehrqa.md): medication QA over both narrative and structured EHR sources.
- [P16 EHRSQL](P16-ehrsql.md): temporal structured queries and explicit unanswerability.
