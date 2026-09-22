# P01 MedRAG reading note

- Reference: Guangzhi Xiong, Qiao Jin, Zhiyong Lu, and Aidong Zhang (2024). *Benchmarking Retrieval-Augmented Generation for Medicine*. Findings of ACL, pp. 6233–6251.
- DOI: `10.18653/v1/2024.findings-acl.372`.
- [Publication](https://aclanthology.org/2024.findings-acl.372/) and [full text](https://aclanthology.org/2024.findings-acl.372.pdf).
- Reading date: 22 September 2026.
- Status: AI-assisted first pass; student review pending. Abstract, introduction, methods (Sections 3–4), results (Section 5), discussion (Sections 6.1–6.4), figure captions, and limitations examined. Appendix review and reproduction remain open.
- Zotero: not imported in this task; use the publication link to add the reference.
- Thesis question: how should retrieval and evidence use be evaluated for an assistant working with synthetic patient histories?

## Problem and contribution

The paper compares medical RAG configurations through the MIRAGE benchmark and the MedRAG toolkit. The authors claim three contributions: the benchmark, the toolkit, and a set of practical recommendations for medical RAG (p. 6234). The comparison covers 41 combinations of corpora, retrievers, and backbone LLMs, at a reported cost of over 1.8 trillion prompt tokens (Abstract; Section 5).

## Data and method

MIRAGE has 7,663 multiple-choice questions in English, drawn from three medical examination datasets (MMLU-Med, MedQA-US, MedMCQA) and two biomedical literature datasets (PubMedQA\*, BioASQ-Y/N) (Table 2, p. 6235). The unit of analysis is a single question, not a patient or an episode. PubMedQA\* is PubMedQA with the ground-truth context removed (Section 3.2, p. 6235).

Four evaluation settings define the benchmark: zero-shot learning, multi-choice evaluation, retrieval-augmented generation, and question-only retrieval, in which the answer options are withheld during retrieval (Section 3.1, p. 6235). Because evaluation is zero-shot, there is no training or development split; reported numbers are accuracy on the full question set, with a standard deviation for the proportion of correctly answered questions (Section 3.2, pp. 6235–6236).

The MedRAG toolkit supplies the varied components (Section 4, p. 6236): four corpora plus MedCorp, the union of PubMed, StatPearls, Textbooks, and Wikipedia at 30.4M documents and 54.2M snippets (Table 3); four retrievers, one lexical (BM25) and three semantic (Contriever, SPECTER, MedCPT), combined by Reciprocal Rank Fusion as RRF-2 (BM25 and MedCPT) or RRF-4 (all four) (Table 4); and six backbone LLMs (Table 5). Thirty-two snippets are retrieved by default, retrieved snippets are prepended to the input, temperature is set to 0, and chain-of-thought prompting without retrieval is the baseline (p. 6236). The experimental variation of corpus, retriever, and model is reported in Section 5 (pp. 6237–6239), not in the sections that define the components.

Code and data are public: [MIRAGE](https://github.com/Teddy-XiongGZ/MIRAGE), [MedRAG](https://github.com/Teddy-XiongGZ/MedRAG), and a [leaderboard](https://teddy-xionggz.github.io/MIRAGE/) (footnotes, pp. 6234 and 6237).

## Evaluation

Accuracy is the metric, and the reported average weights the five dataset accuracies equally (Section 3.2, pp. 6235–6236). The baseline throughout is chain-of-thought prompting without retrieval.

**Headline result and its range.** With GPT-3.5-16k-0613, mean accuracy rises from 60.69% without retrieval to 71.57% with MedRAG: +10.88 percentage points. Conditions: MedCorp, RRF-4, and 32 snippets (Table 6, p. 6237; PDF page 5). This is the largest mean gain in Table 6, not a representative one. Across the six backbone LLMs the mean gain ranges from +0.52 pp (PMC-LLaMA 13B, 52.40% to 52.92%) to +10.88 pp, which the authors describe as a "1% to 18% relative performance increase" (p. 6234). The +10.88 pp gain is 17.9% in relative terms, so the "up to 18%" in the abstract refers to this same GPT-3.5 row. Absolute and relative gains should be quoted separately to avoid conflating them.

**Where the gain comes from.** For GPT-3.5, about 87% of the +10.88 pp comes from two of the five datasets: PubMedQA\* (36.00% to 67.40%) and BioASQ-Y/N (74.27% to 90.29%). On the three examination datasets the gain is 1.57 to 2.79 pp (Table 6, p. 6237). Section 6.1 (p. 6239) gives the mechanism: the ground-truth context removed to build PubMedQA\* is recoverable from the PubMed corpus, and 79.6% of ground-truth snippets are retrieved at rank 1. The benchmark therefore records the largest retrieval gains where the corpus already contains the target evidence.

**Findings on retrieval configuration.** Three results in Section 6 bear on retrieval design more directly than the headline accuracy:

- Accuracy scales roughly log-linearly with the number of snippets up to k = 32 on the examination tasks. With k ≤ 8 retrieval can hinder the model relative to its own inherent knowledge, and accuracy falls again for large k as the signal-to-noise ratio drops (Section 6.1, Figure 3, p. 6239).
- Accuracy follows a U-shaped, decreasing-then-increasing curve in the position of the ground-truth snippet within the context, the lost-in-the-middle effect (Section 6.2, Figure 4, pp. 6239–6240).
- The composition of retrieved sources is task-dependent: examination questions draw more on Textbooks and StatPearls, literature questions on PubMed (Section 6.3, Figure 5, p. 6240).

The practical recommendations in Section 6.4 (pp. 6240–6241) cover corpus, retriever, and model selection, and include deploying the open-weight Mixtral model locally and offline where patient privacy is a key concern.

## Limitations

**Acknowledged by the authors** (Limitations, p. 6241): only the vanilla RAG architecture is evaluated, with retrieved documents prepended to the context; the coverage of corpora, retrievers, and LLMs is partial; the retrieval component is evaluated only for PubMedQA\* and BioASQ-Y/N, because the other three examination datasets lack labels of ground-truth supporting documents; and the multi-choice format is used for scalable automatic evaluation, while the rationales generated by MedRAG remain to be evaluated.

**Identified during reading.** The multiple-choice format scores selection of the correct option, not the correctness of the evidence offered for it, and with retrieval ground truth in only two of five datasets the retrieval step itself is barely measured. That is the gap ALCE-style citation evaluation ([P05](https://aclanthology.org/2023.emnlp-main.398/)) is meant to close. The two commercial backbones, GPT-3.5-16k-0613 and GPT-4-32k-0613, have since been retired, so the published numbers cannot be reproduced exactly with the same models. The benchmark is also English-only, and its unit is an isolated examination or literature question, so medical QA accuracy does not establish performance on Portuguese synthetic longitudinal histories or on physician workflows.

Source for these reading notes: [primary paper](https://aclanthology.org/2024.findings-acl.372.pdf). The published result has not been reproduced here.

## Implications for the thesis

The following are our proposed research choices, not findings reported by the paper.

For the intended clinical assistant, define three evidence needs: facts about a synthetic patient with record identifiers and dates; external pharmacological knowledge with its source and version; and an explanation connecting those facts for physician review. A future experiment should check whether each risk alert makes that connection correctly.

Candidate comparison: hold the synthetic cases, questions, and language model constant while comparing text-only retrieval with access to structured, dated records. Define task-specific baselines and reference answers before choosing a final retrieval design. Evaluate factual correctness and supporting evidence separately.

What transfers is method rather than result. Three configuration choices should be fixed and reported explicitly in our experiments: the number of retrieved snippets, since both too few and too many degrade accuracy; the position of evidence within the prompt, given the lost-in-the-middle effect; and the separation of sources, since retrieved-source composition varies by task and the assistant must keep patient facts apart from pharmacological knowledge. The PubMedQA\* result is a warning for our own baseline design: a condition evaluated against a corpus that happens to contain the answer will overstate the value of retrieval, so the text-only and structured conditions must be given comparable access to the evidence.

Two limits of the paper apply directly to our setting. MIRAGE is English-only, while the proposed cases are Portuguese, so neither the benchmark nor its retriever rankings transfer without new evidence. The privacy argument for a locally deployed open-weight model (Section 6.4) is relevant to our architecture even though our records are synthetic.

The benchmark's score is not a target or expected result for this thesis. Our cases must reflect the [three initial clinical questions](../problem-statement.md), including missing information and changes in medication status.

What remains uncertain:

1. What is the reference answer when medication status changes between two dates?
2. How should the assistant explain a missing or contradictory allergy record?
3. Can an alert identify both the patient evidence and the pharmacological evidence?
4. Who will review reference answers and medication-risk labels?
5. What information helps a physician verify or reject an alert quickly?

Next practical step: inspect a few synthetic records using the [data spike](../../spikes/001-longitudinal-data.md). Check dates, medication status, and allergy provenance before designing a dataset pipeline.

## Further references

- [P02, longitudinal clinical summarisation and prediction](https://aclanthology.org/2025.findings-emnlp.1128/): investigate how time and patient records change the evaluation task.
- [P05, text generation with citations](https://aclanthology.org/2023.emnlp-main.398/): investigate how to assess support for individual claims, which this paper explicitly leaves unevaluated.
