# Existing reference seed register

Started on 28 September 2026 and extended on 1 October: **64 numbered references (P01-P64) and two supplementary references (S01-S02)**. This inventory preserves earlier exploratory work. It is not a PRISMA search result, a formal screening decision or an included-study count. All formal retrieval and eligibility statuses remain **pending**.

Full citations and links remain in [the bibliography](../literature.md). S01/S02 identify the two supplementary references in the bibliography. P numbers are stable citation aliases; formal source records, reports and studies receive separate IDs in the [screening log](screening-log.md).

**Core candidate** means provisionally close to the protocol's patient-record task/method criteria. **Background candidate** supplies foundations, data, knowledge resources or evaluation methods. **Uncertain** needs task clarification. These assignments use the existing bibliography/notes, not a new full-text screening round. The conceptual query/route column indicates a place to investigate, not a verified hit or an instruction to include the paper. Every source, including familiar seeds, must meet the same criteria.

| ID | Provisional role | Conceptual query/route to investigate | Rationale / next check |
| --- | --- | --- | --- |
| P01 | Background candidate | Q0 / BG-R | MedRAG evaluates retrieval for medical knowledge QA. Preserve its completed note for retrieval baselines; its task is not patient-history QA. Do not broaden the core question solely to include it. |
| P02 | Core candidate | Q1 / Q2-T | Directly compares LLM approaches on evolving patient records, including narrative and structured evidence. Extract longitudinal summarization results separately from diagnosis prediction and distinguish retrospective access from as-of-time answering. |
| P03 | Core candidate | Q1 / Q2-T | Direct patient-timeline instruction tuning and temporal QA evaluation. Relevant even without RAG; a mandatory RAG term would unnecessarily miss this approach. Generated questions do not make its source patients fully synthetic. |
| P04 | Core candidate | Q1 | Agent/tool-based question answering over structured EHRs is a direct comparator for one component of the proposed assistant. Narrative input should not be mandatory if structured-only comparators are part of the research question. |
| P05 | Background candidate | BG-E | ALCE provides general-domain answer/citation evaluation; retain as an assessment method, not evidence of clinical history performance. |
| P06 | Background candidate | BG-D | Synthea establishes synthetic trajectory generation; it informs corpus construction, not the effectiveness of an LLM history assistant. |
| P07 | Background candidate | BG-D | Aci-bench addresses visit-note generation from dialogue; the present description does not establish multi-visit patient-history reasoning. |
| P08 | Background candidate | BG-R / Q1 pilot sensitivity check | Full-text first pass confirms four prediction-only tasks, outside current C1; retain event/time-aware retrieval as methodological background. Formal eligibility remains pending actual source/run and student decision. |
| P09 | Background candidate | BG-R | Foundational general-purpose RAG method; no patient-record task in the repository description. |
| P10 | Background candidate | Q0 / BG-R | Almanac addresses clinical knowledge QA and medical-source retrieval. Retain for clinical RAG evaluation; do not equate knowledge questions with patient-record queries. |
| P11 | Background candidate | BG-R | MedCPT is a biomedical retriever/reranker resource; performance on literature retrieval does not establish patient-note retrieval performance. |
| P12 | Uncertain | Q1 or BG-R; unresolved | Medical Graph RAG may be a close patient-document/evidence comparator, but the current note does not establish the patient-history input and evaluation task sufficiently. Check the full text before assigning its final review role. |
| P13 | Background candidate | BG-R | Self-RAG supplies a general retrieval/critique method rather than a demonstrated EHR application. |
| P14 | Background candidate | BG-R | ReAct supplies agent/tool-use foundations; its original evaluation is not clinical. |
| P15 | Core candidate | Q1 / Q2-M | DrugEHRQA is a directly relevant benchmark for medication questions spanning notes and structured records. Eligibility requires the protocol to admit task/benchmark papers, not just new LLM systems. |
| P16 | Core candidate | Q1 | EHRSQL is a directly relevant benchmark for structured patient-record questions, temporal expressions and unanswerable questions. Preserve its benchmark role separately from agent effectiveness studies. |
| P17 | Core candidate | Q1 / Q2-T | LongHealth evaluates QA over long clinical documents with fictional physician-authored cases. Inspect cross-document/temporal requirements and synthetic provenance during full reading. |
| P18 | Core candidate | Q1 / Q2-T | EHRNoteQA requires reasoning across multiple discharge summaries for one patient; its task is close to longitudinal record QA. Real MIMIC data affects prototype reuse, not literature eligibility. |
| P19 | Core candidate | Q1 | EHRCon addresses consistency across narrative notes and structured tables, a direct benchmark concern for the hybrid-record approach. Label its task as consistency checking rather than full physician-assistant QA. |
| P20 | Core candidate | Q1 / citation search | Patient-record QA benchmark from 2018 may satisfy the evaluated-benchmark criterion. Q1 deliberately includes question answering without requiring an LLM; verify C2/C3 and template-generalization limitations. |
| P21 | Background candidate | Citation search / temporal background | Clinical temporal-relation annotation/evaluation supplies concepts and measurement methods; its 2013 publication predates the proposed core period. |
| P22 | Background candidate | Citation search / temporal background | ConText provides clinical negation, experiencer and temporal-status handling. Retain as a clinical NLP baseline/precedent; its 2009 publication predates the proposed core period. |
| P23 | Background candidate | BG-M | MALADE studies RAG/agents for pharmacovigilance associations. It informs the external drug-knowledge component, but the described task is not individualized history-based medication assessment. |
| P24 | Uncertain | BG-M; check patient task | DrugGPT covers pharmacological model collaboration, but the repository does not establish individualized EHR input. Check whether it belongs in the core patient-record review or the drug-knowledge background. |
| P25 | Uncertain | BG-M; check patient task | LLM detection of interactions in pharmacovigilance reports is close to the safety question. Verify whether the evaluated unit is a patient's medication/history scenario or a more general textual interaction task. |
| P26 | Uncertain | BG-M / possible supplementary core route | Allergy reconciliation is directly relevant, but confirm whether the evaluated method meets C2. Lack of an LLM alone is not an exclusion reason; assess the retrieval/tool-assisted task and methods in the full report. |
| P27 | Background candidate | BG-M / resource lookup | DrugBank describes a pharmacological knowledge resource; it does not evaluate the proposed patient-record assistant and its historical licence/version is not current access evidence. |
| P28 | Background candidate | Resource/citation lookup | RxNorm provides medication normalization terminology; it is not an interaction checker or assistant evaluation. |
| P29 | Background candidate | BG-M | The DDI corpus supports interaction extraction from text. Relation extraction differs from assessment of individual risk using a dated record. |
| P30 | Background candidate | BG-M | Medication-alert overrides supply clinical motivation and alert-relevance concerns, rather than comparative LLM evidence. |
| P31 | Background candidate | BG-D | Asclepius informs clinical model/data preparation. Case-report-derived synthetic notes must be distinguished from entirely simulated longitudinal patients. |
| P32 | Background candidate | BG-D | Synthea validation informs assumptions and realism checks for the thesis corpus; it is not assistant-performance evidence. |
| P33 | Background candidate | BG-D | TriMedPrompt concerns note synthesis, a corpus-generation task. Its use of real source notes is a separate provenance issue for prototype reuse. |
| P34 | Background candidate | BG-D | Synthetic-EHR quality/bias analysis informs data validation rather than the central history-question task. |
| P35 | Background candidate | BG-P | Portuguese clinical extraction informs language transfer and entity extraction. The described task is narrower than longitudinal QA and uses Brazilian Portuguese. |
| P36 | Background candidate | BG-P | European Portuguese entity-extraction comparison is useful language/method context; its small study does not establish history-answering effectiveness. |
| P37 | Background candidate | BG-E | FActScore offers general-domain claim-support evaluation requiring clinical adaptation. |
| P38 | Background candidate | BG-E | RAGTruth provides general RAG hallucination data/methods, not direct patient-history validation. |
| P39 | Background candidate | BG-E | ARES offers general RAG evaluation methods; its role is assessment methodology. |
| P40 | Background candidate | BG-R / BG-E | Lost in the Middle motivates evidence-position tests. General long-context findings are not direct patient-record findings. |
| P41 | Background candidate | BG-E | Attribute or Abstain informs long-document citation and abstention tests; its benchmark is described as general-domain. |
| P42 | Uncertain | Q1; confirm task | Clinical LLM summarization can be a close comparator if it combines relevant record evidence. Check whether the evaluated inputs/tasks match the review's history-synthesis scope, rather than assuming longitudinal coverage from the title. |
| P43 | Uncertain | Q1; confirm task | Clinical decision-making with record data may overlap with physician-assistance evaluation. Check the task boundary: diagnostic decision-making and autonomous recommendations should not silently replace the thesis's history/medication-review question. |
| P44 | Core candidate | Q1 / evidence citation | ArchEHR-QA shared task evaluates grounded answers with sentence citations over real EHR notes; distinguish its 120-case competition subset from broader releases. Same dataset family as P48/P49. |
| P45 | Uncertain | Q1 / BG-R | RGAR combines patient-fact and medical-knowledge retrieval; confirm patient record availability, task match and comparative EHRNoteQA result before inclusion. |
| P46 | Background candidate | BG-E / Q1 pilot | ASTRID evaluates clinical RAG answers for cataract patient questions, but not longitudinal physician-facing medication assessment. |
| P47 | Core candidate | Q2-M / citation route | HELIOT is a close adverse-drug-reaction support comparator with constructed cases. Obtain final full text and verify its real/synthetic cohorts and baselines. |
| P48 | Core candidate | Q1 / citation route | ArchEHR-QA dataset paper describes the broader data and labels. Treat as one dataset family with P44/P49 during study-level synthesis. |
| P49 | Background candidate | BG-E / citation route | Automated evaluation of ArchEHR-QA responses informs metric validity; it reuses the P44/P48 dataset family. |
| P50 | Core candidate | Q2-M / physician-assistance route | Pharmacist-plus-LLM medication review on fictional vignettes is a direct human-assistance comparator. Reconcile abstract/body metrics and check final tables. |
| P51 | Background candidate | BG-R / temporal route | RASTeR tests temporal evidence filtering on general-domain QA, not clinical histories. |
| P52 | Core candidate | Q2-M / synthetic benchmark route | Preprint evaluates open-ended medication review on synthetic CKD cases; no clinician or longitudinal comparator. Verify full text and supplement. |
| P53 | Core candidate | Q1 / BG-D | Synthetic Hospital may provide a ready-made longitudinal corpus and retrieval/summarization tasks. Inspect actual release, licence and medication-state coverage before reuse. |
| P54 | Uncertain | Q1 / Q2-T | LongMedBench uses real MIMIC histories to test memory and implicit chronology; paper conflicts on patient count and decision labels need appraisal. |
| P55 | Core candidate | Q2-M / Q2-T | Medication active/discontinued/neither extraction from real EHR snippets closely informs task definition; synthetic implementation and cross-encounter evaluation remain separate. |
| P56 | Core candidate | Q1 / Q2-T | Direct RAG-versus-long-context comparison includes antibiotic timeline and other clinical questions; task-specific gains and retrieval misses require appraisal. |
| P57 | Core candidate | Q2-T / BG-E | Preprint on hindsight leakage in longitudinal case-derived QA; distinguish real case reports and generated questions from wholly synthetic charts. |
| P58 | Core candidate | Q2-M / Q2-T | Two-stage extraction and patient-level treatment timeline normalization; oncology-specific real notes limit direct corpus reuse. |
| P59 | Core candidate | Q1 / Q2-M | EHR-based similar-patient retrieval for discharge medication QA; evaluate separately from same-patient history retrieval and audit feature timing. |
| P60 | Core candidate | Q1 / Q2-T / Q2-M | Temporally valid memory and cross-specialty reasoning on real longitudinal MIMIC histories; check synthetic transfer, trained routing and benchmark scope. |
| P61 | Background candidate | BG-E / agent workflow | Interactive FHIR benchmark informs tool/error evaluation; de-identified real source cases and action tasks differ from synthetic read-only physician support. |
| P62 | Core candidate | Q1 / BG-E | FHIR QA with source-resource labels, retrieval and answer metrics; real MIMIC records limit corpus reuse, but evaluation design transfers to synthetic cases. |
| P63 | Core candidate | Q2-M / Q2-T | Dual-stream discrepancy detection informs medication reconciliation; mixed real/synthetic transcripts and generated severity labels require careful transfer. |
| P64 | Core candidate | Q2-M | AMREC tests patient-facing medication-list reconciliation; full-text methods/results verification pending, and its mixed signature training material is not a synthetic patient corpus. |
| S01 | Background candidate | BG-D | Longitudinal synthetic-note pipeline preprint; inspect patient provenance and generation validation, separately from agent effectiveness. |
| S02 | Background candidate | BG-E | RAGAS supports metric design; automated faithfulness scores do not by themselves establish clinical or medication-safety performance. |

## Existing reading notes

AI-assisted first-pass notes now exist for P01–P64 and S01–S02. P02, P03 and P04 remain core candidates, pending the protocol's eligibility decisions. No analysis is discarded. Reading status and review inclusion are separate fields; individual notes identify source-access gaps and further verification needs.

If a formal run retrieves a seed, record the actual run/source entry before deduplication and link its P/S alias. If it is introduced only from this prior-reference inventory or a citation search, record that supplementary route and the real assessment date. The exact original queries and original result counts are unavailable and must not be reconstructed from today's suggested keywords.

A query need not return every seed. Check indexing and terminology before changing it, and record any justified amendment. Papers can remain cited as background even when excluded from the core evidence synthesis.

## Provenance of the initial collection

On 22 September 2026, targeted web discovery and verification of primary pages for papers, datasets and documentation were performed. Abstracts, metadata and selected methods/limitations were consulted. Additional exploratory references were recorded on 27 September. These activities were not an exhaustive bibliographic database search, and their original exact queries/result counts were not preserved as formal review runs. The current search strategy governs all new review searches.
