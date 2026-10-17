# P47 — HELIOT adverse-drug-reaction support

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P47. de Vito, G., Ferrucci, F., and Angelakis, A. (2025). *HELIOT: LLM-Based CDSS for adverse drug reaction management*. **Knowledge-Based Systems 328, 114184**.
- **DOI or official URL:** [Publisher article / DOI 10.1016/j.knosys.2025.114184](https://www.sciencedirect.com/science/article/pii/S0950705125012250); [institutional final-version record](https://pure.amsterdamumc.nl/en/publications/heliot-llm-based-cdss-for-adverse-drug-reaction-management/); [earlier arXiv v2 full text](https://arxiv.org/html/2409.16395v2).
- **Year and publication:** 2025 peer-reviewed journal article. Earlier preprint v2 dated April 2025 is **not identical** to the final article's described experiments.
- **Historical source-check status:** AI-assisted **partial reading** on 1 October 2026: final publisher/institutional abstract and full earlier v2 preprint consulted. The final published PDF was not accessible through the research tool; its detailed methods, tables and limitations require direct verification. No reproduction or student review. Zotero link: pending.
- **Thesis question:** How should a physician-assistance agent use narrative allergy/reaction history, pharmaceutical data and documented tolerance to avoid both missed risk and excessive alerts?
- **Review traceability:** New exploratory P47 under draft protocol v0.1. Provisional **high-priority core comparator candidate**, subject to formal criteria and final-report appraisal. No verified query hit, run/record/report/study IDs or inclusion decision.
- **Query retrieval:** Publisher and institutional discovery, not a verified Scopus Q1 export hit even though the institutional record links a Scopus publication page.
- **Extraction/appraisal:** Separate *final article abstract* from *earlier preprint body* below. Do not combine version-specific results as if from one experiment.

## Problem and contribution

HELIOT addresses adverse-drug-reaction alerts that ignore free-text notes documenting an individual's prior reactions or tolerance. It combines language-model interpretation of the patient's narrative with structured pharmaceutical information on active ingredients, excipients, contraindications and cross-reactivity (preprint §3). This overlaps strongly with the thesis's medication/allergy assistance question and prevents any claim that such a combination is absent from prior work. The contribution under consideration is more narrowly a controlled evaluation of **dated, fully synthetic, Portuguese longitudinal histories** and how an evidence-grounded assistant handles status changes, if a formal comparative review confirms that gap.

## Data and method

The **earlier preprint v2** describes 1,000 synthetic cases designed with clinicians and a physician, spanning direct ingredient/excipient reactivity, class cross-reactivity with or without documented tolerance, and no-reaction controls (§4.2, Tables 5–7). Experts review case labels with reported Cohen's kappa **0.91** before consensus. The fields include patient ID, proposed drug, clinical note, case class, reaction type and alert type. About **45.5%** of cases require interruptive alerts, **14.9%** non-interruptive alerts and **39.6%** no alert (§4.2). The prototype uses drug/leaflet databases plus prompts, not only an LLM's memory (§3). The preprint does not establish multi-visit longitudinal question answering, explicit as-of-time queries or European Portuguese performance.

The **final 2025 journal abstract**, separately, reports experiments with **three LLMs on synthetic and real-world datasets**, a confidence-based risk-stratification layer and usability feedback. Those elements go beyond the earlier preprint's accessible methods. The final sample sizes, splits, definitions of real-world cases and confidence threshold cannot be assessed from the abstract alone. The institutional repository lists an open final PDF, but the research browser returned HTTP 403 on its file at the time of this note.

## Evaluation

In the **earlier preprint v2**, Table 8 reports macro classification F1 **0.9869** across the 1,000 synthetic cases, averaged over five identical-condition runs, and §5 reports perfectly consistent class outputs across runs. Table 10 compares HELIOT's **455 interruptive alerts** with **959** for a “traditional systems” column, implying a 50.2% reduction within the *constructed case distribution*. This is not a randomized workflow study of actual alert fatigue. The HTML rendering contains apparent table/reporting problems: Table 8 prints one F1 as `0.0.9901`; Table 9 prints F1 1.0000 with a class precision 0.9941; Table 10 HELIOT counts 395 + 455 + 148 = **998**, while the dataset has 1,000 cases. These issues warrant comparison with the PDF and final journal version before citing exact category results.

The **final journal abstract** reports **98.77–99.80% classification accuracy**, zero false negatives for life-threatening reactions, and **50–53%** fewer interruptive alerts across its stated evaluation. These figures belong to the final version and must not be back-attributed to the preprint's dataset or procedures without checking the final text. Its “perfect safety profiles” wording is an author claim for studied cases, not proof of clinical deployment safety. The abstract itself says broader clinical trials remain essential.

## Limitations

**Acknowledged in the earlier preprint (§6.2):** The synthetic sample may miss real-world variation; drug-leaflet extraction can mix pharmaceutical forms; GPT-4o processing can be nondeterministic. Its future-work section calls for more complex multi-drug and temporal-tolerance scenarios. The final abstract acknowledges the need for broader clinical trials.

**Identified for this thesis:** Case construction, expert labelling and evaluation appear tightly coupled in the preprint; no truly independent external clinical challenge set is established in the accessible text. The alert reduction uses a synthetic case mix and an unclear traditional-system comparator. Perfect repeat agreement does not imply classification correctness. The final article adds real-world evaluation and risk stratification, so conclusions about its limits must await full-text reading. Do not generalize its findings to drug–drug interactions, all medication errors or longitudinal Portuguese histories.

## Implications for the thesis

This is a **mandatory close comparator** in the state-of-the-art discussion. The thesis should not merely implement a narrative-plus-drug-database alert. Its evaluation should explicitly compare positive and negative cases, **prior tolerance, later reactions, refuted versus confirmed allergies, drug start/stop dates and as-of-time answers**, using a separately specified gold label and source trail. Compare a simple rule-based baseline with a text/structured combination under matched scenarios; report both false alerts and missed severe risks. Resolve the final-version details before using HELIOT as numerical evidence or claiming novelty. [P26 allergy reconciliation](P26-allergy-reconciliation.md) informs status changes, and [P30 alert overrides](P30-alert-overrides.md) informs why false positives matter.

## Further references

1. [P26 allergy reconciliation](P26-allergy-reconciliation.md): documenting changes to allergy labels after testing.
2. [P25 DDI detection](P25-ddi-detection.md): distinct drug–drug interaction task and false-positive evaluation.
3. [P30 alert overrides](P30-alert-overrides.md): real-world motivation for measuring alert relevance.
