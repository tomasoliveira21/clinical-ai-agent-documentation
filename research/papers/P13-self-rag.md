# P13 Self-RAG reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P13. Asai, A., Wu, Z., Wang, Y., Sil, A., & Hajishirzi, H. (2024). *Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection*. **ICLR 2024**.
- Official sources: [ICLR proceedings](https://proceedings.iclr.cc/paper_files/paper/2024/hash/25f7be9694d7b32d5cc670927b8091e1-Abstract-Conference.html); [conference PDF](https://proceedings.iclr.cc/paper_files/paper/2024/file/25f7be9694d7b32d5cc670927b8091e1-Paper-Conference.pdf). DOI: not shown on the checked ICLR proceedings page.
- Year/publication: peer-reviewed ICLR 2024 conference paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Training/inference, main comparisons, ablations and ethical concerns reviewed; not reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: should an assistant retrieve evidence only when needed, and can automatic self-assessment substitute for independent source-support checks?
- Review traceability: exploratory P13, provisional **background method** under [protocol 0.1](../prisma/README.md#review-protocol); no clinical-record task in original evaluation. Formal search/run and student eligibility decision pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed match claimed.
- Extraction/appraisal: general-domain tasks; retrieved web/Wikipedia-like passages. PubHealth is a *public-health claim* benchmark, not an EHR or patient-history dataset.

## Problem and contribution

Fixed-k RAG retrieves passages even when retrieval is unnecessary, and a model can still ignore or contradict relevant passages. Self-RAG trains a language model to generate special **reflection tokens** for whether to retrieve, whether a passage is relevant, whether a response segment is supported and how useful the response is (Sections 1 and 3; Table 1). It can retrieve for successive answer segments rather than only once.

This is a **trained model and decoding procedure**, not a prompt that merely asks an existing assistant to check itself. A separate critic is trained from GPT-4-generated labels, then used to annotate generator-training examples; the final generator learns to emit these tokens and does not need the critic at inference (Sections 3.1–3.2).

## Data and method

The paper uses roughly **150,000 instruction–output training pairs** from diverse instruction and knowledge tasks, with Llama2 **7B and 13B** generators and a Llama2-7B-based critic. It normally retrieves up to ten passages with Contriever-MS MARCO; for ASQA, the same author-provided five GTR-XXL passages are used across compared systems (Section 4.3; Appendix A.3). There are no synthetic patient trajectories, clinical notes or structured EHR tables.

At inference, the generator may skip retrieval or request it, score passage relevance and generated segment support, and rank candidate segments with a weighted combination of critique-token probabilities. These probabilities are a model's **predictions** about support, not human adjudication. The appendix notes that the full algorithm needs token probabilities, not always available through black-box model APIs (Appendix A.2).

## Evaluation

Six tasks include PopQA and TriviaQA open-domain QA, PubHealth fact classification, ARC reasoning, biography generation and **ASQA** long-form QA. Metrics differ by task: answer accuracy, FactScore, correctness/fluency and ALCE citation precision/recall (Section 4; Table 2, PDF p. 8). Self-RAG 13B reports **55.8%** PopQA accuracy, **74.5%** PubHealth accuracy and ASQA citation **precision 70.3 / recall 71.3**. The 7B model reports **54.9%, 72.4%, 66.9 / 67.8**, respectively. The listed retrieval-augmented ChatGPT baseline has **50.8%** PopQA, **54.7%** PubHealth and ASQA citation **65.1 / 76.6**: Self-RAG improves precision in that comparison but **does not beat its citation recall**. These are historical, task-specific results, not clinical performance forecasts.

The ablation uses **50,000 training examples**, unlike the main 150,000-example models, and samples **150 ASQA instances** (Section 5.2; Figure 3a). Removing the critic or support score reduces selected outcomes. Increasing the support weight improves citation precision but can lower fluency/MAUVE (Figure 3b), exposing a measurable trade-off. The authors also show that reducing retrieval frequency hurts PopQA more than PubHealth (Figure 3c): a blanket rule to retrieve less is not justified for every task.

## Limitations

**Acknowledged by authors:** outputs can remain unsupported despite better citation scores (Ethical Concerns, PDF p. 10). The appendix notes dependence on token probabilities for the full inference procedure, which may not be exposed by proprietary model APIs.

**Identified for this thesis:** the training labels for reflection are bootstrapped from another model, so self-rated support can inherit label errors. PubHealth and ASQA do not test whether a current medication was stopped, whether an allergy was negated, or whether a dated encounter belongs to the queried patient. No clinician assessed generated advice. The cost and complexity of special-token training are substantial relative to a first synthetic-data prototype. An 'irrelevant' or 'supported' token is not an auditable ground truth label; independent claim-to-event evaluation remains necessary.

## Implications for the thesis

Transfer the **decision questions**—is retrieval needed, is the retrieved event relevant, is each claim supported—into an explicit evaluation rubric. For the synthetic physician assistant, patient-specific facts should normally require retrieval even if the model feels confident; no-retrieval answers should be limited to clearly non-patient-specific tasks. Compare a simple evidence-checking pipeline against adaptive retrieval on cases with missing, contradicted and temporally outdated evidence. Do not claim to implement Self-RAG unless its special-token training/decoding is actually reproduced.

## Further references

- [P09 RAG](P09-rag.md): fixed retrieval/generation baseline.
- [P05 ALCE](P05-alce.md): source-support and citation evaluation used by Self-RAG's ASQA task.
- [P14 ReAct](P14-react.md): general tool-use loop that may retrieve repeatedly without this training objective.
