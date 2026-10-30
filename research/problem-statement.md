# Definição do problema no âmbito da tese aceite

Atualização de **30 de outubro de 2026**, tendo por base a [formalização aceite](../docs/proposal/accepted-formalization.md). O estudante exige a preservação do tema aceite. A proposta inicial mantém-se como referência histórica em [docs/proposal](../docs/proposal/README.md).

## Tema aceite e contributo a investigar

**An Evidence-Grounded Clinical Agent for Longitudinal Record Review and Medication Safety Using Synthetic Data** investiga o apoio ao médico através de evidência clínica complementar. Uma pergunta sobre medicação pode exigir notas narrativas, prescrições estruturadas ou relatos de toma, datas, verificação de alergias e conhecimento externo sobre medicamentos. O sistema deve mostrar a evidência que suporta as respostas e preocupações delimitadas, identificando informação em falta ou contraditória.

O desenvolvimento e a avaliação usam históricos de doentes inteiramente sintéticos, incluindo notas narrativas em português. Estudos com registos reais continuam elegíveis para a literatura; os seus dados de doentes não passam a inputs do protótipo. A interpretação e a decisão clínica pertencem ao médico. O desempenho experimental refere-se ao contexto sintético testado.

## Workflow após a reunião

O estudante comunica o acordo dos orientadores em dois módulos: **resumo/Q&A pré-consulta opcional** e **apoio durante a consulta ao vivo como módulo principal**. Neste último, a extração da consulta e o retrieval do histórico decorrem em paralelo, seguidos de interpretação temporal, verificações delimitadas de medicação/alergias, apresentação progressiva, revisão médica e exportação HL7. A [arquitetura](architecture.md) especifica a proposta; o [registo da reunião](../docs/meetings/2026-10-30-status.md) distingue decisões comunicadas de escolhas técnicas propostas.

A direção Synthea/NHS/PT foi aceite, ficando a preparação de casos para revisão médica como condição seguinte. [V01–V03](clinical-scenarios/README.md) são três histórias novas para revisão, ainda sem corpus validado. O input ao vivo acrescenta avaliação de streaming, extraction e latency, mantendo a pergunta de investigação sobre medicação/alergias. Diagnóstico autónomo, probabilidades de doença e online reinforcement learning ficam fora do primeiro protótipo.

## Pergunta operacional de investigação

Em históricos longitudinais inteiramente sintéticos com notas em português, combinar narrative retrieval, evidência estruturada de medicação/alergias e tratamento explícito do estado temporal melhora a correção, a consistência temporal e o suporte das respostas e alertas delimitados apresentados ao médico, face a baselines narrativas e estruturadas/regras adequadas à tarefa?

Esta pergunta concretiza o problema aceite. A segurança da medicação mantém-se como tarefa avaliada. Um pequeno conjunto de regras clínicas, com fontes explícitas, delimita a primeira experiência. A [síntese comparativa](investigations/004-approved-scope-and-comparative-synthesis.md) documenta a evidência e as hipóteses, incluindo resultados contrários e sistemas próximos.

## Perguntas clínicas e respostas úteis

| ID | Pergunta do médico | Evidência necessária | Resposta esperada |
| --- | --- | --- | --- |
| CQ01 | Que medicação estava documentada na data T e o que tinha sido suspenso ou reiniciado? | Prescrições datadas, relatos de toma e eventos de alteração de estado conhecidos até T | Ingrediente/produto, estado documentado, datas relevantes, IDs de evidência e incerteza; distinguir prescrição de toma relatada |
| CQ02 | Onde foi registada uma alergia a medicamento e estava confirmada, refutada ou incerta até T? | Afirmações de alergia, verificações/retrações e notas disponíveis até T | Substância, reação quando documentada, cronologia de verificação e fontes; ausência de documentação mantém-se desconhecida |
| CQ03 | Que preocupações documentadas de alergia ou interação exigem revisão para este medicamento proposto? | Medicamento proposto, estado datado do doente, mappings de produtos/ingredientes e regra com fonte versionada | Preocupação delimitada ou avaliação incompleta, com evidência do doente e secção da fonte; distinguir contraindicação, precaução e cobertura desconhecida |

Os principais outcomes são correção, consistência temporal e rastreabilidade nestas perguntas. Poupança de tempo médico, usabilidade e outcomes clínicos exigem avaliação própria; não são inferidos da precisão das respostas sintéticas.

## Contexto português e cobertura delimitada

Consultar a [investigação de fontes PT](investigations/002-semantic-medication-sources.md) para requisitos de reconciliação, registo de alergias, terminologia e evidência específica de produto. Começar com revisão de medicação simulada em adultos e um pequeno conjunto de situações documentadas de interação/alergia. Usar DCI e evidência verificada de produtos PT/UE; marcas e códigos dos EUA exigem mapping explícito.

Português de Portugal é o objetivo de localização, conforme o contexto pedido pelo estudante. A terminologia e as notas devem ser verificadas antes do freeze experimental. A formalização exige português, sem estipular uma variante específica.

## Perguntas de investigação e hipóteses

1. Que perguntas exigem notas e factos estruturados complementares e quando basta um structured lookup?
2. O tratamento explícito de start/stop/restart e do estado de verificação de alergia melhora respostas e reduz alertas desatualizados?
3. RDF/OWL/SPARQL ou apoio de terminologia/tools melhoram mapping, provenance, inspeção ou manutenção face a uma representação mais simples dos mesmos factos e regras?
4. A seleção de tools por um agent melhora as tarefas face a um workflow fixo equivalente com as mesmas tools e orçamento?
5. Que fontes PT e limitações dos dados sintéticos condicionam a cobertura e a verificação das respostas de referência?

As duas primeiras perguntas definem as comparações principais. A investigação semântica continua a ser um objetivo aceite. A orquestração de agents é avaliada quando viável; não se pressupõe que uma arquitetura ou modelo seja ótimo.

## Semântica da informação a fixar antes da implementação

Distinguir event/effective time do momento em que a evidência fica disponível. Para uma consulta simulada em T, excluir os registos disponibilizados depois de T em todas as condições comparadas. Uma pergunta retrospetiva que use intencionalmente evidência posterior é outra tarefa e deve ser identificada como tal.

Prescrição, dispensa, administração e toma relatada são afirmações diferentes. Não resolver conflitos preferindo sempre tabelas ou a nota mais recente. Uma afirmação de alergia, intolerância, registo ausente e alergia explicitamente refutada têm significados diferentes. O [modelo de informação](design-considerations.md) e o [protocolo de casos](evaluation.md) definem as convenções propostas.

“Hybrid” pode significar lexical/vector retrieval, acesso narrativo/estruturado ou regras farmacológicas. A hipótese principal é a complementaridade narrativa/estruturada com estado temporal; lexical/vector retrieval é uma escolha de implementação separada.

## Entregáveis e validação pendente

O trabalho aceite inclui protótipo de investigação, interface de demonstração, casos sintéticos verificados, configuração das fontes, scripts de avaliação, error analysis e artigo científico. Documentação concluída antes da implementação não demonstra resultados medidos.

Continuam por decidir a cobertura clínica final, a revisão independente de notas/regras, as fontes/versões e a comparação semântica concreta. Estas decisões concretizam os objetivos aceites sem reabrir o título da tese. Um número-alvo de papers, uma marca de modelo ou uma arquitetura preferida não demonstram, por si, um contributo científico.
