# P28 RxNorm clinical drug normalization reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P28. Nelson, S. J., Zeng, K., Kilbourne, J., Powell, T. and Moore, R. (2011). *Normalized names for clinical drugs: RxNorm at 6 years*. **Journal of the American Medical Informatics Association 18(4)**, 441–448. [DOI: 10.1136/amiajnl-2011-000116](https://doi.org/10.1136/amiajnl-2011-000116).
- Official sources: [article full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC3128404/); [NLM publication listing](https://www.nlm.nih.gov/research/umls/rxnorm/history_and_pubs.html).
- Year/publication: 2011, peer-reviewed resource/method paper.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Abstract, Introduction, content model, use cases and distribution discussion consulted.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how can different names for the same medication be mapped before checking allergies or interactions?
- Review traceability: exploratory P28, likely background terminology candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal query hit and eligibility pending.
- Query retrieval: unverified exploratory reference; no database export hit claimed.
- Extraction/appraisal: US National Library of Medicine terminology, not a patient dataset or DDI benchmark. Reported counts belong to the January 2011 release.

## Problem and contribution

Clinical records contain brand names, generic names, strengths, forms and codes from several vocabularies. Matching raw strings can miss equivalent drugs or collapse clinically different products. RxNorm supplies normalized names and stable concept identifiers (RxCUIs), with explicit links among ingredient, clinical drug and branded drug levels. The paper explains how this common representation can support exchange and decision support.

## Data and method

The normalized clinical-drug concept comprises **ingredient(s), strength(s) and dose form**. Names and relationships incorporate **11 external source vocabularies** as of the paper. The January 2011 release had **more than 61,000 non-obsolete unique names**, a historical figure rather than current coverage. A brand label and its generic clinical drug may share ingredient relationships while retaining product-level distinctions. The authors describe monthly releases, editorial normalization and links to source codes; the paper is a terminology description, without patient-level sampling or an ML train/test split.

The article notes that RxNorm names and codes have different rights from some contributed proprietary attributes. The publication says access to the distribution involved a UMLS license and source-specific rights; today's NLM terms need checking if data are used. US-market terminology may not cover Portuguese market products or local abbreviations adequately.

## Evaluation

The paper illustrates mapping and adoption, not a controlled test of medication extraction from noisy clinical notes. Its >61,000 count says nothing about recall on European Portuguese medication lists. The same ingredient can occur in several strengths and forms, and compound products contain multiple ingredients. Thus a successful string-to-RxCUI link is an intermediate result, not an interaction determination. No comparison with DrugBank or a clinical false-alert benchmark is reported.

## Limitations

**Acknowledged by authors:** determining exactly what is on the market remains difficult; source vocabularies differ and some content is proprietary. Normalization necessarily uses defined levels of abstraction.

**Identified for this thesis:** RxNorm is US-oriented and historical release statistics cannot be extrapolated to current Portuguese prescribing. Ingredient-level matching can overgeneralize an allergy or DDI; product-level matching can miss a class concern. Abbreviations, misspellings and brand names in synthetic European Portuguese notes require separate validation, with a manual review state for unresolved mappings.

## Implications for the thesis

Represent each medication mention with the original text, extracted dose/form, candidate normalized concept(s), confidence and temporal status. Resolve generic–brand aliases before evaluating P26-style allergy conflicts or P27-style DDIs, but retain both ingredient and product level. Add synthetic adversarial cases for combination drugs, look-alike names, dose-form changes and Portuguese brand aliases. Measure normalization accuracy separately from downstream clinical alerts, and abstain when the entity remains ambiguous.

## Further references

- [P27 DrugBank](P27-drugbank-5.md): interaction knowledge after normalization.
- [P26 allergy reconciliation](P26-allergy-reconciliation.md): allergen hierarchy and name-matching challenge.
- [P29 DDI corpus](P29-ddi-corpus.md): relation extraction from text rather than terminology matching.
