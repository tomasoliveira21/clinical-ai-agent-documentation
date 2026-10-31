# Redesign da interface — 31/10/2026

Foi atualizado apenas `index.html`, mantendo os contratos HTTP e a lógica da PoC. A interface usa fundo escuro, detalhes mint, cartões com limites discretos, navegação lateral por âncoras funcionais, origem visual da evidência e apresentação âmbar para alertas provisórios. A barra de progresso reflete os segmentos recebidos; o botão final indica que o replay terminou. O painel adapta-se ao viewport móvel e respeita `prefers-reduced-motion`. Os controlos são desativados durante pedidos, com indicação `aria-busy` e mensagens de erro.

Os avisos de dados sintéticos e revisão clínica pendente mantêm-se visíveis. Não foram introduzidos indicadores fictícios de gravação, confiança clínica, diagnóstico ou desempenho em tempo real. Os códigos/registos técnicos continuam disponíveis em secções expansíveis.

A ligação autenticada ao plugin Higgsfield foi confirmada. A tentativa de gerar uma referência visual foi recusada (`Requires basic plan or higher`; conta free); não foi submetido nenhum job e não se atribui o design a uma geração concluída. A implementação foi feita diretamente em HTML/CSS/JavaScript, sem imagens geradas, dependências novas ou publicação na cloud.

Verificação no Chrome headless: avanço de segmentos, alerta, retirada na correção, controlo indeterminado, ausência de segmentos futuros na evidência, e ausência de overflow horizontal a 390 px. Sem erros JavaScript. Capturas desktop e mobile revistas visualmente; as capturas anteriores foram preservadas em `results/previous-ui/`. O redesign não alterou o motor ou os dados clínicos.
