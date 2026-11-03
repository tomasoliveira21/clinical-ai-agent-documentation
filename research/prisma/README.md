# Estado da arte e PRISMA

Atualizado em **03/11/2026**. Começa pela **[análise PRISMA consolidada](reviews/2026-11-03/analise-prisma.md)**: método, fluxo, critérios, motivos por artigo e limites da auditoria.

## Material atual

- **[Folha das 192 referências](reviews/2026-11-03/outputs/review-2026-11-03/referencias-revisao.xlsx)**, com as referências preservadas e os campos pessoais intactos; [CSV](reviews/2026-11-03/referencias-192.csv), [RIS](reviews/2026-11-03/referencias-192.ris) e [BibTeX](reviews/2026-11-03/referencias-192.bib).
- **[Exclusões auditadas por artigo](reviews/2026-11-03/exclusoes-auditadas-fora-da-lista.csv)**: 1104 registos fora da lista, com critério principal, motivo específico, fonte e alcance da consulta.
- [Todas as 1711 decisões](reviews/2026-11-03/decisoes-todos-registos.csv), [núcleo elegível](reviews/2026-11-03/incluidos-nucleo.csv), [enquadramento preservado](reviews/2026-11-03/enquadramento-preservado.csv) e [textos não recuperados](reviews/2026-11-03/nao-recuperados.csv).
- [Texto-base do capítulo](../state-of-art/capitulo-estado-da-arte.md) e [matriz expositiva](../state-of-art/matriz-comparativa.md), ainda para redação crítica.

As **192 referências de trabalho** incluem todos os 84 candidatos anteriores e todas as 66 fichas P/S. Mantêm-se **131 no núcleo, 42 de contexto e 19 sem versão integral recuperada**. Nenhuma foi removida da lista. A preservação bibliográfica e a contagem PRISMA são distintas: não se excluíram estudos elegíveis para atingir 192.

## Método e PRISMA

<a id="review-protocol"></a>
<a id="search-strategy"></a>
<a id="prisma-selection-flow"></a>

A auditoria assistida de elegibilidade está consolidada, sem casos disponíveis por adjudicar. O resultado é **340 registos elegíveis, correspondentes a 313 grupos de contribuição após confirmar relações de versões**. Não significa 340 textos editoriais finais lidos integralmente nem 313 amostras independentes. A consulta foi dirigida a tarefa, dados, método e avaliação, com suplementos quando necessários; não houve dupla triagem humana independente. A síntese crítica escrita e a validação pessoal do estudante continuam separadas desta seleção.

1. **Pesquisa por query:** PubMed 225 + Europe PMC 1389 + arXiv 159 = 1773 entradas temáticas. Acrescentaram-se 84 referências anteriores por rota dirigida, com as queries e respostas arquivadas.
2. **Junção:** 1773 entradas temáticas originaram 1653 registos distintos. Das 84 referências anteriores, 26 já estavam nessa união e 58 foram acrescentadas. Total: **1857 entradas − 146 sobreposições = 1711 registos**. As relações preprint/artigo foram tratadas separadamente.
3. **Critérios sobre os outputs:** 1012 ficaram fora do núcleo na triagem (1005 exclusões e 7 referências de contexto preservadas). Procurou-se relatório/versão para 699 registos; **225 não foram recuperados** e 474 tiveram versão primária apreciada. Destes, 134 ficaram fora do núcleo (99 exclusões e 35 de contexto preservados), restando 340.
4. **Reconciliação:** **1711 = 1104 exclusões fora da lista + 42 de contexto preservadas + 225 não recuperados + 340 no núcleo**. Os não recuperados não receberam E6 por falta de acesso. Os motivos por artigo são rastreáveis no catálogo.

- [Diagrama atualizado](reviews/2026-11-03/fluxo-prisma.png) e [fonte editável](reviews/2026-11-03/fluxo-prisma.mmd)
- [Queries, limites e métodos executados](runs/2026-10-31/metodos-pesquisa.md), [critérios C1–C6/E1–E6](runs/2026-10-31/criterios-e-avaliacao.md)
- [Auditoria das fontes e das 84 referências conhecidas](reviews/2026-11-03/search-provenance-audit.md)
- [Contagens](reviews/2026-11-03/counts.json), [verificações](reviews/2026-11-03/validation.json) e [índice de evidência](reviews/2026-11-03/evidence-index.json)

## Leitura e síntese

<a id="paper-route-register"></a>
<a id="screening-log"></a>
<a id="student-reading-log"></a>
<a id="evidence-synthesis"></a>
<a id="work-plan"></a>

Usar os campos pessoais da folha para a leitura e decisão do estudante. As 66 leituras anteriormente comunicadas mantêm-se no [registo de leitura](../papers/reading-register.md); não se inferem novas leituras da auditoria assistida. O [formulário de extração/avaliação](reviews/2026-11-02/extracao-e-avaliacao.csv) continua disponível para aprofundar a síntese por tarefa, dados, método, comparação, referência, resultados e limites. A seleção consolidada não substitui a avaliação crítica dos resultados nem valida clinicamente o PoC.

## Histórico e auditoria

<a id="search-execution-log"></a>
<a id="direct-execution-on-17-october-2026"></a>
<a id="pubmed-pilot"></a>

- [Auditoria consolidada de 03/11](reviews/2026-11-03/README.md)
- [Revisão de 02/11](reviews/2026-11-02/README.md): preservada como estado anterior, incluindo as propostas que foram reavaliadas
- [Execução de 31/10 e fila histórica de 150](runs/2026-10-31/README.md): queries e respostas brutas inalteradas
- [Desenvolvimento de queries de 20/10](query-development/2026-10-20/README.md), [execução de 17/10](runs/2026-10-17/README.md) e [guia anterior](historical-guide-2026-10-31.md)

Não somar conjuntos históricos sobrepostos. OpenAlex teve um piloto incompleto, sem registos importados nesta união; Scopus, IEEE Xplore e ACM não tiveram pesquisa de base executada. Os 225 textos não recuperados, a cobertura das fontes e a auditoria assistida limitam as conclusões.
