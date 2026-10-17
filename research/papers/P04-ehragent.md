# P04 EHRAgent reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P04. Wenqi Shi, Ran Xu, Yuchen Zhuang, Yue Yu, Jieyu Zhang, Hang Wu, Yuanda Zhu, Joyce C. Ho, Carl Yang, and May Dongmei Wang (2024). *EHRAgent: Code Empowers Large Language Models for Few-shot Complex Tabular Reasoning on Electronic Health Records*.
- DOI: `10.18653/v1/2024.emnlp-main.1245`. [Publication](https://aclanthology.org/2024.emnlp-main.1245/) and [full text](https://aclanthology.org/2024.emnlp-main.1245.pdf).
- Year and publication: 2024, *Proceedings of EMNLP*, pp. 22315-22339; conference publication, not a preprint.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main methods, results and limitations reviewed, together with appendices on datasets, tools, prompts, memory, ablations, cost and errors. Principal result tables checked visually; selected public implementation files inspected. Full code audit and experimental reproduction remain open.
- Reading date: 27 September 2026. Zotero: not imported in this task.
- Thesis question: when does answering a physician's question require structured operations across records, and how should we evaluate an agent that generates and executes those operations?

- Review traceability (migration, 28 September 2026): previously identified exploratory reference P04; core candidate; formal query retrieval, record/report/study IDs and eligibility decision pending under [protocol 0.1](../prisma/README.md#review-protocol). See the [seed register](../prisma/README.md#paper-route-register). This addition does not change the original reading status.

## Problem and contribution

EHRAgent translates natural-language questions about structured electronic health records into executable Python plans. These plans can call tools to load tables, filter records, retrieve values, calculate quantities and execute SQL. The agent uses execution feedback to revise its code, with a separate step that explains likely causes of errors. It also generates query-specific information from database descriptions and retrieves previous successful examples for its prompt (Sections 2-3, pp. 22317-22319).

The contribution is a combination of schema-guided planning, example memory and iterative execution for tabular question answering. It is relevant to the structured-data component of our physician-assistance agent. It does not demonstrate a complete clinical assistant, narrative-document RAG, allergy reconciliation or pharmacological risk assessment.

Compared with [P01](P01-medrag.md), retrieval here selects worked examples rather than medical documents. Compared with [P02](P02-temporal-clinical-summarization.md) and [P03](P03-timer.md), the central task is obtaining answers through operations on tables. Temporal conditions occur within queries, but dedicated evaluation of changing clinical status is still needed for our thesis.

## Data and method

**Data and unit of analysis.** The paper evaluates three benchmark configurations drawn from two underlying clinical sources. These are English-language questions over databases derived from real, de-identified records, not three independent synthetic patient populations. TREQS is also based on MIMIC-III (Appendix A, p. 22327; PDF p. 13).

| Configuration in the paper | Benchmark and underlying source | Reported questions | Tables | Mean tables per question |
| --- | --- | --- | --- | --- |
| MIMIC-III | EHRSQL over MIMIC-III | 580 | 17 | 2.52 |
| eICU | EHRSQL over eICU | 580 | 10 | 1.74 |
| TREQS | MIMICSQL/TREQS over MIMIC-III | 996 | 5 | 1.48 |

Counts come from Table 3 and refer to question examples, not patients. TREQS uses template-generated questions. Ground-truth answers are obtained by executing reference SQL; examples with unexecutable SQL or empty results are removed (Appendices A.5 and E.2). This filtering matters for our missing-information cases: an empty result is a meaningful outcome that our assistant must be able to explain.

**Workflow.** Four components cooperate (Section 3; Figure 3):

1. **Generate information about the relevant data.** The LLM receives table/column descriptions and the question, then identifies likely tables, fields and relationships. This is model-generated guidance about the schema; it is not retrieval from a validated pharmacological knowledge base.
2. **Select examples from memory.** Question similarity, measured using negative Levenshtein distance, selects relevant successful question/knowledge/code examples. This is string-based example retrieval, not a demonstrated semantic patient-record retriever.
3. **Generate and execute code.** Python orchestrates the tools, potentially including SQL. The executor returns results or errors for further iterations.
4. **Explain and repair errors.** An additional LLM step examines the question, code and execution error, proposes likely causes, and feeds those explanations into revision.

Appendix B lists database loading, filtering, value retrieval/aggregation, calculation, date calculation and SQL interpretation. The calculator uses WolframAlpha in the described setup. The main experiments use `gpt-4-0613`, temperature 0, four manually prepared initial demonstrations per dataset, and a maximum interaction-step threshold of 10. Appendix F.1 adds a GPT-3.5 comparison. These are historical experimental settings, not current model or framework recommendations (Section 4.1; Appendices B and E).

**Availability checked on 27 September 2026.** The [official implementation](https://github.com/wshi83/EhrAgent/tree/7dfcaf36c230d0b987a16aabe64b8d3024ccd8a6) is publicly readable. No licence file or README licence statement was found in the inspected repository; do not assume that public visibility grants an identified open-source licence. The [README](https://github.com/wshi83/EhrAgent#data-preparation) advertises preprocessed EHRSQL data, and the publication page advertises software/data archives. Their contents and download accessibility were not verified here.

The [current EHRSQL documentation](https://github.com/glee4810/EHRSQL#database) describes shuffled patient values and warns that its databases are for SQL evaluation, not clinical analysis. It also documents changes after this paper, so a reproduction must identify the experimental version. The [TREQS documentation](https://github.com/wangpinggl/TREQS#dataset) describes MIMIC-derived data with synthetic patient names. Shuffling values or replacing names does not establish fully synthetic clinical histories. Our prototype remains restricted to fully synthetic patients, including narrative notes. No patient dataset was downloaded and no agent code was run.

## Evaluation

**Baselines and metrics.** Nine baselines cover natural-language planning/tool use, text-to-SQL and code execution, including ReAct, Reflexion, DIN-SQL, Self-Debugging and AutoGen. Methods receive the same initial metadata, tool descriptions and four demonstrations by default, but their capabilities, memory and interaction patterns differ (Section 4.1; Appendix C).

- **Success rate (SR):** percentage of questions judged successfully answered against the benchmark reference.
- **Completion rate (CR):** percentage for which an executable plan is produced, whether or not its answer is correct.

Neither metric is a physician rating or a clinical-outcome measure. The paper's textual description does not establish strict exact-match scoring. In the inspected public [evaluation script](https://github.com/wshi83/EhrAgent/blob/7dfcaf36c230d0b987a16aabe64b8d3024ccd8a6/ehragent/evaluate.py), the judge uses substring containment after limited normalization. That is weaker than equality of typed values or complete result sets. This is a static-code observation; it does not quantify how much the published scores would change under a stricter evaluator.

**Main results.** Table 1, p. 22320 (PDF p. 6), reports the following all-question results with GPT-4:

| Configuration | Best baseline by SR | Baseline SR (%) | EHRAgent SR (%) | EHRAgent CR (%) | SR gain (percentage points) |
| --- | --- | --- | --- | --- | --- |
| MIMIC-III | Self-Debugging | 39.05 | 58.97 | 85.86 | +19.92 |
| eICU | AutoGen | 40.69 | 53.10 | 91.72 | +12.41 |
| TREQS | Self-Debugging | 40.10 | 69.70 | 88.02 | +29.60 |

The abstract's headline improvement of 29.6% therefore corresponds to **29.60 percentage points on TREQS**, not a 29.6% relative improvement and not a gain on every dataset. The eICU result also illustrates the distinction between execution and answer quality: 91.72% completion accompanies only 53.10% success. These are descriptive benchmark comparisons; the main table supplies no confidence intervals or repeated-run uncertainty. Temperature 0 does not itself prove reproducibility.

**What the ablations support.** On MIMIC-III, SR falls from 58.97% to 33.66% without medical-information generation, 51.73% without memory, 24.55% without interactive coding, and 42.86% without the error-explanation module (Table 2, p. 22321). However, the interactive-coding ablation replaces code-based plans with CoT-style natural-language plans while retaining error feedback. It is not simply the same agent with retries disabled, and does not isolate a universal benefit of Python over SQL (Appendix F.2).

**Memory and separation of development from evaluation.** Four demonstrations describes the initial prompt budget, not a permanently fixed set of four examples. The method accumulates successful previous cases. The [public runner](https://github.com/wshi83/EhrAgent/blob/7dfcaf36c230d0b987a16aabe64b8d3024ccd8a6/ehragent/main.py) reads reference answers, checks predictions against them, and uses that check to admit examples to memory. Appendix F.2 explicitly considers the absence of ground-truth rewards:

| MIMIC-III memory policy | SR (%) | CR (%) |
| --- | --- | --- |
| Store successful cases using reference feedback | 58.97 | 85.86 |
| Store completed cases without that success filter | 53.24 | 90.05 |
| No long-term memory | 51.73 | 83.42 |

Table 8, p. 22334 (PDF p. 20), shows that storing executable cases can increase completion while reducing success. The authors report little sensitivity to shuffled question order, but this does not establish patient- or template-disjoint evaluation. Those separations are not sufficiently explicit in the inspected reporting. Treat the main memory result as a protocol using correctness feedback, rather than assuming the agent can identify correct new answers autonomously. For our static test, development examples should supply memory and test references must remain unavailable to the agent.

**Cost, latency and errors.** Appendix F.3 reports historical mean costs per query of US$0.60, US$0.17 and US$0.52 for MIMIC-III, eICU and TREQS respectively. Appendix G.3 reports 52.63 seconds per MIMIC-III query for EHRAgent versus 103.28 seconds for DIN-SQL. These are setup-specific observations, not current prices or a latency guarantee. The error analysis identifies failures involving dates, joins/logic, context length, SQL, instruction following and debugging. In particular, relative dates can be interpreted against real-world time instead of the database's reference time (Figure 6; Appendix G.2).

## Limitations

**Acknowledged by the authors** (p. 22323 and Appendices F-G): iterative execution adds LLM calls and costs; clinical use requires further work on privacy, safety and bias; adaptation to low-resource languages is constrained; model coverage is limited; and completion can conceal incorrect answers. Large databases also create execution-efficiency concerns. The paper explicitly recognises that acknowledging failure can be preferable to returning a wrong clinical answer.

**Identified during reading and interpretation for our use case:**

- **The evidence is about tabular answers.** It does not establish faithful synthesis of narrative notes, preservation of negation, reconciled allergy status, drug-interaction detection or prescribing safety. Generated schema guidance should not become an authoritative medical source.
- **Answerable-case filtering narrows the evaluation.** Removing empty reference results leaves an important gap for questions with missing evidence. Our evaluation needs explicit distinctions between no matching event, missing documentation, an ambiguous query and a failed tool call.
- **Execution feedback cannot detect every semantic error.** A wrong patient/admission join or date filter can produce valid code and a plausible result. Reference-answer scoring and evidence inspection must remain separate from runtime success.
- **Memory relies on a validation policy.** Reference-assisted admission of examples is useful in an experiment but not automatically available in a consultation. It also changes the information available across questions; a static comparison and an explicitly online-learning experiment should be reported separately.
- **A code interface needs execution controls.** The inspected [execution wrapper](https://github.com/wshi83/EhrAgent/blob/7dfcaf36c230d0b987a16aabe64b8d3024ccd8a6/ehragent/toolset_high.py) directly executes generated Python. Instructions naming allowed functions do not themselves enforce isolation or read-only access. This is an implementation consideration for any later prototype, not a reason to implement one now.
- **Transfer and reproducibility remain open.** The historical model setup, selected benchmarks and curated examples do not establish performance on Portuguese synthetic histories. Public scripts and download links do not establish a reproduced result or permit unqualified reuse of the code.

## Implications for the thesis

The following are proposed research choices, not findings established by EHRAgent. Use this paper to justify **testing access to structured operations**, while keeping the choice of agent framework and free-form code generation open.

For [CQ01-CQ03](../problem-statement.md), an initially manageable comparison would give the same synthetic histories and reference answers to three approaches: direct chronological context, narrative retrieval, and narrative retrieval plus constrained structured tools. Keep the generation model, available facts, consultation date and pharmacological sources comparable. Begin with a fixed tool catalogue, such as selecting medication intervals or retrieving dated allergy evidence. Consider arbitrary code generation only as a later comparison if the simpler interface cannot express the required tasks.

For the [synthetic-data investigation](../investigations/001-longitudinal-data.md), document the following requirements before implementing anything:

| Candidate question or failure case | Required synthetic evidence | What to check |
| --- | --- | --- |
| Which medications were documented as active at T? | Prescription/status intervals, relevant notes and recording dates | Correct interval, documented use versus prescription, no future information |
| Which allergy evidence was available at T? | Dated reports, later confirmation/refutation and source IDs | Traceable status changes and unresolved conflicts |
| Which admission contains the relevant event? | Patient IDs, admission IDs and event links | No accidental mixing of encounters or patients |
| What happened in the previous month? | Explicit consultation date and dated events | The window is calculated from T, not the machine clock |
| No record supports the requested fact | Deliberately incomplete or absent evidence | No fabricated answer; empty result distinguished from execution failure |

Every tool result should carry identifiable source rows or records and relevant dates. The final answer should cite those sources; an execution log alone is not sufficient evidence for a physician. Patient facts and separately sourced pharmacological rules should remain distinguishable, particularly for potential allergy or interaction concerns.

In the [evaluation design](../evaluation.md), record answer correctness, temporal validity, source support, tool completion, abstention, latency and cost separately. Compare numbers with typed values and units, and compare returned collections as appropriate sets or multisets; substring matching is insufficient. Freeze development memory for the main test and include patient/template separation in the protocol. Any experiment that updates memory during testing must state what feedback it receives.

The next documentary deliverable could be a small matrix mapping clinical questions to required data and operations, plus expected outputs for a few fully synthetic cases. No framework installation, real-data access or architectural commitment is required by this reading note.

## Further references

- [P16: EHRSQL: A Practical Text-to-SQL Benchmark for Electronic Health Records](https://proceedings.neurips.cc/paper_files/paper/2022/hash/643e347250cf9289e5a2a6c1ed5ee42e-Abstract-Datasets_and_Benchmarks.html): examine the original question design and treatment of unanswerable queries before adapting a structured-query benchmark.
- [P03: TIMER](P03-timer.md): combine structured-query evaluation with explicit checks of temporal coverage and information available by T.
- [P05: Enabling Large Language Models to Generate Text with Citations](https://aclanthology.org/2023.emnlp-main.398/): investigate how to assess whether final claims are supported by the cited records, separately from successful code execution.

## Earlier discovery provenance

Earlier exploratory export-membership checks remain in [Git provenance](../prisma/provenance.md). They supply no active selection count. The original discovery route and assisted reading status are not relabelled.

## Active direct-source traceability, clarified 17 October 2026

The **13 October** direct PubMed v0.2 pilot verified PMID [40018366](https://pubmed.ncbi.nlm.nih.gov/40018366/) and its DOI in corrected Q1; the [exact query and seed check](../prisma/README.md#direct-pubmed-v02-pilot-13-october-2026) preserve the execution evidence. This is retrieval verification, not a new search on 17 October, final inclusion or confirmation that the student read the article. The earlier exploratory membership remains provenance only. Continue through the active guide and record student reading separately; the source analysis and original access limits in this note are unchanged.


The [17 October complete direct run](../prisma/runs/2026-10-17/README.md) separately exported this article by PMID/DOI. This new run does not change the historical pilot date or the student reading status.
