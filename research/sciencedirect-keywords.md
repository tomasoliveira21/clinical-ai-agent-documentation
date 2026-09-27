# Keywords and search expressions for ScienceDirect

## Purpose and provenance

These are **suggested expressions for new thematic searches on ScienceDirect**, associated with the 43 core articles (P01–P43) and the two supplementary references. They are not the official keywords assigned by the authors, nor a record of the expressions used to select the articles.

The bibliography was compiled from several scientific sources. **The searches below have not yet been run or validated on ScienceDirect**, so there are no result counts and no guarantee that each expression will return the corresponding article. The title links point to the records already identified in the bibliography.

A thematic search is used to find comparable studies and investigate limitations. To locate a specific article, start with the full title or DOI of its bibliographic record. Finding a mention of the article in another work's references is not the same as finding the article itself on the platform.

## How to use

1. Copy one expression at a time and record the fields it was applied to.
2. If there are few results, drop the last concept first. If the phrase restricts the search too much, try the terms without quotation marks and record that variant.
3. If there are too many results, add a relevant concept — for example `temporal`, `medication`, `evaluation`, or `Portuguese`.
4. Treat `RAG`, `EHR`, and model names as additional variants; starting with the spelled-out terms reduces ambiguity.
5. For recent LLM-related work, use 2023–2026 as the proposed initial range. Run separate searches without that limit for foundational topics such as Synthea, ConText, RxNorm, and interaction extraction. This range does not represent a filter already applied.
6. Record the filters actually used. Do not restrict to open access initially, to avoid excluding relevant references before assessing their content.

The terms within the expressions are the suggested keywords. `AND` combines concepts and `OR` presents alternatives. The acceptance and exact behavior of each expression should be checked in the interface when running the search.

## Expressions associated with the articles

### Initial articles

