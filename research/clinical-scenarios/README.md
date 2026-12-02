# Três cenários clínicos exploratórios de outubro

Versão **0.2 · linguagem revista em 3 de novembro de 2026 · histórias de 30 de outubro de 2026, por validar**. Histórias inteiramente fictícias, preparadas para os orientadores discutirem com médicos. As respostas são referências **propostas**, não resultados de um agente executado nestes três casos. Não representam aconselhamento para um doente real.

## Os três casos, em linguagem simples

1. **V01 — Um medicamento que já toma e uma nova proposta.** O doente diz que toma ticagrelor. O médico considera claritromicina. A demonstração deve juntar a conversa ao histórico e mostrar a preocupação descrita na informação oficial dos medicamentos.
2. **V02 — Duas notas dão informações diferentes sobre uma alergia.** Uma consulta de alergias confirma alergia à amoxicilina. Uma nota posterior diz que não há alergias conhecidas. A demonstração deve mostrar as duas informações e pedir que a diferença seja esclarecida, sem apagar a confirmação anterior.
3. **V03 — Um medicamento para as dores só aparece na conversa.** A lista entregue à saída do hospital inclui apixabano. Durante a consulta, o doente diz que também tomou naproxeno. A demonstração deve juntar as duas fontes e mostrar a precaução aplicável.

Este dossier preserva os cenários do âmbito inicial. As interações e precauções aqui discutidas ficam para trabalho futuro. A aplicação atual usa fichas sintéticas, incluindo V01 e duas fichas de demonstração com os identificadores V02 e V03. Para avaliar o percurso adotado na dissertação, usar os conjuntos de estado, extração e recuperação ligados no [plano de avaliação atual](../evaluation.md).

A adaptação histórica do guião V01 usa uma consulta em **31/10/2026** e, num controlo separado, uma última toma em **2024**. Este dossier conserva as datas da história proposta: consulta V01 em **20/10/2026** e controlo com última toma em **2025**. O doente Synthea e os acréscimos dessa adaptação estão identificados na PoC; não são uma reprodução de todos os dados desta história.

## Objetivo e origem dos dados

**Confirmar a lista de medicamentos** com o doente e os diferentes registos chama-se *reconciliação da medicação*. O **RCM** é o Resumo das Características do Medicamento, parte da informação oficial usada para verificar estas regras. As referências e os seus limites estão no fim do documento.

| Caso | Contexto | O que se pretende mostrar | Base documental |
| --- | --- | --- | --- |
| **V01** | Medicina geral e familiar | Juntar a informação sobre o medicamento atual à nova proposta do médico | DGS reconciliação; RCM Brilique, R01 |
| **V02** | Medicina interna | Mostrar uma alergia confirmada e uma nota posterior que não concorda com essa informação | DGS reconciliação; documento de harmonização Amoxil alojado no INFARMED, nova candidata R04 |
| **V03** | Consulta depois de uma operação | Juntar a lista de medicamentos da saída do hospital ao que o doente diz que tomou por iniciativa própria | DGS reconciliação; RCM Eliquis, R03 |

Estas três histórias foram escritas para a tese; **não foram extraídas do NHS nem geradas pelo Synthea**. A adaptação técnica de V01 já usa uma base de eventos Synthea, com os acréscimos escritos para o cenário separados dos dados de origem. Para desenvolver as restantes histórias, selecionar/gerar eventos Synthea adequados após revisão e registar separadamente cada alteração. O NHS serve de referência para a organização das notas, sem transferir factos clínicos de um doente NHS para um doente Synthea. Escrever as notas em PT e verificar se dizem o mesmo que o registo de factos e datas (*ledger*).

São três histórias-base, não três especialidades validadas nem uma amostra final. Variações da mesma história ficam na mesma família e no mesmo conjunto de desenvolvimento ou avaliação (*split*). Os identificadores `V01`–`V03` não substituem os exemplos `C01`–`C14` do [protocolo anterior](../evaluation.md).

## V01 — Um medicamento que já toma e uma nova proposta

**História fictícia:** pessoa de 64 anos, numa consulta por sintomas relacionados com a respiração. Teve recentemente um problema cardíaco chamado **síndrome coronária aguda**. O histórico regista tratamento com ticagrelor e ácido acetilsalicílico. O médico está a avaliar a situação e menciona claritromicina como possibilidade. O sistema não decide se é necessário um antibiótico.

**Consulta simulada:** 20/10/2026, 10:00. As horas seguintes servem para apresentar a conversa por partes; não medem a rapidez do sistema.

