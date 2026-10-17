# P62 — FHIR-AgentBench: retrieval and answer errors on interoperable records

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P62. Lee, G., Bach, E., Yang, E., Pollard, T., Johnson, A., Choi, E., Jia, Y., & Lee, J. H. (2026). *FHIR-AgentBench: Benchmarking LLM Agents for Realistic Interoperable EHR Question Answering*. Proceedings of the Fifth Machine Learning for Health Symposium, **PMLR 297**, 1297–1315.
- **Official sources:** [PMLR publication](https://proceedings.mlr.press/v297/lee26a.html); [full author PDF](https://arxiv.org/pdf/2509.19319); [code/data repository](https://github.com/glee4810/FHIR-AgentBench).
- **Year and publication:** ML4H 2025 meeting, proceedings published 2026; peer-reviewed conference paper. The consulted PDF is arXiv v2, so final PMLR figures should be compared before thesis citation.
- **Historical source-check status:** AI-assisted reading of author PDF construction, Tables 1–4, results and error analysis on 1 October 2026; student/final-version verification pending.
- **Thesis question:** How can a synthetic EHR agent be evaluated separately for retrieving the right patient facts and interpreting them correctly, including no-answer cases?
- **Review traceability:** Exploratory P62 under draft protocol v0.1. Provisional **core agent-evaluation candidate**; formal search, record/report/study IDs, eligibility decision and reviewer pending.
- **Query retrieval:** Targeted web discovery, not a verified Scopus export hit.

## Problem and contribution

FHIR-AgentBench tests read-only clinical questions over nested FHIR resources. It assigns ground-truth **resource IDs** as well as final answers, letting researchers separate missing evidence from reasoning or parsing errors. This is a strong evaluation pattern for the thesis: a physician-support answer may be wrong because the system failed to retrieve a discontinued prescription, because it misread the resource, or because it made an unsupported inference. These should be reported as distinct errors.

## Data and method

The benchmark has **2,931** question/context/resource/answer items. Questions originate from clinician-sourced EHRSQL-2024 material and are mapped to **de-identified real MIMIC-IV-FHIR Demo records**. It is not a synthetic-patient dataset. The paper's table explicitly contrasts it with **Synthea-based** FHIR benchmarks; those may be suitable sources to investigate for this thesis, but this paper's case data cannot simply be imported under the synthetic-only rule.

The authors select single-patient questions, restore patient-specific dates and original terminology after EHRSQL normalization, regenerate answers against raw records, and identify the FHIR resources needed for each answer. About **24%** of questions have a correct **empty answer**; the benchmark retains them rather than forcing a positive result. Eighty percent require zero to two ground-truth resources, while a long tail requires many, up to **2,257**. The paper reports an average of roughly **9,000 FHIR resources per patient**. The extensive raw JSON context therefore cannot be treated as a simple full-context baseline under a 32k-token budget.

The evaluation contrasts direct FHIR query generation, specialized retrieval tools, single versus multi-turn interaction, and optional code execution. It reports resource-level precision/recall and final answer correctness. An LLM judge scores free-text final answers; the paper reports **97% agreement** with human judgment on a 500-item check. This still calls for independent review of high-risk medication answers; aggregate agreement is not a clinical safety guarantee.

## Evaluation

In the consulted PDF's Table 3, the best o4-mini configuration—multi-turn retrieval plus code—gets **0.35 resource precision**, **0.68 recall**, and **0.50 answer correctness**. Multi-turn retrieval without code has **0.71 recall** but only **0.20 answer correctness**; retrieving more correct resources is insufficient if the model cannot interpret them. Single-turn retrieval plus code scores **0.33 answer correctness**. Table 4 shows the top multi-turn configuration's correctness ranging **0.44–0.50** across the evaluated backbones. Do not compare these directly with other papers' medication-safety scores: tasks, data and grading differ.

The error analysis finds wrong FHIR resource-type selection, overly narrow queries, missed linked resources, and incorrect parsing after successful retrieval. A concrete medication failure is missing the link from `MedicationRequest` to the referenced `Medication` resource, so the agent never obtains the drug name. Other errors include mixing encounters and misreading standardized codes. The result suggests explicit schema-aware access and deterministic parsing may be more useful than adding unconstrained agent turns.

## Limitations

**Visible in the paper:** Real MIMIC provenance, English questions, selected single-patient QA, FHIR R4 mapping assumptions, 32k model contexts and an LLM correctness judge. It does not study actual clinician use or medication-risk decisions. Because many questions have no gold resources, report the paper's special precision/recall handling for empty cases when replicating comparisons.

**For this thesis:** FHIR resource-ID supervision is easy to create for synthetic structured events but harder for free-text notes. Citation to a resource is not proof that a medication is active as of the consultation. Synthetic tests must include event time and availability time; a resource arriving later cannot justify an earlier recommendation. The benchmark evaluates read-only answers, so it is closer than action-ordering benchmarks to an advisory assistant, but still lacks physician assessment.

## Implications for the thesis

Generate each synthetic question with a gold **answer, minimal supporting source IDs, consultation cutoff and expected no-answer/uncertainty status**. Measure retrieval recall/precision, event-state interpretation, final answer quality and evidence support separately. Include FHIR-like linked medication resources if using structured synthetic data, plus human-readable notes with contradictory dates. A simple deterministic resolver is an essential baseline for code-linked and timestamped fields. Ask physicians to review the subset of medication-risk answers where a correct-looking final statement may conceal a wrong or missing source.

## Further references

1. [P61 MedAgentBench](P61-medagentbench.md): broader interactive FHIR tasks and real de-identified profiles.
2. [P04 EHRAgent](P04-ehragent.md): structured EHR tool use.
3. [P06 Synthea](P06-synthea.md): synthetic FHIR-compatible trajectories.
4. [P55 medication discontinuation](P55-medication-discontinuation.md): temporal medication-state labels.
