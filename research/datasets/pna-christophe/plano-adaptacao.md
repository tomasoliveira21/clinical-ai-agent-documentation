# Preparação dos próximos cenários da PoC

**07/11/2026 — plano de adaptação, sem novos casos clínicos executáveis.** Esta seleção identifica material útil para os desafios da tese. Não aprova as respostas médicas nem alarga a PoC a diagnóstico automático ou resolução de exames.

## Referências iniciais

| ID / linha do JSONL | Tema registado no ficheiro | Capacidade da tese a explorar | Limite antes de adaptar |
| --- | --- | --- | --- |
| PNA2019-B-042 /52 | Rinite alérgica no doente hipertenso | Juntar motivo da consulta, antecedentes e medicação antes de apresentar uma preocupação ao médico | Boa candidata para discutir uma consulta de rotina. O próprio `nota_docente` distingue a melhor opção de exame da melhor terapêutica geral; não converter a explicação numa regra de tratamento. |
| PNA2025-A-030 /553 | Isquemia mesentérica aguda embólica | Identificar uma suspensão de medicação referida como ocorrida há um mês e distingui-la de uma lista antiga | É um quadro de urgência no material. Usar como referência do problema temporal, não transformar o caso numa consulta banal nem atribuir esse diagnóstico ao agente. Um novo cenário exigirá autoria e revisão explícitas. |
| PNA2024-A-142 /609 | Mononucleose infeciosa por EBV | Separar menção a uma reação após um medicamento de um estado de alergia efetivamente verificado | Não usar esta explicação para confirmar ou refutar alergia em V02. Definir factos, estado de verificação e referência clínica independente para um caso novo. |

Os temas são os rótulos do material fornecido. A escolha destas três linhas não implica inclusão de novos doentes no corpus final. Os oito guiões existentes continuam variações de V01 e não provêm destas linhas.

## Passagem de uma referência didática a uma consulta

1. Selecionar com os orientadores um caso adequado ao recorte longitudinal de medicação/alergias. Confirmar enunciado e resposta oficial, se disponíveis, e resolver dúvidas clínicas.
2. Construir um *ledger* de autoria inteiramente sintético, compatível com os eventos Synthea escolhidos. Registar sintomas, antecedentes, medicação/alergias e duas datas quando necessário: quando aconteceu e quando passou a ser conhecido.
3. Escrever notas e um diálogo PT-PT simples, incluindo motivo da consulta, perguntas do médico, informação nova, comentários irrelevantes, correções e fecho com plano do médico.
4. Guardar respostas esperadas e critérios de avaliação num ficheiro separado. Não fornecer `resumo`, `pistas`, `opcoes`, `armadilha`, `conceitos`, `confianca` ou `nota_docente` ao retrieval de avaliação: podem revelar a resposta ou o raciocínio pretendido.
5. Identificar que verificações do sistema se aplicam e quais ficam fora da cobertura. Adicionar regra farmacológica só após verificar a fonte própria e os predicados clínicos; não a deduzir apenas do exame.
6. Rever história, linguagem, respostas e plano com um profissional; marcar desenvolvimento e separar famílias antes de preparar avaliação. Só depois integrar o cenário e adaptar o extrator da PoC, que continua a reconhecer frases programadas.

## Concreto para a próxima alteração da aplicação

A próxima demonstração deverá receber uma conversa natural escrita para o caso selecionado, acompanhar os factos que surgem e gerar um registo final conciso para revisão. O objetivo é demonstrar combinação de histórico e conversa, interpretação temporal, evidência e utilidade do registo. A correção da resposta de uma pergunta de escolha múltipla é uma tarefa distinta.

Os IDs de inspiração e alterações de autoria devem ficar registados por caso; o JSONL original permanece inalterado nesta pasta. O material não é uma fonte do doente sintético nem um gabarito clínico validado. Não se atribui a V01, V02 ou V03 qualquer proveniência neste JSONL sem uma adaptação documentada.
