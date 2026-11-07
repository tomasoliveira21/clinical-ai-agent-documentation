# SNOMED CT — terminologia indicada por Christophe

**Registado em 07/11/2026.** Tomás comunicou que Christophe enviou a página [SNOMED CT do Centro de Terminologias Clínicas, SPMS](https://www.ctc.min-saude.pt/snomed-ct/). Este seguimento concretiza a referência genérica a vocabulário/ontologia na [reunião de 03/11](../../docs/meetings/2026-11-03-status.md). A indicação é posterior ao texto da transcrição fornecida: não se atribui retroativamente à reunião uma escolha de edição, terminologia portuguesa completa ou formato de nota.

## Função na solução

A SNOMED CT representa significados clínicos através de conceitos identificados por códigos, descrições e relações. Um conceito pode ter várias designações; a preferência de termo depende da língua/dialeto/contexto. [SNOMED International — modelo lógico](https://docs.snomed.org/snomed-ct-practical-guides/snomed-ct-starter-guide/5-snomed-ct-logical-model).

Na tese, o papel proposto é normalizar os conceitos extraídos da conversa e das notas: sintomas, achados, problemas documentados, procedimentos ou alergias, conforme o subconjunto verificado. A identificação do conceito exige interpretação do contexto e um mapping revisto. Escrever linguagem mais técnica não equivale a ter um código validado.

| Componente | Papel |
| --- | --- |
| JSONL enviado por Christophe | Referência didática para construir cenários e preparar a avaliação |
| SNOMED CT | Identificar conceitos clínicos e suas designações, com códigos verificados |
| Modelo da nota clínica | Organizar motivo, história, informação relevante, avaliação e plano em texto conciso para revisão médica |
| HL7 FHIR | Representar e exportar a informação revista, com texto e códigos quando aplicáveis |

A terminologia não escolhe o formato da nota nem gera, por si, um texto clínico ou uma decisão de tratamento. O gerador da nota deve preservar os factos disponíveis, o autor das decisões e o significado da conversa.

## Contexto que deve acompanhar o conceito

Registar o trecho original, fonte e interveniente; presença/negação; certeza ou suspeita; doente/familiar a quem se refere; tempo clínico e disponibilidade; revisão e estado de validação do mapping. O modelo oficial de contexto distingue presença, ausência, incerteza, tempo e sujeito. [Clinical Findings with Explicit Context](https://docs.snomed.org/implementation-guides/context-representation-implementation-guide/4-snomed-ct-and-context/4.1-clinical-findings-with-explicit-context).

Exemplos de significado a preservar, **sem códigos atribuídos nesta fase**:

- «Não tenho falta de ar»: documentar a negação, sem criar um sintoma presente.
- «O meu pai tem diabetes»: antecedente familiar, sem atribuir diabetes ao doente.
- «Suspeita de alergia»: suspeita, sem a converter em alergia confirmada.
- «Tomei o medicamento no passado»: afirmação histórica, sem a converter em toma atual.

A escolha de um conceito não resolve automaticamente conflitos entre fontes, cronologia ou aplicação das regras R01–R04. Essas operações permanecem no modelo temporal e nas verificações clínicas delimitadas.

## Proposta de integração gradual

1. Definir um pequeno subconjunto a partir de V01 e dos próximos casos revistos, com edição, data de release e descrições linguísticas verificadas.
2. Preservar cada expressão original e registar o conceito candidato, descrição, fonte da consulta e estado do mapping. Manter pendente se não houver correspondência segura.
3. Gerar o registo clínico em PT-PT a partir dos factos e decisões documentados. Distinguir o texto original, o conceito codificado e a descrição publicada; uma tradução de autoria não passa a descrição oficial.
4. Permitir a revisão do médico antes de finalizar a nota. Avaliar separadamente identificação de conceitos, negação, temporalidade e fidelidade do registo final.
5. Integrar códigos nos elementos FHIR adequados, segundo o perfil selecionado. A especificação R4 identifica SNOMED CT por `http://snomed.info/sct`, usa conceitos/expressões no código, uma edição datada na versão quando indicada e descrições adequadas no display. [HL7 — Using SNOMED CT with FHIR](https://hl7.org/fhir/R4/snomedct.html). A aplicação exata do contexto aos recursos precisa de desenho próprio; não basta inserir um código isolado.

Estado: **terminologia indicada; integração por implementar**. A PoC atual usa texto e IDs locais; não foi instalado um servidor terminológico, descarregada uma release, escolhido um language reference set ou atribuído qualquer novo código SNOMED nesta atualização. Não se presume cobertura completa em português de Portugal.

## Versões e fontes consultadas

Consultadas em **07/11/2026**:

- [CTC/SPMS — SNOMED CT](https://www.ctc.min-saude.pt/snomed-ct/): enquadramento nacional; a página refere a licença adquirida pela SPMS para utilização em Portugal desde 2014. O acesso e as condições do recurso concreto a integrar devem seguir o canal aplicável.
- [SNOMED International — modelo lógico](https://docs.snomed.org/snomed-ct-practical-guides/snomed-ct-starter-guide/5-snomed-ct-logical-model): conceitos, descrições e relações.
- [SNOMED International — contexto explícito](https://docs.snomed.org/implementation-guides/context-representation-implementation-guide/4-snomed-ct-and-context/4.1-clinical-findings-with-explicit-context): presença/ausência, certeza, tempo e sujeito.
- [SNOMED International — releases](https://www.snomed.org/releases): a edição internacional é atualmente publicada mensalmente. A indicação semestral de janeiro/julho na página CTC está desatualizada para essa edição; não foi inferido o calendário de uma extensão nacional.
- [HL7 FHIR R4 — SNOMED CT](https://hl7.org/fhir/R4/snomedct.html): edição/versão, código e descrição no intercâmbio FHIR.

Antes de materializar o subconjunto, confirmar edição/release, acesso, descrições PT e condições de utilização. A referência do portal não representa um pacote terminológico já adquirido para o projeto nem autorização universal para redistribuir conteúdo. Este registo documenta fontes técnicas, não acrescenta artigos ou resultados à revisão PRISMA.
