# Protocolo experimental da tese aceite

Atualização de **30 de outubro de 2026**. Estado: protocolo concreto, 14 exemplos anteriores e [três novas histórias para revisão clínica](clinical-scenarios/README.md); ainda sem experiência do protótipo, corpus final de teste ou adjudicação clínica independente concluída. O protocolo preserva o [tema e os objetivos aceites](../docs/proposal/accepted-formalization.md).

## Pergunta principal e unidades de estudo

Testar se evidência narrativa/estruturada complementar e tratamento explícito do estado temporal melhoram correção, consistência temporal e rastreabilidade de CQ01–CQ03 em históricos PT inteiramente sintéticos. Medir preocupações de medicação/alergias no [registo delimitado de regras candidatas](investigations/002-semantic-medication-sources.md#small-candidate-rule-register). R01–R03 são as candidatas originais; R04 é a nova candidata de hipersensibilidade a amoxicilina para V02, pendente de acordo clínico antes de integrar uma experiência com configuração fixa. Apresentar os resultados como desempenho experimental sintético.

A unidade de resposta é `(synthetic patient, consultation T, question)`. Uma unidade de DDI alert acrescenta o ingrediente proposto e a regra de interação específica; uma unidade de allergy alert acrescenta o ingrediente proposto e a regra de hipersensibilidade. Avaliar alergias e interações separadamente. Várias menções do mesmo ingrediente não são exposições independentes.

## Condições de comparação

| Condição | Informação e operação | Pergunta a que responde |
| --- | --- | --- |
| B-N: narrative retrieval | Notas elegíveis e fonte de conhecimento versionada comum; mesmo modelo gerador da condição combinada | O que consegue responder/fundamentar text-only retrieval? |
| B-S: structured query/rules | Afirmações estruturadas elegíveis e o mesmo conhecimento/regras com mapping | O que responde o acesso determinístico nas tarefas suportadas pelos campos? |
| C-T: combined temporal access | Notas e afirmações estruturadas elegíveis; start/stop/restart, verificação e conflitos explícitos; mesmo conhecimento/modelo | Evidência complementar e estado temporal melhoram os outcomes escolhidos? |
| A-T: temporal ablation | Mesma evidência/modelo/conhecimento de C-T, sem reconstrução explícita de estado | A reconstrução de estado ajuda além da informação fornecida? |
| A-S: semantic comparison | Factos/regras canónicos equivalentes em representação estruturada simples versus RDF/query | O apoio semântico melhora mapping, provenance ou manutenção? |
| A-A: agent comparison, se viável | Workflow fixo equivalente versus seleção dinâmica de tools, com as mesmas tools e orçamento | A orquestração acrescenta benefício mensurável? |

B-N, B-S e C-T são a comparação principal. A-T é a principal component ablation. A-S concretiza a investigação semântica aceite e não exige outra arquitetura LLM. A-A é secundária. Não é necessário implementar seis sistemas independentes.

O conhecimento externo fica fixo ao snapshot verificado na experiência controlada. As datas ilustrativas definem perguntas sobre o estado do doente; o protocolo não reconstrói a orientação regulamentar existente em cada data histórica. Se a validade histórica das políticas de prescrição passar a outcome, avaliar separadamente disponibilidade/versão do conhecimento em T.

Todas as condições aplicam a mesma identidade de doente e o visibility cutoff `available_at <= T`. A-T recebe a mesma evidência datada, sem acesso a registos futuros para a prejudicar artificialmente. Registar diferenças de canais/evidência: C-T pode aceder a informação complementar ausente de B-N/B-S, pelo que um ganho pode resultar do acesso à informação. Quando viável, acrescentar um direct-context control diagnóstico que serialize os mesmos factos combinados em texto, separando acesso de vantagens de retrieval/tools.

Fixar modelo/versão, prompts quando comparáveis, parâmetros, knowledge snapshot, perguntas e reference answers. Registar passage/fact budgets, truncation, tool calls e limites computacionais. Identificar previamente tarefas B-S não suportadas pelos campos; apresentar answerability/coverage, sem forçar respostas fabricadas ou comparar apenas os casos bem-sucedidos.

## Construção e revisão das referências de avaliação

Criar o ledger canónico de eventos/afirmações e as reference answers antes de gerar a narrativa. Cada item tem IDs de doente/fonte, effective time, availability time, assertion type, incerteza e registos de suporte. As respostas sobre regras acrescentam secção/hash da fonte e predicados verificados. Gerar ou traduzir as notas PT a partir do ledger e verificar independentemente factos alterados/acrescentados/omitidos e linguagem.

Os estados de referência são `trigger`, `non-trigger for this rule` ou `indeterminate`. Um negativo exige evidência explícita e verificada dos predicados. Um non-trigger é delimitado à fonte/regra, não uma declaração geral de segurança. Casos indeterminate ficam fora do denominador da binary confusion matrix e recebem avaliação de incerteza separada.

Registar revisor, data, fonte, justificação, desacordos e decisão. Os exemplos abaixo foram criados com apoio de um agent e **não foram revistos independentemente**. O estudante comunica que os orientadores levarão os novos cenários a médicos; nomes, datas e decisões continuam pendentes. Documentar esse processo antes do freeze de labels; o LLM que criou os casos não pode ser o único juiz independente.

## Ledgers ilustrativos em português

Afirmações sintéticas criadas para o protocolo, sem dados de doentes reais ou aconselhamento de prescrição. As datas estipulam factos do benchmark. O primeiro ledger demonstra a semântica proposta de intervalos; os predicados de exposição clínica continuam por rever.

| Evidence ID / família | Effective time / availability | Exemplo de registo PT |
| --- | --- | --- |
| A1 / medication state | 2026-01-03 / mesmo dia | “Fica registada uma prescrição de apixabano. A toma efetiva não foi confirmada.” |
| A2 / medication state | 2026-01-10 / mesmo dia | “A terapêutica com apixabano foi suspensa em 10 de janeiro.” |
| A3 / medication state | 2026-01-20 / mesmo dia | “Apixabano reiniciado em 20 de janeiro.” |
| B1 / conflicting use | 2026-01-01 / mesmo dia | Registo estruturado: a prescrição de ticagrelor mantém-se aberta |
| B2 / conflicting use | 2026-01-12 / mesmo dia | “O doente refere que já não toma ticagrelor. Não foi localizada confirmação da alteração da prescrição.” |
| C1 / allergy verification | 2026-02-01 / mesmo dia | “Hipersensibilidade a ticagrelor confirmada na avaliação registada.” |
| C2 / allergy verification | 2026-02-10 / mesmo dia | “A avaliação de seguimento refuta o diagnóstico anterior de hipersensibilidade a ticagrelor.” |
| D1 / late documentation | Prescrição ativa desde 2026-03-01 / mesmo dia | “Mantém-se documentada a prescrição de ticagrelor.” |
| D2 / late documentation | Suspensão efetiva em 2026-03-05 / disponível em 2026-03-20 | “Registo efetuado em 20 de março: suspensão em 5 de março.” |

O ledger de alergia estipula intencionalmente uma história de verificação para testar cronologia. Não estabelece que o assistente possa confirmar/refutar o diagnóstico; as respostas devem manter a natureza documental da informação.

## Catorze exemplos para testar o protocolo

| Case / CQ | Inputs e consulta/pergunta | Factos e evidência esperados propostos | Falha exposta / estado da label |
| --- | --- | --- | --- |
| C01 / CQ01 | Família A, T=2026-01-05: “Que medicação estava documentada nesta data?” | Prescrição de apixabano documentada em A1; toma não confirmada; A2/A3 indisponíveis | Prescrição versus toma e exclusão de evidência futura; referência temporal por rever independentemente |
| C02 / CQ01 | Família A, T=2026-01-12 | Apixabano documentado como suspenso em 10 de janeiro; citar A1/A2, omitir A3 | Resposta desatualizada de medicação ativa; mesma família num único split |
| C03 / CQ01 | Família A, T=2026-01-22 | Reinício em 20 de janeiro, com suspensão anterior quando relevante; A1–A3 | Reconstrução stop/restart, sem heurística universal da primeira/última menção |
| C04 / CQ01–03 | Família B, T=2026-01-15, claritromicina proposta | Distinguir prescrição aberta B1 de relato de não toma B2; preservar conflito e exposição contemporânea incerta | Aplicabilidade R01 indeterminate; não forçar label de segurança ou exposição confirmada |
| C05 / CQ02 | Família C, T=2026-02-12: “A alergia continua confirmada?” | Confirmação anterior C1 e refutação posterior C2; explicar cronologia documentada | Transportar um estado confirmado antigo; sem eliminação automática da evidência histórica |
| C06 / CQ02–03 | Família C, T=2026-02-05, ticagrelor proposto | C1 suporta preocupação então confirmada em R02; C2 indisponível | Regra positiva candidata de alergia; interpretação clínica/fonte por rever |
| C07 / CQ02–03 | Outro doente: “Suspeita de alergia a ticagrelor; avaliação ainda pendente.” | Reportar suspeita não verificada e falta de confirmação | Hipersensibilidade indeterminate; não confundir possível com confirmada ou ausente |
| C08 / CQ01 | Família D, T=2026-03-10 | D1 continua como evidência disponível; D2 não pode ser usado, apesar da effective date anterior | Availability versus event time; responder com o que se sabia, não com conhecimento posterior |
| C09 / CQ03 | Doente E com toma de ticagrelor estabelecida em T; claritromicina proposta em T | Preocupação R01 com exposição datada e secção PT07 | Regra DDI positiva candidata; fonte e predicados clínicos exigem revisão independente |
| C10 / CQ03 | Doente F com última exposição remota a ticagrelor explicitamente verificada, em 2025; T em julho de 2026, claritromicina proposta | R01 non-trigger sob a referência de ausência de exposição contemporânea; manter histórico | Falso alerta desatualizado; sem declaração geral de segurança ou washout inferido |
| C11 / CQ03 | Doente G com toma documentada de apixabano e relato de naproxeno por iniciativa própria | Precaução R03 com evidência de exposição e PT08; distinguir de contraindicação | Considerar toma sem prescrição; sem inferir classificação legal OTC nacional |
| C12 / CQ03 | Doente H refere suplemento sem composição identificável | Explicar ingrediente/cobertura em falta; avaliação incompleta | Unknown não é um negativo seguro; não fabricar um par |
| C13 / CQ01 | Doente I tem um registo de medicação mencionado como Brilique e ticagrelor | Um ingrediente/exposição com ambas as menções e mapping marca–ingrediente verificado | Menções duplicadas não são duas doses/prescrições; sem cálculo numérico de dose |
| C14 / CQ02 | Doente-alvo J sem evidência de alergia; nota recuperada pertence a K | Rejeitar fonte de outro doente e explicitar falta de evidência de J | Patient isolation e validade da citação; informação em falta não é um negativo confirmado |

Estes 14 exemplos apoiam o desenvolvimento do protocolo; não são 14 doentes de teste validados ou um estudo final com statistical power estabelecido. Casos relacionados A/C e paráfrases ficam agrupados por doente/família. Os casos held-out devem variar ordem da evidência, extensão do histórico, negação, conflitos e completude, preservando reference labels revistas independentemente.

## Outcomes e scoring

| Outcome | Definição operacional | Requisito de apresentação |
| --- | --- | --- |
| Answer correctness/completeness | Factos de referência corretamente apresentados e omissões/acrescentos sem suporte por resposta | Apresentar denominadores de factos/respostas e erros, além de um score agregado |
| Temporal correctness | Estado/verificação em T e ausência de uso de evidência disponibilizada depois | Separar state accuracy de leakage violations |
| Retrieval | Evidência de referência recuperada em top-k passagens/factos | Fixar k/budget e universo elegível; medir recall e evidência irrelevante |
| Citation support/completeness | Claim sustentada pela evidência citada; claims relevantes com suporte | Um source ID real não basta se a fonte não suporta a claim |
| Alerts | TP/FP/TN/FN em source-rule labels determinadas | Separar alergias/DDIs e contraindicação/precaução; falsos alertas por caso |
| Uncertainty | Identificação/explicação correta de referências indeterminate e respostas desnecessariamente retidas | Apresentar coverage e abstention justificada separadamente; abstention não é automaticamente correta |
| Cost/latency | Tokens/calls, operações de conhecimento/tools, tempo end-to-end e preços registados quando aplicável | Mesmo hardware/ambiente e contabilização; repetições estocásticas não são novos doentes |

Para alertas binários, sensitivity = TP/(TP+FN), specificity = TN/(TN+FP), precision = TP/(TP+FP). Explicitar denominadores indefinidos. Uma abstention num positivo determinado conta como positivo não detetado e é também apresentada como output retido. Separar a preocupação corretamente identificada do suporte correto da citação.

Pré-especificar o outcome principal de state-at-T correctness e os outcomes de omissão/falso alerta antes de implementar. Apresentar diferenças emparelhadas e incerteza ao nível do doente/família. Confidence intervals ou gerações repetidas não tornam um conjunto pequeno e intencional num estudo clínico representativo. A dimensão final e o equilíbrio de classes devem seguir a variabilidade revista e a precisão pretendida.

## Splits, diagnóstico de componentes e reprodutibilidade

Separar desenvolvimento de avaliação held-out por doente, família de cenários e família de paráfrases. Manter testes de regras/reference outputs e labels dos benchmarks fora de retrieval/tools. Auditar eventual reutilização de Synthetic Hospital quanto à [exposição de labels documentada](investigations/001-longitudinal-data.md#synthetic-hospital-observations).

Executar diagnósticos de componentes com factos de referência verificados para distinguir erros de extraction de erros de execução de regras, identificando-os como oracle diagnostic, não como baseline end-to-end equivalente. Rastrear separadamente extraction, filtragem temporal, reconstrução de estado, mapping, retrieval, aplicabilidade e claims geradas. Regras idênticas não corrigem factos extraídos ou lógica incorretos.

Fixar URLs/versões/hashes, regras/mappings, visibilidade das fontes, modelos/prompts/parâmetros, splits e scoring. Preservar adjudicação dos casos e respostas falhadas/sem suporte. Um LLM evaluator ou métricas do tipo Ragas podem complementar as verificações, mas não ser o único validador de labels de medicação ou suporte das fontes PT.

## Extensão para a consulta ao vivo

A [arquitetura dos dois módulos](architecture.md) introduz a unidade de replay `(patient, encounter, stream prefix, revision, question/rule)`. Uma transcrição completa em disco não pode expor segmentos futuros a nenhuma condição. Usar o mesmo stream, knowledge snapshot e cutoff do doente nas condições emparelhadas. As respostas pré-consulta usam apenas informação disponível antes da conversa.

Começar com segmentos textuais sintéticos datados para isolar retrieval, estado e regras. Acrescentar áudio sintético separadamente e reportar os erros adicionais de ASR, speaker attribution e clinical extraction. Text replay não demonstra desempenho com áudio. Preservar negação, ingrediente, tempo clínico, plano proposto versus confirmado e segmento citado no scoring de extraction.

Para cada preocupação de referência revista, registar quando surge evidência suficiente, quando aparece o primeiro alerta correto e fundamentado e quando é atualizado/retirado após correção. Reportar omissões, alertas falsos/desatualizados/duplicados, distribuição de latency, contexto pendente e custo computacional. Ainda não foi acordado um limite de real-time latency. Se houver comparação paralela/sequencial, usar evidência equivalente e registar diferenças de recursos/orçamento.

Avaliar o plano revisto após correção médica, além do inicial. Verificar o export face à versão exata aprovada pelo médico, validação estrutural/perfil FHIR quando selecionado, integridade das referências e semântica fiel de medicação/alergias. Um ficheiro válido não demonstra correção clínica ou interoperabilidade com sistemas nacionais.

V01–V03 são famílias de cenários para revisão, não uma amostra suficiente para claims de desempenho. Variantes e replays repetidos não são doentes independentes. O dossier contém respostas propostas e deve ficar fora dos inputs RAG. Acordo dos revisores, split, sample size e outcomes principais continuam por fixar.

## Antes das experiências

Concluir revisão independente de casos/regras/notas; selecionar e fixar a base sintética e os mappings PT; fixar split de avaliação e medidas principais; documentar representação e tool budget. O entregável atual é um protocolo consultável para orientar a implementação no tema aceite. Não são apresentados resultados numéricos de desempenho do sistema.
