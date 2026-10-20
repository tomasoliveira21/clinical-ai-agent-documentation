# Desenvolvimento das queries — 20 de outubro de 2026

[Updated PRISMA diagram](../../diagrams/refined-flow-2026-10-20.png) · [Editable draw.io](../../diagrams/refined-flow-2026-10-20.drawio)

## Current total after repository reconciliation

**303 identified source entries; 14 exact overlaps; 289 distinct bibliographic candidates.** The query still returns 219 PubMed records. The complete curated register now includes **84 previously documented candidates**: 66 P/S notes, six additional comparators including HPO/MCP, and twelve directed PubMed checks. Four of the latter checks were already in the query. The raw identification total is slightly above 300; no records were cut to force the number.

The earlier 280 total covered only the original 71-reference control register. It is preserved in `initial-71-*` files. The section below documents that initial calculation; current reproducible outputs use `extended-reference-register.json`. See [the inventory correction and its boundaries](repository-reconciliation.md). The 289 candidates are not all read, finally eligible or independent studies. General bibliography items (methods, regulations, terminology specifications and dataset artefacts) have a separate role.

## Initial development using the 71-reference control register


**Proposta para uma revisão técnica delimitada: 219 registos PubMed + 71 candidatos suplementares existentes = 290 entradas antes de deduplicar; 280 candidatos bibliográficos após 10 correspondências de identidade confirmadas.** Todos os 66 P01–P64/S01–S02 e os cinco comparadores INV004 continuam representados. Isto não é uma contagem de estudos independentes, leituras ou inclusões finais.

## Decisão e condição de utilização

O estudante indicou um limite de viabilidade de cerca de **300 candidatos no total de todas as fontes**, preservando as referências já identificadas. Foram testadas variantes por conceitos/tarefas e verificada a cobertura do registo conhecido. Recomenda-se a **FOCUSED_E** como opção delimitada: exigir tarefas de consulta de registos, raciocínio temporal, síntese longitudinal ou segurança/reconciliação de medicação/alergias, incluindo comparadores sem LLM.

Não se cortaram os primeiros 300 resultados, não se restringiu por acesso aberto e não se inseriram títulos, autores ou DOI dos papers desejados na query temática. O número é uma restrição de viabilidade declarada; a escolha das tarefas é o recorte científico. A comparação com variantes mais amplas e as perdas ficam explícitas. Não se afirma que este seja o melhor compromisso possível nem uma pesquisa exaustiva.

**Esta pasta é desenvolvimento de pesquisa, não substituição retroativa do passe de 17/10 nem um PRISMA final.** A adoção desta opção precisa de ser descrita como alteração do recorte/protocolo, mantendo o tema e os objetivos da formalização. Os critérios C1–C6/E1–E6 continuam a exigir avaliação dos candidatos. A leitura anteriormente indicada pelo estudante para 66 referências mantém-se separada da elegibilidade final.

## Como se chegou à proposta

| Teste | PubMed | Interpretação |
| --- | ---: | --- |
| Q1 anterior, reexecutada até 20/10 | 2 513 | Referência ampla; os 2 509 de 17/10 permanecem históricos |
| QA_STRAND | 104 | Perguntas/consultas sobre registos; cobertura demasiado estreita sozinha |
| FOCUSED_A | 156 | QA, reconciliação e tarefas temporais selecionadas |
| FOCUSED_B | 171 | Acrescenta termos explícitos de segurança da medicação |
| FOCUSED_C | 206 | Acrescenta agentes, handoff, erros e grafos longitudinais; contém expressão não reconhecida |
| FOCUSED_D | 209 | Corrige a expressão não reconhecida por conceitos gerais de raciocínio tabular |
| **FOCUSED_E** | **219** | Acrescenta reconciliação por NLP/regras/ontologias sem exigir LLM; proposta para o limite total |
| FOCUSED_F | 330 | Amplia perguntas de doentes e timelines de medicação |
| FOCUSED_G | 257 | Restringe o novo ramo de perguntas a evidência/grounding ou hospitalização |

As variantes foram desenvolvidas e comparadas nesta sessão; não foram pré-registadas. As respostas, IDs, traduções e avisos da API estão em `raw/` e `query-results.json`. O aviso de C é preservado. E não tem expressões entre aspas não reconhecidas. A tentativa inicial de F excedeu o comprimento permitido para um URL GET; foi reescrita por fatorização booleana equivalente, sem mudar os termos, antes de obter a contagem. O erro está em `failed-attempts.json`.

## Query e cobertura científica

A [query proposta completa](recommended-query.txt) está pronta para copiar para PubMed. As expressões e variantes exatas estão em [protocol.json](protocol.json). Campos e período: título/resumo (`[tiab]`), alternativa MeSH de registos clínicos, publicações de 01/01/2018 a 20/10/2026. As datas e termos dos documentos históricos não foram reescritos.

A estrutura de E combina:

- métodos de linguagem, recuperação ou consulta com contexto de registos de doentes;
- tarefas de QA/text-to-SQL/raciocínio tabular, temporalidade/síntese longitudinal, reconciliação, segurança, handoff ou agentes relacionados com medicação;
- um ramo adicional para reconciliação de medicação/alergias com NLP, regras ou ontologias, mesmo sem LLM.

