# Provas de conceito — PoCs

Esta pasta reúne os pilotos, testes experimentais e provas de conceito da tese. **Todas as novas PoCs devem ser criadas em `poc/<nome-descritivo>/`, fora de `research/`.**

## PoCs existentes

| PoC | Objetivo | Estado |
| --- | --- | --- |
| [RDF/SPARQL](rdf-sparql/README.md) | Comparar consultas temporais aos mesmos factos em registos Python e RDF/SPARQL, incluindo provenance | 9 factos sintéticos, 4 doentes fictícios, 87 triplos e 6 verificações; reconstrução reproduzível do piloto documentado |
| [Acompanhamento durante a consulta](consultation-replay/README.md) | Combinar voz ou texto livre com o histórico para acompanhar medicação e alergias, com datas e fontes | Módulo 2 implementado com modelos locais, RAG híbrido, RDF/SPARQL, revisão, SQLite e FHIR. OWL avaliado em separado. Revisão clínica independente pendente |

## Organização de cada PoC

Cada pasta deve conter:

- Um `README.md` com objetivo, hipótese ou pergunta, requisitos, comandos de execução, resultados e limitações.
- Os scripts e testes da PoC, com dependências identificadas e versões fixadas quando necessárias para reprodução.
- Inputs sintéticos ou instruções de aquisição, reference outputs e resultados identificados de forma clara.
- Diagramas e gráficos de acordo com a [convenção do repositório](../README.md#convenção-de-língua).

Manter a documentação em português de Portugal e os termos técnicos em inglês, conforme a [convenção do repositório](../README.md). Identificadores, dados e formatos técnicos mantêm a forma necessária à execução.

## Ligação à investigação

`research/` mantém a literature review, os referenciais, as decisões de desenho e os protocolos de avaliação. Os documentos de investigação devem apontar para a PoC correspondente quando descrevem um teste executado. Os scripts de pesquisa bibliográfica, auditoria e validação PRISMA continuam junto dos respetivos registos de investigação.

Uma PoC demonstra apenas o que foi efetivamente testado. Registar os limites dos resultados e distinguir viabilidade técnica, desempenho do protótipo e validação clínica. Manter inputs e outputs de experiências distintas identificados por versão; não substituir silenciosamente resultados históricos.
