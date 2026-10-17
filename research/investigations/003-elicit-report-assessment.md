# Investigation 003: Critical assessment of the Elicit evidence synthesis

> **Historical / inactive workflow — 17 October 2026.** This audit preserves the earlier tool-assisted exploration and targeted primary-source checks. Its source-access qualifications remain valid for those checks. The [active direct-search guide](../prisma/README.md) supersedes recommendations below to process the whole export collection or use the report as the review basis. Counts are automated artefact units, not personal reading or confirmed review inclusion. No payload was changed.

- Status: completed report/export audit; targeted primary-source checks completed; comprehensive paper appraisal remains pending.
- Assessment date: 10 October 2026.
- Question: which parts of the Elicit report help justify this thesis, which require correction, and which studies deserve priority reading?
- Historical decision (10/13 October; superseded as operating plan on 17 October): use the report as a thematic discovery input. Current decision: retain it as provenance and verify relevant publications through original sources and the active direct-search workflow.
- Raw evidence: [report Markdown](../../elicit_files/report.md), [report PDF](../../elicit_files/report.pdf), [extraction CSV](../../elicit_files/Q1_data_extraction_results.csv), [full-text screening CSV](../../elicit_files/Q1_full_text_screening_results.csv), and [abstract screening CSV](../../elicit_files/Q1_abstract_screening_results.csv).
- Preservation: all files in `elicit_files/` were inspected read-only. Derived notes and the source register below are outside that folder. No implementation was added.

## Sources and method

Read the complete report's narrative and study tables, inspected the exported fields and workflow outcomes, extracted DOI hyperlinks from the 38-page PDF, and matched all 80 distinct DOI links to the extraction CSV. The source register below records this exact DOI membership, rather than guessing identities from ambiguous author-year labels such as “Liu et al. (2026)”. The report's reference markers in Markdown are opaque export identifiers; the PDF preserves usable DOI links.

Performed targeted original-source checks for MIRA, PAUSE-Agents, the HPO/MCP study, clinical timeline reconstruction, the European Portuguese benchmark and SAFE-AI. Access depth differs: MIRA, HPO/MCP, timeline reconstruction and the Portuguese study were checked in accessible original full-text sections; PAUSE-Agents' original results/discussion and abstract were available through indexed medRxiv/PubMed results; SAFE-AI's journal abstract and preprint identity were checked, but its journal full text was not accessible in this pass. This is not verification of all numerical claims in 80 papers or critical appraisal of all 655 extraction rows.

## Observed results

### Review set and report subset

| Stage | Observed outcome | Interpretation |
| --- | ---: | --- |
| Corrected Q1 records | 2,489 distinct Paper IDs | After reconciling 2,646 date-window occurrences; report-level duplicates/versions still need confirmation |
| Abstracts evaluated | 2,472 | 17 records had access flags before screening |
| Abstract decisions | 1,399 retained; 1,073 excluded | Elicit decisions, not student-confirmed eligibility |
| Full-text stage | 655 retained; 40 excluded; 704 unavailable | The 704 were not evaluated; 21 of the 40 exclusions had only uncertain criteria |
| Data extraction | 655 distinct records; nine populated thematic fields | Populated answers are not proof of accurate extraction |
| Generated report | 80 DOI-linked sources | Selected subset of the extraction set; selection mechanism not captured |
| Local PDF ZIP | 15 PDF entries | Does not constitute a local archive of all 655 full texts |

The 80 report sources map exactly to 80 CSV rows. Their exported years are 2018: 4; 2019: 2; 2024: 2; 2025: 3; 2026: 69. Thus **86.25% of the report subset is labelled 2026**, compared with **154/655 = 23.51%** of extraction records. This demonstrates a strong recency imbalance in the generated subset; it does not establish how or why Elicit selected it. Exported publication years still require version-aware verification.

P02 longitudinal summarization, P03 TIMER, P04 EHRAgent and P17 LongHealth are present in the extraction but their DOIs are **absent from the report's 80 DOI links**. Their absence is a coverage limitation of this synthesis, not an exclusion decision. Of the existing paper notes, only P36 shares an exact report-source DOI in this comparison. The report brings substantial additional references but does not replace the previous literature work.

The report lists both Guillot CAR-T adverse-event reports, with the same 293-patient/4,762-note description, under separate year labels. The extracted DOIs identify a preprint and journal report. They are likely related versions of the same study; confirm their relationship before treating the 80 sources as 80 independent studies. Preserve both report identities when their content differs.

### Findings worth carrying forward

| Theme | Defensible interpretation | Consequence for this thesis |
| --- | --- | --- |
| Narrative and structured evidence | Several selected studies show complementary information and task-specific gains from combining sources | Compare access to notes, structured events and their combination on matched synthetic cases |
| Temporal context | Dates, encounter attribution, status changes and relative time require explicit evaluation | Test consultation-time cutoffs, discontinued/restarted medications and retrospective versus available-at-T evidence |
| Ontology/tool grounding | Specific terminology and rule tasks can benefit from external tools; benefit is not universal | Separate concept normalization, structured queries and clinical rules; measure each component's effect |
| Traceability | Correct-looking outputs and citations do not guarantee supported claims | Score answer correctness, source support, citation completeness and rule provenance separately |
| Medication/allergy review | Close systems already evaluate parts of these tasks | State a bounded contribution rather than claiming that medication-aware agents do not exist |
| Human oversight | Strong technical scores can coexist with document-level errors and limited clinical-outcome evidence | Evaluate a physician-review assistant; do not infer clinical safety or physician benefit from synthetic accuracy |
| Portuguese and synthetic data | These affect applicability, case design and validation rather than automatically establishing novelty | Preserve fully synthetic patient histories and validate language/domain transfer separately |

### Claims requiring correction or qualification

