# S01 — Longitudinal synthetic clinical notes (NHS England)

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** S01. Poulett, W., Waterhouse, A., Wallace, B., Kynoch, S., Imaz Blanco, A., Spence, M., and Pearson, J. (2026). *A Pipeline for Generating Longitudinal Synthetic Clinical Notes Using Large Language Models*. arXiv:2606.26879v2.
- **DOI or official URL:** [arXiv paper](https://arxiv.org/abs/2606.26879); [full HTML](https://arxiv.org/html/2606.26879v2); [project repository](https://github.com/nhsengland/synthetic_clinical_notes); [dataset card](https://huggingface.co/datasets/NHSEDataScience/synthetic_clinical_notes).
- **Year and publication:** 2026 preprint (v2 dated 26 June 2026); peer-review status not established.
- **Historical source-check status:** AI-assisted first-pass reading of the full HTML paper and public resource pages on 1 October 2026. No raw data downloaded, code executed, patient sample independently inspected, or student review completed. Zotero link: pending.
- **Thesis question:** Can one obtain entirely synthetic, linked narrative and structured patient histories suitable for evaluating a physician-assistance agent?
- **Review traceability:** Supplementary exploratory seed under draft protocol v0.1; source/run record, report/study IDs and formal eligibility decision pending. Provisional **background/data candidate**. This reading note is not a PRISMA inclusion decision.
- **Query retrieval:** No verified Scopus or other bibliographic export match; earlier exploratory reference.
- **Extraction/appraisal:** Data provenance, generation, validation, outcome and transfer limits below. Code/data availability is linked but has not been independently tested.

## Problem and contribution

The authors address the lack of shareable, linked hospital documentation for developing and testing clinical AI. They propose a modular pipeline that starts with synthetic patient attributes, generates a hospital journey, writes one note for each event, then validates and augments notes. Their released Silver dataset has **70 synthetic patients**, approximately **20–50 notes each**, including **50 adult and 20 paediatric cases** (abstract and §§2.1–2.4). It is a dataset-generation contribution, not an evaluation of a physician-assistance agent.

The paper explicitly distinguishes planned Bronze, Silver and Gold levels: **only Silver was released at the paper's stated time**, and Silver lacks clinician review of each released record; Gold is described as a future clinician-validated level (§2.1). Do not describe the released sample as Gold or clinically validated.

## Data and method

The authors state that no real patient data enter the pipeline (§8). They use an NHS adaptation of Synthea for initial synthetic demographics, not Synthea's full disease-course generator. Admission reasons are sampled from a curated list, while GPT-4o produces patient details, admissions, timestamped event journeys and clinical notes (§§4.1–4.4). The journey spans hospital admission to just before discharge. Each note receives patient data plus earlier events; synthetic clinician personas vary writing style. LLM validators may revise journeys or notes; abbreviations and typos add documentation noise (§§4.3–4.5). The three released CSV tables are `patients`, `admissions` and `synthetic_clinical_notes` (§2.4).

The [Hugging Face dataset card](https://huggingface.co/datasets/NHSEDataScience/synthetic_clinical_notes) currently labels the dataset English and MIT, but its web preview reports `DatasetGenerationCastError`: the platform attempts to combine CSV files with different schemas. This is a *viewer/load-configuration issue*, not proof the raw files cannot be downloaded. Verify the three files individually, their licence details and joins before adopting the corpus. The public [repository README](https://github.com/nhsengland/synthetic_clinical_notes) says pipeline execution currently depends on Foundry-specific functions that need adaptation outside that platform; code reuse should therefore be separately tested.

## Evaluation

The paper describes readability metrics; LLM-judge scores of fluency, groundedness and relevance on 1–5 scales; a temporal-order check that merely verifies each patient's note timestamps are nondecreasing; and iterative feedback from clinicians (§5). Its clinician-feedback table lists problems found and prompt changes, such as absent red-flag documentation, verbosity and unrealistic note structure. The paper does **not** present a controlled agent-QA baseline or demonstrate the accuracy of medication-status or drug-interaction labels. A timestamp-order check cannot detect a note that describes a clinically impossible transition or an incorrect medication state.

The development process repeatedly changes prompts after clinician review (§5.4), so the results describe an iteratively refined generation pipeline. A patient-level held-out validation of downstream physician-assistance questions is not reported in the sections examined. Quantified inter-rater agreement for clinical realism was not identified. These are omissions relevant to our corpus choice, not evidence that every generated note is erroneous.

## Limitations

**Acknowledged by the authors (§§7–8):** More complex courses, conflicting initial/final diagnoses, complications, richer persona tracking and improved event templates remain future work. Synthetic data can underrepresent rare cases, flatten real-world complexity, amplify biases and contain hallucinated symptoms, tests, timestamps or patient states. Gold clinician review was planned, not completed in the released Silver version.

**Identified for this thesis:** The released data are English and NHS hospital-specific; direct European Portuguese transfer requires translation or separate generation with checks. Notes and metadata may not encode all medication administration, stop/start dates, allergy confirmation/refutation or interaction ground truth needed for the thesis. The same LLM family generating and validating content may share blind spots. The current Hugging Face preview failure requires a raw-file access check. None of these points establish clinical unsafety of a proposed assistant; they delimit what this corpus alone can prove.

## Implications for the thesis

Treat this dataset as a strong **candidate backbone for realistic multi-note synthetic patient journeys**, potentially complemented by a small, expert-specified set of medication and allergy scenarios with explicit dated ground truth. Compare its data model with [P06 Synthea](P06-synthea.md) and [P32 Synthea validity](P32-synthea-validity.md): S01 adds narrative continuity, but its Synthea component provides initial patients rather than full longitudinal medical history. Before selection, inspect one complete patient across the three raw tables, verify joins and chronology, audit note-to-event fidelity, and identify whether medication/allergy transitions are represented. Preserve patient-level splits if any model-development experiment uses the corpus. Do not use the paper's source-generation validation as a proxy for assistant accuracy.

## Further references

1. [P06 Synthea](P06-synthea.md): alternative event backbone and provenance comparison.
2. [P32 Synthea validity](P32-synthea-validity.md): independent caution about assuming synthetic-data realism.
3. [P07 ACI-BENCH](P07-aci-bench.md): note-generation faithfulness, with different encounter-level scope.

## Actual Silver file check on 13 October 2026

The three CSV files were downloaded and parsed in [Investigation 001](../investigations/001-longitudinal-data.md). The inspected snapshot contains 69 patient rows but 50 distinct person IDs, 69 admissions and 1,602 notes. These empirical file counts supersede earlier approximate dataset-card counts for this snapshot. Three distinct patient samples span days/weeks; separate creation/ingestion/update timestamps exist, but dedicated structured medication/allergy state tables were not found in these CSV schemas.

Age/date discrepancies and possible encoding markers are documented with source hashes and IDs. The corpus is useful as a short-episode documentation reference, not a validated Portuguese longitudinal medication-risk benchmark. Clinical/language checking and final eligibility remain separate.
