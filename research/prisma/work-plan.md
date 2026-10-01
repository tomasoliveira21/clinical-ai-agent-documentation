# Review work plan

Goal: arrive at the meeting with an evidence-based synthesis, two scope options, and questions the supervisors can resolve. This plan uses working days and should be adjusted to availability and the actual meeting date.

Current priority: establish a reproducible search and selection record, then synthesize the eligible evidence. There is no target number of included papers. The working-session schedule is a planning aid; if screening is incomplete by the meeting, report progress and pending work explicitly instead of selecting only enough papers to meet a quota.

## Progress as of 1 October 2026

- Completed: reviewed the repository's README and exploration plan against the supplied proposal and the student's clarification.
- Completed: drafted the [six-sentence problem statement and three clinical questions](../problem-statement.md) for an agent assisting physicians using synthetic patient records.
- Completed: added the [initial proposal in English](../../docs/proposal/README.md) with provenance and separate qualifications.
- Completed: prepared the [P01 MedRAG first-pass reading note](../papers/P01-medrag.md), including results verified against the source with their experimental conditions, the authors’ limitations separated from those identified during reading, and implications for the thesis.
- Completed: prepared the [P02 longitudinal clinical summarization reading note](../papers/P02-temporal-clinical-summarization.md), including checked results, temporal evaluation boundaries, limitations, and five candidate questions for synthetic trajectories.
- Completed: prepared the [P03 TIMER reading note](../papers/P03-timer.md), including checked results, supplement review, public resource availability, and six proposed temporal scenarios using fully synthetic histories.
- Completed: prepared the [P04 EHRAgent reading note](../papers/P04-ehragent.md), including checked benchmark results, execution versus answer quality, memory feedback requirements, resource availability and implications for structured tools over synthetic histories.
- Completed: prepared the [P05 ALCE reading note](../papers/P05-alce.md) as background on answer correctness versus citation support; its general-domain scores do not establish clinical performance (30 September 2026).
- Completed: prepared [P06 Synthea](../papers/P06-synthea.md), [P07 ACI-BENCH](../papers/P07-aci-bench.md) and [P08 EHR-RAG](../papers/P08-ehr-rag.md) first-pass notes (1 October 2026). They address synthetic trajectories, note provenance and temporal retrieval respectively; P08's reported cross-model comparison needs clarification.
- Completed: prepared P09–P43 AI-assisted first-pass notes (1 October 2026), with paper-specific source and access limits documented in each file. This expands the exploratory reading record but does not constitute a formal review inclusion decision or the student's own critical appraisal.
- Completed: prepared P44–P64 exploratory notes (1 October 2026), including medication-safety comparators P47/P50/P52/P55/P63/P64, the synthetic longitudinal corpus candidate P53, and temporal/evidence comparisons P56–P62. P44/P48/P49 reuse the ArchEHR-QA dataset family; source-access caveats and preprint status remain in each note.
- Completed: prepared the supplementary [S01 NHS synthetic notes](../papers/S01-nhs-synthetic-clinical-notes.md) and [S02 RAGAs](../papers/S02-ragas.md) first-pass notes (1 October 2026); inspect S01 raw files and independently check evaluation metric settings before use.
- Completed: restructured the research workflow around a [draft PRISMA-oriented protocol](README.md), planned queries, search/selection logs, a pending flow diagram and the preserved 66-reference seed inventory.
- Pending: query piloting, formal search execution, deduplication, protocol-based screening, student review of paper notes, deeper reading as needed and inspection of synthetic record samples. No model experiment has been run.

These are AI-assisted research outputs, not a record of the student's personal reading or a completed systematic review. P01–P64 and S01–S02 notes remain available; their formal review eligibility is still pending.

## Next working sessions

| Session | Work | Observable outcome |
| --- | --- | --- |
| 1 | Review scope/criteria and confirm available sources | Protocol choices and source roster recorded |
| 2 | Pilot broad Q0 and focused Q1; check terminology and seed sensitivity | Actual pilot logs, counts and reasons for refinements |
| 3 | Freeze query versions and execute core searches | Full query strings, dates, filters and complete exports |
| 4 | Merge records and deduplicate with provenance | Survivor/duplicate mappings and count reconciliation |
| 5 | Screen titles and abstracts using the criteria | Retain/uncertain/exclude decisions with verification status |
| 6 | Retrieve retained reports and assess eligibility | Retrieval outcomes and explicit full-text exclusion reasons |
| 7 | Conduct documented supplementary/citation identification | Additional candidates screened without duplicate counting |
| 8 | Extract and appraise eligible studies; verify existing notes | Common evidence matrix with source pages and uncertainties |
| 9 | Compare findings and inspect synthetic-data suitability | Bounded research question and proposed evaluation comparison |
| 10 | Reconcile the PRISMA ledger and prepare the meeting | Honest current flow, synthesis and open decisions |

Run steps iteratively where necessary, but preserve query versions and decisions. Assess all records in the chosen formal search set; do not silently cap screening at a convenient number. If volume exceeds the schedule, revise the plan or make a documented protocol amendment before selectively dropping records. Dataset/pharmacological investigations continue after the review establishes which comparisons matter.

## What to bring to the meeting

- The problem and main hypothesis, each in one sentence.
- The search protocol, exact executed queries, current selection counts and unresolved screening work.
- A comparison of assessed papers: task, data, method, metrics, limitations and relevance, labelled by review status.
- A preferred dataset candidate, an alternative, and identified gaps.
- A proposed experimental comparison, with expected outcomes defined before implementation.
- Two scope options and 4–6 specific questions.

The initial files in this repository help with screening but do not count as completed personal reading. A working prototype is not necessary to demonstrate progress at this meeting.
