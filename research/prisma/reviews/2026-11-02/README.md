# Revisão de âmbito e apresentação — 02/11/2026

**Começar por [primeira-entrega.md](primeira-entrega.md).** Resume o estado real, o que falta e os ficheiros de trabalho.

Esta revisão organiza os materiais da primeira entrega e amplia a fila de leitura para **192 referências**. Reutiliza a pesquisa com corte em 31/10/2026; não é uma nova execução de queries nem uma revisão sistemática concluída.

- [Verificação de completude](verificacao-entrega.md)
- [Texto-base do estado da arte](../../../state-of-art/capitulo-estado-da-arte.md)
- [Referências para revisão em Excel](outputs/review-2026-11-02/referencias-revisao.xlsx) e [CSV com resumos](referencias-revisao.csv)
- [RIS](referencias.ris), [BibTeX](referencias.bib) e [formulário de extração/avaliação](extracao-e-avaliacao.csv)
- [Justificação de cada adição](alteracoes-de-selecao.csv), [outros retidos](outros-retidos.csv) e [contagens](counts.json)
- [Fluxo de progresso](fluxo-prisma.png) e [código Mermaid](fluxo-prisma.mmd)

Mantêm-se os 84 candidatos do repositório (66 fichas P/S + 18 outros) e há 108 referências novas na fila. Das novas, 66 já estavam na fila anterior e 42 foram agora promovidas. São 192 relatórios bibliográficos, não 192 estudos independentemente incluídos. Há 163 outros retidos. As decisões do estudante permanecem vazias.

Os resultados de identificação/triagem de 31/10 não foram alterados para acomodar este tamanho: 1 857 entradas, 146 entradas duplicadas removidas, 1 711 relatórios triados, 1 361 exclusões propostas, 28 referências de contexto e 322 candidatos retidos. Dos retidos, 159 estão agora na fila e 163 no anexo. As 33 referências de enquadramento, incluindo cinco fundamentos anteriores a 2018, permanecem preservadas.

Preservam-se a [execução de 31/10](../../runs/2026-10-31/README.md), o seu manifesto e a fila histórica de 150. Os 192 não são uma quota de inclusão. O formulário está preparado; a avaliação integral ainda não foi realizada para todos os candidatos. As alterações desta iteração estão guardadas para auditoria.

Verificação sem rede: `python3 validate.py`. A validação verifica contagens, preservação, exportações, queries herdadas e integridade dos ficheiros; não certifica decisões clínicas ou de elegibilidade.

## Referências mantidas e propostas de exclusão

Todas as **192 referências permanecem na lista atual**, sem rótulo corrente de exclusão. As cinco referências antigas antes marcadas E1 foram clarificadas como enquadramento; `source_assistant_decision` e `source_criterion` preservam os rótulos históricos. O núcleo de estudos elegíveis continua por confirmar.

O [registo atual de exclusões propostas](exclusoes-propostas-fora-da-lista.csv) contém somente os **1 356 outros relatórios**; nenhum ID das 192 aparece nele. Juntam-se os 163 pendentes para reconciliar os 1 711 relatórios. Os 1 361 rótulos de exclusão da execução de 31/10 são históricos e incluem as cinco referências agora preservadas como contexto. Não foram alterados os resultados nem as queries antigas.
