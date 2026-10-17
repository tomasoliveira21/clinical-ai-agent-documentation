# P43 Clinical decision-making limitations reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P43. Hager, P., Jungmann, F., Holland, R., et al. (2024). *Evaluation and mitigation of the limitations of large language models in clinical decision-making*. **Nature Medicine 30**, 2613–2622. [DOI: 10.1038/s41591-024-03097-1](https://doi.org/10.1038/s41591-024-03097-1).
- Official/author sources: [publisher record](https://www.nature.com/articles/s41591-024-03097-1); [institutional copy of publisher PDF](https://push-zb.helmholtz-munich.de/deliver.php?id=35883); [PubMed](https://pubmed.ncbi.nlm.nih.gov/38965432/); [author analysis code](https://github.com/paulhager/MIMIC-Clinical-Decision-Making-Analysis).
- Year/publication: 2024, peer-reviewed journal article.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Publisher PDF abstract, dataset/methods, performance discussion and stated limitations inspected.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: why are medical exam or summary scores insufficient to justify autonomous clinical decisions, and which robustness tests should a physician-support agent face?
- Review traceability: exploratory P43, provisional core safety/evaluation candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal run hit and eligibility pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed export hit claimed.
- Extraction/appraisal: **2,400 real MIMIC-IV-derived patient cases** across appendicitis, cholecystitis, diverticulitis and pancreatitis. The dataset cannot be incorporated into this thesis's synthetic-only prototype.

## Problem and contribution

Multiple-choice exams do not test information gathering, robust instruction-following, guideline adherence or changing decisions as more findings arrive. The authors simulate an iterative clinical pathway in which models can request examinations/tests and then diagnose/treat, plus a full-information “second-reader” condition. This is a more demanding evaluation of clinical decision-making than simply asking for an answer after giving the complete vignette.

## Data and method

The curated MIMIC-CDM dataset contains **2,400 unique emergency cases** with four abdominal diagnoses: **957 appendicitis, 648 cholecystitis, 257 diverticulitis and 538 pancreatitis** (Methods/Figure 1). It includes history, physical findings, laboratory and imaging data, with procedures for making diagnostic information available to a simulated agent. Some experiments present all useful information at once; others require the model to choose which data to request. The authors compare diagnosis, information requests, guideline-concordant treatment, instruction following and robustness to order/phrasing. Because of MIMIC usage/privacy conditions, several corporate API models including GPT-4 were not tested in the same way (Discussion), so “all LLMs” must be read as “the tested models.”

## Evaluation

The published abstract reports that tested models were **significantly worse than physicians across the studied pathologies**, often missed guideline steps, struggled to interpret lab results and were sensitive to the order and amount of input. The Discussion reports that supplying all diagnostic tests could *reduce* model accuracy versus a subset. In model comparisons, a medical-domain model had **73% mean diagnostic accuracy** versus **68%** for the best iteratively evaluated OASST model, but that model could not take part in the full interactive pathway; these numbers therefore should not be treated as interchangeable end-to-end scores. The study also tests small instruction wording changes and nonexistent-tool requests, underscoring operational reliability rather than just endpoint accuracy. It does not measure the specific thesis tasks of allergy reconciliation or DDI alerting.

## Limitations

**Acknowledged by authors:** only four abdominal pathologies and a simulated information-access environment; real-world access restrictions force responses when information is unavailable; automation bias and human–AI interaction effects were not evaluated; broader presenting complaints would be needed for autonomous-use claims (Discussion). Model selection reflects the study period and MIMIC conditions.

**Identified for this thesis:** physician-assistance is narrower than autonomous diagnosis, so the paper warns against overclaiming rather than proving a modest assistant impossible. Conversely, even if a synthetic prototype performs well, that does not establish safe real-world use. Real-data cohort findings may differ under intentionally constructed synthetic cases. To avoid circularity, synthetic ground truth should specify which information is available at each step, and evaluation should include cases where more evidence reverses an earlier answer.

## Implications for the thesis

Frame the tool as a **physician-review aid**: retrieve and summarize dated facts, identify candidate contradictions/medication risks, show evidence and uncertainty, and leave decisions to the clinician. Test robustness to shuffled note order, irrelevant additions, paraphrased questions, incomplete information and contradictory later evidence. Score requested action and evidence use separately from final answer, and add explicit safety failure categories. Do not present benchmark success on synthetic cases as clinical deployment readiness.

## Further references

- [P42 clinical summarization](P42-clinical-summarization.md): documentation quality does not imply decision safety.
- [P30 alert overrides](P30-alert-overrides.md): clinician behavior around medication alerts.
- [P41 Attribute or Abstain](P41-attribute-or-abstain.md): evidence and appropriate uncertainty.
