# Arquitetura proposta — dois módulos de apoio ao médico

Atualização: **30 de outubro de 2026**. Especificação de investigação após a reunião. Em **31/10/2026**, foi acrescentada uma [PoC textual delimitada do módulo 2](../poc/consultation-replay/README.md): eventos Synthea, acréscimos PT separados, tarefas A/B determinísticas concorrentes, regra R01 provisória e correções. Em **07/11/2026**, o mesmo módulo ganhou captação/upload de áudio, Whisper/Qwen locais, confirmação manual de intervenientes, filtro clínico, subconjunto SNOMED e revisão antes de FHIR. A implementação completa dos módulos continua planeada. Ver [decisões e respetiva origem](../docs/meetings/2026-10-30-status.md). Mantém-se a [formalização aceite](../docs/proposal/accepted-formalization.md).

![Arquitetura dos dois módulos](diagrams/two-module-agent.png)

[SVG](diagrams/two-module-agent.svg) · [Mermaid para draw.io](diagrams/two-module-agent.mmd). O diagrama apresenta o fluxo funcional; as caixas não obrigam a usar modelos diferentes nem serviços independentes.

## Módulo 1 — conhecer o doente antes da consulta

Uma janela opcional permite ao médico pedir um resumo do histórico e fazer perguntas. Mostra problemas documentados, episódios relevantes, medicação, alergias e alterações, com datas, fontes e dúvidas. Não precisa de iniciar a escuta da consulta nem é uma etapa obrigatória do módulo 2.

Usa os mesmos serviços de recuperação, interpretação temporal e regras do módulo principal. O resumo é um retrato do que estava disponível naquele momento; não transforma prescrições em prova de toma nem ausência de registo em ausência de alergia.

## Módulo 2 — acompanhar a consulta

| Etapa | Responsabilidade | Saída para a etapa seguinte |
| --- | --- | --- |
| **A · Agente da consulta** | Receber segmentos do diálogo/áudio sintético; transcrever quando necessário; distinguir médico/doente; extrair queixas relevantes, medicamentos, alergias, negações, datas e plano em discussão | Afirmações ligadas ao segmento e ao interveniente; distinguir relato, hipótese e decisão |
| **B · Agente do histórico, em paralelo** | Preparar o contexto do doente e recuperar evidência à medida que surgem tópicos/perguntas; consultar notas e registos estruturados | Passagens e factos com identificadores, datas, origem e lacunas |
| **Combinar e interpretar no tempo** | Juntar A e B por doente, episódio e revisão; reconstruir estados; preservar contradições e informação ainda não confirmada | Estado documentado + informação nova, com o que falta confirmar |
| **Verificar regras** | Aplicar apenas regras delimitadas e revistas; recuperar as secções regulamentares correspondentes; voltar ao histórico se faltar um predicado | Preocupação fundamentada, precaução ou avaliação incompleta |
| **Apresentar ao médico** | Atualizar um painel com resumo em elaboração, perguntas respondidas e alertas relevantes | Informação progressiva com fontes e incertezas, sem exigir o fim da consulta |
| **Revisão do médico** | Corrigir factos, rever alertas e decidir o plano; qualquer novo medicamento/plano desencadeia nova verificação | Versão revista do episódio e decisões registadas |
| **Exportar HL7** | Exportar apenas a versão final selecionada e validada pelo médico | Ficheiro de demonstração, rastreável à versão aprovada |

A e B são **papéis lógicos**. Podem partilhar o mesmo modelo com contextos/ferramentas separados. A primeira implementação pode usar uma orquestração fixa e tarefas concorrentes; a seleção dinâmica de ferramentas é uma comparação secundária, não uma condição para demonstrar a ideia.

## Terminologia e registo final — seguimento de 07/11/2026

Christophe indicou [SNOMED CT, segundo comunicação do Tomás](terminology/snomed-ct.md), para apoiar a normalização dos conceitos extraídos. O fluxo a concretizar é: conversa/notas → afirmações com contexto → conceitos verificados → registo clínico conciso → revisão médica → exportação FHIR. A terminologia não define por si o formato da nota e não substitui o tratamento temporal ou as fontes farmacológicas. A PoC por áudio implementa um subconjunto documental de cinco conceitos com descrições inglesas verificadas e rótulos PT de autoria. Edição RF2 completa, descrições oficiais PT, cobertura geral e validação clínica continuam pendentes.

## Onde entra o RAG híbrido

- **Notas clínicas:** recuperação de passagens para perguntas e resumo, no módulo 1 e no agente B.
- **Eventos estruturados:** consultas sobre medicação, alergias, episódios e datas. SQL/Python e RDF/SPARQL são alternativas a comparar sobre os mesmos factos.
- **Conhecimento externo:** recuperar secções de RCM e documentos PT versionados para fundamentar as regras; não pesquisar livremente a Web durante a demonstração para decidir um alerta.
- **Resposta:** combinar a evidência recuperada com o estado temporal e as verificações; cada afirmação clínica deve ser rastreável à fonte.

Esta combinação mantém o RAG da formalização. Uma combinação lexical/vetorial pode ser testada na recuperação textual, mas ainda não há motores, embeddings ou modelos escolhidos. RDF não substitui a recuperação narrativa; OWL não fornece automaticamente cronologia ou conhecimento farmacológico. O [piloto RDF/SPARQL](../poc/rdf-sparql/README.md) continua a ser apenas um teste de equivalência de consultas.

