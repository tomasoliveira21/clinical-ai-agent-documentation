# Information model and semantic comparison

Updated 30 October 2026 within the [accepted formalization](../docs/proposal/accepted-formalization.md). This is a research specification with a limited executed RDF/SPARQL feasibility pilot, not an implemented or clinically validated clinical architecture.

The current [two-module architecture](architecture.md) adds optional pre-consultation use and parallel live consultation/history processing. The [three clinical scenarios](clinical-scenarios/README.md) await independent review. Existing RDF pilot results below are unchanged.

## Model decision

Represent patient assertions, external knowledge and reference answers separately. Store the same canonical facts in the plain structured and candidate RDF representations. Investigate whether semantic representation/query support improves mapping, provenance, inspectability or maintenance; do not give that condition extra patient facts or reference labels.

## Minimum information model

| Entity | Required fields/relations | Reason |
| --- | --- | --- |
| SyntheticPatient | Stable patient ID; synthetic-source/version; scenario-family and split | Prevent cross-patient evidence and related-family split leakage |
| Encounter | ID, patient, effective date/time and source | Link longitudinal records without using note position as time |
| SourceRecord | ID, patient/encounter, document/row locator, authored/recorded/available time, version | Reconstruct what evidence was inspectable at T |
| MedicationAssertion | Ingredient/product, prescription/use/administration/dispensing type, state, effective interval, source | A prescription and actual use are not interchangeable |
| AllergyAssertion | Substance, reaction, allergy/intolerance classification, verification state, effective time, source | Preserve confirmed, suspected, refuted and unknown information |
| KnowledgeRule | Rule ID, typed predicates, source section/version/hash, category and review status | An executable rule requires provenance beyond an ontology term |
| AnswerClaim | Requested fact/concern, evidence IDs, time, uncertainty and knowledge-rule link where needed | Score support at claim level |
| ReferenceAnswer | Checked facts, permissible uncertainty and evidence/rule IDs | Evaluation-only; never exposed to retrieval or patient tools |
| ConsultationSegment | Patient/encounter, speaker, text/audio locator, capture/availability time, sequence and revision | Prevent future-dialogue leakage and distinguish physician proposals from patient reports |
| ClinicalUpdate | Extracted assertion, originating segment, clinical time, negation/uncertainty, revision and superseded event | Reconcile concurrent branches and remove alerts unsupported after a correction |
| ReviewedEpisode | Approved note/data version, reviewer, decision time and source/update links | Export only the selected reviewed version; maintain provenance |

Use local concept IDs until exact terminology mappings are checked. No SNOMED, RxNorm or CNP code is invented merely to populate the model. Preserve the original name and mapping status.

## Temporal and uncertainty semantics

`effective_from/effective_to` describe clinical/assertion validity; `recorded_at` describes documentation; `available_at` describes inspectable evidence in the simulated workflow. For consultation T, first enforce `available_at <= T`, then interpret effective time. Apply this visibility cutoff to every experimental condition, including temporal ablations.

For explicitly timed authored cases, use start-inclusive/end-exclusive intervals as a declared benchmark convention. Date-only or uncertain events retain their precision; do not manufacture exact hours. A future planned start known by T is distinguishable from an active treatment. A later-recorded correction is unavailable in an as-of-T answer, even if its effective date is earlier.

Retain contradictory assertions with their evidence, rather than universally preferring the latest note or the structured table. Represent `unknown`, `conflicting`, `not applicable` and a documented negative separately. “No known drug allergies” is an explicit assertion with a date/source; an empty allergy table is not the same assertion. Refutation needs a verification/retraction event, not an absent row.

Medication exposure for rule applicability may depend on last administration and residual effects. A database stop date alone does not establish a pharmacological washout interval. Keep that predicate clinically checked or indeterminate; the illustrative negative control specifies an explicitly remote last exposure.

## Small representation comparison on paper

Use one shared example ledger: patient SYN-E, source E1 records ticagrelor exposure from 1 January and is available that day; E2 is a proposed claritromicina at the July consultation; rule R01 links its predicates to the Portuguese source in Investigation 002. A hypothetical later stop record E3 is excluded if not available at the consultation. These are authored benchmark facts, not an actual patient record.

| Operation | Plain structured design | Candidate semantic design | Expected equivalence |
| --- | --- | --- | --- |
| Facts and identity | Patient/source/assertion/rule rows with explicit foreign keys | Corresponding RDF entities and typed relations | Same patient, ingredient, time and source facts |
| Available evidence | Filter source availability, then effective interval | SPARQL filters over the same availability/interval values | E3 excluded in both conditions |
| Medication state | Explicit state-change resolver retaining conflicts | Equivalent resolver over queried facts; OWL does not supply a temporal state algorithm | Same state/uncertainty and evidence IDs |
| Clinical rule | Reviewed predicate function using R01 | Same reviewed predicate over graph-returned facts | Same source-conditioned concern, not an extra inference from missing edges |
| Provenance inspection | Join claim to assertion/source/rule | Follow claim/assertion/source/rule relations | Same inspectable support |
| Terminology consistency | Explicit checked mapping table/type constraints | Equivalent mapping relations, optional ontology typing | No unverified broader allergy/interaction relation |

RDF is the graph representation, OWL provides ontology semantics and SPARQL queries RDF. Those are distinct responsibilities. Candidate ontology typing can express entity categories and relations; chronology, source visibility, completeness checks and clinical predicates still require explicit design. Closed-world completeness validation is a separate mechanism, not a clinical guarantee from OWL.

