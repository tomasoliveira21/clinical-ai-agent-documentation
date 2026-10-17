# P22 ConText reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P22. Harkema, H., Dowling, J. N., Thornblade, T., & Chapman, W. W. (2009). *ConText: An algorithm for determining negation, experiencer, and temporal status from clinical reports*. **Journal of Biomedical Informatics 42**(5), 839–851. DOI: [10.1016/j.jbi.2009.05.002](https://doi.org/10.1016/j.jbi.2009.05.002).
- Official sources: [author manuscript at PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC2757457/); [publisher record](https://www.sciencedirect.com/science/article/pii/S1532046409000744).
- Year/publication: peer-reviewed 2009 article; NIH manuscript available later.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Primary author manuscript methods, results, error analysis and discussion consulted through indexed full-text excerpts; source code/reimplementation not audited.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how can the assistant avoid turning negated, hypothetical, historical or family-member mentions into current patient facts?
- Review traceability: exploratory P22, provisional **background method candidate** under [protocol 0.1](../prisma/README.md#review-protocol). Formal search-run/export, record/report ID, eligibility and student confirmation pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed query hit claimed.
- Extraction/appraisal: English clinical reports across six report types; rule/lexicon-based contextual classification of identified conditions. Real notes, no synthetic prototype data and no end-to-end clinical QA evaluation.

## Problem and contribution

A bare mention of 'pneumonia' may mean active disease, a ruled-out diagnosis, family history or a past event. ConText extends NegEx-style trigger and scope rules to classify **negation**, **experiencer** (patient vs other) and **temporality** (recent, historical or hypothetical) for a *pre-identified* condition mention (Introduction and Methods). It is a statement-context method, not an ontology of current medication use or a full event timeline.

## Data and method

The algorithm starts from default values (affirmed, recent, patient) and changes them when a scoped cue such as 'denies', 'history', 'if' or 'mother's' applies. It includes pseudo-triggers that contain cue words but should not change status, and termination cues that bound their reach. The article reports **143 negation**, **10 historical**, **11 hypothetical** and **26 other-experiencer** trigger terms in its version, plus pseudo-triggers and some time-pattern rules. Explicit temporal durations greater than **14 days** can be marked historical. That 14-day boundary is the study's annotation convention, not a medically universal definition of 'current'.

The study tests portability across emergency, discharge, surgery/pathology, echocardiogram, operative and radiology reports. A blind test set of **120 reports** supports the error analysis; the scope-selection experiment uses **2,377 annotated condition mentions** in development data (Methods/Results, Tables 7–10). In development, extending cue scope to sentence end improves recall for historical and hypothetical mentions in long lists: hypothetical F-measure rises from **0.51** with a six-token window to **0.96** with sentence-end scope, while negation remains about **0.97–0.98** (Table 7). This improvement is on development conditions, not independent test performance.

## Evaluation

The paper reports per-property precision, recall and F-measure conditional on identified condition mentions. On the **blind test**, Table 10 gives emergency-report F-measures **0.95 negation, 0.84 historical, 0.76 hypothetical**; discharge summaries give **0.86, 0.73, 0.96** respectively. Report type and label prevalence matter, and 'other experiencer' examples are too rare for a strong portability claim. These F-measures do not include errors from an upstream clinical-entity detector or errors in a complete physician answer.

The authors' qualitative assessment shows why historical status is harder than negation: chronic disorders may have begun long ago but remain clinically relevant and active now. Their annotators disagreed over whether allergies and social histories count as historical or recent; a simple two-week boundary did not match every clinical interpretation (Discussion 5.1). For this thesis, **historical mention ≠ resolved condition**, and a longstanding allergy can still be active. The paper also shows missed cues, report-specific usage and annotation/implementation errors in its error categories.

## Limitations

**Acknowledged by authors:** cue and scope rules do not completely transfer from negation to historical status; deciding whether a condition is historical often requires explicit times, related events and aspectual state (beginning, continuing, resolved) beyond nearby words. Other-experiencer instances are uncommon; hypothetical and historical annotation depends on conventions and report type (Discussion 5–6).

**Identified for this thesis:** English cue lists need new Portuguese clinical annotation and validation, including European Portuguese terminology. A condition-level rule cannot infer whether a prescription was filled or stopped later. A false 'no allergy' or 'no interaction' answer has asymmetric risk, so ordinary mention-level F-measure is insufficient as a safety endpoint. Translating ConText's simple 'historical' label directly into 'inactive' would misclassify chronic conditions and persistent allergies.

## Implications for the thesis

Preserve assertion, uncertainty, experiencer and event-time attributes for every retrieved clinical claim. Include synthetic adversarial pairs such as 'no known penicillin allergy' versus 'mother allergic to penicillin', 'consider amoxicillin' versus 'started amoxicillin', and 'remote asthma diagnosis' versus 'active chronic asthma'. Evaluate the error effect on the final answer, not just mention tagging. Use explicit status transitions and consultation date to decide current medication/allergy state, and abstain or flag ambiguity when the note's assertion and structured history conflict. ConText is a useful baseline vocabulary and caution about context; it does not establish an English rule set as a validated Portuguese solution.

## Further references

- [P21 i2b2 temporal relations](P21-i2b2-temporal-relations.md): richer event-time relations and modality.
- [P03 TIMER](P03-timer.md): longitudinal temporal QA beyond mention-level cues.
- [P26 allergy reconciliation](P26-allergy-reconciliation.md): clinical workflow for later refutation or confirmation of allergy labels.
