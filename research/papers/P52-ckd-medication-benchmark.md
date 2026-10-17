# P52 — Synthetic CKD medication-review benchmark

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P52. Chuang, K.-C., Lin, H.-J., and Lin, H.-M. (2026). *Frontier Large Language Models for Comprehensive Medication Review in CKD Patients with Polypharmacy: A Trap-Embedded Synthetic Benchmark*. medRxiv preprint, version 1, posted 26 May 2026.
- **DOI or official URL:** [medRxiv record and DOI 10.64898/2026.05.23.26353939](https://www.medrxiv.org/content/10.64898/2026.05.23.26353939v1); [full-text route](https://www.medrxiv.org/content/10.64898/2026.05.23.26353939v1.full).
- **Year and publication:** 2026 preprint; **not peer reviewed** as of this reading.
- **Historical source-check status:** AI-assisted **partial reading** on 1 October 2026: official medRxiv abstract and indexed full-text excerpts (Introduction, Methods, Results, Discussion, Data Availability). The live full-text/PDF returned 403, so unindexed sections, tables and supplement remain unchecked. Student full-text verification and Zotero link pending.
- **Thesis question:** What failure modes should a synthetic, open-ended medication-review benchmark expose, and how should safety-critical omissions and unsupported recommendations be scored?
- **Review traceability:** Exploratory P52 under draft protocol v0.1. Provisional **core evaluation-design candidate**; formal search, record/report/study IDs, eligibility decision and reviewer pending.
- **Query retrieval:** Discovered via web literature search, not a verified Scopus search/export hit.
- **Extraction/appraisal:** Official abstract plus indexed medRxiv methods/results excerpts. Numerators and detailed scoring rules require final full-text/supplement check; all figures below are authors' reports on constructed cases.

## Problem and contribution

Standard medical multiple-choice tests do not require a model to find medication problems without answer options. This preprint instead asks five LLMs to perform **open-ended comprehensive medication review** on synthetic chronic-kidney-disease (CKD) cases. Each case embeds clinical traps such as administration timing, renal dose concerns and interacting drug combinations. The paper is unusually close to the thesis's synthetic-data, physician-assistance evaluation idea, although it tests models alone rather than a physician using an assistant.

## Data and method

The authors constructed **50 fully synthetic cases** from public guidelines: 20 CKD G3a–G3b with 8 medications, 15 G4 with 10, and 15 G5/G5D/transplant with 12. Each has at least two embedded traps; an independent nephrologist reviewed a stratified 15-case sample for gold-standard completeness. The indexed methods say this review added 22 problems, revised 12 and removed/downgraded one; all model outputs were then rescored against a **307-problem** final gold standard. This is a valuable reminder that synthetic labels can be incomplete even when experts design the cases.

Five models—GPT-5.4, Claude Sonnet 4.6, Gemini 3.1 Pro, Grok 4.1 Fast and DeepSeek R1—answered each case three times, yielding **750 outputs** at reported temperature zero. The authors used 13 prespecified scoring decision rules and four hallucination rules. The main endpoint was per-case macro F1; secondary measures included safety-critical omission, adjudicated hallucination and consistency. The data-availability statement says cases, gold standards, raw outputs and code are **available on reasonable request**, not openly downloadable from that statement. No real-patient records were used in this phase.

## Evaluation

The official abstract reports consensus macro F1 **0.41–0.49** across models (Friedman *p* < 0.001), safety-critical omission rates **22–48%**, and principal-investigator-adjudicated hallucination rates **0–54%**. These are model-only, synthetic-case measures, not clinical outcome rates. The abstract reports blinded agreement for gold-item detection **κ = 0.934 on 92 problems**; this does not remove all subjectivity in the broader adjudication process.

Indexed full-text results report that simple, recognizable traps were usually found—full-dose metformin with eGFR <30 in 100% of instances, PPI without indication 98.6%, NSAID in CKD 98.3%—whereas phosphate-binder timing was detected in **10.9%** and a hyperkalemia-related drug combination in **32.5%**. These percentages are pooled within this designed benchmark, with category denominators needing table/supplement verification. Their pattern matters more than the rank of a particular model: context of administration and multi-drug synthesis were much harder than isolated flags.

The indexed Discussion says an exploratory, relaxed reclassification increased F1 from 0.41–0.49 to 0.66–0.82 after excluding some out-of-scope items, but it also reports poor agreement on the boundary of those items (**κ = 0.21**). The relaxed score should **not** replace the strict primary score. The reported initial gold-standard revision and label-boundary sensitivity both illustrate how benchmark design can change apparent performance.

## Limitations

**Acknowledged in indexed author text:** Artificial 8–12-drug cases omit real adherence variation, over-the-counter use and other chart complexity; no human comparator; one main scorer knew model identity during part of adjudication; the authors propose real-patient and human-comparator validation. The preprint has not undergone peer review.

**Identified for this thesis:** CKD specialty and contemporary model lineup may not transfer to a broader Portuguese clinical assistant. The cases are not described as multi-encounter longitudinal histories, so they do not directly test as-of-date medication state or evidence retrieval. No clinician-in-the-loop, RAG-versus-no-RAG, alert burden or actual harm prevention comparison is established. Full scoring rules, category denominators and supplementary materials must be inspected before reusing numerical claims in the dissertation. A synthetic ground truth should itself be double-reviewed and versioned.

## Implications for the thesis

Build a small, explicitly synthetic **open-ended medication review** set with gold problem labels, severity, source note and adjudication rules. Include cases where a currently valid drug is appropriate, where a historical prescription has been stopped, and where administration context changes the answer; score false alarms as well as dangerous misses. Ask a clinical reviewer to audit the gold standard independently, and retain all revisions. Compare answer formats and evidence use; do not treat a multiple-choice benchmark or model-alone accuracy as a proxy for physician benefit. If available, add a physician-with/without-assistant comparison later, since this paper leaves that question open.

## Further references

1. [P50 medication-safety co-pilot](P50-medication-safety-copilot.md): a human-plus-model vignette comparator.
2. [P47 HELIOT](P47-heliot.md): alert selection and synthetic ADR cases.
3. [P25 drug–drug interaction detection](P25-ddi-detection.md): interaction-specific false positives and evaluation.
