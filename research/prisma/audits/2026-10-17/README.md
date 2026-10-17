# Reconciliação da leitura, análise e contagens da revisão

Registo de **17 de outubro de 2026**, posterior à indicação do estudante sobre a leitura das referências existentes. Este documento responde a três perguntas diferentes: quantas referências foram lidas/organizadas, quantas têm verificações específicas no passe atual e que seleção pode ser apresentada como concluída.

## Resposta direta: o número da bibliografia bate certo?

**Sim: 64 referências principais (P01–P64) + 2 suplementares (S01–S02) = 66 referências com ficha.** As duas suplementares estavam numa secção própria, fora da tabela principal. Não faltavam dois papers; a apresentação usava dois formatos. A [bibliografia](../../../literature.md) e o [registo de leitura](../../../papers/reading-register.md) tornam agora essa separação explícita.

A leitura destas 66 referências fica registada segundo a indicação do estudante. Não foram especificadas datas de leitura, secções consultadas, versão lida ou leitura integral de cada artigo; esses campos ficam sem preenchimento presumido. **66 é um número de referências com leitura indicada, não uma contagem de estudos independentes ou de artigos integralmente avaliados com um instrumento uniforme.**

| Conjunto | Quantidade | O que significa |
| --- | ---: | --- |
| Tabela principal da bibliografia | 64 | P01–P64 |
| Referências suplementares da bibliografia | 2 | S01–S02 |
| Fichas individuais no repositório | 66 | Uma por identificador P/S; o template não conta |
| Leitura indicada pelo estudante | 66 | Âmbito por secções/data/versão não especificado |
| Fichas com as seis secções de análise | 66 | Problema, dados/método, avaliação, limitações, implicações e outras referências; presença de secções não certifica todas as afirmações |
| Entradas na tabela de verificações dirigidas | 46 | Outro conjunto, com uma finalidade diferente |
| Dessas 46, referências P/S já existentes | 29 | Interseção com as 66 fichas |
| Dessas 46, comparadores da Investigação 004 | 5 | Sem ficha P/S própria |
| Dessas 46, novos resultados diretos PubMed | 12 | Sem ficha P/S própria |
| Fichas P/S fora da tabela de 46 verificações | 37 | 66 − 29; continuam a existir e a ter notas anteriores |
| União das fichas e verificações adicionais | 83 entradas de candidatos | 66 + 5 + 12; não é número de leituras pessoais nem de estudos independentes |

Logo, **46 = 29 + 5 + 12**. A diferença entre 66 e 46 não significa que faltem 20 análises: as listas não têm o mesmo universo. O cruzamento por identificador está no [CSV completo](paper-reading-and-analysis.csv).

As estrelas na bibliografia assinalam prioridades exploratórias. Não significam leitura concluída, qualidade superior ou inclusão final.

## Como explicar o trabalho na reunião

> Li e organizei uma bibliografia de 66 referências: 64 principais e duas suplementares. Cada referência tem uma ficha com problema, dados e método, avaliação, limitações e implicações para a tese. A profundidade da análise varia entre referências. Estou a distinguir essa bibliografia da seleção formal da revisão, cujo processo de exclusão e ligação entre versões ainda está a ser validado.

Se a pergunta for especificamente sobre o número de **estudos incluídos na revisão final**, esse número ainda não está estabelecido. Não substituir a expressão “66 referências” por “66 estudos independentes incluídos”.

## Avaliação 1 — recuperação, leitura e avaliação crítica

Auditámos **os 787 ficheiros dados como recuperados**: existência no cache local, correspondência dos hashes e identificação da fonte; nos XML, também corpo de artigo e PMID quando presente. Não encontrámos divergências de hash. O [CSV por publicação](recovered-file-audit.csv) conserva a evidência.

Essa auditoria confirma recuperação e integridade, não transforma 787 ficheiros em 787 leituras ou avaliações críticas. O registo de leitura do estudante cobre as 66 referências com ficha, não todo o resultado de pesquisa. As verificações específicas da execução anterior continuam limitadas às secções explicitadas nas suas 46 entradas. Não existe registo de avaliação crítica integral de todos os textos recuperados.

Todas as 66 fichas têm as seis secções previstas, mas isso não prova que cada fonte, suplemento, comparação, resultado numérico ou versão final tenha sido completamente verificado. O [registo por referência](paper-reading-and-analysis.csv) distingue presença da ficha, fonte disponível, profundidade registada e decisão de elegibilidade. Uma restrição de acesso nesta sessão também não prova que o estudante não tenha lido a publicação por outra via.

## Avaliação 2 — as 1 032 propostas são exclusões definitivas?

**Não.** Reexecutámos as regras congeladas contra os 2 509 metadados: as decisões são reproduzíveis, sem divergências. Auditámos a evidência e os riscos de cada uma das **1 032 propostas**, registados no [CSV de auditoria](exclusion-proposal-audit.csv). Reproduzir uma regra não valida a sua interpretação científica.

