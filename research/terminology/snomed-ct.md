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

Exemplos de significado a preservar; apenas dispneia está no subconjunto executável atual:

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

Estado em **07/11/2026: integração delimitada no percurso por áudio** da [PoC](../../poc/consultation-replay/README.md). O [catálogo de cinco conceitos](../../poc/consultation-replay/data/snomed-subset.json) regista códigos/descrições publicados no [guia de avaliação clínica SNOMED](https://docs.snomed.org/implementation-guides/snomed-ct-guide-for-covid-19/2-coding-covid-19-related-data/2.3-clinical-assessment), cuja página identifica conteúdo GPS sob CC BY 4.0, com atribuição a SNOMED International. É uma referência documental consultada, não uma release RF2 congelada; por isso não se inventa `Coding.version`.

O filtro local identifica trechos clínicos; a aplicação procura expressões delimitadas do catálogo e apresenta o termo clínico para revisão. Os rótulos PT são de autoria e as descrições inglesas verificadas acompanham os códigos FHIR. O relatório preserva contexto e fontes. Na exportação, os achados atuais revistos são `Observation` com resultado explícito (presente/negado) ou incerteza; passado/futuro/familiar não são convertidos em sintomas atuais. Ver [verificações e limites](../../poc/consultation-replay/results/audio-local-2026-11-07.md).

Continuam pendentes: servidor terminológico, edição/release completa, descrições oficiais PT/language reference set, cobertura de medicamentos e restantes conceitos, perfis de intercâmbio e validação clínica independente. Um modelo não pode garantir correspondência correta em linguagem livre. Não se presume cobertura completa em português de Portugal nem que o requisito amplo de SNOMED CT esteja concluído.

## Versões e fontes consultadas

Consultadas em **07/11/2026**:

- [CTC/SPMS — SNOMED CT](https://www.ctc.min-saude.pt/snomed-ct/): enquadramento nacional; a página refere a licença adquirida pela SPMS para utilização em Portugal desde 2014. O acesso e as condições do recurso concreto a integrar devem seguir o canal aplicável.
- [SNOMED International — modelo lógico](https://docs.snomed.org/snomed-ct-practical-guides/snomed-ct-starter-guide/5-snomed-ct-logical-model): conceitos, descrições e relações.
- [SNOMED International — contexto explícito](https://docs.snomed.org/implementation-guides/context-representation-implementation-guide/4-snomed-ct-and-context/4.1-clinical-findings-with-explicit-context): presença/ausência, certeza, tempo e sujeito.
- [SNOMED International — releases](https://www.snomed.org/releases): a edição internacional é atualmente publicada mensalmente. A indicação semestral de janeiro/julho na página CTC está desatualizada para essa edição; não foi inferido o calendário de uma extensão nacional.
- [HL7 FHIR R4 — SNOMED CT](https://hl7.org/fhir/R4/snomedct.html): edição/versão, código e descrição no intercâmbio FHIR.

Antes de alargar o subconjunto para além dos conceitos públicos registados, confirmar edição/release, acesso, descrições PT e condições de utilização. A referência do portal não representa um pacote terminológico já adquirido para o projeto nem autorização universal para redistribuir conteúdo. Este registo documenta fontes técnicas, não acrescenta artigos ou resultados à revisão PRISMA.