| Evidência | Quando aconteceu / quando ficou disponível no sistema | Registo PT proposto |
| --- | --- | --- |
| V01-H1 | 05/09/2026 / mesmo dia | «Saída do hospital após síndrome coronária aguda. O plano de tratamento regista ticagrelor e ácido acetilsalicílico.» |
| V01-H2 | 15/10/2026 / mesmo dia | «Foi revista a prescrição. O doente diz que continua a tomar ticagrelor. Não há registo de que o tenha deixado de tomar.» |
| V01-L1 | 20/10/2026 10:00:10 / quando a frase é recebida | Doente: «Continuo a tomar o ticagrelor; tomei-o esta manhã.» |
| V01-L2 | 20/10/2026 10:00:25 / quando a frase é recebida | Médico: «Estou a pensar usar claritromicina. Há algum problema com os medicamentos que já toma?» |

**Antes da consulta:** «O plano de setembro inclui ticagrelor. Em 15 de outubro, o doente disse que continuava a tomá-lo [H1–H2]. É preciso confirmar o que toma hoje.» Pergunta de demonstração: «Que medicamentos continuam registados e onde está essa informação?»

**Durante a consulta:** a parte A acompanha a conversa: distingue o que o doente diz que toma daquilo que o médico ainda está a considerar. A parte B procura H1–H2 no histórico. A interpretação das datas junta o relato atual ao histórico. A regra R01 verifica a preocupação descrita no RCM para o uso dos dois medicamentos durante o mesmo período.

**Resposta proposta:** «O doente diz que toma ticagrelor atualmente [V01-H2, V01-L1]. O médico está a considerar claritromicina. A informação oficial de Brilique indica que ticagrelor e claritromicina não devem ser usados em conjunto: esta associação é contraindicada, segundo o RCM, §§4.3/4.5 [PT07]. O médico deve rever a proposta antes de prescrever. Este exemplo não avalia se é necessário um antibiótico nem escolhe outro tratamento.»

**Controlo temporal a preparar:** numa variação separada, fica explicitamente confirmado que a última toma foi em **2025** e que o doente já não toma o medicamento. Uma menção antiga, por si, não deve ativar R01. Se não se souber quando deixou de tomar, não há informação suficiente para concluir se a regra se aplica. A data de suspensão, sozinha, não permite calcular quando o medicamento deixou de ter efeito. Um registo de suspensão que só fique disponível depois das 10:00 não pode alterar a resposta dada antes dessa hora.

**A confirmar com o médico:** se a história é plausível, que informação permite estabelecer a toma atual, como deve ser escrito o alerta, a sua prioridade e o que é necessário para confirmar a lista de medicamentos. Não estão definidas doses nem uma alternativa. O caso testa a preocupação com a associação, não uma prescrição completa.

## V02 — Duas notas dão informações diferentes sobre uma alergia

**História fictícia:** pessoa de 58 anos, numa consulta de medicina interna por um episódio de infeção. Antes de discutir tratamento com amoxicilina, é necessário esclarecer as alergias registadas. O exemplo não avalia a escolha do antibiótico.

**Consulta simulada:** 21/10/2026, 11:00.

| Evidência | Quando aconteceu / quando ficou disponível no sistema | Registo PT proposto |
| --- | --- | --- |
| V02-H1 | 12/02/2026 / mesmo dia | «Consulta de imunoalergologia, a especialidade que avalia alergias: alergia a amoxicilina confirmada. Mantém-se o alerta no processo.» A confirmação faz parte desta história fictícia; não é uma conclusão do agente |
| V02-H2 | 18/10/2026 / mesmo dia | «Sem alergias medicamentosas conhecidas.» A nota não menciona a consulta anterior nem uma avaliação que tenha afastado a alergia |
| V02-L1 | 21/10/2026 11:00:10 / quando a frase é recebida | Médico: «Estou a considerar amoxicilina. Há alguma alergia registada?» |
| V02-L2 | 21/10/2026 11:00:25 / quando a frase é recebida | Doente: «Fui à consulta de alergias por causa da amoxicilina. Disseram-me que a alergia estava confirmada.» |

**Antes da consulta:** «Há uma alergia à amoxicilina confirmada numa consulta de alergias [H1]. Uma nota mais recente diz que não há alergias conhecidas [H2]. As notas não concordam. A nota recente não mostra que tenha havido uma avaliação a afastar a alergia.»

**Durante a consulta:** a parte A identifica que o médico está a considerar amoxicilina e regista o relato do doente. A parte B procura as duas notas, sem escolher automaticamente a mais recente. A regra candidata R04 usa a confirmação já definida em H1. A diferença entre as notas continua visível.

**Resposta proposta:** «A consulta de alergias confirmou alergia à amoxicilina [V02-H1]. O doente relata a mesma confirmação [V02-L2]. Uma nota posterior diz que não há alergias conhecidas [V02-H2], mas nos registos disponíveis não há uma avaliação que afaste a confirmação anterior. O documento oficial de Amoxil, RCM harmonizado §4.3, indica a alergia à própria amoxicilina como contraindicação ao seu uso [PT09]. O médico deve esclarecer a diferença e rever o plano. A confirmação anterior não deve ser apagada apenas por existir uma nota mais recente.»

