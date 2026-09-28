# Investigation 001: Initial selection of longitudinal data

Status: documentary screening completed; data inspection pending.

Question: which source allows exploration of synthetic histories without immediately building a note generator?

## Available evidence

The [dataset comparison](../datasets.md) identifies two priority options: one for structured trajectories and another for existing temporal notes. Documentation was consulted; the complete datasets have not been downloaded, processed, or validated.

## Provisional recommendation

Explore Synthea samples to understand structured events and NHS samples to understand sequential notes. Evaluate the sources separately: their patients do not correspond across datasets.

For the final dataset, consider Synthea with Portuguese notes derived from its own events, if the validation effort is acceptable. This remains a data-design hypothesis for evaluation.

## Proposed manual inspection to complete the investigation

Select 3–5 patients per source and build a simple timeline without a pipeline:

- Patient, encounter, and evidence identifiers.
- Event date and recording date, where available.
- Medication: start, end, status, and distinction between prescription and documented use.
- Allergies: substance, verification, and source.
- Narrative note linked to the event, if available.
- Missing, contradictory, or indeterminate information.

Then answer: is the time span sufficient? Are the required fields actually present? Is there evidence for safety questions? How much work is needed for European Portuguese? The result should be a one-page recommendation with examples and limitations.
