# P17 LongHealth reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P17. Adams, L., Busch, F., Han, T., et al. (2025). *LongHealth: A Question Answering Benchmark with Long Clinical Documents*. **Journal of Healthcare Informatics Research 9**, 280–296. DOI: [10.1007/s41666-025-00204-w](https://doi.org/10.1007/s41666-025-00204-w).
- Official sources: [final journal article](https://link.springer.com/article/10.1007/s41666-025-00204-w); [authors' benchmark and code](https://github.com/kbressem/LongHealth). The repository README still cites the 2024 preprint; use the 2025 journal article for reported model comparisons.
- Year/publication: peer-reviewed article, published 14 June 2025. Earlier arXiv version exists.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Final article's methods, results, limitations and benchmark README consulted; individual case files and supplementary tables not audited.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: can an assistant reliably locate and time-order facts in long, fully fictional patient histories, isolate the correct patient, and abstain when the required record is unavailable?
- Review traceability: exploratory P17, provisional **core benchmark candidate** under [protocol 0.1](../prisma/README.md#review-protocol), particularly for synthetic longitudinal note QA. Source/run, record/report IDs, eligibility decision and student confirmation pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed result or PRISMA inclusion claimed.
- Extraction/appraisal: physician-authored **fictional** records in English; 20 cases with 400 five-option questions; long narrative notes, no demonstrated structured EHR tables or medication-interaction safety evaluation. Evidence: final article Sections 2–4 and Tables 2–4. Dataset licence in the authors' repository is Apache-2.0, but README asks users not to republish examples to limit training contamination; check files and terms before reuse.

## Problem and contribution

Short medical QA benchmarks chiefly test general knowledge. LongHealth tests finding facts in long patient documentation, separating one person's record from distractor patients, ordering events, and recognizing insufficient evidence. Clinicians authored and independently reviewed the fictional cases, making it especially relevant to a prototype that must avoid real patient data (Section 2.1).

Distinguish **question categories** (information extraction, missing/not-stated information, chronological sorting) from the paper's three **evaluation tasks**: shuffled single-patient documents; a target patient's documents mixed with other patients; and a deliberately absent target patient for which the model should choose an insufficient-information option (Sections 2.1–2.2). Calling Task 3 a temporal benchmark would confuse these levels.

## Data and method

Each of the 20 fictional patients has 2–15 discharge notes and 20 five-option multiple-choice questions. The abstract gives **5,090–6,754 words** per case, although the authors' repository table lists a **5,040-word** polytrauma case and **5,079-word** galactosemia case; use the released file counts if an exact range is needed. Notes differ in length and evidence is scattered through the history (Section 2.1; repository README). No actual patient's clinical record is claimed to be represented.

The authors test **11 open-source models plus GPT-3.5 Turbo**, requiring at least a 16,000-token context. They use zero-shot prompts, temperature zero, one question at a time and a common system prompt, with five shuffles/repetitions per task. Task 1 also varies context length. No retrieval system, fine-tuning or clinician-assisted answer workflow is evaluated (Section 2.2). The dataset/code repository includes the cases and evaluation scripts, but this reading has not inspected the question labels or run the benchmark.

## Evaluation

The main outcome is **multiple-choice accuracy averaged over five runs**, not clinical safety or open-answer faithfulness. At 16,000 tokens, Task 1 reaches **84%** for Mistral-Small-24B-Instruct-2501, **81%** for Llama-4-Scout-17B-16E-Instruct and **76%** for Mixtral-8×7B-Instruct-v0.1 (Section 3.1, Table 2). Context-length effects are model-dependent: nine 16k-capable models decline as prompts grow from 4k to 16k, whereas a separate subset tested up to 32k fluctuates only modestly. Thus the paper does not show a uniform long-context decline across every model.

With other patients' documents mixed in (Task 2), the two strongest listed models score **93%** and **82%** respectively, whereas GPT-3.5 Turbo is **27%**, Mixtral-8×7B **38%**, and several others fall substantially relative to Task 1 (Section 3.2, Table 3). The two leaders improve, so it is inaccurate to say every model worsens with distractors. In the absent-patient abstention task, the two leaders drop to **76%** and **74%** (Section 3.3, Table 4). The task adds an explicit 'cannot answer' choice, making this an easier decision format than freely worded clinical refusal, though accuracy remains imperfect.

These are model- and task-specific scores from the final journal version. The paper does not compare text-only RAG, a structured query engine, or a hybrid assistant on the same benchmark; no superiority of one proposed thesis architecture follows directly.

## Limitations

**Acknowledged by authors (Section 4.1):** 20 deliberately selected diagnoses are not a random clinical population; a small physician group may imprint its style and assumptions; prompts were not optimized; models with shorter contexts and RAG systems were omitted; multiple-choice tasks differ from open-ended clinical questions. They expressly invite future RAG assessment on LongHealth.

**Identified for this thesis:** no evidence that questions test allergy reconciliation, drug–drug interactions, prescription safety or source-cited explanations. Fictional cases may be realistic in style without guaranteeing medication and temporal consistency at a structured-data level. Answer choices can cue a model; scores cannot be transferred to a Portuguese-language, open-answer workflow. Five shuffles of the same 400 questions assess order sensitivity, not patient-disjoint generalization. Public examples can contaminate later models, which the repository itself warns about. The apparent word-count discrepancy should be resolved against dataset files before quoting an exact minimum.

## Implications for the thesis

LongHealth is a strong **synthetic benchmark candidate** for patient isolation, long-context retrieval, event sorting and abstention. Use its case-level structure as a design reference, then add separately generated structured events, dates, medication changes and allergies if the thesis needs those dimensions. Maintain patient-disjoint evaluation and keep answer provenance: patient ID, note/date and the exact span or structured field. Compare a long-context direct-prompt baseline with text retrieval and a hybrid temporal/structured approach on *the same* cases and questions. For an open-answer physician assistant, evaluate factual support and refusal quality beyond multiple-choice accuracy. Any reuse of released cases should respect the repository's anti-contamination request.

## Further references

- [P03 TIMER](P03-timer.md): broader temporal question types across longitudinal records.
- [P16 EHRSQL](P16-ehrsql.md): complementary structured-time and answerability benchmark.
- [P40 Lost in the Middle](P40-lost-in-the-middle.md): evidence-position sensitivity, which the LongHealth article also discusses.

## Earlier discovery provenance

Earlier exploratory export-membership checks remain in [Git provenance](../prisma/provenance.md). They supply no active selection count. The original discovery route and assisted reading status are not relabelled.

## Active direct-source traceability, clarified 17 October 2026

The **13 October** direct PubMed v0.2 pilot verified PMID [40726742](https://pubmed.ncbi.nlm.nih.gov/40726742/) and its DOI in corrected Q1; the [exact query and seed check](../prisma/README.md#direct-pubmed-v02-pilot-13-october-2026) preserve the execution evidence. This is retrieval verification, not a new search on 17 October, final inclusion or confirmation that the student read the article. The earlier exploratory membership remains provenance only. Continue through the active guide and record student reading separately; the source analysis and original access limits in this note are unchanged.


The [17 October complete direct run](../prisma/runs/2026-10-17/README.md) separately exported this article by PMID/DOI. This new run does not change the historical pilot date or the student reading status.
