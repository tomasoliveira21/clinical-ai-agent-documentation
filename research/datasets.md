# Candidate datasets for the thesis

Documentation checked on 22 September 2026. The complete datasets have not been downloaded or audited. Size and licence information below comes from the linked pages. “Available online”, “de-identified”, and “synthetic” are not equivalent.

## Exploration priorities

| Resource | Content and language | Access and declared licence | Usefulness and limitations |
| --- | --- | --- | --- |
| **[Synthea](https://synthetichealth.github.io/downloads.html)** | Structured synthetic trajectories; FHIR, CSV, and C-CDA formats; primarily US context and English descriptions | Official public samples of 100 patients, described as usable without restrictions. The [software](https://github.com/synthetichealth/synthea) is Apache-2.0; distinguish the generator licence from data terms | Leading candidate for chronology, medications, and allergies. Field and scenario coverage must be checked. Portuguese notes require additional work |
| **[NHS England synthetic_clinical_notes](https://huggingface.co/datasets/NHSEDataScience/synthetic_clinical_notes)** | 70 synthetic patients, approximately 20–50 notes per patient; English; CSV files for patients, admissions, and timestamped notes | Public; MIT declared in the dataset card | Good candidate for exploring temporal retrieval within admissions. The Silver version lacks clinical review of each note; do not assume a multi-year history. The card reports encoding issues, and the viewer shows a mixed-schema error |
| **[ACI-BENCH](https://github.com/wyim/aci-bench)** | 207 pairs of staged consultation dialogue and visit notes; English | Public; CC BY 4.0 in the repository | Useful for clinical language and note faithfulness. It is not a longitudinal cohort. Scenario construction drew on clinical experience and the study of real encounters; do not describe the process as entirely detached from real-world observation |
| **[Brazilian Portuguese Anaphylaxis](https://huggingface.co/datasets/matos1012/brazilian-portuguese-anaphylaxis)**, only `source=synthetic` | The card reports 75 fictional notes written by allergists in Brazilian Portuguese; anaphylaxis classification | CC BY 4.0 declared; verify files and composition before use | Optional resource for Portuguese clinical language. The full corpus mixes sources, including real/adapted material; only the synthetic subset is a candidate. No longitudinal follow-up or DDI labels; Brazilian Portuguese is not equivalent to European Portuguese |

This search did not identify a ready-made dataset satisfying all requirements: fully synthetic patients, longitudinal follow-up, European Portuguese notes, associated structured data, and reviewed allergy and interaction labels. This describes the search outcome, not proof that such a dataset does not exist.

## Sources in the proposal that need reconsideration

**[MIMIC-IV-Note](https://physionet.org/content/mimic-iv-note/2.2/)** contains real, de-identified notes. Access requires credentialing, training, and a data use agreement; it does not meet an exclusively synthetic corpus requirement. Papers using it remain relevant to the literature review.

**MTSamples:** this search could not confirm from the original source that the corpus is fully synthetic or establish its current licence. Do not classify it as an open synthetic source without that verification. Labels on Hugging Face or Kaggle copies do not establish data provenance or usage rights.

## Recommendation for this phase

Inspect Synthea and NHS samples separately. Then select a primary source and an alternative according to the approved scope. If notes are generated from events, retain those events as a reference and check whether the text adds, omits, or changes facts. Translation also requires checking dates, negation, medications, and dosages.

For each version used later, record the URL, date, version/commit identifier, licence, required fields, acquisition method, and limitations. Store this metadata in Git; the corpora themselves do not need to be in the repository.
