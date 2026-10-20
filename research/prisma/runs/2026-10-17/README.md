# Pesquisa direta e seleção assistida — 17 de outubro de 2026

> Atualização posterior: a [auditoria e reconciliação](../../audits/2026-10-17/README.md) regista a leitura indicada para 66 referências com ficha, identifica motivos de exclusão a reapreciar e resolve relações de versões. As contagens abaixo preservam o passe original; não são decisões finais revistas.


Este registo documenta **operações automáticas e verificações dirigidas pelo assistente**. Não atribui ao estudante leitura, análise pessoal ou aprovação de qualquer quantidade de artigos. A formalização aceite mantém-se.

## Resultado verificável

| Operação | Resultado | Limite da afirmação |
| --- | ---: | --- |
| Q0 exploratória | 14 955 correspondências | Não é um denominador de triagem |
| Q1 focada em registos de doentes | 2 509 correspondências | Resultado da pesquisa, não artigos lidos |
| Identificadores e metadados Q1 exportados | 2 509 | Exportação completa deste resultado PubMed, incluindo cinco entradas PubmedBookArticle |
| PMID repetidos / DOI não vazios repetidos | 0 / 0 | Não prova independência entre estudos ou versões |
| Grupos de títulos normalizados iguais | 49 | Preservados; não eliminados automaticamente |
| Registos com proposta automática de triagem | 2 509 | Regras AUTO-TA-3, não revisão humana |
| Propostas automáticas de exclusão | 1 032 | E3: 215; E4: 817; todas por validar |
| Mantidos/incertos com tentativa de recuperação | 1 477 | Não equivale a inclusões |
| Textos completos confirmados nas rotas tentadas | 787 | Recuperados, não todos lidos/avaliados |
| Texto completo não confirmado nas rotas tentadas | 690 | Falha de acesso ou página por inspecionar; não exclusão pelo conteúdo |
| Candidatos suplementares já existentes | 71 | 66 notas P/S e cinco comparadores da Investigação 004; rota separada |
| Textos recuperados nessa rota suplementar | 59 | Pode haver sobreposição com PubMed; não somar totais |
| Sobreposições suplementares/core por DOI exato | 16 | Versões sem DOI coincidente ainda podem relacionar-se |
| Verificações dirigidas com âmbito explicitado | 46 entradas | Não é total de leituras pessoais nem de estudos incluídos |
| Inclusões finais / exclusões finais em texto completo | Por estabelecer | Não existem decisões humanas finais registadas |

Reconciliação operacional: **2509 = 1032 propostas de exclusão + 1477 mantidos/incertos**; **1477 = 787 textos confirmados + 690 não confirmados**. Estas igualdades descrevem o passe automático, não um PRISMA final validado.

## Como pesquisámos

Mantivemos os blocos corrigidos v0.2: Q0 = M AND (H OR P); Q1 = M AND P. M cobre modelos de linguagem, recuperação, QA, sumarização e ferramentas; P exige registos/notas/históricos de doentes. Campos PubMed: título/resumo e alternativa MeSH de EHR. Período de publicação: **2018-01-01 a 2026-10-17**. Não aplicámos filtros de idioma, acesso aberto ou tipo de publicação na query. A língua é uma condição de elegibilidade posterior.

A redução de Q0 para Q1 é refinamento da pesquisa, não exclusão após leitura. Q0 e Q1 não se somam. Os números de 13 de outubro continuam no guia com a sua data; não são substituídos nem misturados com este novo resultado.

As queries exatas e o âmbito estão em [protocol.json](protocol.json); respostas ESearch em [Q0](raw/q0-esearch.json) e [Q1](raw/q1-esearch.json). Cada lote XML de metadados está preservado comprimido, sem perda, em `raw/`. O [manifesto](manifest.json) regista os hashes; [requests.json](requests.json) conserva URLs e datas. O manifesto de coleção foi regenerado numa retoma para incluir cinco registos de livro/capítulo inicialmente omitidos pelo parser. Esta correção foi concluída antes da triagem. Não se afirma pré-registo do protocolo.

