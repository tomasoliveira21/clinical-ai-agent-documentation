# Medication knowledge for the Portuguese synthetic experiment

Updated 30 October 2026; original source checks remain dated 13 October, with the new scenario-source check explicitly recorded below. The [Portuguese-source investigation](investigations/002-semantic-medication-sources.md) contains the verified source register, candidate rule predicates, section/page locations, snapshot hashes and access limitations. It is the authoritative detailed record for this resource investigation.

## Current decision

Prioritise Portuguese reconciliation/allergy requirements and a bounded set of approved Portuguese-language RCM/SmPC passages for the first experiment. Use terminology resources to map ingredients and products. Keep SNS care-process rules, medicine-use/access criteria and product interactions separate.

| Source family | Intended role | Current evidence and limit |
| --- | --- | --- |
| DGS reconciliation/allergy norms; SPMS/CTC CPARA | Portuguese information requirements, source reconciliation and allergy recording | Verified sources are in Investigation 002; they are not a complete drug-pair table |
| INFARMED FNM/CNFT | SNS-specific medicine-use criteria and access procedures | Select and check a therapeutic module when needed; do not turn access/economic criteria into patient-risk labels |
| INFOMED and approved RCMs; EMA Portuguese SmPCs | Versioned product-specific contraindication/interaction evidence | Evidence register R01–R03 exists; R04 is a new amoxicillin-hypersensitivity candidate for medical review. National identifiers/commercialisation and clinical rule adjudication remain pending |
| RxNorm/RxNav | Mapping Synthea-origin medication names/codes | Mapping resource, not planned DDI detection. RxNav's interaction functionality was discontinued; verify compatible local identities |
| openFDA labels | Optional supplementary regulatory text | US product context and variable fields; not the main Portuguese rule source or a complete pair catalogue |
| DDInter | Optional pair discovery/coverage comparison | Prior candidate, not downloaded or matched to Portuguese products in this pass; recheck exact release, fields and terms before use |
| DrugBank / DrugCentral | Conditional supplementary mapping/knowledge | Access, licence and task coverage require current verification. Do not make the Portuguese prototype depend on unconfirmed access |

Earlier availability/licence observations were checked on 22 September and must not be presented as newly verified current access. No pharmacological corpus was imported or redistributed.

## Rule and mapping requirements

Record rule ID, covered ingredient/product, context predicates, source title and section, exact version/hash, proposition category, evidence link and adjudication status. Preserve source qualifiers, especially contraindication versus precaution and indication-dependent conditions. A product RCM is documentary evidence; transforming it into executable predicates is a separate checked step.

For Portuguese mapping, retain DCI, brand/generic identity, form/strength, CNP/registration where verified, AIM holder and provenance. A US terminology code, EU authorisation and current national commercialisation are distinct facts. Keep unresolved mappings explicit.

## Evaluation meaning

If reference alerts and system rules use the same source, the experiment measures correct retrieval/application of that bounded knowledge, not independent clinical truth. Separately test entity/state extraction, source support, rule applicability and end-to-end alerts. Do not count absent pairs as safe negatives or undocumented allergies as confirmed absence. [Evaluation](evaluation.md) defines trigger, non-trigger and indeterminate reference states.

Initial source-backed coverage is contemporary ticagrelor/claritromicina, confirmed ticagrelor hypersensitivity and an apixabano/NSAID precaution. A 30 October extension documents same-ingredient amoxicillin hypersensitivity (R04), supported by harmonised RCM text hosted by INFARMED and awaiting product/version and clinical review. The [three review scenarios](clinical-scenarios/README.md) apply R01, R04 and R03 without claiming validation. Other drug pairs, cross-reactive allergies, dose adjustment and comprehensive Portuguese medicine coverage are outside the initial rule set until explicitly sourced and reviewed.