## Coordenação durante a consulta

O agente B pode preparar o histórico antes da primeira afirmação, e reagir depois aos tópicos extraídos por A. Não se assume que ambos terminam ao mesmo tempo: cada atualização reavalia o contexto disponível. Se a consulta do histórico ainda estiver pendente, o painel indica isso e não apresenta uma avaliação como completa.

Cada atualização deve transportar `patient_id`, `encounter_id`, `event_id`, `revision`, interveniente, trecho de origem, instante de captura/disponibilidade e tempo clínico referido. Primeiro restringir ao doente e à evidência disponível no instante simulado; depois interpretar o tempo clínico. Em replay, um segmento futuro não está disponível só por o ficheiro completo já existir.

Correções de transcrição ou do médico substituem a revisão anterior, mantendo o rasto. Recalcular os alertas afetados, retirar os que perderam suporte e evitar mostrar o mesmo alerta repetidamente. O painel distingue «em atualização», «evidência incompleta» e «revisto». Um alerta não deve sobreviver silenciosamente à correção do medicamento que o originou.

Se o médico rejeitar uma sugestão e escolher outro plano, esse plano passa pelas mesmas verificações. Uma decisão diferente do médico não constitui automaticamente um erro do sistema nem uma nova verdade para treino: guardar a justificação para análise posterior, sem aprendizagem automática em produção.

## Exportação HL7 — proposta delimitada

**PoC implementada em 31/10/2026:** [revisão e exportação local](../poc/consultation-replay/results/fhir-export.md), com aprovação simulada de um retrato fixo e download HL7 FHIR R4 JSON. Inclui incerteza, evidência e proveniência; não emite prescrições, inventa alergias ou representa assinatura clínica. O formato/perfil de um destinatário real continua por acordar. Os parágrafos seguintes conservam a proposta de interoperabilidade mais ampla.


O requisito comunicado é **HL7**. Propõe-se começar por um **documento HL7 FHIR R4 (4.0.1), em JSON**, para inspeção local. A escolha precisa de confirmação do destinatário; HL7 v2, CDA e FHIR têm estruturas e finalidades diferentes. R4 é uma versão de trabalho proposta, não uma exigência do SNS nem a versão mais recente de FHIR.

Um documento FHIR usa um `Bundle` de tipo `document`, com `Composition` como primeiro recurso e os recursos referenciados incluídos conforme as regras da especificação. [HL7 FHIR R4 — Documents](https://www.hl7.org/fhir/R4/documents.html).

| Conteúdo aprovado | Mapeamento inicial a estudar |
| --- | --- |
| Doente sintético, episódio e médico revisor | `Patient`, `Encounter`, `Practitioner` |
| Nota/resumo final e secções | `Composition`, com estado e autoria apropriados |
| Toma relatada/documentada | `MedicationStatement`, sem a converter em ordem de prescrição |
| Alergia documentada | `AllergyIntolerance`, preservando estado de verificação e fonte |
| Revisão e origem dos dados | `Provenance` e ligação à versão aprovada |

A distinção entre toma e ordem segue [MedicationStatement](https://www.hl7.org/fhir/R4/medicationstatement.html) e [MedicationRequest](https://www.hl7.org/fhir/R4/medicationrequest.html); `MedicationRequest` só entra se houver uma ordem explicitamente emitida/revista pelo médico e dados suficientes. A estrutura de alergia segue [AllergyIntolerance](https://www.hl7.org/fhir/R4/allergyintolerance.html). Autoria, atestação e proveniência devem seguir [Composition](https://www.hl7.org/fhir/R4/composition.html) e [Provenance](https://www.hl7.org/fhir/R4/provenance.html).

Verificar estrutura, cardinalidades, códigos/perfil escolhido, integridade das referências e correspondência com a versão revista. A [validação FHIR](https://www.hl7.org/fhir/R4/validation.html) não comprova correção clínica nem compatibilidade com qualquer sistema hospitalar. A demonstração inicial não pressupõe ligação a produção ou conformidade com um perfil nacional ainda não identificado.

## Ordem de implementação e avaliação

1. Rever os [três cenários](clinical-scenarios/README.md) com os médicos; instanciar eventos e verificar as notas PT.
2. Implementar recuperação e estado temporal partilhados; expor resumo/perguntas no módulo 1.
3. Alimentar o módulo 2 com diálogo textual sintético por segmentos, testar as duas tarefas em paralelo e as atualizações de alertas.
4. Acrescentar áudio sintético, transcrição e atribuição de intervenientes; medir os erros adicionais e o atraso. Não gravar consultas reais para este protótipo.
5. Acrescentar revisão/finalização e exportação do documento acordado; executar as comparações do [protocolo](evaluation.md).

Medir primeiro correção, estado temporal, suporte e alertas; acrescentar extração de entidades/negações, atraso até ao primeiro alerta correto e correção de alertas desatualizados. Um replay textual verifica a lógica mas não demonstra desempenho com áudio. «Tempo real» é um objetivo de interação a medir, ainda sem limite de latência acordado. Diagnóstico autónomo, probabilidades de doença e reinforcement learning ficam fora do primeiro protótipo.
