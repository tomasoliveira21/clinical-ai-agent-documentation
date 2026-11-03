# Análise PRISMA consolidada

**3 de novembro de 2026 · pesquisa com corte em 31/10/2026.** A auditoria de elegibilidade assistida está concluída: não há casos disponíveis por adjudicar. Os **225 registos sem versão integral recuperada** têm estado próprio. As **192 referências de trabalho permanecem na lista**, incluindo os 84 candidatos anteriores e todas as 66 fichas P/S.

Para consultar uma decisão, filtrar o título ou ID na [folha das 192 referências](outputs/review-2026-11-03/referencias-revisao.xlsx) ou no [resumo das exclusões por artigo](exclusoes-resumo.csv). O registo auditado completo identifica critério, justificação específica, fonte, alcance da consulta e versão. O [registo completo](decisoes-todos-registos.csv) cobre os 1711 registos, incluindo os que não pertencem à lista de 192.

## Resultado e unidades de contagem

| Etapa | Contagem |
| --- | ---: |
| Entradas temáticas: PubMed 225 + Europe PMC 1389 + arXiv 159 | 1773 |
| Referências anteriores verificadas por rota suplementar | 84 |
| Total antes da junção/deduplicação | 1857 |
| Entradas sobrepostas removidas | 146 |
| Registos únicos triados | 1711 |
| Fora do núcleo na triagem: 1005 excluídos + 7 de contexto preservados | 1012 |
| Registos para obtenção/apreciação de relatório ou versão identificada | 699 |
| Sem versão integral recuperada | 225 |
| Com versão primária apreciada por elegibilidade | 474 |
| Fora do núcleo após apreciação: 99 excluídos + 35 de contexto preservados | 134 |
| Registos incluídos no núcleo | **340** |
| Grupos de contribuição após agrupar versões confirmadas | **313** |

![Fluxo PRISMA adaptado](fluxo-prisma.png)

A unidade antes do agrupamento é o **registo bibliográfico com a versão primária identificada consultada**. O número 340 não significa 340 textos editoriais finais lidos integralmente. As relações verificadas de preprint/artigo constam do [mapa de famílias](study-version-family-map.json); partilhar um benchmark ou uma coorte não basta para fundir estudos. Os 313 grupos não representam populações ou experiências estatisticamente independentes e não se agregaram métricas de estudos heterogéneos.

Nos casos P56 e P61, a elegibilidade e a consulta referem-se às versões de autor identificadas; o corpo editorial não foi obtido. O preprint Qeios R0959 permanece não recuperado. As fontes e notas distinguem cada versão; a disponibilidade de um membro da família não altera automaticamente os restantes.

## Pesquisa → junção → critérios

1. **Queries por fonte.** As estratégias completas e os outputs brutos de 31/10 estão arquivados: [PubMed](../../runs/2026-10-31/pubmed-query.txt), [Europe PMC](../../runs/2026-10-31/europepmc-query.txt), [arXiv](../../runs/2026-10-31/arxiv-query.txt) e [pedidos/respostas](../../runs/2026-10-31/requests.jsonl). A paginação foi conferida. Os textos recuperados durante esta auditoria não são novas pesquisas temáticas nem alteram retroativamente o corte.
2. **Junção.** Os 1773 resultados temáticos originam 1653 registos distintos. Das 84 referências anteriores, 26 já estavam nessa união e 58 foram acrescentadas: **1857 − 146 = 1711**. As relações de versões são tratadas depois, separadamente das sobreposições de índices.
3. **Cobertura das referências existentes.** As 84 cláusulas dirigidas foram executadas em sete pedidos OR Europe PMC de 12, mais um pedido arXiv com dez IDs. Os outputs dão correspondência por identificador a 59 candidatos; os restantes 25 têm confirmação bibliográfica nas respostas de fontes oficiais. Isto comprova a inclusão nas estratégias dirigidas, sem afirmar que todas foram hits temáticos. Os dois outputs PMC acompanhantes não foram acrescentados como descobertas. Ver [auditoria de proveniência](search-provenance-audit.md) e [cobertura por referência](../../runs/2026-10-31/cobertura-referencias-existentes.csv).
4. **Critérios sobre os resultados.** Aplicaram-se os [C1–C6/E1–E6 declarados](../../runs/2026-10-31/criterios-e-avaliacao.md) ao conteúdo efetivamente avaliado. Três decisões inicialmente registadas na triagem foram normalizadas para apreciação de original (R0397, R0714 e R1613). Sete referências de enquadramento foram resolvidas por metadados/resumo; não são apresentadas como textos integrais avaliados.