## Cobertura efetivamente executada

PubMed foi a fonte de exportação completa. Os testes públicos sem credenciais deram **Scopus HTTP 401** e **IEEE HTTP 403**, registados em [source-access-checks.json](source-access-checks.json). Isto verifica essas APIs sem credenciais; não determina se o estudante tem acesso institucional às interfaces web. Não executámos nem inventámos pesquisas nessas bases.

A coleção suplementar é delimitada e oportunista: candidatos já presentes nas notas e na síntese comparativa, com novas verificações das publicações originais. Não é uma pesquisa exaustiva da ACL, arXiv ou de citações. A existência de uma publicação fora do resultado Q1 não autoriza atribuir-lhe essa origem. Esta cobertura sustenta uma revisão técnica qualitativa com limitações explícitas, não uma revisão sistemática multidisciplinar completa.

## Deduplicação e versões

Os 2 509 PMID são distintos e não há DOI não vazios repetidos. Há [49 grupos de títulos iguais](duplicate-candidates.json), incluindo preprints/artigos. Conservámos todos os relatórios: mesmo título não prova duplicação bibliográfica, e publicações diferentes podem relatar o mesmo estudo. Não há remoções confirmadas por duplicação neste passe; a ligação final entre relatórios e estudos continua necessária antes de contar estudos incluídos.

## Triagem: o que foi feito e porque se propõe excluir

O [CSV de triagem](title-abstract-triage.csv) tem uma linha por registo, regra aplicada, motivo proposto, localização da evidência e estado de confirmação. A decisão é **proposta automática**, não conclusão de leitura crítica.

- **E3 proposto:** título que sinaliza revisão/survey/meta-análise/bibliometria, ressalvando revisão de processos clínicos, ou tipo Editorial/Comment/Published Erratum. Um trabalho misto com avaliação empírica própria pode ter de ser recuperado; a regra não resolve esse caso sozinha.
- **E4 proposto:** título que descreve uma tarefa diferente, como previsão ou extração isolada, sem sinais protegidos de QA, síntese, reconciliação, temporalidade, medicação/segurança ou agentes. É uma heurística lexical conservadora, ainda falível; não substitui avaliação semântica de casos de fronteira.
- **Mantido/incerto:** restante conjunto; ausência de resumo não é razão de exclusão. Não propusemos E1/E2/E5/E6 apenas por inferência de palavras-chave ou indisponibilidade de texto.

As regras foram calibradas de modo rastreável: v1→v2 recuperou 62 candidatos para proteger agentes, raciocínio e segurança da medicação; v2→v3 recuperou mais 34 porque mencionar guideline/consensus/perspective não demonstra publicação não primária. Nove propostas mudaram de E3 para E4 nessa segunda alteração. Regras, contagens anteriores e IDs alterados estão em `calibration-v1/` e `calibration-v2/`. A versão atual foi registada antes de executar o respetivo passe.

Antes de usar estas propostas como exclusões finais, é preciso auditar os casos de fronteira, os falsos positivos potenciais e aplicar os mesmos critérios ao conjunto declarado. Uma amostra de auditoria não transforma o resto em decisões humanas.

## Recuperação: o que conta como texto completo

Tentámos Europe PMC XML para candidatos com PMCID; para os restantes, o destino público do DOI, quando existente. Fomos depois a fontes originais dos candidatos suplementares e verificámos alternativas por DOI/Europe PMC. O [registo](retrieval.csv) guarda URL, data, resultado HTTP, formato, hash e limitação.

Um XML só foi contado quando contém corpo de artigo com conteúdo utilizável. Uma página de editor, resumo, paywall ou resposta CAPTCHA não foi contada automaticamente como texto completo. PDF/HTML suplementar exigiu conteúdo de artigo extraído/verificado. Os ficheiros completos ficaram num cache local fora do repositório; publicamos metadados, hashes e decisões, não redistribuímos PDFs indiscriminadamente. Tentativas públicas limitadas não provam indisponibilidade global; acesso institucional e autor/repositório podem resolver casos.

