# Investigação da tese — evidence-grounded clinical agent

**Título de trabalho:** An Evidence-Grounded Clinical Agent for Real-Time Medication and Allergy Tracking

A dissertação segue o **módulo 2**, implementado em `poc/consultation-replay`. O agente cruza a conversa e o histórico sintético do utente para reconstruir o estado documentado da medicação e das alergias. O médico pode ver as fontes, rever dúvidas e contradições e corrigir o registo. A [arquitetura adotada](docs/architecture/README.md), as [perguntas de investigação](research/problem-statement.md) e o [plano de avaliação](research/evaluation.md) descrevem o trabalho atual. A [formalização submetida](docs/proposal/accepted-formalization.md) conserva o título e os objetivos originais.

## Convenção de língua

- **Documentação do projeto:** português de Portugal, mantendo os termos técnicos em inglês, como RAG, agent, retrieval, temporal reasoning, baseline, dataset e benchmark.
- **Diagramas e gráficos:** em inglês para reutilização na dissertação. O [diagrama de trabalho adotado](docs/architecture/README.md) está em português de Portugal.
- **Resumos dos papers e referenciais:** manter como estão, na língua em que já se encontram. Novas fichas seguem o idioma e o template da coleção existente. Preservar títulos, citações, identificadores e conteúdo das fontes. Os documentos do projeto que descrevem a seleção e utilização dessas fontes, como `research/pharmacological-sources.md`, seguem a convenção PT-PT da documentação.
- **Exemplos clínicos:** manter as notas e os diálogos PT-PT previstos para o protótipo. Código, nomes de ficheiros e identificadores técnicos mantêm a forma existente.

## Últimas decisões dos orientadores

