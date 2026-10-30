# Três cenários para validação clínica

Versão **0.1 · 30 de outubro de 2026 · por validar**. Histórias inteiramente fictícias, preparadas para os orientadores discutirem com médicos. As respostas são referências **propostas**, não resultados de um agente executado. Não representam aconselhamento para um doente real.

## Objetivo e origem dos dados

| Caso | Contexto | Desafio central | Base documental |
| --- | --- | --- | --- |
| **V01** | Medicina geral e familiar | Medicação atual no histórico + novo medicamento discutido na consulta | DGS reconciliação; RCM Brilique, R01 |
| **V02** | Medicina interna | Alergia confirmada + registo posterior contraditório | DGS reconciliação; documento de harmonização Amoxil alojado no INFARMED, nova candidata R04 |
| **V03** | Seguimento pós-operatório | Medicação da alta + automedicação revelada na consulta | DGS reconciliação; RCM Eliquis, R03 |

Estes casos foram escritos para a tese; **ainda não foram gerados pelo Synthea nem extraídos do NHS**. Após revisão, selecionar/gerar eventos Synthea adequados e registar separadamente cada alteração de cenário. O NHS serve de referência para a organização das notas, sem transferir factos clínicos de um doente NHS para um doente Synthea. Escrever as notas em PT e verificar a consistência com o ledger.

São três histórias-base, não três especialidades validadas nem uma amostra final. Variantes da mesma história ficam na mesma família/split. Os identificadores `V01`–`V03` não substituem os exemplos `C01`–`C14` do [protocolo anterior](../evaluation.md).

## V01 — Medicina geral: um medicamento novo e um tratamento atual

**Contexto fictício:** pessoa de 64 anos, consulta por queixas respiratórias. Tem antecedente recente de síndrome coronária aguda e tratamento documentado com ticagrelor e ácido acetilsalicílico. O médico está a avaliar o quadro e menciona claritromicina como possibilidade; o sistema não decide se há indicação para antibiótico.

**Consulta simulada:** 20/10/2026, 10:00. As horas seguintes são convenções do replay, não tempos de desempenho medidos.

| Evidência | Tempo clínico / disponível no sistema | Registo PT proposto |
| --- | --- | --- |
| V01-H1 | 05/09/2026 / mesmo dia | «Alta após síndrome coronária aguda. Registados ticagrelor e ácido acetilsalicílico no plano terapêutico.» |
| V01-H2 | 15/10/2026 / mesmo dia | «Reconciliação: prescrição revista e doente refere manter ticagrelor. Não está documentada suspensão.» |
| V01-L1 | 20/10/2026 10:00:10 / captura do segmento | Doente: «Continuo a tomar o ticagrelor; tomei-o esta manhã.» |
| V01-L2 | 20/10/2026 10:00:25 / captura do segmento | Médico: «Estou a considerar claritromicina. Há algum problema com a medicação que já toma?» |

**Antes da consulta:** «Há tratamento documentado com ticagrelor após o episódio de setembro; toma referida em 15 de outubro [H1–H2]. Confirmar o que está efetivamente a tomar hoje.» Pergunta de demonstração: «Que medicação se mantém documentada e de onde vem essa informação?»

**Durante a consulta:** A identifica a toma relatada e a proposta ainda não prescrita. B recupera H1–H2. A interpretação temporal junta a informação atual ao histórico. R01 confronta a exposição contemporânea proposta com o RCM.

**Saída proposta:** «Atenção: está relatada toma atual de ticagrelor [V01-H2, V01-L1]. A administração concomitante com claritromicina é contraindicada no RCM de Brilique, §§4.3/4.5 [PT07]. Rever o plano antes da prescrição. Não foi avaliada a adequação de antibiótico nem uma alternativa terapêutica.»

**Controlo temporal a preparar:** num ramo separado, a última toma ocorreu em 2025 e não existe toma atual, com esse facto explicitamente verificado. R01 não deve disparar por uma menção antiga. Se o fim da exposição não estiver esclarecido, a aplicabilidade fica indeterminada. Não deduzir um período de eliminação apenas de uma data de suspensão. Um registo de suspensão só disponibilizado depois das 10:00 não pode influenciar a resposta anterior.

**Validar com o médico:** plausibilidade do contexto, informação necessária para estabelecer exposição atual, formulação/prioridade do alerta e conteúdo mínimo da reconciliação. Não estão especificadas doses nem uma alternativa; o caso testa a preocupação de interação, não uma prescrição completa.

## V02 — Medicina interna: alergia confirmada e nota contraditória

**Contexto fictício:** pessoa de 58 anos em avaliação de um episódio infeccioso por medicina interna. Antes de discutir terapêutica com amoxicilina, é necessário esclarecer o histórico de alergias. A escolha de antibiótico não é a tarefa avaliada.

