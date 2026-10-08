# Research design considerations

Status: provisional questions for investigation, not an approved architecture or implementation backlog. Consolidated on 28 September 2026 to keep the repository focused on the literature review and thesis research.

## Evidence and responsibilities

Distinguish patient facts, external pharmacological knowledge and the assistant's response. A history answer or alert should identify its evidence and the time it refers to. The physician retains responsibility for clinical interpretation and decisions.

## Alternatives to compare through research

- Which questions can be answered with structured operations, and which require narrative retrieval?
- How should conflicting sources be combined without assuming one is always correct?
- Which rules can be stated explicitly, and which tasks benefit from a language model?
- What should happen when information is missing or a medication is not covered by a knowledge source?
- Is a fixed workflow sufficient, or does dynamic tool selection offer a measurable advantage?

Candidate technologies mentioned in the initial proposal remain examples, not selections. Record an actual design choice only after documenting the question, alternatives, supporting studies, rationale, consequences and conditions for revisiting it. Link decisions to the [review synthesis](prisma/README.md#evidence-synthesis), [investigations](investigations/README.md) and [evaluation design](evaluation.md).

## Behaviours to evaluate later

For a question about medication at date T, a proposed answer uses only information available by T, distinguishes a prescription from documented use, reports status and cites the supporting records. If information is insufficient, it states the uncertainty. This is a proposed evaluation scenario, not an implemented or validated behaviour.

Scenarios include medication discontinued before T, a refuted allergy, negation, contradictory notes, a medication absent from the knowledge base and a question without supporting evidence. Define user goal, inputs, expected output, evidence, failure cases and acceptance criteria for each scenario when the experimental scope is agreed. Do not invent success thresholds merely to complete a template.
