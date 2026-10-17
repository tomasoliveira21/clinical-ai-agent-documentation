# P33 TriMedPrompt reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P33. Keerthana, G. and Gupta, M. (2025). *TriMedPrompt: A unified prompting framework for realistic and layout-conformant clinical progress note synthesis*. **Journal of Biomedical Informatics 171**, 104927. [DOI: 10.1016/j.jbi.2025.104927](https://doi.org/10.1016/j.jbi.2025.104927).
- Official sources: [publisher abstract and section snippets](https://www.sciencedirect.com/science/article/abs/pii/S153204642500156X); [PubMed](https://pubmed.ncbi.nlm.nih.gov/41110740/).
- Year/publication: online October 2025, peer-reviewed journal article.
- Historical source-check status: **abstract and publisher section snippets read**; full text unavailable in the accessible source, so all detailed methods and numerical claims beyond the abstract remain unverified. AI-assisted first pass; critical verification pending.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how can synthetic clinical progress notes retain recognizable layout and biomedical consistency, and does the data-generation pipeline meet a synthetic-only rule?
- Review traceability: exploratory P33, provisional background/method candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal query hit and eligibility pending.
- Query retrieval: unverified exploratory reference, not a claimed Scopus hit.
- Extraction/appraisal: source combines **real MIMIC-III notes**, public PMC-Patients case reports and PrimeKG; generated output is synthetic, but its inputs include restricted real notes. Exact source counts and split not verified.

## Problem and contribution

Progress notes are useful for patient trajectory modeling but scarce as openly shareable artifacts. TriMedPrompt conditions an LLM on three information streams—real note examples, retrieved clinical case narratives and structured biomedical knowledge—to synthesize notes in formats such as SOAP, BIRP, PIE and DAP. The key question for this thesis is whether note layout and clinical facts can be controlled independently, rather than treating fluent prose as sufficient evidence of a faithful timeline.

## Data and method

According to the official abstract and publisher snippets, MIMIC-III progress notes supply style/context, PMC-Patients case reports are selected by embedding retrieval, and PrimeKG supplies disease-centered structured relations. The prompt pipeline combines them to generate format-conformant notes. Ablations compare input combinations. Because **MIMIC-III notes are real de-identified records**, reproducing this exact pipeline would violate a strict “no real patient data in the prototype” interpretation even if its *outputs* are synthetic. An alternative thesis pipeline could use generated notes as style examples and wholly simulated source facts, but that would be a new method needing its own validation.

## Evaluation

The PubMed abstract reports a **98.6% semantic entity alignment score** with real notes, plus layout adherence, entity extraction comparisons, semantic similarity and controlled ablations. The publicly visible sections state that the full triad outperforms baselines across lexical, structural and semantic dimensions. The denominator, exact alignment definition, confidence intervals, patient-level split and clinician-review procedure were **not verified** from the full paper. Entity alignment is not the same as longitudinal correctness or absence of unsupported events. No paper-derived claim of clinical safety, privacy guarantee or external Portuguese transfer should be made on this evidence alone.

## Limitations

**Authors' stated limitations:** not checked; full Discussion/Limitations unavailable in the accessible view.

**Identified for this thesis:** heavy dependence on real notes may limit reproducibility under the project's synthetic-only constraint; retrieval from case reports can imprint rare-case distribution; a note can meet a SOAP layout yet have incorrect dates, medication state or allergy status. The reported semantic score requires the full metric definition before being compared with another generator.

## Implications for the thesis

Borrow the *idea* of independently evaluating layout, semantic content and temporal consistency, while building from synthetic scenario facts only. For each generated note, compare entity/time assertions to a structured synthetic event ledger and check omissions and inventions. Defer model- or score-level comparisons until full text and supplementary methods are obtained. Do not ingest MIMIC notes merely because the paper labels its final notes “synthetic.”

## Further references

- [P31 Asclepius](P31-asclepius.md): synthetic notes derived from public case narratives.
- [P32 Synthea validity](P32-synthea-validity.md): outcome realism of a simulation scaffold.
- [P34 synthetic EHR bias](P34-synthetic-ehr-bias.md): quality and demographic bias checks.