The paper design is supplemented by the executed query feasibility check below. It establishes no comparative clinical or maintenance advantage. Later compare full reviewed queries/cases and record mismatched results, inspectability, maintenance effort and performance. Adopt graph components for a demonstrated requirement or an explicitly justified trade-off within the accepted semantic objective.

## Executed RDF and SPARQL feasibility pilot on 13 October

Ran the same nine newly authored synthetic assertions as plain Python records and as 87 RDF triples using RDFLib 7.2.1 with pyparsing 3.3.3 in an isolated temporary package directory. No dependency, script, RDF data file or patient corpus was added to the thesis repository. The graph includes explicit OWL class declarations, but **no OWL reasoner or clinical-rule execution was tested**.

**Reproducible reconstruction:** on 20 October 2026, the documented facts, query and expected outcomes were materialised as [versioned pilot artefacts](semantic-pilot/feasibility/README.md), including Turtle, input facts, executable comparison, six checked cases and a graph visualisation. These are a reconstruction of the preserved specification, not the recovered original temporary files. The six equivalence checks passed again.

Every date below denotes 00:00 UTC. Every assertion has its own `urn:thesis:feasibility:source-<ID>` provenance link and `documented-use-state` assertion type. Identifiers are local illustrative IDs, not validated clinical terminology codes.

| Assertion | Patient | Ingredient | Documented state | Effective date | Available date |
| --- | --- | --- | --- | --- | --- |
| E1 | SYN-E | ticagrelor | active | 2026-01-01 | 2026-01-01 |
| E3 | SYN-E | ticagrelor | stopped | 2026-06-20 | 2026-07-20 |
| E4 | SYN-E | ticagrelor | active | 2026-08-01 | 2026-07-15 |
| E5 | SYN-K | ticagrelor | stopped | 2026-06-01 | 2026-06-01 |
| B1 | SYN-B | apixabano | active | 2026-02-01 | 2026-02-01 |
| B2 | SYN-B | apixabano | stopped | 2026-02-10 | 2026-02-10 |
| B3 | SYN-B | apixabano | active | 2026-02-20 | 2026-02-20 |
| C1 | SYN-C | ticagrelor | active | 2026-02-01 | 2026-02-01 |
| C2 | SYN-C | ticagrelor | stopped | 2026-02-01 | 2026-02-02 |

The executed SPARQL query used bound patient/cutoff values:

```sparql
PREFIX ex: <urn:thesis:feasibility:>
SELECT ?identifier ?ingredient ?state ?effective ?available ?source
WHERE {
  ?event a ex:MedicationAssertion ; ex:identifier ?identifier ;
    ex:patient ?patient ; ex:ingredient ?ingredient ; ex:state ?state ;
    ex:effectiveAt ?effective ; ex:availableAt ?available ; ex:source ?source .
  FILTER (?available <= ?cutoff && ?effective <= ?cutoff)
}
ORDER BY ?effective ?identifier
```

The plain-record comparator applies the same patient/effective/availability predicates. Canonicalised returned tuples include identifier, ingredient, state, both timestamps and source. A shared illustrative resolver selects the latest effective event for each ingredient, retaining `conflicting` if contradictory assertions share that effective time. It does not claim to resolve every clinical conflict or to infer actual exposure.

| Patient / cutoff | Returned assertion IDs in both representations | Shared documented-state result |
| --- | --- | --- |
| SYN-E / 2026-07-01 | E1 | active; late-recorded E3 unavailable, planned E4 not yet effective |
| SYN-E / 2026-07-21 | E1, E3 | stopped; E4 is known but not yet effective |
| SYN-E / 2026-08-02 | E1, E3, E4 | restarted/active |
| SYN-B / 2026-02-15 | B1, B2 | stopped |
| SYN-B / 2026-02-22 | B1, B2, B3 | restarted/active |
| SYN-C / 2026-02-03 | C1, C2 | conflicting; neither assertion silently discarded |

All six query outputs matched exactly after canonicalisation, including provenance. E5 never entered SYN-E's results. Canonical JSON fact snapshot SHA-256: `570e13121ef5f9ad8153e504c395d320e107cc61a774959eb61d555f386f0e27`. The table, predicates, query and resolver description preserve the reproducible specification; temporary outputs are research support files.

**Interpretation:** RDF/SPARQL can express the tested typed, sourced temporal queries without changing the facts returned by a simple structured lookup. This is a small technical feasibility result. It establishes neither greater clinical correctness, an OWL reasoning benefit, a speed advantage, nor better LLM answers. Those require the controlled comparisons and checked cases in the evaluation protocol.

## Live revisions and export boundary

Use a per-patient/encounter revision sequence when merging consultation and history events. An incomplete history retrieval remains visibly pending. On an ASR or physician correction, supersede the prior assertion, recompute dependent concerns and preserve their trace rather than accumulating stale alerts. Feedback is review material, not an automatic training label. The proposed FHIR export maps the reviewed information; it does not replace the canonical event ledger or the RDF comparison.

## Components and experimental responsibility

The planned prototype separates synthetic evidence ingestion, narrative retrieval, structured access, temporal state, terminology/knowledge lookup, explicit checks and supported response generation. A fixed workflow is a baseline; tool selection by an agent can be an isolated comparison. Keep the model, cases, available evidence, tools and compute limits comparable when attributing gains to orchestration.

Clinical sources and current feasibility are in [Investigation 002](investigations/002-semantic-medication-sources.md); dataset observations are in [Investigation 001](investigations/001-longitudinal-data.md); hypotheses are in [Investigation 004](investigations/004-approved-scope-and-comparative-synthesis.md). The prototype must not prescribe or automatically change treatment. Its physician-facing interface should show the relevant evidence and uncertainty for review.
