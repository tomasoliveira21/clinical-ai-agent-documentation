# P31 Asclepius synthetic-note model reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P31. Kweon, S., Kim, J., Kim, J., et al. (2024). *Publicly Shareable Clinical Large Language Model Built on Synthetic Clinical Notes*. **Findings of ACL 2024**, 5148–5168. [DOI: 10.18653/v1/2024.findings-acl.305](https://doi.org/10.18653/v1/2024.findings-acl.305).
- Official sources: [ACL Anthology record](https://aclanthology.org/2024.findings-acl.305/); [21-page PDF](https://aclanthology.org/2024.findings-acl.305.pdf).
- Year/publication: 2024, peer-reviewed conference findings.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. PDF Introduction, Sections 3–4, Figure 4, limitations and appendix result table inspected.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: can publicly shareable synthetic note data support evaluation or development without directly using private EHR records?
- Review traceability: exploratory P31, provisional core synthetic-data feasibility candidate under [protocol 0.1](../prisma/README.md#review-protocol); formal run hit and eligibility pending.
- Query retrieval: unverified exploratory reference, not an exported search hit.
- Extraction/appraisal: 158k generated notes derived from published case reports; *evaluation* includes restricted real clinical notes, so paper evidence and thesis prototype data policies differ.

## Problem and contribution

Clinical note model development is limited by access to patient text. Asclepius transforms public case reports into discharge-summary-like synthetic notes and instruction–answer pairs, then trains 7B and 13B models. The contribution is a shareable clinical instruction dataset and a test of whether a model trained on it can perform several clinical NLP tasks on real notes. The synthetic notes are **transformations of published real case narratives**, not independently simulated longitudinal EHRs.

## Data and method

The authors use PMC-Patients case reports and GPT-3.5-turbo to generate **158,000 synthetic notes** plus instruction–answer pairs. Clinicians helped tune prompts and reviewed random examples for fidelity to the source case. They train Asclepius-7B/13B and compare against general and biomedical open models, GPT-3.5-turbo, and Asclepius-R models trained with real notes. Evaluation sources include MIMIC-III/IV, i2b2, CASI and MTSamples. The test tasks span extraction, abbreviation expansion, coreference, summarization, paraphrasing and QA; this is broad NLP capability rather than prospective clinical decision support.

## Evaluation

The primary automatic judge is GPT-4. Appendix D gives per-source mean scores; for example, on **500 MIMIC-IV samples**, the 13B Asclepius score is **3.45**, Asclepius-R-13B **3.40**, and GPT-3.5-turbo **3.34** under their rubric. These are judge scores for generated responses, not percentages of clinically correct decisions. For **100 clinician-authored DiSCQ questions** filtered for answerability, four clinicians compared Asclepius-13B and Asclepius-R-13B: mean **3.03 vs 3.15**, inter-rater **Krippendorff α = 0.53**, and paired-test **p = 0.18** (Figure 4/Section 4.3). A non-significant difference is **not** a formal demonstration of statistical equivalence. The clinician sample is limited and many other task scores rely on model judging.

## Limitations

**Acknowledged by authors:** training/evaluation mostly on discharge summaries; one-turn instructions rather than interactive clinical work; generated-data model terms; hallucination not extensively investigated (Limitations). The paper's own evaluation uses real clinical notes under their access rules, whereas this thesis plans a synthetic-only prototype.

**Identified for this thesis:** a published case report might include real-person details, even if public and transformed. Its privacy status and redistribution rights should be checked independently. Case-report-derived notes overrepresent interesting or rare cases and do not produce a faithful routine-care prevalence or long history by default. Average response quality on general tasks does not establish allergy/DDI safety, longitudinal consistency or European Portuguese performance. The clinician rating agreement is moderate, signaling the need for a specific, reproducible rubric.

## Implications for the thesis

P31 supports feasibility of synthetic note-based development but suggests two design constraints: explicitly validate generated notes against their source facts and score downstream clinical assertions at event level, not only fluency. For this thesis, use synthetic longitudinal scenarios with known dates, medication activity and allergy status, and keep scenario generation separate from the model being evaluated. If using Asclepius resources, check dataset/model terms and whether public-case transformation satisfies the thesis's intended synthetic-only interpretation.

## Further references

- [P06 Synthea](P06-synthea.md): fully simulated longitudinal EHR generation.
- [P32 Synthea validity](P32-synthea-validity.md): whether synthetic records reproduce quality measures.
- [P34 synthetic EHR bias](P34-synthetic-ehr-bias.md): realism and demographic bias beyond task performance.
