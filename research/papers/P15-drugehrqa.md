# P15 DrugEHRQA reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P15. Bardhan, J., Colas, A., Roberts, K., & Wang, D. Z. (2022). *DrugEHRQA: A Question Answering Dataset on Structured and Unstructured Electronic Health Records For Medicine Related Queries*. **LREC 2022**, 1083–1097.
- Official sources: [ACL Anthology record](https://aclanthology.org/2022.lrec-1.117/); [paper PDF](https://aclanthology.org/2022.lrec-1.117.pdf). Conference DOI: not listed on ACL Anthology. The dataset citation in the paper gives [PhysioNet DOI 10.13026/a849-cd06](https://doi.org/10.13026/a849-cd06), which is a **dataset DOI**, not the paper's DOI.
- Year/publication: peer-reviewed LREC 2022 resource paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main text and relevant appendix tables/validation reviewed; dataset files and code not reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how should medication QA combine structured prescriptions and narrative evidence when they overlap, disagree or each omit a relation?
- Review traceability: exploratory P15, provisional **core benchmark candidate** under [protocol 0.1](../prisma/README.md#review-protocol) C1–C3: patient-admission-specific medication QA using tables and notes. Benchmark paper, not evidence of a deployable LLM assistant. Formal source/run, record/report IDs, full eligibility assessment and student confirmation pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed search hit claimed.
- Extraction/appraisal: **real de-identified MIMIC-III** ICU records and 2018 n2c2 annotated discharge notes. It is eligible related-work evidence, **not an allowable prototype corpus** under the fully synthetic project plan.

## Problem and contribution

EHR prescription tables and clinical notes can repeat, contradict or complement each other. A structured record can give a drug and dose but not why it was prescribed, while a note may express the indication. DrugEHRQA supplies admission-specific medication questions with a natural-language form, SQL template, structured answer, note-derived answer and selected answer. The authors add a **modality-selection baseline** that routes each question to a table or text QA component (Sections 1, 3 and 5). They explicitly leave a jointly reasoning, context-rich multimodal answer model for future work (Section 1).

## Data and method

The corpus contains **70,381 question–answer pairs** generated from **nine medication question templates** and four surface variants of each template (three added paraphrases), anchored to **505 n2c2/MIMIC-III discharge summaries** and MIMIC-III `PRESCRIPTIONS`, `DIAGNOSES_ICD`, `D_ICD_DIAGNOSES` tables (Sections 1 and 3). The note annotations supply drug–attribute relations such as strength, form, route, dosage, frequency and reason. Some structured queries are nested; Table 1 classifies **49.9%** of generated SQL queries as 'very hard' by SQL syntax criteria, not by independent clinical-reasoning difficulty.

For the selected multimodal label, the generation rules choose the only available answer, the intersection if modalities overlap, or a question-type preferred modality if they differ (Section 3.5). The paper assumes structured prescriptions are normally current and reliable for direct attributes, whereas notes are preferred for derived relations such as drug–reason, where a direct table link is missing. This is a **dataset-labeling heuristic** and must not be generalized to every hospital workflow or to active-medication truth. Table A3 shows why apparent differences can be complementary: milligrams in a table versus tablet count in a note.

The dataset versioning matters. DrugEHRQA **basic** excludes table-only questions with nested SQL that its TREQS component cannot handle; **extended** includes them (Section 6). The publicly referenced real-data and n2c2 components require separate credentialed access (Section 7 and Appendix A.3). The released scripts alone do not provide a synthetic substitute.

## Evaluation

The paper uses an **80/10/10 train/dev/test split** (Section 6.1), but the inspected main text does not establish a patient-disjoint or template-disjoint split. Because many questions are generated from nine templates and 505 source notes, performance under a random QA-pair split may overestimate transfer to unseen patients/question forms. Check split code before reporting generalization.

For *table-only* questions, Table 2 (PDF p. 7) reports TREQS logical-form/execution accuracy **0.648 / 0.649** with its recovery step, versus **0.6384 / 0.6384** without; RAT-SQL has **0.8723 logical-form accuracy**, but **no execution accuracy** there, and the authors warn its metric ignores condition values. These are not directly equivalent 0.87 versus 0.65 answer-accuracy comparisons. For *note-only* questions, ClinicalBERT test exact match/F1 is **61.679 / 65.220**, versus BERT **61.363 / 64.307** (Table 3, PDF p. 8). The authors report **99.6% modality-selection accuracy**, but the full pipeline's answer quality is lower and the selector only chooses one modality; it does not reconcile both in a final explanation (Section 6.2).

Three computer-science PhD annotators checked a **random 500-example sample** of automatically selected answers and resolved disagreements by discussion/majority vote; the paper reports **0.2% incorrect** among this sampled label check (Appendix A.1–A.2). That does **not** validate all 70,381 labels, every clinical assumption or out-of-template cases. The appendix inconsistently says 70,380 rather than 70,381 total; use the main paper's stated total and note the discrepancy if quoting exact counts in a dissertation.

## Limitations

**Acknowledged by authors:** generation relies on MIMIC-III and n2c2 annotations, so it does not directly reproduce on other EHRs; only relation types present in the challenge annotations define question diversity (Section 7). Full joint table–note QA and cross-modal contextualization are future work (Sections 1 and 9).

**Identified for this thesis:** an admission-specific question is not necessarily a multi-visit temporal question. Template/paraphrase repetition can leak patterns across train/test unless split by patient/admission/template. The label rule can hide genuine contradictions by selecting one source, and an answer being present in both modalities does not guarantee it refers to the same date/status. Structured `PRESCRIPTIONS` may represent an order, not evidence of current use or adherence. The 500-example validation checked generated labels with a rubric based on the same source preferences; it was not an external clinical outcome study. Neither the dataset nor the baseline evaluates drug–drug interaction risk or allergy reconciliation.

## Implications for the thesis

P15 is a strong **task-design reference**. Build fully synthetic medication cases with a structured order and a dated note, each carrying separate source IDs. Include overlap, missing relation, complementary units, direct conflict, stopped drug, resumed drug, no documented indication and wrong-patient distractors. Ask the assistant to answer and explain *which source supports which assertion*; for unresolved conflicts, report uncertainty rather than force a preferred modality. Split by synthetic patient/scenario family and paraphrase family to test generalization. Compare deterministic structured lookup, note retrieval and hybrid evidence selection, with correctness and evidence support evaluated separately.

## Further references

- [P16 EHRSQL](P16-ehrsql.md): structured patient-record questions, temporal expressions and unanswerability.
- [P19 EHRCon](P19-ehrcon.md): explicit table–note consistency checking rather than choosing one answer.
- [P20 emrQA](P20-emrqa.md): earlier template-based note QA and the risks of repeated question forms.
