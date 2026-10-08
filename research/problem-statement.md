# Problem statement and initial clinical questions

Prepared on 22 September 2026 from the initial proposal and the student's clarification. This is a working research description for supervisor discussion.

## The problem in six sentences

Physicians need to review a patient's history and relevant medication information during a consultation.
The information they need may be spread across dated narrative notes and structured records, making its current meaning difficult to establish quickly.
This project investigates an assistant that retrieves and connects that evidence, answers history questions, and highlights potential allergy or drug interaction concerns for physician review.
All patient histories used to develop and evaluate the prototype will be synthetic, including any narrative notes derived from them.
The assistant should explain its answers using identifiable records, relevant dates, and pharmacological sources, while making missing or conflicting evidence visible.
The intended contribution is an evaluated form of physician assistance, with clinical interpretation and decisions remaining with the physician.

## Intended user and useful output

The primary user is a physician reviewing a history or a proposed prescription in a simulated consultation. A useful answer is concise, specific to the selected synthetic patient and date, and accompanied by evidence the physician can inspect. A potential risk alert should connect the relevant patient facts to a documented pharmacological source and identify uncertainty or missing context.

Success will initially mean correctness and traceability in controlled synthetic scenarios. Reduced consultation time or improved clinical outcomes would require separate evidence; neither is an established result of this project.

## Three questions the assistant should support

These are proposed tasks, not completed tests. No specific drug pair or clinical risk label has been assigned.

| ID | Physician's question | Evidence needed | What a useful response should contain |
| --- | --- | --- | --- |
| CQ01 | What medication was documented for this patient at date T, and which treatments had already been discontinued? | Dated medication events and notes, including their recording dates and statuses | A dated list, distinction between prescriptions and documented use, discontinued items identified separately, and citations. Information recorded after T must not be used for an as-of-T answer |
| CQ02 | Where was this patient's drug allergy recorded, and was that report subsequently confirmed or refuted? | Allergy records and relevant notes available by the consultation date | The recorded substance, reported reaction if present, verification history, and source records. Missing documentation must remain an unknown |
| CQ03 | What documented allergy or interaction concerns should I review before proceeding with this proposed medication? | Proposed medication, relevant patient history, medication status at the consultation date, and a versioned pharmacological source | Potential concerns with the patient evidence and knowledge source, or an explicit statement that the assessment is incomplete. A missing database entry must not be interpreted as proof of safety |

## Working boundaries and open decisions

Synthetic patient records are required. De-identified real records are not part of the prototype corpus. Real medical publications and pharmacological knowledge remain eligible sources of general evidence. Reading papers that use real clinical records does not change the project's data requirement.

The assistant supports physician review; it does not independently prescribe, change treatment, or make a clinical decision. The original proposal includes Portuguese notes; repository documentation remains in English. The exact note language variant, drug coverage, and process for reviewing reference answers are still to be agreed.

The immediate work is literature reading, source inspection, and evaluation design. Agent orchestration and technology choices will follow explicit hypotheses about their benefit.

## Scope options for discussion

**Option A, suggested initial focus:** querying synthetic longitudinal histories in Portuguese by combining notes, structured events, and time. Candidate question: does this combination improve factual correctness, evidence retrieval, and citations compared with text-only RAG?

**Option B, with a stronger safety focus:** evidence-based detection of a bounded set of allergies and drug interactions, comparing rules over structured data with LLM-assisted extraction and retrieval. Case selection and labels require explicit pharmacological sources and validation agreed with the supervisors.

The options can be combined, but one should be the main contribution. Generating Portuguese notes can be a means of evaluating the system; making it an additional contribution increases the validation effort.

Prioritising longitudinal queries as the main contribution would involve adjusting the original medication safety scope. This change should be discussed with the supervisors; the feasibility and evaluation emphasis of both components remain open during the review.

Related work already combines EHRs, retrieval, and temporal reasoning. The originality of the intended combination has not yet been established. See the [literature](literature.md).

## Questions guiding exploration

1. Which clinical questions require narrative notes, and which can be answered exactly from structured fields?
2. How should current medication, past medication, negated information, and uncertain allergies be represented?
3. Which synthetic data preserve identity, encounter sequences, and traceable evidence?
4. Which source provides usable interactions, and what information is missing for individual allergies?
5. What measurable improvement would justify an agent rather than a fixed workflow?
6. How can an answer containing citations be distinguished from one actually supported by those citations?

Specify the meaning of “hybrid”: (a) lexical + vector retrieval; (b) text + structured queries; (c) combination with pharmacological rules. These are distinct dimensions and do not all need to be introduced in the same experiment.

## Candidate research question

For a physician-assistance agent using synthetic longitudinal records, does combining narrative retrieval with structured and temporal evidence improve the correctness and traceability of history answers and medication risk alerts compared with task-appropriate text-only RAG and structured-rule baselines?

This question needs a bounded set of tasks and scenarios. It is a proposed direction, not a demonstrated claim of novelty.

## Links to the investigation

- [Initial proposal and interpretation](../docs/proposal/README.md)
- [Review protocol and questions](prisma/README.md#review-protocol)
- [MedRAG reading note](papers/P01-medrag.md)
- [Dataset investigation](investigations/001-longitudinal-data.md)
- [Evaluation design](evaluation.md)
