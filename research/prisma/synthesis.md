# Evidence extraction and thesis positioning

Status: structure and preliminary synthesis from 66 AI-assisted notes (P01–P64, S01–S02), last updated 1 October 2026. This is not the final synthesis of a PRISMA-selected evidence set. Selection, source verification where needed, critical appraisal and student review remain pending.

The next four comparators sharpen the test design. [P56 clinical RAG versus long context](../papers/P56-clinical-rag-versus-long-context.md) finds that retrieval's value differs across imaging, antibiotic timelines and diagnosis and documents missing gold medication mentions; compare architecture conditions per task, including an evidence-oracle diagnostic. [P57 hindsight bias](../papers/P57-clinical-hindsight-bias.md) supports a strict consultation-time cutoff, while [P58 ChemoTimelines](../papers/P58-chemotimelines.md) separates note-level medication/time extraction from patient-level aggregation. [P59 ExpRAG](../papers/P59-exprag-discharge-qa.md) retrieves *other patients* for discharge decisions, a distinct condition that should never be conflated with evidence from the target patient's chart. Together they motivate synthetic cases with dated contradictions, stopped/restarted drugs, held-out future events and clinically similar but treatment-incompatible patients; these hypotheses need formal screening and empirical testing.

[P60 MedCache](../papers/P60-medcache.md) is a close temporal-agent comparator: its patient facts have event and availability times, validity intervals and provenance; its benchmark includes medication transitions and cross-specialty questions. The paper is a preprint using real MIMIC records and a trained, multi-component pipeline. Its main result and separate fixed-seed ablation should not be conflated. For this thesis, test the simpler as-of-time state representation and evidence cutoff first, then evaluate whether routing or multiple agents add value on synthetic cases.

[P61 MedAgentBench](../papers/P61-medagentbench.md) supplies an interactive EHR-agent benchmark and a valuable distinction between read-only queries and actions. Its patient profiles derive from de-identified real records, and the accessible manuscript conflicts on whether POST actions were executed or only checked. It should inform tool-call and time-window validation, not be presented as a fully synthetic corpus or evidence that a medication-support agent is clinically safe.

[P62 FHIR-AgentBench](../papers/P62-fhir-agentbench.md) adds a useful evaluation decomposition: gold resource IDs allow retrieval precision/recall to be measured independently from final-answer correctness, and empty-answer questions are retained. Its MIMIC-derived cases are real de-identified records, so the same labels and no-answer challenges should be recreated on synthetic histories rather than imported into the prototype.

[P63 dual-stream reconciliation](../papers/P63-dual-stream-reconciliation.md) addresses a close problem: newly reported medication use can disagree with an older structured record. Its isolated discrepancy detection falls from 84.4% to 70.8% when upstream memory extraction is included, illustrating why extraction and reconciliation need separate metrics. The study mixes real coaching transcripts with synthetic cases and uses generated severity labels, so only its design lessons—not the entire corpus or a safety-effect claim—transfer to this synthetic physician-support thesis.

[P64 AMREC](../papers/P64-amrec.md) is a close medication-list comparator: it distinguishes imported prescriptions from confirmed, corrected, stopped or newly reported use. The accessible source in this pass was limited to search-indexed medRxiv excerpts; its extraction and dialogue-test figures need full-text verification, and they do not demonstrate physician benefit or alert safety.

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

## Preliminary comparison of first-pass notes

Provisional roles below do not replace eligibility. Details and source locations are in the linked notes.

| Paper | Demonstrated task / contribution | Implication for our design | Boundary to preserve |
| --- | --- | --- | --- |
| [P01 MedRAG](../papers/P01-medrag.md) | Medical-knowledge retrieval and QA comparisons | Include appropriate retrieval baselines | Background candidate; not patient-history evidence |
| [P02 longitudinal summarization](../papers/P02-temporal-clinical-summarization.md) | Historical context, direct generation, RAG and event-extraction comparisons | Test the effect of history and representation rather than assuming more context helps | Task/data differ; retrospective access can differ from information available at T |
| [P03 TIMER](../papers/P03-timer.md) | Temporal instruction tuning and evaluation coverage | Design questions spanning multiple dates and evaluate their evidence | Temporal scores do not establish medication safety; patient provenance remains distinct from generated QA |
| [P04 EHRAgent](../papers/P04-ehragent.md) | Structured multi-table QA with code and execution feedback | Compare structured operations with narrative retrieval | Executable code is not a correct answer; memory/scoring protocols affect interpretation |
| [P05 ALCE](../papers/P05-alce.md) | General-domain cited-answer generation and separate correctness/citation metrics | Evaluate each clinical claim's answer correctness and source support separately | Background method only; its NLI metric and results are not validated for Portuguese patient histories |
| [P06 Synthea](../papers/P06-synthea.md) | Synthetic longitudinal EHR generation and early disease-module validation | Consider a versioned synthetic event backbone | Background data method; generation does not validate note quality, interactions or assistant performance |
| [P07 ACI-BENCH](../papers/P07-aci-bench.md) | Fictitious visit dialogue-to-note generation with source-alignment cleaning | Trace synthetic note claims to inputs and audit unsupported details | Encounter-level pairs, not linked multi-visit histories or physician QA |
| [P08 EHR-RAG](../papers/P08-ehr-rag.md) | Structured long-horizon EHR prediction with event/time-aware retrieval | Test time- and event-sensitive retrieval against simpler methods | Background prediction-only preprint; reporting inconsistencies require clarification |

