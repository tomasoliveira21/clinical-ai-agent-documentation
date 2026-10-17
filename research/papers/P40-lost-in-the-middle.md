# P40 Lost in the Middle reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P40. Liu, N. F., Lin, K., Hewitt, J., et al. (2024). *Lost in the Middle: How Language Models Use Long Contexts*. **Transactions of the Association for Computational Linguistics 12**, 157–173. [DOI: 10.1162/tacl_a_00638](https://doi.org/10.1162/tacl_a_00638).
- Official sources: [ACL Anthology](https://aclanthology.org/2024.tacl-1.9/); [PDF](https://aclanthology.org/2024.tacl-1.9.pdf).
- Year/publication: 2024, peer-reviewed journal paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Abstract, QA setup, Figure 5 results and later model analysis consulted.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: does a model actually use a relevant historical event when that event appears in the middle of a long chart or retrieval context?
- Review traceability: exploratory P40, provisional background long-context-evaluation candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal run hit and eligibility pending.
- Query retrieval: unverified exploratory reference, no Scopus result claimed.
- Extraction/appraisal: general-domain multi-document QA using Wikipedia/NaturalQuestions and synthetic key–value lookup; no clinical chart or patient-safety experiment.

## Problem and contribution

Long input capacity is not the same as reliable use of every part of the input. The authors move the answer-bearing item between the start, middle and end while holding the question and material essentially fixed. Many tested models show a U-shaped accuracy curve, with weaker use of evidence in the middle. This motivates positional stress tests for a longitudinal medical history, where a decisive allergy challenge may be buried among routine visits.

## Data and method

For QA, one passage contains the annotated answer and 9/19/29 passages are distractors, making contexts of **10, 20 or 30 documents**. The authors shift the answer passage across positions and evaluate whether output includes a correct answer. A separate key–value task tests simpler retrieval from long context. Models include historical GPT-3.5, Claude and open models; a GPT-4 subset is also discussed. The manipulation isolates position but does not model contradictory or changing clinical facts.

## Evaluation

Figure 5 shows a consistent tendency for best performance at the beginning/end and worst in the middle. For GPT-3.5-Turbo, multi-document QA can drop by **more than 20 percentage points** under some 20/30-document middle placements; worst performance can fall below the paper's **56.1% closed-book** baseline. Extended-context variants did not automatically eliminate the shape. The paper reports the effect even in a GPT-4 subset, but effect size depends on model and task. These historical model results cannot be directly projected to a 2026 model or a clinical chart.

## Limitations

**Inherent/partly discussed by authors:** answer-containing document retrieval is made known in the experimental design; correct-answer string matching has limited semantic nuance; model versions and prompts reflect the study period. Some distractors may contain reasonable alternate answers, although the authors check an unambiguous subset.

**Identified for this thesis:** simply moving one passage does not reproduce event resolution across notes, missing dates, negation or source reliability. A clinician assistant may use a retriever, summarizer and generator, so position sensitivity can arise at several stages. A longer context or placing “important” facts first could help but must be tested against equally important late counterevidence.

## Implications for the thesis

Construct paired synthetic cases identical except for where an evidence event appears (early, middle, late) in the chart and retrieved bundle. Measure whether the assistant identifies the same allergy status or medication risk, cites the same decisive evidence, and abstains appropriately. Include distractors and later corrections, not just one answer span. Compare full-history prompting with targeted retrieval that preserves event dates, while checking that the retriever did not omit the middle event.

## Further references

- [P17 LongHealth](P17-longhealth.md): longitudinal clinical history benchmark.
- [P02 temporal clinical reasoning](P02-temporal-clinical-summarization.md): clinical event-order reasoning.
- [P41 Attribute or Abstain](P41-attribute-or-abstain.md): evidence citation when long documents are used.
