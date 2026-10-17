# P64 — AMREC: conversational medication reconciliation

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P64. Deo, R. C., Goto, S., Jain, T., Meier, S., & Patel, R. (2025). *A conversational artificial intelligence agent for medication reconciliation and review*. **medRxiv** preprint. DOI: [10.1101/2025.06.16.25329719](https://doi.org/10.1101/2025.06.16.25329719).
- **Official source:** [medRxiv full-text page](https://www.medrxiv.org/content/10.1101/2025.06.16.25329719v1.full).
- **Year and publication:** 2025 preprint; peer review/final publication not established.
- **Historical source-check status:** **Partial AI-assisted first-pass note** from the medRxiv page's search-indexed methods/results excerpts on 1 October 2026. Direct full-page/PDF access returned 403 in this session. Verify complete source, tables, data provenance and any later version before substantive thesis use.
- **Thesis question:** How should an assistant distinguish the imported prescription list from what a patient actually reports taking, including corrected strength, schedule, as-needed use and stopped drugs?
- **Review traceability:** Exploratory P64 under draft protocol v0.1. Provisional **core medication-reconciliation comparator**, conditional on full-text appraisal; formal search retrieval and eligibility pending.
- **Query retrieval:** Targeted web discovery, not a verified Scopus export hit.

## Problem and contribution

Medication reconciliation begins with an imperfect candidate list and asks a person to confirm, correct, remove or add entries. AMREC combines a structured dialogue flow with a trained extractor that turns free-text prescription instructions into fields. The workflow is patient-facing, while this thesis proposes physician assistance over synthetic histories; the transferable contribution is the **state distinction and explicit confirmation**, not the dialogue interface itself.

## Data and method

The indexed methods describe inspection of **965 de-identified prescription signatures** to derive syntax, then **57,000 simulated signatures** for model training. This is a mixed real-source/simulated-text development process, not a wholly synthetic longitudinal patient dataset. A fine-tuned Llama-3.1-8B-Instruct model extracts **18 prescription elements**. The agent checks an imported candidate list with the user, branches to a new entry if strength/formulation differs, asks whether use is as-needed, and accepts newly reported medications. The exact training/test split and per-field denominators need full-text verification.

## Evaluation

The indexed results report **98.3% element-level accuracy** on an independent signature test set. This should not be read as 98.3% fully correct medication lists or safe reconciliation. In **179 designed dialogue tests**, the base model failed **75**, whereas the fine-tuned version failed **5**; the latter failures involved deviations and digressions. Only **two users** are described in a small text/speech usability test, each confirming or correcting ten existing signatures and adding two medicines. These outcomes are developer tests, not a physician-use trial or evidence of reduced adverse drug events.

## Limitations

**Source-access limit:** The direct medRxiv page was inaccessible, so detailed denominators, study design, limitations and any conflicts of interest require verification in the full PDF. The paper is a preprint.

**Thesis-specific appraisal:** Exact prescription instruction extraction differs from resolving whether a medicine is currently taken or clinically appropriate. Self-report and imported records can both be wrong; a disagreement should be shown to a clinician rather than silently merged. The small usability test cannot support general claims across ages, languages or clinical settings. Portuguese wording, spelling variants and complex temporal changes would need separate synthetic tests.

## Implications for the thesis

In synthetic scenarios, represent **ordered**, **administered** and **patient-reported** medications separately, with dates, dose, frequency, PRN status and evidence. Include corrections, discontinuations, restarts, two-phase dosing, misspellings and an unlisted over-the-counter drug. Evaluate exact element capture, patient-level active-list correctness, unresolved discrepancies and the quality of the physician-facing explanation independently. Defer any claim that AMREC's reported extraction score predicts safe risk alerts until the full paper is checked.

## Further references

1. [P55 medication discontinuation](P55-medication-discontinuation.md): active/stopped/neither from EHR snippets.
2. [P63 dual-stream reconciliation](P63-dual-stream-reconciliation.md): source separation and extraction error cascade.
3. [P58 ChemoTimelines](P58-chemotimelines.md): medication-event timeline aggregation.
