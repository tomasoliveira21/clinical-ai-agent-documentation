# Problem statement within the accepted thesis

Updated 30 October 2026 against the [accepted formalization](../docs/proposal/accepted-formalization.md). The student explicitly requires preservation of the accepted topic. The initial proposal remains a historical baseline in [docs/proposal](../docs/proposal/README.md).

## Accepted topic and contribution to investigate

**An Evidence-Grounded Clinical Agent for Longitudinal Record Review and Medication Safety Using Synthetic Data** investigates physician assistance using complementary clinical evidence. A medication-related question may require narrative notes, structured prescriptions or reported use, dates, allergy verification and external medication knowledge. The system must show the evidence behind answers and bounded concerns while identifying missing or conflicting information.

Development and evaluation use fully synthetic patient histories, including Portuguese narrative notes. Real-record studies remain eligible literature; their patient data do not become prototype inputs. Clinical interpretation and decisions remain with the physician. Experimental performance concerns the tested synthetic setting.

## Operational workflow after the meeting

The student reports supervisor agreement on two modules: **optional pre-consultation history summary/Q&A** and **main live-consultation support**. In the latter, consultation extraction and history retrieval run in parallel, followed by temporal reconciliation, bounded medication/allergy checks, progressive physician-facing output, physician review and HL7 export. The [architecture](architecture.md) specifies this proposal; the [meeting record](../docs/meetings/2026-10-30-status.md) separates reported decisions from technical choices.

The Synthea/NHS/PT data direction was accepted, conditional on preparing cases for medical review. [V01–V03](clinical-scenarios/README.md) are three new review stories, not a validated corpus. Live input adds stream/extraction/latency evaluation, while retaining the medication/allergy research question below. Autonomous diagnosis, disease probabilities and online reinforcement learning are outside the first prototype.

## Operational research question

On fully synthetic longitudinal histories with Portuguese notes, does combining narrative retrieval, structured medication/allergy evidence and temporal-state handling improve the correctness, temporal consistency and evidence support of physician-facing answers and bounded medication alerts over task-appropriate narrative and structured/rule baselines?

This question concretises the accepted problem. Medication safety is retained as an evaluated task, rather than replaced by general summarisation. A small, explicitly sourced clinical rule set bounds the first experiment. The [comparative synthesis](investigations/004-approved-scope-and-comparative-synthesis.md) documents the evidence and hypotheses, including contrary evidence and close systems.

## Clinical questions and useful output

| ID | Physician's question | Required evidence | Expected response |
| --- | --- | --- | --- |
| CQ01 | What medication was documented at date T, and what had been stopped or restarted? | Dated prescriptions, use reports and state-change events known by T | Ingredient/product, documented state, relevant dates, evidence IDs and uncertainty; separate prescribed from reported use |
| CQ02 | Where was a drug allergy recorded, and was it confirmed, refuted or left uncertain by T? | Allergy assertions, verification/retraction records and notes available by T | Substance, reaction where documented, verification chronology and sources; missing documentation remains unknown |
| CQ03 | Which documented allergy or interaction concerns require review for this proposed medication? | Proposed medication, dated patient state, product/ingredient mappings and a versioned rule source | Bounded concern or incomplete assessment, with patient evidence and source section; distinguish contraindication, precaution and unknown coverage |

The main outcomes are correctness, temporal consistency and traceability across these questions. Physician time savings, usability and clinical outcomes require their own evaluation and are not inferred from synthetic answer accuracy.

## Portuguese context and bounded case coverage

Use the [Portuguese-source investigation](investigations/002-semantic-medication-sources.md) for reconciliation requirements, allergy recording, terminology and product-specific evidence. Start with adult, simulated medication review and a small number of documented interactions/allergy situations. Medication identities should use DCI and verified Portuguese/EU product evidence; US brands and codes require explicit mapping rather than automatic transfer.

European Portuguese is the working localisation target, following the student's requested Portuguese context. Preserve that as a data/design choice and have terminology and narratives checked before experiment freeze. The accepted document requires Portuguese, but does not itself stipulate a particular Portuguese variant.

## Research questions and hypotheses

1. Which questions require complementary notes and structured facts, and when is a structured lookup sufficient?
2. Does explicit start/stop/restart and allergy-verification state improve answers and reduce outdated alerts?
3. Can RDF/OWL/SPARQL or terminology/tool support improve mapping, provenance, inspectability or maintenance compared with a simpler representation of the same facts and rules?
4. Does agent tool selection improve the chosen tasks over an equivalent fixed workflow with the same tools and budget?
5. Which Portuguese sources and synthetic-data limitations constrain coverage and reference-answer checking?

The first two questions define the primary matched comparisons. The semantic investigation remains an accepted objective. Agent orchestration is evaluated where feasible; no architecture or model is assumed optimal.

## Information semantics to establish before implementation

Distinguish event/effective time from the time evidence becomes available. For a simulated consultation at T, exclude later-available records from all compared conditions. A retrospective question that intentionally uses later evidence is a different task and must be labelled separately.

Keep prescription, dispensing, administration and reported use as different assertions. Do not resolve conflicts by universally preferring tables or the most recent note. An allergy statement, intolerance, absent record and explicitly refuted allergy have different meanings. The [information model](design-considerations.md) and [case protocol](evaluation.md) define the proposed operational conventions.

“Hybrid” may mean lexical/vector retrieval, narrative/structured access or pharmacological rules. Here the primary hypothesis is complementary narrative/structured evidence with temporal state; lexical/vector retrieval is a separate possible implementation choice.

## Deliverables and outstanding validation

The accepted work includes a research prototype, demonstration interface, checked synthetic cases, knowledge-source configuration, evaluation scripts, error analysis and a scientific article. Research documentation can be completed before implementation; it does not establish measured results.

Outstanding decisions concern the final bounded clinical coverage, independent checking of narratives/rules, source/version selection and the exact semantic comparison. They refine the accepted objectives without reopening the thesis title. No target paper count, model brand or preferred architecture establishes a research contribution by itself.
