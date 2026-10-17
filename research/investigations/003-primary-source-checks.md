# Investigation 003: Bounded primary-source checks

Original checks: 10–13 October 2026. Reorganised 17 October to retain original-publication findings and access limitations independently of the removed exploratory tool artefacts. These are assistant source checks, not student reading or final eligibility. The previous audit remains recoverable through [Git provenance](../prisma/provenance.md).

Continue with the [direct execution and selection report](../prisma/runs/2026-10-17/README.md). New access evidence does not silently rewrite the depth of earlier checks.

## Targeted primary-source checks and reading priorities

### 1. SAFE-AI: ontology/rule-based medication-event detection

**Source:** Trujillo et al., [journal DOI](https://doi.org/10.1371/journal.pdig.0001174), [PubMed journal record](https://pubmed.ncbi.nlm.nih.gov/42752617/) and [accessible preprint identity](https://pmc.ncbi.nlm.nih.gov/articles/PMC12724158/). The original abstract describes an ontology-driven, rule-constrained framework evaluated on 300 EMS charts for epinephrine medication errors. This is a close counterexample to novelty framed merely as “LLM + ontology + medication rules”. Its limited event domain, real-data provenance and access depth differ from the proposed synthetic physician-assistance workflow. RDF/OWL/SPARQL implementation details are not verified here.

**Priority question:** what is the actual ontology representation, what is extracted by the LLM, and which calculations/decisions are deterministic? Read the journal Methods before assigning a technology or safety claim.

### 2. PAUSE-Agents: traceable, clinician-reviewed handoff drafts

**Source:** [original preprint](https://www.medrxiv.org/content/10.64898/2026.07.10.26357759v1.full), [PubMed](https://pubmed.ncbi.nlm.nih.gov/42528499/) and [authors' code](https://github.com/amagais/pause-agents). The original results describe 84 briefs and 100 physician reviews: 98.8% of adjudicable claims were verified, while only 62% of briefs had no incorrect claim. Consequently, **38% of briefs contained at least one error**, a qualification missing from the generated report's prominent aggregate accuracy discussion. Claim accuracy is not an error-free-document rate. This preprint is an especially close comparator for structured/narrative synthesis, source attribution, medication state and clinician oversight. It does not demonstrate a controlled advantage over a simpler workflow.

**Priority question:** which safety checks and time cutoffs transfer to a small, synthetic consultation benchmark without copying a six-agent architecture?

### 3. MIRA: medication-aware EHR agent in a sandbox

**Source:** [Nature original article](https://www.nature.com/articles/s41586-026-10675-5). The original study evaluates an autonomous agent through simulated workflows using real MIMIC-IV cases, not fully synthetic patient histories. The reported home-medication reconciliation recall/precision is drug-name-level performance. The 56-patient prescribing review distinguishes free-text instruction usefulness/correctness from numeric-dose and unit accuracy; these are not interchangeable measures. The matched physician diagnostic comparison involves 311 cases rather than all 574 main cases. This is evidence of existing medication-aware agents under controlled evaluation, not proof of clinical benefit for the thesis's assisted mode.

**Priority question:** which narrow medication-status and safety tasks can be adapted for physician review while keeping treatment decisions outside the prototype?

### 4. Text Knows What, Tables Know When: temporal complementarity

**Source:** [arXiv original full text](https://arxiv.org/html/2605.15168v1). The reported 34.8% structured-data absence is **960/2,756 textual events across 19 i2m4 cases**, rather than a general rate for EHRs. The result supports an explicit text-versus-structured-versus-combined experiment, with event and time correctness measured separately. The paper is a preprint using MIMIC-derived data; its small gap-analysis sample and task limit generalization to medication/allergy queries.

**Priority question:** can structured dates disambiguate synthetic narrative events without introducing future information or treating an absent tabular match as an absent clinical fact?

### 5. HPO extraction with MCP: synthetic ontology grounding

**Source:** [original preprint in PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13232345/). Mean F1 improves from 0.46 to 0.72 with ontology tools, but the clinical input comprises **four clinician-authored synthetic genetics notes**. More than 2,000 repeated runs do not create 2,000 independent patient cases. This is useful evidence for comparing tools with internal model knowledge, and for making negation/family-member distractors explicit. It does not establish medication safety, longitudinal reconciliation or a particular Semantic Web implementation.

**Priority question:** can a similar controlled ablation test normalization against the chosen drug/clinical terminology on a broader, varied synthetic set?

### 6. European Portuguese model benchmark: existing P36

**Source:** [original Scientific Reports article](https://www.nature.com/articles/s41598-026-62884-7) and [P36 note](../papers/P36-european-portuguese-benchmark.md). The case study uses 20 European Portuguese clinical reports and a local CPU-based setup. Its NER performance and runtime results should not be generalized to all model families or clinical QA. It supports language-specific validation and compact extraction baselines, and corrects an earlier country attribution.

**Priority question:** which extraction/language checks are needed for synthetic Portuguese notes, separately from the assistant's answer-level evaluation?

These are bounded assisted checks, not a final inclusion list. Full paper-template notes should follow source-level verification, including preprint/journal relationships and licensing/data availability. P02, P03, P04, P15, P17 and P50 still supply important complementary comparisons as complementary comparisons.


## Journal-access update, 13 October 2026

Retrieved [SAFE-AI's journal XML](https://journals.plos.org/digitalhealth/article/file?id=10.1371/journal.pdig.0001174&type=manuscript) and checked Methods and Tables 1–4. Methods describe a directed computational graph, LLM extraction and explicit execution; they do not establish RDF/OWL/SPARQL use. Table 2 reports different overdose accuracies for ontology prompting and SAFE-AI (0.72/0.85), while Table 3 reports zero discordant correctness pairs for those conditions. Reconcile denominators/subsets before reusing superiority claims. Deterministic execution still requires checked inputs, code and clinical predicates. This updates the earlier abstract-only journal access limitation.

