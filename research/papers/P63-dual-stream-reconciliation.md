# P63 — Dual-stream clinical discrepancy detection

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P63. Pugh, S. L., Yang, E., Sutherland, A. M., & Breschi, A. (2026). *Detecting Clinical Discrepancies in Health Coaching Agents: A Dual-Stream Memory and Reconciliation Architecture*. Proceedings of the 11th Machine Learning for Healthcare Conference, **PMLR 340**, 1581–1612.
- **Official sources:** [PMLR publication](https://proceedings.mlr.press/v340/pugh26a.html); [full author PDF](https://arxiv.org/pdf/2604.27045).
- **Year and publication:** 2026 peer-reviewed conference paper. Numerical detail below is from the accessible arXiv author PDF; compare with the final PDF before thesis citation.
- **Historical source-check status:** AI-assisted reading of full author paper, methods, Tables 2–4, discussion and limitations on 1 October 2026; student/final-version verification pending.
- **Thesis question:** How should a clinical assistant reconcile a newly reported medication change with a possibly stale EHR entry without silently overwriting either source?
- **Review traceability:** Exploratory P63 under draft protocol v0.1. Provisional **core medication-reconciliation method candidate**; formal retrieval, eligibility and reviewer decision pending.
- **Query retrieval:** Targeted web discovery, not a verified Scopus export hit.

## Problem and contribution

The paper studies a conversational wellness coach, where a patient's recent statement may conflict with a structured, older FHIR record. It maintains **separate narrative and clinical streams** and flags contradictions or information gaps with source-resource references. This is relevant to the thesis even if the proposed assistant talks primarily to physicians rather than patients: a current note, an old medication list and a new self-report need distinct provenance and temporal status. A discrepancy is a matter for clinical review, not an automatic update of the chart.

## Data and method

The dataset is **hybrid**, not fully synthetic. It combines **432 real de-identified coaching sessions** from 26 patients with **243 generated clinical sessions**, yielding **675 sessions**. The authors construct patient-matched **Synthea FHIR bundles** and use a model to insert scenarios into the real transcript sequence. This makes the benchmark useful for method ideas, but the full transcripts cannot be adopted under the thesis's synthetic-only rule. A synthetic-only derivative would have to generate both narrative and chart independently, then verify coherence.

An extraction model turns conversation updates into memory deltas. The reconciliation engine compares these memories against a read-only FHIR summary and labels **agreement, contradiction, information gap or no clinical relevance**, plus severity, safety-critical status and cited FHIR resources. The evaluation compares three stages: extraction alone, reconciliation using gold memories, and the full extraction-plus-reconciliation pipeline. It tests detection by replaying fixed transcripts, **not** by assessing live physician interaction or downstream alert handling. The severity and safety-critical gold labels were created during scenario generation, rather than independently adjudicated by clinicians.

## Evaluation

On the **243 synthetic scenarios**, isolated reconciliation detects **84.4%** of designed discrepancies, with **86.7% safety-critical recall**. In the complete pipeline, detection falls to **70.8%** and safety recall to **75.9%** (Table 2). The **13.6-percentage-point** difference in detection is attributed to lost clinical detail during extraction, such as a drug name disappearing when an adherence statement is compressed into a general lifestyle memory. Resource-informed detection likewise falls from **76.5% to 62.6%**. Exact severity match is only **28.0%** in isolation and **25.5%** end-to-end, so a high discrepancy detection rate should not be described as reliable alert prioritization.

MedicationRequest-linked scenarios have **89.1% isolated** versus **77.2% full-pipeline** detection (Table 3). AllergyIntolerance shows 100% isolated detection but only six scenarios and 66.7% full-pipeline detection; it is not evidence of robust allergy handling. The authors report extraction recall declining as conversations lengthen. A second model changes the trade-off: its isolated detection is **73.3%** versus 84.4% for the primary model. Thus the architecture's outcome is model- and pipeline-dependent.

## Limitations

**Acknowledged:** Real coaching transcripts are paired with approximate Synthea profiles rather than those patients' actual charts; generated clinical dialogue may miss real ambiguity; severity and safety labels are model-generated; the system has not been validated prospectively with real patient conversations, real matched records or clinician-adjudicated labels. The action taken after an alert is outside the evaluation.

**For this thesis:** A note and an EHR field can each be stale, and the paper's read-only clinical stream is not a definitive truth source. Resource references support traceability but not the correctness of medication status. Its coaching setting differs from a physician-facing review task, so human-use claims must be tested separately. Do not transplant the paper's safety-critical recall as an estimate of actual medication harm prevention.

## Implications for the thesis

Keep structured medication orders, note statements and patient-reported use as **separate evidence streams**, each with timestamp and provenance. When they disagree, produce a discrepancy with a reason and a request for clinician confirmation, rather than overwriting a source. In synthetic evaluation, score (1) extraction of the exact drug/dose/status, (2) recognition of the disagreement, (3) source-citation correctness, (4) severity calibration against clinician labels, and (5) whether the final assistance is useful and appropriately cautious. Add long histories where compression loses one clinically decisive medication detail.

## Further references

1. [P55 medication discontinuation](P55-medication-discontinuation.md): local active/stopped/neither status.
2. [P60 MedCache](P60-medcache.md): temporally valid patient-state representation.
3. [P62 FHIR-AgentBench](P62-fhir-agentbench.md): resource retrieval and answer interpretation as separate outcomes.
