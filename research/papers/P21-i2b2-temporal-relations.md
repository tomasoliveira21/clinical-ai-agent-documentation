# P21 2012 i2b2 temporal relations challenge reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P21. Sun, W., Rumshisky, A., & Uzuner, O. (2013). *Evaluating temporal relations in clinical text: 2012 i2b2 Challenge*. **Journal of the American Medical Informatics Association 20**(5), 806–813. DOI: [10.1136/amiajnl-2013-001628](https://doi.org/10.1136/amiajnl-2013-001628).
- Official sources: [PubMed record](https://pubmed.ncbi.nlm.nih.gov/23564629/); [author article at PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC3756273/); [Oxford issue/metadata](https://academic.oup.com/jamia/issue/20/5). The PMC full page was temporarily blocked by a browser challenge in this reading; primary-source indexed text was available for methods and results, but tables/supplement could not be fully audited.
- Year/publication: peer-reviewed JAMIA 2013 challenge overview.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Official metadata plus available indexed full-text excerpts reviewed; complete table verification and data access pending.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: which temporal, polarity and certainty distinctions must be explicit before an assistant can call a medication or diagnosis 'current'?
- Review traceability: exploratory P21, provisional **background methodological candidate** under [protocol 0.1](../prisma/README.md#review-protocol). It is an annotation/evaluation task, not a full physician-facing agent. Source/run, record/report ID, formal eligibility and student confirmation pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed query hit claimed.
- Extraction/appraisal: **real de-identified English discharge summaries**, 310 documents and about 178,000 tokens, from two institutions; temporal annotation challenge. Restricted resource, not synthetic prototype records. Exact annotated release and licence still to be checked.

## Problem and contribution

The 2012 i2b2 challenge supplies a shared way to identify events and time expressions in clinical narrative and connect them on a timeline. The organizers define **EVENT** spans (clinical concepts, departments, source/evidential mentions and occurrences), **TIMEX3** spans (date, time, duration, frequency), and **TLINK** relations (before, after, overlap and related interval relations). An EVENT carries type, **polarity** and **modality** (occurred, proposed, conditional or possible); a TIMEX3 carries normalized value and an approximation modifier (Data/Annotation overview). These attributes matter because 'drug prescribed', 'drug not taken', 'may start drug' and 'drug stopped last week' are not the same active-medication fact.

## Data and method

The corpus consists of **310 discharge summaries**, roughly **178,000 tokens**, focusing on clinical history and hospital-course sections. Eight annotators, four with medical backgrounds, annotate documents in pairs, followed by adjudication. The article reports averages of **86.6 events**, **12.4 temporal expressions** and **176 temporal links** per note (Data statistics). Early fine-grained TLINK classes were also merged into **BEFORE, AFTER and OVERLAP** for more robust evaluation, while unmerged labels were retained. The relation inventory includes notions such as DURING, BEGUN_BY and ENDED_BY; this interval structure is more expressive than assigning a single timestamp to each sentence.

Challenge tracks separate (1) EVENT/TIMEX3 extraction from raw text, (2) TLINK extraction with gold events/times provided, and (3) full end-to-end extraction (Methods). The TLINK scoring uses **temporal closure**, so a relation implied transitively by other annotated relations can count. This makes link F-scores specific to this evaluation protocol and different from independent exact-edge accuracy.

## Evaluation

The best challenge system reaches **0.9166 EVENT span F-measure** and **0.6932 TLINK extraction F-measure** in the paper's track analyses. For TIMEX3, the paper describes a primary score combining span F-measure and normalization-value accuracy; the best system has **0.9003 span F-measure** and **0.7291 value accuracy**. Do not report span detection alone as successful date normalization. Average of the top ten TLINK systems is **0.5997 F-measure** (Results). These are historical 2012 shared-task results, not contemporary LLM or QA scores.

Inter-annotator agreement is itself uneven: reported exact span agreement is **0.83 for EVENT**, **0.73 for TIMEX3** and **0.39 for TLINK** before relation closure/merging conventions (Table 1, as indexed). Exact and partial span criteria differ, and a low exact TLINK value shows the difficulty of constructing uncontested gold timelines. The authors find explicit calendar dates easier than relative expressions such as 'the next morning' or 'hospital day five'. EVENT-to-section-time relations are easier than many event–event or event–time links, particularly those requiring relative-date anchoring (Results/Discussion).

## Limitations

**Acknowledged/visible in the authors' analysis:** temporal relation annotation has low agreement for some labels; relative/incomplete times resist normalization; restricting attention to selected discharge-summary sections and merging relation classes trades detail for tractability. The challenge assesses extraction, not the safety of answers to clinicians.

**Identified for this thesis:** a correctly ordered event graph can still be based on an erroneous note. EVENT polarity/modality and TLINK relations alone do not resolve whether a medication was *actually taken* or remains active at a later consultation. The shared-task records are real and access-controlled; Portuguese phrasing and synthetic longitudinal cases need separate validation. The full-text table/supplement was not fully accessible in this pass, so avoid more granular score claims until checked.

## Implications for the thesis

Define a synthetic timeline oracle with event time, note/recording time, explicit intervals, certainty, negation and patient ID. Generate questions where a drug was planned but not started, taken then stopped, restarted after a gap, or mentioned only in family history. Evaluate event detection, date normalization, ordering and final answer separately, with a consultation cutoff. Mark vague times as intervals/uncertain rather than inventing a precise date. Use relation-level and answer-level checks, because an apparently correct answer may rely on an unsupported temporal edge. This paper supports the annotation vocabulary, but does not by itself justify any LLM architecture.

## Further references

- [P03 TIMER](P03-timer.md): modern temporal QA over longitudinal records.
- [P22 ConText](P22-context.md): assertion, experiencer and temporal status of individual clinical mentions.
- [P16 EHRSQL](P16-ehrsql.md): temporal constraints in structured queries and answerability.
