# P57 — Hindsight bias from future clinical information

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P57. Matsuura, M., Kumar, S., Kadam, O., and Weiss, J. C. (2026). *Hindsight Bias in Clinical Temporal Reasoning: How Future Data Exposure Affects Large Language Model Judgment*. arXiv:2609.13454v1; manuscript labelled submitted to ML4H 2026.
- **DOI or official URL:** [arXiv record](https://arxiv.org/abs/2609.13454); [official author PDF](https://arxiv.org/pdf/2609.13454).
- **Year and publication:** 2026 preprint; conference acceptance/peer review not established by the consulted version.
- **Historical source-check status:** AI-assisted reading of methods, results, discussion and limitations in the full PDF on 1 October 2026; appendices selectively checked, student verification and Zotero link pending.
- **Thesis question:** Does revealing post-decision events change a model's judgment about what was supportable at an earlier clinical time?
- **Review traceability:** Exploratory P57 under draft protocol v0.1. Provisional **core temporal-evaluation candidate**; formal search, record/report/study IDs, eligibility decision and reviewer pending.
- **Query retrieval:** Web discovery, not a verified Scopus export hit.
- **Extraction/appraisal:** Paper §§3–6 and selected appendices; distinguish retrospective case reports from the derived synthetic prose conditions.

## Problem and contribution

Retrospective records often disclose the final diagnosis and outcome. If a clinical assistant is asked what a physician could reasonably conclude **at an earlier decision point**, using later information can make an answer look prescient but invalid. This paper proposes paired evaluations: give the same question a timeline truncated at the cutoff or the complete later timeline, and measure whether answers move toward an outcome-consistent trap. The core insight is directly relevant to a longitudinal synthetic assistant, particularly for medication changes and adverse-event risk.

## Data and method

The source material is **171 publicly available PMC case reports**, comprising 40 sepsis and 131 GLP-1/diabetes cases. These are **real published narratives**, not fully synthetic patient histories. Human and LLM time-series annotations represent case events; the authors also generate *synthetic narrative variants* from time series for some input conditions. Such a rewritten narrative does not change the provenance of the underlying cases.

An LLM generated **10 questions per case (1,710 total)**, each with a clinically meaningful cutoff, a prospective reference answer and, for suitable items, a hindsight-trap answer. Four LLMs answered under full versus masked visibility. Some conditions use original retrospective prose alongside a masked time series; the original prose can itself leak outcomes. The strictly controlled conditions use the time series alone or a narrative generated only from pre-cutoff events. A 10% **error-enriched** case sample received human validity review by one physician and three trainees, in paired assignments; this is not independent expert validation of every item.

Outcomes are prospective answer accuracy (Acc), agreement with the hindsight trap (HTR), any paired answer change (AIR), and a stricter hindsight-bias rate (HBR) that requires a correct masked answer to move toward the trap under full exposure. The study uses case-clustered bootstrap intervals. Free responses use an LLM semantic judge; structured answers use exact comparison.

## Evaluation

For naive answering from the original narrative, the paper reports roughly **14–15%** hindsight-trap responses in the two cohorts (§4). In the paired conditions, full future exposure increases hindsight-sensitive answer shifts; one sepsis condition reports **16.0% AIR** and **5.5% HBR**. These are **benchmark response proportions under specific input conditions**, not patient-harm probabilities. The masked condition preserves accuracy while reducing trap attraction in the reported comparisons. A prompt explicitly warning against hindsight attenuates but does not eliminate the effect (Appendix F). The strongest inference comes from conditions where **all** input components are temporally masked; the conditions retaining full original narrative do not isolate future-data exposure cleanly.

## Limitations

**Acknowledged by authors:** Hidden/unanchored reference time can change how a model interprets a question, so not every paired answer change proves psychological hindsight bias; LLM judging affects free responses; published case reports overrepresent unusual teaching cases; timestamp error may place evidence on the wrong side of a cutoff and recorded observation time may differ from true clinical onset. The paper proposes larger, routine-record and counterfactual controls.

**Identified for this thesis:** Questions and many reference/trap answers were LLM-generated; the human audit is small and enriched. Answer instability should not be equated with directional bias, and accuracy/trap subsets have different denominators. The source cases cannot be directly reused under a synthetic-only patient-record constraint. The experiment does not test retrieval, a physician using the assistant, medication state reconstruction or clinical benefit.

## Implications for the thesis

For each fully synthetic case, define **decision time T before generating the question and answer key**. Store event occurrence, record-entry and visibility times separately. During evaluation, restrict retrieval, structured queries and prompts to facts available by T; test a paired full-history exposure to reveal leakage, but score the prospective answer against the T-bounded reference. Include a stopped/resumed drug and a later adverse event so a system cannot use the outcome to overstate what was knowable earlier. Report accuracy, false-alert and directional answer-change measures separately. A text instruction to ignore the future is weaker than enforcing the boundary in the data layer.

## Further references

1. [P54 LongMedBench](P54-longmedbench.md): time-bounded event memory and implicit ordering.
2. [P56 RAG versus long context](P56-clinical-rag-versus-long-context.md): another study that explicitly withholds future notes to avoid answer leakage.
3. [P55 medication discontinuation](P55-medication-discontinuation.md): medication states that need an as-of-date reference.