O núcleo inclui consulta/QA e recuperação de registos clínicos, síntese, reconstrução de eventos/estado temporal e reconciliação ou segurança delimitada de medicação/alergias com contexto individual, com método ou benchmark empírico. Não se exige que um artigo contenha todas as componentes da [formalização aceite](../../../../docs/proposal/accepted-formalization.md). Métodos de regras, NLP e ontologias, preprints identificáveis e dados reais desidentificados podem ser literatura elegível; o protótipo continua a usar dados sintéticos e notas PT-PT.

## Motivos de exclusão

**1104 registos fora da lista protegida têm exclusão justificada**, sem remover nenhuma das 192 referências. A ordem dos critérios é E1 período, E2 língua do relatório, E3 tipo sem relatório/resultado elegível, E4 tarefa fora de C1, E5 ausência de avaliação empírica elegível, E6 informação metodológica insuficiente após inspecionar o original.

| Motivo principal | Triagem | Apreciação do original |
| --- | ---: | ---: |
| E1 | 1 | 0 |
| E2 | 4 | 0 |
| E3 | 206 | 3 |
| E4 | 788 | 87 |
| E5 | 6 | 8 |
| E6 | 0 | 1 |

O [resumo das exclusões](exclusoes-resumo.csv) reúne título, critério, justificação e fonte para leitura. O [registo auditado completo](exclusoes-auditadas-fora-da-lista.csv) acrescenta excerto, localização, versão e proveniência de cada caso. As 42 referências de [enquadramento preservado](enquadramento-preservado.csv) estão fora destas contagens de exclusões e mantêm o seu papel na bibliografia. Os [não recuperados](nao-recuperados.csv) têm tentativas/fontes registadas, sem E6 por falta de acesso.

A auditoria corrigiu falsos negativos da triagem anterior. Asclepius/P31, RGAR/P45 e P24/P25 têm componentes avaliadas com registos ou contexto individual. EHR-RAG/P08, RASTeR/P51, ASTRID/P46 e P43 permanecem enquadramento pelas tarefas efetivas. Em MEDIQA-CORR, a componente UW verifica contradições internas da nota; um estudo apenas de MS/MedQA (R1191) fica fora do núcleo. R0529 recebeu E6 porque o corpus e a composição da avaliação concreta do piloto não são identificáveis no relatório consultado, após verificar também os ficheiros públicos ligados. O fundamento e o alcance de cada consulta estão no [índice de evidência](evidence-index.json).

## As 192 e a escrita da tese

A lista mantém **131 referências do núcleo, 42 de contexto e 19 sem versão recuperada**. Continua a ser a lista de trabalho pedida; **192 não foi usado como quota de inclusão PRISMA**. Os estudos elegíveis encontrados fora dela permanecem no [catálogo do núcleo](incluidos-nucleo.csv), sem serem excluídos para atingir um número pretendido.

A seleção sustenta as comparações da tese: narrativa/estrutura/combinado, consciência temporal e estado em T, representação semântica/consultas e ferramentas quando pertinente. Não atribui validade clínica ao PoC nem demonstra por si superioridade de agentes ou grafos. O [capítulo](../../../state-of-art/capitulo-estado-da-arte.md) e a [matriz expositiva](../../../state-of-art/matriz-comparativa.md) continuam identificados como texto de trabalho para a redação crítica.

## Alcance e limites

A auditoria foi assistida por IA, em lotes e com adjudicação do integrador, mediante inspeção dirigida de tarefa, dados, métodos, resultados e suplementos quando necessários. Não houve dupla triagem humana independente nem reprodução experimental. Os campos pessoais da folha e o [registo das leituras comunicadas](../../../papers/reading-register.md) foram preservados; consulta assistida não é leitura pessoal.

A pesquisa usou três fontes executadas. OpenAlex ficou num piloto incompleto (200 entradas, falhas de paginação), sem importação nesta união; Scopus, IEEE Xplore e ACM não tiveram pesquisa de base executada. Cobertura de múltiplas fontes não demonstra exaustividade. Os 225 não recuperados podem introduzir viés de disponibilidade. Preprints, diferenças de versões, referências de verdade, línguas e unidades de análise limitam a transferência entre estudos.

O fluxo segue a estrutura de [reporte PRISMA 2020](https://www.prisma-statement.org/prisma-2020-flow-diagram), adaptada para tornar visível o enquadramento preservado. PRISMA não foi usado como pontuação de qualidade dos artigos. Dados, decisões e verificações estão em [counts.json](counts.json), [validation.json](validation.json) e no [manifesto](manifest.json). Os PDFs/caches de consulta ficam no espaço local indicado nas provas; Os URLs apontam para as fontes; hashes permitem verificar exemplares obtidos, sem garantir o acesso. Ver também os [suportes metodológicos](audit-method/README.md). A execução congelada de 31/10 permanece preservada.
