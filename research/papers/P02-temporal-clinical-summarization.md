# P02 Longitudinal clinical summarization and prediction reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P02. Maya Kruse, Shiyue Hu, Nicholas Derby, Yifu Wu, Samantha Stonbraker, Bingsheng Yao, Dakuo Wang, Elizabeth M. Goldberg, and Yanjun Gao (2025). *Large Language Models with Temporal Reasoning for Longitudinal Clinical Summarization and Prediction*.
- DOI: `10.18653/v1/2025.findings-emnlp.1128`. [Publication](https://aclanthology.org/2025.findings-emnlp.1128/) and [full text](https://aclanthology.org/2025.findings-emnlp.1128.pdf).
- Year and publication: 2025, *Findings of EMNLP*, pp. 20715-20735; conference publication, not a preprint.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Main methods, results, discussion and limitations reviewed, with relevant appendix material on preprocessing, tuning, prompts, prior-note sources and human evaluation. Main result tables were checked visually. A full appendix and code audit, and experimental reproduction, remain open.
- Reading date: 23 September 2026. Zotero: not imported in this task; use the publication link to add the reference.
- Thesis question: how should a physician-assistance agent combine dated notes and structured records, and how can we detect failures to update its account when the evidence changes?

- Review traceability (migration, 28 September 2026): previously identified exploratory reference P02; core candidate; formal query retrieval, record/report/study IDs and eligibility decision pending under [protocol 0.1](../prisma/README.md#review-protocol). See the [seed register](../prisma/README.md#paper-route-register). This addition does not change the original reading status.

## Problem and contribution

The authors evaluate whether LLMs can integrate a patient's evolving record for discharge summaries, daily Assessment and Plan (A&P) sections, and future diagnosis prediction. They compare direct generation, retrieval-augmented generation (RAG), and an intermediate event-extraction step prompted through chain-of-thought (CoT). Their contribution is an experimental comparison of existing approaches on reformulated longitudinal tasks, rather than a validated clinical assistant or a new pharmacological risk detector (Sections 1, 3-4).

Unlike [P01 MedRAG](P01-medrag.md), this paper works with patient-specific trajectories rather than isolated medical knowledge questions. Its central finding is conditional: historical context and retrieval can improve some scores, but larger context capacity and added reasoning steps do not consistently improve performance. The work does not establish that a particular architecture is best for our thesis.

## Data and method

Both sources contain **real, de-identified patient records, not synthetic data**. The clinical material is in English. The paper's term *multi-modal* refers here to structured records and narrative notes, with structured values converted into text; it is not an evaluation of an image-and-text model (Sections 3.1-3.3, pp. 20717-20719).

| Task and source | Unit and input | Target and temporal boundary |
| --- | --- | --- |
| Discharge summarization, MIMIC-III | A hospital admission from a cohort selected for stays exceeding 72 hours; notes, chart/lab events, input events and medications | Diagnosis, Brief Hospital Course and Discharge Instructions sections. Inputs use the final 24 hours, with a 48-hour variant; this is not unrestricted access to the entire admission |
| Daily A&P generation, MIMIC-III | A patient-day; current-day structured data alone, with the previous day's progress note, or with all prior progress notes | The current day's A&P, evaluated against the recorded note, which is excluded from that day's input. Main comparisons use recorded historical notes; Appendix A.8 also studies generated histories |
| Diagnosis prediction, EHRSHOT | Structured longitudinal records, without narrative notes | Six separate binary tasks predicting a diagnosis within one year after discharge, including common and rare conditions |

The paper describes the source datasets as over 40,000 ICU patients for MIMIC-III and 6,739 patients with over 41 million events for EHRSHOT. These are **source-population sizes**, not established denominators for every experiment. I could not identify a complete account of the final evaluated patient/admission counts per task in the inspected paper sections.

**Representation.** Measurements become short statements carrying values and units; events are ordered with relative time intervals. Repeated entries are deduplicated. Appendix A.1 describes retaining abnormal lab results and chart values with warning flags of 1 or unknown, while excluding flag-0 values. EHRSHOT inputs are grouped into six-hour chunks. These preprocessing choices determine what evidence is available to the model; they are not a neutral copy of the original record.

**Approaches.** Direct generation receives the prepared chronological input. RAG retrieves chunks using BGE embeddings and FAISS. Event extraction first identifies ordered clinical events and appends them to the original input for generation. Thus, the implemented event step adds an intermediate representation; it should not be described as necessarily reducing total input length (Section 4.1, pp. 20719-20720). Structured values are serialized into text, so this is not a direct test of SQL tools, typed temporal queries or a pharmacological knowledge graph.

The evaluated model families include Llama2-13B, Mistral-7B, Llama3-8B, Qwen2.5-7B and the DeepSeek-R1 distilled Qwen 32B variant identified in Figure 5. Coverage differs by experiment: DeepSeek is excluded from RAG, and EHRSHOT results use Mistral and Qwen. The authors report 8-bit inference, a 1,000-token output cap and two H100 94GB GPUs (Section 4). These are historical experimental settings, not a hardware recommendation for this project.

**Availability.** The [authors' code repository](https://github.com/LARK-NLP-Lab/longitudinal_clinical_summarization) documents preprocessing, generation and evaluation; patient datasets are excluded. [MIMIC-III](https://physionet.org/content/mimiciii/1.4/) and [EHRSHOT](https://shahlab.stanford.edu/doku.php?id=ehrshot) require controlled research access. Public availability does not mean unrestricted access. Repository documentation and entry points were inspected; code was not run and patient records were not downloaded. Our synthetic-only requirement remains unchanged.

## Evaluation

**Comparisons and metrics.** Summarization is evaluated using ROUGE-L and BERTScore with SapBERT embeddings; appendix tables also report CUI F-scores for medical concepts. These measure different forms of reference overlap, not the percentage of clinically correct answers. Diagnosis prediction reports accuracy and F1. A separate LLM-as-judge assessment adapts PDSQI-9 for Qwen summaries (Table 7). One emergency physician also reviews 10 paired Qwen discharge outputs, comparing direct generation and RAG; this is an exploratory assessment, not a large clinical validation (Section 6; Table 20).

**Development and testing.** RAG hyperparameters are selected on a small held-out set reported as n = 5 (Appendix A.4). Temporal event-extraction settings are selected on a development batch of 20 patients (Section 4.1). Prompts are also optimized on a small sample, but the inspected reporting does not fully specify the final test denominators, sample overlap or patient-level separation across all tuning steps. Do not infer either confirmed leakage or a fully documented independent test split from this description.

**Temporal setting.** The event-extraction comparison includes current-day data, all prior days (`FORWARD+N`), and one following day (`BACKWARD-1`). The last setting uses future information relative to the target day. It can support retrospective reconstruction, but is not an eligible baseline for our answers using only information available at consultation time T (Section 4.1; Table 5).

Selected results, checked against the published tables:

| Question | Reported comparison and conditions | Interpretation |
| --- | --- | --- |
| Does history help daily A&P generation? | Llama3, direct generation, ROUGE-L: no prior notes **16.60 +/- 3.39**, previous day **33.16 +/- 10.68**, all prior days **32.42 +/- 12.14** (Table 4, p. 20722; PDF p. 8) | Historical notes help this comparison; all available history is not best on this metric |
| Does RAG consistently improve generation? | For Qwen discharge summaries, ROUGE-L changes from **15.28 +/- 5.38** to **17.91 +/- 2.35** (Table 2, p. 20721). Conversely, Llama3 A&P with single-day history changes from **33.16 +/- 10.68** to **22.09 +/- 5.51** (Table 4) | The direction depends on model and task. Neither result establishes a general advantage for RAG |
| Does an event-extraction step guarantee a gain? | Mistral, Hospital Course section: direct generation **12.28 +/- 3.13** versus CoT **9.98 +/- 3.84** ROUGE-L (Table 3, p. 20721) | This intermediate step can reduce reference overlap. Its possible value for inspection must be evaluated separately |
| Can high accuracy hide poor detection? | Qwen direct generation, EHRSHOT celiac-disease task: **96.05% accuracy** and **0.00 reported F1**. The paper gives **96.54%** negative cases, making an all-negative predictor a relevant comparison (Table 6 and Section 5, p. 20722) | Accuracy alone can conceal failure to detect rare positives. The F1 averaging definition needs clarification, as discussed below |

The quoted `+/-` terms are reproduced as reported; their statistical construction is not clearly defined in the inspected text. These descriptive comparisons are not claims of statistical significance. Table 2 also does not fully identify the aggregation over discharge sections and input settings, so its score should not be assigned to a specific 24/48-hour configuration without further verification.

The physician review identifies persistent outdated or disproven diagnoses, oversimplification and irrelevant details despite some improvement with RAG (Section 6, p. 20723). Table 7's LLM judge also gives weak citation scores. These findings motivate checking whether evidence is current and attributable, separately from how similar an answer is to a reference.

## Limitations

**Acknowledged by the authors** (Limitations, p. 20724): model coverage is incomplete; only two EHR sources are included; human evaluation involves one physician; and the adapted expert questionnaire has not been formally validated. The study is retrospective and does not evaluate use in a live clinical workflow. Appendix A.8 separately reports degradation when model-generated notes replace recorded prior notes, illustrating the risk of error accumulation.

**Identified during reading and interpretation for our use case:**

- **Temporal correctness is only indirectly measured.** ROUGE-L, BERTScore and concept overlap cannot by themselves establish whether an event is active, discontinued, refuted or known by date T. The shuffled-table comparison near discharge does not prove that chronology is unimportant for changing medication or allergy states.
- **Prediction metric ambiguity.** Section 4.2 and Table 6 describe macro-averaging, yet entries such as high accuracy with zero F1 do not match ordinary binary macro-F1 across both classes. Preserve the values as reported and verify the aggregation and implementation before reusing them as macro-F1 baselines.
- **Incomplete reproduction detail.** Final sample counts, patient separation, uncertainty estimates and some score aggregation are insufficiently explicit in the inspected reporting. The availability of scripts does not establish reproducibility without a run and a resolved protocol.
- **Filtering can remove useful longitudinal evidence.** As a thesis-design concern, excluding normal values could discard evidence of recovery, and deduplication could remove meaningful repetitions. This is a risk to test in our own cases, not a demonstrated failure of their preprocessing.
- **Transfer remains untested.** English real-world records, discharge writing and diagnosis prediction differ from Portuguese synthetic histories, allergy verification and medication-risk alerts. Ten paired summaries and an adapted judge do not establish physician benefit, prescribing safety or clinical deployment readiness.

## Implications for the thesis

The following are proposed research choices derived from the reading, not findings demonstrated by the paper.

Use this study to shape evaluation before selecting an architecture. A manageable comparison would hold synthetic patients, questions, reference answers and the generation model constant while comparing direct chronological context, text retrieval, and access to structured dated facts. Give approaches comparable underlying evidence and report their context budgets. Event extraction is an optional later ablation, whose benefit and errors should be measured rather than assumed.

For an answer at T, define both when an event occurred and when its documentation became available. Preserve source identifiers, status changes, explicit negatives and contradictions. Keep patient facts separate from external pharmacological knowledge and from the assistant's own summaries. Generated summaries should not silently replace the records used as evidence.

Five candidate questions for the [synthetic-data investigation](../investigations/001-longitudinal-data.md), linked to [CQ01-CQ03](../problem-statement.md):

1. Which medications were documented as active at T, and which had already been discontinued?
2. Was an allergy report confirmed or refuted by T, and which record supports that status?
3. If a treatment is discontinued and later restarted, does the answer reflect the correct interval?
4. If a note is recorded after T but describes an earlier event, is it correctly excluded from an answer restricted to information available at T?
5. When a later note contradicts an earlier one, does the assistant show the change and its evidence, while retaining uncertainty where the conflict remains unresolved?

Extend the [evaluation design](../evaluation.md) with reference labels for temporal status, future-information use, factual correctness, omissions and citation support. For risk alerts, examine precision and recall of the relevant class and explicit missing-information cases; aggregate accuracy alone is insufficient. Any new rubric or synthetic risk label still needs an agreed review process.

Open decisions for the supervisors: the allowed time horizon, the distinction between event and recording dates, whether retrospective reconstruction is a separate task, and who reviews reference answers. A next documentary step is to inspect a few synthetic trajectories for these fields and failure cases. No additional technical implementation is implied by this note.

## Further references

- [Croxford et al. (2025), Development and validation of the Provider Documentation Summarization Quality Instrument](https://pmc.ncbi.nlm.nih.gov/articles/PMC12089781/): examine the original PDSQI-9 dimensions and validation before adapting a physician-review rubric; an adaptation does not automatically inherit that validation.
- [P03, TIMER: temporal instruction modeling and evaluation for longitudinal clinical records](https://www.nature.com/articles/s41746-025-01965-9): investigate explicit temporal tasks and their evaluation, including whether any available synthetic material covers our candidate questions.
- [P05, Enabling Large Language Models to Generate Text with Citations](https://aclanthology.org/2023.emnlp-main.398/): develop a separate assessment of claim support and citation coverage instead of treating reference similarity as evidence quality.

## Earlier discovery provenance

Earlier exploratory export-membership checks remain in [Git provenance](../prisma/provenance.md). They supply no active selection count. The original discovery route and assisted reading status are not relabelled.

## Active direct-source traceability, clarified 17 October 2026

The **13 October** direct PubMed v0.2 pilot verified PMID [41399802](https://pubmed.ncbi.nlm.nih.gov/41399802/) and its DOI in corrected Q1; the [exact query and seed check](../prisma/README.md#direct-pubmed-v02-pilot-13-october-2026) preserve the execution evidence. This is retrieval verification, not a new search on 17 October, final inclusion or confirmation that the student read the article. The earlier exploratory membership remains provenance only. Continue through the active guide and record student reading separately; the source analysis and original access limits in this note are unchanged.


The [17 October complete direct run](../prisma/runs/2026-10-17/README.md) separately exported this article by PMID/DOI. This new run does not change the historical pilot date or the student reading status.