Do not compare the papers' numerical scores directly: their tasks, data and metrics differ. Expand this matrix with all eligible studies, including systems that already address the proposed combination.

The additional first-pass notes sharpen four comparisons without changing formal eligibility: [P15 DrugEHRQA](../papers/P15-drugehrqa.md) and [P19 EHRCon](../papers/P19-ehrcon.md) motivate combined narrative/structured medication and consistency tasks; [P17 LongHealth](../papers/P17-longhealth.md), [P18 EHRNoteQA](../papers/P18-ehrnoteqa.md) and [P40 Lost in the Middle](../papers/P40-lost-in-the-middle.md) motivate long-history and evidence-position tests; [P25 DDI detection](../papers/P25-ddi-detection.md) and [P26 allergy reconciliation](../papers/P26-allergy-reconciliation.md) motivate positive, negative and changed-status safety cases; [P32 Synthea validity](../papers/P32-synthea-validity.md), [P35 Brazilian Portuguese extraction](../papers/P35-brazilian-portuguese-extraction.md) and [P36 European Portuguese benchmark](../papers/P36-european-portuguese-benchmark.md) constrain data and language claims. [P37 FActScore](../papers/P37-factscore.md), [P39 ARES](../papers/P39-ares.md) and [P41 Attribute or Abstain](../papers/P41-attribute-or-abstain.md) suggest separate checks of factual support, retrieval quality and justified abstention. These are design implications, not direct cross-paper effect estimates or evidence of clinical safety.

[S01 NHS synthetic notes](../papers/S01-nhs-synthetic-clinical-notes.md) is a promising longitudinal corpus candidate, subject to raw-file access and scenario-ground-truth checks; [S02 RAGAs](../papers/S02-ragas.md) offers three distinct evaluation dimensions but no clinical safety validation.

The newer close comparators narrow the thesis positioning. [P47 HELIOT](../papers/P47-heliot.md) already studies an LLM-based adverse-reaction decision-support system with synthetic cases, while [P50 pharmacist co-pilot](../papers/P50-medication-safety-copilot.md) tests a human-plus-model mode; neither accessible source establishes benefit for this exact physician-facing longitudinal synthetic workflow. [P52 synthetic CKD medication review](../papers/P52-ckd-medication-benchmark.md) shows that open-ended, context-dependent traps can reveal omissions hidden by simpler questions, but it is a non-peer-reviewed, model-only preprint. [P55 medication discontinuation](../papers/P55-medication-discontinuation.md) makes active/stopped/neither classification and end-to-end error propagation an explicit requirement. A defensible question is therefore whether **dated evidence retrieval plus medication-state reconstruction** helps a physician review synthetic longitudinal cases, with false alerts and unsupported claims measured separately; novelty remains to be tested against formal-search results.

For data and evaluation, [P53 Synthetic Hospital](../papers/P53-synthetic-hospital.md) is a candidate released synthetic longitudinal corpus with graph-linked references, while [P54 LongMedBench](../papers/P54-longmedbench.md) offers a real-data temporal task taxonomy, not directly reusable records. [P44 shared task](../papers/P44-archehr-qa-shared-task.md), [P48 dataset](../papers/P48-archehr-qa-dataset.md), and [P49 automated evaluation](../papers/P49-archehr-qa-automated-evaluation.md) form one ArchEHR-QA dataset family and should not be counted as independent datasets or evidence of individual-answer safety. [P51 RASTeR](../papers/P51-raster.md) motivates dated-distractor tests, but its general-domain, multi-call method has no clinical validation. Before choosing a corpus, inspect licences and sample charts; before choosing an architecture, compare simple full-context, retrieved-context and agent conditions on the same synthetic cases.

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
