# Arquitetura da aplicação

O diagrama representa o **módulo 2**, que acompanha a consulta e reconstrói o estado documentado da medicação e das alergias. Foi adotado como arquitetura de trabalho para a dissertação a partir da implementação em `f59bd42`. A revisão médica e a apresentação das fontes fazem parte do percurso.

![Arquitetura durante a consulta, com modelos locais e acesso pelo Cloudflare Tunnel](module-2-live-consultation/implemented-architecture.png)

[SVG editável](module-2-live-consultation/implemented-architecture.svg) · [PNG em alta resolução](module-2-live-consultation/implemented-architecture.png) · [Exemplo em SVG](module-2-live-consultation/exemplo-omeprazol.svg) · [Descrição técnica](../../research/architecture.md) · [Execução e resultados](../../poc/consultation-replay/README.md)

A fronteira tracejada agrupa os componentes que correm na máquina local. O Cloudflare Tunnel encaminha pedidos HTTPS para a instância de demonstração. O tratamento do áudio, os modelos e o SQLite correm no Mac. A ligação tracejada para OWL identifica uma experiência separada da consulta. A seta de regresso do SQLite mostra como as consultas revistas alimentam o histórico em visitas posteriores.

## Como regenerar o diagrama

O [gerador do diagrama atual](module-2-live-consultation/generate.py) desenha o SVG em Python, com ícones incorporados e posições definidas no próprio ficheiro. O `rsvg-convert`, do librsvg, gera o PNG a 2×. A rasterização usa as fontes disponíveis no sistema, com preferência por Avenir Next.

Com Python 3 e librsvg instalados, correr na raiz do repositório.

```sh
python3 docs/architecture/module-2-live-consultation/generate.py
```

O comando atualiza `implemented-architecture.svg`, `implemented-architecture.png` e `exemplo-omeprazol.svg`. Para alterar a versão que será regenerada, editar o gerador.

## Desenhos de outubro de 2026

O desenho de [pré-consulta](module-1-pre-consultation/architecture.png) e o [desenho inicial do módulo 2](module-2-live-consultation/architecture.png) registam as alternativas discutidas em outubro. Os nomes `architecture.svg` e `architecture.png` da raiz desta pasta pertencem ao desenho de pré-consulta. O [gerador original](architecture.py), as [fontes](sources.json) e as [validações](validation.json) documentam esses desenhos históricos. As decisões atuais estão na [descrição técnica](../../research/architecture.md).
