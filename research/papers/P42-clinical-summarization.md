# P42 Clinical summarization reader-study note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P42. Van Veen, D., Van Uden, C., Blankemeier, L., et al. (2024). *Adapted large language models can outperform medical experts in clinical text summarization*. **Nature Medicine 30**, 1134–1142. [DOI: 10.1038/s41591-024-02855-5](https://doi.org/10.1038/s41591-024-02855-5).
- Official/author sources: [published record](https://www.nature.com/articles/s41591-024-02855-5); [author manuscript](https://arxiv.org/pdf/2309.07430); [code repository](https://github.com/StanfordMIMI/clin-summ).
- Year/publication: 2024, peer-reviewed journal article.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Publisher page was inaccessible in the browser; claims below were checked against the author preprint (abstract, reader-study results, safety analysis and limitations), so verify against the final journal version before thesis quotation.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how should clinical summaries be judged for completeness, factual correctness, concision and potential harm?
- Review traceability: exploratory P42, provisional core clinical-summary evaluation candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal search hit, report ID and eligibility pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed export hit claimed.
- Extraction/appraisal: four summarization task families—radiology reports, patient questions, progress notes and doctor–patient dialogue—using real clinical text from study datasets; not a synthetic-only experimental corpus.

## Problem and contribution

Shortening clinical documentation can omit important facts or introduce dangerous ones. The authors compare several adapted LLMs on four tasks and supplement automatic text metrics with a **ten-physician blinded reader study**. They explicitly assess completeness, correctness and concision and examine potential medical harm. This is more useful to a physician assistant than a single ROUGE score, though the paper does not test a longitudinal medication-safety agent.

## Data and method

Eight LLMs and adaptation methods are evaluated across radiology, patient-question, progress-note and encounter-dialogue tasks. The reader study compares selected best model summaries against medical-expert summaries for several tasks, with physician judgments. The authors additionally inspect fabricated details and potential harm. Real notes and reference summaries can themselves contain errors; the study argues this weakens treating the reference as infallible ground truth. Some tasks derive from one medical center/ICU context, limiting generalization to other note types.

## Evaluation

The **author preprint** reports that in reader comparisons the best adapted model was preferred in **36%**, rated equivalent in **45%** and the medical-expert summary preferred in **19%** of cases (Figure 7c). This is a comparative reader judgment under the study design, **not** a claim that an AI system is clinically safer than physicians or can replace review. The preprint reports significantly higher completeness for model summaries across three reader-study tasks, with comparable lengths; it also gives an example where the model missed historical hypertension despite including other conditions. The safety analysis found potential harm and fabrication in both human and model summaries. Automatic overlap metrics did not fully track physician judgment, especially where reference summaries had errors.

## Limitations

**Acknowledged by authors (preprint):** limited prompt/temperature search; selected models and tasks; ICU progress notes from one center; results may not generalize to longer, multi-document records; prospective workflow effects remain untested (Limitations/Conclusion).

**Identified for this thesis:** the headline model-versus-expert preference aggregates specific summarization tasks and readers, not allergy/DDI reasoning. A concise and complete summary can still state a medication as active after it was stopped; temporal factuality needs a separate measure. Reader preference may weight readability differently from a rare high-severity error. The published version should be checked before citing precise numbers, since the detailed source inspected was an author manuscript.

## Implications for the thesis

Use a multidimensional evaluation sheet for synthetic summaries: event/medication/allergy completeness, unsupported claims, temporal state accuracy, concision, source citations and estimated clinical consequence of each error. Include clinician review of a sample if supervisors can provide it; keep the assistant's output as a draft for doctors. Compare against a simple chronological event-list baseline, not only an expert prose summary, and report critical errors separately from mean preference scores.

## Further references

- [P07 ACI-BENCH](P07-aci-bench.md): clinical note generation benchmark.
- [P37 FActScore](P37-factscore.md): claim-level factuality.
- [P43 clinical decision-making](P43-clinical-decision-making.md): why strong summary results do not imply safe decisions.
