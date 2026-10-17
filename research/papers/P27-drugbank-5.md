# P27 DrugBank 5.0 reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P27. Wishart, D. S., Feunang, Y. D., Guo, A. C., et al. (2018). *DrugBank 5.0: a major update to the DrugBank database for 2018*. **Nucleic Acids Research 46(D1)**, D1074–D1082. [DOI: 10.1093/nar/gkx1037](https://doi.org/10.1093/nar/gkx1037).
- Official sources: [Oxford Academic article](https://academic.oup.com/nar/article/46/D1/D1074/4602867), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29126136/).
- Year/publication: online 2017; 2018 database issue, peer-reviewed resource paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Publisher abstract, database additions, DDI discussion and table descriptions consulted via indexed official text; full database and its current terms not inspected.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: what type of versioned, explainable drug-interaction knowledge could supplement retrieval for medication safety?
- Review traceability: exploratory P27, likely background/resource candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal search hit, record ID and eligibility decision pending.
- Query retrieval: unverified exploratory reference, not a claimed Scopus result.
- Extraction/appraisal: curated drug knowledge base, not patient records; interaction count and coverage refer to the historical 5.0 release.

## Problem and contribution

DrugBank combines drug identity, chemical/biological properties, targets, mechanisms, indications and interaction information in a searchable resource. The paper documents a major 5.0 expansion. Its value for the thesis is a *possible evidence source and data model*: a drug–drug pair can be linked to a described interaction and provenance. It is not evidence that a particular patient experienced a reaction or that an interaction alert should fire.

## Data and method

The authors report **2,358 approved drugs** and **4,501 investigational drugs** in 5.0, up from 1,836 and 1,219 in 4.0, respectively. Reported DDIs rose from **14,150 to 365,984**. The DDI entries were assembled from regulatory labels and primary literature and also expanded from drug categories (for example, a label warning about a class of enzyme inhibitors). Direct severe pair-specific interactions take precedence over category-derived ones, and some categories carry exclusions. This matters because a rule instantiated from a class can look as precise as a directly documented pair unless provenance and rule type are retained.

The paper describes data curation and resource growth; it does not provide a patient-level train/test split. The 2018 article is **not** a statement about the current online database, download rights or API access. Those must be checked against the current provider terms before any implementation.

## Evaluation

The headline figures are **coverage counts**, not sensitivity, specificity, clinical usefulness or DDI severity validation. An increase from 14,150 to 365,984 entries could improve recall but could also increase irrelevant alerts if used without dose, route, timing and clinical context. The article gives no prospective physician-workflow evaluation and no synthetic-record benchmark. Comparison with another knowledge source would require matched concept normalization, version date and independently adjudicated cases.

## Limitations

**Acknowledged or inherent in the resource paper:** content can be incomplete, category-inferred interactions are broader than direct evidence, and a continuously updated database changes beyond the 5.0 snapshot.

**Identified for this thesis:** knowledge-base membership is not patient-specific causation. A stored interaction cannot establish simultaneous exposure or clinical significance for an individual. Coverage claims from 2018 are obsolete for a 2026 prototype; licensing and access cannot be inferred from the publication's open article. Synthetic medication scenarios need ground truth independent of DrugBank if it is also used for retrieval, or evaluation will be circular.

## Implications for the thesis

Keep drug terminology, interaction evidence and patient context as distinct layers. If an interaction source is later selected, record release/version, interaction provenance (direct pair vs class inference), source statement, effective date and usage rights. Evaluate whether alerts are correct for *active* medications after normalization, including negative pairs and nonoverlapping courses. Make the clinical assistant show why a candidate interaction applies to the record, rather than returning a database relation alone.

## Further references

- [P28 RxNorm](P28-rxnorm.md): normalize ingredient and product names before joining to interactions.
- [P29 DDI corpus](P29-ddi-corpus.md): extracting relations from text is a different task.
- [P25 DDI detection](P25-ddi-detection.md): patient-case false positives despite plausible drug relations.
