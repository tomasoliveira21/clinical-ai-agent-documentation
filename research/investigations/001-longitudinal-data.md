# Investigation 001: Sample-based feasibility of synthetic longitudinal data

- Updated: 13 October 2026.
- Question: which released synthetic source can support the accepted Portuguese longitudinal medication/allergy experiment?
- Status: documentary comparison and actual file/schema inspection completed for three candidates; final corpus creation and clinical/language validation remain subsequent work.
- Decision: prioritise Synthea as a structured event backbone plus explicitly authored availability/state annotations and checked Portuguese notes. Use Synthetic Hospital as a secondary narrative/retrieval comparator and NHS Silver for short episode documentation. None is a ready-made validated Portuguese medication-safety benchmark.

## Decision update — 30 October 2026

The student [reports supervisor acceptance](../../docs/meetings/2026-10-30-status.md) of Synthea as the event backbone, NHS synthetic notes as a documentation-organisation reference, and independently checked Portuguese cases. [V01–V03](../clinical-scenarios/README.md) are authored drafts for medical review, not generated Synthea histories. Synthetic Hospital remains a secondary optional comparator. Corpus construction, clinical review and snapshot/terms selection remain outstanding; the 13 October observations below are preserved.

## Acquisition and reproducible inspection

Retrieved public synthetic files on 13 October 2026. Parsed CSV with the Python standard library and JSONL as JSON. Counted rows and distinct identifiers, inspected relevant field names, checked NHS note-to-patient/admission references, and examined three distinct patients per source. Selection was deterministic: first three lexicographically sorted Synthea IDs with a medication-category allergy, first three sorted distinct NHS person IDs, and first three numeric Synthetic Hospital patient IDs. This purposive feasibility sample is not a random clinical-quality estimate.

Downloaded files remain outside the Git repository in temporary research storage. Their exact URL/hash manifest is below. No real patient data, models or dataset-generation pipelines were used.

