# P12 Medical Graph RAG reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P12. Wu, J., Zhu, J., Qi, Y., Chen, J., Xu, M., Menolascina, F., Jin, Y., & Grau, V. (2025). *Medical Graph RAG: Evidence-based Medical Large Language Model via Graph Retrieval-Augmented Generation*. **ACL 2025**, 28443–28467. DOI: [10.18653/v1/2025.acl-long.1381](https://doi.org/10.18653/v1/2025.acl-long.1381).
- Official sources: [ACL Anthology record](https://aclanthology.org/2025.acl-long.1381/); [ACL final PDF](https://aclanthology.org/2025.acl-long.1381.pdf). The earlier [arXiv v2](https://arxiv.org/abs/2408.04187) has a different title/authorship and is not the cited final version.
- Year/publication: July 2025 peer-reviewed ACL long paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Final ACL PDF method, experiments, results, ablations and limitations reviewed; graph construction/evaluation not reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: can linking patient documents to literature and terminology provide auditable answers, and is its complexity justified for this project's physician assistant?
- Review traceability: exploratory P12; **provisional background method pending student protocol decision**. The system indexes MIMIC-IV EHR data, but its reported test questions are general medical MCQ, public-health fact checks and long-form clinical scenarios, not a benchmark of extracting facts from a named patient's dated longitudinal history. Under [protocol 0.1](../prisma/README.md#review-protocol) C1, do not classify it as a demonstrated core patient-history QA study without further evidence. Formal source/run, record/report ID and eligibility decision remain pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed search hit claimed.
- Extraction/appraisal: real de-identified MIMIC-IV in the retrieval corpus; medical papers/textbooks and UMLS terminology as separate graph tiers; **not a synthetic patient dataset**.

## Problem and contribution

The authors extend graph-based retrieval with **Triple Graph Construction** and **U-Retrieval**. A user-document entity is linked to an external scholarly/textbook source and a vocabulary definition, aiming to provide both context and traceability. Their retrieval walks from broad graph summaries down to detailed entities, then refines the answer bottom-up using higher-level summaries (Sections 2.1–2.3). This is more than a simple vector store: graph creation depends on LLM extraction, summarisation, clustering and similarity thresholds.

The intended input could be private medical documents. The actual evaluated use should be read from the test data, not inferred from that intention.

## Data and method

The paper says **MIMIC-IV** serves as the user/RAG data. A separate repository tier includes **MedC-K's 4.8 million biomedical papers and 30,000 textbooks**, evidence publications from FakeHealth/PubHealth, and **UMLS** terminology (Section 3.1, final PDF pp. 4–5). The ACL version does not, in the inspected main text, describe a per-patient longitudinal split or a set of questions whose gold answers are traced to a particular MIMIC-IV event. Data access/licensing for the repository and MIMIC-IV would need independent checking before prototype reuse.

Document chunks are built using paragraph boundaries plus an LLM topic decision. An LLM extracts entities and relations; similarity links entities across user-document, reference-source and definition tiers. Tags such as Patient History and Medication summarize graph chunks; a hierarchy provides the top-down path. The final answer is refined over roughly **four to five** retrieval levels (Sections 2–3). The experimental graph-builder is Llama3-70B and embeddings are text-embedding-3-large; the six response-model settings include Llama2/3, Gemini-pro and GPT-4 (Section 3.2). These are evaluated configurations, not a required thesis architecture.

## Evaluation

The test sources are **nine MultiMedQA-derived multiple-choice datasets**, **FakeHealth and PubHealth fact verification**, and **50 DiverseHealth long-form questions** assembled by the authors (Section 3.1). The main metric in Table 1 (final PDF p. 7) is **multiple-choice accuracy**, comparing no retrieval, conventional RAG, GraphRAG and MedGraphRAG under the described corpus/settings. For GPT-4, MedQA accuracy is **78.2% without retrieval**, **88.1% with standard RAG**, **88.9% with GraphRAG** and **91.3% with MedGraphRAG**. This supports better choice selection on that benchmark but cannot establish correctly grounded patient-specific explanations.

Table 3 (p. 7) isolates components from the GraphRAG baseline on three datasets: MedQA **88.9 → 91.1 → 91.3%**, PubMedQA **77.9 → 81.8 → 83.3%**, MedMCQA **77.2 → 80.9 → 81.5%** for GraphRAG, +triple graph, +U-Retrieval respectively. The larger incremental gain here comes from triple graph construction. The long-form human evaluation uses **seven clinicians and five laypersons**, rating pertinence, correctness, citation precision/recall and understandability on MultiMedQA/DiverseHealth samples (Section 3.3; Table 2). The table does not give a clearly recoverable number of rated answers in the inspected main text, so its high ratings should not be interpreted as a population-level clinical validation.

The dedicated limitation section reports **substantial graph-building cost** and around **70 seconds per question** for response processing in its tested setup (Section 6, final PDF p. 9). Retrieval depth also has a quality/latency tradeoff: more layers eventually add noise and lower MedQA accuracy (Section 3.5).

## Limitations

**Acknowledged by authors:** costly construction/updates, response latency, limited hyperparameter and alternative-data comparisons; validation with real-world clinical data and real-time updates are future work (Sections 5–6). The paper does not establish real clinical deployment.

**Identified for this thesis:** MIMIC-IV use as retrieval material is **not the same as evaluating patient-history QA**. Multiple-choice medical knowledge accuracy and general fact verification do not test medication status, negation, patient identity, temporal cutoffs or citation of the decisive encounter. Similarity-linked 'source' edges and LLM-extracted relations can be wrong; displaying a source is not proof that a specific claim is entailed. The system is materially more complex and slower than a modest synthetic-data pilot, so compare against BM25, structured queries and simple RAG at equal source/evaluation budgets. Real MIMIC-IV cannot be adopted as this project's fully synthetic prototype corpus.

## Implications for the thesis

Separate **patient evidence**, **medical literature/guidelines** and **terminology definitions** as distinct provenance classes. A synthetic patient medication claim must cite its patient event, while a general contraindication may cite external knowledge; connecting them is a hypothesis to test, not a reason to merge them into one undifferentiated graph. Start with an evidence-ID baseline and only add graph links if they improve retrieval of multi-hop facts, citation support or explanation quality enough to justify construction cost and latency. Keep P12 in methodological background unless an explicit full-text task shows patient-specific longitudinal answers and the protocol is amended/confirmed accordingly.

## Further references

- [P15 DrugEHRQA](P15-drugehrqa.md): direct patient medication questions across notes and structured data.
- [P05 ALCE](P05-alce.md): test source-to-claim support rather than merely showing citations.
- [P08 EHR-RAG](P08-ehr-rag.md): time-sensitive retrieval from long EHR histories, with a different prediction task.
