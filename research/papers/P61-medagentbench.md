# P61 — MedAgentBench: interactive EHR-agent evaluation

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P61. Jiang, Y., Black, K. C., Geng, G., Park, D., Zou, J., Ng, A. Y., & Chen, J. H. (2025). *MedAgentBench: A Virtual EHR Environment to Benchmark Medical LLM Agents*. **NEJM AI**. DOI: [10.1056/AIdbp2500144](https://doi.org/10.1056/AIdbp2500144). An earlier author version is titled *A Realistic Virtual EHR Environment to Benchmark Medical LLM Agents* (arXiv:2501.14654v2).
- **Official sources:** [Final journal landing page](https://ai.nejm.org/doi/full/10.1056/AIdbp2500144), [author manuscript](https://arxiv.org/pdf/2501.14654), [project repository](https://github.com/stanfordmlgroup/MedAgentBench).
- **Year and publication:** 2025 peer-reviewed journal; numeric details below derive from the accessible author manuscript and require a final-version comparison.
- **Historical source-check status:** AI-assisted reading of author PDF methods, results and task table on 1 October 2026; final full text was not accessible in this session. Student/final-version verification pending.
- **Thesis question:** Which parts of an interactive EHR-agent benchmark can inform testing of a **read-only physician assistant** over synthetic longitudinal records?
- **Review traceability:** Exploratory P61 under draft protocol v0.1. Provisional **background or borderline core agent-evaluation candidate**; formal retrieval, eligibility and reviewer decision pending.
- **Query retrieval:** Targeted web discovery, not a verified Scopus export hit.

## Problem and contribution

MedAgentBench evaluates whether an LLM agent can use an interactive FHIR-like EHR to complete clinician-specified tasks rather than answer isolated medical exam questions. This is useful for testing tool selection, retrieval, time windows, structured outputs and invalid actions. It does not, however, directly measure the thesis's likely main outcome: whether a physician is better supported in reviewing a synthetic patient's evolving medication risks.

## Data and method

The author manuscript describes **300 physician-written tasks** in ten categories, based on profiles of **100 patients** with more than **700,000 FHIR data elements**. The profiles are derived from **real de-identified Stanford clinical warehouse cases**, with jittered dates and fake identifying fields. This is a virtual environment with privacy transformations, **not fully synthetic underlying clinical trajectories**. The extracted resources include observations, procedures, diagnoses and medication orders. The authors remove PRN medication orders to approximate administrations, a choice that would be unsuitable for a general medication-state gold standard because prescribed, administered and as-needed states differ.

Half the tasks are information retrieval; half require action payloads. Examples include retrieving a recent lab within 24 hours, ordering a test after a date threshold, and ordering a medication after checking potassium. Agents have limited FHIR functions and at most eight interaction rounds; outcomes are graded by task-specific reference answers or rules. The paper itself is inconsistent: §2.4 says evaluation sent **only GET requests** to avoid reset overhead, while §2.5 describes **POST/action tasks** and action success rates. The intended interpretation may be that action payloads were checked without persisting writes, but this is an inference; inspect final methods/code before citing action-execution claims.

## Evaluation

In the accessible manuscript's Table 3, the best listed model, Claude 3.5 Sonnet v2, reaches **69.67% overall task success**, with **85.33% query** and **54.00% action** success. The task split and exact output formatting matter: invalid function calls and extra prose instead of a required numeric answer cause failures. The appendix reports **23.33%** success for the same model on tasks requiring at least three steps, compared with **100%** on one-step tasks. These are benchmark outcomes under one orchestrator, model generation and grading setup, not estimates of clinical safety or an effect on physician decisions. The manuscript also says "11 models" in its results prose while Table 3 lists **12**; use the table and check the final article.

## Limitations

**Reported/visible:** The environment uses one institutional source and a limited set of FHIR functions, includes no production security implementation or enterprise logging, and uses a simple agent orchestrator. De-identified source records cannot be treated as synthetic-only patient material. The GET/POST methods contradiction and version differences need resolution before citing precise action conclusions.

**For this thesis:** Tool success is a process metric, not an adjudication of whether a drug-risk suggestion is clinically correct, timely or evidenced. A physician-support prototype should avoid making medication-order writes merely to imitate this benchmark. Nevertheless, the benchmark offers useful failure categories: wrong patient, wrong time window, invalid query, malformed response and unsafe attempted action.

## Implications for the thesis

Create **read-only** synthetic agent tasks with a deterministic verifier for patient identity, consultation cutoff, correct resource/time selection and source citation. Include an explicit option to abstain when a medication status is unresolved. If the future implementation exposes tools, log every call and evaluate both final answers and intermediate evidence. Keep FHIR interaction as an optional comparison or later integration step, after the synthetic clinical question and physician evaluation are settled. Record this study's real-data provenance and method discrepancy in any literature synthesis.

## Further references

1. [P04 EHRAgent](P04-ehragent.md): agent interaction with structured EHR data.
2. [P60 MedCache](P60-medcache.md): temporally valid patient memory and readout.
3. [P53 Synthetic Hospital](P53-synthetic-hospital.md): candidate synthetic longitudinal records.
