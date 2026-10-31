# Pesquisa bibliográfica — 31 de outubro de 2026

**Pesquisa e triagem assistida entregues. Lista prioritária de 150 referências para o estudante: 84 já identificadas no repositório + 66 novas.** As 66 fichas P01–P64/S01–S02 estão todas nessa contagem. Os outros 18 candidatos já documentados também foram preservados.

A lista de 150 é uma **fila de trabalho**, não o número de estudos incluídos numa revisão sistemática final. Permanecem **205 outros relatórios retidos** no anexo; não foram excluídos por excederem a capacidade. Antes de fechar a revisão, é necessário decidir sobre esses candidatos ou declarar uma revisão técnica limitada por priorização. Não apresentar uma seleção prioritária como uma revisão sistemática exaustiva.

## Começar aqui

- [Folha de revisão Excel](outputs/prisma-2026-10-31/revisao-literatura-150.xlsx): 150 prioridades, outros retidos e propostas de exclusão. Preencher decisão, motivo, notas e estado do texto integral. Os campos do estudante estão em branco.
- [As 150 referências com resumos completos](revisao-150.csv), [RIS para Zotero](referencias-150.ris) e [BibTeX](referencias-150.bib).
- [Cobertura das 84 referências existentes](cobertura-referencias-existentes.csv): por referência, query temática, consulta dirigida e rota de preservação.
- [Registo completo](registo-completo.csv), [exclusões propostas](exclusoes-propostas.csv), [outros retidos](outros-retidos.csv), [relações entre versões](versoes-relacionadas.csv).
- [Métodos da pesquisa e limites](metodos-pesquisa.md), [critérios e formulário](criterios-e-avaliacao.md), [formulário de extração das 150](avaliacao-qualidade-150.csv).
- [Fluxo de identificação e triagem assistida](fluxo-prisma.png), [código Mermaid](fluxo-prisma.mmd), [contagens verificáveis](counts.json).

## Fontes e contagens reais

| Operação | Registos/relatórios |
| --- | ---: |
| PubMed, query temática completa | 225 |
| Europe PMC, query temática completa | 1 389 |
| arXiv, query temática completa | 159 |
| Entradas das três pesquisas completas | 1 773 |
| Candidatos previamente documentados no repositório | 84 |
| Entradas antes da deduplicação | 1 857 |
| Entradas duplicadas removidas | 146 |
| Relatórios distintos submetidos a triagem assistida | 1 711 |
| Propostas de exclusão do núcleo | 1,361 |
| Referências existentes mantidas como enquadramento | 28 |
| Candidatos retidos para confirmar elegibilidade | 322 |
| Fila prioritária para o estudante | 150 |
| Outros candidatos retidos fora dessa fila | 205 |
| Estudos finalmente incluídos após avaliação integral | **Por determinar** |

A fila prioritária contém **117 candidatos retidos, 28 referências de enquadramento e 5 referências antigas fora do período**, preservadas por já pertencerem ao trabalho. São 150 referências de trabalho, com papéis diferentes. As cinco fora do período também aparecem no registo de propostas de exclusão: estes ficheiros são vistas sobre o mesmo ID, não conjuntos a somar.

O Europe PMC sobrepõe-se ao PubMed e o arXiv contém versões de artigos publicados. São três interfaces de pesquisa, não três conjuntos independentes. As contagens são de **registos/relatórios**, não de estudos independentes. Foram sinalizadas 106 relações entre relatórios para evitar dupla contagem na síntese; nem todas são identidades de estudo confirmadas.

## Os papers antigos estão nas queries?

**Sim: os 84 candidatos constam das consultas dirigidas executadas**, por DOI, PMID ou título. As estratégias temáticas foram mantidas separadas dessas consultas de controlo.

- **26/84** tiveram correspondência nas pesquisas temáticas desta execução.
- **59/84** tiveram metadados recuperados pelas consultas dirigidas Europe PMC/arXiv.
- Considerando também Crossref e páginas oficiais ACL, NeurIPS, ICLR e PMLR, **84/84** tiveram confirmação atual de título/autoria numa rota de metadados ou página oficial. Isto não significa leitura integral. Os DOI candidatos de P15 e P58 devolveram 404 e foram retirados dos campos DOI das exportações, mantendo os artigos e as páginas ACL. Ver [correções bibliográficas](correcoes-bibliograficas.md).
- **84/84** continuam na lista prioritária, incluindo **66/66** P/S.

