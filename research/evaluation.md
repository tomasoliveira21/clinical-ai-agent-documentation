# Initial evaluation design

Proposal for discussion before implementation. The goal is to make the contribution measurable and identify the causes of errors. Results on synthetic data describe performance in that experimental environment; they do not establish clinical validity in real-world use.

## Candidate comparisons

| Condition | What it can investigate | Comparison considerations |
| --- | --- | --- |
| Rules over structured fields | Baseline for alerts relying on explicit facts | Define which questions this condition can answer |
| LLM with direct context | Simple baseline for textual and longitudinal questions | Ensure access to the same information and disclose truncation |
| Text-only RAG | Value of note retrieval | Keep the model and questions constant when comparing retrieval mechanisms |
| Text + structured queries + temporal handling | Main hypothesis about combining sources | Separate gains from additional information from gains due to the method |
| Dynamic tool selection by an agent | Possible benefit of orchestration | Add only when justified by a hypothesis and budget; compare with an equivalent fixed workflow |

These are options to choose from, not a requirement to implement five systems. An ablation changes one component at a time while keeping the remaining conditions comparable.

## Outcomes to measure separately

- **Extraction and chronology:** correctness of ingredients, negation, statuses, and dates; distinction between historical and current medication.
- **Retrieval:** proportion of reference evidence retrieved among the top k results, per question.
- **Response:** correctness and completeness of the requested facts.
- **Citations:** whether evidence supports each claim and whether relevant claims have support; an existing reference may not support the sentence.
- **Alerts:** TP/FP/TN/FN matrix, sensitivity, specificity, precision, and false alerts per case, reported separately for allergies and interactions. Define the unit in advance: scenario, prescription, or drug pair.
- **Uncertainty and cost:** abstentions, proportion of questions answered, latency, and cost per case. Do not automatically count an abstention as correct.

For binary alerts with a determinate reference label: sensitivity = TP/(TP+FN); specificity = TN/(TN+FP); precision = TP/(TP+FP). State denominators and handle undefined metrics when a class has no cases. Report confidence intervals and acknowledge uncertainty with small samples.

[Ragas](https://docs.ragas.io/en/latest/concepts/metrics/available_metrics/) provides retrieval, response, and tool-use metrics; some use LLMs as evaluators. Use them as a complement, with human checks of a sample. A faithfulness score does not directly measure sensitivity to medication risks.

## Future case construction

Start with 10–15 illustrative cases on paper to define the protocol. Abstract examples: old information that is still relevant; a medication subsequently discontinued; a refuted allergy; negation; contradictory notes; a pair covered by the knowledge base; an unknown ingredient; missing evidence. These examples are not clinical labels.

Separate positive cases, negatives supported by explicit assessment, and indeterminate cases. Do not use the absence of an interaction in the knowledge base to automatically label a case as safe. Confirm references and labels with the specialist support the supervisors consider appropriate.

The 50–100 scenarios suggested in the proposal may serve as an initial study, but adequacy depends on classes, variability, and desired precision. Do not treat that number as a guarantee of robustness.

## Avoiding circular evaluation

- Separate development and test sets by patient and control reuse of templates/scenarios. Near-identical notes in both sets can inflate results.
- For questions at date T, exclude information that only became available after T. Distinguish event date from recording date.
- Preserve structured reference facts when generating notes; check for omissions and facts added by the generator.
- Avoid using the same LLM as both the sole author and sole judge of cases. Review a sample independently.
- If the expected answer comes from the same knowledge base used by the system, state that the experiment measures retrieval and application of that source rather than independent clinical truth.
- Record model version, prompts, parameters, sources, splits, and results. Keep errors as well as averages.