Não exige simultaneamente `Portuguese`, `synthetic`, `RAG`, `agent` e `longitudinal`: isso eliminaria comparadores admitidos pelo tema. As referências específicas de dados sintéticos, língua portuguesa, ontologias e avaliação podem continuar como candidatos suplementares ou contexto, conforme a respetiva elegibilidade. O idioma/contexto PT do protótipo não obriga todos os artigos da revisão a serem portugueses.

## Os papers conhecidos continuam disponíveis?

**Sim, no conjunto combinado; não todos através da mesma query PubMed.** E recupera diretamente, entre outros: P02 (síntese longitudinal), P03 (TIMER), P04 (EHRAgent), P17 (LongHealth), P26 (reconciliação de alergias), P48 e os comparadores SAFE-AI, MIRA, PAUSE e jornadas longitudinais.

Todos os outros candidatos do registo existente permanecem na rota suplementar com proveniência própria. DrugEHRQA, EHRSQL, EHRNoteQA, EHRCon e emrQA, por exemplo, não recebem uma falsa origem PubMed. Um DOI sem correspondência nesta verificação não prova que não exista outra versão indexada.

**Perdas relevantes do ramo PubMed são explícitas:** P42 (síntese clínica), P49 (avaliação de respostas a perguntas de doentes) e P56 (RAG versus contexto longo/timelines) são recuperados por G mas não por E. Continuam no conjunto combinado através do registo suplementar. Isto mostra que E não tem cobertura integral por query única, mesmo para artigos com PMID conhecido.

A consulta DOI/PMID `REFERENCE_IDENTITY_LOOKUP` é apenas um controlo de identidade/indexação. Os seus 33 resultados não são uma nova fonte de descoberta nem se somam aos 219. Foram verificadas ligações PubMed para 33 dos 71 candidatos conhecidos. Isto não é uma estimativa formal de recall: o registo conhecido é oportunista, inclui contexto e referências anteriores ao período, e não é um gold standard independente de estudos elegíveis.

Ver [cobertura por referência](known-reference-coverage.csv), [registo combinado](candidate-register.csv) e [resumo reconciliado](coverage-summary.json).

## Contagens e PRISMA

| Operação proposta | Quantidade | Estado |
| --- | ---: | --- |
| Identificação por PubMed E | 219 | IDs completos recuperados |
| Candidatos suplementares existentes | 71 | 66 fichas P/S + 5 comparadores INV004; rota delimitada e não exaustiva |
| Entradas das duas rotas | 290 | Antes de conciliar identidades |
| Sobreposições exatas confirmadas | 10 | Correspondência DOI/PMID; sem eliminação automática de famílias por título |
| Candidatos bibliográficos após conciliação exata | 280 | Metadados prontos para o novo passe de triagem; versões ainda podem relacionar-se |
| Exclusões, recuperação integral e inclusões finais do novo passe | Por estabelecer | Nenhuma dessas operações foi declarada concluída nesta pasta |

A fonte suplementar não é uma segunda pesquisa sistemática exaustiva. Há artigos com papéis diferentes e datas anteriores a 2018: podem ser inelegíveis para o núcleo e continuar úteis no enquadramento, após decisão explícita. Não se transfere para os 280 a triagem automática do conjunto antigo nem se assume que todos os mantidos são elegíveis.

G gerou 257 registos. Com os mesmos 71 candidatos suplementares e 13 sobreposições verificadas, o conjunto seria **315 candidatos**. A variante F daria ainda mais resultados. Essas alternativas ficam como comparação de cobertura, sem cortar listas para obter o número desejado.

Se novas fontes/pesquisas por citações acrescentarem referências, o total muda: não se oculta a nova identificação nem se interrompe uma fonte a meio para manter o limite. Deve rever-se o recorte/viabilidade e reportar todas as operações efetivamente executadas. IEEE e Scopus continuam sem nova pesquisa executada.

O diagrama atual continua a descrever o passe de 17/10. Um futuro diagrama desta opção deve incluir a rota de **outras fontes** e só preencher triagem, recuperação, elegibilidade e inclusão com os respetivos registos. A diferença entre 2 513 e 219 é refinamento de query, não 2 294 exclusões após leitura.

## Evidência e reprodução

- `raw/*.json`, `requests.json`: respostas ESearch, URLs, datas e hashes; IDs completos para cada teste.
- `raw/metadata.xml.gz`, `metadata-request.json`, `metadata.json`: metadados de G e controlos de identidade; 277 registos no total, incluindo um registo de livro/relatório. Não são todos resultados de E.
- `recommended-records.json`: apenas os 219 registos da opção E.
- `known-reference-coverage.csv`: correspondências por candidato e query.
- `candidate-register.csv`: conjunto combinado sem as dez sobreposições exatas; elegibilidade por decidir.
- `analyze_coverage.py`: valida hashes/contagens e reconstrói cobertura e registo a partir da evidência guardada.
- `run_queries.py`, `fetch_metadata.py`: scripts de aquisição, sem credenciais. As queries já guardadas são reutilizadas. Para uma nova data, criar outra pasta/protocolo; não sobrescrever este snapshot.

Verificação local sem rede, a partir desta pasta:

```sh
python3 analyze_coverage.py
```

Referências metodológicas: [PRISMA 2020, itens 6–8 e 16](https://www.prisma-statement.org/s/PRISMA_2020_expanded_checklist-yc78.pdf) e [PubMed Help](https://pubmed.ncbi.nlm.nih.gov/help/). PRISMA pede a estratégia e os limites efetivamente usados e permite descrever validação com estudos conhecidos; não exige um máximo de resultados.
