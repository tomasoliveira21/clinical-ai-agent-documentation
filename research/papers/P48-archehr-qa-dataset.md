# P48 — ArchEHR-QA dataset and baselines

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P48. Soni, S. and Demner-Fushman, D. (2026). *A Dataset for Addressing Patient’s Information Needs related to Clinical Course of Hospitalization*. **Scientific Data**. DOI 10.1038/s41597-026-06639-z. An earlier author manuscript was posted in 2025.
- **DOI or official URL:** [Journal DOI](https://doi.org/10.1038/s41597-026-06639-z); [full author manuscript PDF](https://arxiv.org/pdf/2506.04156); [PhysioNet dataset v1.3](https://www.physionet.org/content/archehr-qa-bionlp-task-2025/1.3/).
- **Year and publication:** 2026 peer-reviewed data paper; the full text consulted was the June 2025 author preprint and may differ from the journal version.
- **Historical source-check status:** AI-assisted first-pass reading of the full author PDF and final publication metadata on 1 October 2026. Journal page/PDF was not accessible through the research tool; final-version methods and tables need checking. No dataset download, reproduction or student review. Zotero link: pending.
- **Thesis question:** How should a patient-record QA benchmark link questions, clinical evidence, citations and human reference answers?
- **Review traceability:** Newly identified exploratory P48 under draft protocol v0.1. Provisional **core benchmark candidate**, separate report on the ArchEHR-QA dataset also used by [P44](P44-archehr-qa-shared-task.md). Formal source/run IDs, de-duplication, report/study linkage and eligibility pending. Do not count P44 and P48 automatically as two independent studies.
- **Query retrieval:** Official journal, author manuscript and PhysioNet pages identified outside a logged bibliographic search.
- **Extraction/appraisal:** Preprint methods/results below; check final journal version before formal extraction.

## Problem and contribution

ArchEHR-QA assembles real patient information needs with relevant hospital-record evidence and clinician answers. The author preprint describes **134 patient cases**: public health-forum questions paired with MIMIC-III/IV discharge summaries, clinician-interpreted questions, note sentences labelled *essential/supplementary/not relevant*, and clinician-written answers (abstract and Methods). It is a benchmark for **patient-facing** grounded answers, not a synthetic corpus or longitudinal physician decision-support system. The associated [P44 shared-task overview](P44-archehr-qa-shared-task.md) used a 120-case subset; these counts refer to different reports/scopes, not conflicting sample sizes.

## Data and method

Candidate health-forum posts are retrieved and paired with MIMIC clinical notes using terminology-expanded BM25; experts review the top candidate notes and minimally adjust posts to fit the selected note while preserving the information need (Methods/Data, PDF pp. 3–4). Authors and clinicians label important sentences, trim wholly irrelevant paragraphs, and write short reference answers. The preprint reports staged review of labels: clinician agreement with initial labels **77.1% (2653/3450)**; a later review agreed with modified labels **84.7% (2874/3450)** (Results, PDF p. 8). These are agreement-with-prior-label proportions at different passes, **not** an inter-rater kappa or proof of perfect ground truth.

The author manuscript benchmarks 34 development cases and **100 held-out cases** (80 ICU, 20 ED) (§Results). The data originate from real MIMIC records with controlled access; the PhysioNet page presently says **credentialed access**. They are not reusable as the thesis's fully synthetic evaluation patients. The dataset construction itself is useful as an annotation precedent.

## Evaluation

The authors compare a similarity-based heuristic with three prompting styles across Llama 3, Llama 4 and Mixtral: answer and cite together; **answer first, then add citations**; or use preselected evidence (§Methods, Figure 2). Formatting retries are allowed, and score dimensions include citation overlap with essential labels and textual/semantic similarity to clinician answers. On the held-out set, the preprint's Table 3 reports the answer-first Llama 4 as **42.3% composite overall**, **51.8% essential-only micro citation F1** and **32.7% answer relevance**. These are internally defined scores, not physician safety or clinical correctness percentages. The paper reports that evidence-first retrieval underperformed in this particular setup; that result depends on its evidence-selection heuristic and does not prove evidence selection is generally harmful.

The manual error analysis is particularly important: a generated answer can cite a **relevant** sentence yet misstate what happened, omit a key procedure, or hallucinate a rationale (Discussion, PDF pp. 14–15). Thus citation-label F1 and sentence-level entailment are different outcomes. The note also gives an example concerning a medication taper omitted despite being in the record. The study's composite score is not directly comparable to the shared-task's later reconciled score in P44.

## Limitations

**Discussed by the authors:** The small benchmark leaves substantial error; automatic citation/relevance measures are incomplete, and manual inspection finds unsupported or contradictory answer content (Discussion). The paper recommends more nuanced answer-quality evaluation.

**Identified for this thesis:** Pairing a public forum question with a different patient's MIMIC note creates a curated question-record relationship, not a naturally occurring patient-record pair. Excerpt trimming simplifies long-history retrieval. Real English clinical records, patient-facing questions and discharge episodes do not transfer directly to synthetic European Portuguese physician assistance. Labels do not encode as-of-time medication/allergy status or structured table contradictions. The final 2026 journal article must be checked against the 2025 author manuscript before formal numerical citation.

## Implications for the thesis

Use the annotation design, not the real source data: synthetic physician questions can carry **gold answer facts plus sentence/structured-event evidence IDs**. Keep evidence selection metrics, claim-to-source entailment and clinical answer correctness separate. Add versioned patient states, negative evidence and explicit information cutoff dates; do not score a citation as correct merely because the sentence is topically relevant. Link P44 and P48 as reports about one dataset family in the PRISMA log after formal retrieval/deduplication.

## Further references

1. [P44 shared-task overview](P44-archehr-qa-shared-task.md): 120-case competition subset and reconciled leaderboard.
2. [P05 ALCE](P05-alce.md): general-domain separation of answer and citation quality.
3. [P46 ASTRID](P46-astrid.md): clinically situated evaluation beyond citation overlap.
