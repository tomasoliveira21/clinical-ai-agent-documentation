# Accepted thesis formalization

The student reported that this formalization was accepted on 13 October 2026. That is the date of the report in this conversation, not an inferred institutional approval date. The accepted title and objectives govern the working research documents.

- Source supplied by the student: `FormalizacaoTese.docx`, at `/Users/tomasoliveira21/Desktop/FormalizacaoTese.docx`.
- Source language: English. No translation was required.
- SHA-256: `628cccb4c566ce118b63c2556f2dc08c8b381955e5d265f78994a9dfe7318e76`.
- Extracted from the document body, including the bibliographic section, on 13 October 2026. No tables or tracked insertions/deletions were present. Review comments are not part of the adopted body transcription.
- The original DOCX remains unchanged. The administrative platform description preceding the title is omitted here; the substantive formalization below is preserved. Paragraph spacing and Markdown headings are editorial formatting only.

Research interpretations and experiment choices belong in [the scope synthesis](../../research/investigations/004-approved-scope-and-comparative-synthesis.md), rather than being silently inserted into the accepted text.

## Title

An Evidence-Grounded Clinical Agent for Longitudinal Record Review and Medication Safety Using Synthetic Data

## Guidance team

Supervisor: Ivo Pereira, Professor, Instituto Superior de Engenharia do Porto (ISEP);

Co-supervisor: Christophe Soares, Professor, Universidade Fernando Pessoa (UFP);

Business advisor: Not applicable.

## c1) Problem

Electronic health records contain patient information distributed across structured tables and narrative clinical notes. These sources may duplicate information, contradict one another or provide complementary context. Consequently, answering a medication-related question may require consulting both sources rather than relying on a single record type. DrugEHRQA illustrates this challenge through questions that combine structured prescriptions with information documented in clinical notes. For a physician reviewing a patient's history, the problem therefore involves identifying relevant evidence and interpreting how the different sources relate to one another (Bardhan et al., 2022).

Longitudinal records introduce an additional temporal dimension. Information from different encounters must be interpreted according to when events occurred and the period addressed by the clinical question. TIMER identifies limitations in language models' ability to integrate temporally distributed evidence and evaluates approaches to improving temporal reasoning over longitudinal clinical records (Cui et al., 2025). For the proposed assistant, this motivates distinguishing current information from historical information, identifying medication changes and respecting the evidence available at a specified consultation date. Retrieving a relevant passage alone does not establish that it supports an answer about the patient's state at that date.

Medication-related assistance also requires reliable interpretation of clinical facts and external knowledge. Language models can generate unsupported information, which is particularly concerning when outputs inform the review of possible medication errors. SAFE-AI investigates this problem by combining information extracted from clinical records with an ontology and explicit clinical rules for detecting defined medication safety events (Trujillo et al., 2026). This provides a relevant basis for investigating how narrative extraction, structured information and rule-based checks can contribute to inspectable answers and alerts, while making missing or conflicting evidence visible.

The research problem addressed by this project is to determine whether combining these capabilities improves the correctness, temporal consistency and traceability of physician-facing answers about longitudinal histories and a bounded set of medication/allergy concerns. Development and evaluation will use fully synthetic patient histories, including Portuguese narrative notes and controlled scenarios with checked reference answers. Synthetic record generation provides a practical basis for reproducible experimentation without using real patient histories in the prototype (Walonoski et al., 2018). The resulting system will support physician review, with clinical decisions remaining under physician responsibility. Its evaluation will establish performance within the tested synthetic conditions rather than assume clinical safety or improved patient outcomes.

## c2) Does the problem have one or more of the following characteristics?

involves wide-ranging or conflicting technical issues,

having no obvious solution,

addressing problems not encompassed by current standards and codes,

involving diverse groups of stakeholders,

includes many component parts or subproblems, involving multiple disciplines,

having significant consequences in a variety of contexts.

## c3) If yes, indicate which ones:

Wide-ranging or conflicting technical issues: The solution must balance narrative retrieval, exact structured queries, temporal consistency, clinical knowledge, traceability, response time and computational cost. Improving one dimension can impair another.

No obvious solution: There is no predetermined architecture that can be assumed to resolve these tasks reliably. Narrative retrieval, structured querying, ontology-based representations and explicit rules need task-specific comparison.

Diverse stakeholder groups: Physicians, pharmacists, health informatics specialists, researchers and software developers have different priorities concerning clinical relevance, medication knowledge, interoperability, reproducibility and usability. These perspectives inform requirements, access to stakeholder participants is not assumed.

Multiple components and disciplines: The project combines synthetic-data generation, clinical information modelling, natural language processing, information retrieval, semantic technologies, pharmacological knowledge and experimental evaluation.

Significant consequences in different contexts: Unsupported history answers or medication alerts could mislead clinical review if used in practice. The prototype will remain a synthetic-data research system, and the evaluation will examine false alerts, omissions and unsupported claims.

## d) Objectives

General objective: Design, implement and evaluate an evidence-grounded agent that assists physicians in querying synthetic longitudinal patient histories and reviewing a bounded set of medication/allergy concerns.

Specific objectives:

Systematize the literature on patient-record question answering, temporal reasoning, structured/narrative reconciliation, clinical knowledge representation and evidence-based evaluation.