Uma consulta dirigida executada que devolve zero resultados não demonstra inexistência do artigo. Também não é um hit temático. Não se inseriram títulos desejados na query principal para fabricar cobertura. As [84 queries de controlo](known-lookup-queries.json) e as respostas estão guardadas.

## Exclusões aplicadas como propostas

A ordem é E1 período, E2 idioma comprovado, E3 tipo de publicação, E4 tarefa fora do recorte, E5 ausência de método/benchmark empírico elegível e E6 insuficiência após leitura integral. Nesta etapa houve **E1=6, E3=197 e E4=1158**. Não se atribuíram E2 por inferência a partir do idioma dos dados, nem E6 por falta de resumo/texto.

A triagem combina regras reproduzíveis de título/resumo com verificações do assistente sobre prioridades e casos de fronteira. Foram encontrados falsos negativos das regras e corrigidos, incluindo reconciliação de alergias, timelines multimodais/terapêuticas e avaliação de sínteses. Ver [auditoria](auditoria-fronteiras.csv), `audit_level`, `audit_correction`, scripts e snapshots de calibração. **Não houve dupla triagem humana independente nem validação completa das exclusões pelo estudante.** Os rótulos são propostas, não exclusões humanas definitivas.

## Cobertura e limitações de acesso

OpenAlex foi tentado: a pesquisa ampla indicou **18 370** resultados e descarregou **200** registos na primeira página, mas a paginação devolveu **HTTP 401**. A tentativa incompleta não foi adotada como uma quarta pesquisa completa e os seus 200 resultados parciais não foram misturados seletivamente com o corpus principal. Ficam preservados como piloto separado em `raw/openalex-0.gz`, `requests.jsonl` e `errors.jsonl`. O total da tentativa é divulgado, mas não significa 18 370 registos exportados ou triados. A indisponibilidade de paginação motivou a alteração da lista de fontes executáveis; não foi feito um corte por relevância para baixar o total.

Scopus, IEEE Xplore e ACM Digital Library **não tiveram pesquisas de base de dados executadas nesta ronda**. Páginas ACL/PMLR e metadados Crossref serviram para confirmação bibliográfica, não foram contabilizados como pesquisas temáticas exaustivas. Não foi executado citation chasing exaustivo. A indexação, sintaxe, campos e datas diferem entre fontes, e isso limita a equivalência das estratégias e a cobertura.

## Estado PRISMA

PRISMA orienta o **reporte do processo**; não é uma escala de qualidade dos artigos. A avaliação técnica está no formulário próprio. Este fluxo descreve identificação, deduplicação e triagem assistida. A recuperação integral, elegibilidade por texto completo e número final de estudos permanecem **não determinados**, em vez de receberem números inventados ou zero.

As 66 leituras pessoais comunicadas pelo estudante em 17/10 continuam registadas como informação anterior, sem inventar versão, secções ou datas efetivas de leitura. A presente execução recuperou metadados e verificou resumos, não declara leitura integral de 150 artigos. As notas antigas não foram apagadas nem reescritas.

## Reprodução e integridade

As queries exatas estão em [PubMed](pubmed-query.txt), [Europe PMC](europepmc-query.txt), [arXiv](arxiv-query.txt) e [protocolo congelado](protocol.json). `requests.jsonl` regista URLs, UTC, dimensão e SHA-256 de respostas descomprimidas. `raw/` conserva as páginas completas de resultados e XML. `source-entries.json`, `records.json`, `dedup-crosswalk.csv` e `screened-final.json` permitem seguir cada entrada até à decisão proposta.

Verificação local sem rede:

```sh
python3 validate.py
```

Os scripts de aquisição destinam-se a documentar/reproduzir a execução; uma nova pesquisa deve ter nova data/pasta. O repositório conserva as rondas de 17 e 20/10 como histórico. `freeze.py` documenta a construção inicial do protocolo; não o reexecutar para sobrescrever este snapshot. As estratégias são um desenvolvimento de pesquisa documentado, sem pré-registo. As alterações e limitações desta execução estão descritas em `metodos-pesquisa.md`.

Referências metodológicas: [PRISMA 2020](https://www.prisma-statement.org/prisma-2020), [fluxos PRISMA](https://www.prisma-statement.org/prisma-2020-flow-diagram) e [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z).
