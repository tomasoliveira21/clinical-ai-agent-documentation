# Two-week exploration plan

Goal: arrive at the meeting with an evidence-based synthesis, two scope options, and questions the supervisors can resolve. This plan uses working days and should be adjusted to availability and the actual meeting date.

Indicative target: screen 15–20 references, read 5–7 carefully, compare 3 data sources, complete 2 documentary spikes, and prepare a 2–3-page synthesis. If time is limited, reduce the number of papers while preserving the quality of the notes.

## Progress as of 27 September 2026

- Completed: reviewed the repository's README and exploration plan against the supplied proposal and the student's clarification.
- Completed: drafted the [six-sentence problem statement and three clinical questions](problem-statement.md) for an agent assisting physicians using synthetic patient records.
- Completed: added the [initial proposal in English](../docs/proposal/README.md) with provenance and separate qualifications.
- Completed: prepared the [P01 MedRAG first-pass reading note](papers/P01-medrag.md), including results verified against the source with their experimental conditions, the authors’ limitations separated from those identified during reading, and implications for the thesis.
- Completed: prepared the [P02 longitudinal clinical summarization reading note](papers/P02-temporal-clinical-summarization.md), including checked results, temporal evaluation boundaries, limitations, and five candidate questions for synthetic trajectories.
- Completed: prepared the [P03 TIMER reading note](papers/P03-timer.md), including checked results, supplement review, public resource availability, and six proposed temporal scenarios using fully synthetic histories.
- Completed: prepared the [P04 EHRAgent reading note](papers/P04-ehragent.md), including checked benchmark results, execution versus answer quality, memory feedback requirements, resource availability and implications for structured tools over synthetic histories.
- Pending: student review of these drafts, deeper appendix reading if needed, and inspection of actual synthetic record samples. No model experiment has been run.

These are AI-assisted research outputs, not a record of the student's personal reading. Day 1 has a draft deliverable; the paper notes associated with Days 2–4 and 6 are prepared, while synthetic-data inspection, follow-up reading and student review remain pending.

## Working-day plan

| Day | Work | Observable outcome |
| --- | --- | --- |
| 1 | Restate the problem, user, and tasks in plain language; open the first references | One page describing scope and questions |
| 2 | Read MedRAG and inspect Synthea documentation/samples | First reading note and list of required fields |
| 3 | Read Kruse et al.; identify tasks requiring dates and multiple encounters | Critical note and 5 temporal questions |
| 4 | Read TIMER; follow cited references and later work | Comparison of methods and threats to evaluation validity |
| 5 | Inspect NHS synthetic notes and compare them with Synthea | Data spike with a provisional recommendation |
| 6 | Read EHRAgent; compare structured queries, text-only RAG, and direct context | List of baselines and differences in information access |
| 7 | Check RxNorm, DDInter, and openFDA | Pharmacological knowledge spike and coverage questions |
| 8 | Read ALCE and Ragas documentation; design evaluation | Metrics matrix and examples of failures |
| 9 | Write a synthesis across the literature and two scope options | 2–3 pages with evidence, limitations, and a proposal |
| 10 | Review gaps, rehearse the explanation, and prepare the meeting | Agenda with desired decisions and next steps |

Reserve the remaining days for catching up on reading, rest, and revision. Avoid spending the fortnight choosing vector databases or frameworks.

## What to bring to the meeting

- The problem and main hypothesis, each in one sentence.
- A table of the most relevant papers: task, data, comparison, metrics, and limitations.
- A preferred dataset candidate, an alternative, and identified gaps.
- A proposed experimental comparison, with expected outcomes defined before implementation.
- Two scope options and 4–6 specific questions.

The initial files in this repository help with screening but do not count as completed personal reading. A working prototype is not necessary to demonstrate progress at this meeting.