Define clinical questions and an information model covering dated events, medication/allergy status, uncertainty and provenance, investigate the role of RDF/OWL and SPARQL alongside established clinical terminologies.

Create or adapt fully synthetic longitudinal records, including Portuguese narrative notes, and construct controlled test cases with independently checked reference answers.

Implement a prototype combining narrative retrieval, structured access and selected pharmacological rules or sources, with inspectable evidence for answers and potential concerns.

Compare task-appropriate narrative-retrieval and structured-query/rule baselines with the combined approach, isolating the contribution of temporal modelling and semantic/tool support where feasible.

Evaluate correctness, temporal consistency, evidence support, medication-alert performance, missing-information handling, analyze errors and applicability limits.

Prepare a scientific article presenting the proposed approach, experimental evaluation, main findings and limitations, with the aim of submission to a relevant peer-reviewed conference or journal.

## e) Will there be an interpretation of the problem to be solved?

Yes. The problem will be interpreted through requirements analysis with the supervisors and, where feasible, clinical domain input. Clinical questions will be translated into explicit information requirements: medication status at a specified date, confirmed/refuted/unknown allergy information, and evidence supporting a potential concern about a proposed medication. Scope, terminology, temporal semantics and expected outputs will be documented before implementation.

## f) Will there be systematization of existing knowledge to solve the problem?

Yes. A documented literature review will organize the evidence by task, data, method, evaluation and limitations, using traceable searches and selection records informed by PRISMA 2020 reporting guidance (Page et al., 2021). Relevant clinical terminologies, semantic standards and medication knowledge sources will be assessed for applicability, licensing, provenance and Portuguese context. The synthesis will support architectural decisions and evaluation hypotheses while distinguishing established findings from assumptions and open questions.

## g) Will there be an evaluation of different approaches to solving the problem?

Yes. Controlled comparisons will evaluate narrative-only retrieval, structured queries or rules where applicable, and a combined approach on matched synthetic questions and cases. The ablations will look into temporal-state modelling and ontology/tool support without assuming that agent orchestration leads to improved results. The comparison conditions, models, evidence access and computational budgets will be recorded and the baselines will be chosen on the basis of the task rather than requiring all the baselines to answer unsupported question types.

## h) Will a solution be designed (product, component, process)?

Yes. A modular clinical-assistance prototype will be designed, covering synthetic-data ingestion, structured and narrative evidence access, temporal medication/allergy state, clinical knowledge lookup, explicit rule checking and response provenance. RDF/OWL and SPARQL will be assessed for the semantic component. The design will specify uncertainty handling, component interfaces and a simple physician-facing presentation of answers and evidence.

## Will a solution be created?

Yes. The proposed design will be implemented as a documented research prototype using suitable open-source tools and/or model APIs. Deliverables will include the synthetic test cases, knowledge-source configuration, implementation, evaluation scripts and a demonstration interface. Tool and model choices will follow the requirements and feasibility assessment. All patient histories used by the prototype will be fully synthetic

## j) Will there be an evaluation of the solution designed/implemented?

Yes. Evaluation will use held-out synthetic longitudinal cases with known reference facts, dates, medication/allergy states and supporting records. Cases will include stopped or restarted medication, contradictory entries, later-recorded information, unknown allergies and missing evidence. Reference answers and rule expectations will be checked against documented sources and, where feasible, domain expertise.

The evaluation will measure answer and temporal-state correctness, retrieval quality, citation support, justified abstention, and precision/recall of the defined medication concerns, together with latency and cost. Component and end-to-end errors will be analyzed separately. Usability or clinician assessments may complement the experiments if participation is available. Findings will be limited to the tested conditions, synthetic performance will not be presented as established clinical safety or improved patient outcomes.

## k) Bibliographic reference

Walonoski, J., et al. (2018). Synthea: An approach, method, and software mechanism for generating synthetic patients and the synthetic electronic health care record. Journal of the American Medical Informatics Association, 25(3), 230-238. https://doi.org/10.1093/jamia/ocx079

Cui, H., et al. (2025). TIMER: temporal instruction modeling and evaluation for longitudinal clinical records. npj Digital Medicine, 8, 577. https://doi.org/10.1038/s41746-025-01965-9

Shi, W., et al. (2024). EHRAgent: Code Empowers Large Language Models for Few-shot Complex Tabular Reasoning on Electronic Health Records. Proceedings of EMNLP 2024, 22315-22339. https://doi.org/10.18653/v1/2024.emnlp-main.1245

Bardhan, J., Colas, A., Roberts, K., & Wang, D. Z. (2022). DrugEHRQA: A Question Answering Dataset on Structured and Unstructured Electronic Health Records For Medicine Related Queries. Proceedings of LREC 2022, 1083-1097.

https://aclanthology.org/2022.lrec-1.117/

Trujillo, D., et al. (2026). A medically grounded LLM agent-based tool to detect patient safety events in medical records. PLOS Digital Health. https://doi.org/10.1371/journal.pdig.0001174

Ferber, D., et al. (2026). Towards autonomous medical artificial intelligence agents. Nature, 655, 1282-1291. https://doi.org/10.1038/s41586-026-10675-5

W3C (2013). SPARQL 1.1 Query Language. W3C Recommendation. https://www.w3.org/TR/sparql11-query/
