# XLSX das 192 referências — 03/11/2026

Estado: **PASSOU**. O ficheiro foi importado do XLSX existente e editado com `@oai/artifact-tool`; o original não foi alterado. Só existe um XLSX de saída, no caminho de release solicitado.

- 192 IDs na mesma ordem, 84 códigos existentes, 131 recomendações de núcleo, 42 de contexto e 19 não recuperadas. Nenhuma referência protegida recebeu rótulo de exclusão.
- Campos do estudante F/G/H/O, respetivas fórmulas e validações preservados literalmente. A recomendação e o estado do assistente ficam em E/I/M/N; a nota A5 explica essa separação.
- Fórmulas B4/F4/I4 preservadas e recalculadas: **192 / 84 / 0**. A pesquisa de erros do Artifact Tool e a inspeção dos resultados nativos não encontraram erros de fórmula.
- 18 verificações nativas passaram: folha, IDs/ordem, códigos, campos humanos, fórmulas/resultados, congelamento de duas colunas e sete linhas, validações, tabela `ReferencesForReview`, cabeçalhos sincronizados, estilo, filtros e larguras/estilos preservados.
- Filtros ativados na tabela existente. Os nomes originais das colunas da tabela foram mantidos, pois a API não sincroniza renomeações de células de cabeçalho com `tableColumns`; a nota A5 identifica a função atual de cada coluna do assistente.
- Apenas as alturas das linhas de dados editadas foram ajustadas, com autofit e seis pontos adicionais para evitar texto junto ao limite inferior. Larguras, fontes, cores e alturas do título/cabeçalhos preservadas.
- Revisão visual pelo assistente: topo A1:I12, meio E98:I103, fim E194:I199, estado/versão J164:O169 e versões de autor I63:O63 / I68:O68. Não foi observado texto cortado nas vistas revistas; o relatório de inspeção exportado não contém avisos/erros.
- R1699 e R0756 declaram em M e I que foi avaliada a versão de autor e que o corpo editorial não foi consultado. K preserva o DOI editorial e L aponta para o arXiv consultado. O estado humano em O permanece intacto.

O readback importou o XLSX exportado e confirmou as 192 recomendações contra o JSON final, o hash do JSON usado e o hash inalterado do original. As verificações de fórmulas usam Artifact Tool e OpenXML; Microsoft Excel não foi invocado.

## Ficheiros de suporte

- `builder.mjs`: único builder JS, com modos de inspeção, edição e readback.
- `artifact-qa.json`: contadores, mapeamento das linhas e verificações em memória.
- `native-qa.json`: 18 controlos do XLSX exportado, hashes e preservação de estilos/larguras.
- `exported-readback-qa.json`: importação do resultado, concordância com JSON e limites das versões de autor.
- `change-log.json`: 627 alterações autorizadas de conteúdo, identificadas por célula.
- `final-*.png`: vistas usadas na revisão visual.

SHA-256 do original: `af5ea10d2f2fb24780d393facb9dd41588efab96283c370c57e772e151a32b12`.

SHA-256 do XLSX final: `41c53fac88731842800a26673302289f0a8370b5534c67036235560ed032c9c1`.