O diagnóstico assinalou **20 propostas com alertas**: 12 com possível componente empírica apesar do título review/survey, seis com correspondências problemáticas de `scribe` e duas com metadados de retratação. Estes alertas não são uma estimativa da taxa total de erros: não assinalar um caso não confirma a sua elegibilidade ou exclusão.

Fizemos ainda dez verificações dirigidas de casos concretos, no [registo de adjudicação](diagnostic-case-adjudications.csv). Exemplos que impedem validar cegamente a lista:

- **PMID 42856654:** a regra encontrou `scribe` dentro de *patient-described*. O resumo trata reconhecimento diagnóstico a partir de sintomas; não é evidência de ambient scribing. A razão/tarefa precisa de reapreciação.
- **PMID 42752479:** combina revisão sistemática **e avaliação experimental** de modelos em notas clínicas sintéticas. Excluir apenas como publicação não primária não é uma justificação suficiente.
- **PMID 41955894:** combina revisão sistemática **e benchmark experimental** de métricas para notas clínicas. A componente empírica precisa de avaliação própria.
- **PMID 42778944:** um *survey* transversal de profissionais é investigação primária, não uma revisão de literatura. Pode ficar fora do âmbito por tarefa, mas não se deve usar essa palavra como prova de E3.

Estes casos regressam à fila de reapreciação. **Reabrir uma exclusão não confirma inclusão.** O mesmo vale para os 1 477 mantidos/incertos: foram encaminhados para recuperação porque não se justificou excluí-los nesse passe; não foram declarados elegíveis.

As decisões históricas AUTO-TA-3 não foram sobrescritas. Esta auditoria acrescenta os problemas e as ações necessárias; os números anteriores permanecem uma fotografia operacional, não exclusões finais certificadas. Não foi concluída uma adjudicação semântica integral das 1 032 propostas, nem elegibilidade integral dos 787 textos completos.

## Avaliação 3 — versões, relatórios e estudos independentes

Fomos além da comparação de títulos e extraímos as relações explícitas `UpdateIn`/`UpdateOf` dos XML PubMed de todo o conjunto. Há **75 pares internos explícitos**, organizados em **74 famílias de versões**, envolvendo 149 registos. Em todos os pares pelo menos um registo está identificado como preprint.

Dos 49 grupos de títulos iguais, **48 ficam ligados por metadados explícitos**. O restante grupo (PMID 42245796 e 42238406) foi investigado nas duas fontes originais: mesmo título e lista completa de autores, mesmo resumo/desenho experimental, métodos correspondentes e tabela de resultados com impressão digital normalizada igual. Os corpos de texto diferem, pelo que os dois relatórios foram preservados. Os campos de relação Crossref estavam vazios; não lhes atribuímos uma ligação que não fornecem.

Com esta ligação manual, estão identificadas **75 famílias de versões envolvendo 151 registos**. Os [pares](version-links.csv), [membros das famílias](publication-version-families.csv) e [resolução dos 49 grupos](equal-title-group-resolution.csv) são rastreáveis. O agrupamento observado resulta em 2 433 unidades bibliográficas, incluindo os registos ainda sem ligação encontrada. **Esse número não representa 2 433 estudos independentes.** Podem existir outros relatórios relacionados com títulos diferentes, reanálises, subestudos ou partilha de coortes.

Há também uma distinção importante dentro das 66 fichas: **P44, P48 e P49 pertencem à família ArchEHR-QA**, mas abordam o shared task, o dataset e a avaliação automática. São três referências/fichas, não prova de três datasets independentes. Partilhar um dataset também não basta, por si só, para fundir todos os trabalhos num único estudo. A unidade de estudo deve seguir a pergunta e os experimentos efetivamente incluídos.

Foram ainda encontrados **três avisos de retratação** nos metadados do conjunto amplo; estão no [registo de alertas](retraction-alerts.csv). A utilização desses relatórios requer consulta do aviso; a ausência de uma verificação de validade não deve ser presumida como aprovação da fonte.

## Documentação e limites da conclusão

O [resumo legível por máquina](audit-summary.json), os CSV por referência/caso e o [manifesto de entradas](input-manifest.json) permitem verificar de onde vem cada número. O registo pessoal de leitura foi acrescentado depois da indicação do estudante; as datas antigas de consulta de fontes não foram convertidas em datas de leitura pessoal.

Esta auditoria resolve a reconciliação dos números e várias relações de versões, identifica razões de exclusão insuficientes e regista a leitura indicada. Não certifica uma avaliação crítica integral de centenas de publicações nem uma seleção final ainda não adjudicada.

Fontes metodológicas: a [NLM documenta as ligações de atualização](https://www.nlm.nih.gov/pubs/techbull/mj24/mj24_pubmed_related_citations.html); o [PRISMA distingue registos, relatórios e estudos](https://www.bmj.com/content/372/bmj.n71). Uma família de publicações não estabelece automaticamente independência científica.
