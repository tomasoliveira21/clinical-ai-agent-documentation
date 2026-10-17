# P29 DDI corpus reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P29. Herrero-Zazo, M., Segura-Bedmar, I., Martínez, P. and Declerck, T. (2013). *The DDI corpus: An annotated corpus with pharmacological substances and drug–drug interactions*. **Journal of Biomedical Informatics 46(5)**, 914–920. [DOI: 10.1016/j.jbi.2013.07.011](https://doi.org/10.1016/j.jbi.2013.07.011).
- Official sources: [publisher article](https://www.sciencedirect.com/science/article/pii/S1532046413001123); [authors' corpus page](https://hulat.inf.uc3m.es/drugddi/DrugDDI.html).
- Year/publication: 2013, peer-reviewed corpus paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Official abstract, highlights and corpus description checked; complete annotation manual and data not downloaded.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: what annotated text is available for extracting drug entities and interaction statements from literature?
- Review traceability: exploratory P29, provisional background/data-resource candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal run hit and eligibility pending.
- Query retrieval: unverified exploratory reference, not a Scopus export hit.
- Extraction/appraisal: **1,025 documents** from drug-information and literature sources, not EHR patient histories or synthetic clinical cases.

## Problem and contribution

Interaction knowledge often resides in free-text pharmacological descriptions. The corpus provides manually marked pharmacological substances and interacting drug pairs, including pharmacokinetic and pharmacodynamic relations. It supports development and comparison of *text relation extraction* systems. This is an upstream knowledge-acquisition task, distinct from deciding whether a doctor should be alerted about a particular patient's active regimen.

## Data and method

The paper reports **792 DrugBank texts** and **233 MEDLINE abstracts**, with **18,502 pharmacological-substance mentions** and **5,028 annotated DDIs**. The authors developed annotation guidelines and two-annotator quality checks; their highlights report inter-annotator agreement generally above 0.80. The corpus was used in the SemEval-2013 DDI Extraction Task. The two source types differ stylistically: curated interaction entries are more formulaic than abstracts, so aggregate benchmark performance may hide domain-specific errors.

The original corpus page presents academic-research access, but exact current download conditions and any reuse of DrugBank-derived text require checking before including source content in a project artifact. The paper's numbers are annotations in texts, not counts of confirmed adverse events in patients.

## Evaluation

The principal evaluation of this *resource paper* is annotation quality and usefulness as a shared-task gold standard, not the clinical performance of a particular model. The reported high agreement supports label consistency under the guideline, while it does not prove that relation labels capture severity, dose, co-exposure or causality. Any model trained and tested on this corpus should report document-source-specific performance and prevent document leakage; no thesis-model accuracy follows from the corpus publication itself.

## Limitations

**Acknowledged/inherent:** a text corpus depends on annotation conventions and source distribution; it covers pharmacological relation mentions rather than the full context of a patient.

**Identified for this thesis:** DrugBank snippets may bias models toward explicit interaction wording, whereas physicians' notes can be abbreviated and temporal. The dataset is in English and does not measure European Portuguese medication extraction. It cannot serve as the sole benchmark for clinically appropriate alerts, nor as ground truth for synthetic patient harm or causal adverse reaction. Licensing must be checked independently of article accessibility.

## Implications for the thesis

Use P29 to define a separate evidence-extraction experiment only if the thesis scope includes mining external text. For the initial physician-assistance prototype, prefer a small versioned, curated interaction evidence set and synthetic patient scenarios. If experimenting with extraction, evaluate drug span detection, relation type and evidence sentence separately, then test whether a detected relation actually applies to active medication windows and clinical conditions.

## Further references

- [P27 DrugBank](P27-drugbank-5.md): a source from which many corpus descriptions were selected.
- [P25 DDI detection](P25-ddi-detection.md): case-level reasoning and false positives.
- [P28 RxNorm](P28-rxnorm.md): normalized drug identity for downstream matching.
