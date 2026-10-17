# P39 ARES RAG evaluation reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P39. Saad-Falcon, J., Khattab, O., Potts, C. and Zaharia, M. (2024). *ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems*. **NAACL 2024**, 338–354. [DOI: 10.18653/v1/2024.naacl-long.20](https://doi.org/10.18653/v1/2024.naacl-long.20).
- Official sources: [ACL Anthology](https://aclanthology.org/2024.naacl-long.20/); [PDF](https://aclanthology.org/2024.naacl-long.20.pdf).
- Year/publication: 2024, peer-reviewed conference paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Method overview, experimental comparison and Limitations inspected.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how can retrieval, factual grounding and answer usefulness be evaluated as separate parts of a clinical RAG system?
- Review traceability: exploratory P39, provisional background evaluation-method candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal hit and eligibility pending.
- Query retrieval: unverified exploratory reference, no exported database hit claimed.
- Extraction/appraisal: general knowledge-intensive QA datasets (KILT, SuperGLUE, AIS), no direct medication safety or patient history benchmark.

## Problem and contribution

A single answer score cannot reveal whether failure came from retrieving the wrong passage, ignoring a good passage or answering a different question. ARES defines three dimensions: **context relevance** (retrieved material addresses the question), **answer faithfulness** (answer is grounded in that material), and **answer relevance** (answer addresses the question). It trains lightweight judges on synthetic query–passage–answer data and corrects estimates with a smaller human-labeled validation set through prediction-powered inference (PPI).

## Data and method

The method takes an in-domain passage corpus, approximately **150–300 human-labeled validation examples**, and a few example questions/answers. It generates synthetic training triples, trains separate judges, then scores RAG-system output while PPI uses human labels to adjust estimates and derive intervals. The synthetic data here are *evaluation-judge training examples*, not clinical patient records. For a thesis adaptation, the human labels would have to reflect clinical evidence standards; a general judge cannot decide whether an allergy warning is medically appropriate merely from lexical overlap.

## Evaluation

Across general QA tasks, ARES estimates and ranks system quality more accurately than several automated baselines in the authors' experiments. The PDF reports mean evaluation-accuracy gains over RAGAS of **59.3 percentage points for context relevance** and **14.4 for answer relevance** under the particular six-dataset comparison (Introduction), and the authors show that PPI improves ranking. Those figures are *evaluation accuracy*, not increases in RAG answer correctness. Appendix Table 3 shows that fewer than about **100–150** human labels often fail to distinguish systems reliably. Direct application to clinical records and safety-critical rare errors was not tested.

## Limitations

**Acknowledged by authors:** ARES still needs domain-familiar annotators and a human validation set of roughly 150–300 points, potentially more for specialized domains (Limitations). Automatic judges remain fallible under domain shift.

**Identified for this thesis:** average faithfulness can hide a single high-severity contraindication error. PPI improves estimates under its sampling assumptions but does not replace case-level clinical adjudication. The synthetic scenarios and retrieved knowledge may share the same source, creating leakage. Context relevance also differs from *context sufficiency*: a passage can be on topic yet omit the crucial time or dosage needed for a safe answer.

## Implications for the thesis

Use the three-way decomposition as a starting evaluation matrix: retrieve correct patient events and drug evidence; check that each claim is supported; check the output resolves the physician's question. Add a fourth clinical-safety dimension (correct risk and acceptable uncertainty) and stratify by allergy, DDI and historical/current medication tasks. Establish a small clinician-reviewed gold set before trusting an automated judge; report intervals and error counts, not only an average score.

## Further references

- [P37 FActScore](P37-factscore.md): atomic support within an answer.
- [P38 RAGTruth](P38-ragtruth.md): error spans despite retrieval.
- [P41 Attribute or Abstain](P41-attribute-or-abstain.md): evidence citation or refusal when unsupported.
