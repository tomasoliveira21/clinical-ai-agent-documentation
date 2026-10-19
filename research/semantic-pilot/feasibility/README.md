# Piloto RDF/SPARQL — artefactos reproduzíveis

Pequeno teste de representação e consulta temporal de **9 factos sintéticos criados para 4 doentes fictícios**. Os factos não provêm de Synthea, NHS Silver ou Synthetic Hospital. Não foi utilizado um LLM, raciocinador OWL ou motor de regras clínicas.

## Origem e limites

Estes ficheiros foram reconstruídos em **20 de outubro de 2026** a partir da tabela, consulta e resultados preservados na [especificação do piloto de 13 de outubro](../../design-considerations.md#executed-rdf-and-sparql-feasibility-pilot-on-13-october). A execução original usou ficheiros temporários que não foram adicionados ao repositório. Estes são novos artefactos reproduzíveis dessa especificação, não uma recuperação dos ficheiros originais nem prova de identidade byte a byte com eles. O hash do JSON histórico não é apresentado como hash deste novo formato.

## Visualização

![Vista resumida do grafo RDF](graph.png)

A figura é gerada a partir de `pilot.ttl`. Mostra os nove nós de factos, os quatro doentes e as nove fontes. Os campos literais aparecem dentro dos nós para facilitar a leitura; não é um desenho separado de cada um dos 87 triplos. As datas visíveis são datas dos cenários fictícios. O [SVG](graph.svg) permite ampliação sem perda de qualidade.

## Ficheiros

| Ficheiro | Conteúdo |
| --- | --- |
| [facts.json](facts.json) | Nove factos de entrada, com estado documentado, datas e fonte |
| [cases.json](cases.json) | Seis consultas com doente, data de corte, IDs e estados esperados |
| [pilot.ttl](pilot.ttl) | Grafo RDF serializado em Turtle |
| [as_of_medication.sparql](as_of_medication.sparql) | Consulta temporal parametrizada pelo script |
| [build_pilot.py](build_pilot.py) | Construção do grafo, comparação Python/SPARQL e verificações |
| [results.json](results.json) | Resultados das duas representações, verificações e hash do Turtle |
| [render_graph.py](render_graph.py) | Produção do SVG e, com `rsvg-convert`, do PNG |
| [requirements.txt](requirements.txt) | Versões das dependências Python |

## Reproduzir

Na raiz do repositório:

```sh
cd research/semantic-pilot/feasibility
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python build_pilot.py
.venv/bin/python render_graph.py
```

O último comando gera o SVG; se `rsvg-convert` estiver instalado, também atualiza o PNG. Os dois scripts utilizam os caminhos da sua própria pasta. O script de construção termina com erro se alguma comparação ou expectativa falhar. O PNG e SVG já estão incluídos para consulta sem instalar dependências.

## O que é representado

Cada afirmação tem nove triplos: tipo `MedicationAssertion`, identificador, doente, ingrediente, estado, data efetiva, data de disponibilidade, fonte e tipo de afirmação `documented-use-state`. Acrescem quatro declarações de doentes e duas declarações de classes OWL: **9 × 9 + 4 + 2 = 87**.

Os identificadores `urn:thesis:feasibility:*` são locais. Os nomes dos ingredientes são literais, não códigos SNOMED/RxNorm verificados. Cada `source-*` é uma fonte fictícia própria do exemplo; não é um documento clínico externo. Os estados descrevem o registo, sem comprovar toma efetiva. Todas as datas representam 00:00 UTC, por convenção deste piloto.

Python e SPARQL recebem os mesmos factos e aplicam os mesmos filtros: doente correto, `availableAt <= cutoff` e `effectiveAt <= cutoff`. O resultado inclui a fonte. Um resolvedor Python partilhado seleciona o estado com data efetiva mais recente e preserva `conflicting` quando existem estados contraditórios nessa data. Essa resolução não é uma inferência OWL.

## Verificações executadas

| Doente / data de corte | Factos devolvidos em ambas as representações | Estado documentado |
| --- | --- | --- |
| SYN-E / 01-07-2026 | E1 | active |
| SYN-E / 21-07-2026 | E1, E3 | stopped |
| SYN-E / 02-08-2026 | E1, E3, E4 | active |
| SYN-B / 15-02-2026 | B1, B2 | stopped |
| SYN-B / 22-02-2026 | B1, B2, B3 | active |
| SYN-C / 03-02-2026 | C1, C2 | conflicting |

**Resultado: 6/6 consultas coincidentes**, incluindo os factos completos e a proveniência. Os IDs e estados são também verificados contra expectativas explícitas em `cases.json`, não apenas comparados entre implementações. A gravação e releitura do Turtle preservam todos os triplos. E3 fica excluído antes de estar disponível; E4 fica excluído antes da data efetiva; E5 pertence a outro doente e não entra nas consultas SYN-E; C1/C2 permanecem visíveis como conflito.

Este teste demonstra viabilidade para estes exemplos, sem estabelecer vantagem clínica, superioridade de RDF, benefício de OWL, desempenho de um LLM ou eficácia dos alertas de medicação.

## Próximos passos

- Aplicar a representação a dados preparados a partir do dataset que vier a ser escolhido.
- Alargar o modelo a alergias e fontes mais completas, com respostas de referência verificadas.
- Escolher uma inferência concreta para avaliar com OWL.
- Comparar as abordagens nos mesmos casos e depois medir o efeito nas respostas do agente.
