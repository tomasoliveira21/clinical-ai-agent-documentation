# P50 — LLM co-pilot for medication safety

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P50. Ong, J. C. L. et al. (2025). *Large language model as clinical decision support system augments medication safety in 16 clinical specialties*. **Cell Reports Medicine 6(10), 102323**.
- **DOI or official URL:** [Publisher article / DOI 10.1016/j.xcrm.2025.102323](https://www.sciencedirect.com/science/article/pii/S2666379125003969); [PubMed Central full-text record](https://pmc.ncbi.nlm.nih.gov/articles/PMC12629785/); [author sample code/data](https://github.com/Liyuan1Y/CDSS-LLM-Cookbook).
- **Year and publication:** 2025 peer-reviewed journal article. A 2024 arXiv predecessor uses **12 specialties/23 vignettes** and should not be conflated with this final 16-specialty study.
- **Historical source-check status:** AI-assisted **partial reading** on 1 October 2026 from publisher abstract and indexed official PubMed Central full-text excerpts; the live journal/PMC page did not render through the research tool. Full final tables/supplement and critical verification pending. Zotero link: pending.
- **Thesis question:** Does an LLM-based medication review tool improve a healthcare professional's detection of drug-related problems compared with professional-alone and model-alone use?
- **Review traceability:** New exploratory P50 under draft protocol v0.1. Provisional **high-priority core comparator candidate**, subject to formal search, full-text verification and task boundary. Run/record/report/study IDs and final decision pending.
- **Query retrieval:** Publisher/PMC discovery, not a verified Scopus export hit.
- **Extraction/appraisal:** Abstract and indexed PMC method/results/discussion excerpts below; reconcile abstract and body before formal numerical use.

## Problem and contribution

The study addresses **medication-chart review** across complex fictional clinical vignettes and tests an LLM clinical decision-support system in three modes: model alone, pharmacist alone and **pharmacist plus model**. This directly supports the thesis's human-assistance framing. It tests actual pharmacist performance in a prospective crossover **vignette** experiment, not autonomous clinical deployment or outcomes in real patients.

## Data and method

The final paper's abstract reports **91 error scenarios embedded in 40 vignettes across 16 specialties**. Indexed full-text methods say **six pharmacists** from two tertiary hospitals participated, four junior and two senior, with assistance/no-assistance arms separated by a washout period. A multidisciplinary expert panel assigned drug-related-problem and harm labels. The vignettes have complex comorbidities and medication lists; the excerpt gives a median of 13 medication orders and says **29/91** error scenarios could cause serious harm. The three common classes were inappropriate dosage regimen, adverse reactions/contraindications and significant drug–drug interactions. The article's discussion says “90 different errors” while abstract/method/result excerpts say 91, so verify the denominator in the final PDF before quoting subgroup metrics.

The study validates five models with native and retrieval-augmented configurations, drawing on pharmacological sources such as drug monographs/dosing protocols. Indexed methods describe LlamaIndex auto-merging retrieval and standardized structured prompts. The best validation model, **Claude 3.5 Sonnet native**, was selected for the co-pilot condition. This means the paper does **not** demonstrate that RAG is necessary for the chosen co-pilot model; indexed results say RAG improved accuracy/recall for the other tested models but slightly reduced Claude's measured accuracy. This is a useful warning against assuming more retrieval always helps.

## Evaluation

The publisher abstract reports **61% accuracy** for pharmacist+LLM co-pilot, with precision **0.57**, recall **0.61** and F1 **0.59**. The indexed body excerpt instead reports co-pilot **61% (SD 17.7)** versus pharmacist-alone **46% (SD 21.1)** accuracy; precision **0.57 vs 0.52**, recall **0.61 vs 0.46**, and F1 **0.49 vs 0.45**. The **F1 discrepancy (0.59 abstract versus 0.49 body excerpt)** needs inspection of the final table, metric definition and possible indexing/rendering error before formal citation. The indexed text also says the mean accuracy difference among care modes was **not statistically significant (p = 0.38)** despite a 32.6% relative point-estimate improvement. Do not describe the effect as established significant benefit.

For serious-harm scenarios, the indexed excerpt says model-alone detected **52%** and co-pilot **66%**. These are sensitivities within a small, constructed subgroup, not observed harm prevention. Co-pilot performance was worse on inappropriate dosage regimens, a clinically important negative finding. The study did not directly compare the LLM tool against a conventional knowledge-base CDSS, according to its discussion excerpt. Thus a claim that it beats traditional CDSS would exceed the accessible evidence.

## Limitations

**Acknowledged in indexed article text:** Single-study vignette design, dosing variability across regions and institutions, potential for misleading model suggestions, and no standardized direct comparison with traditional CDSS; the paper frames the work as a proof of concept. Its abstract notes the strongest results in the co-pilot setting but cannot establish live patient safety.

**Identified for this thesis:** The small clinician sample, open-label crossover design and reused vignette material could affect behaviour and generalizability. A pharmacist's medication chart review is related to but distinct from a physician's longitudinal record summary. The reference corpus, local drug recommendations and case mix may not transfer to Portuguese synthetic histories. The abstract/body F1 and 90/91 differences require final full-text reconciliation. No as-of-time medication state, allergy-refutation or claim-level citation outcome is established in the accessible excerpts.

## Implications for the thesis

Use a **human-in-the-loop evaluation question**, if feasible: does a physician or clinical reviewer with the agent identify more relevant historical evidence and potential medication risks than without it, while avoiding misleading suggestions? For an initial prototype, design fully synthetic vignettes with separately adjudicated drug-problem labels and stratify by serious harm, dosing, interaction and false-alert cases. Keep retrieval and model-only baselines under matched conditions; P50's selected co-pilot model was native, not necessarily RAG. Specify that evaluation on synthetic cases is preparatory and does not establish real-patient benefit.

## Further references

1. [P47 HELIOT](P47-heliot.md): complementary synthetic adverse-reaction alert comparator.
2. [P25 DDI detection](P25-ddi-detection.md): interaction false positives and case construction.
3. [P30 alert overrides](P30-alert-overrides.md): workflow cost of clinically irrelevant alerts.
