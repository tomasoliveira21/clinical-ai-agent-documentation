# P45 — RGAR: patient facts plus conceptual medical retrieval

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P45. Liang, S., Zhang, L., Zhu, H., Wang, W., He, Y., and Zhou, D. (2025). *RGAR: Recurrence Generation-augmented Retrieval for Factual-aware Medical Question Answering*. Findings of EMNLP 2025.
- **DOI or official URL:** [ACL Anthology](https://aclanthology.org/2025.findings-emnlp.214/); [official PDF](https://aclanthology.org/2025.findings-emnlp.214.pdf).
- **Year and publication:** 2025 peer-reviewed conference findings paper.
- **Historical source-check status:** AI-assisted first-pass reading of official PDF main text and selected appendix lines on 1 October 2026; no code/data reproduction; critical verification pending. Zotero link: pending.
- **Thesis question:** Does separating patient-specific facts from external medical knowledge improve EHR-question answering, and under which task conditions?
- **Review traceability:** Newly identified exploratory P45 under draft protocol v0.1. Provisional **core/adjacent RAG-method candidate**, subject to C1/C2 task screening. No verified formal retrieval, run/record/report/study IDs or inclusion decision.
- **Query retrieval:** Official paper discovered through exploratory search; Scopus Q1 retrieval unverified.
- **Extraction/appraisal:** Main §§3–6 and limitations; appendix only partially checked.

## Problem and contribution

Conventional medical RAG may retrieve textbook knowledge while failing to use the patient-specific facts in a long EHR. RGAR explicitly combines **factual extraction from the EHR** with **conceptual retrieval from a medical corpus**, iterating their interaction before answering (§§1, 3). It is a close architectural comparator to a hybrid physician-assistance agent, but its benchmark includes multiple-choice medical QA and does not directly assess dated medication/allergy transitions or Portuguese records.

## Data and method

The authors test MedQA-US (1,273 questions), MedMCQA (4,183), EHRNoteQA (962) and a general medical MMLU subset (1,089) as reported in Table 2. The first two are exam-style; EHRNoteQA includes lengthy MIMIC-IV clinical information. Their retrieval setting excludes answer choices from the retrieval query (§4.4). RGAR extracts compressed facts from a supplied EHR, retrieves medical concepts with generated query variants, and repeats a fixed number of refinement rounds (§3). The paper's limitation section states that EHR extraction assumes the **entire EHR fits in the LLM context**, an important constraint for long-history applications. The records in EHRNoteQA are real-data derived and cannot be adopted as the thesis's synthetic corpus.

The sources and representations should be kept distinct: patient facts support *what happened to this person*; external literature supports *general medical relationships*. The latter cannot substitute for evidence that a patient took a drug or had an allergy at time T.

## Evaluation

The reported measure is multiple-choice **accuracy**, extracted from generated responses using regular expressions (§4.4), not clinician-rated answer support. With Llama-3.2-3B-Instruct in Table 2, RGAR averages **61.04%** across MedQA-US, MedMCQA and EHRNoteQA versus **55.05%** for vanilla RAG and **56.13%** for MedRAG. However, on the most EHR-like EHRNoteQA subset RGAR scores **73.28%**, below Search-o1 **75.05%** and i-MedRAG **74.22%**; the paper's best-average finding must not be recast as best performance on this closest task. Table 2 gives EHRNoteQA's no-retrieval Custom baseline as **47.19%**. These scores depend on the authors' datasets, model, retriever and retrieval corpus, and do not translate to Portuguese synthetic physician QA.

The authors report comparisons against several RAG methods, use ablations and discuss computing overhead. The first-pass reading has not reproduced retrieval index construction, corpus overlap, model settings or statistical uncertainty. Those details require checking before using numerical claims to justify an architectural choice.

## Limitations

**Acknowledged by the authors (§Limitations):** Retrieval and multiple LLM calls increase latency; the method uses a fixed number of rounds rather than difficulty-based early stopping; advanced prompting synergies were outside scope; higher-order procedural/metacognitive knowledge is not explicitly optimized; full-EHR context fit is assumed.

**Identified for this thesis:** Extracted facts can omit a negation, change date or source conflict; iterative retrieval could compound such errors. The benchmark is mostly multiple choice and does not score patient-specific citation precision, false interaction alerts, abstention or as-of-date correctness. Relative improvements from a small exam model are insufficient evidence that complex agent orchestration is necessary for a small controlled corpus. EHRNoteQA uses real records and English.

## Implications for the thesis

The paper strengthens the case for a **two-source architecture comparison**: patient-history evidence versus external drug/clinical knowledge, with explicit provenance for each answer claim. The thesis should first benchmark a simple text retrieval, a structured fact query, and their combination; only then test iterative retrieval if it solves measured failures. Audit the fact-extraction intermediate representation for missed discontinuation dates and allergy negations. Report accuracy and citation/safety measures separately, because RGAR's main outcome is multiple-choice accuracy.

## Further references

1. [P18 EHRNoteQA](P18-ehrnoteqa.md): the most relevant dataset in RGAR's comparison.
2. [P01 MedRAG](P01-medrag.md): retrieval baseline whose relative performance varies by dataset.
3. [P44 ArchEHR-QA](P44-archehr-qa-shared-task.md): clinical evidence citation benchmark absent from RGAR's main accuracy metric.
