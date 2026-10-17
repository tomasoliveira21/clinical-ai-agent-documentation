# P32 Synthea validity reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P32. Chen, J., Chun, D., Patel, M., Chiang, E. and James, J. (2019). *The validity of synthetic clinical data: a validation study of a leading synthetic data generator (Synthea) using clinical quality measures*. **BMC Medical Informatics and Decision Making 19**, 44. [DOI: 10.1186/s12911-019-0793-0](https://doi.org/10.1186/s12911-019-0793-0).
- Official source: [publisher full text](https://link.springer.com/article/10.1186/s12911-019-0793-0).
- Year/publication: 2019, peer-reviewed validation study.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Abstract, Methods, Results/Table 3, Discussion and limitations consulted.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: which aspects of a generated EHR are realistic enough for a physician-assistance evaluation, and which require targeted construction?
- Review traceability: exploratory P32, provisional core synthetic-data validity candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal search hit and eligibility pending.
- Query retrieval: unverified exploratory reference, not a claimed Scopus hit.
- Extraction/appraisal: **SyntheticMass**, 1,193,439 generated Massachusetts residents from a historical Synthea version; compared with public real-world aggregate measures, not patient-level real EHR access.

## Problem and contribution

“Synthetic” describes privacy/provenance, not necessarily realism. The authors test Synthea by calculating clinical quality measures and comparing them with observed state and national rates. This is more informative than checking only demographic resemblance, because a physician-assistance benchmark depends on *what happens after clinical decisions*, including adverse and non-ideal outcomes.

## Data and method

The study chooses four measures with compatible Synthea modules and public comparators: colorectal-cancer screening, COPD 30-day mortality, hip/knee replacement complications and blood-pressure control. It applies measure definitions to SyntheticMass and compares aggregate rates; bootstrapping supplies confidence intervals. The simulation contains encounter, procedure, diagnosis and medication histories but is calibrated primarily for US demographics and selected process pathways. No model training/test split is involved; this is a data-validity audit.

## Evaluation

The article abstract reports colorectal screening **248,433/394,476 (63%)** versus **77.3% Massachusetts** and **69.8% US**; a later Methods/Results calculation reports **215,919/314,355 (68.7%)** under a different eligibility implementation (Results). The difference in denominator and rate should be clarified before reusing a single screening figure. COPD mortality was **3/409 (0.7%)** using strict inclusion versus roughly **7–8%** in reference populations; expanded eligibility produced **5.7%**. The generated dataset showed **zero** recorded postoperative complications for the selected hip/knee measure and **zero** controlled-hypertension numerator cases, versus non-zero real-world comparator rates. The results indicate reasonable modeling of some care processes but poor modeling of several post-intervention outcomes in that Synthea version. The reported rates do not establish today's Synthea behavior.

## Limitations

**Acknowledged by authors:** only four modules and one quality measure per module; comparator measures mostly use claims rather than the synthetic EHR data structure; coding differences can affect calculated rates. The findings might understate realism in untested modules.

**Identified for this thesis:** a synthetic assistant benchmark that only includes ideal guideline-concordant journeys would make risk detection artificially easy or clinically unrepresentative. Aggregate measure agreement does not verify temporal consistency of an individual medication/allergy history, nor correctness of a generated answer. A national US comparator is not a direct reference for Portuguese care. The abstract/body screening-denominator discrepancy deserves a manual check of exact inclusion rules.

## Implications for the thesis

Use Synthea as a **scaffold**, then inject explicitly labeled deviations and adverse/contradictory events for the thesis tasks: stopped and restarted drugs, conflicting allergy entries, missed follow-up, and outcome changes after treatment. Validate synthetic scenarios at three levels: schema and chronology, clinical plausibility of the event sequence, and known ground truth for each question/alert. Report generation version and scenario construction; do not claim realism from the Synthea label alone.

## Further references

- [P06 Synthea](P06-synthea.md): generator design and data model.
- [P31 Asclepius](P31-asclepius.md): a different way to generate synthetic notes from public cases.
- [P34 synthetic EHR bias](P34-synthetic-ehr-bias.md): demographic representativeness and LLM-generated records.
