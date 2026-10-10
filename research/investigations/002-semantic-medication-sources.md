# Supervisor leads: semantic modelling and Portuguese medication rules

Recorded 10 October 2026. These are leads from the supervisors, checked against primary sources. They are research questions, **not** adopted architecture requirements, validated clinical rules, or PRISMA-included studies. Patient records for the prototype remain fully synthetic; published clinical and regulatory knowledge can be studied separately.

## Terminologies, ontologies and data

| Lead | Possible role | Source check and limitation |
| --- | --- | --- |
| RDF / OWL / SPARQL | Linked representation of patient facts, clinical concepts, medicines, sources and dates. | [RDF](https://www.w3.org/TR/rdf11-concepts/) is a graph data model; [OWL](https://www.w3.org/TR/owl2-overview/) defines ontology semantics; [SPARQL](https://www.w3.org/TR/sparql11-overview/) queries RDF graphs. OWL does not supply medication-risk facts. Compare a small graph with a simpler structured/rules baseline before selecting it. |
| SNOMED CT | Candidate to normalise clinical concepts such as findings and allergies. | It has an [OWL reference set](https://docs.snomed.org/snomed-ct-specifications/snomed-ct-owl-reference-set-specification/introduction/1-introduction). [Portugal is a member](https://www.snomed.org/members/portugal); check affiliate access, version, Portuguese terms and redistribution rights. It is not a comprehensive drug–drug interaction database. |
| Human Disease Ontology (DO) | Optional disease classification/mapping. | [OWL/OBO releases](https://disease-ontology.org/downloads/) are available. Use if diagnosis mapping becomes central to selected questions. |
| Gene Ontology (GO) | Background semantic-web example. | [GO concerns molecular functions, biological processes and cellular components](https://geneontology.org/docs/ontology-documentation/). It is not a priority for the current history/medication-safety tasks. |
| OntoDrug | Example of a medication ontology combined with extraction and regulatory data. | The [USP thesis](https://teses.usp.br/teses/disponiveis/55/55134/tde-25042025-085137/pt-br.html) concerns the Brazilian regulatory setting. Inspect the underlying publications and artefact access; do not assume Brazilian lists map to Portuguese medicines or that OntoDrug is a general interaction database. |
| RxNorm | Medication names, ingredients and identifiers; mapping candidate. | [NLM](https://www.nlm.nih.gov/research/umls/rxnorm/index.html) describes a US-oriented naming/interoperability terminology. [RxNav discontinued drug–drug interaction functionality in 2024](https://lhncbc-portal.lhcaws-prod-pub.nlm.nih.gov/RxNav/information/FAQs.html). Check coverage and [release terms](https://www.nlm.nih.gov/research/umls/rxnorm/docs/rxnormfiles.html). |
| Portuguese/European synthetic data; “SNS Guião” | Candidate for patient trajectories and Portuguese workflow context. | “SNS Guião” remains an **unverified title**; request the exact link or name. The [French SNDS synthetic-data catalogue](https://documentation-snds.health-data-hub.fr/snds/aller_plus_loin/donnees_synthetiques/) is one European lead, but does not establish suitability for Portuguese notes, longitudinal questions or medication-safety labels. Compare the existing [dataset inventory](../datasets.md). |

## Official Portuguese medication-rule sources found

“SNS medication rules” refers to different source types, not a single public machine-readable interaction-rule catalogue.

| Source | Verified content | Relevance and boundary |
| --- | --- | --- |
| [Infarmed: National Medicines Formulary (FNM) and CNFT protocols](https://www.infarmed.pt/web/infarmed/institucional/documentacao_e_informacao/publicacoes/tematicos/formulario-hospitalar-nacional-de-medicamentos) | Infarmed states that prescribers in SNS services must use the FNM and observe medication-use protocols from the National Pharmacy and Therapeutics Commission (CNFT). | Strong lead for **SNS-specific medicine-use criteria**. Select a narrow therapeutic area and inspect current entries and protocols. FNM criteria are not automatically patient-specific interaction alerts. Structured exports and reuse terms have not been verified. |
| [Infarmed: prescribing standards](https://www.infarmed.pt/documents/15786/17838/Normas_Prescri%C3%A7%C3%A3o) | Standards specify active-ingredient name (DCI), pharmaceutical form, strength, presentation, posology, technical exceptions and prescription validity; the document describes validation of inconsistent prescription records. | Useful for modelling **prescription fields and workflow**. It is not a comprehensive drug–drug interaction or allergy rule set. Record the exact version/current status before applying a provision. |
| [Infarmed: Infomed and approved Summary of Product Characteristics (RCM)](https://www.infarmed.pt/web/infarmed/profissionais-de-saude/prescricao-e-dispensa/medicamentos_com_aim) | The RCM is approved professional product information; sections 4.3, 4.4 and 4.5 cover contraindications, warnings and interactions. Infomed links individual RCMs. | Strong candidate for **product-specific evidence** behind a small, clinically reviewed set of alerts. Record product/ingredient, section, version/date, applicable conditions and evidence wording. An RCM is a document, not an executable rule set. |
| [SPMS: Shared Health Record user manual](https://spms.min-saude.pt/wp-content/uploads/2024/08/SPMS_RSE_AP_MANUAL_UTILIZADOR_v3-6.pdf) | The *Resumo de Saúde* includes allergies, diagnoses and chronic medication. The manual names SClínico as the allergy source and PEM as the chronic-medication source, with dates, state and source metadata. | Useful as a **Portuguese workflow/data-model reference** for synthetic scenarios. It does not provide SNS patient data or prove that records are complete or reconciled. |

**Initial finding:** FNM/CNFT criteria, prescribing standards and RCMs are real official sources, but the current search has **not established** a single openly downloadable, SNS-wide, machine-readable interaction/allergy rule dataset. An absent rule or pair must not be interpreted as proof of safety.

## Next investigation, before committing to a graph

1. Confirm whether the primary thesis question is longitudinal history QA, medication safety, or a bounded combination. Choose a few synthetic, dated scenarios.
2. Inspect current Infomed RCMs and matching FNM/CNFT material for a small number of Portuguese-authorised medicines. Preserve version, source passage and conditional wording. Seek qualified review of rule interpretation and reference answers.
3. Check identifier coverage and mappings for the selected medicines/concepts. Record unresolved terms explicitly.
4. Compare structured/rule lookup with a small RDF/OWL/SPARQL representation on the same cases. Evaluate correctness, traceability, time handling, uncertainty and maintenance effort. Use a graph only if it demonstrably helps.
5. In Elicit Systematic Review, document a **supplementary** semantic-web/ontology/knowledge-graph search family. Preserve the existing PRISMA pilot and counts; do not claim that the earlier exploratory paper notes came from a new formal search. Log actual exports and screening decisions in [PRISMA](../prisma/README.md).

## Questions for the supervisors

- What exact resource was meant by “SNS Guião”: a dataset, workflow guide or treatment guide?
- Is RDF/OWL/SPARQL a required deliverable, or an approach to evaluate against simpler alternatives?
- Which FNM/CNFT therapeutic area and RCM-backed safety questions matter most?
- Who can review the proposed clinical rules and synthetic reference answers?
