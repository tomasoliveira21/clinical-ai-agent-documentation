# P36 European Portuguese clinical NER benchmark reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P36. Elvas, L. B. and Carvalho, C. (2026). *Domain-specific versus general large language models: a review and empirical benchmark in real medical texts*. **Scientific Reports 16**, article 24933. [DOI: 10.1038/s41598-026-62884-7](https://doi.org/10.1038/s41598-026-62884-7).
- Official source: [publisher full text](https://www.nature.com/articles/s41598-026-62884-7).
- Year/publication: 28 July 2026, peer-reviewed review plus proof-of-concept experiment.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Abstract, search-method/flow paragraphs, empirical methods, results and discussion inspected; underlying 20 reports not accessed.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: should European Portuguese clinical entity extraction use a domain-adapted encoder or a general local LLM, and how should this be measured?
- Review traceability: exploratory P36, provisional core language/method candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal search hit and eligibility pending. **Its PRISMA counts belong only to this different review and must never populate this thesis's flow.**
- Query retrieval: unverified exploratory reference; no thesis-run hit claimed.
- Extraction/appraisal: **20 real European Portuguese clinical reports**, 149 gold entities, same local CPU-only setup; not a synthetic prototype dataset. Separate scoping review of NER/IE literature.

## Problem and contribution

For structured extraction, generative LLMs may be slower and less accurate than targeted encoders despite greater flexibility. The paper surveys recent NER/IE work and directly compares MediAlbertina-1.5B with quantized Llama variants on a small European Portuguese clinical NER task. Its strength for this thesis is the local language variety and the explicit accuracy–runtime comparison. It does not evaluate a physician-facing longitudinal RAG agent.

## Data and method

The empirical study applies each model to the same **20 clinical reports and 149 annotated entities**, with relaxed entity and strict span matching and document-level bootstrap intervals. Llama runs use the same schema/system prompt and two few-shot examples; MediAlbertina is a token-classification model. All run on a common CPU-only local machine. Energy/CO₂ are **estimated** from runtime and assumed 30 W CPU draw, not measured at the wall. The review component searches Scopus and Web of Science for 2022–2025 studies; its own search funnel is not a template of numerical results for this thesis.

## Evaluation

The abstract reports **micro-F1 0.430** for MediAlbertina and **≤0.123** for tested Llama variants, mainly due to under-extraction. Runtimes for 20 reports were **79 seconds** for MediAlbertina and **1,791–7,476 seconds** across Llama variants, a **23–95×** difference under this setup. The absolute encoder F1 of 0.430 is itself modest; the result demonstrates relative advantage on this small task, not clinical-grade extraction. Cross-paper F1 scores elsewhere in the article use different corpora and matching rules and cannot be directly compared.

The review's reported PRISMA narrative has an **internal arithmetic discrepancy**: 192 retrieved − 28 duplicates = 164; 164 − 90 screen exclusions = 74; then 74 − 40 full-text exclusions = **34**, whereas the text claims **47 included** (Results). The discrepancy needs checking against its figure/supplement and should not be reproduced as a valid count. It is a useful reminder to automatically reconcile this thesis's own flow arithmetic.

## Limitations

**Authors' stated/inherent:** proof-of-concept sample of 20 reports and 149 entities; a single language/corpus, particular locally quantized Llama models and prompts; CPU-only runtime and estimated—not instrumented—energy. Larger external studies are needed before broad generalization (Abstract/Methods).

**Identified for this thesis:** the data are real and cannot become the project's synthetic evaluation corpus. NER entity spans are only the first step in a medication/allergy timeline; the study does not score negation, current-vs-historical status, retrieval, grounded answers or alert safety. A different LLM, hardware or tuning could change the relative outcome. The PRISMA arithmetic discrepancy means its literature-count narrative should be cited cautiously.

## Implications for the thesis

Include a simple extraction baseline, possibly rules or a locally available Portuguese encoder, before adding a general LLM for every subtask. In the synthetic European Portuguese benchmark, score exact and relaxed medication/allergy spans, assertion state and time separately; report model, prompt, hardware and latency. Use an LLM where it adds measurable value in cross-event reasoning or explanations rather than assuming it is superior for token tagging.

## Further references

- [P35 Brazilian Portuguese extraction](P35-brazilian-portuguese-extraction.md): language-variety and label-design contrast.
- [P22 ConText](P22-context.md): assertion state after entity identification.
- [P28 RxNorm](P28-rxnorm.md): normalize recognized drug mentions.
