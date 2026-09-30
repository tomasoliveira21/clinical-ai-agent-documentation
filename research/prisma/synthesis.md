# Evidence extraction and thesis positioning

Status: structure and preliminary synthesis from five AI-assisted notes, last updated 30 September 2026. This is not the final synthesis of a PRISMA-selected evidence set. Selection, full-text verification and student review remain pending.

## Extraction fields for each eligible study

Use the [paper template](../papers/TEMPLATE.md), adding evidence locations for these fields. `Not reported`, `not applicable` and `not checked` are different values; none should silently become `absent`.

| Dimension | What to extract |
| --- | --- |
| Identity and provenance | Study/report IDs, P/S alias, run/source route, DOI, versions, publication status, eligibility decision |
| Task and intended user | Patient-history QA, summarization, reconciliation or another task; physician assistance versus autonomous decision-making |
| Data | Source, real/de-identified/synthetic provenance, language, patient/encounter/question counts, availability and reuse constraints |
| Evidence inputs | Narrative notes, structured fields, external knowledge, modality boundaries and what each comparator can access |
| Method | Retrieval, structured tools, direct context, tuning, agent planning, memory and preprocessing |
| Time and clinical status | Event versus recording time, consultation cutoff, active/discontinued/refuted information, contradictions |
| Comparisons | Baselines, matching of models/data/budgets, development/test separation, label feedback and contamination risks |
| Outcomes | Answer quality, temporal correctness, source support, missing-information handling, clinician assessment, cost/latency |
| Uncertainty and appraisal | Metric definitions, confidence/repetition, sample size, robustness, code/data availability, reporting limitations |
| Interpretation | Author claims versus demonstrated findings versus our inference; applicability and contrary evidence |

## Preliminary comparison of work already read

Provisional roles below do not replace eligibility. Details and source locations are in the linked notes.

| Paper | Demonstrated task / contribution | Implication for our design | Boundary to preserve |
| --- | --- | --- | --- |
| [P01 MedRAG](../papers/P01-medrag.md) | Medical-knowledge retrieval and QA comparisons | Include appropriate retrieval baselines | Background candidate; not patient-history evidence |
| [P02 longitudinal summarization](../papers/P02-temporal-clinical-summarization.md) | Historical context, direct generation, RAG and event-extraction comparisons | Test the effect of history and representation rather than assuming more context helps | Task/data differ; retrospective access can differ from information available at T |
| [P03 TIMER](../papers/P03-timer.md) | Temporal instruction tuning and evaluation coverage | Design questions spanning multiple dates and evaluate their evidence | Temporal scores do not establish medication safety; patient provenance remains distinct from generated QA |
| [P04 EHRAgent](../papers/P04-ehragent.md) | Structured multi-table QA with code and execution feedback | Compare structured operations with narrative retrieval | Executable code is not a correct answer; memory/scoring protocols affect interpretation |
| [P05 ALCE](../papers/P05-alce.md) | General-domain cited-answer generation and separate correctness/citation metrics | Evaluate each clinical claim's answer correctness and source support separately | Background method only; its NLI metric and results are not validated for Portuguese patient histories |

Do not compare the papers' numerical scores directly: their tasks, data and metrics differ. Expand this matrix with all eligible studies, including systems that already address the proposed combination.

## From evidence to a defensible research question

| Candidate issue | Current basis | Evidence still needed | Possible test, if justified |
| --- | --- | --- | --- |
| Narrative and structured evidence may complement each other | P02/P04 address different representations and task settings | Closest combined approaches and matched comparisons; read P15/P19 and other formal-search candidates | Hold synthetic facts/questions/model constant; compare text retrieval, structured tools and combined access |
| Dates and changing status can affect an answer | P02/P03 motivate temporal boundaries and multi-event questions | Evidence on medication discontinuation, allergy confirmation/refutation and timestamp provenance | Cases at explicit T with event and recording dates and known expected status |
| Fluent or executable outputs may still lack support | P01/P04 and P05's general-domain citation evaluation motivate separate checks | Comparable clinical source-support and abstention evaluations, including negative cases | Score facts, citations, temporal status and missing-information handling separately |
| Transfer to synthetic Portuguese histories is uncertain | It is a project constraint, not an established literature gap | Data-generation validity, language-specific work and closest controlled evaluations | Bound claims to reviewed synthetic scenarios; test language/data effects explicitly where feasible |

These are hypotheses to investigate. A failure to retrieve a paper is not proof that no such work exists. A different dataset/language alone does not prove novelty, and synthetic performance does not establish clinical effectiveness.

## Writing the resulting review

Write the methodology chapter from the protocol, executed queries, criteria and reconciled flow. Write the state-of-the-art chapter from task-based comparisons and appraisals, not a sequence of isolated paper summaries.

For each proposed gap, use this chain: **closest studies and source pages -> what they actually evaluate -> remaining uncertainty relevant to our scope -> bounded research question -> comparison and measures that could answer it**. Record evidence that weakens the proposed gap and revise the project if the combination has already been adequately studied.

Keep a claim ledger as the evidence develops:

| Claim ID | Proposed statement | Supporting/contradicting study IDs + pages | Type: finding / author limitation / inference | Confidence and unresolved check | Consequence for thesis scope |
| --- | --- | --- | --- | --- | --- |

The final included set and completed appraisal are still pending. The existing analyses can be reused after traceability and eligibility checks; no rewrite of their scientific content is required merely to adopt this workflow.