| Report issue | Evidence/limitation | How to use the result |
| --- | --- | --- |
| “Combining modalities consistently improves performance” and “most effectively” in the opening | Heterogeneous tasks and datasets; no matched global architecture comparison | Say that selected task-specific comparisons support testing complementary evidence access |
| “This represents a substantial gap in the literature” for medication/allergy work | Based on an unexplained 80-source subset; MIRA and PAUSE already provide close functionality | Treat limited coverage as a question to investigate; include successful close comparators |
| Hallucination rates presented as a 0.3%–55% range | Different denominators: cases, outputs, reviewed false positives and claims; different tasks | Do not pool or rank these percentages; record each definition, denominator and evaluation setting |
| “German EHR study” cites Elvas and Carvalho | The original empirical benchmark uses European Portuguese reports | Correct this in any derived thesis text; leave the raw export unchanged |
| Three “prospective or concurrent” studies include a retrospective paired evaluation | The wording is internally inconsistent and also overlooks the report's own description of a prospective silent HemaGuide evaluation | Verify designs from original Methods, avoid a count of prospective studies until reconciled |
| Larger general-purpose models “consistently” outperform smaller specialized models | The same report gives counterexamples for Med42 and MediAlbertina | State that model choice is task-, language- and resource-dependent |
| “Sole study” comparing AI-assisted and physician-written reports | Other entries compare summaries/one-liners with physician-authored outputs; terminology and endpoints differ | Describe the specific allergy/intolerance comparison without a corpus-wide uniqueness claim |
| Broad clinical population/cohort tasks enter the same synthesis as individual history assistance | Cohort retrieval, surveillance, registry abstraction and prediction are not the target physician consultation task | Keep these as comparators/background where appropriate; recheck eligibility without retroactively inventing decisions |
| Knowledge graphs treated as a route to RDF/OWL/SPARQL | The report includes Cypher, CQL, APIs and ontology tools; these do not imply RDF/OWL/SPARQL implementations | Record representation, query language and rule engine explicitly; confirm technology from Methods/code |
| Highly specific subgroup numbers lack explicit denominators in the summary | Timeline gaps, claim accuracy and dosing results have different evaluation units | Use primary-source denominators; absence of detected harm in a subset is not proof of safety |

## Targeted primary-source checks and reading priorities

### 1. SAFE-AI: ontology/rule-based medication-event detection

