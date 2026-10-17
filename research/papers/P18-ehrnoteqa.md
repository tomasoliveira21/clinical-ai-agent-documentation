# P18 EHRNoteQA reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P18. Kweon, S., Kim, J., Kwak, H., et al. (2024). *EHRNoteQA: An LLM Benchmark for Real-World Clinical Practice Using Discharge Summaries*. **NeurIPS 37, Datasets and Benchmarks Track**. DOI: [10.52202/079017-3958](https://doi.org/10.52202/079017-3958).
- Official sources: [proceedings record](https://papers.nips.cc/paper_files/paper/2024/hash/e15c4afff22f12c4986c1fcb4e941e03-Abstract-Datasets_and_Benchmarks_Track.html); [37-page proceedings PDF](https://papers.nips.cc/paper_files/paper/2024/file/e15c4afff22f12c4986c1fcb4e941e03-Paper-Datasets_and_Benchmarks_Track.pdf); [credentialed PhysioNet release](https://doi.org/10.13026/acga-ht95); [authors' code](https://github.com/ji-youn-kim/EHRNoteQA).
- Year/publication: peer-reviewed 2024 conference benchmark. The proceedings webpage's abstract says **eight** topics; the downloadable paper's abstract and Section 3.4 specify **ten**. This note follows the full PDF.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main text and selected appendices consulted; restricted data and code not reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how should patient-specific, cross-admission clinical questions and answer quality be evaluated, beyond general medical-exam QA?
- Review traceability: exploratory P18, provisional **core benchmark candidate** under [protocol 0.1](../prisma/README.md#review-protocol). Formal run/export, record/report ID, eligibility and student confirmation pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed search hit claimed.
- Extraction/appraisal: **real de-identified MIMIC-IV** discharge summaries, English, 962 patients/questions and 1,659 source notes (PDF Table 1). Narrative-only input; clinician-reviewed QA; no synthetic prototype corpus, structured-table integration or independently assessed prescription safety.

## Problem and contribution

The authors argue that knowledge-test benchmarks and single-note EHR QA do not capture physicians' need to compare several admissions for the same patient. They introduce EHRNoteQA with one question per distinct patient, a full reference answer and four distractors, supporting both free-form and five-choice responses (Introduction; Sections 3.2–3.4).

The topics are treatment, assessment, problem, etiology, signs/symptoms, vitals, test results, history, instructions and plan. A question can cover multiple topics, so category percentages in Table 3 do not sum to 100%; treatment dominates at **64%**. This distribution matters if the thesis needs balanced medication/allergy subgroups.

## Data and method

The authors sample **1,000** MIMIC-IV patients with discharge histories that fit their model context bands: Level 1 at most 3,000 note tokens (one or two summaries) and Level 2 between 3,000 and 7,000 (one to three summaries). A GPT-4 draft proposes a question, correct answer and four wrong choices for each patient. Three clinicians review/refine them: **38** questions removed; of the remaining **962**, **206** questions, **338** correct answers and **966 of 3,842** distractors are modified (Sections 3.1–3.3). The final set has **529 Level 1** and **433 Level 2** questions; **1,659** notes altogether (Tables 1–2). Thus some but not all questions truly require multiple notes.

Preprocessing collapses whitespace and prefixes each note with patient ID, admission ID and chart time (Appendix C.1). This is a useful practical detail for preserving chronology. The model generation and evaluation used a compliant Azure setting for restricted MIMIC records; access to the dataset remains credentialed, not unrestricted public synthetic data (Section 3.2; proceedings data-access statement).

## Evaluation

The paper evaluates **27 models** across open-ended and multiple-choice QA (Section 4, Table 4). GPT-4 reaches **97.16% / 95.15%** multiple-choice accuracy in Levels 1/2 and **91.30% / 89.61%** open-ended; Llama3-70b-Instruct achieves **94.33% / 91.92%** and **89.04% / 86.84%** respectively. These are paper-specific, GPT-4-graded values and not clinical deployment accuracy. Models without 8k context have no Level 2 score. Comparing raw Level 1 and Level 2 scores is confounded by differences in patient/question groups, as well as length and admissions.

For free responses, GPT-4 sees the source summaries, question, reference answer and model answer, then grades correct/incorrect. In a **270 model-answer** reliability sample (10 per model), its agreement with three clinicians is reported as Cohen's kappa **0.757, 0.855 and 0.880**; clinician-to-clinician values are **0.808–0.903** (Section 4.1). Multiple-choice model outputs are also parsed by GPT-4; authors manually report **98%** parsing/evaluation accuracy. The automatic judge is therefore validated on a limited sample, not infallible.

For a proxy-validity comparison, **three clinicians** score answers from **19 models** on **300 separate DiSCQ questions** based on MIMIC-III; each clinician gets 100 distinct questions, so each model has 1,900 response judgments in total across clinicians (Section 4.4/5, Table 5). Across clinicians, EHRNoteQA open-ended rankings correlate with their scores at roughly **Spearman 0.78/Kendall 0.62**, higher than the selected comparison benchmarks. This is a **correlation across model rankings**, not 78% agreement on individual clinical answers or evidence of safety. GPT-4 scoring correlates better than BLEU/ROUGE/exact match in this comparison.

## Limitations

**Acknowledged by authors (Discussion):** MIMIC-IV-based rankings may not generalize to other institutions; proxy validation again uses MIMIC-III, so it is not independent health-system validation. Context bands omit longer histories/more admissions; only discharge summaries, not other note types, are represented.

**Identified for this thesis:** source records are real and access-controlled, not suitable as fully synthetic prototype patients. Only one question per patient means coverage of rare failure modes is limited. The topic mix and answers do not isolate temporal contradiction, medication interaction or allergy-state safety. GPT-4 helped generate, and also judges, benchmark responses, so judge biases and model-family advantages remain possible despite clinician checks. A cross-admission question needs answer-level evidence spans and date specificity in a physician assistant; benchmark accuracy alone does not test provenance. The webpage abstract's eight-vs-ten-topic discrepancy should be resolved by citing the PDF explicitly.

## Implications for the thesis

Adopt its **patient-disjoint question construction**, cross-admission medication-change examples, clinician review stages, explicit note metadata and open-answer evaluation design. Build analogous cases from fully synthetic histories and ask more than one carefully varied question per patient, including dated prescription status, allergy revision, conflict between note and table, and evidence absence. Stratify reported results by one versus multiple notes and by question type. Retain deterministic fact checks where possible and sample clinician judgments for answer correctness, support and harmful omissions. This benchmark can justify why general medical-exam performance is an inadequate primary endpoint for a patient assistant.

## Further references

- [P20 emrQA](P20-emrqa.md): predecessor template-based clinical-note QA and its diversity limits.
- [P17 LongHealth](P17-longhealth.md): fully fictional long-document complement.
- [P03 TIMER](P03-timer.md): temporal QA categories across a history.