Na [reunião de 18 de novembro de 2026](docs/meetings/2026-11-18-status.md), a orientação foi consolidar e avaliar o módulo 2, explorar RDF/SPARQL e OWL numa questão concreta e deixar as regras farmacológicas para trabalho futuro. Ivo confirmou que o ajuste à proposta aprovada dispensa nova submissão. A escolha de avaliar recuperação por classe e acesso às fontes de conflitos está documentada no [guia técnico](poc/consultation-replay/README.md#rdf-sparql-e-owl).

As próximas prioridades são o **abstract**, com prazo referido para o início de dezembro, a disponibilização de uma ligação para demonstração e a escrita do estado da arte para a submissão referida para janeiro. Christophe pretende sondar contactos clínicos nos encontros mencionados para 3 e 4 de dezembro. A participação de revisores e os critérios de avaliação precisam de concretização.

Começar pelo [registo da reunião de 18/11, tarefas e pontos abertos](docs/meetings/2026-11-18-status.md), pela [transcrição integral](docs/meetings/sources/2026-11-18-transcricao.md) e pelo [índice de reuniões](docs/meetings/README.md). O [registo de 03/11](docs/meetings/2026-11-03-status.md) documenta a prioridade do módulo 2, o registo clínico final e a conversa natural. A [formalização submetida](docs/proposal/accepted-formalization.md) conserva o texto de referência. A [arquitetura](research/architecture.md), os [cenários](research/clinical-scenarios/README.md) e a [PoC por áudio](poc/consultation-replay/README.md) documentam a base de trabalho.

**Configuração de trabalho de 2 de dezembro.** Captação por áudio ou texto, Whisper large-v3-turbo, pyannote e CAM++ via Sherpa-ONNX, e Qwen 2.5 7B em MLX. Na extração clínica, um [catálogo SNOMED CT](poc/consultation-replay/terminology.py) de cinco conceitos de sintomas liga as menções da conversa ao registo e à exportação FHIR. O RAG híbrido recupera até seis notas do histórico filtrado por SPARQL. O estado é calculado em Python, revisto pelo médico, guardado em SQLite e exportável em FHIR ou RDF. A demonstração corre localmente e pode ser acedida por Cloudflare Tunnel. Os resultados disponíveis são de desenvolvimento, com revisão clínica independente por concluir. [Execução e resultados](poc/consultation-replay/README.md)

## Provas de conceito e testes experimentais

Todos os pilotos, testes experimentais e novas provas de conceito ficam em **[`poc/`](poc/README.md)**, numa pasta própria por PoC. A [PoC RDF/SPARQL](poc/rdf-sparql/README.md) inclui os scripts, dados sintéticos, verificações e grafo do piloto. `research/` mantém a investigação e os protocolos, com links para as experiências executadas.

## Workflow atual de investigação

Atualização de **3 de novembro de 2026**. A revisão usa queries diretas em PubMed, Europe PMC e arXiv, complementadas por referências anteriores. A [análise PRISMA consolidada](research/prisma/reviews/2026-11-03/analise-prisma.md) documenta as fontes, a junção e os motivos por artigo. O [guia da revisão](research/prisma/README.md) é a entrada operacional atual.

O repositório contém referências exploratórias e notas de investigação AI-assisted. A sua existência e as contagens de resultados não demonstram leitura pessoal pelo estudante. Essas afirmações exigem registos de leitura e elegibilidade confirmados pelo estudante; não se infere um total de leituras a partir dos resultados de pesquisa. A elegibilidade assistida está consolidada: 340 registos no núcleo, em 313 grupos de contribuição após confirmar versões, e 225 registos sem versão integral recuperada. A lista de 192 referências mantém-se preservada; a redação crítica continua a ser um trabalho distinto da seleção. A [auditoria de leitura e contagens](research/prisma/audits/2026-10-17/README.md) regista a indicação do estudante para as 66 fichas, reconcilia a tabela de 46 verificações dirigidas, identifica problemas nas razões de exclusão e liga versões de publicações.

## Por onde começar

1. Ler o [âmbito revisto e as perguntas de investigação](research/problem-statement.md).
2. Seguir o [guia de pesquisa direta e revisão](research/prisma/README.md): queries executadas, fluxo consolidado, razões por artigo, versões e registo separado de leitura pessoal.
3. Usar a [síntese comparativa de outubro](research/investigations/004-approved-scope-and-comparative-synthesis.md) como referência de literatura e o [plano atual](research/evaluation.md) para as comparações da dissertação.
4. Consultar os [dados sintéticos](research/datasets.md) e o [modelo de informação](research/design-considerations.md). O [piloto RDF/SPARQL de outubro](poc/rdf-sparql/README.md) documenta a experiência inicial.
5. Rever os [casos de desenvolvimento e o plano de avaliação](research/evaluation.md) e preparar referências verificadas de forma independente para os testes finais.

A [execução direta de 17 de outubro](research/prisma/runs/2026-10-17/README.md) exportou 2509 registos PubMed, gerou propostas automáticas de triagem identificadas como tal e registou tentativas de recuperação das fontes originais públicas. São operações automáticas, não leituras do estudante. O piloto anterior verificou a recuperação de referências específicas. Um pequeno piloto estruturado/RDF devolveu factos e proveniência equivalentes. As investigações de dados e fontes PT apoiam decisões de viabilidade. A auditoria assistida de seleção atual está em [03/11](research/prisma/reviews/2026-11-03/README.md); não se transferem as contagens da execução de 17/10 para essa revisão. A escrita crítica, a revisão independente dos casos, o corpus final e as comparações medidas de modelos continuam por concluir.

## Organização do repositório

| Localização | Função |
| --- | --- |
| `docs/proposal/` | Formalização submetida e proposta inicial |
| `docs/meetings/` | Decisões comunicadas pelos orientadores, limites da transcrição parcial e prioridades de validação |
| `docs/architecture/` / `research/architecture.md` | Diagrama adotado e descrição técnica do módulo 2 |
| `research/prisma/README.md` | Workflow de pesquisa direta, evidência de execução, seleção e registos de leitura |
| `research/literature.md` / `research/papers/` | Inventário exploratório e notas AI-assisted, com limites de acesso/verificação |
| `research/investigations/` | Investigações delimitadas de âmbito, dados e recursos PT, ligadas às fontes |
| `poc/` | Pilotos, testes experimentais e provas de conceito reproduzíveis; uma pasta por PoC |
| `research/` | Problema, escolhas de representação e protocolo experimental |
| `research/prisma/runs/2026-10-17/` | Metadados originais, queries, hashes, propostas automáticas, recuperação e verificações dirigidas |
| `research/prisma/provenance.md` | Recuperação por Git dos inputs históricos removidos; sem dependência ativa |

As publicações relevantes continuam candidatas independentemente da ferramenta de descoberta. Os totais automáticos históricos não são transferidos para a revisão atual nem apresentados como papers lidos. Não existe obrigação de avaliar toda a coleção exploratória antiga; cada registo admitido num processo formal de seleção declarado continua a exigir uma decisão explícita. A [nota de proveniência](research/prisma/provenance.md) documenta a remoção dos inputs obsoletos e a recuperação por Git.

A execução em fontes diretas acrescenta evidência de investigação sem alterar o estado de leitura pessoal. Os payloads Elicit obsoletos foram removidos do checkout ativo e continuam recuperáveis por Git. A preparação PRISMA não acrescentou corpora externos de doentes. As experiências posteriores com modelos locais estão identificadas separadamente na PoC. Os nove factos de exemplo criados para o piloto RDF/SPARQL estão disponíveis como reconstrução documentada. A formalização original, a proposta inicial e o template de dissertação separado mantêm-se.

Autor: Tomás Oliveira
