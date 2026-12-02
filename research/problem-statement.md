# Problema e âmbito da dissertação

**Título de trabalho:** An Evidence-Grounded Clinical Agent for Real-Time Medication and Allergy Tracking

A informação sobre medicação e alergias está distribuída por notas, prescrições e relatos de diferentes consultas. Durante uma nova consulta, o utente pode referir uma suspensão, corrigir uma afirmação anterior ou discordar do que consta do histórico. O médico precisa de ver o que estava documentado naquela data, as fontes que sustentam cada estado e o que ainda precisa de confirmar.

**Pergunta de investigação.** Até que ponto combinar conversa, histórico e informação temporal permite reconstruir o estado documentado da medicação e das alergias e identificar as fontes que o sustentam?

A dissertação incide no **módulo 2**, que acompanha uma consulta enquanto decorre. A [reunião de 3 de novembro](../docs/meetings/2026-11-03-status.md) deu prioridade a esse módulo. A [reunião de 18 de novembro](../docs/meetings/2026-11-18-status.md) circunscreveu a exploração de RDF/SPARQL e OWL a perguntas concretas e colocou as regras farmacológicas em trabalho futuro. A [formalização submetida](../docs/proposal/accepted-formalization.md) conserva o título e os objetivos originais. A redação final do título e dos objetivos cabe ao trabalho de dissertação com os orientadores.

## Perguntas clínicas de referência

| Pergunta | Resposta útil para revisão |
| --- | --- |
| **CQ01.** Que medicação estava documentada nesta data e que alterações foram referidas? | Identificar o medicamento, o estado, a data e as fontes. Distinguir uma prescrição, uma toma referida e o fim de um registo. |
| **CQ02.** O que estava documentado sobre as alergias nesta data? | Identificar a substância, o estado e as fontes. Manter visíveis as dúvidas e contradições entre relatos e registos. |

Em ambas as perguntas interessa saber que informação estava disponível até ao instante em análise, que falas ou notas sustentam a resposta e o que mudou após correção. A pergunta **CQ03** dos materiais de outubro referia-se a alertas para medicamentos propostos e faz parte do trabalho exploratório sobre regras farmacológicas.

## Objetivos do trabalho

1. Sistematizar a literatura sobre extração durante a consulta, recuperação de histórico, estado temporal e fundamentação em fontes.
2. Definir as perguntas clínicas e o modelo de informação, incluindo datas, estado de medicação e alergias, incerteza, contradições e referências de origem.
3. Explorar RDF/SPARQL e avaliar separadamente que consultas sobre registos e fontes beneficiam da inferência OWL.
4. Desenvolver a solução descrita na [arquitetura implementada](architecture.md), com voz ou texto, recuperação híbrida, reconstrução de estado, revisão médica e registo exportável.
5. Avaliar o percurso através de [casos sintéticos com referências verificadas](evaluation.md), comparações com baselines e análise dos erros, das fontes e da latência.

## Limites e trabalho futuro

A avaliação usa apenas utentes e consultas fictícios, com notas e diálogo em português de Portugal. Os resultados dizem respeito às condições sintéticas testadas. A aplicação apresenta o estado documentado, as fontes e as dúvidas para revisão pelo médico. As decisões clínicas permanecem com o médico.

As regras farmacológicas para alertas de interação, a sugestão de medicamentos e a verificação de disponibilidade no SNS ficam para trabalho futuro. Os estudos e cenários iniciais sobre esses temas continuam disponíveis como referências exploratórias.
