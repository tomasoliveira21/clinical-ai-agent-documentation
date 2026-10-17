# P11 MedCPT reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P11. Jin, Q., Kim, W., Chen, Q., Comeau, D. C., Yeganova, L., Wilbur, W. J., & Lu, Z. (2023). *MedCPT: Contrastive Pre-trained Transformers with large-scale PubMed search logs for zero-shot biomedical information retrieval*. **Bioinformatics**, 39(11), btad651. DOI: [10.1093/bioinformatics/btad651](https://doi.org/10.1093/bioinformatics/btad651).
- Official full text: [Oxford Academic](https://academic.oup.com/bioinformatics/article/39/11/btad651/7335842); [author code/model](https://github.com/ncbi/MedCPT).
- Year/publication: November 2023 peer-reviewed journal article.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main method, results and discussion checked; supplementary BEIR configuration and independent runtime not reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: when is a biomedical dense retriever and re-ranker preferable to lexical retrieval for *patient evidence* rather than literature search?
- Review traceability: exploratory P11, provisional **background retrieval method** under [protocol 0.1](../prisma/README.md#review-protocol). Literature-query/article retrieval and semantic similarity do not themselves meet the patient-record C1 task. Formal search record/run and student eligibility decision pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed query hit claimed.
- Extraction/appraisal: PubMed logs from 2020–2022; literature articles/abstracts and biomedical/clinical sentence pairs. **No patient record is used as a retrievable longitudinal corpus** in its principal IR evaluation.

## Problem and contribution

Biomedical semantic retrievers need large query–relevance training sets, which are scarce. MedCPT uses PubMed **clicked articles as weak relevance signals** to train an integrated first-stage dense retriever and second-stage cross-encoder re-ranker. The important design detail is that the re-ranker is trained on difficult candidates produced by the first-stage retriever, reducing mismatch between its training negatives and actual inference candidates (Introduction; Sections 2.1–2.4).

## Data and method

The training source is anonymized PubMed query–article clicks, **not patient data**. After filtering navigational queries, the authors report **87 million informational queries, 17 million articles and 255 million query–article pairs** for the retriever. Filtering out simple keyword-style queries leaves **7.7 million non-keyword queries, 5.2 million articles and 18.3 million pairs** for the re-ranker (Section 2.1). Clicks are behavioural proxies for relevance and may contain position or popularity bias; the paper does not supply the logs publicly due to privacy concerns (Data availability).

Both query and document encoders begin from PubMedBERT and produce vectors for approximate nearest-neighbour retrieval. The cross-encoder evaluates the shortlisted query–article pairs with more costly joint attention. The authors train with contrastive losses and hard negatives from their own retriever (Sections 2.2–2.4). The original document representation uses **article title and abstract**, which differ from short, irregular, status-heavy clinical events and notes.

## Evaluation

The main zero-shot information-retrieval comparison uses the **five biomedical subsets of BEIR** (TREC-COVID, NFCorpus, BioASQ, SciFact, SciDocs), comparing BM25, sparse/dense methods, much larger model retrievers, MedCPT alone and MedCPT with re-ranking (Table 1). The table reports a biomedical-task average score of **0.510** for the full MedCPT pipeline, **0.443** for its retriever alone, **0.454** for BM25 and **0.497** for BM25 + MiniLM. This supports the value of the re-ranker on these literature benchmarks, but the full MedCPT system is not best on every individual subset: BM25 + MiniLM scores **0.757** on TREC-COVID versus MedCPT **0.709**. Verify the exact BEIR metric definition in Appendix C before quoting the average in the dissertation as a named metric.

Article-embedding evaluation on RELISH uses **196,000 relevance annotations for 3,200 query articles**; Table 2 compares MAP/NDCG at multiple cutoffs. The MedCPT document encoder averages **93.72** across that table's reported percentage-formatted measures versus **92.52** for SciNCL. Sentence similarity uses Pearson correlation: MedCPT query encoder **0.893** on BIOSSES and **0.765** on the clinical MedSTS set; the latter is narrowly below BioSentVec's **0.767** (Table 3). These are representation measures, **not evidence retrieval from a multi-visit EHR**.

## Limitations

**Acknowledged by authors:** dense matching is less controllable/explainable than BM25 and can retrieve a wrong but similar gene name (MAP3K3 versus MAP3K7); the authors suggest hybrid sparse–dense retrieval (Discussion). PubMed search logs cannot be released publicly (Data availability).

**Identified for this thesis:** clicks do not equal independently adjudicated clinical relevance; the training corpus is largely English biomedical literature, not European Portuguese patient notes. The BEIR and sentence-similarity evaluations do not assess medication status, negation, patient identity, visit time, allergies, numerical units or claim provenance. The gains of adding a cross-encoder must be compared at an equal latency/cost budget in the eventual prototype. Published model availability enables a pilot but does not guarantee local performance.

## Implications for the thesis

If a retrieval pilot is built, compare **BM25, MedCPT first-stage retrieval, and MedCPT + re-ranking** on the same fully synthetic cases. Include near-duplicate drug names/codes, negated allergy statements, ceased versus active prescriptions and relevant facts in old/middle/recent notes. Use gold event IDs and evidence recall@k alongside false-positive retrieval and latency. Keep a separate literature/guideline index from the patient-history index; success on the former is no justification for replacing a structured medication query with embeddings.

## Further references

- [P09 RAG](P09-rag.md): retrieval quality and generation are separate failure points.
- [P08 EHR-RAG](P08-ehr-rag.md): time-aware retrieval from structured histories, but prediction-only.
- [P15 DrugEHRQA](P15-drugehrqa.md): medication questions over both structured and free-text EHR content.
