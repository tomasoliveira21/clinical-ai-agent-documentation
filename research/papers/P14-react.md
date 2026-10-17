# P14 ReAct reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P14. Yao, S., Zhao, J., Yu, D., Du, N., Shafran, I., Narasimhan, K., & Cao, Y. (2023). *ReAct: Synergizing Reasoning and Acting in Language Models*. **ICLR 2023**.
- Official sources: [ICLR camera-ready arXiv v3](https://arxiv.org/abs/2210.03629); [full text HTML](https://arxiv.org/html/2210.03629v3). DOI `10.48550/arXiv.2210.03629` identifies the arXiv record, not a separate journal DOI.
- Year/publication: ICLR 2023 conference paper; the camera-ready preprint was revised March 2023.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Method, QA/fact-verification evaluation and failure analysis reviewed; interactive-game results only partly checked.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: when might alternating retrieval/tool actions and evidence assessment help a physician assistant, and what failure modes must be controlled?
- Review traceability: exploratory P14, provisional **background agent method** under [protocol 0.1](../prisma/README.md#review-protocol). Original experiments are general-domain Wikipedia QA/fact checking and simulated game/web shopping, not patient records. Formal search/run and student eligibility decision pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed hit claimed.
- Extraction/appraisal: no real or synthetic EHR corpus, clinician evaluation, medication task or clinical safety outcome.

## Problem and contribution

ReAct alternates **thoughts, actions and observations** in an LLM trajectory. Thoughts plan or revise search; actions query an external source or environment; observations provide new information. The proposal is a few-shot prompting pattern in its main experiments, not an EHR-specific agent or a guarantee that generated reasoning is faithful (Sections 1–2).

## Data and method

The knowledge tasks are **HotpotQA** multi-hop question answering and **FEVER** fact verification. The restricted Wikipedia tool has `search[entity]`, `lookup[string]` and `finish[answer]` actions (Section 3.1). HotpotQA and FEVER prompts contain six and three manually composed trajectories respectively (Section 3.2); the main prompting experiment uses PaLM-540B. ALFWorld and WebShop test interaction with simulated environments. The authors also explore fine-tuning smaller PaLM models with **3,000** successful generated trajectories, separately from the few-shot prompt results (Section 3.2).

For the thesis, the useful abstraction is a *read-only* information-gathering loop over a patient-record tool and, possibly, a separately sourced clinical-knowledge tool. The paper's unrestricted free-form 'thoughts' are not themselves citations or validated clinical reasoning.

## Evaluation

Table 1 (Section 3.3) gives **HotpotQA exact match** and **FEVER label accuracy** for PaLM-540B prompting. ReAct alone scores **27.4% / 60.9%**; acting-only **25.7% / 58.9%**; chain-of-thought with self-consistency **33.4% / 60.4%**. ReAct therefore improves over acting-only on both, but is **below** CoT-SC on HotpotQA. Hybrid fallback variants reach **35.1%** HotpotQA (ReAct→CoT-SC) and **64.6%** FEVER (CoT-SC→ReAct). The same table lists much higher task-specific supervised systems (**67.5% / 89.5%**), so ReAct's prompt results are not a universal state of the art.

The authors manually categorized **200 sampled HotpotQA trajectories** (50 correct and 50 incorrect per method) in Table 2. Among ReAct failures, **47%** were reasoning errors and **23%** search-result errors; the table reports no hallucination category for those failures, unlike CoT's 56%. These are **within selected failures**, not overall error rates, and support the need to validate searches and handle loops. The paper reports **34- and 10-percentage-point** success gains over selected imitation/reinforcement-learning methods on ALFWorld and WebShop respectively (Abstract/Section 4); these environment benchmarks do not transfer directly to clinical support.

## Limitations

**Acknowledged by authors:** the constrained thought/action format can cause repetitive loops or weak recovery from unhelpful search results; ReAct alone may reason less flexibly than CoT on HotpotQA (Section 3.3). The Wikipedia action space is intentionally weaker than modern retrievers, and the main results are few-shot/model-specific (Sections 3.1–3.2).

**Identified for this thesis:** a visible thought trace can look persuasive while being clinically or temporally wrong. The method does not define patient identity checks, consultation-time cutoffs, negation/status handling, source reliability or safe abstention. Allowing an autonomous agent to browse/write broadly is unnecessary for the initial synthetic-data prototype; the original paper offers no evidence about medication alerts or clinician assistance. A failed or empty search must not be converted into a negative clinical assertion.

## Implications for the thesis

If a multi-step agent is explored, restrict it to **read-only, typed tools**: fetch a patient's dated events, run deterministic structured medication queries, and retrieve external knowledge separately. Log tool name, parameters, result IDs and timestamps, and limit steps to avoid loops. Compare this workflow against a single retrieval pass and structured-query baseline on the same synthetic questions. Evaluate answer correctness, retrieved evidence, temporal validity, unanswerable handling, latency and number of tool calls. Treat the agent trace as an audit aid, not proof of medical correctness.

## Further references

- [P13 Self-RAG](P13-self-rag.md): trained adaptive retrieval and critique, distinct from ReAct prompting.
- [P16 EHRSQL](P16-ehrsql.md): patient-record structured question answering and unanswerable cases.
- [P15 DrugEHRQA](P15-drugehrqa.md): patient medication questions spanning structured and narrative sources.
