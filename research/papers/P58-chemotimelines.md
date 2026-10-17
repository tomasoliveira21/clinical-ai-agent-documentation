# P58 — ChemoTimelines: medication-event timelines from notes

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P58. Zhang, T. M. et al. (2025). *UW-BioNLP at ChemoTimelines 2025: Thinking, Fine-Tuning, and Dictionary-Enhanced LLM Systems for Chemotherapy Timeline Extraction*. Proceedings of the 7th Clinical NLP Workshop, 40–56.
- **DOI or official URL:** [ACL Anthology paper](https://aclanthology.org/2025.clinicalnlp-1.6/); [official PDF](https://aclanthology.org/2025.clinicalnlp-1.6.pdf).
- **Year and publication:** 2025 peer-reviewed workshop/system paper.
- **Historical source-check status:** AI-assisted reading of official PDF methods, results and error analysis on 1 October 2026; student verification of full paper/task rules and Zotero link pending.
- **Thesis question:** How can dated treatment mentions from multiple notes be normalized into a patient-level medication timeline, and where do extraction/aggregation errors arise?
- **Review traceability:** Exploratory P58 under draft protocol v0.1. Provisional **core temporal-medication method candidate**; formal search, record/report/study IDs, eligibility decision and reviewer pending.
- **Query retrieval:** Targeted web discovery, not a verified Scopus export hit.
- **Extraction/appraisal:** Official PDF §§2–7, Tables 1–2; shared task's private test annotations limit independent test-error inspection.

## Problem and contribution

Systemic anticancer treatment (SACT) may be planned, delayed, begun, held or stopped, and the evidence sits across many oncology notes with relative or vague dates. This shared-task entry builds patient-level treatment timelines from **raw notes** by extracting note-level drug/time relations and then normalizing/aggregating them. Although chemotherapy is a specialty-specific setting, the two-stage design maps well to the thesis's challenge of reconstructing current and historical medication states from synthetic longitudinal notes.

## Data and method

The ChemoTimelines 2025 subtask 2 split described in the paper has **69 training patients/2,910 notes**, **27 development patients/1,272 notes**, and **53 test patients/2,121 notes**, spanning breast cancer, melanoma and ovarian cancer. These are real EHR notes; the prototype's synthetic-only constraint rules out simply copying them into its corpus. Each target relation connects a SACT entity and a time expression with **BEGINS-ON**, **ENDS-ON** or **CONTAINS-1**. Test labels were private.

The authors compare direct prompting, thinking-mode prompting, dictionary-assisted mention finding, supervised fine-tuning (SFT), SFT followed by direct preference optimization, and an ensemble. All variants first emit note-level triplets; a rule-based time normalization/aggregation stage merges them into a patient timeline. The dictionary variant uses HemOnc terminology and training/development mentions, then an LLM verifies candidates and extracts relations from local sentence windows. A specialist dictionary improves recall but can also match irrelevant abbreviations. Their fine-tuned Qwen3-14B system is a task-specific trained model, not an off-the-shelf zero-shot assistant.

## Evaluation

The official test score is a **timeline-level macro-F1 composite**, not note-level medication-name F1. Table 2 gives **0.678** for SFT, **0.666** for SFT+DPO, **0.644** for thinking plus postprocessing, **0.603** for the ensemble and **0.545** for dictionary plus local context. The ensemble underperformed its parts, and the dictionary approach fell from **0.632 development to 0.545 test**, suggesting vocabulary/domain shift. Table 1 separately reports note-level extraction and timeline-level scores; on development, SFT Qwen3-14B has note-level micro-F1 **0.483** but timeline official **0.644**, illustrating that the metrics and aggregation rules change what a score means.

The paper's development error analysis identifies drug/procedure confusions, missing or malformed time expressions, scheduled-versus-administered ambiguity, treatment abbreviations and class imbalance. It reports that the CONTAINS-1 relation dominates training and is overpredicted relative to BEGINS-ON/ENDS-ON. The authors also found inconsistently annotated scheduled events. Test gold timelines were private, so their detailed error categories were examined on development, not proven to recur at the same rates in the test set.

## Limitations

**Acknowledged or visible in the paper:** The specialty dictionary lacks unseen abbreviations and typographical variants; heuristic temporal normalization can introduce systematic error; class/cancer-type imbalance affects trained models; private test labels prevent detailed test error analysis. Its best result requires supervised task-specific labels and training.

**Identified for this thesis:** A treatment timeline records mentioned oncology therapy and date relations, not an independently adjudicated drug–drug risk or physician recommendation. Specialty-specific jargon and highly selected cancer histories may not transfer to primary-care Portuguese synthetic charts. The paper does not compare a physician with/without assistance, retrieval versus full context, or as-of-time safety alerts. Exact-match note-level span scoring can penalize semantically equivalent drug expressions, so entity and time normalization need explicit rules.

## Implications for the thesis

Keep **event extraction** separate from **patient-level state aggregation** and report both stages. Synthetic notes should include planned-but-never-started therapy, held and resumed drugs, relative dates, ambiguous abbreviations, and a truly active drug; preserve each source sentence. Compare a simple deterministic aggregation baseline with any LLM-derived events. Evaluate start/end timing and false active states, not only drug-name recall. A medication-risk suggestion should use the aggregated state **as of the consultation time**, with evidence links and an uncertain status when notes conflict.

## Further references

1. [P55 medication discontinuation](P55-medication-discontinuation.md): active/stopped/neither labels on local snippets.
2. [P56 RAG versus long context](P56-clinical-rag-versus-long-context.md): therapeutic antibiotic timeline and retrieval comparison.
3. [P57 hindsight bias](P57-clinical-hindsight-bias.md): enforce a decision-time evidence cutoff.
