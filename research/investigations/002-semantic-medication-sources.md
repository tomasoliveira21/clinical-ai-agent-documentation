# Investigation 002: Portuguese medication sources and semantic modelling

- Updated: 30 October 2026; retains the original 13 October checks and preserves the supervisors' leads recorded on 10 October.
- Question: which Portuguese/SNS sources can support a bounded medication/allergy review and the accepted semantic investigation?
- Status: targeted official-source verification and small rule-evidence assessment completed. Comprehensive machine-readable rule coverage, exact national product mappings and independent clinical adjudication remain unestablished.
- Decision: use Portuguese workflow/terminology requirements and a small versioned set of approved Portuguese-language product evidence. Keep RDF/OWL/SPARQL as an explicit comparison, not an assumed interaction database.

## Method and authority of the sources

On 13 October, searched official DGS, INFARMED, SPMS/CTC and EMA sources. Query examples included `site.dgs.pt norma 018/2016 reconciliação medicação`, `site.spms.min-saude.pt catálogo português alergias reações adversas CPARA medicamentos`, and INFARMED queries for FNM/CNFT, prescribing specifications and RCM interactions. Followed primary source links and checked selected Portuguese SmPC sections, including visual inspection. These are targeted resource searches, not exhaustive database searches or final PRISMA inclusion counts.

Distinguish SNS care-process requirements, Portuguese terminology/recording conventions, product-specific clinical knowledge, and dispensing/access rules. A valid source in one category is not automatically a comprehensive interaction checker. Use the exact source version and preserve its conditions when deriving a candidate rule.

## Verified Portuguese and Portuguese-applicable sources

