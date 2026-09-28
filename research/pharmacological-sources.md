# Available pharmacological knowledge

Checked on 22 September 2026. These sources contain knowledge about medications; they are not patient-history datasets. Website availability does not demonstrate sufficient coverage for the use case.

| Source | Function to investigate | Access and relevant limitation |
| --- | --- | --- |
| **[RxNorm and RxNav](https://lhncbc.nlm.nih.gov/RxNav/information/FAQs.html)** | Normalisation of names, ingredients, and identifiers | RxNav's DDI functionality ended on 2 January 2024. RxNorm should not be planned as an interaction checker. Terms differ between the API and full downloads; consult the [official files](https://www.nlm.nih.gov/research/umls/rxnorm/docs/rxnormfiles.html) |
| **[openFDA Drug Label](https://open.fda.gov/apis/drug/label/)** | Retrieve text on interactions, contraindications, and warnings | Public API. Sections vary; it is not a complete table of interaction pairs. The page itself describes limitations in correspondence with approved/current labels. Check [fields](https://open.fda.gov/apis/drug/label/searchable-fields/) and [terms](https://open.fda.gov/terms/) before building or redistributing a corpus |
| **[DrugBank](https://go.drugbank.com/releases/latest)** | Conditional candidate for pharmacological information | At the time of checking, academic downloads were temporarily paused. The academic package states CC BY-NC 4.0; Open Data offerings are not equivalent to the full DDI dataset. Do not make feasibility depend on this access |
| **[DDInter 2.0](https://ddinter2.scbdd.com/download/)** | Priority candidate for investigating interaction pairs and their evidence | Data under [CC BY-NC-SA 4.0](https://ddinter2.scbdd.com/terms/). Check which fields are actually included in downloads and coverage of the selected medications. An absent pair does not prove absence of risk. See also the [authors' paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11701621/) |
| **[DrugCentral](https://drugcentral.org/download)** | Complementary source for ingredients, indications, and targets | [CC BY-SA 4.0](https://drugcentral.org/privacy). Drug–target interactions are not drug–drug interactions. It is not the proposed first choice for DDI labels |

## Questions to resolve in the pharmacological investigation

1. Which ingredients appear in both the synthetic data and the knowledge base?
2. Are compatible identifiers, severity, conditions, and bibliographic references available for export?
3. Which distinctions are needed between drug interactions, individual allergies, and intolerances?
4. Which situations require context the dataset does not provide?
5. How should adjudicated negative cases and cases with insufficient information be selected?
6. Who can review the limited set of rules and expected outcomes?

Methodological recommendation: start with a small number of explicitly documented situations. Preserve each rule's provenance and separate retrieval/explanation evaluation from detection evaluation. A DDI database does not automatically resolve cross-reactive allergies.

[FHIR AllergyIntolerance R4](https://hl7.org/fhir/R4/allergyintolerance.html) distinguishes verification statuses; [MedicationStatement R4](https://hl7.org/fhir/R4/medicationstatement.html) distinguishes temporal medication information. These are references for interpreting records, without requiring a FHIR server to be implemented at this stage.