| ID | Article | Suggested expression for thematic search |
| --- | --- | --- |
| P01 | [Benchmarking Retrieval-Augmented Generation for Medicine](https://aclanthology.org/2024.findings-acl.372/) | `"retrieval augmented generation" AND medicine` |
| P02 | [Large Language Models with Temporal Reasoning for Longitudinal Clinical Summarization and Prediction](https://aclanthology.org/2025.findings-emnlp.1128/) | `"large language models" AND "clinical summarization" AND temporal` |
| P03 | [TIMER: temporal instruction modeling and evaluation for longitudinal clinical records](https://www.nature.com/articles/s41746-025-01965-9) | `"clinical records" AND longitudinal AND "temporal reasoning"` |
| P04 | [EHRAgent: Code Empowers Large Language Models for Few-shot Complex Tabular Reasoning on Electronic Health Records](https://aclanthology.org/2024.emnlp-main.1245/) | `"electronic health records" AND agents AND "large language models"` |
| P05 | [Enabling Large Language Models to Generate Text with Citations](https://aclanthology.org/2023.emnlp-main.398/) | `"large language models" AND citations AND generation` |
| P06 | [Synthea: An approach, method, and software mechanism for generating synthetic patients and the synthetic electronic health care record](https://pubmed.ncbi.nlm.nih.gov/29025144/) | `"synthetic patients" AND "electronic health records"` |
| P07 | [Aci-bench: a Novel Ambient Clinical Intelligence Dataset for Benchmarking Automatic Visit Note Generation](https://www.nature.com/articles/s41597-023-02487-3) | `"clinical note generation" AND dataset` |
| P08 | [EHR-RAG: Bridging Long-Horizon Structured Electronic Health Records and Large Language Models via Enhanced Retrieval-Augmented Generation](https://arxiv.org/abs/2601.21340) | `"electronic health records" AND "retrieval augmented generation" AND longitudinal` |

### RAG and agents

| ID | Article | Suggested expression for thematic search |
| --- | --- | --- |
| P09 | [Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks](https://proceedings.neurips.cc/paper/2020/hash/6b493230-Abstract.html) | `"retrieval augmented generation" AND "question answering"` |
| P10 | [Almanac — Retrieval-Augmented Language Models for Clinical Medicine](https://pubmed.ncbi.nlm.nih.gov/38343631/) | `"retrieval augmented generation" AND "clinical medicine"` |
| P11 | [MedCPT: Contrastive Pre-trained Transformers with large-scale PubMed search logs for zero-shot biomedical information retrieval](https://academic.oup.com/bioinformatics/article/39/11/btad651/7335842) | `"biomedical information retrieval" AND (retriever OR reranking)` |
| P12 | [Medical Graph RAG: Evidence-based Medical Large Language Model via Graph Retrieval-Augmented Generation](https://aclanthology.org/2025.acl-long.1381/) | `"retrieval augmented generation" AND "knowledge graph" AND medical` |
| P13 | [Self-RAG: Learning to Retrieve, Generate, and Critique through Self-Reflection](https://proceedings.iclr.cc/paper_files/paper/2024/hash/25f7be9694d7b32d5cc670927b8091e1-Abstract-Conference.html) | `"retrieval augmented generation" AND "self reflection"` |
| P14 | [ReAct: Synergizing Reasoning and Acting in Language Models](https://arxiv.org/abs/2210.03629) | `"language models" AND agents AND "tool use"` |

### Histories, structured data, and time

| ID | Article | Suggested expression for thematic search |
| --- | --- | --- |
| P15 | [DrugEHRQA: A Question Answering Dataset on Structured and Unstructured Electronic Health Records For Medicine Related Queries](https://aclanthology.org/2022.lrec-1.117/) | `"electronic health records" AND "question answering" AND medication` |
| P16 | [EHRSQL: A Practical Text-to-SQL Benchmark for Electronic Health Records](https://proceedings.neurips.cc/paper_files/paper/2022/hash/643e347250cf9289e5a2a6c1ed5ee42e-Abstract-Datasets_and_Benchmarks.html) | `"electronic health records" AND "text to SQL"` |
| P17 | [LongHealth: A Question Answering Benchmark with Long Clinical Documents](https://pmc.ncbi.nlm.nih.gov/articles/PMC12290132/) | `"question answering" AND "clinical documents" AND "long context"` |
| P18 | [EHRNoteQA: An LLM Benchmark for Real-World Clinical Practice Using Discharge Summaries](https://papers.nips.cc/paper_files/paper/2024/hash/e15c4afff22f12c4986c1fcb4e941e03-Abstract-Datasets_and_Benchmarks_Track.html) | `"question answering" AND "discharge summaries"` |
| P19 | [EHRCon: Dataset for Checking Consistency between Unstructured Notes and Structured Tables in Electronic Health Records](https://proceedings.neurips.cc/paper_files/paper/2024/hash/a291dad965af9bc2e39ffeb2ca1c6dc0-Abstract-Datasets_and_Benchmarks_Track.html) | `"clinical notes" AND "structured data" AND (consistency OR discrepancies)` |
| P20 | [emrQA: A Large Corpus for Question Answering on Electronic Medical Records](https://aclanthology.org/D18-1258/) | `"electronic medical records" AND "question answering" AND corpus` |
| P21 | [Evaluating temporal relations in clinical text: 2012 i2b2 Challenge](https://pmc.ncbi.nlm.nih.gov/articles/PMC3756273/) | `"clinical text" AND "temporal relations"` |
| P22 | [ConText: An algorithm for determining negation, experiencer, and temporal status from clinical reports](https://www.sciencedirect.com/science/article/pii/S1532046409000744) | `"clinical reports" AND negation AND temporal` |

### Medication, allergies, and pharmacological knowledge

| ID | Article | Suggested expression for thematic search |
| --- | --- | --- |
| P23 | [MALADE: Orchestration of LLM-powered Agents with Retrieval Augmented Generation for Pharmacovigilance](https://proceedings.mlr.press/v252/choi24a.html) | `pharmacovigilance AND "retrieval augmented generation" AND agents` |
| P24 | [A collaborative large language model for drug analysis](https://www.nature.com/articles/s41551-025-01471-z) | `"large language models" AND "drug analysis"` |
| P25 | [Can large language models detect drug-drug interactions leading to adverse drug reactions?](https://pubmed.ncbi.nlm.nih.gov/40385316/) | `"large language models" AND "drug interactions" AND evaluation` |
| P26 | [Reconciling Allergy Information in the Electronic Health Record After a Drug Challenge Using Natural Language Processing](https://pubmed.ncbi.nlm.nih.gov/35769562/) | `"allergy reconciliation" AND "natural language processing"` |
| P27 | [DrugBank 5.0: a major update to the DrugBank database for 2018](https://academic.oup.com/nar/article/46/D1/D1074/4602867) | `DrugBank AND "drug interactions"` |
| P28 | [Normalized names for clinical drugs: RxNorm at 6 years](https://pmc.ncbi.nlm.nih.gov/articles/PMC3128404/) | `RxNorm AND "drug normalization"` |
| P29 | [The DDI corpus: An annotated corpus with pharmacological substances and drug–drug interactions](https://www.sciencedirect.com/science/article/pii/S1532046413001123) | `"drug interactions" AND "annotated corpus"` |
| P30 | [Overrides of medication-related clinical decision support alerts in outpatients](https://doi.org/10.1136/amiajnl-2013-001813) | `"clinical decision support" AND "medication alerts" AND overrides` |

### Synthetic data and clinical Portuguese

| ID | Article | Suggested expression for thematic search |
| --- | --- | --- |
| P31 | [Publicly Shareable Clinical Large Language Model Built on Synthetic Clinical Notes](https://aclanthology.org/2024.findings-acl.305/) | `"synthetic clinical notes" AND "language models"` |
| P32 | [The validity of synthetic clinical data: a validation study of a leading synthetic data generator (Synthea) using clinical quality measures](https://pubmed.ncbi.nlm.nih.gov/30871520/) | `Synthea AND validation AND "clinical quality"` |
| P33 | [TriMedPrompt: A unified prompting framework for realistic and layout-conformant clinical progress note synthesis](https://www.sciencedirect.com/science/article/abs/pii/S153204642500156X) | `"clinical progress notes" AND synthesis AND prompting` |
| P34 | [Evaluation and Bias Analysis of Large Language Models in Generating Synthetic Electronic Health Records: Comparative Study](https://www.jmir.org/2025/1/e65317) | `"synthetic electronic health records" AND bias` |
| P35 | [Benchmarking large language models for clinical data extraction from Portuguese medical notes in a university hospital](https://pubmed.ncbi.nlm.nih.gov/42561294/) | `Portuguese AND "clinical notes" AND "data extraction"` |
| P36 | [Domain-specific versus general large language models: a review and empirical benchmark in real medical texts](https://www.nature.com/articles/s41598-026-62884-7) | `"European Portuguese" AND "clinical notes" AND "language models"` |

### Evaluation, evidence, and reliability

| ID | Article | Suggested expression for thematic search |
| --- | --- | --- |
| P37 | [FActScore: Fine-grained Atomic Evaluation of Factual Precision in Long Form Text Generation](https://aclanthology.org/2023.emnlp-main.741/) | `"language models" AND "factual precision" AND evaluation` |
| P38 | [RAGTruth: A Hallucination Corpus for Developing Trustworthy Retrieval-Augmented Language Models](https://aclanthology.org/2024.acl-long.585/) | `"retrieval augmented generation" AND hallucination AND corpus` |
| P39 | [ARES: An Automated Evaluation Framework for Retrieval-Augmented Generation Systems](https://aclanthology.org/2024.naacl-long.20/) | `"retrieval augmented generation" AND "automated evaluation"` |
| P40 | [Lost in the Middle: How Language Models Use Long Contexts](https://aclanthology.org/2024.tacl-1.9/) | `"language models" AND "long contexts" AND retrieval` |
| P41 | [Attribute or Abstain: Large Language Models as Long Document Assistants](https://aclanthology.org/2024.emnlp-main.463/) | `"language models" AND "long documents" AND attribution` |
| P42 | [Adapted large language models can outperform medical experts in clinical text summarization](https://www.nature.com/articles/s41591-024-02855-5) | `"large language models" AND "clinical text summarization" AND evaluation` |
| P43 | [Evaluation and mitigation of the limitations of large language models in clinical decision-making](https://www.nature.com/articles/s41591-024-03097-1) | `"large language models" AND "clinical decision making" AND limitations` |

### Supplementary references

S01 and S02 are identifiers used only in this guide; they correspond to the two references without an ID in the supplementary section of literature.md.

| ID | Article | Suggested expression for thematic search |
| --- | --- | --- |
| S01 | [A Pipeline for Generating Longitudinal Synthetic Clinical Notes Using Large Language Models](https://arxiv.org/abs/2606.26879) | `"synthetic clinical notes" AND longitudinal AND "large language models"` |
| S02 | [RAGAS: Automated Evaluation of Retrieval Augmented Generation](https://aclanthology.org/2024.eacl-demo.16/) | `"retrieval augmented generation" AND evaluation AND faithfulness` |

## Cross-cutting searches for investigating limitations

These expressions complement the article-specific search and help compare approaches. They are likewise proposals that have not yet been run. Do not always include the word `limitations`: the relevant limitation may appear only in the discussion, or emerge from comparing studies.

| Question for the state of the art | Suggested expression |
| --- | --- |
| Does combining notes and tables improve answers? | `"electronic health records" AND "question answering" AND (structured OR unstructured)` |
| How are time and medication status handled? | `"clinical notes" AND medication AND (temporal OR longitudinal)` |
| How are contradictions between sources detected? | `"electronic health records" AND (inconsistency OR contradiction OR discrepancy)` |
| How are previously recorded allergies updated? | `"drug allergy" AND "electronic health records" AND reconciliation` |
| How are false interaction alerts measured? | `"drug interactions" AND "clinical decision support" AND ("false positives" OR "alert fatigue")` |
| How is it verified that answers are supported by evidence? | `"retrieval augmented generation" AND (faithfulness OR attribution OR citations)` |
| How is the longitudinal quality of synthetic data assessed? | `"synthetic electronic health records" AND (longitudinal OR temporal) AND validation` |
| What evidence exists for clinical Portuguese? | `Portuguese AND ("clinical notes" OR "electronic health records") AND "natural language processing"` |
| When should the system indicate insufficient information? | `"clinical question answering" AND (unanswerable OR abstention OR uncertainty)` |
