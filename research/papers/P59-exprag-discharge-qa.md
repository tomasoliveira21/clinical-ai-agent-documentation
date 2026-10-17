# P59 — ExpRAG and DischargeQA: retrieval from similar EHR patients

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P59. Ou, J., Huang, T., Zhao, Y., Yu, Z., Lu, P., Shen, Y., & Ying, R. (2026). *Experience Retrieval-Augmentation with Electronic Health Records Enables Accurate Discharge QA*. Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics, 23406–23430. DOI: [10.18653/v1/2026.acl-long.1073](https://doi.org/10.18653/v1/2026.acl-long.1073).
- **Official source:** [ACL Anthology record](https://aclanthology.org/2026.acl-long.1073/) and [full paper](https://aclanthology.org/2026.acl-long.1073.pdf).
- **Year and publication:** 2026, peer-reviewed ACL long paper.
- **Historical source-check status:** AI-assisted reading of the official paper, including methods, Tables 1–6, limitations and appendix, on 1 October 2026; student and dataset-access verification pending.
- **Thesis question:** Does retrieval from similar *other patients* offer a useful comparator to retrieval from the *target patient's own dated record* when supporting a discharge medication decision?
- **Review traceability:** Exploratory P59 under draft protocol v0.1. Provisional **core retrieval/decision benchmark candidate**; formal query retrieval, eligibility and reviewer decision pending.
- **Query retrieval:** Targeted web discovery, not a verified Scopus export hit.

## Problem and contribution

Most medical RAG work fetches general knowledge or passages from the current chart. ExpRAG instead retrieves analogous past patients: a structured EHR ranker first identifies similar people and a text retriever selects relevant paragraphs from their discharge summaries. DischargeQA asks what diagnoses, drugs and follow-up instructions belong in a target patient's discharge plan. This is an important adjacent comparator, but **cross-patient experience retrieval and within-patient longitudinal evidence retrieval are distinct interventions**. A similar patient's prescription is not evidence that the target patient should receive it.

## Data and method

The paper starts with MIMIC-IV and filters a pool to about **28,000 patients** with suitable discharge summaries and counts of coded diagnoses, drugs and procedures. DischargeQA contains **1,280 multiple-option questions**: 436 diagnosis multi-select, 444 medication multi-select and 400 instruction single-select. Correct choices derive from clinician-authored discharge records; GPT-4o helps choose/generate distractors. Thus the *questions are generated from real records*—this is not a fully synthetic patient corpus that the thesis can import without credentialing. The paper describes a 200-question label-to-note spot-check, but that does not establish prospective prescribing safety.

ExpRAG ranks other patients by an equally weighted Jaccard combination of ICD diagnosis, NDC medication and ICD procedure sets. It takes the top 15 by default, then retrieves relevant text from their discharge reports. The principal text-ranker comparator searches the same discharge-report pool, so the contrast isolates patient ranking more than knowledge-source type. The target patient's supplied background uses earlier discharge-note sections, omitting the section containing the target answer. This **section masking** is a useful design pattern for the thesis's as-of-time tests. The reader should additionally inspect whether all structured code features used in a query are available at the simulated decision point; the paper's note-section masking alone cannot prove that for every feature.

## Evaluation

The paper reports an average **5.2% relative improvement** over a text-based ranker across its experiments; this is the authors' aggregate claim, not a 5.2 percentage-point clinical outcome benefit. Table 2 shows task- and model-specific variation. For example, with GPT-4o, medication exact-match accuracy is **9.68%** with ExpRAG versus **4.95%** with the text ranker, and medication F1 is **0.638 versus 0.601**. With Qwen3-30B-A3B, however, medication F1 is **0.355 versus 0.366**: ExpRAG is not best on every metric. Multi-select exact-match accuracy is often low because *all* correct options must be selected. The appendix notes that one smaller model sometimes confuses the target patient with retrieved similar patients.

Table 5 shows uniform weighting outperforming task-focused weights in most reported settings, and Table 6 shows no monotonic gain as more similar cases are retrieved. These matter for a safety-focused agent: more retrieved examples can introduce irrelevant or conflicting medication information. The paper evaluates QA selections, not physician behavior, adverse drug event reduction or evidence-citation quality.

## Limitations

**Acknowledged:** Retrieval uses only coded diagnoses, medications and procedures; query and retrieved cases come from the same MIMIC-IV-derived corpus; cross-institution generalization is untested; questions are multiple-option rather than open-ended. Access to the underlying patient data follows MIMIC/PhysioNet rules, so the thesis's synthetic-only prototype cannot simply reuse the corpus.

**Thesis-specific appraisal:** The method assumes coded similarities are clinically helpful but can copy inappropriate practices if a retrieved case differs in allergies, renal function, chronology or guideline context. Published discharge labels reflect what was documented, not necessarily an independent gold standard for optimal prescribing. Check both **cross-patient contamination** and **decision-time leakage** before borrowing this evaluation design. The benchmark does not directly test a physician-facing assistant reconstructing active medications over multiple visits.

## Implications for the thesis

Use a clearly separated comparator: (A) target-chart only; (B) target-chart plus similar synthetic prior cases if such a pool is constructed. Never treat another patient's prescription as a source citation for the target patient. Include counterfactual synthetic cases with similar coded diagnoses but opposite medication decisions due to allergy, discontinuation or kidney function. Evaluate medication-state correctness, false suggestions, evidence from the target chart and whether a clinician would accept the recommendation. Mask future sections *and* future structured events at each decision point. ExpRAG also reinforces the need to report exact-match and partial-credit metrics separately.

## Further references

1. [P56 clinical RAG versus long context](P56-clinical-rag-versus-long-context.md): tests retrieval from the same patient's history against longer input.
2. [P57 clinical hindsight bias](P57-clinical-hindsight-bias.md): examines the effect of later information on earlier decisions.
3. [P55 medication discontinuation](P55-medication-discontinuation.md): active/stopped/neither state before generating a suggestion.
