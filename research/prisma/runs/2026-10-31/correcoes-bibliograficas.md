# Verificações de identidade bibliográfica — 31/10/2026

Os 84 candidatos existentes mantêm o seu código e lugar na fila de revisão. As correções abaixo não eliminam artigos nem alteram o relato de leitura pessoal.

| Código | Verificação | Tratamento atual |
| --- | --- | --- |
| P15 | O candidato `10.18653/v1/2022.lrec-1.117` devolveu HTTP 404 no Crossref e no resolvedor DOI. A página oficial ACL confirma título, quatro autores, ano, páginas e PDF, sem fornecer esse DOI nas meta tags. | Preservar o artigo por [URL oficial ACL](https://aclanthology.org/2022.lrec-1.117/). O identificador fica em `doi_candidate`; o campo DOI de RIS/BibTeX/CSV fica vazio para não o apresentar como confirmado. Uma falha de resolução não prova inexistência de qualquer DOI. |
| P58 | O candidato `10.18653/v1/2025.clinicalnlp-1.6` devolveu HTTP 404 nas mesmas duas rotas. A página ACL confirma título, oito autores, ano e páginas. | Preservar por [URL oficial ACL](https://aclanthology.org/2025.clinicalnlp-1.6/), com o mesmo tratamento de DOI candidato. |
| P09 | O URL abreviado antigo não contém o hash completo do artigo. O registo anterior já tinha o PDF com hash completo; a página oficial completa foi recuperada nesta ronda. | A exportação usa a [página NeurIPS correta](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html), com autores e ano das meta tags oficiais. |
| P47 | A extração inicial do título a partir de Markdown tinha capturado o rótulo “Identifier and full reference”. A query dirigida usou o DOI, por isso não foi afetada. | Título corrigido para *HELIOT: LLM-Based CDSS for adverse drug reaction management*, confirmado no Crossref. Relacionar preprint e artigo final sem assumir experiências idênticas. |
| INV004-TEMPORAL | A extração de Markdown capturou inicialmente o título da tese no documento de investigação. A query dirigida usou o ID arXiv. | A exportação usa o título do artigo confirmado pelo ID arXiv: *Text Knows What, Tables Know When: Clinical Timeline Reconstruction via Retrieval-Augmented Multimodal Alignment*. |
| P48 | O URL original apontava para preprint, enquanto o registo preferencial já identificava um artigo final por DOI. | A ligação da exportação aponta para o DOI do relatório escolhido. As versões continuam relacionadas em vez de serem tratadas como estudos independentes. |

Os identificadores e URLs antigos continuam preservados em `known-references.json` e `source-entries.json`; a nova vista bibliográfica está em `revisao-150.csv`. As respostas de páginas oficiais, pedidos, falhas de resolução e hashes estão em `raw/`, `requests.jsonl` e `errors.jsonl`. As notas históricas não foram usadas para inventar novos hits temáticos.
