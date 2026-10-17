# P30 Medication alert overrides reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P30. Nanji, K. C., Slight, S. P., Seger, D. L., et al. (2014). *Overrides of medication-related clinical decision support alerts in outpatients*. **Journal of the American Medical Informatics Association 21(3)**, 487–491. [DOI: 10.1136/amiajnl-2013-001813](https://doi.org/10.1136/amiajnl-2013-001813).
- Official sources: [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC3994856/); [PubMed](https://pubmed.ncbi.nlm.nih.gov/24166725/).
- Year/publication: online 2013, 2014 journal issue, peer-reviewed observational study.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Abstract, Methods, Results/Table 3 and stated limitations consulted.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how should the usefulness and safety of medication alerts be evaluated in a physician workflow?
- Review traceability: exploratory P30, provisional core human-factors/safety candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal run/export hit and eligibility pending.
- Query retrieval: unverified exploratory reference, not a claimed search result.
- Extraction/appraisal: real outpatient prescribing in one US academic health system (2009–2011); no synthetic data and no LLM intervention.

## Problem and contribution

Clinical decision-support alerts are only useful when clinicians notice and trust clinically relevant ones. High override rates may arise from false or low-value warnings, but an override can also be unsafe. The paper measures both the frequency of medication-alert overrides and whether a stratified subset of override decisions seemed appropriate under expert-derived criteria. It provides a concrete reason to assess an AI assistant's *alert burden* and appropriate prioritization, not just its sensitivity for known risks.

## Data and method

Across three years, **2,004,069 medication orders** generated **157,483 alerts (7.9% of orders)** for 1,718 providers. Eight alert types were studied. The authors reviewed coded override reasons and assessed appropriateness on a **600-override subset**, selected by alert domain, using chart review and consensus criteria. This sample is not a random sample of *all* alerts with the same composition as the full alert stream; domain-specific percentages should not be casually multiplied into population harm counts.

## Evaluation

Providers overrode **82,889 alerts (52.6%)**. The most common generated categories were duplicate drug (33.1%), allergy (16.8%) and DDI (15.8%). Allergy alerts had a **77.4% override rate**. In the reviewed override subset, an average **53%** of overrides were judged appropriate, but this varied sharply by alert type: **92%** of allergy-alert overrides versus only **12%** of DDI-alert overrides were appropriate (Table 3). Inter-rater reliability for appropriateness was reported as **κ = 0.89**. These figures characterize that historical local system and its alert definitions; they do not estimate the performance of a modern AI assistant.

## Limitations

**Acknowledged by authors:** a single organization and historical implementation; appropriateness was assessed on sampled overrides rather than every alert; patient harm after overrides was **not** measured. Local alert settings and criteria can change the observed rates.

**Identified for this thesis:** high override rate alone is ambiguous: it can signal nuisance alerts or unsafe clinician behavior. The striking allergy/DDI appropriateness contrast cautions against one global “alert accuracy” metric. The study lacks a prospective comparison against a no-alert or AI-assisted workflow and does not transfer directly to synthetic European Portuguese records. It does, however, motivate simulation of time cost and false-positive burden.

## Implications for the thesis

Evaluate each alert class separately on synthetic cases: true-positive rate, false alerts per synthetic consultation, positive predictive value at a stated prevalence, severity ranking, evidence quality and clinician-review outcome. Include a clear “no alert” output for irrelevant historical medication pairs, resolved allergies and weak evidence. A physician-facing prototype should make the specific triggering medication and supporting record event visible and permit override with a reason; whether this improves real practice would require later clinician evaluation.

## Further references

- [P25 DDI detection](P25-ddi-detection.md): LLM false positives on negative case controls.
- [P26 allergy reconciliation](P26-allergy-reconciliation.md): outdated allergy labels that can generate low-value alerts.
- [P27 DrugBank](P27-drugbank-5.md): broad knowledge coverage that needs patient-context filtering.
