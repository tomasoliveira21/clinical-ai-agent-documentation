# P56 — Clinical EHR RAG versus long-context input

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- **Identifier and full reference:** P56. Myers, S. et al. (2026). *Evaluating retrieval-augmented generation versus long-context input for clinical reasoning over electronic health records*. **Journal of the American Medical Informatics Association**, advance article ocag139, published 8 September 2026.
- **DOI or official URL:** [Final journal abstract and DOI 10.1093/jamia/ocag139](https://academic.oup.com/jamia/advance-article-abstract/doi/10.1093/jamia/ocag139/8788301); [PubMed](https://pubmed.ncbi.nlm.nih.gov/42710003/); [author manuscript arXiv:2508.14817v2](https://arxiv.org/pdf/2508.14817).
- **Year and publication:** 2026 peer-reviewed journal corrected proof; author preprint originally submitted in 2025 and revised July 2026.
- **Historical source-check status:** AI-assisted reading on 1 October 2026 of the full author manuscript and final publisher/PubMed abstract. Paywalled final tables could not be checked; student final-version verification and Zotero link pending.
- **Thesis question:** Does targeted retrieval offer better or cheaper access to longitudinal patient evidence than simply supplying recent or very long note context, especially for medication timelines?
- **Review traceability:** Exploratory P56 under draft protocol v0.1. Provisional **high-priority core method comparator**; formal search, record/report/study IDs, eligibility decision and reviewer pending.
- **Query retrieval:** Web discovery, not a verified Scopus export hit.
- **Extraction/appraisal:** Author manuscript §§3–6, Tables 1–4 and Appendix A; final abstract confirms the main qualitative comparison. Separate prompt-token efficiency from total deployment cost.

## Problem and contribution

The authors compare **targeted retrieval** with taking the most recent notes at matched token budgets and with much longer note inputs. Their tasks span simple imaging-event extraction, a clinically relevant **therapeutic antibiotic timeline**, and diagnosis-list generation. This is a close methodological comparator for a proposed RAG assistant over long patient histories: it supplies concrete evidence that the best context policy depends on the requested task, rather than assuming retrieval or a long window always wins.

## Data and method

For each task, the authors sampled **200 hospitalizations** from one US academic system, each at least seven days and at least 15,000 note tokens. Mean note volumes were 74k/108k/75k for imaging/antibiotic/diagnosis tasks, with some much longer charts (Table 1). Only note timestamps and types, not other structured patient fields, were available to the LLM. The antibiotic task uses notes **before** the infectious-disease consultation, whose specialist-curated antibiotic names/date spans become the reference; this avoids exposing the answer note.

The RAG system chunks notes into overlapping 128-token passages, embeds them with BGE-en-large-v1.5 or Qwen3-Embedding-8B, and retrieves 20/40/60 chunks with simple task-specific queries. Comparator inputs are 2,560/5,120/7,680 tokens of most recent notes and up to 64k/120k recent-note tokens. Three LLMs—GPT-5.4-mini, Mistral Medium 3 and DeepSeek V3.1—receive matched text amounts under the same task. The authors' normalized area difference compares **performance over the shared token-budget range**; it is not an absolute F1 increase.

For antibiotic timelines, drug names are normalized to ingredients via RxNorm; the score includes medication names and **Jaccard overlap of predicted versus reference date ranges**. A rule-based comparator reads all anti-infectives from the medication-administration record, but includes prophylactic/unrelated use that the specialist timeline excludes. Imaging ground truth uses structured procedure records; diagnosis references use discharge documentation/billing, with a filtered diagnosis list as the primary target.

## Evaluation

The author manuscript reports that 60 retrieved chunks (<8k tokens) beat 120k recent-note input on imaging F1 by **0.17, 9.83 and 2.15 points** for the three models in that order (§4.1); these are absolute F1-point comparisons under the stated setting. For antibiotic timespan Jaccard, 60 BGE chunks are close to 120k recent notes (differences **−3.51, +3.24, −1.34 points**; §4.2). The reported normalized-area advantages of retrieval across the smaller matched budgets are about **22–33%** for timespan overlap (Table 3), a different metric from those point differences. Diagnosis generation does **not** improve consistently with RAG over matched recent-note input and remains low/flat across conditions.

The most important error finding concerns label observability: in a 70-encounter audit, **22.4% of gold medications** lacked enough information in the full notes to reconstruct the medication and precise span, often because of inter-hospital transfer. At 20 BGE chunks, relevant evidence was missed for **32% of gold medications** (§4.2). Thus end-to-end scores mix irretrievable information, retrieval misses and generation errors; the thesis should separate them before attributing a failure to the model. The study measures input-token efficiency, not full latency or money cost.

## Limitations

**Acknowledged by authors:** One health system; data cannot be publicly shared; billing/discharge-derived diagnosis references and normalization add noise; fixed chunk/query strategies and two embedding models; prompt-token comparison excludes indexing and retrieval costs and long-context prompt caching (§5–6). The final full text was not available in this reading.

**Identified for this thesis:** These real US hospital notes are not reusable as the synthetic Portuguese prototype corpus. A specialist-curated timeline is a task-specific reference, not an adjudicated drug-risk decision. Antibiotic exposure from administration records differs from prescribed/current outpatient medications. The paper has no physician-with-agent condition, patient-level harm measure, citation faithfulness or explicit allergy/refutation task. Matching input tokens does not guarantee equal quality of retrieved evidence or equal total cost.

## Implications for the thesis

Use a **matched-context comparison** on synthetic longitudinal cases: recent notes, long/full context and targeted retrieval should receive the same question, model and answer rubric. Add a medication timeline with active, stopped and resumed events and a clear as-of-date reference; distinguish retrieval recall, correct time span, source support and false risk alerts. Mark synthetic questions as answerable or unanswerable from the visible chart. Measure indexing/query cost as well as prompt tokens if making efficiency claims. Keep a simple RAG baseline before a multi-agent architecture, since this study shows targeted retrieval can already be competitive on the relevant timeline task.

## Further references

1. [P55 medication discontinuation](P55-medication-discontinuation.md): active/stopped/neither labels within notes.
2. [P53 Synthetic Hospital](P53-synthetic-hospital.md): potential synthetic corpus for a matched retrieval experiment.
3. [P02 longitudinal summarization](P02-temporal-clinical-summarization.md): complementary historical-context comparison.
