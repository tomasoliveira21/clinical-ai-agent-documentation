# S02 — RAGAs evaluation framework

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** S02. Es, S., James, J., Espinosa Anke, L., and Schockaert, S. (2024). *RAGAs: Automated Evaluation of Retrieval Augmented Generation*. EACL System Demonstrations, pp. 150–158.
- **DOI or official URL:** [ACL Anthology / DOI 10.18653/v1/2024.eacl-demo.16](https://aclanthology.org/2024.eacl-demo.16/); [official PDF](https://aclanthology.org/2024.eacl-demo.16.pdf).
- **Year and publication:** 2024 peer-reviewed conference system demonstration.
- **Historical source-check status:** AI-assisted first-pass reading of the full official PDF on 1 October 2026; implementation and current-library metrics not reproduced. Student review pending. Zotero link: pending.
- **Thesis question:** How should retrieval quality, answer support and answer relevance be separated when evaluating a clinical-history RAG agent?
- **Review traceability:** Supplementary exploratory seed under draft protocol v0.1; formal source/run, record/report/study IDs and eligibility decision pending. Provisional **background/evaluation-method candidate**.
- **Query retrieval:** No verified bibliographic-export hit; earlier exploratory reference.
- **Extraction/appraisal:** Original metric definitions, validation set, baselines and limitations below. Contemporary library behaviour must be checked separately from this 2024 paper.

## Problem and contribution

The authors propose reference-free metrics for a RAG pipeline whose generated answers may lack human-written reference answers. They explicitly separate **faithfulness** of answer claims to retrieved context, **answer relevance** to the question, and **context relevance** of retrieved passages (§§1, 3). Their system paper contributes metric definitions, a Python implementation and WikiEval human preferences. It does not evaluate a clinical agent.

## Data and method

The original implementation uses `gpt-3.5-turbo-16k` for LLM prompts and `text-embedding-ada-002` for question similarity (§3). Faithfulness decomposes an answer into statements, asks whether each follows from the supplied context, and computes supported statements divided by total statements (§3, PDF p. 152). Answer relevance generates plausible questions from the answer and averages embedding similarity to the original question; it **does not assess factual truth** (§3, pp. 152–153). Context relevance asks the model to extract sentences needed to answer, then divides their number by all retrieved context sentences; this is a focus/conciseness measure, **not retrieval recall** (§3, p. 153).

For validation the authors construct **WikiEval from 50 Wikipedia pages** about recent events, with paired candidate answers/contexts and human preferences (§4). The unit of evaluation is a pairwise preference decision, not a patient encounter, individual clinical claim, drug interaction or safety event. The paper's code example uses a reference-free metric set, but current RAGAS library names and implementations may differ; pin version and document metric settings if used later.

## Evaluation

On WikiEval pairwise comparisons, Table 4 reports agreement with human preferences for RAGAS of **0.95 faithfulness**, **0.78 answer relevance** and **0.70 context relevance**. The GPT Score baseline reports **0.72/0.52/0.63** and GPT Ranking **0.54/0.40/0.52**, respectively (PDF p. 155, Table 4). These are accuracies for selecting the human-preferred member of pairs in this **general-domain constructed set**, not absolute clinical answer accuracy or hallucination rates. The authors find context relevance hardest, particularly for longer contexts (§5). They also compare repeated LLM scoring and report more consistent outputs when JSON formatting is used (§5.1); this does not eliminate model/version variability.

No evaluation in the paper measures patient-time cutoffs, missing drug records, allergy status, clinical harm, Portuguese evidence or clinician agreement on the proposed thesis tasks. Those dimensions require independent reference answers and targeted review if the framework is used for the thesis.

## Limitations

**Acknowledged by the authors (§8):** The framework depends heavily on the judging LLM; known judge limitations affect the scores. The reproducibility subsection notes API changes and inherent randomness (§5.1).

**Identified for this thesis:** A retrieved passage can be internally coherent yet clinically wrong or out of date; faithfulness to it is not clinical correctness. The context-relevance ratio may reward short evidence while missing necessary complementary evidence, so pair it with recall against a known evidence set. Answer relevance can remain high for an incorrect, unsafe answer. WikiEval uses Wikipedia, not Portuguese longitudinal records. A common metric label in a future software version should not be assumed identical to the original 2024 formula.

## Implications for the thesis

Use the **three-way separation as an evaluation checklist**, not as sufficient safety validation: (1) gold evidence retrieval and recall, (2) each generated clinical claim supported by the right patient/time and source, (3) the question answered correctly, including negative and abstention cases. Add explicit medication/allergy state and clinician-judged safety outcomes. A small human-labelled subset can calibrate any automated judge on European Portuguese synthetic cases. Compare [P05 ALCE](P05-alce.md), [P39 ARES](P39-ares.md) and [P37 FActScore](P37-factscore.md) for complementary citation and claim-level procedures.

## Further references

1. [P39 ARES](P39-ares.md): automated RAG evaluation with human-calibration methods.
2. [P05 ALCE](P05-alce.md): citation precision/recall separated from answer quality.
3. [P37 FActScore](P37-factscore.md): atomic factual claims and support checks.
