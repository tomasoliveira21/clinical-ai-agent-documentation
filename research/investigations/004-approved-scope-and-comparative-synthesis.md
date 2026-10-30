# Investigation 004: Comparisons within the accepted thesis scope

- Date: 13 October 2026.
- Question: which research hypotheses and comparisons operationalise the accepted thesis without changing its topic?
- Status: accepted-document reconciliation and targeted evidence synthesis completed; student critical reading, final review eligibility and experimental results remain separate work.
- Workflow clarification, 17 October 2026: this source-linked assisted synthesis remains a starting point. The [direct-search review guide](../prisma/README.md) governs current selection and student reading; no tool-export processing or personal reading count is required/inferred. Discovery provenance and earlier source-access limits remain preserved.
- Scope authority: [accepted formalization](../../docs/proposal/accepted-formalization.md). The student reported acceptance and explicitly required preservation of the topic.

## Operational update — 30 October 2026

The student's [meeting report](../../docs/meetings/2026-10-30-status.md) accepts the Synthea/NHS/PT direction and specifies optional pre-consultation use plus main live-consultation support, physician review and HL7 export. The [architecture](../architecture.md) and [three scenarios for medical review](../clinical-scenarios/README.md) concretise that workflow. This does not change the accepted title or constitute a new literature synthesis, executed model comparison or clinical validation.

## Decision and scope

Retain the accepted title: **An Evidence-Grounded Clinical Agent for Longitudinal Record Review and Medication Safety Using Synthetic Data**. Retain physician assistance, fully synthetic longitudinal patient histories, Portuguese notes, medication/allergy concerns, inspectable evidence, semantic-technology investigation, controlled comparisons, a demonstration interface and a scientific article. Selecting a bounded case set makes these objectives testable; it does not replace medication safety with a general summarisation project.

The operational research question is: **On fully synthetic longitudinal histories with Portuguese notes, does combining narrative retrieval, structured medication/allergy evidence and temporal-state handling improve the correctness, temporal consistency and evidence support of physician-facing answers and bounded medication alerts over task-appropriate narrative and structured/rule baselines?**

This operationalises the accepted problem and objectives. It is not a demonstrated novelty claim. RDF/OWL/SPARQL must be investigated because they are explicitly in the formalization. Their adoption, and the complexity of agent orchestration, must follow requirements and comparisons rather than precede them.

## Evidence method and reading depth

Reused the existing source-located P02, P03, P04, P15, P17, P36 and P53 analyses. On 13 October, inspected author/publisher material for DrugEHRQA and EHRAgent, TIMER's article, MIRA, temporal multimodal alignment, HPO/MCP, PAUSE's released architecture, and the newly recovered longitudinal-journey article. Retrieved SAFE-AI's original journal XML and inspected Methods, Results, Discussion and Tables 1–4. Audited actual synthetic files separately in [Investigation 001](001-longitudinal-data.md).

Fresh publisher-page inspection does not imply a complete appendix/code audit. PAUSE's original preprint was unavailable through the browsing route in this pass; its previously checked results retain the access qualifications in [Investigation 003](003-primary-source-checks.md). No models were run, no real patient records were acquired, and no student reading or inclusion decision is inferred from these agent-assisted checks. A separate [six-query RDF/SPARQL feasibility pilot](../design-considerations.md#executed-rdf-and-sparql-feasibility-pilot-on-13-october) compared the same authored facts and provenance with plain structured lookup; outputs matched, without testing OWL reasoning or clinical advantage.

## Comparative evidence matrix

