# P26 Allergy-list reconciliation after drug challenge

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P26. Lo, Y.-C., Varghese, S., Blackley, S. V., et al. (2022). *Reconciling Allergy Information in the Electronic Health Record After a Drug Challenge Using Natural Language Processing*. **Frontiers in Allergy 3**, 904923. [DOI: 10.3389/falgy.2022.904923](https://doi.org/10.3389/falgy.2022.904923).
- Official sources: [publisher full text](https://www.frontiersin.org/journals/allergy/articles/10.3389/falgy.2022.904923/full); [PubMed](https://pubmed.ncbi.nlm.nih.gov/35769562/).
- Year/publication: 2022, peer-reviewed journal article.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Methods, Results and Discussion checked; no underlying encounter-level data inspected.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: can an assistant detect a stale allergy label by comparing longitudinal evidence, while leaving the correction to a clinician?
- Review traceability: exploratory P26, provisional core candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal search-run hit, report ID, eligibility and reviewer decision pending.
- Query retrieval: unverified exploratory reference; no Scopus or PubMed export hit claimed.
- Extraction/appraisal: real US outpatient drug-challenge EHR records from a single health system. Candidate evidence is structured challenge flowsheets, clinical note NLP and the active allergy list; not a synthetic corpus.

## Problem and contribution

After a supervised drug challenge, a negative result may contradict a persistent EHR allergy entry. The authors build a rule-based workflow to compare documented challenge outcomes with the allergy list, producing candidate reconciliation suggestions. The clinical action is *review* of an allergy-list entry, not automated delabeling. This paper addresses a narrower but concrete instance of the thesis's longitudinal contradiction problem: later, higher-quality evidence can change the status of an earlier allergy assertion.

## Data and method

The health system recorded **4,313 patients and 5,312 outpatient drug-challenge notes** over the study period (Methods). The evaluation sampled **200 encounters from 197 patients**. Most were antibiotic challenges (85%); **59% were penicillin challenges**, and approximately **99% of sampled challenges were negative** (Results). Thus the tested workflow mainly concerns safe removal or clarification of labels after a negative challenge, with little evidence about detecting new positive challenge allergies.

The pipeline prioritizes structured challenge flowsheets, applies rule-based NLP to specialist notes when appropriate, and maps challenge agents to allergy-list entries through an allergen hierarchy. It compares result and list state and offers add/delete candidates with a link to supporting documentation. It deliberately avoids some ambiguous challenges, delayed reactions and complex drug matching. The later challenge must be treated as a time-stamped event: an allergy label may be historically accurate before that event yet stale afterward.

## Evaluation

In the 200-encounter evaluation, flowsheets yield a result in **42%**, NLP in **61.5%**, and their combination in **76%**; reported precision for extracted challenge outcomes is **100%, 96.1%, and 98.7%**, respectively (Results). These are result-availability/accuracy measurements, not recall of all true allergy discrepancies.

Manual review identified **14/200 encounters (7%)** with an allergy-list discrepancy. Flowsheets alone surfaced **4/14**, NLP alone **10/14**, and their union **11/14 (78.6%)**; the two methods overlap. Consequently, claiming “76% discrepancy recall” would mix different denominators. Applied more broadly to 5,312 notes, the two routes generated **153** and **202** potential discrepancies, respectively, predominantly delete suggestions; those full-cohort suggestions were not all manually validated. The paper does not supply a comparative modern LLM baseline or externally validated sensitivity on positive challenges.

## Limitations

**Acknowledged by authors:** one institution and its EHR conventions; incomplete structured documentation; NLP rules can miss nuanced or delayed reactions; ambiguous agent-to-allergen mapping; chart workflow can change after a negative challenge. The evaluated sample excludes very short notes (<1,000 characters), so its precision does not extend to them. The single-site, retrospective results cannot guarantee transfer to other documentation styles.

**Identified for this thesis:** the strongly negative challenge mix cannot establish safe automatic addition of newly confirmed allergies. The benchmark should distinguish (1) extracting challenge outcome, (2) matching agent to label, (3) detecting discrepancy at the right time, and (4) deciding whether a clinician should change the list. A suggestion with 98.7% extraction precision may still lead to an inappropriate list action if later re-exposure, brand/generic equivalence or delayed reaction is missed. The real patient records cannot be used in the synthetic-only prototype.

## Implications for the thesis

Build synthetic longitudinal scenarios with a historical suspected allergy, a dated challenge, the result, and a current allergy list. Include unchanged labels after negative tests, newly positive tests, delayed reactions, brand/generic aliases, class-level labels and later re-entry of a deleted allergen. Evaluate outcome extraction, temporal contradiction detection, allergen matching and **clinician-facing suggestion precision** separately. Provide the source event and uncertainty in the alert; never automatically delabel a synthetic patient's chart merely because the model summarizes a challenge as negative.

## Further references

- [P21 temporal relations](P21-i2b2-temporal-relations.md): explicit event order in clinical text.
- [P22 ConText](P22-context.md): assertion status and experiencer for allergy mentions.
- [P06 Synthea](P06-synthea.md): synthetic record generation for a controlled evaluation.
