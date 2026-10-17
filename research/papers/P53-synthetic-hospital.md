# P53 — Synthetic Hospital longitudinal EHR benchmark

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P53. Park, C., Chen, V., and Dettmers, T. (2026). *Synthetic Hospital: An Open, Verifiable, Physician-Validated Longitudinal EHR Benchmark*. arXiv:2609.30027v1, submitted 24 September 2026.
- **DOI or official URL:** [arXiv record](https://arxiv.org/abs/2609.30027); [paper PDF](https://arxiv.org/pdf/2609.30027); [released code/data](https://github.com/sparkcpark/synthetic_hospital); [data card](https://github.com/sparkcpark/synthetic_hospital/blob/main/DATA_CARD.md).
- **Year and publication:** 2026 preprint; peer review not verified.
- **Historical source-check status:** AI-assisted reading of the full paper's construction, evaluation and limitations sections and current author repository on 1 October 2026. Data files were **not downloaded or run**; independent licence, schema and critical verification pending. Zotero link pending.
- **Thesis question:** Can an openly released synthetic longitudinal EHR support evidence retrieval, clinical summarization and physician-assistance evaluation with traceable ground truth?
- **Review traceability:** Exploratory P53 under draft protocol v0.1. Provisional **high-priority dataset and core comparator candidate**; formal search, record/report/study IDs, eligibility decision and reviewer pending.
- **Query retrieval:** Web discovery following synthetic-EHR literature, not a verified Scopus export hit.
- **Extraction/appraisal:** Paper sections 3–6, Tables 2–4 and author repository README. Check release metadata and data card before citing dataset access in the dissertation.

## Problem and contribution

Many clinical benchmarks use isolated questions, whereas a physician must reconstruct a patient's state across encounters. Synthetic Hospital constructs a **fully synthetic, multi-encounter EHR benchmark** from public medical-education material, with source and ontology provenance for diagnoses, findings and relationships. It releases chart-like records, graph-derived labels and an EHR simulator for several tasks. This is particularly relevant to a thesis constrained to synthetic data: it offers a ready-made candidate corpus and an example of generating labels **before** rendering prose.

## Data and method

The paper reports **1,268 patients and 5,602 encounters** assembled from 5,602 source questions. It extracts and grounds diagnoses/findings in ICD-10-CM, SNOMED CT and LOINC, groups compatible cases into longitudinal patients, then uses Kimi 2.5 to render profiles, timelines and limited cross-encounter narrative. The underlying graph fixes patient state and task labels; rendering is downstream so the generator does not decide its own reference answers. Medication and problem lists are propagated by the pipeline, but the paper does **not** claim a medication-safety task or designed contradictions.

Patients are split without patient/source overlap: **800 train**, **200 public evaluation**, **268 held out** (paper §3.1). The author repository says both `patient_profiles.jsonl`/SQLite and an approximately **88 MB `benchmark_v1.3.db`** are committed/released, with chart sections, labels, graph and split identifiers. It also says original educational source files are *not* redistributed; reproducing the generation pipeline from scratch needs independently supplied source material and some terminology resources. Data availability therefore applies to the **finished synthetic benchmark**, not every upstream ingredient. The paper says held-out labels are scorer-only, but the current README says held-out reference labels are shipped for local scoring; verify the actual release before relying on a blind held-out evaluation. The repository claims synthetic data are redistributable; verify the data card and exact licence/attribution terms before copying any records into this thesis repository.

The benchmark tasks are longitudinal problem-list reconstruction, whole-patient and specialty-conditioned summarization, evidence retrieval ranked over chart sections, and imaging indication reconstruction. Its primary metrics include severity-weighted diagnosis F1, finding-level summary F1 and retrieval P@5/NDCG@10. A simulated EHR exposes FHIR-style resources and tool calls, but a reader can inspect released records without building an agent.

## Evaluation

For record-level realism, 10 physicians classified 5 real MIMIC records and 5 matched synthetic records, 100 judgements in total; they scored **53%** correct, close to 50% chance (paper §4.1). The real and synthetic charts were normalized into a common presentation. This small, harmonized study supports *plausibility of those sampled records*, not population representativeness, clinical correctness of every record or absence of privacy concerns in arbitrary synthetic pipelines.

On the 200-patient public split, 10 models were tested with task-specific locked prompts. Table 3's best longitudinal diagnosis severity-weighted F1 is **0.732** (Kimi 2.5); best whole-patient summary finding F1 is **0.550** (Opus 4.6); retrieval P@5 scores exceed 0.74 for all tested models. The seven-physician comparison uses only a **13-patient matched subset**; its averages should not be compared as if measured on the whole 200-patient model cohort. These are benchmark scores, not clinical intervention outcomes.

An agentic comparison on **100 public patients**, three models and one scaffold separates full-context single-turn use, full-context multi-turn use and self-retrieval. Table 4 reports that the agent loop usually harmed summarization/retrieval when evidence was already supplied, while self-retrieval helped the longitudinal diagnosis task for these models. This is strong motivation to test whether tool use actually adds value to the thesis task instead of presuming that an agent always beats a simpler retrieval-and-answer baseline.

## Limitations

**Acknowledged by authors:** Small record-level realism sample; education-derived rather than population-calibrated case mix; no explicit simulation of missing records, contradictions or documentation errors; graph labels are verifiable but not exhaustive; agentic findings are limited to three models, 100 patients and one scaffold (paper §6).

**Identified for this thesis:** The corpus is English and US-ontology/education oriented, so Portuguese clinical language and local medication guidance need separate validation. It lacks an explicit medication-risk decision task, current-versus-stopped prescription challenge, allergy change and dose-adjustment adjudication. A source-grounded synthetic chart can still contain plausible but inaccurate links; the paper reports accepted graph gaps and leaves false-positive graph relations to future work. Shared benchmark code/data may also create train/test leakage if examples or labels are placed in prompts; keep patient-level splits intact and log any adaptations. No clinical workflow or patient outcome benefit follows from model-only benchmark scores.

## Implications for the thesis

Prioritize a **read-only dataset feasibility review**: inspect the data card, licence, schema and a small sample of records, then determine whether a subset can support longitudinal evidence retrieval and source-linked summaries. If using it, keep its public/held-out/train split semantics and add separately authored synthetic medication events with independent clinical review; do not silently relabel the original benchmark as a medication-safety dataset. Compare a simple full-context/retrieval pipeline with an agent on the *same cases*, measuring evidence finding, temporal medication-state accuracy, missing facts, false alerts, provenance and cost. Its graph-first construction is a strong design pattern for the thesis's own synthetic vignettes.

## Further references

1. [P03 TIMER](P03-timer.md): real-EHR temporal task taxonomy; access and data conditions differ.
2. [P52 CKD benchmark](P52-ckd-medication-benchmark.md): synthetic medication safety tasks absent here.
3. [S01 NHS synthetic notes](S01-nhs-synthetic-clinical-notes.md): another synthetic longitudinal corpus candidate with different release conditions.

## Actual source-file check on 13 October 2026

The JSONL was downloaded and inspected in [Investigation 001](../investigations/001-longitudinal-data.md), superseding the earlier “not downloaded” status for that file only. It contains 1,268 patients/5,602 encounters; patients 1672–1674 were sampled. Patient 1672's encounter 6803 has a medication-prose/list contradiction. Static profile fields do not encode complete medication-state or allergy-verification histories.

The current author README/data card explicitly warn that raw simulator diagnosis tools expose reference labels; protected environment routes differ. Audit the actual route before a new experiment. The SQLite benchmark labels/splits, generation pipeline and clinical correctness remain unaudited here. No benchmark model run or student eligibility decision is claimed.
