# Percurso guiado da consulta — 31/10/2026

## Alteração

A interface passou a explicar o uso da PoC no próprio ecrã, mantendo o motor, os guiões, as fontes e os contratos HTTP existentes.

- Identificação visível como PoC do módulo 2, com frases predefinidas e dados sintéticos.
- Instruções curtas: escolher um guião, avançar a conversa e ler a avaliação.
- Guião inicial recomendado e nomes descritivos para as sete opções. Trocar de opção reinicia a conversa e a explicação do guião.
- Ação principal contextual: «Começar consulta», «Ler próxima frase» e «Consulta terminada». Progresso expresso em frases.
- Texto «O que mudou nesta frase», derivado exclusivamente do estado devolvido pelo motor. Distingue proposta, correção, toma passada e informação por esclarecer.
- A conversa identifica médico/doente e assinala afirmações substituídas por revisões posteriores.
- A avaliação separa toma relatada e plano em discussão. A proposta de claritromicina não é apresentada como prescrição ou alternativa a ticagrelor.
- Fontes e códigos ficam em secções expansíveis. A ligação do alerta abre o registo exato citado, com foco no respetivo summary.
- Navegação com nomes visíveis; versão móvel sem a barra lateral e com ligação direta à avaliação.
- Controlos bloqueados apenas durante pedidos; erros preservam o último estado confirmado e permitem nova tentativa.

As descrições dos guiões são metadados de orientação. Não fornecem ao motor frases futuras, labels de referência ou novas fontes clínicas. A extração continua delimitada e determinística. Este trabalho não acrescenta LLM, áudio, aprovação clínica, exportação ou o módulo pré-consulta.

## Verificação

Verificado com Playwright e Chrome headless, incluindo os sete guiões completos. Sem erros JavaScript.

- Estado inicial, instruções e opções de seleção.
- Ausência de proposta futura na evidência após a primeira frase.
- Ativação do alerta, abertura da fonte exata, correção e retirada.
- Afirmação antiga marcada como corrigida; rasto mantido.
- Mudança de guião e repetição limpam conversa/resultados anteriores.
- Toma desconhecida continua por esclarecer; controlos de não disparo não mostram alertas.
- Uma resposta HTTP 503 simulada não avança a consulta e permite repetir o pedido.
- Navegação para avaliação e ausência de overflow a 320 e 390 px.
- Capturas desktop e móvel revistas visualmente.

`usability-checks.json` regista as verificações. `guided-start.png`, `guided-alert.png` e `guided-mobile.png` mostram esta versão. As capturas anteriores foram preservadas. São verificações da interface, não uma avaliação com utilizadores nem validação clínica.
