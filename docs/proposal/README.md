# Accepted formalization and initial proposal

## Accepted scope as reported on 13 October 2026

The [accepted formalization](accepted-formalization.md) records the submitted title, **An Evidence-Grounded Clinical Agent for Longitudinal Record Review and Medication Safety Using Synthetic Data**, and the original objectives, including bounded pharmacological checks. The [13 October synthesis](../../research/investigations/004-approved-scope-and-comparative-synthesis.md) connects those objectives to the initial research hypotheses.

## Working scope for the dissertation

The [18 November meeting](../meetings/2026-11-18-status.md) records the focus on medication and allergy tracking during the consultation, a bounded investigation of RDF/SPARQL and OWL, and pharmacological rules as future work. The [current problem statement](../../research/problem-statement.md) records the revised working title and questions. The [architecture](../architecture/README.md) shows the implementation adopted for the dissertation.

## Initial proposal baseline

The [English proposal](initial-proposal.en.md) preserves the content and structure of the initial project proposal. Keeping it in the repository makes the original objectives and timetable available when research leads to later decisions. It is a reference document, not evidence that its proposed tools or assumptions have been validated.

## Provenance

- Source supplied by the student: `Proposta de Projeto - Mestrado.docx`.
- Source language: Portuguese.
- English translation added: 22 September 2026.
- Original source SHA-256: `5ea3a461608f8bd5cd14f25046f7f2aecc7b08b664e59a92327664501322aa85`.
- The source document remains unchanged. This repository contains its English Markdown translation, without reproducing its page layout.

## Confirmed scope

The project uses synthetic patient histories and Portuguese clinical notes. The application presents the documented state and supporting sources for physician review. The [README](../../README.md#convenção-de-língua) describes the documentation language.

Patient histories used for development and evaluation are synthetic. Articles using real records can inform the literature review.

## Assumptions requiring follow-up

The translation retains the original claims so that later changes remain visible. The following points are qualifications to the proposal, not silent changes to its text:

| Initial proposal assumption | Current interpretation or follow-up |
| --- | --- |
| MIMIC-IV-Note and MTSamples are listed under sources without real data | MIMIC-IV-Note contains real, de-identified records and is excluded from the patient corpus. MTSamples has not been verified as entirely synthetic. See the [dataset assessment](../../research/datasets.md) and [PhysioNet source](https://physionet.org/content/mimic-iv-note/2.2/) |
| RxNorm, DrugBank, and openFDA can collectively supply the required knowledge | Their functions and access conditions differ. Follow the [pharmacological source assessment](../../research/pharmacological-sources.md) before choosing a source |
| The project will not require ethics committee applications | This is a statement in the original proposal, not an institutional determination. Confirm applicable requirements with the supervisors |
| An agent acts as a medication safety safeguard | The current role is to present documented medication and allergy status, evidence and uncertainty for physician review. Prescribing and clinical decisions remain with the physician |
| The listed tools and monthly timetable define the solution | Treat these as initial candidates and planning assumptions. Record later decisions separately |

Keep this translation stable as the initial baseline. Record changes to scope in meeting notes and update the working research documents, with links back to this proposal.
