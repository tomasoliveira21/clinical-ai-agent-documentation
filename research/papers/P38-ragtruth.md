# P38 RAGTruth reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P38. Niu, C., Wu, Y., Zhu, J., et al. (2024). *RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models*. **ACL 2024 Long Papers**, 10862–10878. [DOI: 10.18653/v1/2024.acl-long.585](https://doi.org/10.18653/v1/2024.acl-long.585).
- Official sources: [ACL Anthology](https://aclanthology.org/2024.acl-long.585/); [PDF](https://aclanthology.org/2024.acl-long.585.pdf).
- Year/publication: 2024, peer-reviewed conference paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Dataset/task description, Table 5, taxonomy, limitations inspected.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: what unsupported claims remain when generation is supplied with retrieved evidence, and how can they be labeled?
- Review traceability: exploratory P38, provisional background RAG-evaluation candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal run hit and eligibility pending.
- Query retrieval: unverified exploratory reference; no Scopus hit claimed.
- Extraction/appraisal: almost **18,000** generated responses across general-domain QA, data-to-text and news summarization; human case/span-level labels. No clinical records or pharmacology ground truth.

## Problem and contribution

Retrieval does not ensure that a model uses retrieved information correctly. RAGTruth supplies a manually annotated corpus of hallucination spans and a taxonomy distinguishing **direct conflict, subtle conflict, obvious unsupported addition and subtle unsupported addition**. That is a useful vocabulary for clinical summaries: a wrong medication dose is a direct contradiction, whereas inferring an unrecorded adverse reaction from a drug list may be a subtle unsupported addition.

## Data and method

The authors generate RAG responses from multiple model families for question answering, structured data-to-text and news summaries. Annotators compare each output with provided context and mark problematic spans plus type/intensity. Baselines include prompted GPT models, SelfCheckGPT and a Llama model fine-tuned on RAGTruth. The benchmark measures grounding to the provided context, which may itself be incomplete or unreliable. Its tasks and source documents are non-clinical.

## Evaluation

The paper's Table 5 reports **response-level** overall hallucination-detection F1 **78.7** for a fine-tuned Llama-2-13B, versus **63.4** for a prompted GPT-4-turbo baseline under their evaluation setup. This is detection of whether a response contains hallucination, not precise identification of the unsafe span. The authors state span-level detection remains difficult. Table 4 suggests hallucinations become more frequent as responses lengthen in these tasks; this is a dataset observation, not proof that short clinical answers are always safer. Model variants and prompts are historical and would need rerunning for a current prototype.

## Limitations

**Acknowledged by authors:** generalization of a detector trained on RAGTruth to other datasets and contexts is not established; manual versus synthetic annotation value needs study; span-level detection is still unreliable (Sections 7–8).

**Identified for this thesis:** the corpus does not encode event timelines, clinical contraindications or severity. A retrieved source might state a plausible generic interaction but still fail to justify an alert for a specific patient. In healthcare, “not in retrieved context” could mean truly absent, hidden elsewhere in the record, or not retrieved, so retrieval recall and context sufficiency must be measured separately. A detector flagging unsupported text must not be treated as a clinical safety certification.

## Implications for the thesis

Annotate synthetic generated answers at claim/span level with four error types, adding clinical tags for time, negation, medication identity and unsupported causal interpretation. Evaluate retrieval sufficiency and generation grounding separately. Include a manually adjudicated sample to check any automatic hallucination judge. For alerts, an unsupported claim should trigger a request for more evidence or abstention, rather than a definitive statement to the physician.

## Further references

- [P37 FActScore](P37-factscore.md): atomic factual precision.
- [P39 ARES](P39-ares.md): retrieval/faithfulness/relevance dimensions.
- [P41 Attribute or Abstain](P41-attribute-or-abstain.md): source attribution and abstention.