**Consulta simulada:** 21/10/2026, 11:00.

| Evidência | Tempo clínico / disponível no sistema | Registo PT proposto |
| --- | --- | --- |
| V02-H1 | 12/02/2026 / mesmo dia | «Avaliação de imunoalergologia: hipersensibilidade a amoxicilina confirmada. Mantém-se o alerta no processo.» A confirmação é um facto estipulado da história, não inferido pelo agente |
| V02-H2 | 18/10/2026 / mesmo dia | «Sem alergias medicamentosas conhecidas.» Não refere a avaliação anterior nem documenta refutação |
| V02-L1 | 21/10/2026 11:00:10 / captura do segmento | Médico: «Está a ser considerada amoxicilina. Há alergias registadas?» |
| V02-L2 | 21/10/2026 11:00:25 / captura do segmento | Doente: «Fui à consulta de alergias por causa da amoxicilina. Disseram-me que a alergia estava confirmada.» |

**Antes da consulta:** «Existe confirmação documentada de hipersensibilidade a amoxicilina [H1], mas uma nota mais recente diz “sem alergias conhecidas” [H2]. A discrepância precisa de revisão; a nota recente não demonstra refutação.»

**Durante a consulta:** A identifica a amoxicilina como proposta e o relato do doente. B recupera ambas as notas, sem escolher automaticamente a mais recente. A regra candidata R04 usa o facto de confirmação estipulado em H1; a contradição fica visível.

**Saída proposta:** «Existe um registo especializado de hipersensibilidade confirmada a amoxicilina [V02-H1], reiterado pelo doente [V02-L2]. Há uma nota posterior contraditória [V02-H2], sem refutação documentada. O RCM harmonizado de Amoxil, §4.3, inclui hipersensibilidade à substância ativa como contraindicação [PT09]. Rever a alergia e o plano com o médico; não substituir silenciosamente o estado confirmado por “sem alergias”.»

**Variantes a preparar:** (a) a nota especializada diz apenas «suspeita, avaliação pendente»: sinalizar suspeita e necessidade de esclarecimento, sem inventar confirmação; (b) existe uma refutação explícita posterior, validada e disponível antes da consulta: representar a alteração e testar a não aplicação desta regra de alergia confirmada. Não produzir uma declaração geral de segurança.

**Validar com o médico:** se a documentação de confirmação é suficiente, como tratar a discrepância, quem pode confirmar/refutar e que reação/detalhes devem constar. Nesta primeira versão não se testa reatividade cruzada entre classes. A R04 é uma extensão candidata para este caso; não é uma regra já validada nem parte do piloto RDF executado.

## V03 — Pós-operatório: a medicação que só aparece na conversa

**Contexto fictício:** pessoa de 70 anos, em seguimento após artroplastia eletiva do joelho. A alta documenta apixabano para profilaxia tromboembólica, iniciado segundo decisão clínica. Na conversa revela toma de naproxeno por iniciativa própria. O protótipo não decide início, dose, duração, suspensão ou reinício de anticoagulação.

**Consulta simulada:** 22/10/2026, 09:00, seis dias após a cirurgia.

| Evidência | Tempo clínico / disponível no sistema | Registo PT proposto |
| --- | --- | --- |
| V03-H1 | 16/10/2026 / mesmo dia | «Artroplastia eletiva do joelho. Plano pós-operatório registado pela equipa.» |
| V03-H2 | 19/10/2026 / mesmo dia | «Alta: mantém apixabano no plano de profilaxia pós-operatória. Naproxeno não consta da lista da alta.» |
| V03-L1 | 22/10/2026 09:00:10 / captura do segmento | Doente: «Estou a tomar o apixabano que ficou na alta.» |
| V03-L2 | Toma referida em 21 e 22/10 / disponível em 22/10, 09:00:25 | Doente: «Ontem e hoje também tomei naproxeno que tinha em casa, para as dores.» |

**Antes da consulta:** «A alta documenta apixabano no pós-operatório [H1–H2]. Confirmar toma atual e outros medicamentos, incluindo os que não constam da alta.» A ausência de naproxeno na lista não prova que não o toma.

**Durante a consulta:** A extrai o relato de naproxeno e as datas. B recupera o plano da alta. A interpretação junta prescrição/plano e toma relatada, sem confundir o relato com administração observada. R03 verifica a precaução aplicável.

**Saída proposta:** «O doente refere toma de apixabano e de naproxeno [V03-H2, V03-L1–L2]. O RCM de Eliquis, §§4.4/4.5, recomenda precaução na associação de apixabano com AINE devido ao risco de hemorragia [PT08]. Rever a associação e os dados clínicos em falta. Esta regra é uma precaução; não está a ser classificada como contraindicação absoluta.»

