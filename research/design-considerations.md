# Modelo de informação e comparação semântica

## Modelo da aplicação

Na [arquitetura adotada](architecture.md), o histórico e as observações da consulta são representados em JSON. Cada evento liga o utente, o episódio, os tempos, o interveniente quando disponível e o identificador da fonte ou revisão. O estado calculado também pode ser representado em RDF para consulta e exportação. [Código do grafo](../poc/consultation-replay/history_graph.py)

- **Tempo.** `effective_at` indica o momento atribuído ao evento. `available_at` indica quando ficou consultável. O recorte por data usa ambos. Uma data mencionada na fala, como «desde 2024», pode ficar guardada em `reported_since` com a precisão indicada, enquanto a ordem dos relatos usa o momento da consulta.
- **Medicação.** Uma receita, uma toma referida e o fim de um registo têm significados distintos. Um registo encerrado pode produzir `record_ended` e deixar a toma por confirmar.
- **Alergias.** Um relato de alergia e um registo histórico conservam a sua origem. Se o utente negar uma alergia documentada, a aplicação pode apresentar `conflict` com as fontes em desacordo. Uma correção do próprio interveniente substitui o seu relato anterior e preserva as fontes independentes.
- **Terminologia.** Uma tabela delimitada normaliza equivalências de nomes de medicação e alergénios e inclui códigos ATC quando definidos. Um subconjunto de conceitos SNOMED CT apoia o registo de achados clínicos. O texto original é preservado nas fontes.
- **Registo revisto.** A versão aprovada gera FHIR R4 em JSON. A nota e os novos eventos de medicação e alergias ficam no SQLite e passam a estar disponíveis para o mesmo utente. A exportação RDF apresenta o estado e as fontes sob a forma de grafo consultável.

