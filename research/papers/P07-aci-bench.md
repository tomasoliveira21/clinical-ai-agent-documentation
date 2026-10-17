# P07 ACI-BENCH reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P07. Wen-wai Yim, Yujuan Fu, Asma Ben Abacha, Neal Snider, Thomas Lin, and Meliha Yetisgen (2023). *Aci-bench: a Novel Ambient Clinical Intelligence Dataset for Benchmarking Automatic Visit Note Generation*.
- DOI: `10.1038/s41597-023-02487-3`. [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC10482860/) and [publisher page](https://www.nature.com/articles/s41597-023-02487-3).
- Year and publication: 2023, *Scientific Data* 10, article 586; peer-reviewed data descriptor.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Dataset creation, cleaning, validation, baselines, main results and limitations reviewed. Supplementary information, released examples and model code not audited or reproduced.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: can publicly available fictitious clinical dialogues and notes help design **faithful synthetic narrative evidence**, and what do they fail to provide for longitudinal patient-history QA?
- Review traceability: previously identified exploratory reference P07; **background synthetic-data/note-generation candidate (BG-D)**. Formal query retrieval, source/run and record IDs, eligibility decision and student confirmation remain pending under [protocol 0.1](../prisma/README.md#review-protocol) and the [seed register](../prisma/README.md#paper-route-register). A prepared note is not a PRISMA inclusion.
- Query retrieval: unverified exploratory reference; no formal-search hit claimed.
- Extraction/appraisal: fictional English encounter dialogue–note pairs; note generation and source-alignment evaluation. Multi-visit patient histories, physician QA and medication risk alerts are **not the evaluated tasks**.

## Problem and contribution

ACI-BENCH provides a public benchmark for generating a clinical visit note from a doctor–patient conversation. The authors assemble role-played dialogue–note pairs, clean unsupported note content, annotate alignment, release train/validation/test splits and compare note-generation baselines (Introduction; Methods; Data Records). Its value to this thesis is mainly **how to make a synthetic note traceable to its input**. It does not demonstrate that an agent can combine several visits, determine medication status at date T, or detect interactions.

The three dialogue modes are *virtassist* (explicit commands to an assistant), *virtscribe* (instructions to a scribe, with possible pre/post-visit dictation), and *aci* (natural conversation). Experts created or supervised the fictitious encounters and rewrote notes. The original material had been produced for demonstrations and contained imagined EHR facts not grounded in the conversation; the paper's cleaning procedure removed many such spans. This history is important: a note may look clinically plausible while containing facts that the stated source does not support (Methods: Data creation and cleaning; Table 2).

## Data and method

The published corpus has **207 encounter-level pairs**, split into 67 training, 20 validation and three separate 40-encounter test sets (Table 3). Each split includes all three dialogue subsets through stratified sampling. The average dialogue is about 1,300 tokens and the average note about 490 tokens in the paper's statistics. The unit is an **encounter**, not a longitudinal patient trajectory; metadata includes an encounter identifier and names, but the article does not establish multiple dated encounters linked to the same fictitious patient (Data Statistics and Data Records).

The authors divide notes into four contiguous parts: subjective, objective examination, objective results, and assessment/plan. This helps generation and evaluation when complete notes exceed model context or when some sections are absent. Four annotators with medical backgrounds marked unsupported note spans; the paper reports **0.85 partial-span-overlap F1** for annotation agreement. Errors in note facts and automatic speech recognition (ASR) were also corrected. Some unsupported fragments were deliberately left unmarked when removal would damage note meaning, so the released notes should not be assumed to have perfect source support (Methods: Data cleaning; Note division).

The [paper's corpus record](https://doi.org/10.6084/m9.figshare.22494601) and [authors' repository](https://github.com/wyim/aci-bench) are cited as release locations. This note checks those links as reported by the article only; individual files, current licence conditions and their suitability for reuse have not been inspected. The comparison with **163 real family-medicine encounters** used a proprietary consult dataset for technical validation, not as released fictitious patient trajectories (Technical Validation).

## Evaluation

The authors compare transcript-copying, retrieval of a similar training note, fine-tuned BART/BioBART/LED variants, and prompted language models. Fine-tuned models select a checkpoint using the 20-case validation set, then report results on the three 40-case tests. Test 1 is the main table in the paper; the other two are in supplementary material (Baseline Experiments; Tables 3 and 6).

The metrics are ROUGE-1/2/L, BERTScore, BLEURT and **medcon**, an F1 over extracted UMLS concept sets. BERTScore/BLEURT are applied at note-division level because of length constraints. Crucially, **medcon does not incorporate assertion status or concept weighting**: a mentioned drug, a negated allergy, and a current positive finding need additional checks. None of the scores is a direct test of as-of-time clinical truth (Automatic evaluation metrics).

Selected **test-1 full-note** results illustrate the differences between metrics (Table 6):

| Method | ROUGE-1 | ROUGE-2 | ROUGE-L | medcon |
| --- | ---: | ---: | ---: | ---: |
| Retrieval of a training note by UMLS similarity | 43.87 | 17.55 | 40.47 | 33.30 |
| BART fine-tuned for divisions from SAMSum | **53.46** | **25.08** | **48.62** | 48.23 |
| GPT-4 with the paper's prompt | 51.76 | 22.58 | 45.97 | **57.78** |

The BART division model leads these three on ROUGE while GPT-4 leads on medcon; ranking therefore depends on what is measured. The retrieval baseline demonstrates that copying a lexically similar note can score well without generating a note grounded in the new encounter. These are historical baselines on **40 test encounters**, not current model rankings or medication-safety scores. The paper finds division-based generation better than whole-note generation for several fine-tuned models in this setup, but the effect cannot be generalized to every note format or model (Results, Table 6).

For corpus validation, the 20-case ACI validation subset had notes averaging **492 tokens**, compared with **683 tokens** in the sample of 163 real encounters. Annotated note-sentence alignment was **0.95** for ACI-BENCH versus **0.84** in the real comparison sample (Tables 4–5). The higher alignment is partly intentional because unsupported content was removed; it does not prove greater clinical realism. The paper's ASR comparisons found little difference on its automatic scores after transcript correction, while explicitly warning that a small number of medically important transcription errors might still matter (Results; Usage Notes).

## Limitations

**Acknowledged by the authors** (Usage Notes): 207 pairs are small, constructed by a limited group in one US setting, and do not represent the full diversity of complaints, speech or note styles. Creators' socioeconomic and linguistic backgrounds were not sufficiently captured. The paper also recognises that its automatic metrics weight errors uniformly, whereas particular ASR errors could materially affect care. The dataset explicitly lacks modeled links from structured EHR inputs, such as vitals, orders or diagnosis codes, into the note (Methods: Data cleaning).

**Identified during reading and transfer to our use case:**

- The corpus is made of isolated **visit-level** dialogue–note pairs. It cannot by itself supply a multi-visit, dated patient history with medication onset/stop, late-entered records or allergy refutation.
- Although subjects are fictitious, the authoring process drew on clinical experience and real encounter patterns. A publicly released role-played pair is not automatically a fully validated Portuguese patient trajectory; provenance and permitted reuse require a separate check.
- Source-alignment is defined mainly between a note and its transcript. For our agent, the relevant sources can also include structured events and pharmacological references; these need distinct IDs and traceability.
- ROUGE and concept overlap can reward a fluent note with a wrong negation, temporality, dosage or patient. The reported benchmark numbers cannot measure whether a physician-assistance answer is safe.
- Cleaning unsupported facts can simplify the benchmark but removes precisely the ambiguity and conflict that a longitudinal assistant must handle. Controlled synthetic contradictions should be deliberate and labelled, rather than accidental generation errors.

## Implications for the thesis

ACI-BENCH is a useful **design reference for narrative-note provenance**, not an immediate substitute for the [longitudinal synthetic-data investigation](../investigations/001-longitudinal-data.md). If we generate notes from synthetic structured events, preserve a mapping from each material sentence or claim to the event(s) it expresses. Label facts introduced only for readability, and reject unsupported new medications, doses, allergies, dates or test results. The paper's unsupported-span examples can inspire a small manual audit rubric.

For [the evaluation design](../evaluation.md), assess factual consistency and evidence alignment in addition to text similarity. In particular, test negation, active versus discontinued medication, encounter date, patient identity and whether a note contradicts the synthetic source. If a future experiment includes clinical dialogue input, a single-encounter note-generation baseline may be relevant; until then, P07 remains background to the core patient-history review.

## Further references

- [P06 Synthea](P06-synthea.md): use a simulated longitudinal event backbone when evaluating narrative notes derived from fictitious patients.
- [P19 EHRCon](../literature.md): investigate explicit note-versus-table consistency tests for a hybrid record.
- [P05 ALCE](P05-alce.md): distinguish a generated note or answer that cites sources from one whose claims those sources actually support.
