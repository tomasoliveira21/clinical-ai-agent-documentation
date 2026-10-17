# P06 Synthea reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P06. Jason Walonoski, Mark Kramer, Joseph Nichols, Andre Quina, Chris Moesel, Dylan Hall, Carlton Duffett, Kudakwashe Dube, Thomas Gallagher, and Scott McLachlan (2018). *Synthea: An approach, method, and software mechanism for generating synthetic patients and the synthetic electronic health care record*.
- DOI: `10.1093/jamia/ocx079`. [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC7651916/) and [PubMed record](https://pubmed.ncbi.nlm.nih.gov/29025144/).
- Year and publication: 2018, *Journal of the American Medical Informatics Association* 25(3), pp. 230–238; journal article (accepted in 2017, issue dated March 2018).
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Full article's method, validation, discussion and future-work sections reviewed; software, generated records and newer releases not inspected or reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: can a publicly described simulation provide **fully synthetic, dated patient trajectories** suitable as a starting point for testing an agent that assists physicians?
- Review traceability: previously identified exploratory reference P06; **background synthetic-data candidate (BG-D)**, not an evaluation of a clinical AI assistant. Formal query retrieval, source/run and record IDs, eligibility decision and student confirmation remain pending under [protocol 0.1](../prisma/README.md#review-protocol) and the [seed register](../prisma/README.md#paper-route-register). This note does not add a study to the PRISMA count.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed export match inferred from the publication's indexing.
- Extraction/appraisal: data-generation method, disease modules, temporal structure and internal validation extracted below. No LLM, QA accuracy, citation quality, Portuguese notes or physician evaluation is reported in this article.

## Problem and contribution

The authors present **Synthea**, an open-source simulation that generates synthetic patient lifetimes and electronic health records from public demographic/health statistics, care guidelines and modeled disease progression. Their PADARSER approach avoids using individual real EHR records as generator input. The contribution is a transparent, extensible source of longitudinal, coded synthetic records for secondary uses such as software testing and education—not a proof that a clinical AI agent is safe or that generated patients are medically representative in every detail (Background, Objectives and Methods).

Synthea's core idea matters directly to this thesis's synthetic-only constraint: a patient trajectory can be constructed from dated events with sourceable IDs, rather than by anonymizing real patient histories. The 2018 paper describes the method and one early validation; it must not be read as a validation of a later download, a particular disease module, or Portuguese narrative notes.

## Data and method

The 2018 system simulates a patient from birth to death. Disease and care pathways are encoded as inspectable JSON state-transition modules; modules can create encounters, condition onset/end, medication orders/end, procedures, observations, care plans and death. Patient attributes allow modules to interact. The simulation advances in configurable timesteps, **seven days by default**, while handling shorter events such as an encounter within a timestep (Methods, Figures 2–3). A state transition can be conditional, probabilistic or direct; thus a population varies across random runs.

Inputs described in the paper include US Census demographics, CDC prevalence/incidence, NIH reports, medical codes, clinical guidelines and authors' modeled care paths. Table 1 lists major primary-care encounters and causes of years of life lost targeted at the time. Output is a **synthetic US-oriented EHR**, in standard formats including HL7 FHIR and Consolidated CDA. The authors report that one million generated records were publicly available at publication time (Abstract and Results). This historical statement is not a current availability or licence check; no corpus was downloaded for this note.

An important distinction for the proposed case design is that `MedicationOrder` and `MedicationEnd` encode prescriptions and their ends, not independently observed ingestion or adherence (Methods: Clinical states; Table 3). Condition onset may precede diagnosis recorded at an encounter. These distinctions offer useful temporal structure for [CQ01–CQ03](../problem-statement.md), but the paper does not establish robust allergy-confirmation histories, realistic free-text notes or checked drug interactions.

## Evaluation

This is a **data-generator paper**, so its validation asks whether simulated records and populations resemble selected public statistics and care patterns; it does not compare QA models or measure clinician decision outcomes. The main quantitative validation focuses on the type 2 diabetes modules. The authors compare simulated prevalence, complications, medications and age at diagnosis with external Massachusetts/US statistics. Table 2 shows an initial run and three reruns with **1,000 living diabetic patients each**; these are generated patients, not a model-training/test split (Validation, Figure 4 and Table 2).

The initial validation revealed severe errors: around **20% of generated diabetes diagnoses occurred at ages 2–5**, onset after age 52 was absent, and diabetes complications were dramatically overrepresented. The authors report that the first-run diabetic population was about **4,000 times more likely to undergo amputation** and **110 times more likely to experience kidney failure/end-stage disease** than the comparison statistics. They modified transition probabilities afterward (Validation of Synthea). These ratios describe an **early flawed module**, not the final Synthea release.

The rerun columns demonstrate improvement in some outputs but also residual mismatch. For example, in Table 2 the comparator diabetes prevalence is **8.80%** while reruns A–C give **6.79%, 6.86%, 6.60%**; retinopathy's comparator is **40.30%** versus **32.90%, 30.00%, 30.50%**. Oral medication is **63.30%** in the comparator versus **78.30%, 80.10%, 80.60%** in reruns. The authors attribute medication overestimation partly to prescribing that follows the modeled standard of care and complete adherence. They explicitly note that probabilistic runs do not exactly reproduce target prevalence (Table 2 and Discussion). A population-level fit alone would still not prove each individual's timeline clinically coherent.

No held-out clinical QA set, human review of the thesis's target scenarios, confidence intervals for an agent, or measurement of note/citation faithfulness is reported. The quantitative table reports generator validation, so it must not be compared numerically with P01–P05's language-model tasks.

## Limitations

**Acknowledged by the authors** (Objectives, Validation, Table 3 and Discussion): synthetic data are not sufficiently nuanced for clinical discovery outside modeled conditions; some disease-module probabilities were estimates and initial outputs were inaccurate; modules need more rigorous clinical validation. Their future-work table explicitly says that patients always take prescribed medicine, prescriptions are **not centrally deconflicted for drug–drug interactions**, highly detailed physician notes are not produced, and clinicians act perfectly according to modeled care. These are particularly material limitations for a medication/allergy assistance thesis.

**Identified during reading and transfer to our use case:**

- The paper's public inputs and simulated patients support the *synthetic provenance* requirement, but not automatic realism or validity for Portugal, Portuguese-language consultation notes, European prescribing, or the intended medication and allergy scenarios.
- An order's date is not proof of actual use; medication start/end and adherence must be separated in reference labels. A model trained on perfect-adherence records could learn to overstate current medication.
- A drug pair generated by independent modules is neither a validated positive interaction case nor proof of safety. Interaction reference labels require an identified pharmacological source and review; deliberately adversarial scenarios may need controlled construction.
- Narrative notes, contradictions, late-entered information and explicit allergy refutation may need a documented synthetic extension. Adding them after generation risks breaking correspondence with structured events, so their lineage should be checked.
- The article's early evaluation is mostly diabetes-specific and US-oriented. Reusing its numerical validation to claim quality for a new module/version or synthetic cohort would be an unsupported extrapolation.

## Implications for the thesis

Use Synthea as a **candidate substrate for patient trajectories**, not as an automatic answer key or a finished evaluation corpus. For the [dataset investigation](../investigations/001-longitudinal-data.md), first inspect a small current, versioned sample before adopting it: verify stable patient/encounter/event IDs, medication order/end dates, allergy representation, exports, licence, and whether the needed scenario types occur. That inspection remains open; this paper alone is insufficient to select a current distribution.

Before generating narrative notes, build a reference-event table with patient, event and recording times, medication status, allergy evidence, source IDs and a consultation cutoff T. If a narrative extension is required, trace each sentence to synthetic structured facts and mark purposeful omissions or contradictions. For [the evaluation design](../evaluation.md), include explicit cases in which prescription differs from documented use, a medication is discontinued, an allergy is unverified/refuted, and a proposed drug has no validated interaction label. Record the generator version, module set, random seed, scenario edits and any independent clinical review.

The paper strengthens the case for fully synthetic data access, while also warning that **synthetic provenance and clinical validity are separate properties**. Physician-assistance results should therefore be framed as performance on controlled simulated cases, not real-world prescribing safety.

## Further references

- [P32: validation of Synthea with clinical quality measures](../literature.md): inspect later, independent realism checks before finalising the synthetic corpus.
- [P17: LongHealth](../literature.md): compare a different source of fictional, physician-authored clinical cases and its QA design.
- [P05: ALCE](P05-alce.md): use its claim-to-citation distinction when evaluating answers built from generated records.
