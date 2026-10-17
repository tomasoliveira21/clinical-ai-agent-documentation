# P37 FActScore reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P37. Min, S., Krishna, K., Lyu, X., et al. (2023). *FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation*. **EMNLP 2023**, 12076–12100. [DOI: 10.18653/v1/2023.emnlp-main.741](https://doi.org/10.18653/v1/2023.emnlp-main.741).
- Official sources: [ACL Anthology](https://aclanthology.org/2023.emnlp-main.741/); [PDF](https://aclanthology.org/2023.emnlp-main.741.pdf).
- Year/publication: 2023, peer-reviewed conference paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Definition, evaluation summary and Limitations inspected.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how should a longitudinal clinical summary be checked when some sentences are supported and others are invented?
- Review traceability: exploratory P37, provisional background evaluation-method candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal hit and eligibility pending.
- Query retrieval: unverified exploratory reference, no Scopus export match claimed.
- Extraction/appraisal: general-domain **people biographies** and Wikipedia evidence, not clinical documents. Open evaluation method, but clinical adaptation remains unvalidated.

## Problem and contribution

A binary “correct summary” label hides mixed quality. FActScore decomposes a generated text into atomic factual claims, checks each against a knowledge source and reports the fraction supported. It also introduces a retrieval-plus-model estimator to reduce human annotation cost. For a clinical summary, this suggests checking each assertion about diagnosis, medication, allergy, date and outcome separately.

## Data and method

Human annotators split generated biographies into small claims and judge support using Wikipedia. The paper defines FActScore as the mean fraction of supported atomic facts per answered prompt; it conditions on responses, so abstention is tracked separately. The automatic pipeline first decomposes, retrieves relevant evidence, then asks an LLM to assess support. The corpus and prompts center on biographical facts with good reference coverage, unlike clinical histories where missing evidence, changing status and ambiguous note authorship are common.

## Evaluation

The official abstract reports **58%** human FActScore for ChatGPT biographies, indicating many unsupported individual statements despite coherent prose. Its automatic estimator has **<2 percentage-point aggregate score error** in the tested setup and is used on **6,500 generations from 13 models**. This does not mean fewer than 2% of *individual* clinical claims are misclassified; aggregate agreement can mask consequential claim-level errors. The paper also shows output length and abstention differ across models, so a system could game factual precision by saying little. Clinical completeness must therefore be evaluated alongside factual precision.

## Limitations

**Acknowledged by authors:** experiments focus on biographies and Wikipedia; factual precision alone excludes fluency, relevance, coherence and other quality dimensions (Limitations/Conclusion).

**Identified for this thesis:** clinical support is temporally scoped. “Patient takes amoxicillin” may be supported by a 2020 note but false as a current-state assertion in 2026. A source can be contradictory or incorrect; citation alone is not truth. Some hallucinations concern relationships rather than entities (drug active *during* event). A claim-level judge must be validated on synthetic gold facts and reviewed by a clinician for safety-weighted mistakes.

## Implications for the thesis

Build a synthetic event ledger as the ground truth and decompose each generated answer into testable claims with subject, predicate, value, time and source. Score factual precision, omission/recall and temporal correctness separately, with higher attention to allergy and medication-safety errors. Compare human and automated judgments on a small adjudicated subset before using any judge at scale. Report abstentions and answer length so an uninformative response does not appear optimal.

## Further references

- [P38 RAGTruth](P38-ragtruth.md): grounded-generation hallucination categories.
- [P39 ARES](P39-ares.md): retrieval and answer component evaluation.
- [P41 Attribute or Abstain](P41-attribute-or-abstain.md): evidence citation and abstention.
