from pathlib import Path
import json,csv,datetime,hashlib,re
p=Path(__file__).parent;c=json.loads((p/'counts.json').read_text());q=json.loads((p/'protocol.json').read_text());rows=json.loads((p/'revisao-150.json').read_text())
readme=f'''# Pesquisa bibliográfica — 31 de outubro de 2026

**Pesquisa e triagem assistida entregues. Lista prioritária de 150 referências para o estudante: 84 já identificadas no repositório + 66 novas.** As 66 fichas P01–P64/S01–S02 estão todas nessa contagem. Os outros 18 candidatos já documentados também foram preservados.

A lista de 150 é uma **fila de trabalho**, não o número de estudos incluídos numa revisão sistemática final. Permanecem **{c['retained_outside_priority']} outros relatórios retidos** no anexo; não foram excluídos por excederem a capacidade. Antes de fechar a revisão, é necessário decidir sobre esses candidatos ou declarar uma revisão técnica limitada por priorização. Não apresentar uma seleção prioritária como uma revisão sistemática exaustiva.

## Começar aqui

- [Folha de revisão Excel](outputs/prisma-2026-10-31/revisao-literatura-150.xlsx): 150 prioridades, outros retidos e propostas de exclusão. Preencher decisão, motivo, notas e estado do texto integral. Os campos do estudante estão em branco.
- [As 150 referências com resumos completos](revisao-150.csv), [RIS para Zotero](referencias-150.ris) e [BibTeX](referencias-150.bib).
- [Cobertura das 84 referências existentes](cobertura-referencias-existentes.csv): por referência, query temática, consulta dirigida e rota de preservação.
- [Registo completo](registo-completo.csv), [exclusões propostas](exclusoes-propostas.csv), [outros retidos](outros-retidos.csv), [relações entre versões](versoes-relacionadas.csv).
- [Métodos da pesquisa e limites](metodos-pesquisa.md), [critérios e formulário](criterios-e-avaliacao.md), [formulário de extração das 150](avaliacao-qualidade-150.csv).
- [Fluxo de identificação e triagem assistida](fluxo-prisma.png), [código Mermaid](fluxo-prisma.mmd), [contagens verificáveis](counts.json).

## Fontes e contagens reais

| Operação | Registos/relatórios |
| --- | ---: |
| PubMed, query temática completa | 225 |
| Europe PMC, query temática completa | 1 389 |
| arXiv, query temática completa | 159 |
| Entradas das três pesquisas completas | 1 773 |
| Candidatos previamente documentados no repositório | 84 |
| Entradas antes da deduplicação | 1 857 |
| Entradas duplicadas removidas | 146 |
| Relatórios distintos submetidos a triagem assistida | 1 711 |
| Propostas de exclusão do núcleo | {c['assistant_exclusion_proposals']:,} |
| Referências existentes mantidas como enquadramento | 28 |
| Candidatos retidos para confirmar elegibilidade | {c['retained_for_eligibility']} |
| Fila prioritária para o estudante | 150 |
| Outros candidatos retidos fora dessa fila | {c['retained_outside_priority']} |
| Estudos finalmente incluídos após avaliação integral | **Por determinar** |

A fila prioritária contém **117 candidatos retidos, 28 referências de enquadramento e 5 referências antigas fora do período**, preservadas por já pertencerem ao trabalho. São 150 referências de trabalho, com papéis diferentes. As cinco fora do período também aparecem no registo de propostas de exclusão: estes ficheiros são vistas sobre o mesmo ID, não conjuntos a somar.

O Europe PMC sobrepõe-se ao PubMed e o arXiv contém versões de artigos publicados. São três interfaces de pesquisa, não três conjuntos independentes. As contagens são de **registos/relatórios**, não de estudos independentes. Foram sinalizadas {c['version_relationships']} relações entre relatórios para evitar dupla contagem na síntese; nem todas são identidades de estudo confirmadas.

## Os papers antigos estão nas queries?

**Sim: os 84 candidatos constam das consultas dirigidas executadas**, por DOI, PMID ou título. As estratégias temáticas foram mantidas separadas dessas consultas de controlo.

- **26/84** tiveram correspondência nas pesquisas temáticas desta execução.
- **59/84** tiveram metadados recuperados pelas consultas dirigidas Europe PMC/arXiv.
- Considerando também Crossref e páginas oficiais ACL, NeurIPS, ICLR e PMLR, **{c['known_current_primary_metadata_verified']}/84** tiveram confirmação atual de título/autoria numa rota de metadados ou página oficial. Isto não significa leitura integral. Os DOI candidatos de P15 e P58 devolveram 404 e foram retirados dos campos DOI das exportações, mantendo os artigos e as páginas ACL. Ver [correções bibliográficas](correcoes-bibliograficas.md).
- **84/84** continuam na lista prioritária, incluindo **66/66** P/S.

Uma consulta dirigida executada que devolve zero resultados não demonstra inexistência do artigo. Também não é um hit temático. Não se inseriram títulos desejados na query principal para fabricar cobertura. As [84 queries de controlo](known-lookup-queries.json) e as respostas estão guardadas.

## Exclusões aplicadas como propostas

A ordem é E1 período, E2 idioma comprovado, E3 tipo de publicação, E4 tarefa fora do recorte, E5 ausência de método/benchmark empírico elegível e E6 insuficiência após leitura integral. Nesta etapa houve **E1={c['assistant_exclusion_reasons'].get('E1',0)}, E3={c['assistant_exclusion_reasons'].get('E3',0)} e E4={c['assistant_exclusion_reasons'].get('E4',0)}**. Não se atribuíram E2 por inferência a partir do idioma dos dados, nem E6 por falta de resumo/texto.

A triagem combina regras reproduzíveis de título/resumo com verificações do assistente sobre prioridades e casos de fronteira. Foram encontrados falsos negativos das regras e corrigidos, incluindo reconciliação de alergias, timelines multimodais/terapêuticas e avaliação de sínteses. Ver [auditoria](auditoria-fronteiras.csv), `audit_level`, `audit_correction`, scripts e snapshots de calibração. **Não houve dupla triagem humana independente nem validação completa das exclusões pelo estudante.** Os rótulos são propostas, não exclusões humanas definitivas.

## Cobertura e limitações de acesso

OpenAlex foi tentado: a pesquisa ampla indicou **18 370** resultados e descarregou **200** registos na primeira página, mas a paginação devolveu **HTTP 401**. A tentativa incompleta não foi adotada como uma quarta pesquisa completa e os seus 200 resultados parciais não foram misturados seletivamente com o corpus principal. Ficam preservados como piloto separado em `raw/openalex-0.gz`, `requests.jsonl` e `errors.jsonl`. O total da tentativa é divulgado, mas não significa 18 370 registos exportados ou triados. A indisponibilidade de paginação motivou a alteração da lista de fontes executáveis; não foi feito um corte por relevância para baixar o total.

Scopus, IEEE Xplore e ACM Digital Library **não tiveram pesquisas de base de dados executadas nesta ronda**. Páginas ACL/PMLR e metadados Crossref serviram para confirmação bibliográfica, não foram contabilizados como pesquisas temáticas exaustivas. Não foi executado citation chasing exaustivo. A indexação, sintaxe, campos e datas diferem entre fontes, e isso limita a equivalência das estratégias e a cobertura.

## Estado PRISMA

PRISMA orienta o **reporte do processo**; não é uma escala de qualidade dos artigos. A avaliação técnica está no formulário próprio. Este fluxo descreve identificação, deduplicação e triagem assistida. A recuperação integral, elegibilidade por texto completo e número final de estudos permanecem **não determinados**, em vez de receberem números inventados ou zero.

As 66 leituras pessoais comunicadas pelo estudante em 17/10 continuam registadas como informação anterior, sem inventar versão, secções ou datas efetivas de leitura. A presente execução recuperou metadados e verificou resumos, não declara leitura integral de 150 artigos. As notas antigas não foram apagadas nem reescritas.

## Reprodução e integridade

As queries exatas estão em [PubMed](pubmed-query.txt), [Europe PMC](europepmc-query.txt), [arXiv](arxiv-query.txt) e [protocolo congelado](protocol.json). `requests.jsonl` regista URLs, UTC, dimensão e SHA-256 de respostas descomprimidas. `raw/` conserva as páginas completas de resultados e XML. `source-entries.json`, `records.json`, `dedup-crosswalk.csv` e `screened-final.json` permitem seguir cada entrada até à decisão proposta.

Verificação local sem rede:

```sh
python3 validate.py
```

Os scripts de aquisição destinam-se a documentar/reproduzir a execução; uma nova pesquisa deve ter nova data/pasta. O repositório conserva as rondas de 17 e 20/10 como histórico. `freeze.py` documenta a construção inicial do protocolo; não o reexecutar para sobrescrever este snapshot. As estratégias são um desenvolvimento de pesquisa documentado, sem pré-registo. As alterações e limitações desta execução estão descritas em `metodos-pesquisa.md`.

Referências metodológicas: [PRISMA 2020](https://www.prisma-statement.org/prisma-2020), [fluxos PRISMA](https://www.prisma-statement.org/prisma-2020-flow-diagram) e [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z).
'''
(p/'README.md').write_text(readme)
methods=f'''# Métodos da pesquisa bibliográfica

Data: 31/10/2026. Revisão técnica delimitada sobre consulta de histórias clínicas longitudinais e apoio à segurança de medicação, alinhada com a formalização aceite. Não é uma meta-análise de eficácia terapêutica nem uma certificação clínica do PoC.

## Perguntas

1. Que métodos consultam/sintetizam registos de um doente usando narrativa, dados estruturados ou ambos?
2. Como representam o tempo, estado atual, suspensão/reinício, contradições e evidência disponível em T?
3. Como avaliam correção, fundamentação, omissões, incerteza e preocupações de medicação/alergias?
4. Que limites de dados, língua e avaliação condicionam a transferência para um protótipo com dados sintéticos e notas PT-PT?

## Alteração documentada do recorte

Foi adotada a estrutura temática FOCUSED_E desenvolvida em 20/10/2026 e prolongado o limite até 31/10/2026. Foram acrescentadas pesquisas complementares Europe PMC e arXiv. OpenAlex constava do plano inicial congelado, mas a paginação falhou com HTTP 401 e a tentativa incompleta passou a piloto não adotado. As estratégias e respostas originais não foram alteradas retroativamente. O histórico de 17/10 e as variantes de 20/10 continuam separados. Não houve pré-registo nem revisão PRESS independente.

O objetivo de cerca de 150 referências foi tratado como capacidade da primeira fila humana. Não foi usado como critério de elegibilidade, nem se parou a paginação das três fontes completas ao chegar a esse número. A seleção das 66 novas prioridades foi feita pelo assistente após verificar os seus resumos, cobrindo QA/recuperação, SQL/SPARQL/FHIR/grafos, cronologia, estado da medicação, reconciliação e avaliação. Os 84 candidatos antigos foram preservados por instrução do estudante; isso favorece referências conhecidas na fila prioritária, mas não lhes atribui elegibilidade automática. Os outros {c['retained_outside_priority']} candidatos retidos permanecem visíveis.

## Fontes, campos e limites

| Fonte/interface | Campos | Datas | Recuperados |
| --- | --- | --- | ---: |
| PubMed ESearch + EFetch | Título/resumo e alternativa EHR MeSH | Data de publicação, 01/01/2018–31/10/2026 | 225 |
| Europe PMC REST, resultType=core | TITLE_ABS | FIRST_PDATE, mesmo intervalo | 1 389 |
| arXiv Atom API | ti OR abs | Primeira submissão, mesmo intervalo | 159 |

A data da primeira publicação no Europe PMC não é a mesma coisa que a data de publicação indexada PubMed ou a primeira submissão arXiv. Diferenças de campo, stemming, wildcard, vocabulário e cobertura podem gerar conjuntos diferentes. Não se assume que a tradução é semanticamente idêntica. Não se usou filtro de acesso aberto, número de citações, resultados favoráveis, população portuguesa ou dados exclusivamente sintéticos na literatura.

As estratégias combinam métodos de linguagem/recuperação/consulta, contexto de registos clínicos e tarefas relacionadas com QA, consulta estruturada, síntese temporal/longitudinal, reconciliação ou segurança de medicação. O ramo PubMed/Europe PMC de reconciliação com NLP/regras/ontologias dispensa LLM. A tradução arXiv é mais compacta e pode perder comparadores sem LLM. As buscas dirigidas por referências conhecidas compensam apenas os itens previamente identificados, não demonstram sensibilidade global.

### PubMed — estratégia exata

```text
{q['sources']['PubMed']['query']}
```

### Europe PMC — estratégia exata

```text
{q['sources']['EuropePMC']['query']}
```

### arXiv — estratégia exata

```text
{q['sources']['arXiv']['query']}
```

As estratégias OpenAlex tentadas, as 84 queries dirigidas e URLs/páginas exatas constam do protocolo e do log de pedidos. Resultados dirigidos não foram somados como novas descobertas; enriquecem a identidade dos 84 candidatos da rota suplementar.

## Deduplicação e versões

Normalizaram-se DOI (minúsculas, sem prefixo URL), PMID e ID arXiv. Removeram-se entradas do mesmo relatório por igualdade desses identificadores, ou título normalizado exato e ano compatível quando não havia DOI diferentes a impedir a correspondência. Foram preservadas fontes/IDs originais num crosswalk. Títulos semelhantes não foram unidos por fuzzy matching. O DOI de artigo publicado fornecido por metadados arXiv foi tratado como relação entre versões; o relatório arXiv mantém o seu ID próprio.

Da união de 1 857 entradas resultaram 1 711 relatórios após remover 146 entradas sobrepostas. Relações de versão e títulos iguais com DOI diferentes foram sinalizadas separadamente. Uma família de versões não equivale automaticamente a um estudo e artigos distintos sobre o mesmo benchmark não são duplicados apenas por partilharem dados. É necessário escolher a versão de síntese e identificar coortes/experimentos sobrepostos após leitura integral.

## Triagem e decisões

Executou-se triagem automatizada de títulos/resumos com regras explícitas e verificações adicionais do assistente: as 66 novas prioridades tiveram o resumo inspecionado; as referências existentes mantêm as notas e verificações anteriores; casos de fronteira e uma amostra reprodutível das propostas de exclusão foram auditados. Foram corrigidos falsos negativos da classificação lexical e tornou-se conservadora a regra de método ausente: informação insuficiente implica incerteza, não uma falsa exclusão E5. Os snapshots de calibração e alterações constam do pacote. Esta auditoria não estima recall nem substitui uma validação independente.

Foram produzidas {c['assistant_exclusion_proposals']} propostas de exclusão, 28 referências de enquadramento e {c['retained_for_eligibility']} candidatos retidos, incluindo casos incertos. As colunas do estudante estão vazias. Não houve dois revisores humanos, resolução de divergências humana nem exclusão E6 por leitura integral. Todas as propostas de exclusão são reversíveis pelo estudante usando o ID estável.

## Texto que se pode usar agora

> Em 31 de outubro de 2026 foram executadas pesquisas estruturadas no PubMed, Europe PMC e arXiv, complementadas por um registo de 84 referências previamente identificadas. As três pesquisas completas recuperaram 1 773 entradas. Após conciliação com o registo suplementar e remoção de 146 entradas duplicadas, 1 711 relatórios foram sujeitos a triagem assistida de título e resumo. As estratégias completas, respostas, decisões propostas e relações de versões foram arquivadas. Foi preparada uma fila prioritária de 150 referências para avaliação pelo estudante. A recuperação integral, elegibilidade final e síntese permanecem por concluir.

Este parágrafo descreve o estado atual. Não substituir “triagem assistida” por “revisão por dois investigadores” nem chamar aos 150 “estudos incluídos”. Se se optar por limitar a revisão à fila prioritária, declarar a limitação e o procedimento de priorização. Para uma revisão sistemática completa, resolver os candidatos retidos fora da fila e validar as exclusões antes de fechar o fluxo.

## Limitações e atualização

As três interfaces sobrepõem-se e não cobrem exaustivamente as bases de informática. Scopus/IEEE/ACM não foram executadas. Não houve pesquisa exaustiva de citações. Existem preprints, relatórios potencialmente relacionados, metadados ausentes/variáveis e risco de falhas da triagem automática. A fila obrigatoriamente preserva referências oportunistas anteriores. Os estudos de língua portuguesa podem usar PT-BR e não validam automaticamente um protótipo PT-PT. Literatura com dados reais desidentificados é elegível como comparação, mas não altera a exigência de dados sintéticos no protótipo.

Se a revisão continuar até dezembro, fazer atualização numa nova pasta e documentar os deltas; não alterar a data desta execução. A investigação de RDF/OWL/SPARQL e comparações narrativa/estruturado/combinado permanece no âmbito da tese. A interface do PoC e a exportação FHIR não constituem evidência de desempenho de um agente clínico.

Referências: [PRISMA 2020](https://www.prisma-statement.org/prisma-2020), [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z), [PubMed Help](https://pubmed.ncbi.nlm.nih.gov/help/), [Europe PMC REST](https://europepmc.org/RestfulWebService), [arXiv API](https://info.arxiv.org/help/api/user-manual.html), [OpenAlex search fields](https://help.openalex.org/api/searching/).
'''
(p/'metodos-pesquisa.md').write_text(methods)
criteria='''# Critérios e avaliação por artigo

## Inclusão no núcleo técnico

| Código | Regra |
| --- | --- |
| C1 | Consulta/QA, recuperação, síntese ou raciocínio temporal sobre registos de doentes; reconciliação de medicação/alergias ou segurança delimitada com evidência individual. Não é necessário que todas as componentes coexistam no mesmo artigo. |
| C2 | Método computacional ou benchmark com avaliação empírica da tarefa. Comparadores de regras/NLP/ontologias são aceites sem LLM. |
| C3 | Relatório integral permite identificar tarefa, dados, método e avaliação. |
| C4 | Artigo de revista/conferência/workshop ou preprint substantivo identificável. Assinalar preprints e procurar versão publicada. |
| C5 | Publicação de 01/01/2018 até 31/10/2026, com diferenças de campos de data documentadas por fonte. Fundamentos anteriores podem ficar no enquadramento. |
| C6 | Relatório integral em inglês ou português. Língua dos dados e língua do artigo são variáveis diferentes. |

Literatura médica QA baseada apenas em guidelines/literatura, exames de medicina, geração de moléculas, previsão de risco isolada, extração de entidades isolada e criação de notas apenas a partir de diálogo não entram automaticamente em C1. Geração/validação de dados sintéticos, terminologias, modelos de recuperação gerais e métricas podem permanecer como enquadramento. A ausência de acesso aberto não é um critério de exclusão.

## Exclusão por ordem

| Código | Motivo | Evidência necessária |
| --- | --- | --- |
| E1 | Fora do período | Ano/data de publicação claramente identificados. |
| E2 | Língua fora de inglês/português | Confirmar língua do relatório. Não inferir a partir da língua do corpus. |
| E3 | Tipo de publicação fora do núcleo | Revisão, editorial, comentário, protocolo sem resultados ou material sem relatório substantivo. Um artigo com revisão e benchmark empírico exige avaliação individual. |
| E4 | Não realiza tarefa C1 elegível | Título/resumo ou texto integral estabelecem outra tarefa. Se houver ambiguidade, manter como incerto. |
| E5 | Sem método/benchmark empírico C2 | Confirmar ausência de avaliação elegível. Não confundir falta de uma palavra-chave com falta de método. |
| E6 | Método/avaliação insuficientes após avaliação integral | Registar o que falta e a secção inspecionada. Não usar para texto não recuperado. |

Duplicados são removidos antes da triagem, sem E1–E6. Texto integral não recuperado tem estado próprio. Registar **um motivo principal** de exclusão segundo a ordem, podendo explicar motivos secundários nas notas. As referências antigas preservadas podem ser contexto e estar fora do núcleo; preservação não implica inclusão.

## Preencher a folha

1. Abrir a fonte e confirmar título, autores, ano, versão e relação com outros IDs.
2. Ler o resumo e, nos candidatos, obter o relatório integral. Atualizar o estado de texto integral.
3. Escolher `Incluir`, `Excluir`, `Contexto` ou `Incerto` na decisão do estudante. `Incluir` é decisão de elegibilidade após verificar C1–C6, não significa que a síntese ou avaliação de qualidade esteja terminada.
4. Se excluir, indicar E1–E6 e uma justificação específica. Se não obtiver o texto, usar `Não recuperado` no estado e não inventar E6.
5. Preencher o formulário de extração/qualidade para os candidatos centrais. Registar data/revisor no próprio formulário.

As notas de leitura anteriores mantêm a informação comunicada pelo estudante para 66 referências; verificar a versão antes de reutilizar resultados. As células em branco significam por confirmar, não zero, não aplicável ou leitura não feita.

## Avaliação técnica (sem pontuação PRISMA)

Extrair tarefa e pergunta clínica, origem do corpus, real/sintético, língua/país, modalidade narrativa/estruturada, unidade de análise, tamanho e splits, acesso temporal aos dados, risco de fuga temporal e contaminação, modelo/ferramentas/ontologia, baselines e ablações, referência de verdade, correção e métricas, citações/proveniência, omissões/alucinações/abstenção, métricas de alertas e falsos positivos, participação de clínicos e acordo, custos/latência, código/dados e limitações de transferência.

Usar `Adequado`, `Problema`, `Não descrito` ou `Não aplicável` com evidência de secção/página. Não transformar ausência de descrição em desempenho negativo. Não aplicar uma escala de risco de viés de ensaios clínicos a benchmarks NLP sem justificar a adaptação. Não somar uma pontuação arbitrária de qualidade para ordenar a inclusão.

Mapear cada candidato às comparações da tese: H1 narrativa vs estruturado vs combinado; H2 consciência temporal/estado em T; H3 representação semântica e consultas; H4 seleção de ferramentas/agência quando relevante. Resultados num benchmark público ou em dados reais de outro país não validam automaticamente casos sintéticos PT-PT.
'''
(p/'criterios-e-avaliacao.md').write_text(criteria)
cols=['record_id','alias_repo','title','reviewer','assessment_date','report_version','fulltext_url','fulltext_status','C1_task','C2_empirical_method','C3_report_sufficient','C4_publication_type','C5_date','C6_language','decision','exclusion_reason','task_and_question','data_source','real_or_synthetic','data_language_country','modalities','unit_and_sample_size','split_and_leakage','temporal_availability','method_tools_ontology','baselines_ablations','reference_standard','metrics_results','attribution_provenance','omission_hallucination_abstention','medication_alert_metrics','clinician_evaluation','reproducibility','cost_latency','limitations','thesis_H1_H2_H3_H4','evidence_pages_sections','appraisal_notes']
with (p/'avaliacao-qualidade-150.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.DictWriter(f,fieldnames=cols);w.writeheader()
 for r in rows:w.writerow({'record_id':r['record_id'],'alias_repo':', '.join(r['aliases']),'title':r['title'],'fulltext_url':r['url']})
flow=f'''flowchart TB
  DB["Complete database/repository searches: 1,773<br/>PubMed 225 · Europe PMC 1,389 · arXiv 159"]
  OLD["Previously identified repository candidates: 84<br/>Includes all 66 P/S references"]
  RAW["Identified source entries: 1,857"]
  DUP["Duplicate source entries removed: 146"]
  SCREEN["Distinct reports screened with assistant support: 1,711"]
  EX["Proposed core exclusions: {c['assistant_exclusion_proposals']:,}<br/>E1: 6 · E3: 197 · E4: 1,158"]
  BG["Existing background references preserved: 28"]
  RET["Retained for eligibility confirmation: {c['retained_for_eligibility']}"]
  HUMAN["Human full-text eligibility: not yet performed<br/>Final included studies: undetermined"]
  WORK["Priority human worklist: 150<br/>84 existing + 66 new<br/>117 retained + 28 background + 5 older references"]
  OTHER["Other retained reports: {c['retained_outside_priority']}<br/>Not excluded for capacity"]
  DB --> RAW
  OLD --> RAW
  RAW --> SCREEN
  RAW --> DUP
  SCREEN --> EX
  SCREEN --> BG
  SCREEN --> RET
  RET --> HUMAN
  RET -. prioritisation .-> WORK
  RET -.-> OTHER
  BG -. preserved .-> WORK
  EX -. 5 known older references preserved .-> WORK
'''
(p/'fluxo-prisma.mmd').write_text(flow)
print('Docs and assessment form written')