| File/source | Actual file contents | SHA-256 |
| --- | --- | --- |
| [Synthea current CSV ZIP](https://synthetichealth.github.io/synthea-sample-data/downloads/latest/synthea_sample_data_csv_latest.zip) | 108 patient rows; 5,571 encounters; 3,850 medication rows; 105 allergy rows | `d61417b551e5b0997c33851b339c157421751f0ea68c18ea686ceb1850907c35` |
| [NHS Silver patients](https://huggingface.co/datasets/NHSEDataScience/synthetic_clinical_notes/resolve/main/silver/patients.csv) | 69 rows, 50 distinct `person_id` values | `881daa1907b150545f96f3c0d6af1ae8363b0a81a56e14a80b55c49dcdb89853` |
| [NHS Silver admissions](https://huggingface.co/datasets/NHSEDataScience/synthetic_clinical_notes/resolve/main/silver/admissions.csv) | 69 admission rows/IDs, linked to 50 patients | `dbd6744ee99cddbcf67593939b10b405d8984a049a2ceeb5fd7b8250e62ad3fb` |
| [NHS Silver notes](https://huggingface.co/datasets/NHSEDataScience/synthetic_clinical_notes/resolve/main/silver/synthetic_clinical_notes.csv) | 1,602 rows/distinct `clinical_note_id` values | `2b33c63308c3dcdb6542d23b926acc570c235215eacc6975ac8b5879fca43299` |
| [Synthetic Hospital profiles](https://raw.githubusercontent.com/sparkcpark/synthetic_hospital/main/patient_profiles.jsonl) | 1,268 patients and 5,602 nested encounters | `9c7a17296273ead0d212e27abbd45dd3000cf02f4404012a26420d29751a2a30` |

URLs containing `latest` or `main` are mutable. These hashes identify the inspected snapshots, not every future release. Before experiments, obtain a release/commit identifier and preserve the approved local source snapshot and terms.

## Synthea observations

`medications.csv` contains `PATIENT`, `ENCOUNTER`, `START`, `STOP`, `CODE` and `DESCRIPTION`. `allergies.csv` adds code system, type/category, reaction codes/descriptions and severities. Medication rows can be linked to encounters and patient rows. Ingredient/strength text is not a complete typed dose, route and frequency schedule, and `DISPENSES` is not evidence of actual patient adherence.

The inspected export has 268 medication rows with blank `STOP`, 995 with equal start/stop timestamps, and none with stop earlier than start by ISO timestamp comparison. Equal timestamps need an explicit point-event/administration interpretation; do not count them as a long-running active prescription. An open interval establishes the generator's record convention, not independently confirmed current use. Of 105 allergy rows, 76 are environmental, 19 food and 10 medication-category entries.

The CSV schema has no separate recording/availability timestamp or allergy `verificationStatus`. Stopping an allergy row must not automatically be interpreted as clinical refutation. Add independently defined synthetic availability events and verification annotations for those test families, or separately audit a FHIR export before claiming native support.

| Sample patient ID | Encounters / medication / allergy rows | Encounter-date span | Observed evidence |
| --- | --- | --- | --- |
| `3099d813-4f5c-fc43-31d8-7bba5dc84bed` | 28 / 11 / 3 | 2020-08-14 to 2026-08-07 | A dated 2020 cefuroxime course has start/stop and an encounter link; a 2021 Penicillin V allergy has a reaction/severity |
| `31f368d9-3fdc-a15f-ccdc-fafa74a860e9` | 59 / 8 / 4 | 1981-11-15 to 2025-02-06 | Open-ended historical astemizole record and a stopped ibuprofen course; aspirin allergy lacks a reaction value |
| `45f3a7b6-d706-f174-d043-16814aa127ed` | 26 / 9 / 5 | 2019-02-24 to 2026-06-08 | A stopped amoxicillin course precedes later allergy records; no CSV verification history explains their relationship |

These are file observations, not claims that a source prescription or allergy pattern is clinically appropriate in Portugal. In particular, historical US medication names must not be adopted as current Portuguese prescribing practice.

## NHS Silver observations

The retrieved files differ from the earlier approximately 70-patient description. There are 50 distinct patient IDs: 31 have one admission and 19 have two. Duplicate patient rows must be reconciled by ID and attributes, without treating them as separate patients. Every inspected note's `person_id` and `admission_id` exists in the corresponding files; this verifies these links, not all semantic consistency.

Notes contain `creation_timestamp`, `ingest_timestamp` and `updt_dt_tm`. They permit an availability-time investigation, but are not interchangeable with the clinical event dates mentioned in prose. No dedicated structured medication/allergy event tables or verified medication-risk labels were found in the three CSV schemas. Medication and allergy information is in English note text.

| Distinct sample person ID | Notes / admissions | Note creation span | Endpoint note IDs |
| --- | --- | --- | --- |
| `028998ee-babc-4096-9b28-001bc2f9a84e` | 15 / 1 | 2026-01-07 08:45 to 2026-01-09 09:30 | `1dc36480-1654-4efd-bbdb-466761571fbf`; `9409c381-f184-4c83-98ad-3bcfb9ac95cd` |
| `04df53ea-55c1-48d9-84a1-1f15c133b29b` | 66 / 2 | 2026-01-01 07:30 to 2026-01-08 09:00 | `69182e9a-6174-40ea-ad5a-3249ea5febdd`; `cad721a3-787b-435c-ac39-a0587bd2e204` |
| `05192757-942f-460d-b4ff-004ec39cc5ee` | 46 / 2 | 2025-12-21 10:00 to 2026-01-05 16:00 | `6a563594-681e-4700-ae37-a31b76c83fe5`; `6fced75a-9a32-43d2-9700-18785318d9c4` |

The sampled histories cover approximately 2, 7 and 15 days, not demonstrated multi-year follow-up. In all three samples, the declared patient age is two years lower than the age calculated from birth date at the first note date. Separately, 128 notes contain `Â` or `Ã` markers indicative of possible encoding artefacts; this marker count is not a comprehensive encoding diagnosis. Keep these discrepancies visible rather than silently repairing source files.

## Synthetic Hospital observations

Profiles are JSON strings inside JSONL objects, with `home_medications`, allergy strings and chronic conditions; encounters contain `encounter_id`, `encounter_date`, `encounter_order`, `note_text` and generation metadata. The first three numeric patient IDs are 1672, 1673 and 1674, each with eight encounters. Their date spans are respectively 2020-01-15 to 2022-04-15, 2020-01-15 to 2023-03-15, and 2020-01-15 to 2020-09-15.

Patient 1672, encounter 6803 (2022-04-15), describes a prenatal vitamin as the only medication but also lists enalapril, carvedilol, metformin, sertraline and that vitamin under home medications. This is a directly observed inconsistency in one sampled note, not a corpus-wide error rate. Static profile medications and allergy strings do not independently encode start/stop/restart, verification or recording time.

The [author data card](https://raw.githubusercontent.com/sparkcpark/synthetic_hospital/main/DATA_CARD.md) and [README](https://github.com/sparkcpark/synthetic_hospital) explicitly describe diagnosis-label exposure in raw simulator tools. The authors distinguish protected environment endpoints from that route. Do not use raw diagnosis tools/reference tables as patient evidence in an agent benchmark. The benchmark SQLite file, task labels and split membership were not downloaded/audited in this pass; JSONL inspection alone does not validate its ground truth or every licensing assertion.

## Recommendation for the accepted experiment

| Requirement | Synthea CSV | NHS Silver | Synthetic Hospital JSONL |
| --- | --- | --- | --- |
| Linked dated structured medication/allergy events | Best starting point, with identified schema gaps | Not supplied as separate event tables | Mostly static profile fields and dated notes |
| Existing narrative histories | Not supplied in this CSV sample | English, short episode sequences | English, multi-encounter histories |
| Independent state/availability labels for our cases | Must author and check missing dimensions | Must construct and independently check | Must construct and independently check |
| Portuguese product/rule applicability | Needs DCI/product mapping and local sources | Needs localisation | Needs localisation |
| Suggested role | Primary event backbone | Documentation-style and short-history reference | Secondary longitudinal retrieval comparator |

Create a controlled annotation layer before rendering Portuguese narratives. Keep original synthetic rows, authored scenario changes, expected state and note evidence distinguishable. Cases about contradictory sources should retain both assertions and label the expected uncertainty, rather than rewrite the source until it agrees with a preferred answer.

Before a final data decision: pin versions/terms; select the bounded adult scenarios and Portuguese product mappings; check each generated/translated note against its reference events; obtain independent review of case answers and rules; and freeze patient/scenario-family splits. [LongHealth](../papers/P17-longhealth.md) remains an additional fictional QA-design reference, but its released cases were not newly audited here.