O [plano de avaliação](evaluation.md) separa a reconstrução temporal, a recuperação de notas e a avaliação de OWL. O [guia técnico](../poc/consultation-replay/README.md#rdf-sparql-e-owl) explica em que perguntas a inferência altera a consulta.

## Especificação exploratória de outubro de 2026

O material seguinte preserva a modelação inicial baseada na [formalização submetida](../docs/proposal/accepted-formalization.md) e a experiência de viabilidade RDF/SPARQL. As regras farmacológicas e os alertas descritos nos exemplos são trabalho futuro.

### Decisão de modelação

Separar afirmações sobre o doente, conhecimento externo e respostas de referência. Guardar os mesmos factos canónicos nas representações estruturada simples e RDF candidata. Investigar se a representação/query semântica melhora mapping, provenance, inspeção ou manutenção, sem dar factos adicionais ou reference labels a essa condição.

### Terminologia indicada — seguimento de 07/11/2026

Segundo comunicação do Tomás, Christophe indicou **SNOMED CT** através do portal CTC/SPMS para a normalização clínica. A [nota de integração](terminology/snomed-ct.md) distingue conceitos e descrições, contexto de afirmação, texto final e exportação FHIR. O modelo deverá preservar expressão original, conceito verificado, edição/versão, negação/certeza, tempo e evidência, com revisão do mapping. A definição do subconjunto e das descrições PT está pendente; a indicação não significa que códigos tenham sido integrados no piloto.

### Modelo mínimo de informação

| Entity | Campos/relações necessários | Justificação |
| --- | --- | --- |
| SyntheticPatient | ID estável; fonte/versão sintética; família de cenários e split | Evitar evidência de outro doente e leakage entre famílias relacionadas |
| Encounter | ID, doente, effective date/time e fonte | Ligar registos longitudinais sem usar a posição da nota como tempo |
| SourceRecord | ID, doente/episódio, localização do documento/linha, authored/recorded/available time, versão | Reconstruir a evidência consultável em T |
| MedicationAssertion | Ingrediente/produto, tipo prescrição/toma/administração/dispensa, estado, effective interval, fonte | Prescrição e toma efetiva têm significados diferentes |
| AllergyAssertion | Substância, reação, classificação alergia/intolerância, verification state, effective time, fonte | Preservar informação confirmada, suspeita, refutada e desconhecida |
| KnowledgeRule | ID, predicados tipados, secção/versão/hash da fonte, categoria e estado de revisão | Uma regra executável exige provenance além de um termo de ontologia |
| AnswerClaim | Facto/preocupação pedido, IDs de evidência, tempo, incerteza e ligação à regra quando necessário | Avaliar suporte ao nível de cada claim |
| ReferenceAnswer | Factos verificados, incerteza admissível e IDs de evidência/regras | Apenas avaliação; nunca exposta ao retrieval ou às tools do doente |
| ConsultationSegment | Doente/episódio, speaker, localização do texto/áudio, capture/availability time, sequência e revision | Evitar future-dialogue leakage e distinguir propostas médicas de relatos do doente |
| ClinicalUpdate | Afirmação extraída, segmento de origem, tempo clínico, negação/incerteza, revision e evento substituído | Conciliar os ramos concorrentes e retirar alertas sem suporte após correção |
| ReviewedEpisode | Versão aprovada da nota/dados, revisor, momento de decisão e ligações às fontes/updates | Exportar apenas a versão revista selecionada, preservando provenance |

Usar IDs locais até verificar os mappings terminológicos exatos. Não inventar códigos SNOMED, RxNorm ou CNP para preencher o modelo. Preservar o nome original e o estado do mapping.

### Semântica temporal e incerteza

`effective_from/effective_to` descrevem a validade clínica/da afirmação; `recorded_at`, a documentação; `available_at`, a evidência consultável no workflow simulado. Para a consulta T, aplicar primeiro `available_at <= T` e depois interpretar effective time. Todas as condições experimentais, incluindo temporal ablations, respeitam o mesmo visibility cutoff.

Nos casos criados com horas explícitas, usar intervalos start-inclusive/end-exclusive como convenção declarada do benchmark. Eventos apenas com data ou incertos mantêm a precisão original; não inventar horas exatas. Um início futuro planeado e conhecido até T distingue-se de tratamento ativo. Uma correção registada posteriormente não está disponível numa resposta as-of-T, mesmo com effective date anterior.

Preservar afirmações contraditórias com a sua evidência. Distinguir `unknown`, `conflicting`, `not applicable` e um negativo documentado. “Sem alergias medicamentosas conhecidas” é uma afirmação explícita com data/fonte; uma tabela de alergias vazia não representa a mesma afirmação. A refutação exige um evento de verificação/retração.

A exposição relevante para uma regra pode depender da última administração e de efeitos residuais. Uma stop date na base de dados não estabelece, por si, um washout farmacológico. Esse predicado exige revisão clínica ou permanece indeterminado; o controlo negativo ilustrativo estipula explicitamente uma última exposição remota.

### Comparação conceptual das representações

Usar um ledger partilhado: doente SYN-E; E1 documenta exposição a ticagrelor desde 1 de janeiro e fica disponível nesse dia; E2 é claritromicina proposta na consulta de julho; R01 liga os predicados à fonte PT da Investigação 002. Um registo hipotético de suspensão E3 é excluído se ainda não estiver disponível na consulta. São factos criados para o benchmark, não um processo real.

| Operação | Representação estruturada simples | Representação semântica candidata | Equivalência esperada |
| --- | --- | --- | --- |
| Factos e identidade | Linhas de doente/fonte/afirmação/regra com foreign keys explícitas | Entidades RDF e relações tipadas correspondentes | Mesmos factos de doente, ingrediente, tempo e fonte |
| Evidência disponível | Filtrar disponibilidade da fonte e depois effective interval | Filtros SPARQL sobre os mesmos valores | E3 excluído em ambas |
| Estado da medicação | Resolver explícito de alterações, preservando conflitos | Resolver equivalente sobre os factos consultados; OWL não fornece um algoritmo de estado temporal | Mesmo estado/incerteza e IDs de evidência |
| Regra clínica | Função de predicados revista usando R01 | Mesmos predicados revistos sobre os factos do grafo | Mesma preocupação condicionada à fonte, sem inferir a partir de arestas ausentes |
| Inspeção de provenance | Join entre claim, afirmação, fonte e regra | Seguir as relações claim/afirmação/fonte/regra | Mesmo suporte consultável |
| Consistência terminológica | Mapping table e restrições de tipos explícitos e verificados | Relações de mapping equivalentes, com ontology typing opcional | Sem relações mais amplas de alergia/interação não verificadas |

RDF é a representação em grafo, OWL fornece semântica de ontologias e SPARQL consulta RDF. São responsabilidades distintas. Ontology typing pode representar categorias e relações; cronologia, visibilidade, completeness checks e predicados clínicos exigem desenho explícito. A validação closed-world é um mecanismo separado, não uma garantia clínica de OWL.

O teste de queries abaixo complementa este desenho conceptual, sem demonstrar vantagem clínica ou de manutenção. Comparar depois queries/casos revistos e registar divergências, facilidade de inspeção, esforço de manutenção e desempenho. Adotar componentes de grafo para um requisito demonstrado ou trade-off justificado no objetivo semântico aceite.

<a id="executed-rdf-and-sparql-feasibility-pilot-on-13-october"></a>

### Piloto de viabilidade RDF/SPARQL executado em 13 de outubro

Foram executadas as mesmas nove afirmações sintéticas criadas para o piloto como registos Python simples e como 87 triplos RDF, com RDFLib 7.2.1 e pyparsing 3.3.3 numa pasta temporária isolada de packages. Na execução original não foram acrescentados ao repositório dependências, scripts, ficheiros RDF ou corpus de doentes. O grafo inclui declarações de classes OWL, mas **não foi testado um OWL reasoner ou execução de regras clínicas**.

**Reconstrução reproduzível:** em 20 de outubro de 2026, os factos, query e resultados documentados foram materializados como [artefactos versionados](../poc/rdf-sparql/README.md): Turtle, inputs, comparação executável, seis casos verificados e visualização. São uma reconstrução da especificação preservada, não os ficheiros temporários originais recuperados. As seis verificações de equivalência voltaram a passar.

Todas as datas abaixo correspondem a 00:00 UTC. Cada afirmação tem uma ligação própria `urn:thesis:feasibility:source-<ID>` e assertion type `documented-use-state`. Os identificadores são locais e ilustrativos, não códigos clínicos validados.

| Assertion | Patient | Ingredient | Documented state | Effective date | Available date |
| --- | --- | --- | --- | --- | --- |
| E1 | SYN-E | ticagrelor | active | 2026-01-01 | 2026-01-01 |
| E3 | SYN-E | ticagrelor | stopped | 2026-06-20 | 2026-07-20 |
| E4 | SYN-E | ticagrelor | active | 2026-08-01 | 2026-07-15 |
| E5 | SYN-K | ticagrelor | stopped | 2026-06-01 | 2026-06-01 |
| B1 | SYN-B | apixabano | active | 2026-02-01 | 2026-02-01 |
| B2 | SYN-B | apixabano | stopped | 2026-02-10 | 2026-02-10 |
| B3 | SYN-B | apixabano | active | 2026-02-20 | 2026-02-20 |
| C1 | SYN-C | ticagrelor | active | 2026-02-01 | 2026-02-01 |
| C2 | SYN-C | ticagrelor | stopped | 2026-02-01 | 2026-02-02 |

A query SPARQL usou valores vinculados de patient/cutoff:

```sparql
PREFIX ex: <urn:thesis:feasibility:>
SELECT ?identifier ?ingredient ?state ?effective ?available ?source
WHERE {
  ?event a ex:MedicationAssertion ; ex:identifier ?identifier ;
    ex:patient ?patient ; ex:ingredient ?ingredient ; ex:state ?state ;
    ex:effectiveAt ?effective ; ex:availableAt ?available ; ex:source ?source .
  FILTER (?available <= ?cutoff && ?effective <= ?cutoff)
}
ORDER BY ?effective ?identifier
```

O comparador de registos simples aplica os mesmos predicados de doente/effective time/availability. Os tuplos canonizados incluem identificador, ingrediente, estado, ambos os timestamps e fonte. Um resolver ilustrativo partilhado seleciona o evento com effective time mais recente por ingrediente e preserva `conflicting` se existirem afirmações contraditórias nesse instante. Não pretende resolver todos os conflitos clínicos ou inferir exposição efetiva.

| Patient / cutoff | IDs devolvidos em ambas as representações | Estado documentado partilhado |
| --- | --- | --- |
| SYN-E / 2026-07-01 | E1 | active; E3 ainda indisponível, E4 planeado ainda sem efeito |
| SYN-E / 2026-07-21 | E1, E3 | stopped; E4 conhecido mas ainda sem efeito |
| SYN-E / 2026-08-02 | E1, E3, E4 | restarted/active |
| SYN-B / 2026-02-15 | B1, B2 | stopped |
| SYN-B / 2026-02-22 | B1, B2, B3 | restarted/active |
| SYN-C / 2026-02-03 | C1, C2 | conflicting; nenhuma afirmação eliminada silenciosamente |

Os seis outputs coincidiram após canonização, incluindo provenance. E5 nunca entrou nos resultados SYN-E. SHA-256 do snapshot JSON canónico histórico: `570e13121ef5f9ad8153e504c395d320e107cc61a774959eb61d555f386f0e27`. A tabela, os predicados, a query e a descrição do resolver preservam a especificação reproduzível; os outputs temporários são ficheiros de apoio à investigação.

**Interpretação:** RDF/SPARQL representa as queries temporais tipadas e com fonte testadas sem alterar os factos devolvidos por um structured lookup simples. É um resultado técnico limitado de viabilidade. Não estabelece maior correção clínica, benefício de OWL reasoning, vantagem de velocidade ou melhores respostas de um LLM. Essas conclusões exigem comparações controladas e casos verificados no protocolo de avaliação.

### Revisões durante a consulta e limite da exportação

Usar uma sequência de revisions por doente/episódio ao combinar os eventos de consulta e histórico. Um retrieval incompleto mantém-se visivelmente pendente. Uma correção ASR ou médica substitui a afirmação anterior, recalcula preocupações dependentes e preserva o rasto, evitando alertas desatualizados acumulados. Feedback é material para revisão, não uma training label automática. A exportação FHIR proposta representa a informação revista; não substitui o ledger canónico ou a comparação RDF.

### Componentes e responsabilidade experimental

O protótipo planeado separa ingestão de evidência sintética, narrative retrieval, acesso estruturado, estado temporal, consulta de terminologia/conhecimento, verificações explícitas e geração de respostas fundamentadas. Um workflow fixo é uma baseline; a seleção de tools por um agent pode ser uma comparação isolada. Manter comparáveis modelo, casos, evidência, tools e limites computacionais ao atribuir ganhos à orquestração.

As fontes clínicas e a viabilidade atual estão na [Investigação 002](investigations/002-semantic-medication-sources.md); as observações dos datasets, na [Investigação 001](investigations/001-longitudinal-data.md); as hipóteses, na [Investigação 004](investigations/004-approved-scope-and-comparative-synthesis.md). O protótipo não deve prescrever ou alterar tratamentos automaticamente. A interface deve mostrar a evidência relevante e a incerteza para revisão médica.