**Source:** Trujillo et al., [journal DOI](https://doi.org/10.1371/journal.pdig.0001174), [PubMed journal record](https://pubmed.ncbi.nlm.nih.gov/42752617/) and [accessible preprint identity](https://pmc.ncbi.nlm.nih.gov/articles/PMC12724158/). The original abstract describes an ontology-driven, rule-constrained framework evaluated on 300 EMS charts for epinephrine medication errors. This is a close counterexample to novelty framed merely as “LLM + ontology + medication rules”. Its limited event domain, real-data provenance and access depth differ from the proposed synthetic physician-assistance workflow. RDF/OWL/SPARQL implementation details are not verified here.

**Priority question:** what is the actual ontology representation, what is extracted by the LLM, and which calculations/decisions are deterministic? Read the journal Methods before assigning a technology or safety claim.

### 2. PAUSE-Agents: traceable, clinician-reviewed handoff drafts

**Source:** [original preprint](https://www.medrxiv.org/content/10.64898/2026.07.10.26357759v1.full), [PubMed](https://pubmed.ncbi.nlm.nih.gov/42528499/) and [authors' code](https://github.com/amagais/pause-agents). The original results describe 84 briefs and 100 physician reviews: 98.8% of adjudicable claims were verified, while only 62% of briefs had no incorrect claim. Consequently, **38% of briefs contained at least one error**, a qualification missing from the generated report's prominent aggregate accuracy discussion. Claim accuracy is not an error-free-document rate. This preprint is an especially close comparator for structured/narrative synthesis, source attribution, medication state and clinician oversight. It does not demonstrate a controlled advantage over a simpler workflow.

**Priority question:** which safety checks and time cutoffs transfer to a small, synthetic consultation benchmark without copying a six-agent architecture?

### 3. MIRA: medication-aware EHR agent in a sandbox

**Source:** [Nature original article](https://www.nature.com/articles/s41586-026-10675-5). The original study evaluates an autonomous agent through simulated workflows using real MIMIC-IV cases, not fully synthetic patient histories. The reported home-medication reconciliation recall/precision is drug-name-level performance. The 56-patient prescribing review distinguishes free-text instruction usefulness/correctness from numeric-dose and unit accuracy; these are not interchangeable measures. The matched physician diagnostic comparison involves 311 cases rather than all 574 main cases. This is evidence of existing medication-aware agents under controlled evaluation, not proof of clinical benefit for the thesis's assisted mode.

**Priority question:** which narrow medication-status and safety tasks can be adapted for physician review while keeping treatment decisions outside the prototype?

### 4. Text Knows What, Tables Know When: temporal complementarity

**Source:** [arXiv original full text](https://arxiv.org/html/2605.15168v1). The reported 34.8% structured-data absence is **960/2,756 textual events across 19 i2m4 cases**, rather than a general rate for EHRs. The result supports an explicit text-versus-structured-versus-combined experiment, with event and time correctness measured separately. The paper is a preprint using MIMIC-derived data; its small gap-analysis sample and task limit generalization to medication/allergy queries.

**Priority question:** can structured dates disambiguate synthetic narrative events without introducing future information or treating an absent tabular match as an absent clinical fact?

### 5. HPO extraction with MCP: synthetic ontology grounding

**Source:** [original preprint in PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13232345/). Mean F1 improves from 0.46 to 0.72 with ontology tools, but the clinical input comprises **four clinician-authored synthetic genetics notes**. More than 2,000 repeated runs do not create 2,000 independent patient cases. This is useful evidence for comparing tools with internal model knowledge, and for making negation/family-member distractors explicit. It does not establish medication safety, longitudinal reconciliation or a particular Semantic Web implementation.

**Priority question:** can a similar controlled ablation test normalization against the chosen drug/clinical terminology on a broader, varied synthetic set?

### 6. European Portuguese model benchmark: existing P36

**Source:** [original Scientific Reports article](https://www.nature.com/articles/s41598-026-62884-7) and [P36 note](../papers/P36-european-portuguese-benchmark.md). The case study uses 20 European Portuguese clinical reports and a local CPU-based setup. Its NER performance and runtime results should not be generalized to all model families or clinical QA. It supports language-specific validation and compact extraction baselines, and directly corrects the report's “German EHR” attribution.

**Priority question:** which extraction/language checks are needed for synthetic Portuguese notes, separately from the assistant's answer-level evaluation?

These priorities do not constitute new P-numbered paper analyses or a final inclusion list. Full paper-template notes should follow source-level verification, including preprint/journal relationships and licensing/data availability. P02, P03, P04, P15, P17 and P50 still supply important complementary comparisons outside this report subset.

## Interpretation and thesis positioning

The report supports the **relevance** of investigating dated, complementary clinical evidence with inspectable outputs. It does not establish that the proposed architecture is optimal, that RDF/OWL is necessary, or that the idea is original. Semantic technologies are a candidate means of representing clinical entities, provenance and constraints; SPARQL is a query choice to test if RDF is selected. OWL should not be assumed to resolve temporal clinical states or medication rules automatically. The exact implementation choice remains open.

The strongest current positioning is a **bounded, reproducible evaluation of physician assistance** on fully synthetic longitudinal cases, potentially in European Portuguese, with known event/state truth and evidence labels. Existing systems constrain the novelty claim: focus on what is measured and improved in that defined setting, rather than claiming the first clinical agent, first ontology-grounded system or first medication reviewer.

Candidate research question, for supervisor refinement:

> In synthetic longitudinal patient histories, does combining dated narrative evidence, structured medication/allergy state and explicit knowledge-backed rules improve the correctness and traceability of physician-facing answers over task-appropriate narrative-retrieval and structured-rule baselines?

Proposed comparison, without committing to implementation: narrative-only retrieval; structured queries/rules for tasks they can answer; combined evidence with temporal state; then optional ontology/tool grounding or agent orchestration as isolated ablations. Hold cases, questions, model settings and reference answers fixed where feasible. A combined condition should not receive privileged labels, future events or a larger evidence budget without reporting that difference.

Evaluate answer correctness, event/status-at-T correctness, supported citations, omitted facts, false/unsupported alerts, justified abstention, extraction-to-answer error propagation, latency and cost. Keep clinician benefit, safety and patient outcomes as separate claims requiring corresponding evaluation. Validate the expected medication-rule answers with documented sources and agreed expert review rather than inventing drug-risk labels.

Synthetic cases should cover start/stop/restart, prescriptions versus reported use, contradictory note/structured entries, confirmed/refuted/unknown allergies, later-recorded events, duplicate medication mentions and missing evidence. The goal is discriminative, independently checked test cases, not a target count of papers or generated patients.

## Recommendation and next actions

1. Retain the Elicit exports as immutable research inputs. Use the DOI register below to recover references that the Markdown citation markers do not resolve.
2. Build the derived state of the art around five themes: patient-record QA/summarization; temporal state; structured/narrative reconciliation; clinical terminology/rules; correctness, traceability and physician oversight. Restore the omitted longitudinal/QA comparators from the existing notes.
3. Read the six prioritized sources and critically appraise their task, data, evaluation unit and limitations before transferring numbers to thesis prose. Confirm the CAR-T report-version relationship.
4. Revisit access-limited and uncertain screening cases. Preserve automated outcomes and later manual corrections separately in the PRISMA log; do not call 704 access failures content exclusions or the report subset the final review set.
5. Use a focused comparison matrix to choose the thesis contribution with the supervisors. The 100–150 deeper-reading target guides work scheduling; it is not an arbitrary eligibility cap.
6. Keep architecture and implementation provisional until the question, clinical knowledge sources and reference-case validation are agreed. No additional paid Elicit run is needed to perform this report audit.

## Exact report-source register

The following register is derived from the PDF's **80 distinct DOI hyperlinks**, all matched to extraction rows. Titles, years and venues remain exported metadata, not newly verified publication facts. The DOI membership confirms the report's subset, not the source-selection algorithm or 80 independent studies. See the source-depth limits above.

| # | Exported title | Exported year / venue | Paper ID | DOI |
| --- | --- | --- | --- | --- |
| 1 | Text Knows What, Tables Know When: Clinical Timeline Reconstruction via Retrieval-Augmented Multimodal Alignment | 2026 / arXiv.org | `ss-288254435` | [10.48550/arXiv.2605.15168](https://doi.org/10.48550/arXiv.2605.15168) |
| 2 | Identification of Risk Factors for Glaucoma Progression in Free-Text Clinical Notes Using a Local Large Language Model | 2026 / Translational Vision Science & Technology | `ss-288474280` | [10.1167/tvst.15.5.13](https://doi.org/10.1167/tvst.15.5.13) |
| 3 | Large language models are poor clinical administrators: An evaluation of structured queries in real-world electronic health records | 2026 / PLOS Digital Health | `ss-288083172` | [10.1371/journal.pdig.0001326](https://doi.org/10.1371/journal.pdig.0001326) |
| 4 | Implementation of a Cohort Retrieval System for Clinical Data Repositories Using the Observational Medical Outcomes Partnership Common Data Model: Proof-of-Concept System Validation | 2019 / JMIR Medical Informatics | `ss-59158901` | [10.2196/17376](https://doi.org/10.2196/17376) |
| 5 | Extraction of Human Phenotype Ontology (HPO) Concepts from Clinical Notes Utilizing Large Language Models (LLM) with Model Context Protocol (MCP) | 2026 / medRxiv | `ss-288648782` | [10.64898/2026.05.23.26353963](https://doi.org/10.64898/2026.05.23.26353963) |
| 6 | Agentic Authoring of OMOP Concept Sets from Natural Language | 2026 / medRxiv | `ss-288905055` | [10.64898/2026.06.02.26354704](https://doi.org/10.64898/2026.06.02.26354704) |
| 7 | Automated Identification of Complex Percutaneous Coronary Intervention from Cardiac Catheterization Reports using Large Language Models | 2026 / medRxiv | `ss-290983990` | [10.64898/2026.08.05.26359802](https://doi.org/10.64898/2026.08.05.26359802) |
| 8 | Extracting adverse event nature, severity, timelines and resulting interventions from clinical notes of patients receiving CAR-T cell therapy using large language models | 2026 / PLOS Digital Health | `ss-291391959` | [10.1371/journal.pdig.0001426](https://doi.org/10.1371/journal.pdig.0001426) |
| 9 | Large language models for cancer registry abstraction: a real-world evaluation across models, variables, and cancer types | 2026 / medRxiv | `ss-289669821` | [10.64898/2026.06.25.26356626](https://doi.org/10.64898/2026.06.25.26356626) |
| 10 | Large language model-generated clinical summaries in emergency departments: A blinded comparison study | 2026 / PLOS Digital Health | `ss-290047904` | [10.1371/journal.pdig.0001491](https://doi.org/10.1371/journal.pdig.0001491) |
| 11 | Towards autonomous medical artificial intelligence agents | 2026 / Nature | `ss-289383872` | [10.1038/s41586-026-10675-5](https://doi.org/10.1038/s41586-026-10675-5) |
| 12 | Expert-Rated Documentary Quality of AI-Assisted Hospital Discharge Reports: A Retrospective Paired Comparison with Physician-Written Reports | 2026 / Healthcare | `ss-290735482` | [10.3390/healthcare14152290](https://doi.org/10.3390/healthcare14152290) |
| 13 | Longitudinal Language-Model Reasoning Enables Automated Labeling of Lung Cancer Recurrence from Unstructured Clinical Records | 2026 / Research Square | `ss-288941534` | [10.21203/rs.3.rs-9550278/v1](https://doi.org/10.21203/rs.3.rs-9550278/v1) |
| 14 | PAUSE-Agents: A Clinician-in-the-Loop Multi-Agent AI Pipeline for ICU-to-Ward Handoff Briefs | 2026 / medRxiv | `ss-290142310` | [10.64898/2026.07.10.26357759](https://doi.org/10.64898/2026.07.10.26357759) |
| 15 | Clinical decision support in hematological malignancies using a case-grounded AI agent | 2026 / Nature Medicine | `ss-289696611` | [10.1038/s41591-026-04494-4](https://doi.org/10.1038/s41591-026-04494-4) |
| 16 | “Small” Large Language Models in the Hospital: Evaluation Study on Real-World Data in a Resource-Constrained Setting | 2025 / Journal of Medical Internet Research | `ss-288068081` | [10.2196/86453](https://doi.org/10.2196/86453) |
| 17 | A real-world feasibility evaluation of LLM-based clinical prediction: emergency department return visit admission across two academic medical centers | 2026 / Research Square | `ss-289187432` | [10.21203/rs.3.rs-9733941/v1](https://doi.org/10.21203/rs.3.rs-9733941/v1) |
| 18 | LLM-assisted clinical coding audit through an interpretable coding pipeline. | 2026 / International Journal of Medical Informatics | `ss-290314796` | [10.1016/j.ijmedinf.2026.106605](https://doi.org/10.1016/j.ijmedinf.2026.106605) |
| 19 | A Large Language Model for Extracting Post-marketing Adverse Drug Events from Clinical Notes in the Electronic Health Record | 2026 / Drug Safety | `ss-289191265` | [10.1007/s40264-026-01682-6](https://doi.org/10.1007/s40264-026-01682-6) |
| 20 | Validating large language model–assisted data extraction from clinical notes | 2026 / ESMO real world data and digital oncology | `ss-288374091` | [10.1016/j.esmorw.2026.100718](https://doi.org/10.1016/j.esmorw.2026.100718) |
| 21 | A medically grounded LLM agent–based tool to detect patient safety events in medical records | 2026 / PLOS Digital Health | `ss-292138499` | [10.1371/journal.pdig.0001174](https://doi.org/10.1371/journal.pdig.0001174) |
| 22 | Development and Validation of a Two-Stage NLP System Combining Rule-Based Extraction and LLM-Based Classification for Deprescribing Recommendations in Discharge Summaries. | 2026 / Drug Safety | `ss-291732068` | [10.1007/s40264-026-01716-z](https://doi.org/10.1007/s40264-026-01716-z) |
| 23 | An agentic AI framework connecting language models to electronic health records and a biomedical knowledge graph for real-world evidence | 2026 / Frontiers in Artificial Intelligence | `ss-291820198` | [10.3389/frai.2026.1883853](https://doi.org/10.3389/frai.2026.1883853) |
| 24 | MMCRAG-Resp: a multi-modal corrective retrieval-augmented generation framework for explainable respiratory disease reasoning | 2026 / Frontiers in Artificial Intelligence | `ss-290327609` | [10.3389/frai.2026.1850832](https://doi.org/10.3389/frai.2026.1850832) |
| 25 | PHO-Agents: A Large Language Model–Powered Multi-Agent System for Predicting Health Outcomes | 2026 / medRxiv | `ss-289673356` | [10.64898/2026.06.19.26355815](https://doi.org/10.64898/2026.06.19.26355815) |
| 26 | GLLaucoMed: A Secure LLM-Powered Agentic Workflow for Automated Medication Extraction from Free-Text Glaucoma Clinical Notes | 2026 / medRxiv | `ss-289264274` | [10.64898/2026.06.12.26355525](https://doi.org/10.64898/2026.06.12.26355525) |
| 27 | From annotation to adaptation: extracting temporal relations in French clinical narratives | 2026 / BMC Medical Research Methodology | `ss-288247449` | [10.1186/s12874-026-02867-4](https://doi.org/10.1186/s12874-026-02867-4) |
| 28 | A multi-site benchmarking framework for scalable extraction of geriatric care constructs from electronic health records | 2026 / npj Health Systems | `ss-292037298` | [10.1038/s44401-026-00114-y](https://doi.org/10.1038/s44401-026-00114-y) |
| 29 | Prognostic data extraction harnessing a privacy-preserving large language model: a clinician-AI collaborative retrospective evaluation in head and neck oncology | 2026 / npj Precision Oncology | `ss-289020301` | [10.1038/s41698-026-01521-y](https://doi.org/10.1038/s41698-026-01521-y) |
| 30 | Toward Complete Hospital Discharge Summarization with Abstract Meaning Representation | 2026 / IEEE International Conference on Healthcare Informatics | `ss-291042618` | [10.1109/ICHI69079.2026.00023](https://doi.org/10.1109/ICHI69079.2026.00023) |
| 31 | QAnalysis: a question-answer driven analytic tool on knowledge graphs for leveraging electronic medical records for clinical research | 2019 / BMC Medical Informatics and Decision Making | `ss-91189085` | [10.1186/s12911-019-0798-8](https://doi.org/10.1186/s12911-019-0798-8) |
| 32 | Drug safety and big clinical data: Detection of drug‐induced anaphylactic shock events | 2018 / Journal of Evaluation In Clinical Practice | `ss-3862770` | [10.1111/jep.12908](https://doi.org/10.1111/jep.12908) |
| 33 | Leveraging hospital big data to monitor flu epidemics | 2018 / Comput. Methods Programs Biomed. | `ss-37611613` | [10.1016/j.cmpb.2017.11.012](https://doi.org/10.1016/j.cmpb.2017.11.012) |
| 34 | An Ontology-Based Knowledge Methodology in the Medical Domain in the Latin America: the Study Case of Republic of Panama | 2018 / Acta informatica medica : AIM : journal of the Society for Medical Informatics of Bosnia & Herzegovina : casopis Drustva za medicinsku informatiku BiH | `ss-51863812` | [10.5455/aim.2018.26.98-101](https://doi.org/10.5455/aim.2018.26.98-101) |
| 35 | Automating Electronic Clinical Data Capture for Quality Improvement and Research: The CERTAIN Validation Project of Real World Evidence | 2018 / eGEMs | `ss-46976851` | [10.5334/egems.211](https://doi.org/10.5334/egems.211) |
| 36 | Language Enhanced Model for Eye (LEME): An Open-Source Ophthalmology-Specific Large Language Model | 2024 / arXiv.org | `ss-290464318` | [10.48550/arXiv.2410.03740](https://doi.org/10.48550/arXiv.2410.03740) |
| 37 | Merlin: A Vision Language Foundation Model for 3D Computed Tomography | 2024 / Research Square | `ss-290449270` | [10.21203/rs.3.rs-4546309/v1](https://doi.org/10.21203/rs.3.rs-4546309/v1) |
| 38 | irAE-GPT: Leveraging large language models to identify immune-related adverse events in electronic health records and clinical trial datasets | 2025 / medRxiv | `ss-289062654` | [10.1101/2025.03.05.25323445](https://doi.org/10.1101/2025.03.05.25323445) |
| 39 | Clinical large language model centered on electronic medical records | 2026 / npj Digital Medicine | `ss-289443022` | [10.1038/s41746-026-02509-5](https://doi.org/10.1038/s41746-026-02509-5) |
| 40 | Artificial Intelligence-Generated Electronic Medical Record Summarization in Breast Surgical Oncology | 2026 / Annals of Surgical Oncology | `ss-290182842` | [10.1245/s10434-026-20170-w](https://doi.org/10.1245/s10434-026-20170-w) |
| 41 | Large language models for optimizing clinical trial recruitment in ICUs: application to ventilator-induced diaphragm dysfunction | 2026 / Critical Care | `ss-289169355` | [10.1186/s13054-026-06127-1](https://doi.org/10.1186/s13054-026-06127-1) |
| 42 | Large language models enable prognostic stratification of cancer patients using real-world clinical notes | 2026 / PLOS Digital Health | `ss-290013294` | [10.1371/journal.pdig.0001546](https://doi.org/10.1371/journal.pdig.0001546) |
| 43 | Automated risk scoring for venous thromboembolism using large language models with expert knowledge-augmented prompting: a multicenter validation study. | 2026 / npj Digital Medicine | `ss-290059192` | [10.1038/s41746-026-02929-3](https://doi.org/10.1038/s41746-026-02929-3) |
| 44 | A multimodal generative model for structured and unstructured electronic health records | 2026 / npj Health Systems | `ss-289211087` | [10.1038/s44401-026-00095-y](https://doi.org/10.1038/s44401-026-00095-y) |
| 45 | Extraction of Glaucoma Diagnosis, Type, and Severity from Clinical Notes using Secure Cloud-based Large Language Models | 2026 / medRxiv | `ss-289391099` | [10.64898/2026.06.18.26355532](https://doi.org/10.64898/2026.06.18.26355532) |
| 46 | Hierarchical multi-label structuring of Japanese SOAP clinical notes with large language models | 2026 / Scientific Reports | `ss-291618245` | [10.1038/s41598-026-58622-8](https://doi.org/10.1038/s41598-026-58622-8) |
| 47 | The potential of LLMs in generating questions and answers with EHRs | 2026 / Frontiers in Digital Health | `ss-290241610` | [10.3389/fdgth.2026.1799629](https://doi.org/10.3389/fdgth.2026.1799629) |
| 48 | Extracting adverse event nature, severity, timelines and resulting interventions from clinical notes of patients receiving CAR-T therapy using large language models | 2026 / medRxiv | `ss-287962102` | [10.64898/2026.04.28.26351782](https://doi.org/10.64898/2026.04.28.26351782) |
| 49 | A Two-Stage Pipeline for Linking Clinical Notes to SNOMED CT | 2026 / Medical Informatics Europe | `ss-289063504` | [10.3233/SHTI260307](https://doi.org/10.3233/SHTI260307) |
| 50 | Development and Validation of Human-AI Collaborative Workflow in SNOMED CT Mapping of Bilingual Clinical Text | 2026 / Journal of medical systems | `ss-292559607` | [10.1007/s10916-026-02465-3](https://doi.org/10.1007/s10916-026-02465-3) |
| 51 | Feature extraction from real-world polysomnography reports of obstructive sleep apnea cohort using large language model. | 2026 / Scientific Reports | `ss-290135010` | [10.1038/s41598-026-58657-x](https://doi.org/10.1038/s41598-026-58657-x) |
| 52 | A machine-assisted framework for systematic error analysis in clinical concept extraction | 2026 / Nature Communications | `ss-291439793` | [10.1038/s41467-026-77067-1](https://doi.org/10.1038/s41467-026-77067-1) |
| 53 | Use of AI agents to assess preoperative frailty in cancer patients | 2026 / npj Digital Surgery | `ss-288946902` | [10.1038/s44484-026-00012-8](https://doi.org/10.1038/s44484-026-00012-8) |
| 54 | Open-source large language model-based on-premises pipeline for automated data extraction from unstructured electronic health records: a pilot study | 2026 / BMJ Health & Care Informatics | `ss-288866748` | [10.1136/bmjhci-2025-101956](https://doi.org/10.1136/bmjhci-2025-101956) |
| 55 | Automated phenotyping of ophthalmologic diseases from routine medical records using small language models and the human phenotype ontology (HPO) | 2026 / Scientific Reports | `ss-288145530` | [10.1038/s41598-026-51512-z](https://doi.org/10.1038/s41598-026-51512-z) |
| 56 | Profile-associated financial and access-related framing in LLM-generated pediatric asthma referral plans: a factorial audit of seven large language models | 2026 / Frontiers in Digital Health | `ss-289990763` | [10.3389/fdgth.2026.1825576](https://doi.org/10.3389/fdgth.2026.1825576) |
| 57 | CPS-Net (Collaborating Physicians in Silico Network): A Decentralized Multi-Agent Transformer Framework for Specialty-Aware Disease Prediction | 2026 / Journal of medical systems | `ss-292018294` | [10.1007/s10916-026-02460-8](https://doi.org/10.1007/s10916-026-02460-8) |
| 58 | Knowledge-Based Interpretation of Multi-Modal Clinical Findings: Evaluating a Local Agentic Bridge Between Worlds | 2026 / Medical Informatics Europe | `ss-289073422` | [10.3233/SHTI260192](https://doi.org/10.3233/SHTI260192) |
| 59 | Using large language models to enhance clinically-driven missing data recovery algorithms in electronic health records | 2025 / JAMIA Open | `ss-288941318` | [10.1093/jamiaopen/ooag080](https://doi.org/10.1093/jamiaopen/ooag080) |
| 60 | Clinician expertise and prompt engineering enhance cancer information extraction in electronic health records by small language models. | 2026 / Communications Medicine | `ss-290246300` | [10.1038/s43856-026-01790-5](https://doi.org/10.1038/s43856-026-01790-5) |
| 61 | RESCUE: An end-to-end multi-agent LLM system for proactive rare-disease patient screening in the EHR | 2026 / medRxiv | `ss-289696557` | [10.64898/2026.06.24.26356357](https://doi.org/10.64898/2026.06.24.26356357) |
| 62 | Evaluation of a large language model for clinician-facing preoperative cost-communication preparation in total knee arthroplasty | 2026 / Frontiers in Medicine | `ss-291108873` | [10.3389/fmed.2026.1899060](https://doi.org/10.3389/fmed.2026.1899060) |
| 63 | Graph augmented transformers improve chemotherapy toxicity symptom extraction from clinical notes | 2026 / Nature Communications | `ss-287899501` | [10.1038/s41467-026-72347-2](https://doi.org/10.1038/s41467-026-72347-2) |
| 64 | Protocol-constrained AI enhances tacrolimus dosing accuracy in kidney transplant care | 2026 / Frontiers in Artificial Intelligence | `ss-288610346` | [10.3389/frai.2026.1825365](https://doi.org/10.3389/frai.2026.1825365) |
| 65 | Multilingual Evaluation of a Large Language Model-Based Primary Care Chatbot | 2026 / medRxiv | `ss-287962123` | [10.64898/2026.05.03.26352241](https://doi.org/10.64898/2026.05.03.26352241) |
| 66 | Prediction of maternal and infant outcomes from longitudinal electronic health records with a Mother-Child AI agent. | 2026 / Nature Medicine | `ss-291815411` | [10.1038/s41591-026-04694-y](https://doi.org/10.1038/s41591-026-04694-y) |
| 67 | LLM and CQL computable phenotypes for myocarditis adverse event feature and outcome determinations using patient FHIR data: a feasibility study | 2026 / Frontiers in Digital Health | `ss-291894055` | [10.3389/fdgth.2026.1903755](https://doi.org/10.3389/fdgth.2026.1903755) |
| 68 | From risk classification to clinical action: a prespecified paired pilot benchmark of public large language model interfaces for diabetes-related foot ulcer prevention | 2026 / Frontiers in Endocrinology | `ss-292074733` | [10.3389/fendo.2026.1977377](https://doi.org/10.3389/fendo.2026.1977377) |
| 69 | OHCA-EXTRACT: Evaluating the Accuracy of a Large Language Model Pipeline for Out-of-Hospital Cardiac Arrest Case Identification and Utstein Variable Extraction | 2026 / medRxiv | `ss-289696537` | [10.64898/2026.06.29.26356890](https://doi.org/10.64898/2026.06.29.26356890) |
| 70 | Spine patient history-taking: a two phase study of a prompt-engineered large language model assistant. | 2026 / European spine journal | `ss-289442582` | [10.1007/s00586-026-10094-0](https://doi.org/10.1007/s00586-026-10094-0) |
| 71 | Advancing conversational diagnostic AI with multimodal reasoning | 2026 / Nature Medicine | `ss-288346875` | [10.1038/s41591-026-04371-0](https://doi.org/10.1038/s41591-026-04371-0) |
| 72 | Domain-specific versus general large language models: a review and empirical benchmark in real medical texts | 2026 / Scientific Reports | `ss-290731661` | [10.1038/s41598-026-62884-7](https://doi.org/10.1038/s41598-026-62884-7) |
| 73 | Schema Enforcement and Structured-Output Stability in Locally Deployed LLMs for Clinical Admission-Note Editing: A Proxy-Based Pre-Deployment Evaluation | 2026 / Healthcare | `ss-290323128` | [10.3390/healthcare14142150](https://doi.org/10.3390/healthcare14142150) |
| 74 | Explainable multimodal AI and neuro-symbolic clinical decision support system for chronic eye disease management: a digital health implementation study | 2026 / Frontiers in Digital Health | `ss-290073865` | [10.3389/fdgth.2026.1836890](https://doi.org/10.3389/fdgth.2026.1836890) |
| 75 | Distillation of a Locally Deployable 8B Language Model for Lung Histology Abstraction: A 33-Report Proof-of-Concept Study | 2026 / Journal of Multidisciplinary Healthcare | `ss-292051651` | [10.2147/JMDH.S619855](https://doi.org/10.2147/JMDH.S619855) |
| 76 | Generative artificial intelligence in forensic medicine: a pilot study on AI-simulated medico-legal reports in healthcare liability cases | 2026 / Zeitschrift für Rechtsmedizin | `ss-289088549` | [10.1007/s00414-026-03820-2](https://doi.org/10.1007/s00414-026-03820-2) |
| 77 | Zero-shot detection of apical periodontitis on periapical radiographs using multimodal large language models: diagnostic accuracy and error patterns | 2026 / BMC Oral Health | `ss-289583145` | [10.1186/s12903-026-09026-7](https://doi.org/10.1186/s12903-026-09026-7) |
| 78 | Improving patient communication and understanding of medical reports through text simplification with ChatGPT: a comparative study | 2026 / Oral and Maxillofacial Surgery | `ss-292347459` | [10.1007/s10006-026-01643-4](https://doi.org/10.1007/s10006-026-01643-4) |
| 79 | Opportunities and challenges in automated coding of electronic health records: a pilot study for rare disease registries | 2026 / Frontiers in Digital Health | `ss-290028544` | [10.3389/fdgth.2026.1807607](https://doi.org/10.3389/fdgth.2026.1807607) |
| 80 | Performance of an artificial intelligence model for evaluation of unnecessary central lines, Northern California 2025 | 2026 / Infection control and hospital epidemiology | `ss-287869870` | [10.1017/ice.2026.10462](https://doi.org/10.1017/ice.2026.10462) |

## Raw preservation manifest

SHA-256 hashes recorded before assessment. All were checked unchanged after writing the derived analysis.

| Raw filename | SHA-256 |
| --- | --- |
| `Leveraging longitudinal patient records for clinical decision support - PDFs.zip` | `456639cb75ccada3e8836c4927ab3b67ec31edd6522987ea498a8ae5fb9c5d99` |
| `report.md` | `3765fa95a54f5ae4877e003bcf7d6a9613bfbea7b50788fd2a9c634c19407e65` |
| `Q1_full_text_screening_results.csv` | `57c14627fc7612920b0d2aae81e9eb80479f25b02c263fccef631688c8cd7a1b` |
| `Q1_data_extraction_results.xlsx` | `d5fb0f8910e812b84dee355e1e935b71b5d088489c27669a8e61d6c046da4fb6` |
| `Q1_data_extraction_results.csv` | `435cf44b8838e865ac789ecebc2f0e47b4f998ea3536d08c82398cb0c32575ae` |
| `report.pdf` | `c1a68ac41822d02c3a03198d0632abdc3dab1c0572fbb4b95e45ba453d7b5ab5` |
| `Q1_abstract_screening_results.csv` | `84a29503ad1d420a2f7d7192157199be326d53f0650b05ac5bec063375bfc36d` |

## Offline follow-up on 13 October 2026

The student no longer has an Elicit subscription. Continue from the committed CSV/XLSX/report inputs and primary sources. No new Elicit run, extraction, report or paid service was used. Keep the original automated outcomes immutable; proposed corrections belong in a derived review register and require student confirmation.

### Recomputed export checks

Parsed the three committed CSVs with UTF-8 BOM handling and the standard CSV parser, preserving embedded newlines. Counted rows/distinct Paper IDs, grouped exact exported judgments/access reasons and checked the nine screening criteria. Confirmed 2,472 abstract rows (1,399 retained, 1,073 proposed exclusions), 1,399 full-text rows (655 retained, 40 screened exclusions, 704 unavailable) and 655 extraction rows. The 210 uncertain abstract retentions and 21 uncertainty-only full-text exclusions are reproduced. All 655 extraction rows have nonempty DOI fields; normalized DOI matching within that file finds no repeated DOI. Different reports of one study still require version-aware matching.

| Input | SHA-256 on 13 October |
| --- | --- |
| `Q1_abstract_screening_results.csv` | `84a29503ad1d420a2f7d7192157199be326d53f0650b05ac5bec063375bfc36d` |
| `Q1_full_text_screening_results.csv` | `57c14627fc7612920b0d2aae81e9eb80479f25b02c263fccef631688c8cd7a1b` |
| `Q1_data_extraction_results.csv` | `435cf44b8838e865ac789ecebc2f0e47b4f998ea3536d08c82398cb0c32575ae` |

### Targeted calibration register

Inspected 13 deliberately chosen records: four retained core seeds, four primary-language exclusions, two uncertainty-only exclusions, two access-limited candidates and one questionable task retention. This is a diagnostic sample, not a representative error-rate estimate or a cap on final review size. The proposals below are agent-assisted; **student-confirmed eligibility remains pending for every row**.

| Paper ID / report | Exported status | Evidence inspected / proposed follow-up |
| --- | --- | --- |
| `ss-276079569`, P02, DOI `10.18653/v1/2025.findings-emnlp.1128` | Retained/extracted | Exact DOI matched; keep longitudinal summarisation comparisons in synthesis; prior full-source note reused |
| `ss-276813703`, TIMER, DOI `10.1038/s41746-025-01965-9` | Retained/extracted | Exact DOI matched and publisher article consulted; temporal method is relevant, final eligibility remains separate |
| `ss-266998862`, EHRAgent, DOI `10.18653/v1/2024.emnlp-main.1245` | Retained/extracted | Exact DOI matched and author/publisher abstract consulted; structured comparator retained for appraisal |
| `ss-267301250`, LongHealth, DOI `10.1007/s41666-025-00204-w` | Retained/extracted | Exact DOI matched; prior note establishes fictional QA task; restore coverage missing from the 80-source report |
| `ss-282392172`, DOI `10.11817/j.issn.1672-7347.2025.240651` | Abstract language exclusion | Export reasoning infers report language from Chinese abstract/journal; verify original report language before confirming E2 |
| `ss-291677340`, DOI `10.12182/20260760210` | Abstract language exclusion | Title/abstract language does not itself establish full-report language; original metadata/text verification pending |
| `PUBMED-42551937`, patient-summary report | Abstract language exclusion | Bracketed translated title/Japanese journal is not sufficient report-language evidence; retrieve/verify |
| `ss-289831875`, DOI `10.3760/cma.j.cn112144-20260405-00214` | Abstract language exclusion | Same language-inference issue; other eligibility criteria also remain to assess |
| `ss-273199803`, DOI `10.1038/s41467-024-52415-1` | Uncertainty-only full-text exclusion | [Original Methods](https://www.nature.com/articles/s41467-024-52415-1) evaluate admission/imaging/antibiotic recommendations from ED notes. This is not automatically record QA; resolve the C1 task boundary, not exclusion merely because of Maybe |
| `ss-267365381`, DOI `10.1038/s41598-024-81170-y` | Uncertainty-only full-text exclusion | [Original article](https://www.nature.com/articles/s41598-024-81170-y) concerns synthetic-note generation and privacy/task utility. Background candidate; synthetic generation terminology does not establish fully fictional prototype eligibility |
| `ss-291996762`, DOI `10.1038/s41591-026-04695-x` | Full text unavailable to Elicit | [Publisher full text](https://www.nature.com/articles/s41591-026-04695-x) retrieved 13 October. Structured/narrative longitudinal graph integration is a close comparator; core versus background eligibility needs C1/C2 assessment |
| `ss-272016439`, DOI `10.1016/j.rcsop.2024.100492` | Full text unavailable to Elicit | Medication review/reconciliation candidate; DOI route failed in this pass. Keep retrieval pending, not an E1–E6 exclusion |
| `ss-274858827`, DOI `10.1186/s12911-024-02814-7` | Abstract retained | Export abstract describes TNM classification; Target Task reasoning treats extraction as eligible retrieval. Propose background/E4 only if full text confirms no separately eligible task |

For the retained TNM record, the checked abstract and exported justification expose the criterion ambiguity already identified on 10 October. This does not estimate how often the ambiguity occurs across 2,472 records. Clarify C1 offline, preserve the amendment and reassess affected records rather than silently relabel the raw export.

### Retrieval and new source checks

Successful retrieval of the longitudinal-journey report changes our retrieval knowledge, not Elicit's preserved 704-access-flag count or final inclusion counts. The recovered article joins the [comparative synthesis](004-approved-scope-and-comparative-synthesis.md). Prior unavailable reports should be checked by DOI/publisher, author repository and legitimate institutional access; record attempts and a stopping rule. No subscription is needed to reuse existing annotations.

Retrieved [SAFE-AI's journal XML](https://journals.plos.org/digitalhealth/article/file?id=10.1371/journal.pdig.0001174&type=manuscript) and checked Methods and Tables 1–4. Methods describe a directed computational graph, LLM extraction and explicit execution; they do not establish RDF/OWL/SPARQL use. Table 2 reports different overdose accuracies for ontology prompting and SAFE-AI (0.72/0.85), while Table 3 reports zero discordant correctness pairs for those conditions. Reconcile denominators/subsets before reusing superiority claims. Deterministic execution still requires checked inputs, code and clinical predicates. This updates the earlier abstract-only journal access limitation.

### Practical continuation without Elicit

Use Paper ID/DOI to link the frozen inputs; preserve automated judgment, retrieval outcome, agent proposal and student decision as distinct fields. Prioritise the close comparisons for reading, then apply the same eligibility criteria to the full selected search set. The 21 uncertainty-only cases, four language exclusions and access-limited reports have explicit follow-up routes. Check preprint/journal report relationships and source-coverage completeness before final PRISMA reconciliation.

The focused synthesis now combines omitted core studies and primary-source checks rather than adopting the report's prose or 80-source subset. This follow-up completes a bounded audit and calibration investigation; it does not claim manual appraisal of all 655 candidates or a completed systematic review.

### Direct source/query check without a subscription

The [13 October direct PubMed pilot](../prisma/README.md#direct-pubmed-v02-pilot-13-october-2026) executed corrected v0.2 Q0/Q1 with the same 2018–10 October publication bounds: 14,821 and 2,493 matches. Exact DOI lookup and intersection confirmed P02, TIMER, EHRAgent and LongHealth in Q1, with PMID/DOI checks from ESummary. These are actual new source checks, not an Elicit rerun. Only sample records were retrieved; complete set equivalence to Elicit and final inclusion remain unestablished.