## Verificações dirigidas e decisões de âmbito

A tabela abaixo é um conjunto de propostas assistidas com profundidade explícita. **Não é a lista de estudos incluídos**. `core_candidate` não confirma C1–C6 integralmente; as lacunas e a confirmação humana estão no [CSV](targeted-assessment.csv). Análise da fonte e leitura pessoal continuam separadas.

| Candidato | Proposta assistida | Razão / limite | Âmbito consultado |
| --- | --- | --- | --- |
| P02 | core_candidate | Longitudinal summaries using narrative and structured records; prediction-only component is not the eligibility basis. | Abstract; prior source-located task/method note reused |
| P03 | core_candidate | Temporal instruction and question answering over longitudinal clinical records. | Introduction; Study design and data source |
| P04 | core_candidate | Executable-code questions over EHR tables; execution and answer correctness must be distinguished. | Abstract; prior source-located method note reused |
| P08 | background_E4 | Evaluated endpoints are length of stay, readmission, myocardial infarction and anaemia prediction, rather than eligible record QA/summarisation. | Abstract; four-task experimental description |
| P15 | core_candidate | Medication QA combines EHR tables and narrative notes; paper DOI differs from a linked dataset DOI. | Abstract; original ACL paper identity |
| P16 | core_candidate | Text-to-SQL EHR benchmark includes temporal and unanswerable questions; separate cohort and individual tasks. | Abstract; dataset construction description |
| P17 | core_candidate | Evaluated QA over clinician-authored fictional patient histories. | Background; Methods / LongHealth |
| P18 | core_candidate | QA across patient discharge summaries with clinician-reviewed benchmark questions. | Abstract; dataset description |
| P19 | core_candidate | Consistency checking between patient notes and tables is directly relevant to reconciliation. | Abstract; EHRCon task description |
| P20 | core_candidate | Patient-record question-answer evidence benchmark with empirical baselines. | Abstract; dataset methodology described there |
| P24 | boundary_pending | Drug recommendations and pharmacology QA are relevant comparators, but patient-record-specific task eligibility needs closer assessment. | Opening summary; downstream tasks and patient-context paragraphs |
| P26 | core_candidate | Reconciles allergy list against challenge results in notes/flowsheets, with empirical evaluation. | Summary Methods and Results |
| P43 | background_E4 | Diagnostic/treatment decision evaluation informs safety; do not count it automatically as a separately evaluated record-QA task. | Opening article summary; existing source-located note reused |
| P44 | core_candidate | Shared-task overview contains original patient-record QA benchmark/system evaluation, despite the word overview. | Abstract; Data Description |
| P45 | core_candidate | Combines patient factual evidence and external knowledge; extract the patient-record benchmark separately. | Abstract; patient-record retrieval discussion |
| P46 | boundary_pending | Patient-posed postoperative questions do not by themselves establish use of patient-record evidence; keep evaluation-method relevance separately. | Abstract; patient question and evaluation description |
| P48 | core_candidate | Patient-question/EHR alignment dataset with original technical validation. | Background and Summary; Methods / Data |
| P49 | core_candidate | Empirical evaluation of evidence-grounded answers to hospitalisation questions; use final journal DOI and preserve preprint relationship. | Opening summary; Results / human judgments description |
| P51 | background_E4 | Evaluates MenatQA, TimeSensitiveQA, TempReason and UnSeenTimeQA; clinical motivation is not an evaluated patient-record task. | Abstract; Datasets section |
| P52 | core_candidate | Synthetic patient-specific CKD/polypharmacy medication review with empirical evaluation; label preprint. | Summary Background and Methods |
| P53 | core_candidate | Evaluated synthetic longitudinal EHR benchmark; verify task-level outputs before transferring safety claims. | Abstract; benchmark construction description |
| P54 | core_candidate | Longitudinal real-record benchmark includes fact QA and temporal reasoning separately from clinical decisions. | Abstract; benchmark comparison and task-suite description |
| P55 | background_E4 | Medication names and continued/stopped classification are component evidence; isolated extraction/status classification is outside the current core task boundary. | Methods 3.1 Task overview; retain as medication-state component reference |
| P57 | core_candidate | Patient-case questions tied to prospective cutoffs directly test future-information leakage; case-report provenance must be explicit. | Abstract; Data and Code Availability |
| P58 | core_candidate | Builds patient-level chemotherapy timelines across clinical notes rather than stopping at isolated entity extraction. | Abstract; two-step patient timeline workflow |
| P59 | core_candidate | Discharge QA includes medication questions; other-patient retrieval must remain distinguishable from the target history. | Abstract; benchmark/task description |
| P60 | core_candidate | Evaluates longitudinal evidence retrieval and temporal aggregation in evolving patient memory. | Abstract; Benchmarking and Analyzing Longitudinal Medical Agent Memory Failures |
| P62 | core_candidate | FHIR-based clinical QA with evaluated retrieval and tool strategies. | Abstract; Data and Code Availability |
| P63 | core_candidate | Separates patient narrative from clinical record and evaluates discrepancy reconciliation. | Abstract; Methods 3.1 Problem Formulation |
| INV004-SAFE | core_candidate | Detects bounded epinephrine safety events from patient charts using extraction and explicit graph execution; no RDF/OWL claim inferred. | Methods / Overview |
| INV004-MIRA | core_candidate | Mixed autonomous workflows include evaluated patient-level medication reconciliation/safety; isolate that component. | Safety and robustness evaluation; prior source-located comparative note reused |
| INV004-PAUSE | core_candidate | Evaluates evidence-supported ICU-to-ward handoff summaries; label preprint and distinguish claim/document metrics. | Evaluation framework |
| INV004-JOURNEYS | boundary_pending | Individual trajectories and graph queries are relevant, but reported evaluation focuses substantially on extraction and cohort analysis; C1 boundary remains open. | Opening summary; physician-reference evaluation paragraphs |
| INV004-TEMPORAL | core_candidate | Aligns narrative events with structured temporal anchors and evaluates reconstructed patient timelines. | Abstract; Methods 3.1 Task formulation |
| PUBMED-42875467 | retrieval_or_boundary_pending | New close comparator: long-history synthesis and matched skill-library/RAG conditions; full-text methods remain to verify. | Original PubMed abstract only; full text not confirmed |
| PUBMED-42857748 | priority_source_check | Patient-specific deprescribing combines diagnoses and notes; targeted medication class and local rules limit transfer. | Original abstract and Methods |
| PUBMED-42784988 | retrieval_or_boundary_pending | Trajectory reasoning may be prediction-only; resolve task boundary rather than including because it is agentic. | Original PubMed abstract only; full text not confirmed |
| PUBMED-42761240 | priority_source_check | EHR plus knowledge graph and MCP is relevant, but cohort/research queries must be separated from individual-record review. | Original abstract and Methods |
| PUBMED-42759594 | retrieval_or_boundary_pending | Summary quality and documentation time are different outcomes; observational design needs appraisal. | Original PubMed abstract only; full text not confirmed |
| PUBMED-42709992 | priority_source_check | Synthetic longitudinal charts and sentence-level provenance; formative usability does not validate summary accuracy. | Original abstract and Methods |
| PUBMED-42691437 | retrieval_or_boundary_pending | Preconsult record summaries with explicit patient-level fabrication concerns; verify full methods. | Original PubMed abstract only; full text not confirmed |
| PUBMED-42393985 | retrieval_or_boundary_pending | Hybrid DDI identification and clinician-reviewed explanations; verify full text and rule evidence before clinical transfer. | Original PubMed abstract only; full text not confirmed |
| PUBMED-42369494 | retrieval_or_boundary_pending | Medication extraction/change labels are component evidence; core-versus-background boundary requires full text. | Original PubMed abstract only; full text not confirmed |
| PUBMED-42217263 | retrieval_or_boundary_pending | Patient-identity integrity is a safety comparator; code-copying is not automatically a core record-QA task. | Original PubMed abstract only; full text not confirmed |
| PUBMED-42101844 | priority_source_check | Prospective single-arm summary deployment; distinguishes clinician-reported safety from objective causal benefit. | Original abstract and Methods |
| PUBMED-41758155 | priority_source_check | Empirical factuality evaluation plus clinical summary workflow; human-reference construction needs separate appraisal. | Original abstract and Methods |