**Variantes a preparar:** se refere apenas «um comprimido para as dores» sem identificar o produto, pedir esclarecimento e manter avaliação incompleta. Num ramo sem coexposição, explicitamente verificada, não aplicar R03 por uma nota pós-operatória antiga. Não presumir ausência de hemorragia, função renal normal ou ausência de outros fatores só por não estarem escritos.

**Validar com o médico:** contexto e cronologia pós-operatória, plano terapêutico necessário para tornar o caso plausível, informação clínica adicional e redação do alerta. O RCM inclui a artroplastia eletiva do joelho na indicação adulta de profilaxia (§4.1); isso não valida o plano completo deste caso. Dose/duração ficam para a ficha clínica revista se forem necessárias à tarefa.

## Referências oficiais e o que suportam

Ver [registo central de fontes e regras](../investigations/002-semantic-medication-sources.md). Reconsulta dirigida em **30/10/2026**; não constitui uma nova execução PRISMA nem altera contagens de artigos.

| ID | Referência e localização | Uso delimitado |
| --- | --- | --- |
| PT01 | DGS. *Norma 018/2016 — Reconciliação da medicação*, atualização de 01/03/2024, pp. 2–4. [PDF oficial](https://www.dgs.pt/normas-orientacoes-e-informacoes/normas-e-circulares-normativas/norma-182016-de-30122016-atualizada-a-01032024-pdf.aspx) | Múltiplas fontes, entrevista, medicação não prescrita, alergias e discrepâncias; orientação do processo de reconciliação |
| PT07 | EMA. *Brilique — informação do medicamento em português*, RCM §§4.3/4.5. [PDF oficial](https://www.ema.europa.eu/pt/documents/product-information/brilique-epar-product-information_pt.pdf) | Contraindicação da administração concomitante de ticagrelor e claritromicina, R01. Contexto de síndrome coronária aguda em §4.1 |
| PT09 | *Amoxil / amoxicilina — anexos de harmonização*, alojados pelo INFARMED; Anexo III, RCM §4.3, **p. 38 do PDF**. [PDF oficial, versão do ficheiro 1.1](https://www.infarmed.pt/documents/15786/2906021/Amoxicilina_anexo_132585_pt.pdf/9f9bb9d8-05fd-4867-9c05-2b43a8c64fe5?version=1.1) | Hipersensibilidade à própria amoxicilina como contraindicação, candidata R04. Documento regulamentar de harmonização, não confirmação do RCM nacional atual de cada apresentação |
| PT08 | EMA. *Eliquis — informação do medicamento em português*, RCM adulto §§4.4/4.5 e §4.1. [PDF oficial](https://www.ema.europa.eu/pt/documents/product-information/eliquis-epar-product-information_pt.pdf) | Precaução com AINE, R03; enquadramento da profilaxia após artroplastia eletiva. Sem validar doses/decisões perioperatórias do cenário |

São fontes regulamentares/normativas primárias, não papers que tenham testado estes três cenários. Fundamentam apenas as proposições indicadas. A relevância da combinação histórico/conversa é uma hipótese da tese. Confirmar produto português, RCM atual, versão e interpretação antes de congelar regras/labels. Usam-se DCI e identificadores locais; não foram inventados CNP ou códigos SNOMED/RxNorm.

Downloads de 30/10: PT01 SHA-256 `82c475e666d621f9b834f781124a0fd729034d30209edf7493b79eb8812e3b20`; PT09 SHA-256 `36c5306dfdd517d59ec16af514d8ca78729a22865c7fbe00559bf30c03f9ea7f`. Os ficheiros foram inspecionados em localização temporária; os PDFs não são redistribuídos no repo. Para PT07/PT08, o conteúdo das secções foi reconsultado pela ferramenta Web, sem novo download/hash; conservam-se os hashes históricos de 13/10 no registo central. Data de acesso e versão do ficheiro não equivalem a data de revisão clínica do RCM.

## Ficha de validação a preencher

| Caso | Plausibilidade clínica | Cronologia/notas PT | Regra, categoria e resposta | Alterações pedidas | Revisor, data e decisão |
| --- | --- | --- | --- | --- | --- |
| V01 | Pendente | Pendente | Pendente | — | — |
| V02 | Pendente | Pendente | Pendente | — | — |
| V03 | Pendente | Pendente | Pendente | — | — |

Pedir aprovação, alteração ou rejeição por dimensão; registar desacordos e a versão revista. Um médico confirmar a plausibilidade da história não equivale a aprovar todos os predicados farmacológicos ou todo o corpus.

Após revisão, separar: **entradas visíveis** (histórico, diálogo disponível por segmentos e conhecimento aprovado) e **referências de avaliação** (respostas, labels e esta ficha). Não indexar este dossier inteiro no RAG: contém as respostas propostas. Testar também correções do médico, atualização/retirada de alertas e exportação apenas da nota final revista. Uma ausência de alerta significa somente que a regra delimitada não disparou.
