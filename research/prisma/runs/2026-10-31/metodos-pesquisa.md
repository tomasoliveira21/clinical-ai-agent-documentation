# Métodos da pesquisa bibliográfica

Data: 31/10/2026. Revisão técnica delimitada sobre consulta de histórias clínicas longitudinais e apoio à segurança de medicação, alinhada com a formalização aceite. Não é uma meta-análise de eficácia terapêutica nem uma certificação clínica do PoC.

## Perguntas

1. Que métodos consultam/sintetizam registos de um doente usando narrativa, dados estruturados ou ambos?
2. Como representam o tempo, estado atual, suspensão/reinício, contradições e evidência disponível em T?
3. Como avaliam correção, fundamentação, omissões, incerteza e preocupações de medicação/alergias?
4. Que limites de dados, língua e avaliação condicionam a transferência para um protótipo com dados sintéticos e notas PT-PT?

## Alteração documentada do recorte

Foi adotada a estrutura temática FOCUSED_E desenvolvida em 20/10/2026 e prolongado o limite até 31/10/2026. Foram acrescentadas pesquisas complementares Europe PMC e arXiv. OpenAlex constava do plano inicial congelado, mas a paginação falhou com HTTP 401 e a tentativa incompleta passou a piloto não adotado. As estratégias e respostas originais não foram alteradas retroativamente. O histórico de 17/10 e as variantes de 20/10 continuam separados. Não houve pré-registo nem revisão PRESS independente.

