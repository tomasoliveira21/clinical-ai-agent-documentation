# P41 Attribute or Abstain reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P41. Buchmann, J., Liu, X. and Gurevych, I. (2024). *Attribute or Abstain: Large Language Models as Long Document Assistants*. **EMNLP 2024**, 8113–8140. [DOI: 10.18653/v1/2024.emnlp-main.463](https://doi.org/10.18653/v1/2024.emnlp-main.463).
- Official sources: [ACL Anthology](https://aclanthology.org/2024.emnlp-main.463/); [PDF](https://aclanthology.org/2024.emnlp-main.463.pdf).
- Year/publication: 2024, peer-reviewed conference paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Method framing, evaluation definitions, Conclusion and Limitations inspected.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: should a long-chart assistant provide evidence for each answer, and when should it decline to answer?
- Review traceability: exploratory P41, provisional background attribution/abstention candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal hit and eligibility pending.
- Query retrieval: unverified exploratory reference, no thesis query run claimed.
- Extraction/appraisal: LAB benchmark of **six general-domain long-document tasks** and **five LLMs**; no clinical record or physician safety validation.

## Problem and contribution

An answer with a plausible citation can still be wrong, while a correct answer may fail to identify all required evidence. The paper compares response generation with inline citation, retrieval before answering and post-hoc evidence extraction. It evaluates **response quality** and **evidence quality** separately, plus abstention on unanswerable questions. This is directly useful to define what a clinician-facing explanation must expose.

## Data and method

LAB contains long documents with gold answers and evidence segments. The authors test five models with different attribution pipelines on six tasks. Their “citation” pipeline generates answer and supporting evidence together; other pipelines retrieve evidence before or after answer generation. For QA, they measure unanswerable-instance F1 so a model cannot maximize attribution merely by abstaining often. The benchmark includes simple and complex responses; complex answers may require several distinct supporting spans.

## Evaluation

The official abstract and Conclusion report that joint citation works best for larger or fine-tuned models, while separate retrieval can help smaller prompted models. Contrary to a simplistic extension of P40, they **do not observe a universal Lost-in-the-Middle effect for attribution**, though some response-quality effects depend on position. Evidence quality predicts response quality on simpler answers but **not consistently on complex answers**; the authors observe correct answers that fail to cite every necessary segment. Thus “has citations” and “citations look relevant” are insufficient as sole clinical correctness metrics.

## Limitations

**Acknowledged by authors:** evidence-quality automatic evaluators struggle with edge cases; benchmark tasks and documents cannot cover all variations; the study did not explore every LLM retrieval strategy due to cost (Limitations).

**Identified for this thesis:** the acronym “abstain” covers several distinct clinical actions: unknown because the chart is silent, uncertain because sources conflict, unable because the retrieved context is incomplete, or outside the agent's role. Different messages may be needed for physicians. A citation to a historical allergy label can be perfectly attributable yet clinically misleading after a later negative challenge. Complex DDI conclusions may need both drug-exposure events and external pharmacological evidence, not a single passage.

## Implications for the thesis

Require answers to carry claim-level source references, event dates and a structured uncertainty reason. Score answer correctness, source support, citation coverage and appropriate abstention separately. Include answerable, unanswerable and conflicting-evidence synthetic cases. For a multi-step alert, verify that every premise has evidence: normalized drug identity, overlapping exposure, relevant risk statement and any modifying condition. Do not assume that an automatic citation-quality score substitutes for clinical adjudication.

## Further references

- [P40 Lost in the Middle](P40-lost-in-the-middle.md): position effects for answer accuracy.
- [P37 FActScore](P37-factscore.md): support at atomic-claim level.
- [P39 ARES](P39-ares.md): complementary component evaluation.