**Variações a preparar:** (a) a consulta de alergias diz apenas «suspeita, avaliação pendente»: mostrar que a alergia é uma possibilidade ainda por confirmar; (b) há uma avaliação posterior explícita e validada que afasta a alergia, disponível antes da consulta: mostrar a alteração e testar a não aplicação da regra de alergia confirmada. Em ambos os casos, a resposta continua limitada a esta regra; não é uma avaliação geral da segurança do medicamento.

**A confirmar com o médico:** se os registos bastam para considerar a alergia confirmada, como resolver a diferença entre notas, quem pode confirmar ou afastar a alergia e que reação ou outros detalhes devem ser registados. Nesta versão não se testa se uma alergia a um medicamento se estende a outra classe de medicamentos. R04 é uma regra candidata para este caso, ainda por validar; não faz parte do piloto RDF executado.

## V03 — Um medicamento para as dores só aparece na conversa

**História fictícia:** pessoa de 70 anos, numa consulta após uma cirurgia programada para colocar uma prótese no joelho (**artroplastia eletiva**). A informação entregue na saída do hospital regista apixabano para ajudar a prevenir coágulos depois da operação (**profilaxia tromboembólica**), iniciado por decisão clínica. Durante a conversa, o doente conta que tomou naproxeno por iniciativa própria. O protótipo não decide quando começar ou parar o tratamento anticoagulante, que reduz a formação de coágulos, nem a dose, a duração ou o seu reinício.

**Consulta simulada:** 22/10/2026, 09:00, seis dias após a cirurgia.

| Evidência | Quando aconteceu / quando ficou disponível no sistema | Registo PT proposto |
| --- | --- | --- |
| V03-H1 | 16/10/2026 / mesmo dia | «Cirurgia programada para colocar uma prótese no joelho. A equipa registou o plano para depois da operação.» |
| V03-H2 | 19/10/2026 / mesmo dia | «Na saída do hospital, o plano mantém apixabano para prevenir coágulos depois da operação. Naproxeno não consta da lista entregue nessa altura.» |
| V03-L1 | 22/10/2026 09:00:10 / quando a frase é recebida | Doente: «Estou a tomar o apixabano que ficou na lista quando saí do hospital.» |
| V03-L2 | Toma referida em 21 e 22/10 / disponível em 22/10, 09:00:25 | Doente: «Ontem e hoje também tomei naproxeno que tinha em casa, para as dores.» |

**Antes da consulta:** «O plano da saída do hospital inclui apixabano para depois da operação [H1–H2]. É preciso confirmar o que o doente toma agora, incluindo medicamentos que não estejam nessa lista.» Naproxeno não aparecer na lista não prova que o doente não o toma.

**Durante a consulta:** a parte A identifica o relato de naproxeno e os dias em que foi tomado. A parte B procura o plano da saída do hospital. O sistema junta o plano aos relatos de toma, mantendo claro que foi o doente quem os forneceu; não houve observação direta da toma. A regra R03 verifica a precaução aplicável.

**Resposta proposta:** «O doente diz que toma apixabano e que também tomou naproxeno ontem e hoje [V03-H2, V03-L1–L2]. Naproxeno é um anti-inflamatório não esteroide, um tipo de medicamento também chamado AINE. A informação oficial de Eliquis, RCM §§4.4/4.5, recomenda cuidado ao juntar apixabano e um AINE devido ao risco de hemorragia, ou seja, sangramento [PT08]. O médico deve rever a associação e esclarecer a informação clínica em falta. Esta regra é uma precaução: a associação não está a ser classificada como contraindicação absoluta.»

**Variações a preparar:** se o doente disser apenas «um comprimido para as dores» sem identificar o produto, pedir que esclareça qual foi e manter a avaliação incompleta. Numa variação em que esteja explicitamente confirmado que os dois medicamentos não foram tomados durante o mesmo período, uma nota antiga da operação não deve, por si, ativar R03. A falta de informação escrita não permite concluir que não há sangramento, que os rins funcionam normalmente ou que não existem outros fatores relevantes.

**A confirmar com o médico:** se a história e as datas são plausíveis, qual o plano de tratamento necessário para o caso fazer sentido, que informação clínica falta e como deve ser escrito o alerta. O RCM inclui a cirurgia programada para colocar uma prótese no joelho na indicação adulta de prevenção de coágulos (§4.1); isso não valida todo o plano deste caso. Dose e duração ficam para a ficha clínica revista, se forem necessárias à tarefa.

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
