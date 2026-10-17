# P09 RAG reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P09. Lewis, P., Perez, E., Piktus, A., et al. (2020). *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. Advances in Neural Information Processing Systems 33.
- Official URL: [NeurIPS proceedings](https://proceedings.neurips.cc/paper/2020/hash/6b493230-Abstract.html); [paper PDF](https://proceedings.neurips.cc/paper_files/paper/2020/file/6b493230205f780e1bc26945df7481e5-Paper.pdf). DOI: not reported on the proceedings page checked.
- Year and publication: NeurIPS 2020 conference paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main method, experiments, results and ablations reviewed; not reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: what does the original RAG method actually establish about retrieving evidence for generation, and which claims need separate clinical validation?
- Review traceability: exploratory P09, provisional **background method** under [protocol 0.1](../prisma/README.md#review-protocol) because all evaluated tasks use general-domain information, not patient records. Formal search/run match, record/report IDs and student eligibility decision pending. A reading note is not PRISMA inclusion.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed query hit claimed.
- Extraction/appraisal: general-domain Wikipedia retrieval, QA, generation and fact verification; no clinical dataset, synthetic patient or physician assessment.

## Problem and contribution

The authors combine a model's parametric knowledge with an external text index. Their contribution is a trainable retrieval-augmented *sequence-to-sequence* model that learns from input/output pairs without direct labels for which passage should be retrieved (Sections 1–2). **RAG-Sequence** marginalizes over a passage used for a whole output; **RAG-Token** can weight different passages per generated token. These are particular probabilistic formulations, not a generic guarantee that every generated assertion is grounded.

## Data and method

The index comprises about **21 million non-overlapping 100-word passages** from a December 2018 Wikipedia dump, encoded with Dense Passage Retrieval (DPR) and searched using FAISS. A BART-large generator receives the query concatenated with retrieved text. Training updates the query encoder and generator but keeps the passage encoder/index fixed (Sections 2.2–3). Experiments use Natural Questions, TriviaQA, WebQuestions and CuratedTrec for open-domain QA, MS-MARCO for abstractive QA, SearchQA-derived Jeopardy question generation and FEVER for fact verification (Section 3). None is a patient-record benchmark.

The distinction between *external memory can be inspected or swapped* and *an answer is demonstrably supported* matters for the thesis: the former is a property of the architecture; the latter needs source-level evaluation. The paper's hot-swap experiment replaces a 2016 Wikipedia index with a 2018 one to test changing world-leader facts (Section 4.5), not medical knowledge freshness or patient-history chronology.

## Evaluation

Exact match assesses open-domain QA. Table 1 (PDF p. 5) reports **44.5%** for RAG-Sequence on Natural Questions versus **41.5%** for its listed DPR baseline; on WebQuestions, **45.2%** for RAG-Sequence and **45.5%** for RAG-Token versus **41.1%** DPR. These are test-set results in the paper's 2020 comparison, not current benchmark rankings. On TriviaQA, the standard and Wiki test splits are separate and must not be mixed.

Table 2 (PDF p. 5) uses BLEU/ROUGE for generation and label accuracy for FEVER. In a human comparison of **452 Jeopardy generation pairs**, evaluators judged RAG-Token more factual than BART in **42.7%** and BART more factual in **7.1%**; another **11.7%** had both good and **20.8%** no majority (Table 4, PDF p. 7). This is comparative general-domain output judgement, not an absolute clinical factuality rate. Table 6 is a *development-set* ablation: learned retrieval usually improves scores over a frozen retriever, but **BM25 does best on FEVER**, which the authors link to entity-heavy claims. Thus sparse retrieval remains a relevant baseline, not automatically inferior to dense retrieval.

The 82-world-leader index swap yields **70%** accuracy for the 2016 index against 2016 answers and **68%** for the 2018 index against 2018 answers; mismatched index/answer years give **12%** and **4%** respectively (Section 4.5, PDF p. 7). The experiment illustrates sensitivity to index version, but does not establish safe evidence updates in clinical use.

## Limitations

**Authors' delimitations:** the knowledge source is a fixed Wikipedia snapshot, some MS-MARCO questions are not answerable from Wikipedia, and longer RAG-Sequence decoding can require additional forward passes (Sections 2.5 and 3.2). They note the DPR initialization has prior QA retrieval supervision, even though the later RAG training has no direct passage labels (Section 4.1). The inspected paper has no stand-alone clinical limitations discussion.

**Identified for this thesis:** exact match and general factuality preferences do not measure whether a physician-facing answer cites the *correct patient event*, respects its timestamp, handles negation, or abstains on missing data. Wikipedia passages differ from longitudinal synthetic EHRs in source structure and error modes. A retrieved passage may still be irrelevant or contradicted, while a generated answer may contain uncited model knowledge. The paper does not compare privacy, audit trails, clinician workflow, cost or medication safety.

## Implications for the thesis

Use P09 to define a **retrieval + generation** baseline and to motivate an inspectable evidence store. Preserve source IDs and index versions in any prototype answer. Compare sparse BM25, dense retrieval and an equal-context no-retrieval approach on synthetic patient histories; measure evidence recall and claim support separately from answer quality. Treat RAG-Sequence/Token results as design history, not an instruction to fine-tune those exact models. Temporal validity, allergy/medication reconciliation and abstention must be evaluated by thesis-specific cases.

## Further references

- [P11 MedCPT](P11-medcpt.md): investigate whether domain-specific literature retrieval transfers to patient notes.
- [P13 Self-RAG](P13-self-rag.md): examine adaptive retrieval and explicit critique mechanisms.
- [P05 ALCE](P05-alce.md): distinguish citations and answer support from having retrieved documents.