Exemplos concretos: P08 é útil para enquadrar recuperação temporal, mas os seus endpoints avaliados são previsão; P51 avalia datasets de QA temporal geral, sem um benchmark de registos de doentes nos conjuntos inspecionados. P55 é útil para estado de medicação, mas avalia extração/classificação isolada. Estes trabalhos continuam citáveis como enquadramento/componentes; não foram apagados por não encaixarem no núcleo. P44, apesar de ser um overview, tem avaliação própria do benchmark e dos sistemas; não deve ser excluído automaticamente pela palavra do título.

## O que ainda não é possível afirmar

1. Que todos os textos recuperados foram lidos ou criticamente avaliados: recuperação e avaliação são operações diferentes.
2. Que as 1 032 propostas são exclusões definitivas, ou que todos os mantidos são elegíveis.
3. Que o conjunto contém um determinado número de estudos independentes: versões e relatórios ainda precisam de ligação.
4. Que houve leitura pessoal, aprovação dos orientadores, dupla revisão independente ou avaliação clínica. Nenhuma destas ações foi inferida.

O próximo trabalho científico está agora explicitado por linha: resolver os casos de âmbito/acesso, completar a avaliação dos candidatos do conjunto escolhido e confirmar o processo de seleção que será relatado. Não há quota de artigos para o estudante ler nem se exige processar os antigos exports exploratórios. Se a revisão final for focada, a sua cobertura e método devem ser descritos assim; não se deve reivindicar um rastreio sistemático completo dos 2 509 registos.