O objetivo de cerca de 150 referências foi tratado como capacidade da primeira fila humana. Não foi usado como critério de elegibilidade, nem se parou a paginação das três fontes completas ao chegar a esse número. A seleção das 66 novas prioridades foi feita pelo assistente após verificar os seus resumos, cobrindo QA/recuperação, SQL/SPARQL/FHIR/grafos, cronologia, estado da medicação, reconciliação e avaliação. Os 84 candidatos antigos foram preservados por instrução do estudante; isso favorece referências conhecidas na fila prioritária, mas não lhes atribui elegibilidade automática. Os outros 205 candidatos retidos permanecem visíveis.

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
(("large language model*"[tiab] OR "language model*"[tiab] OR LLM[tiab] OR LLMs[tiab] OR "retrieval augmented generation"[tiab] OR "retrieval-augmented generation"[tiab] OR "question answering"[tiab] OR "text-to-SQL"[tiab] OR "text to SQL"[tiab] OR "information retrieval"[tiab] OR "text summar*"[tiab] OR "clinical summar*"[tiab] OR "tool use"[tiab] OR "tool-use"[tiab] OR "code generation"[tiab]) AND ("Electronic Health Records"[Mesh] OR "electronic health record*"[tiab] OR "electronic medical record*"[tiab] OR EHR[tiab] OR EHRs[tiab] OR EMR[tiab] OR EMRs[tiab] OR "clinical record*"[tiab] OR "clinical note*"[tiab] OR "patient record*"[tiab] OR "patient histor*"[tiab] OR "clinical document*"[tiab] OR "discharge summar*"[tiab]) AND (("question answering"[tiab] OR "text-to-SQL"[tiab] OR "text to SQL"[tiab] OR "natural language quer*"[tiab]) OR ("medication reconciliation"[tiab] OR "drug reconciliation"[tiab]) OR ((temporal[tiab] AND reasoning[tiab]) OR (longitudinal[tiab] AND summar*[tiab]) OR (timeline*[tiab] AND summar*[tiab])) OR ("medication safety"[tiab] OR "drug interaction*"[tiab] OR "allergy verification"[tiab]) OR ((tabular[tiab] AND reasoning[tiab]) OR "medication error*"[tiab] OR handoff[tiab] OR reconcil*[tiab] OR (longitudinal[tiab] AND ("knowledge graph*"[tiab] OR "patient journey*"[tiab])) OR (agent*[tiab] AND (medication*[tiab] OR prescrib*[tiab] OR allerg*[tiab])))) OR (("Electronic Health Records"[Mesh] OR "electronic health record*"[tiab] OR "electronic medical record*"[tiab] OR EHR[tiab] OR EHRs[tiab] OR EMR[tiab] OR EMRs[tiab] OR "clinical record*"[tiab] OR "clinical note*"[tiab] OR "patient record*"[tiab] OR "patient histor*"[tiab] OR "clinical document*"[tiab] OR "discharge summar*"[tiab]) AND ("natural language processing"[tiab] OR "rule based"[tiab] OR ontolog*[tiab]) AND reconcil*[tiab] AND (allerg*[tiab] OR medication*[tiab]))) AND ("2018/01/01"[Date - Publication] : "2026/10/31"[Date - Publication])
```

### Europe PMC — estratégia exata

```text
((TITLE_ABS:"large language model*" OR TITLE_ABS:"language model*" OR TITLE_ABS:LLM OR TITLE_ABS:LLMs OR TITLE_ABS:"retrieval augmented generation" OR TITLE_ABS:"retrieval-augmented generation" OR TITLE_ABS:"question answering" OR TITLE_ABS:"text-to-SQL" OR TITLE_ABS:"text to SQL" OR TITLE_ABS:"information retrieval" OR TITLE_ABS:"text summar*" OR TITLE_ABS:"clinical summar*" OR TITLE_ABS:"tool use" OR TITLE_ABS:"tool-use" OR TITLE_ABS:"code generation") AND (TITLE_ABS:"electronic health records" OR TITLE_ABS:"electronic health record*" OR TITLE_ABS:"electronic medical record*" OR TITLE_ABS:EHR OR TITLE_ABS:EHRs OR TITLE_ABS:EMR OR TITLE_ABS:EMRs OR TITLE_ABS:"clinical record*" OR TITLE_ABS:"clinical note*" OR TITLE_ABS:"patient record*" OR TITLE_ABS:"patient histor*" OR TITLE_ABS:"clinical document*" OR TITLE_ABS:"discharge summar*") AND ((TITLE_ABS:"question answering" OR TITLE_ABS:"text-to-SQL" OR TITLE_ABS:"text to SQL" OR TITLE_ABS:"natural language quer*") OR (TITLE_ABS:"medication reconciliation" OR TITLE_ABS:"drug reconciliation") OR ((TITLE_ABS:temporal AND TITLE_ABS:reasoning) OR (TITLE_ABS:longitudinal AND TITLE_ABS:summar*) OR (TITLE_ABS:timeline* AND TITLE_ABS:summar*)) OR (TITLE_ABS:"medication safety" OR TITLE_ABS:"drug interaction*" OR TITLE_ABS:"allergy verification") OR ((TITLE_ABS:tabular AND TITLE_ABS:reasoning) OR TITLE_ABS:"medication error*" OR TITLE_ABS:handoff OR TITLE_ABS:reconcil* OR (TITLE_ABS:longitudinal AND (TITLE_ABS:"knowledge graph*" OR TITLE_ABS:"patient journey*")) OR (TITLE_ABS:agent* AND (TITLE_ABS:medication* OR TITLE_ABS:prescrib* OR TITLE_ABS:allerg*)))) OR ((TITLE_ABS:"electronic health records" OR TITLE_ABS:"electronic health record*" OR TITLE_ABS:"electronic medical record*" OR TITLE_ABS:EHR OR TITLE_ABS:EHRs OR TITLE_ABS:EMR OR TITLE_ABS:EMRs OR TITLE_ABS:"clinical record*" OR TITLE_ABS:"clinical note*" OR TITLE_ABS:"patient record*" OR TITLE_ABS:"patient histor*" OR TITLE_ABS:"clinical document*" OR TITLE_ABS:"discharge summar*") AND (TITLE_ABS:"natural language processing" OR TITLE_ABS:"rule based" OR TITLE_ABS:ontolog*) AND TITLE_ABS:reconcil* AND (TITLE_ABS:allerg* OR TITLE_ABS:medication*))) AND FIRST_PDATE:[2018-01-01 TO 2026-10-31]
```

### arXiv — estratégia exata

```text
((ti:"electronic health record" OR abs:"electronic health record") OR (ti:"electronic medical record" OR abs:"electronic medical record") OR (ti:EHR OR abs:EHR) OR (ti:"clinical notes" OR abs:"clinical notes") OR (ti:"patient records" OR abs:"patient records") OR (ti:"discharge summaries" OR abs:"discharge summaries")) AND ((ti:"language model" OR abs:"language model") OR (ti:"question answering" OR abs:"question answering") OR (ti:"text-to-SQL" OR abs:"text-to-SQL") OR (ti:"retrieval augmented" OR abs:"retrieval augmented") OR (ti:"natural language processing" OR abs:"natural language processing")) AND ((ti:"question answering" OR abs:"question answering") OR (ti:"medication reconciliation" OR abs:"medication reconciliation") OR (ti:"allergy reconciliation" OR abs:"allergy reconciliation") OR (ti:"temporal reasoning" OR abs:"temporal reasoning") OR (ti:"longitudinal summarization" OR abs:"longitudinal summarization") OR (ti:"medication safety" OR abs:"medication safety") OR (ti:"drug interactions" OR abs:"drug interactions") OR (ti:"tabular reasoning" OR abs:"tabular reasoning") OR (ti:"medication errors" OR abs:"medication errors") OR (ti:handoff OR abs:handoff) OR (ti:"patient journeys" OR abs:"patient journeys")) AND submittedDate:[201801010000 TO 202610312359]
```

As estratégias OpenAlex tentadas, as 84 queries dirigidas e URLs/páginas exatas constam do protocolo e do log de pedidos. Resultados dirigidos não foram somados como novas descobertas; enriquecem a identidade dos 84 candidatos da rota suplementar.

## Deduplicação e versões

Normalizaram-se DOI (minúsculas, sem prefixo URL), PMID e ID arXiv. Removeram-se entradas do mesmo relatório por igualdade desses identificadores, ou título normalizado exato e ano compatível quando não havia DOI diferentes a impedir a correspondência. Foram preservadas fontes/IDs originais num crosswalk. Títulos semelhantes não foram unidos por fuzzy matching. O DOI de artigo publicado fornecido por metadados arXiv foi tratado como relação entre versões; o relatório arXiv mantém o seu ID próprio.

Da união de 1 857 entradas resultaram 1 711 relatórios após remover 146 entradas sobrepostas. Relações de versão e títulos iguais com DOI diferentes foram sinalizadas separadamente. Uma família de versões não equivale automaticamente a um estudo e artigos distintos sobre o mesmo benchmark não são duplicados apenas por partilharem dados. É necessário escolher a versão de síntese e identificar coortes/experimentos sobrepostos após leitura integral.

## Triagem e decisões

Executou-se triagem automatizada de títulos/resumos com regras explícitas e verificações adicionais do assistente: as 66 novas prioridades tiveram o resumo inspecionado; as referências existentes mantêm as notas e verificações anteriores; casos de fronteira e uma amostra reprodutível das propostas de exclusão foram auditados. Foram corrigidos falsos negativos da classificação lexical e tornou-se conservadora a regra de método ausente: informação insuficiente implica incerteza, não uma falsa exclusão E5. Os snapshots de calibração e alterações constam do pacote. Esta auditoria não estima recall nem substitui uma validação independente.

Foram produzidas 1361 propostas de exclusão, 28 referências de enquadramento e 322 candidatos retidos, incluindo casos incertos. As colunas do estudante estão vazias. Não houve dois revisores humanos, resolução de divergências humana nem exclusão E6 por leitura integral. Todas as propostas de exclusão são reversíveis pelo estudante usando o ID estável.

## Texto que se pode usar agora

> Em 31 de outubro de 2026 foram executadas pesquisas estruturadas no PubMed, Europe PMC e arXiv, complementadas por um registo de 84 referências previamente identificadas. As três pesquisas completas recuperaram 1 773 entradas. Após conciliação com o registo suplementar e remoção de 146 entradas duplicadas, 1 711 relatórios foram sujeitos a triagem assistida de título e resumo. As estratégias completas, respostas, decisões propostas e relações de versões foram arquivadas. Foi preparada uma fila prioritária de 150 referências para avaliação pelo estudante. A recuperação integral, elegibilidade final e síntese permanecem por concluir.

Este parágrafo descreve o estado atual. Não substituir “triagem assistida” por “revisão por dois investigadores” nem chamar aos 150 “estudos incluídos”. Se se optar por limitar a revisão à fila prioritária, declarar a limitação e o procedimento de priorização. Para uma revisão sistemática completa, resolver os candidatos retidos fora da fila e validar as exclusões antes de fechar o fluxo.

## Limitações e atualização

As três interfaces sobrepõem-se e não cobrem exaustivamente as bases de informática. Scopus/IEEE/ACM não foram executadas. Não houve pesquisa exaustiva de citações. Existem preprints, relatórios potencialmente relacionados, metadados ausentes/variáveis e risco de falhas da triagem automática. A fila obrigatoriamente preserva referências oportunistas anteriores. Os estudos de língua portuguesa podem usar PT-BR e não validam automaticamente um protótipo PT-PT. Literatura com dados reais desidentificados é elegível como comparação, mas não altera a exigência de dados sintéticos no protótipo.

Se a revisão continuar até dezembro, fazer atualização numa nova pasta e documentar os deltas; não alterar a data desta execução. A investigação de RDF/OWL/SPARQL e comparações narrativa/estruturado/combinado permanece no âmbito da tese. A interface do PoC e a exportação FHIR não constituem evidência de desempenho de um agente clínico.

Referências: [PRISMA 2020](https://www.prisma-statement.org/prisma-2020), [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z), [PubMed Help](https://pubmed.ncbi.nlm.nih.gov/help/), [Europe PMC REST](https://europepmc.org/RestfulWebService), [arXiv API](https://info.arxiv.org/help/api/user-manual.html), [OpenAlex search fields](https://help.openalex.org/api/searching/).
