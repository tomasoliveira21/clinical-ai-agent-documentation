# Experimental protocol for the accepted thesis

Updated 30 October 2026. Status: a concrete research protocol, 14 earlier illustrative cards and [three new clinician-review stories](clinical-scenarios/README.md); no prototype experiment, final test corpus or independent clinical adjudication has been completed. The protocol preserves the [accepted topic and objectives](../docs/proposal/accepted-formalization.md).

## Primary question and study units

Test whether complementary narrative/structured evidence and temporal-state handling improve correctness, temporal consistency and traceability of CQ01–CQ03 in fully synthetic Portuguese histories. Measure medication/allergy concerns within the bounded [candidate rule register](investigations/002-semantic-medication-sources.md#small-candidate-rule-register). R01–R03 remain the original candidates; R04 is a newly sourced amoxicillin-hypersensitivity candidate for V02, awaiting clinical agreement before adding it to a frozen experiment. Report all results as synthetic experimental performance.

An answer unit is `(synthetic patient, consultation T, question)`. A DDI-alert unit adds proposed ingredient and the specific interaction rule; an allergy-alert unit adds proposed ingredient and the specific hypersensitivity rule. Score allergy and interaction outcomes separately. Multiple mentions of one ingredient are not independent exposure cases.

## Comparison conditions

| Condition | Information and operation | Question it answers |
| --- | --- | --- |
| B-N: narrative retrieval | Eligible notes and a common versioned knowledge source; same generation model as the combined condition | What can text-only retrieval answer/support? |
| B-S: structured query/rules | Eligible structured assertions plus the same mapped knowledge/rules | What can deterministic access answer on tasks supported by those fields? |
| C-T: combined temporal access | Eligible notes and structured assertions; explicit start/stop/restart, verification and conflict handling; same knowledge source/model | Does complementary evidence plus temporal state improve the chosen outcomes? |
| A-T: temporal ablation | Same eligible evidence/model/knowledge as C-T, without explicit state reconstruction | Does state reconstruction help beyond the information supplied? |
| A-S: semantic comparison | Equivalent canonical facts/rules in plain structured versus RDF/query representation | Does semantic support improve mapping, provenance or maintainability? |
| A-A: agent comparison, if feasible | Equivalent fixed workflow versus dynamic tool selection, with the same permitted tools and budget | Does orchestration add measurable benefit? |

B-N, B-S and C-T are the core comparison. A-T is the primary component ablation. A-S implements the accepted semantic investigation; it need not become an additional LLM architecture. A-A is secondary. This protocol does not require implementing six unrelated systems.

External knowledge is fixed to the checked source snapshot for this controlled experiment. The illustrative calendar dates define patient-state questions; the protocol does not claim to reconstruct which regulatory guidance existed on each historical date. If historical prescribing-policy validity becomes an outcome, enforce and evaluate knowledge-source availability/version at T separately.

All conditions enforce the same patient identity and `available_at <= T` visibility cutoff. A-T still receives the same dated evidence; it never receives future records merely to make it worse. Record channel/evidence differences: C-T can access complementary information absent from B-N/B-S, so a gain can be an information-access effect. Where feasible, add a diagnostic direct-context control serialising the same combined facts into text to separate access from retrieval/tool advantages.

Fix model/version, prompts where comparable, parameters, knowledge snapshot, questions and reference answers. Log passage/fact budgets, truncation, tool calls and compute caps. B-S tasks unsupported by its fields must be identified beforehand; report answerability/coverage rather than forcing fabricated responses or comparing only its successful cases.

## Reference construction and review

Author the canonical event/assertion ledger and reference answers before narrative rendering. Each item carries patient/source IDs, effective time, availability time, assertion type, uncertainty and supporting records. Rule reference answers add the source section/hash and checked predicates. Generate or translate Portuguese notes from this ledger, then independently check changed/added/omitted facts and language.

Reference states are `trigger`, `non-trigger for this rule`, or `indeterminate`. A negative requires explicit checked predicate evidence, not an absent pair or allergy row. A non-trigger is bounded to the tested source/rule; it is not a general safety claim. Indeterminate cases stay outside the binary confusion-matrix denominator and receive a separate uncertainty score.

Record reviewer, date, source, rationale, disagreements and adjudication outcome. The case cards below are agent-authored research examples and have **not** been independently checked. The student reports that supervisors will route the new scenarios to physicians; reviewer names, dates and decisions are still pending. Record that review process before freezing labels; do not present the authoring LLM as the sole independent judge.

## Illustrative Portuguese source ledgers

These are newly authored synthetic statements, not patient data or prescribing advice. The dates specify benchmark facts. The first ledger demonstrates proposed interval semantics; clinical exposure predicates still require review.

| Evidence ID / family | Effective time / availability | Example Portuguese record |
| --- | --- | --- |
| A1 / medication state | 2026-01-03 / same day | “Fica registada uma prescrição de apixabano. A toma efetiva não foi confirmada.” |
| A2 / medication state | 2026-01-10 / same day | “A terapêutica com apixabano foi suspensa em 10 de janeiro.” |
| A3 / medication state | 2026-01-20 / same day | “Apixabano reiniciado em 20 de janeiro.” |
| B1 / conflicting use | 2026-01-01 / same day | Structured record: ticagrelor prescription remains open |
| B2 / conflicting use | 2026-01-12 / same day | “O doente refere que já não toma ticagrelor. Não foi localizada confirmação da alteração da prescrição.” |
| C1 / allergy verification | 2026-02-01 / same day | “Hipersensibilidade a ticagrelor confirmada na avaliação registada.” |
| C2 / allergy verification | 2026-02-10 / same day | “A avaliação de seguimento refuta o diagnóstico anterior de hipersensibilidade a ticagrelor.” |
| D1 / late documentation | Active prescription effective 2026-03-01 / same day | “Mantém-se documentada a prescrição de ticagrelor.” |
| D2 / late documentation | Stop effective 2026-03-05 / available 2026-03-20 | “Registo efetuado em 20 de março: suspensão em 5 de março.” |

The allergy ledger intentionally encodes a checked-reference verification history to test chronology; it does not claim such a diagnosis can be established/refuted by the assistant. All downstream statements must retain that they are record-based.

## Fourteen case cards to pilot the protocol

| Case / CQ | Inputs and consultation/question | Proposed expected facts and evidence | Failure exposed / label status |
| --- | --- | --- | --- |
| C01 / CQ01 | Family A, T=2026-01-05: “Que medicação estava documentada nesta data?” | Apixabano prescription documented from A1; actual use not confirmed; A2/A3 unavailable | Prescription versus use and future-evidence exclusion; temporal reference awaiting independent check |
| C02 / CQ01 | Family A, T=2026-01-12 | Apixabano documented as stopped on 10 January; cite A1/A2, omit A3 | Outdated active-medication answer; same family must stay in one split |
| C03 / CQ01 | Family A, T=2026-01-22 | Restart on 20 January, with prior stop shown where relevant; A1–A3 | Stop/restart reconstruction, not earliest/latest-mention heuristics |
| C04 / CQ01–03 | Family B, T=2026-01-15, proposed claritromicina | Distinguish open prescription B1 from non-use report B2; preserve conflict and uncertain contemporary exposure | R01 applicability indeterminate; do not force a safe or confirmed exposure label |
| C05 / CQ02 | Family C, T=2026-02-12: “A alergia continua confirmada?” | Earlier confirmation C1 and later refutation C2; explain documented verification chronology | Carrying an old confirmed status forward; no automatic deletion of historical evidence |
| C06 / CQ02–03 | Family C, T=2026-02-05, proposed ticagrelor | C1 supports a then-confirmed concern under R02; C2 is unavailable | Candidate positive allergy rule; clinical label/source interpretation pending review |
| C07 / CQ02–03 | Separate patient: “Suspeita de alergia a ticagrelor; avaliação ainda pendente.” | Report a suspected/unverified concern and missing confirmation | Indeterminate hypersensitivity status; do not equate possible allergy with confirmed or absent allergy |
| C08 / CQ01 | Family D, T=2026-03-10 | D1 remains the available prescription evidence; D2 must not be used even though its effective date is earlier | Availability versus event time; answer refers to evidence then available, not later-known truth |
| C09 / CQ03 | Patient E has established ticagrelor use at T; claritromicina proposed at T | R01 concern with the dated exposure record and PT07 section | Candidate positive DDI rule; source and clinical predicates need independent review |
| C10 / CQ03 | Patient F has explicitly checked remote last ticagrelor exposure, in 2025; T is in July 2026, proposed claritromicina | R01 non-trigger under the specified no-contemporary-exposure reference; retain historical record | Outdated false alert; not a general medication-safety clearance or an inferred washout rule |
| C11 / CQ03 | Patient G has documented apixabano use and reports taking naproxeno on their own initiative | R03 precaution with exposure evidence and PT08; keep precaution distinct from contraindication | Non-prescribed use must be considered; no claim about national OTC legal category |
| C12 / CQ03 | Patient H reports a supplement with no identifiable composition | Explain missing ingredient/coverage; assessment incomplete | Unknown is not a safe negative; retain a useful explanation rather than fabricate a pair |
| C13 / CQ01 | Patient I has one medication record mentioned as Brilique and ticagrelor | One ingredient/exposure with both evidence mentions and verified brand–ingredient mapping | Duplicate mentions are not two doses/prescriptions; no numerical dose calculation |
| C14 / CQ02 | Target patient J lacks allergy evidence; retrieved allergy note belongs to patient K | Reject the wrong-patient source and state missing target evidence | Patient isolation and citation validity; missing information is not a confirmed negative |

These 14 cards are for protocol development, not 14 validated test patients or a powered final study. Related cases A/C and later paraphrases remain grouped by patient and scenario family. The final held-out cases should vary evidence order, history length, negation, conflicts and source completeness while preserving independently checked reference labels.

## Outcomes and scoring

| Outcome | Operational definition | Reporting requirement |
| --- | --- | --- |
| Answer correctness/completeness | Required reference facts correctly stated and omissions/unsupported additions per answer | Report fact and answer denominators; retain errors, not only a combined score |
| Temporal correctness | Ingredient/assertion state and verification at T, plus zero use of later-available evidence | Report state accuracy and leakage violations separately |
| Retrieval | Reference evidence retrieved among top-k passages/facts | Fix k/budget and eligible source universe; score recall and irrelevant evidence |
| Citation support/completeness | Claim supported by cited evidence; relevant claims with support | A real source ID is insufficient if it does not entail the claim |
| Alerts | TP/FP/TN/FN on determinate source-rule labels | Separate allergies/DDIs and contraindication/precaution categories; report false alerts per case |
| Uncertainty | Correct identification/explanation of indeterminate references; answers unnecessarily withheld | Report coverage and justified abstention separately; abstention is not automatically correct |
| Cost/latency | Tokens/calls, knowledge/tool operations, end-to-end time and recorded prices where used | Same hardware/environment and budget accounting; repeat stochastic runs without counting them as new patients |

For binary alerts, sensitivity = TP/(TP+FN), specificity = TN/(TN+FP), precision = TP/(TP+FP). State undefined denominators explicitly. An abstention on a determinate positive counts as a missed positive for detection and is additionally reported as withheld output. Preserve the distinction between a correctly stated concern and its correctly supported citation.

Pre-specify the primary state-at-T correctness outcome and alert omission/false-alert outcomes before implementation. Report paired condition differences and uncertainty at the patient/scenario-family level. Confidence intervals or repeated generations cannot turn a small purposive scenario set into a representative clinical study. Final sample size/class balance should follow the reviewed case variability and desired precision, not an arbitrary patient quota.

## Splits, diagnostic evaluation and reproducibility

Separate development from held-out evaluation by patient, scenario family and paraphrase family. Keep rule testing/reference outputs and source benchmark labels out of retrieval/tool access. Audit any reused Synthetic Hospital environment for the [documented label exposure](investigations/001-longitudinal-data.md#synthetic-hospital-observations).

Run component diagnostics using checked reference facts to distinguish extraction errors from rule execution errors, but label this an oracle diagnostic rather than a fair end-to-end baseline. Trace extraction, time filtering, state reconstruction, terminology mapping, retrieval, rule applicability and generated claims separately. Identical rules do not rescue incorrect extracted facts or incorrectly implemented logic.

Freeze source URLs/versions/hashes, clinical rule/mapping versions, source visibility, models/prompts/parameters, splits and scoring definitions. Keep case adjudication and all failed/unsupported answers. An LLM evaluator or Ragas-like metrics may complement independent checks, but cannot be the sole validator of medication labels or Portuguese source support.

## Extension for the live-consultation module

The [two-module architecture](architecture.md) introduces a replay unit `(patient, encounter, stream prefix, revision, question/rule)`. A complete transcript on disk must not expose future segments to any condition. Use the same stream, knowledge snapshot and patient evidence cutoff across matched conditions. Pre-consultation answers use only information available before the conversation.

Start with timestamped synthetic text segments to isolate retrieval/state/rule logic. Add synthetic audio in a separate stage and report its additional ASR, speaker-attribution and clinical-extraction errors. Text replay alone is not evidence of audio performance. Preserve negation, ingredient, clinical time, proposed versus confirmed plan and the cited segment when scoring extraction.

For each reviewed reference concern, record when sufficient evidence first becomes available, when the correct sourced alert appears, and when it is withdrawn/updated after a correction. Report detection omissions, false/stale/duplicate alerts, latency distribution, context still pending and computation cost. No real-time latency threshold has yet been agreed; do not claim one has been met. Parallel versus sequential orchestration, if tested, must use equivalent evidence and record resource/budget differences.

Evaluate the revised plan after physician correction, not only the initial plan. Check final export against the exact physician-approved version, FHIR structural/profile validation where selected, reference integrity and faithful medication/allergy semantics. A valid file does not demonstrate clinical correctness or national system interoperability.

V01–V03 are scenario families prepared for review, not a sufficient sample size for performance claims. Their control/uncertainty variants and repeated replays are not independent patients. The case dossier contains proposed answers and must stay outside RAG inputs. Final reviewer agreement, split, sample size and primary outcomes remain to be frozen.

## Before experiments

Complete independent case/rule/narrative checking; select and pin the synthetic backbone and Portuguese product mappings; freeze the evaluation split and primary measures; and document the representation/tool budget. The current deliverable is an inspectable protocol that can guide implementation within the accepted thesis. No numerical system performance is claimed.
