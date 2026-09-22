# Initial master's project proposal

English translation of the supplied Portuguese proposal. The original content and planning assumptions are preserved below. See the [provenance and scope notes](README.md) for the current interpretation and qualifications.

## Proposal title

Clinical Agent with Hybrid RAG and Pharmacological Knowledge for Rapid Longitudinal History Queries and Active Prevention of Drug Interactions and Allergies Using Synthetic Data

## 1 Background and motivation

The increasing adoption of artificial intelligence tools for automatic medical documentation and real-time consultation transcription generates a substantial collection of unstructured clinical notes over time. During a consultation, the physician has only a few minutes to review past encounters, identify allergies recorded years earlier, and cross-check regular medication against new prescriptions to identify potentially serious drug interactions.

For regulatory and privacy reasons, including the GDPR and health data protection, academic research and prototype development face an inability to access and share real clinical records with students.

To address this challenge ethically and reproducibly, the proposal adopts an approach based entirely on open public data and synthetic clinical data generators. By combining tools such as Synthea with repositories such as MTSamples and openFDA/DrugBank, the student will design an intelligent agent that rapidly queries the patient's longitudinal history and actively audits medication safety, including allergies and drug interactions, in new notes or prescription plans.

## 2 Data sources and synthetic tools without real data

The project will not require ethics committee applications or the sharing of confidential hospital records, relying on:

- **Synthea, synthetic patient generation:** a reference open-source generator that simulates complete patient life cycles in structured formats, including FHIR JSON and CSV, with encounters, chronic conditions, dosages, and explicit drug allergy records.
- **Synthetic-to-text pipeline using LLMs:** automatic conversion of structured Synthea records into narrative clinical progress reports in Portuguese, simulating real clinical documentation.
- **MTSamples and MIMIC-IV-Note:** open repositories containing de-identified medical transcription notes and discharge summaries, serving as textual references and supporting semantic enrichment.
- **Open pharmacological knowledge bases:** use of sources such as RxNorm, DrugBank Open Data, or the public openFDA API to map active ingredients, therapeutic classes, cross-reactive allergies, and documented drug–drug interaction pairs.

## 3 Objectives

### General objective

Develop and evaluate an agentic system based on LLMs and hybrid RAG that can navigate the longitudinal histories of synthetic patients and act as a medication safety safeguard by automatically detecting contraindications due to allergies or drug interactions.

### Specific objectives

1. **Build the data environment:** configure Synthea to generate a synthetic cohort of patients with chronic conditions and polypharmacy, enrich their records with Portuguese clinical notes, and inject controlled allergy and interaction risk scenarios.
2. **Structure the pharmacological knowledge base:** create a local repository or connector using DrugBank, RxNorm, or openFDA, focused on active ingredients and known adverse reactions.
3. **Implement the agentic architecture:** develop an agent capable of making decisions and executing tools:
   - Semantic search tool: RAG over previous narrative notes.
   - Structured tool: exact queries for current medications, medical history, and recorded allergies.
   - Pharmacological audit tool: cross-validation of a new prescription or clinical note against the patient's history.
   - Self-check tool: verification that all responses or alerts cite documentary evidence directly.
4. **Create the clinical interaction interface:** build an interactive dashboard combining clinical questions and answers about the history with immediate visual medication safety alerts.
5. **Conduct experimental evaluation:** measure the agent's sensitivity and specificity in detecting medication risks in a test set including control cases, and assess retrieval precision using RAG metrics through Ragas.

## 4 Methodology and work plan

### Month 1 State of the art and background

Review the literature on LLM agents in healthcare, structured RAG techniques, and clinical data representation using HL7 FHIR.

Deliverable: a state-of-the-art review report.

### Month 2 Synthetic cohort generation and drug knowledge base

Configure Synthea and generate synthetic longitudinal profiles. Build a pipeline converting JSON into Portuguese clinical notes using an LLM, including test cases involving beta-lactam allergies, NSAIDs, interactions involving anticoagulants, and other scenarios.

Deliverable: a synthetic longitudinal dataset and an indexed pharmacological interaction knowledge base.

### Month 3 Indexing and retrieval engineering

Create vector indexes for textual notes, using tools such as ChromaDB or Qdrant, and structured indexes for clinical history tables. Build and validate hybrid retrieval connectors.

Deliverable: a functioning storage and retrieval module with basic query tests.

### Month 4 Agent and specialised tools

Implement agentic orchestration using tools such as LangGraph or LlamaIndex, including query logic and the active pharmacological audit workflow. Implement guardrails and rules to mitigate hallucinations.

Deliverable: an agentic prototype in a command-line interface or notebook, with tool execution.

### Month 5 Interface and integration

Build a simple, intuitive web interface using Streamlit or Gradio. Present rapid history queries alongside a therapeutic risk alert panel.

Deliverable: a functioning end-to-end application ready for demonstration.

### Month 6 Experimental evaluation and benchmarking

Run tests on 50–100 predefined synthetic clinical scenarios, measuring precision, recall, and Ragas metrics. Analyse errors, limitations, and response times.

Deliverable: an experimental report with quantitative and qualitative results.

### Months 7 and 8 Dissertation writing and defence

Write the final dissertation or project report. Prepare the public presentation and deliver documented source code.

Deliverable: a completed dissertation and an organised code repository.

## 5 Technical requirements and student profile

- **Technologies and libraries:** Python 3.10+, LangGraph or LlamaIndex, ChromaDB or Qdrant, Synthea, open databases including RxNorm, openFDA, and DrugBank Open, Streamlit or Gradio, and Ragas.
- **Models:** open-weight models for local execution through Ollama or vLLM, such as Llama 3 or Mistral, or models accessed through APIs for controlled prototyping.
- **Desired skills:** sound Python programming knowledge, familiarity with data structures, and an interest in NLP and modern artificial intelligence architectures applied to healthcare.