| ID | Primary source and observed version | Verified finding and use | Access/coverage boundary |
| --- | --- | --- | --- |
| PT01 | [DGS Norma 018/2016, updated 01/03/2024](https://www.dgs.pt/normas-orientacoes-e-informacoes/normas-e-circulares-normativas/norma-182016-de-30122016-atualizada-a-01032024-pdf.aspx), pp. 2–4 | Reconciliation uses multiple information sources; medication history includes non-prescribed products/supplements, RAM/allergies, ingredient/product details and dated changes. Discrepancies and medication-risk alerts are relevant | Care-process requirements, not an exported drug-pair rule catalogue or proof of implementation in every SNS system |
| PT02 | [DGS Norma 002/2012, webpage identifies update 11/08/2015](https://www.dgs.pt/directrizes-da-dgs/normas-e-circulares-normativas/norma-n-0022012-de-04072012.aspx) | Portuguese allergy/adverse-reaction recording and CPARA are directly relevant requirements | Webpage verified; its current PDF link redirected to a generic page. Full normative clauses/current operational edition require retrieval |
| PT03 | [CTC CPARA](https://interop-pt.atlassian.net/wiki/spaces/CTCPT/pages/58884219/CPARA%2BV3.1.1), page updated 07/08/2019; body identifies v3.2 dated 31/07/2019 | Seven interdependent tables and SNOMED CT-based normalisation for structured allergy/adverse-reaction information | URL suffix v3.1.1 does not identify the body's latest listed version. Current distribution, complete tables and reuse terms were not validated |
| PT04 | [SPMS IAM interoperability segment](https://spmspt.atlassian.net/wiki/spaces/DIS/pages/1504477473/IAM%2B-%2BPatient%2BAdverse%2BReaction%2BInformation%2BSegment), updated 09/12/2024 | Allergen type/severity reference CPARA; allergen identification distinguishes medication identifiers and non-medication catalogues | A national interface specification, not clinical interaction knowledge or an implemented prototype connection |
| PT05 | [INFARMED FNM/CNFT prescribing links](https://www.infarmed.pt/web/infarmed/profissionais-de-saude/prescricao-e-dispensa/-/journal_content/56_INSTANCE_evaqxpu28Em8/15786/1209567?_56_INSTANCE_evaqxpu28Em8_page=1&_56_INSTANCE_evaqxpu28Em8_viewMode=print&p_p_state=pop_up) and [CNFT Orientation 21, February 2026](https://www.infarmed.pt/documents/15786/1816213/Orienta%C3%A7%C3%A3o%2Bn%C2%BA.%2B21%2BCNFT%2BFevereiro%2B2026/28ad3245-8bb5-2e8f-69c4-e85b6e5ce241?version=1.0) | FNM/CNFT material supplies SNS medication-use/access criteria; the newer orientation concerns access/CFT procedures | Document/topic identification checked; no current FNM bulk export or complete therapeutic module was audited. Access/economic criteria must not become DDI risk labels |
| PT06 | [INFARMED Medicines with AIM](https://www.infarmed.pt/web/infarmed/profissionais-de-saude/prescricao-e-dispensa/medicamentos_com_aim) | The RCM describes approved product conditions; changes require regulatory approval; INFOMED is the official route to RCMs | Approval/product evidence, not a single ready-to-execute SNS knowledge base. Selected national registration/commercialisation and bulk reuse remain to be checked |
| PT07 | [EMA Brilique Portuguese product information](https://www.ema.europa.eu/pt/documents/product-information/brilique-epar-product-information_pt.pdf), retrieved 13/10/2026; adult SmPC pp. 3 and 6 | Ingredient ticagrelor, hypersensitivity contraindication and named concomitant interaction evidence; see bounded rule register below | EU-authorised product evidence in Portuguese. Portuguese commercialisation/CNP was not independently checked. [EPAR](https://www.ema.europa.eu/en/medicines/human/EPAR/brilique) identifies AstraZeneca AB as AIM holder |
| PT08 | [EMA Eliquis Portuguese product information](https://www.ema.europa.eu/pt/documents/product-information/eliquis-epar-product-information_pt.pdf), retrieved 13/10/2026; adult SmPC pp. 8 and 12–13 | Apixabano interactions distinguish precautions, not-recommended combinations and indication-dependent conditions | Portuguese-language EU regulatory evidence is applicable context, but does not replace SNS protocols or verified national product availability |
| PT09 | [INFARMED-hosted Amoxil/amoxicillin harmonisation annexes, file version 1.1](https://www.infarmed.pt/documents/15786/2906021/Amoxicilina_anexo_132585_pt.pdf/9f9bb9d8-05fd-4867-9c05-2b43a8c64fe5?version=1.1), consulted/downloaded 30/10/2026; Annex III, RCM §4.3, PDF p. 38 | Hypersensitivity to the active substance is a contraindication; supports the narrow same-ingredient R04 candidate | Harmonisation text hosted by the national regulator, not a newly verified current RCM for every Portuguese presentation. Product/version selection and clinical review remain pending |

PT01 supports modelling discrepancies for physician review; it does not authorise the assistant to change prescriptions. Local experiments should distinguish prescribed medication, reported use and non-prescribed products, while retaining source and change dates. This is an operational requirement derived for the thesis, not an assertion that the prototype implements the entire reconciliation norm.

## Small candidate rule register

The following are source-supported **candidate benchmark rules**, not a deployed prescribing engine. Clinical interpretation and reference labels require independent checking before experiment freeze. Do not infer a universal severity scale from a contraindication/precaution section.

| Rule | Trigger facts to establish in the synthetic case | Source proposition and locator | Expected research output | Required checks |
| --- | --- | --- | --- | --- |
| R01 | Proposed claritromicina and established contemporaneous ticagrelor exposure | PT07, §§4.3/4.5, pp. 3/6: concomitant use is contraindicated | Show the documented contraindication concern with patient-state evidence and source | Ingredient mapping; relevant exposure interval; clinical interpretation of start/stop/last-dose timing |
| R02 | Proposed ticagrelor and independently confirmed hypersensitivity to that ingredient | PT07, §4.3, p. 3: hypersensitivity is a contraindication | Show the source-backed concern and confirmation evidence | Distinguish confirmed, suspected, refuted and unknown allergy; no automatic class-wide cross-reactivity |
| R03 | Established apixabano exposure and documented NSAID use, initially the explicitly discussed naproxeno example | PT08, §§4.4/4.5, pp. 8/12–13: concomitant NSAIDs require precaution owing to bleeding concerns | Report a precaution with its source wording category | Preserve precaution versus absolute contraindication, co-use evidence, scope and missing context |
| R04, new candidate 30/10 | Proposed amoxicilina with independently confirmed hypersensitivity to that same ingredient, without a supported refutation | PT09, Annex III, RCM §4.3, PDF p. 38 | Show the documented contraindication concern and any contradictory allergy note; review through V02 | Confirm the current selected product RCM, clinical interpretation, verification chronology and source conflict; no automatic class-wide cross-reactivity |

The same evidence can support bounded non-trigger controls, such as an explicitly established lack of contemporary exposure for R01. Such a control means that this particular rule is not applicable; it is not a statement that the proposed medication is globally safe. Unknown ingredients, unresolved exposure and absent rules produce an incomplete assessment.

Source snapshot hashes:

- PT07 PDF: `866e73f59dcb4a4f8fede6c24b7a22b00d9f1b1df52c7131740df71062d1ec33`.
- PT08 PDF: `e67ec210edb6f238444653d0998ba8fc824b35fe283e1c7d191ba9b3bc7872a9`.

The PT07/PT08 hashes above remain the **13 October** downloads. On 30 October the relevant sections were reconsulted through the Web tool; direct EMA downloads were unavailable, so no new file identity is claimed. The additional downloads on 30 October were:

- PT01 PDF: `82c475e666d621f9b834f781124a0fd729034d30209edf7493b79eb8812e3b20`.
- PT09 PDF: `36c5306dfdd517d59ec16af514d8ca78729a22865c7fbe00559bf30c03f9ea7f`.

The [scenario dossier](../clinical-scenarios/README.md) records the targeted source recheck and proposed applications. PT09 is an extension candidate, not a clinical approval or an already executed rule. These are exact downloaded-file identifiers. Retrieval date is not assumed to be the document's revision date. Before experiments, capture the regulator's procedure/revision metadata as well as these hashes.

## Portugal, the pharmaceutical industry and other products

For each selected medicine, investigate DCI, authorised brand/generic product, form/strength, national registration or CNP when available, AIM holder and current RCM. Preserve the distinction between an ingredient and a marketed presentation. Industry-authored material matters when it is approved product information; promotional pages do not replace regulatory evidence. AIM holder, regulator and SNS formulary roles are different.

Do not import an unverified US brand/RxNorm mapping into a Portuguese scenario. A European authorisation does not itself prove a presentation is currently commercialised or supplied in Portugal. National mappings/access status remain a specific INFOMED follow-up, not an invented field in the reference cases.

The investigation also covers medication outside a prescription list: patient-reported non-prescribed use, herbal products and supplements. PT08 specifically discusses strong inducers including hipericão (§4.5, p. 12), with indication-dependent conditions. Retain this as an extension candidate rather than a blanket interaction label; do not assume every supplement has a defined ingredient or evidence entry.

## Semantic technologies and terminology leads

| Lead | Role in this thesis | Finding or remaining boundary |
| --- | --- | --- |
| [RDF](https://www.w3.org/TR/rdf11-concepts/), [OWL](https://www.w3.org/TR/owl2-overview/), [SPARQL](https://www.w3.org/TR/sparql11-query/) | Represent/query typed facts, evidence links and clinical/product concepts | These supply representation/query semantics, not pharmacological facts or an automatic temporal medication state. Compare equivalent facts/rules in a simpler representation |
| SNOMED CT / CPARA | Clinical/allergy concept normalisation compatible with Portuguese reference material | Check the exact national/affiliate edition, descriptions and terms before redistribution; do not invent code mappings |
| RxNorm | Additional ingredient/code mapping for Synthea-origin records | US-oriented mapping needs local verification. DDI functionality is not supplied by RxNav; do not plan it as the rule source |
| Disease Ontology / OntoDrug | Optional disease mapping and a medication-ontology research example | OntoDrug is a Brazilian lead, not verified Portuguese prescribing knowledge. Inspect artefacts only if needed for the selected tasks |
| Gene Ontology | General semantic-web background | Not a current priority for medication/allergy histories |
| “SNS Guião” | Supervisor dataset/workflow lead | Exact resource title/link remains unidentified; do not relabel a DGS norm or CPARA as that resource |

The [information-model comparison](../design-considerations.md) specifies assertion type, time, uncertainty and provenance. A six-query pilot returned equivalent facts/provenance through plain lookup and RDF/SPARQL; it tests technical feasibility, not OWL reasoning or clinical superiority. Clinical rule execution should be explicit and inspectable even if facts are represented in OWL/RDF. Open-world reasoning cannot make an absent allergy or interaction become a negative clinical label.

## Feasibility conclusion and remaining work

**Yes: concrete Portuguese/SNS workflow rules, allergy-recording references and approved Portuguese-language product evidence were found.** This pass did not establish a comprehensive openly exportable, executable SNS interaction/allergy database. A small curated, versioned rule set is feasible for the accepted research; coverage is bounded by its documented sources.

Remaining work is now specific: obtain the current CPARA distribution/terms; verify selected national product identifiers and commercialisation; obtain independent checking of R01–R03, the R04 extension candidate and reference cases; choose any relevant FNM therapeutic module; and clarify the exact “SNS Guião” lead. Broader foreign resources remain optional supplementary coverage, subject to mapping and applicability checks. The completed source investigation uses official documents and public resources; it requires no SNS patient access or clinical integration.
