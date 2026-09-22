# P01 MedRAG reading note

- Reference: Guangzhi Xiong, Qiao Jin, Zhiyong Lu, and Aidong Zhang (2024). *Benchmarking Retrieval-Augmented Generation for Medicine*. Findings of ACL, pp. 6233–6251.
- DOI: `10.18653/v1/2024.findings-acl.372`.
- [Publication](https://aclanthology.org/2024.findings-acl.372/) and [full text](https://aclanthology.org/2024.findings-acl.372.pdf).
- Reading date: 22 September 2026.
- Status: AI-assisted first pass; student review pending. Abstract, introduction, main methods/results/discussion, figure captions, and limitations examined. Appendix review and reproduction remain open.
- Zotero: not imported in this task; use the publication link to add the reference.
- Thesis question: how should retrieval and evidence use be evaluated for an assistant working with synthetic patient histories?

## Problem and contribution

The paper compares medical RAG configurations through the MIRAGE benchmark and MedRAG toolkit.

## Data and method

MIRAGE has 7,663 multiple-choice questions from five medical exam/literature datasets. Evaluation is zero-shot; retrieval uses the question without answer options. Corpus, retriever, and model are varied (Sections 3–4, pp. 6235–6236).

## Evaluation and one result

With GPT-3.5-16k-0613, mean accuracy rises from 60.69% for chain-of-thought without retrieval to 71.57% with MedRAG: +10.88 percentage points. Conditions: MedCorp, RRF-4, 32 snippets, and equal weighting of five dataset accuracies (Table 6, p. 6237; PDF page 5).

## Limitations and relevance boundary

The authors note that reference retrieval labels are missing for three datasets and that generated rationales are not evaluated (Limitations, p. 6241). Medical QA accuracy does not establish performance on synthetic longitudinal histories or physician workflows.

Source for these reading notes: [primary paper](https://aclanthology.org/2024.findings-acl.372.pdf). The published result has not been reproduced here.

## Implications for the thesis

The following are our proposed research choices, not findings reported by the paper.

For the intended clinical assistant, define three evidence needs: facts about a synthetic patient with record identifiers and dates; external pharmacological knowledge with its source and version; and an explanation connecting those facts for physician review. A future experiment should check whether each risk alert makes that connection correctly.

Candidate comparison: hold the synthetic cases, questions, and language model constant while comparing text-only retrieval with access to structured, dated records. Define task-specific baselines and reference answers before choosing a final retrieval design. Evaluate factual correctness and supporting evidence separately.

The benchmark's score is not a target or expected result for this thesis. Our cases must reflect the [three initial clinical questions](../problem-statement.md), including missing information and changes in medication status.

## Open questions

1. What is the reference answer when medication status changes between two dates?
2. How should the assistant explain a missing or contradictory allergy record?
3. Can an alert identify both the patient evidence and the pharmacological evidence?
4. Who will review reference answers and medication-risk labels?
5. What information helps a physician verify or reject an alert quickly?

## Follow-up reading

- [P02, longitudinal clinical summarisation and prediction](https://aclanthology.org/2025.findings-emnlp.1128/): investigate how time and patient records change the evaluation task.
- [P05, text generation with citations](https://aclanthology.org/2023.emnlp-main.398/): investigate how to assess support for individual claims.

Next practical step: inspect a few synthetic records using the [data spike](../../spikes/001-longitudinal-data.md). Check dates, medication status, and allergy provenance before designing a dataset pipeline.
