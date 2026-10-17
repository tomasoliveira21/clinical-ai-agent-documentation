# P03 TIMER reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P03. Hejie Cui, Alyssa Unell, Bowen Chen, Jason Alan Fries, Emily Alsentzer, Sanmi Koyejo, and Nigam H. Shah (2025). *TIMER: temporal instruction modeling and evaluation for longitudinal clinical records*.
- DOI: `10.1038/s41746-025-01965-9`. [Publication](https://www.nature.com/articles/s41746-025-01965-9), [main PDF](https://www.nature.com/articles/s41746-025-01965-9.pdf), and [supplement](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41746-025-01965-9/MediaObjects/41746_2025_1965_MOESM1_ESM.pdf).
- Year and publication: 2025, *npj Digital Medicine* 8, Article 577; journal article.
- Historical source-check status: fully read in an AI-assisted first pass; critical verification pending. Main text and supplement reviewed, with visual checks of the principal result tables and targeted inspection of public code/documentation. This is not a full code audit or an experimental reproduction.
- Reading date: 27 September 2026. Zotero: not imported in this task.
- Thesis question: how can we assess whether an assistant connects evidence across a patient's history, including older events that change the interpretation of current information?

- Review traceability (migration, 28 September 2026): previously identified exploratory reference P03; core candidate; formal query retrieval, record/report/study IDs and eligibility decision pending under [protocol 0.1](../prisma/README.md#review-protocol). See the [seed register](../prisma/README.md#paper-route-register). This addition does not change the original reading status.

## Problem and contribution

TIMER combines temporal instruction tuning with evaluation on longitudinal records. Its [public workflow](https://github.com/som-shahlab/TIMER#introduction) develops training questions and reference answers tied to dates, adjusts their coverage of the timeline, and compares generated answers against references.

For this thesis, its immediate value is a way to design and inspect temporal questions. It does not settle our choice of retrieval or structured-query architecture. Keep three research roles separate: [P01](P01-medrag.md) informs retrieval comparisons, [P02](P02-temporal-clinical-summarization.md) informs historical-context experiments, and P03 informs training and evaluation coverage. Scores across those papers should not be compared as if they measured the same task.

## Data and method

**Provenance.** Methods identify real, de-identified STARR records; Data availability uses ambiguous synthetic-data terminology and promises a minimal public sample. Training uses 5,000 pairs per temporal distribution. TIMER-Eval uses disjoint timelines and questions requiring multiple dated evidence snippets. [Main paper, Methods and Data availability](https://www.nature.com/articles/s41746-025-01965-9).

**Public implementation.** The [README](https://github.com/som-shahlab/TIMER#module-1-timer-instruction-tuning-and-timer-eval-data-generation) documents this sequence:

1. Sample patient identifiers from a BigQuery database and provide their EHRs.
2. Generate instruction-response pairs from the supplied records, using a 16,000-token context.
3. Package each example as `instruction`, `input` containing the EHR context, and `output` containing the answer.
4. Select questions according to recent, beginning/end, or uniform temporal coverage.
5. Instruction-tune the model and evaluate its responses using reference answers and patient context.

The unit here is a question-context-answer example, not necessarily a unique patient. Multiple examples can refer to one history; a count of pairs must not become a patient count. The inspected reporting does not give me a sufficiently clear final test-question and unique-patient denominator to record one confidently.

The [generation prompt](https://github.com/som-shahlab/TIMER/blob/main/timer/prompt_template/general_visit_evidence.txt) is in English and assumes chronologically ordered XML records. It asks for clinician-oriented questions, answers and supporting visit dates, excluding time of day. Crucially, it generates questions and answers **from an existing history**. This is not evidence that the history itself is wholly fictional. The [sampling script](https://github.com/som-shahlab/TIMER/blob/main/timer/instruct_gen/sample_patients.py) likewise operates on an existing database.

The [supplement, Note 3](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41746-025-01965-9/MediaObjects/41746_2025_1965_MOESM1_ESM.pdf) describes LoRA training of Llama-3.1-8B-Instruct and additional tuning of Qwen-2.5-7B-Instruct; the Llama setup uses one H100, six epochs and effective batch size 16. These are experimental settings, not requirements for our exploratory phase.

**Availability checked on 27 September 2026.** Public code is covered by the [README's MIT licence](https://github.com/som-shahlab/TIMER#license). The complete [repository tree inspected at commit `c91d81c6`](https://github.com/som-shahlab/TIMER/tree/c91d81c6cdccbc28abb8b38ae5085df846e14b37) contained no dataset files or documented sample-data download. This means that a usable sample was not located in the inspected repository, not that none exists anywhere. Software licensing does not establish rights to clinical data. A fully synthetic patient corpus meeting our requirements remains unverified; retain TIMER as a methodological reference. No patient dataset was downloaded or pipeline executed.

## Evaluation

GPT-4o-mini judges MedAlign and TIMER-Eval. Selected means from [Table 1, PDF p. 3](https://www.nature.com/articles/s41746-025-01965-9.pdf):

| Comparison | Benchmark / metric (%) | Before → after |
| --- | --- | --- |
| Llama base → TIMER | MedAlign / correctness | 30.69 → 34.32 |
| Llama base → TIMER | TIMER-Eval / correctness | 45.02 → 48.51 |
| Qwen base → TIMER | TIMER-Eval / correctness | 51.49 → 54.73 |
| Medical QA tuning (MedInstruct) → TIMER, Llama | MedAlign / completeness | 16.83 → 23.43 |

The last change is **6.60 percentage points**. Table 1 reports bootstrap standard deviations; means alone do not establish significance. Table 2's **Win% denotes winning margins**, not accuracy. Table 5 reports a **+6.50% pairwise preference advantage** for Full-Timeline versus Recent-Events training under uniform evaluation. [Tables 1, 2 and 5](https://www.nature.com/articles/s41746-025-01965-9).

**How to read the scores.** Supplementary Note 4 uses separate binary judgments: correctness requires no factual errors and accurate key reference information; completeness requires all important reference points. The judge receives the EHR, question, candidate answer and reference. Thus, these percentages count passed judgments, not individually correct facts or physician-verified answers. Note 5's pairwise prompt discourages ties, so its preference margins depend on the judging protocol. Note 6 also reports reference-overlap metrics. Note 7 explains that annotators received no rigid complexity guidelines. [Supplement, Notes 4–7, PDF pp. 2–5](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41746-025-01965-9/MediaObjects/41746_2025_1965_MOESM1_ESM.pdf).

**Interpretation for our evaluation.** A binary completeness score can hide the difference between one omitted detail and several missing events. A preference margin also cannot show whether both competing answers are unacceptable. Record errors and omissions alongside aggregate scores. Agreement between model rankings would not, by itself, validate every individual judgment. Before reproduction, resolve test denominators, patient separation, context budgets, judge ordering and uncertainty calculations.

## Limitations

**Acknowledged by the authors:** generation bias, incomplete clinician screening, and missing fairness/calibration assessment. [Discussion](https://www.nature.com/articles/s41746-025-01965-9).

**Our critical interpretation and transfer limits:**

- A question can mention two dates while requiring little synthesis. Our rubric should distinguish retrieving two facts, ordering events, detecting a status change and explaining a supported relationship. Temporal co-occurrence is not proof of causation.
- Covering early, middle and recent events is different from varying their token positions in a prompt. Test these separately before attributing an error to neglect of the middle of the context.
- Alignment between training and test distributions is not sufficient evidence of robustness to a different physician workload. Preserve both a deliberately balanced diagnostic set and a set reflecting the agreed clinical questions.
- Dates do not uniquely identify evidence. Several notes may share a date, and a note may describe an earlier event. An assistant needs record identifiers and a rule for when information became available.
- Generating both questions and references with models creates a shared-error risk. A fluent reference must be checked against the synthetic source records, especially for unanswerable or conflicting cases.
- None of these scores establishes allergy reconciliation, drug-interaction detection, Portuguese-language transfer or benefit during consultation. Each needs its own task definition and evidence.

## Implications for the thesis

These are **proposed thesis choices**, not additional TIMER findings. Prioritize evaluation design now; defer fine-tuning until a measured failure justifies it.

For the [synthetic-data investigation](../investigations/001-longitudinal-data.md), prepare a small documentary pilot using fully synthetic histories. Link each question to [CQ01–CQ03](../problem-statement.md), a consultation date T, supporting record IDs, an expected answer and acceptable uncertainty. Keep event dates and recording dates separately. Information recorded after T must be excluded from an answer about what was known at T.

| Proposed scenario | What the reference answer should demonstrate |
| --- | --- |
| A treatment is stopped and later restarted | Correct intervals and status at the chosen T |
| An old allergy report is later confirmed or refuted | The documented change and evidence available by T |
| Evidence needed for an answer occurs midway through a long history | Recovery of the relevant event despite unrelated recent notes |
| A later note describes an earlier event | Correct handling of information unavailable at T |
| Two records disagree without a documented resolution | An explicit conflict, without inventing a resolution |
| A proposed medication requires facts absent from the record | A statement of missing information, without asserting safety |

Keep useful single-event lookup questions alongside multi-event questions, reporting them separately. Do not remove simple questions solely to make the benchmark appear more complex. For medication concerns, combine patient evidence with a separately identified pharmacological source; temporal accuracy alone does not validate a risk label.

In the [evaluation design](../evaluation.md), distinguish factual correctness, completeness, temporal status, citation support, use of future information and handling of missing evidence. Hold the synthetic patients, available information and reference answers constant when comparing direct context, retrieval and structured tools. Separate development from testing by patient and track reused question templates so that a nominal patient split does not conceal repetitive tasks.

Three next research steps require no implementation: agree the temporal rubric with the supervisors; inspect a few synthetic histories for the required dates and identifiers; then draft and review the pilot questions. This note does not change the architecture or claim that those steps have been completed.

## Further references

- [P02: Longitudinal clinical summarization and prediction](P02-temporal-clinical-summarization.md): compare handling of historical context and the distinction between retrospective reconstruction and an answer restricted to information available at T.
- [P05: Enabling Large Language Models to Generate Text with Citations](https://aclanthology.org/2023.emnlp-main.398/): investigate assessment of evidence support separately from answer quality.
- [P06: Synthea](https://pubmed.ncbi.nlm.nih.gov/29025144/): inspect whether a fully synthetic trajectory source supplies the events needed for the proposed temporal cases.

## Earlier discovery provenance

Earlier exploratory export-membership checks remain in [Git provenance](../prisma/provenance.md). They supply no active selection count. The original discovery route and assisted reading status are not relabelled.

## Active direct-source traceability, clarified 17 October 2026

The **13 October** direct PubMed v0.2 pilot verified PMID [41006898](https://pubmed.ncbi.nlm.nih.gov/41006898/) and its DOI in corrected Q1; the [exact query and seed check](../prisma/README.md#direct-pubmed-v02-pilot-13-october-2026) preserve the execution evidence. This is retrieval verification, not a new search on 17 October, final inclusion or confirmation that the student read the article. The earlier exploratory membership remains provenance only. Continue through the active guide and record student reading separately; the source analysis and original access limits in this note are unchanged.


The [17 October complete direct run](../prisma/runs/2026-10-17/README.md) separately exported this article by PMID/DOI. This new run does not change the historical pilot date or the student reading status.
