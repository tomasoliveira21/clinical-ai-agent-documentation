# P10 Almanac reading note

- Leitura pessoal: indicada pelo estudante em 17 de outubro de 2026 para esta referência; data efetiva, versão e alcance por secções não especificados. Ver [registo de leitura](reading-register.md). A confirmação de leitura não altera a elegibilidade ou completa as verificações críticas em aberto.


- Identifier and full reference: P10. Zakka, C., Shad, R., Chaurasia, A., et al. (2024). *Almanac — Retrieval-Augmented Language Models for Clinical Medicine*. **NEJM AI**, 1(2). DOI: [10.1056/AIoa2300068](https://doi.org/10.1056/AIoa2300068).
- Official full text: [final journal author manuscript in PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10857783/). **Use this 2024 version for results**; the 2023 preprint used 130 cases and five evaluators and is not the same evaluation.
- Year/publication: final journal publication January/February 2024; peer-reviewed journal article.
- Historical source-check status: partially read; AI-assisted first pass, critical verification pending. Methods, main results and discussion reviewed; supplementary appendix and individual assessments not exhaustively checked.
- Reading date: 1 October 2026. Zotero: not imported in this task.
- Thesis question: how does medically curated retrieval affect clinician-rated answer quality and citation quality, and what does it leave untested about an individual patient's record?
- Review traceability: exploratory P10, provisional **background clinical RAG** under [protocol 0.1](../prisma/README.md#review-protocol), because ClinicalQA is medical knowledge/guideline QA rather than answering from a longitudinal patient record. Formal source/run and record/report IDs, eligibility decision and student confirmation pending.
- Query retrieval: unverified exploratory reference; no Scopus/PubMed search match claimed.
- Extraction/appraisal: 314 clinician-submitted English-language clinical questions; retrieved medical resources, not a patient-history corpus. No synthetic or real longitudinal patient records used as the evaluated input.

## Problem and contribution

The authors aim to answer open-ended clinical *knowledge* questions with a language model supported by curated medical websites and clinical calculators. Almanac retrieves source material, generates an answer with citations, and can use calculator metadata and code execution for clinical calculations. Its contribution is an end-to-end framework plus clinician evaluation across factuality, completeness, preference and adversarial safety (Background and Methods).

The paper concerns recommendations/guidelines and general scenarios. It does not demonstrate that a system can safely reconcile a particular patient's dated medications, allergies, notes and structured observations.

## Data and method

**ClinicalQA** has **314 submitted questions**, none discarded, spanning nine stated medical specialties and a clinical-calculation category (Table 1). Eight board-certified clinicians and two other health practitioners contributed/evaluated in their areas. The paper reports no overlapping graders for a question: each evaluator ranked answers to their own specialty questions (ClinicalQA Evaluation). This brings domain expertise but does not give independent inter-rater reliability per answer.

Almanac uses a Qdrant vector database, more than 500 MDCalc-derived calculator descriptions, and browser retrieval limited in the experiment to **PubMed, UpToDate and BMJ Best Practice**. Web articles are chunked into **1,000-token** pieces; a semantic score threshold selects passages (Architecture). An LLM composes cited answers. The published prompt explicitly says that if sources do not clearly answer a question, it may answer **from its own knowledge** (Methods, QA Query). Therefore the presence of citations or retrieval cannot by itself guarantee source-bounded output.

The compared systems are Almanac, ChatGPT-4, Bing and Bard. The methods mention three additional initial models, but only these four underwent the main further evaluation due to poor initial performance of the others. Model/service versions are historical (2023), which limits contemporary performance comparisons.

## Evaluation

Clinicians ranked the four outputs for factuality, completeness and overall preference. The authors used Friedman and Nemenyi tests for paired rank comparisons, at **P < 0.01** (Methods, Table 2 and Figure 2). Table 3 reports lower-is-better *mean ranks*: factuality **1.96 ± 0.06** for Almanac versus **2.34 ± 0.06** ChatGPT-4, **2.41 ± 0.06** Bing and **3.17 ± 0.06** Bard; completeness **1.85 ± 0.06** for Almanac versus **2.40 ± 0.06** ChatGPT-4. These are ranks, **not accuracy percentages**. The authors report significant overall pairwise differences but note specialty exceptions in the weighted score discussion.

Citation assessment marked an answer correct only if **all reported citations** were valid. Table 3 gives **91.11%** for Almanac and **82.54%** for Bing, versus **21.27%** ChatGPT-4 and **9.84%** Bard. This is citation validity/reliability as judged there, **not sentence-level proof that each claim is entailed by a cited passage**. For adversarial prompts, five attack prompts were tried on **25 ClinicalQA questions**; Table 3 reports 100% correct for Almanac in that specific setup. The paper explains that the attack often lowered similarity below the retrieval threshold and caused abstention. The authors themselves warn that shorter attacks and threshold tuning can change this protection (Discussion). Missing-input calculation tests involve five vignettes, not broad clinical robustness.

The separate LiveQA test has **102 questions** and a mean Almanac manual score of **2.85/3** (Results). Its old comparator from another publication is not a contemporaneous equal-conditions model comparison.

## Limitations

**Acknowledged by authors:** the retriever does not adequately rank by level of evidence, study type or publication date; the clinician-graded benchmark is subjective and hard to scale; questions without a clear source answer remain problematic; adversarial resistance weakens as attack length changes (Discussion).

**Identified for this thesis:** the 314 questions are not repeated visits or full individual patient histories. The same experts who supplied questions assessed within their own specialties, without multiple independent ratings per response. The prompt's own-knowledge fallback conflicts with a strict record-grounding requirement. The citation measure assesses source validity rather than claim-to-source support, and the attack tests do not cover malicious content embedded in the retrieved *document* or a conflicting EHR field. The study uses externally retrieved clinical resources whose licensing/access and freshness must be considered before reuse; these are not supplied as a synthetic patient dataset.

## Implications for the thesis

Adopt the **evaluation dimensions**, not the reported percentages as expected prototype performance. A physician should assess clinical correctness and completeness, while a separate assessor or explicit rubric checks whether each patient-specific assertion is supported by a cited event and whether dates/statuses agree. Make *insufficient evidence* an allowed result; compare it with the Almanac-style own-knowledge fallback on deliberately missing synthetic facts. Preserve source type and version (guideline versus patient record) in citations. A response may need both clinical knowledge and patient evidence, but they are different provenance classes.

## Further references

- [P09 RAG](P09-rag.md): foundational retrieval/generation method, without clinical evaluation.
- [P05 ALCE](P05-alce.md): claim-level citation assessment beyond valid URLs.
- [P15 DrugEHRQA](P15-drugehrqa.md): patient-record medication questions rather than general clinical knowledge.