| Study and source | Evidence/task examined | Comparison or representation | Boundary relevant to this thesis | Consequence |
| --- | --- | --- | --- | --- |
| [P02 longitudinal summarisation](../papers/P02-temporal-clinical-summarization.md) | Prior source-checked note: discharge/daily summaries and prediction | Direct context, retrieval and intermediate event extraction | Gains depend on task/model; retrospective future context differs from consultation-time access | Test temporal state directly and preserve an available-at-T boundary |
| [P03 TIMER](https://www.nature.com/articles/s41746-025-01965-9) | Time-aware instruction tuning and longitudinal evaluation | Timestamp-linked training/evaluation | Temporal benchmark performance does not establish allergy or interaction detection | Reuse task distinctions; do not make fine-tuning a prerequisite |
| [P04 EHRAgent](https://aclanthology.org/2024.emnlp-main.1245/) | Natural-language questions over multiple EHR tables | Generated/executed code with error feedback | Execution and memory protocols differ from cited narrative answers | Use structured operations as a serious comparator; inspect answer correctness separately |
| [P15 DrugEHRQA](https://aclanthology.org/2022.lrec-1.117/) | Medication-related table and note QA | Dataset labels reconcile sources using predefined preferences | Source preference is a labelling choice, not universal active-medication truth | Keep orders and reported use separate; explicitly expose conflicts |
| [P17 LongHealth](../papers/P17-longhealth.md) | Long fictional histories, sorting, patient distractors and missing information | Long-context multiple-choice QA | Fictional notes do not supply a structured medication-safety reference | Add patient isolation and abstention cases; score open answers separately |
| [SAFE-AI journal](https://journals.plos.org/digitalhealth/article?id=10.1371/journal.pdig.0001174) | Defined epinephrine safety events in real EMS charts | Extraction plus computational graph and explicit execution | Narrow domain; numerical reporting requires reconciliation | Compare LLM-extracted facts with reference facts while applying the same rules |
| [MIRA](https://www.nature.com/articles/s41586-026-10675-5) | Medication reconciliation and broader clinical actions in an EHR sandbox | Agent using structured tools and clinical terminologies | Real case simulations and autonomous actions differ from assisted synthetic review | The mere existence of a medication-aware agent is not the thesis contribution |
| [Text Knows What, Tables Know When](https://arxiv.org/html/2605.15168v1) | Temporal alignment of narrative events and structured rows | Text extraction followed by structured temporal anchoring | Preprint; timestamp reconstruction differs from status-at-T and allergy verification | Test dated evidence access with a matched temporal ablation |
| [PAUSE released architecture](https://github.com/amagais/pause-agents) | ICU-to-ward briefs from CLIF and notes | Specialised agents, deterministic checks and a review interface | Preprint/code; no matched fixed-workflow superiority established here | Borrow inspectable checks and provenance, not the entire agent topology |
| [HPO/MCP](https://pmc.ncbi.nlm.nih.gov/articles/PMC13232345/) | Phenotype extraction with ontology tools | Tools versus internal model knowledge | Four synthetic genetics notes; repeated runs are not independent patients | Isolate terminology/tool access and report patients separately from repetitions |
| [P36 Portuguese benchmark](../papers/P36-european-portuguese-benchmark.md) | European Portuguese entity extraction | Targeted encoder versus selected local LLMs | Real reports and NER scores differ from synthetic longitudinal QA | Measure Portuguese extraction/status errors separately from answer quality |
| [Computable longitudinal patient journeys](https://www.nature.com/articles/s41591-026-04695-x) | Newly retrieved article: extraction, change tracking and graph-based longitudinal analysis | Structured/narrative integration under investigator oversight | Cohort/treatment-response analysis does not establish performance on our physician-facing questions | Assess as a close comparator using the original publication; retain the historical discovery record and avoid duplicate identification |

The matrix compares capabilities and limitations. Numerical results from different tasks and denominators are not pooled into an architecture ranking. Earlier paper-note verification dates remain in the linked notes.

## What the comparison supports

Complementary evidence, explicit dates and inspectable rule execution are justified experimental choices. Their combined advantage in the accepted synthetic Portuguese setting remains a hypothesis. Close systems already combine several of these capabilities, so a defensible contribution is a reproducible, discriminative evaluation of the defined workflow and its components.

Novelty needs to be assessed against the final included literature. Portuguese localisation and synthetic data define applicability and experimental control; neither alone demonstrates originality. Report evidence that weakens the proposed contribution, especially successful combined approaches.

| Hypothesis | Controlled comparison | Primary measurement | Evidence that would weaken it |
| --- | --- | --- | --- |
| H1: combined evidence improves answers on complementary-source cases | Narrative-only, structured-only where answerable, combined access; same underlying cases/model | Required facts correctly answered and supported | Direct context or a simpler condition performs equally well with comparable access |
| H2: explicit temporal state reduces outdated answers/alerts | Combined access with and without temporal-state reconstruction, both enforcing the same available-at-T cutoff | State-at-T correctness and historical false alerts | No gain, or gains explained only by extra evidence/compute |
| H3: typed terminology/provenance improves mapping and inspection | Plain structured representation versus a small semantic representation using the same facts/rules | Identifier mapping, evidence support, query equivalence and maintenance effort | Same performance at greater complexity without a useful inspectability gain |
| H4: tool selection has a benefit on mixed questions | Equivalent fixed workflow versus agent tool selection, matched permitted tools and budget | End-to-end correctness, cost and latency | Extra calls add errors/cost without improvement |

H1/H2 are the primary experimental questions. H3 is the required semantic investigation. H4 is a secondary comparison if feasible; an agent loop is not assumed to improve performance.

## Portuguese applicability and data decision

Use [Portuguese workflow and knowledge sources](002-semantic-medication-sources.md) to define requirements and bounded rule evidence. Use the [sample-based dataset assessment](001-longitudinal-data.md) to select the synthetic backbone. Do not silently import US brands, unversioned foreign interaction labels or retrospective profile facts into Portuguese consultation-time scenarios.

The current recommendation is a Synthea event backbone supplemented by independently authored event/availability annotations and checked Portuguese notes. This is a feasibility recommendation, not a generated/validated final corpus. Synthetic Hospital is a secondary longitudinal retrieval comparator; NHS Silver is useful for note styles and short episode sequences.

## Writing and article preparation

Draft the state of the art around record QA/reconciliation, temporal state, terminology/rules, Portuguese applicability, and evaluation/traceability. For each proposed contribution, connect the closest studies, the remaining uncertainty, the controlled comparison and the outcome measure. Keep screening/PRISMA methodology separate from scientific synthesis.

The accepted article objective should be supported by a reusable experiment description, model/source versions, patient-level splits, an error taxonomy and a reproducibility package. Venue selection and submission follow results; no article findings or publication commitment are invented during research.

## Remaining decisions and completion boundary

- Supervisors: select the bounded medication/clinical scenario coverage and confirm the expected extent of the RDF/OWL/SPARQL investigation within the accepted objectives.
- Supervisors/domain support: identify who can independently check Portuguese narratives, clinical rule interpretation and expected outputs; access to a clinician is not assumed.
- Student: critically read the prioritised original publications and record actual reading depth and eligibility in the direct-search guide. The historical tool collection is not a mandatory reading backlog.
- Before experiments: version the selected sources/mappings, review the scenario answers in [evaluation](../evaluation.md), freeze patient/family splits and define the primary outcome.

Completed in this investigation: scope mapping, comparative synthesis, hypotheses and a writing/evaluation direction. Outstanding: comprehensive literature appraisal, clinical adjudication, final corpus production and measured experiments. These are subsequent research stages rather than results claimed here.
