# P16 EHRSQL reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P16. Lee, G., Hwang, H., Bae, S., Kwon, Y., Shin, W., Yang, S., Seo, M., Kim, J.-Y., & Choi, E. (2022). *EHRSQL: A Practical Text-to-SQL Benchmark for Electronic Health Records*. **NeurIPS 35, Datasets and Benchmarks Track**. DOI: [10.52202/068431-1134](https://doi.org/10.52202/068431-1134).
- Official sources: [NeurIPS proceedings](https://proceedings.neurips.cc/paper_files/paper/2022/hash/643e347250cf9289e5a2a6c1ed5ee42e-Abstract-Datasets_and_Benchmarks.html); [paper PDF](https://proceedings.neurips.cc/paper_files/paper/2022/file/643e347250cf9289e5a2a6c1ed5ee42e-Paper-Datasets_and_Benchmarks.pdf); [authors' dataset/code](https://github.com/glee4810/EHRSQL).
- Year/publication: peer-reviewed NeurIPS 2022 benchmark paper; later arXiv deposit is not the publication date used here.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main paper methods, benchmark design, results and limitations reviewed; supplement/code not reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how can a clinical assistant query structured, time-indexed records and identify questions that its available evidence cannot answer?
- Review traceability: exploratory P16, provisional **core benchmark candidate** under [protocol 0.1](../prisma/README.md#review-protocol). It includes patient-specific structured-EHR questions and temporal QA, though also population-level and no-patient queries; evaluate relevant subset separately. Formal source/run, record/report ID, full eligibility and student confirmation pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed search hit claimed.
- Extraction/appraisal: real de-identified **MIMIC-III and eICU** database schemas/data; staff questions from one Korean university hospital; template-derived English QA. Real data can inform related work but cannot be used as this project's fully synthetic prototype records.

## Problem and contribution

Prior EHR text-to-SQL benchmarks did not adequately cover the questions hospital staff ask, complex time expressions or refusal when the database cannot answer. The authors polled **222 staff** and collected **1,742 utterances**, then constructed questions and annotated SQL against MIMIC-III and eICU (Sections 1 and 3). EHRSQL tests both answerable semantic parsing and identifying out-of-scope/unanswerable requests (Section 4).

The question scopes include **one patient, groups of patients and no patient**. Only the first, and some group questions as a comparison, align with the proposed physician-facing patient-history assistant. Do not treat the benchmark's overall score as patient-specific QA performance.

## Data and method

From staff requests and derived variants, the authors curate **230 question templates**: **174 answerable** and **56 unanswerable** (Section 3.1.1). They map answerable templates to SQL in both EHR schemas. Time can constrain an overall interval, a relation between events or a specific first/last/timepoint; expressions can be absolute, relative or mixed (Section 3.1.2). This is directly useful for designing synthetic questions such as 'after the last admission' or 'before the medication was stopped'.

The paper reports **24,411 question pairs** in total; for each database, about 9.3K training, 1.1K validation and 1.8K test pairs. The same templates appear across splits, while unanswerable questions are **held out of training** and make up **33% of validation/test** (Section 4.1). The release arrangement is described as train+validation public and test hidden at publication. The unanswerable group includes missing schema fields and external-knowledge questions; these are not the same as a patient fact absent from an otherwise appropriate schema, so both types must be represented in our evaluation.

## Evaluation

The authors use T5-base with and without schema serialization, plus refusal thresholds based on maximum decoding entropy (Section 4.3). They distinguish **F1_ans**, detecting answerability, from **F1_exe**, which counts an accepted question as correct only when the SQL execution returns the right answer (Section 4.2). Table 5 (PDF p. 9) shows the benefit of this distinction. On **MIMIC-III test** with the T5 percentile threshold, **F1_ans 91.4** and **F1_exe 89.9**; with **no threshold**, F1_ans **80.3** and F1_exe **76.6**. The eICU T5 percentile-threshold test gives **90.8 / 89.5**, versus no-threshold **80.4 / 76.5**. The percentile cutoff is tuned to the benchmark's known **33% unanswerable share**, so the gain cannot be assumed under a different real-world prevalence. These metrics combine abstention and execution, not clinician-judged answer quality.

For zero-shot domain transfer, a general-domain Spider-style parser can parse only about **7% (107/1,515)** of EHRSQL's answerable validation queries under its grammar; on that parsable subset, GAP execution accuracy is **5/107 (4.7%)** in Table 6, while the prose calls this 5.8% (an apparent numerical discrepancy). The larger point is limited grammar compatibility and domain transfer, not the exact rounded percentage. Complex temporal SQL operators are among the obstacles (Section 4.4).

## Limitations

**Acknowledged by authors:** requests came from one Korean hospital, paraphrases may underrepresent clinical jargon, and only two EHR schemas were labeled (Conclusion). The task fixes most condition values rather than requiring the model to normalize all drug/diagnosis mentions (Section 4.1).

**Identified for this thesis:** repeated templates across splits do not demonstrate generalization to a novel clinical question form or a new health system. The data are relational; they do not assess note retrieval, medication reconciliation, allergy status, clinical reasoning or source-backed natural-language explanations. A threshold tuned to a fixed unanswerable rate is not calibrated for deployment. 'Unanswerable by SQL' can be answerable using a vetted guideline or a note, so an assistant must name the missing source class rather than produce a blanket refusal. Real MIMIC/eICU records are not eligible for the synthetic prototype corpus.

## Implications for the thesis

Adapt EHRSQL's **time-expression taxonomy and abstention design** to a fully synthetic, patient-disjoint set. Represent event time and recording time, and define the consultation cutoff. Test direct lookup, first/last, intervals, before/after, medication changes, and cases that are answerable only from notes, only from structured data, from external knowledge, or from none. Evaluate answerability and correctness separately; if generating SQL, constrain it to a read-only schema and compare its result to a deterministic oracle. A well-formed query is not necessarily a correct clinical answer.

## Further references

- [P15 DrugEHRQA](P15-drugehrqa.md): complementary text/table medication answers.
- [P04 EHRAgent](P04-ehragent.md): tool/code-based EHR reasoning, including execution feedback.
- [P03 TIMER](P03-timer.md): richer patient-history temporal reasoning beyond SQL time filters.