## Ficheiros e reprodução

- [flow-counts.json](flow-counts.json): contagens reconciliadas e valores ainda não estabelecidos como `null`.
- [records.json](records.json): metadados completos dos registos PubMed.
- [title-abstract-triage.csv](title-abstract-triage.csv): propostas automáticas por registo.
- [retrieval.csv](retrieval.csv): acesso por candidato mantido/incerto.
- [supplementary-source-checks.json](supplementary-source-checks.json): proveniência, versão, DOI e tentativas dos candidatos suplementares.
- [targeted-assessment.csv](targeted-assessment.csv): verificações dirigidas com âmbito de leitura da fonte.
- [scripts/](scripts/): recolha, triagem, recuperação e validação; usar uma nova pasta de execução, nunca sobrescrever esta fotografia histórica.
- [Diagrama em inglês](../../diagrams/README.md), disponível em [PNG](../../diagrams/direct-flow-2026-10-17.png), [SVG](../../diagrams/direct-flow-2026-10-17.svg), [draw.io](../../diagrams/direct-flow-2026-10-17.drawio) e [Mermaid](../../diagrams/direct-flow-2026-10-17.mmd): novo formato visual, com as mesmas contagens e decisões pendentes.

Referências metodológicas: [PRISMA 2020](https://www.prisma-statement.org/prisma-2020-flow-diagram), [NCBI E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25501/) e [Europe PMC REST](https://europepmc.org/RestfulWebService). O uso destas fontes não certifica que a revisão esteja concluída.


Validação local sem rede: `python3 scripts/validate.py`. As verificações confirmam a cobertura integral dos IDs, hashes dos XML comprimidos, reconciliação dos registos/CSV e ausência de decisões humanas ou inclusões finais inferidas.
