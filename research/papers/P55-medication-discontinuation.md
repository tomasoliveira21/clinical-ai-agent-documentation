# P55 — Medication extraction and discontinuation from EHR notes

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P55. Shao, C. et al. (2025/2026). *Scalable medication extraction and discontinuation identification from electronic health records using large language models*. **Journal of Clinical Epidemiology 189**, 112049; online 11 November 2025, volume indexed as 2026.
- **DOI or official URL:** [DOI 10.1016/j.jclinepi.2025.112049 / publisher](https://doi.org/10.1016/j.jclinepi.2025.112049); [PMC author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC12714491/); [author preprint PDF](https://arxiv.org/pdf/2506.11137).
- **Year and publication:** Final peer-reviewed journal article, 2025 online / 2026 volume. The full-text numbers below were checked in the **author preprint** and official PMC indexed excerpts; any final-table changes require confirmation in the journal version.
- **Historical source-check status:** AI-assisted reading of preprint methods, Tables 1–5, discussion and limitations on 1 October 2026; official final abstract/metadata checked. Student final-version verification and Zotero link pending.
- **Thesis question:** Can a system distinguish active, discontinued and merely mentioned medicines from clinical text, and how much does error propagate from extraction to status classification?
- **Review traceability:** Exploratory P55 under draft protocol v0.1. Provisional **core task/evaluation candidate**; real-data study can inform a synthetic-only implementation. Formal search, record/report/study IDs and eligibility review pending.
- **Query retrieval:** Discovered through targeted literature search, not a verified Scopus export hit.
- **Extraction/appraisal:** Author preprint §§3–5, Tables 1–5; final published abstract and PMC data statement. Dataset access must be checked against current source terms.

## Problem and contribution

A medication mention in a note may mean the patient takes the drug, stopped it, should avoid it, or might receive it later. This paper separates **mention extraction**, **status classification given a correct mention**, and the **joint end-to-end task**. That distinction is central to a safe physician assistant: finding drug names alone is insufficient to determine current therapy or trigger an interaction warning.

## Data and method

The study uses three **real-note snippet** collections: Re-CASI (100 evaluation snippets; five other examples reserved for demonstrations), MIV-Med (297 snippets from MIMIC-IV discharge summaries), and internal MGB-Med (241 snippets). Their medication-mention totals are **336, 832 and 443**, respectively (preprint Table 1). MIV-Med has 620 active, 169 discontinued and 43 neither labels, a strong **14.4:1** largest-to-smallest class imbalance. MGB-Med lacks the “neither” category, so results are not directly comparable across datasets. Two annotators produced the MIV-Med labels, with reported Cohen's κ **0.92**. The snippets average roughly 63–91 words; they are not complete multi-encounter records.

The paper benchmarks 12 general and medical-specific LLMs under zero-shot, five-shot and simple chain-of-thought prompts. It repeats each configuration five times. Extraction is evaluated with micro-F1, whereas status and joint task use macro-F1. The paper states macro-F1 should be interpreted **within** each dataset because the label spaces differ; its displayed cross-dataset averages are descriptive convenience, not a pooled clinical performance estimate.

Re-CASI is listed as publicly available on Hugging Face. MGB-Med has protected information and is unavailable; the MIV-Med annotations are derived from credentialed MIMIC data and the manuscript's release statement should not be treated as immediate open access. None is a free-to-copy synthetic patient dataset for this thesis.

## Evaluation

Under zero-shot prompting, Table 2 reports GPT-4o's descriptive three-dataset averages: **94.0% extraction micro-F1**, **78.1% status macro-F1** when mentions are supplied, and **72.7% joint macro-F1** when extraction errors propagate. On MIV-Med alone its status macro-F1 is **65.2%** and joint macro-F1 **60.0%**, showing why the headline average does not convey performance on a harder three-label dataset. Llama-3.1-70B scores **68.7%** status macro-F1 on MIV-Med and **60.2%** joint macro-F1 there, slightly higher than GPT-4o in those particular slices. Five-shot examples generally improve several status/joint scores, but can hurt in MGB-Med, where the missing “neither” class creates ambiguous demonstrations. Simple chain-of-thought is inconsistent.

The error analysis is especially important: historical, avoidance and hypothetical mentions often become false active/discontinued labels. In MGB-Med, the authors report **757 invalid/spurious predictions from Llama-3.1-70B**, described as 170.88% relative to 443 reference medication mentions, while GPT-4o has two. This is a **count of predictions divided by reference mentions**, not a patient-level hallucination probability; it includes output-format and extra-mention issues. Table 5's “invalid” metric should not be compared with the hallucination measures used in other papers.

## Limitations

**Acknowledged by authors:** Medication-rich snippets omit cross-section and cross-encounter context; no RAG or specialized instruction tuning was assessed; model selection reflects the study period; MGB/MIMIC data access is restricted and few-shot examples from Re-CASI may introduce bias. Results vary by dataset and prompt.

**Identified for this thesis:** A snippet label represents a local textual assertion, not necessarily the patient's medication state at a later clinical decision time. “Stopped,” “hold,” “resume,” historical use and allergy avoidance need an explicit as-of-date transition model. The final journal text may differ from preprint tables. No physician-with-assistant benefit or medication-risk decision is tested. English, US-site text does not establish performance on Portuguese synthetic charts.

## Implications for the thesis

Represent medication states as **active / stopped / merely mentioned / uncertain** at a specified time, with source note, event time and reason. Do not infer active status from name extraction. In synthetic evaluation, separately score entity extraction, state classification on gold mentions, and end-to-end state reconstruction; report per-class results and false active alerts, especially for rare “neither” examples. Add a control where a medication was stopped then resumed. If the agent raises a drug risk, require evidence for the *current* drug state before showing it to the physician.

## Further references

1. [P53 Synthetic Hospital](P53-synthetic-hospital.md): candidate synthetic longitudinal charts needing additional medication-state labels.
2. [P54 LongMedBench](P54-longmedbench.md): time-bounded retrieval and implicit chronology tests.
3. [P52 CKD medication benchmark](P52-ckd-medication-benchmark.md): open-ended risk review after reliable state extraction.


## Direct-source scope check, 17 October 2026

The [new source check](../prisma/runs/2026-10-17/README.md) identifies isolated medication extraction/status classification; retain as component/background evidence. This is an assistant scope proposal, not a student reading or final eligibility decision. The source remains useful and its original note is preserved.
