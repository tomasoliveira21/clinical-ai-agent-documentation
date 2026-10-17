# P35 Brazilian Portuguese clinical extraction reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P35. de Jesus, B. G. A. S., Figueiredo, T. C., Pereira, C. A., et al. (2026). *Benchmarking large language models for clinical data extraction from Portuguese medical notes in a university hospital*. **Cadernos de Saúde Pública 42**, e00145025. [DOI: 10.1590/0102-311XEN145025](https://doi.org/10.1590/0102-311XEN145025).
- Official sources: [SciELO full text](https://www.scielo.br/j/csp/a/VydZ4nGFdvtG36DXrZ8DBmz/?lang=en); [PubMed](https://pubmed.ncbi.nlm.nih.gov/42561294/).
- Year/publication: 31 July 2026, peer-reviewed journal article.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Full-text Methods, Results/Tables 1–2, Discussion and Limitations consulted.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how well do LLMs extract clinical variables from Portuguese notes, and what is lost when multiple encounters are collapsed?
- Review traceability: exploratory P35, provisional background/Portuguese-language candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal search run and eligibility pending.
- Query retrieval: unverified exploratory reference, not a claimed Scopus hit.
- Extraction/appraisal: **real, de-identified Brazilian Portuguese outpatient notes** (2019–2024); cannot be ingested into the thesis's synthetic-only prototype. Study is cross-sectional extraction, not longitudinal status reasoning.

## Problem and contribution

Most clinical extraction benchmarks are English. The authors compare five LLMs on manually labeled cardiology and infectiology records at a Brazilian university hospital, including quantized local models and an API model. Their study demonstrates that Portuguese documentation can be processed with useful accuracy, but performance varies by variable and context. The design also exposes a limitation directly relevant to this thesis: combining encounters and labeling a feature “present” if it appears anywhere destroys event timing.

## Data and method

The Results section reports **155 cardiology patients/1,227 notes** and **174 infectiology patients/1,172 notes**; the Discussion mentions 177 infectiology patients when describing keyword enrichment, so that inconsistency needs checking before citing a single cohort size. The authors select **14 binary variables per domain** and compare GPT-4o mini, DeepSeek-V3, Mixtral-8x7B, LLaMA-8B and Qwen-32B with human-reviewed labels. Consecutive notes for a patient were merged. If different encounters conflict, the reference label favors **presence**; non-mention is classified as **absence** (Methods). This is pragmatic for cohort screening but unsuitable for answering “is this allergy active now?”

## Evaluation

The paper reports balanced accuracy, F1 and recall by variable, with bootstrap intervals and pairwise discordance tests. Qwen-32B had the best mean balanced accuracy: **0.89 (SD 0.07)** in cardiology and **0.91 (SD 0.07)** in infectiology; its F1 means were **0.83** and **0.85**. Highest recall was achieved by different models in each domain. Performance is heterogeneous: in Table 1, cardiology *aspirin use* ranges from **0.59 to 0.96** balanced accuracy across models, while *diabetes* ranges from **0.66 to 0.94**. Mean per-patient processing ranged from **0.9 to 24.2 minutes** in cardiology under the reported setup. These are binary attribute metrics, not measures of temporal, medication-safety or causal reasoning.

## Limitations

**Acknowledged by authors:** no measured inter-rater agreement for the human benchmark; only two specialties; quantization may reduce performance; broad labels such as “tumors” mix heterogeneous concepts; no classical NLP baseline; Brazilian regional spelling not tested. The authors note that concatenating notes may create temporal inconsistencies and conflicting information (Discussion/Limitations).

**Identified for this thesis:** Brazilian Portuguese is not European Portuguese; institution-specific shorthand can differ. A “not mentioned = absent” rule conflates unknown and negative, and “ever present = present” conflates historical and current status. Models might score well on the study's labels while producing unsafe current-medication or allergy answers. The patient-count inconsistency and a commercial collaborator's role warrant clear citation and independent validation, not dismissal of the empirical result.

## Implications for the thesis

Use this as a Portuguese-language baseline and error taxonomy, but design synthetic European Portuguese examples with explicit **present, absent, historical, uncertain, and contradicted** states plus dates. Evaluate entity extraction separately from state/temporal resolution. Retain each encounter as a distinct event rather than concatenating into a timeless text block. Compare a simple rules baseline with any LLM to show where model complexity helps.

## Further references

- [P36 European Portuguese benchmark](P36-european-portuguese-benchmark.md): closer language variety.
- [P22 ConText](P22-context.md): negation, temporality and experiencer in clinical mentions.
- [P17 LongHealth](P17-longhealth.md): long-context clinical history reasoning.
