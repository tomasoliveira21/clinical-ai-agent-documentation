# Accepted formalization and initial proposal

## Accepted scope as reported on 13 October 2026

The [accepted formalization](accepted-formalization.md) is the current scope reference. Preserve its title, **An Evidence-Grounded Clinical Agent for Longitudinal Record Review and Medication Safety Using Synthetic Data**, and its objectives: literature systematisation; dated medication/allergy information and provenance; investigation of RDF/OWL/SPARQL and clinical terminologies; synthetic Portuguese histories and checked cases; a prototype with narrative/structured access and bounded pharmacological checks; controlled comparisons; evaluation; and a scientific article.

Selecting clinical cases, data sources and ablations operationalises that accepted scope. It does not authorise dropping medication safety, Portuguese notes or the semantic investigation. The [13 October synthesis](../../research/investigations/004-approved-scope-and-comparative-synthesis.md) connects the accepted objectives to research hypotheses.

## Initial proposal baseline

The [English proposal](initial-proposal.en.md) preserves the content and structure of the initial project proposal. Keeping it in the repository makes the original objectives and timetable available when research leads to later decisions. It is a reference document, not evidence that its proposed tools or assumptions have been validated.

## Provenance

- Source supplied by the student: `Proposta de Projeto - Mestrado.docx`.
- Source language: Portuguese.
- English translation added: 22 September 2026.
- Original source SHA-256: `5ea3a461608f8bd5cd14f25046f7f2aecc7b08b664e59a92327664501322aa85`.
- The source document remains unchanged. This repository contains its English Markdown translation, without reproducing its page layout.

## Confirmed scope

The student confirmed that the project uses synthetic patient data and that the intended agent assists physicians. The [problem statement](../../research/problem-statement.md) expresses that scope and gives three example questions. Repository documentation is in English; the proposal's use of Portuguese clinical notes is a separate language requirement for the research data.

Patient histories used for development and evaluation must be synthetic. Published medical knowledge can still supply the pharmacological evidence. Articles using real records can inform the literature review without bringing those records into the project.

## Assumptions requiring follow-up

The translation retains the original claims so that later changes remain visible. The following points are qualifications to the proposal, not silent changes to its text:

| Initial proposal assumption | Current interpretation or follow-up |
| --- | --- |
| MIMIC-IV-Note and MTSamples are listed under sources without real data | MIMIC-IV-Note contains real, de-identified records and is excluded from the patient corpus. MTSamples has not been verified as entirely synthetic. See the [dataset assessment](../../research/datasets.md) and [PhysioNet source](https://physionet.org/content/mimic-iv-note/2.2/) |
| RxNorm, DrugBank, and openFDA can collectively supply the required knowledge | Their functions and access conditions differ. Follow the [pharmacological source assessment](../../research/pharmacological-sources.md) before choosing a source |
| The project will not require ethics committee applications | This is a statement in the original proposal, not an institutional determination. Confirm applicable requirements with the supervisors |
| An agent acts as a medication safety safeguard | The current intended role is to present evidence and possible risks for physician review; prescribing and clinical decisions remain with the physician |
| The listed tools and monthly timetable define the solution | Treat these as initial candidates and planning assumptions. Record later decisions separately |

Keep this translation stable as the initial baseline. Record changes to scope in meeting notes and update the working research documents, with links back to this proposal.
