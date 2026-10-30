# Synthetic data candidates for the accepted thesis

Decision updated **30 October 2026**; the file-inspection counts below remain the **13 October** snapshots. [Investigation 001](investigations/001-longitudinal-data.md) now records actual public file inspection, patient samples, hashes and limitations. Development/evaluation continue to require fully synthetic histories and Portuguese notes under the [accepted formalization](../docs/proposal/accepted-formalization.md).

## Direction accepted after the meeting

According to the student's [meeting report](../docs/meetings/2026-10-30-status.md), the supervisors accepted **Synthea events + NHS as a reference for note organisation + authored Portuguese notes**, with 2–3 cases to be reviewed through physicians before corpus construction. The [three review scenarios](clinical-scenarios/README.md) now provide that first draft. They are not yet instantiated Synthea patients or NHS-derived clinical histories.

Use NHS examples to inform document organisation, not as Portuguese terminology authority or as clinical facts to merge with Synthea patients. Synthetic Hospital remains an optional secondary comparator, not a required third input. No final cohort, local product mapping or clinical review is claimed.

## Current sample-based evidence

| Resource | Verified snapshot and role | Work needed for the thesis |
| --- | --- | --- |
| [Synthea CSV sample](https://synthetichealth.github.io/downloads.html) | Actual ZIP: 108 patients, 5,571 encounters, 3,850 medication rows and 105 allergy rows. Preferred structured backbone | Add checked Portuguese notes, separate availability time, verification states and a bounded local product/rule mapping. Interpret open and point-event intervals explicitly |
| [NHS synthetic notes, Silver](https://huggingface.co/datasets/NHSEDataScience/synthetic_clinical_notes) | Actual files: 50 distinct patients in 69 patient rows, 69 admissions and 1,602 notes. Reference for short-episode note organisation | Inspect examples for organisation; author PT notes from the chosen patient ledger. If reusing source rows/text, first resolve documented identity/date/encoding issues and terms |
| [Synthetic Hospital](https://github.com/sparkcpark/synthetic_hospital) | Actual JSONL: 1,268 patients and 5,602 encounters. Secondary multi-encounter retrieval comparator | Audit state/label availability, one observed medication contradiction, simulator label exposure, terminology terms and Portuguese adaptation. SQLite labels/splits not audited here |

The source code licences and data-use statements need to be recorded for the exact selected snapshots. Public availability and a software licence alone do not establish every data/terminology redistribution permission. The NHS card declares MIT; Synthetic Hospital's author data card includes separate terminology/source qualifications; the Synthea generator uses Apache-2.0. No corpus or upstream medical-education material was added to Git.

The accepted data direction is **Synthea plus an independently checked, controlled Portuguese scenario layer**, subject to final case/source choices and clinical review. It follows actual field suitability rather than the largest advertised corpus. Existing English corpora are useful references, but none inspected supplies a complete Portuguese longitudinal medication/allergy benchmark with independently reviewed labels.

## Additional references and exclusions

- [LongHealth](papers/P17-longhealth.md): physician-authored fictional longitudinal notes and QA; useful for patient isolation, chronology and missing-information tasks. New raw-file inspection remains pending.
- [ACI-BENCH](https://github.com/wyim/aci-bench): staged consultation dialogue/note pairs, not linked longitudinal patients. Prior documentary assessment; no new download in this pass.
- [Brazilian Portuguese anaphylaxis](https://huggingface.co/datasets/matos1012/brazilian-portuguese-anaphylaxis): only the documented synthetic subset is a possible language reference; no new file/composition audit or longitudinal safety-label validation.
- [MIMIC-IV-Note](https://physionet.org/content/mimic-iv-note/2.2/): real de-identified patient notes, excluded from the prototype corpus; relevant studies remain literature.
- MTSamples: fully synthetic provenance and current terms remain unverified; do not adopt as an eligible synthetic source.

## Acquisition and evaluation requirements

Use the URL/date/hash manifest in [Investigation 001](investigations/001-longitudinal-data.md), then pin a release/commit before experiments. Preserve patient and encounter IDs, event/effective time, recording/availability time, source passages, medication assertion type and allergy verification. Synthetic patients from different sources do not correspond and must not be joined as if they do.

Validate notes for changed dates, negation, ingredients, dose/route where used and added/omitted facts. Preserve source facts and authored scenario changes separately from narrative rendering. Split by patient and scenario family, and keep reference labels out of retrieval/agent tools. Synthetic plausibility and model benchmark scores do not independently validate medication safety.
