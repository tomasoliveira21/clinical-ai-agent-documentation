# P19 EHRCon reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P19. Kwon, Y., Kim, J., Lee, G., et al. (2024). *EHRCon: Dataset for Checking Consistency between Unstructured Notes and Structured Tables in Electronic Health Records*. **NeurIPS 37, Datasets and Benchmarks Track**. DOI: [10.52202/079017-2835](https://doi.org/10.52202/079017-2835).
- Official sources: [proceedings record](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a291dad965af9bc2e39ffeb2ca1c6dc0-Abstract-Datasets_and_Benchmarks_Track.html); [final paper PDF](https://proceedings.neurips.cc/paper_files/paper/2024/file/a291dad965af9bc2e39ffeb2ca1c6dc0-Paper-Datasets_and_Benchmarks_Track.pdf); [authors' repository](https://github.com/dustn1259/EHRCon). The webpage abstract says **3,943 entities**, whereas the PDF's abstract, Section 3 and Table 1 say **4,101**; the table's rows sum to 4,101. This note uses the PDF count.
- Year/publication: peer-reviewed NeurIPS 2024 benchmark paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main paper consulted, supplement and released annotations not exhaustively checked.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: when a patient's narrative note and structured record disagree, can the system detect and *localize* the disagreement without declaring one source automatically true?
- Review traceability: exploratory P19, provisional **core method/benchmark candidate** under [protocol 0.1](../prisma/README.md#review-protocol). Formal source/run, record/report IDs, eligibility and student confirmation pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed search hit claimed.
- Extraction/appraisal: **real de-identified MIMIC-III** ICU data; 105 English notes, 4,101 annotated entities compared with 13 tables; discharge, physician and nursing notes; original MIMIC and OMOP schema variants. It is a method/evaluation reference, not the project's synthetic patient corpus.

## Problem and contribution

An EHR can represent the same event in prose and structured rows, with different values, times or missing entries. EHRCon defines an entity-level **consistency** task for notes versus tables, annotated with the relevant table/column and discrepancy type (Sections 1 and 3). The authors correctly avoid treating a mismatch as proof that the text or the table is false: both can be erroneous (Section 3.1). CheckEHR is an eight-stage LLM-assisted pipeline to segment notes, extract entities, interpret time, map tables and terminology, form a note-derived pseudo table, self-correct, normalize values, and query the database (Section 4).

## Data and method

The **4,101** entities come from **38 discharge summaries, 33 physician notes and 34 nursing notes** (105 total). Table 1 reports **2,933 consistent** and **1,168 inconsistent** labels; **3,011** are numeric-value entities (Type 1), **1,090** are verifiable presence entities (Type 2). Free-form string-value Type 3 entities are retained as potential future work but excluded from the main experiments because matching them is hard (Section 3.1). From Table 1, 727 inconsistencies occur in discharge summaries, 300 in physician notes and 141 in nursing notes; these are sample counts, not population rates.

Annotators identify items, map synonyms/abbreviations and drug brand–generic names, extract value/unit/time, run SQL and mask conditions to determine which field caused a mismatch (Section 3.3). Their temporal rules distinguish exact timestamps, narrative approximations and absent dates; an approximate event can receive a ±1-day window, while a date-free discharge-summary statement is checked over the admission interval (Section 3.1). This is a design choice, not a universal clinical truth. The published analysis finds **56.16% of discrepancies related to time**, of which **58.23%** differ by one hour (Section 3.4). De-identification or system handling may produce some of these differences.

The experiments remove note content that cannot readily be checked against current-admission tables, such as pre-admission history (Section 5.1). This makes the benchmark narrower than a longitudinal assistant's full history and should be reflected in any transfer claim.

## Evaluation

The paper measures entity classification after extraction using per-note averaged **precision, recall and intersection** (Section 5.1). Precision divides correctly classified entities by all recognized entities; recall divides by all human-labeled entities; intersection divides by correctly *recognized* entities. The last measure conditions on successful entity recognition and therefore looks much higher than end-to-end recall. It is not a 86%-accurate clinical inconsistency detector.

On original MIMIC-III, few-shot CheckEHR with GPT-3.5 (0613) has **61.06% recall, 48.63% precision and 86.25% intersection**; direct GPT-3.5 with schema information yields **10.12% recall and 8.75% precision** (Section 5.2, Table 2). In zero-shot, Llama-3 70B reaches **52.39% recall and 38.01% precision**. Other models vary, and Mixtral scores zero in the zero-shot setup. Entity extraction is the major bottleneck even when downstream classification is easier. On MIMIC-OMOP, Table 3 provides gold entities and skips NER; its **54.36%** recall for Tulu2 must therefore not be directly compared as an end-to-end OMOP-vs-MIMIC test. In a 25%-test-set component analysis, giving more gold intermediate outputs lifts GPT-3.5 recall from **76.11%** with gold entities to **92.83%** after additional gold steps (Section 5.4); this diagnoses stage errors rather than demonstrating that a deployable system achieves 92.83%.

## Limitations

**Acknowledged by authors (Section 6):** MIMIC de-identification can introduce mismatches not present in actual hospital data; 105 notes do not cover the full diversity of records, and scaling annotations is difficult. The experimental preprocessing further excludes history not verifiable through the selected tables.

**Identified for this thesis:** exact equality can flag clinically harmless timestamp shifts or synonyms, while an apparently matching note/table pair can still be clinically wrong. Prescriptions and note mentions do not independently establish actual administration, active medication status or exposure at a query time. A missing structured entry is not always a patient-level absence. The sample is ICU and English; this offers no direct validation in Portuguese synthetic records. The archived proceedings HTML and PDF disagree on entity count, so cite the PDF/Table 1 when reporting numbers. The synthetic prototype should intentionally include both true and benign mismatches with known ground truth.

## Implications for the thesis

Represent note and table statements as claims with patient, event time, recorded time, source, value, unit and status. Compare them *after* name normalization and time-window resolution, and return a typed result: agreement, mismatch (field and sources), insufficient matching information, or unresolved ambiguity. Build controlled synthetic pairs for drug name vs brand, dose, stop/restart, allergy confirmed/refuted, delayed entry and time-zone or de-identification-like shift. Preserve both source citations and ask the clinician to reconcile high-risk contradictions rather than silently choosing a winner. Evaluate detection recall, false alarms, cause localization and downstream answer behavior separately. EHRCon supplies a strong justification for this test design, not a ready-made safety guarantee.

## Further references

- [P15 DrugEHRQA](P15-drugehrqa.md): question answering when medication facts appear in notes and tables.
- [P16 EHRSQL](P16-ehrsql.md): structured queries with explicit temporal expressions and answerability.
- [P03 TIMER](P03-timer.md): longitudinal time reasoning beyond same-admission field matching.
