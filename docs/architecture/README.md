# Arquitetura dos dois módulos

Dois diagramas distintos, gerados e inspecionados visualmente em **30 de outubro de 2026**, a partir do checkout de `tomasoliveira21/clinical-ai-agent`, commit `a8c13536f86e3fb9893b72548805ab9ade5e0617`. A análise incluiu os ficheiros atuais do repositório em `/Users/tomasoliveira21/Desktop/Tese/clinical-ai-agent`; as cópias de trabalho existentes na pasta de colaboração não foram tomadas como a versão atual.

**Estado real:** os dois módulos são uma arquitetura lógica **planeada**. A implementação existente é a PoC local RDF/SPARQL. O desenho não demonstra que existam um backend, uma aplicação web, um modelo em execução ou integrações clínicas. Os diagramas estão em inglês e esta documentação em PT-PT, seguindo a convenção atual do projeto.

## Diagramas e ficheiros

| Ficheiro | Conteúdo |
| --- | --- |
| [Módulo 1 — SVG](module-1-pre-consultation/architecture.svg) / [PNG](module-1-pre-consultation/architecture.png) | Resumo e perguntas antes da consulta, opcional |
| [Módulo 2 — SVG](module-2-live-consultation/architecture.svg) / [PNG](module-2-live-consultation/architecture.png) | Apoio durante a consulta, agents concorrentes, revisão e exportação |
| [architecture.py](architecture.py) | Gerador dos dois diagramas e validações geométricas |
| [architecture.svg](architecture.svg) / [architecture.png](architecture.png) | Cópias idênticas do módulo 1, para manter os nomes pedidos; o módulo 2 tem ficheiros próprios acima |
| [sources.json](sources.json) | Commit analisado e SHA-256 dos ficheiros de evidência |
| [validation.json](validation.json) | Componentes, fluxos direcionais, coordenadas, hashes SVG e verificações do gerador |

![Módulo 1](module-1-pre-consultation/architecture.png)

![Módulo 2](module-2-live-consultation/architecture.png)

O PNG do módulo 1 tem **4110 × 2175 px**; o do módulo 2, **4500 × 2835 px**, com escala predefinida de 1,5. O SVG permite ampliar sem perda de qualidade.

## Leitura e escolha visual

O desenho segue a organização da referência AWS: fundo branco, fluxo horizontal, caixas por responsabilidade, símbolos por categoria, ligações ortogonais e cores consistentes. Os contornos tracejados marcam componentes/fronteiras planeados; o quadro verde de contorno contínuo identifica a PoC existente e separada. Laranja identifica processamento e correções, roxo retrieval/dados estruturados, verde documentos/fontes, rosa verificações e azul interface/proveniência/exportação.

Não existem serviços AWS selecionados no repositório. Os símbolos são vetores genéricos originais (pessoa, aplicação, documento, dados, retrieval, agente, relógio e regras), incluídos no gerador. Usar Lambda, S3, Bedrock, RDS, Regions, VPCs ou Subnets sugeriria tecnologias e fronteiras que não estão documentadas. A fronteira exterior representa a **aplicação lógica proposta**, não uma rede cloud. A PoC aparece em ambos os diagramas apenas como evidência de viabilidade, sem ligação operacional aos módulos.

Foi escolhida geração direta de **SVG com Python e rasterização com librsvg** em vez de `diagrams`/Graphviz: o projeto não tem serviços cloud a mapear e as rotas explícitas permitem controlar os percursos de correção, a legibilidade e os cruzamentos. O gerador usa apenas a biblioteca standard de Python; não requer downloads de ícones nem acesso à rede. As coordenadas são explícitas para manter o layout estável. Alterações à topologia exigem atualizar as funções do gerador.

## Componentes e evidência

As ligações seguintes são relativas ao repositório de destino. Os hashes da revisão analisada estão em `sources.json`.

| Componente / tecnologia | Estado | Evidência e limites |
| --- | --- | --- |
| Janela pré-consulta, contexto do doente, resumo e Q&A | Planeado | [Arquitetura: módulo 1](../../research/architecture.md); [decisões da reunião](../meetings/2026-10-30-status.md). Não exige iniciar a consulta |
| Coordenação, agent A da consulta e agent B do histórico | Planeado | [Arquitetura: módulo 2 e coordenação](../../research/architecture.md). Papéis lógicos concorrentes; podem partilhar o mesmo modelo/processo |
| Replay de diálogo PT-PT; áudio sintético e transcrição | Planeado; áudio em etapa posterior | [Ordem de implementação](../../research/architecture.md). Não existe serviço ASR escolhido |
| Retrieval de notas, eventos e fontes regulamentares | Planeado | [RAG híbrido](../../research/architecture.md). Sem motor, embeddings, vector database ou fornecedor de LLM selecionados |
| Corpus de eventos Synthea e notas PT-PT | Planeado | [Datasets](../../research/datasets.md), [cenários V01–V03](../../research/clinical-scenarios/README.md). Os cenários são histórias escritas e ainda não instanciadas em Synthea |
| NHS | Referência documental | Referência de organização das notas; não é uma integração de dados de doentes nem um endpoint em runtime |
| Estado temporal e combinação das fontes | Planeado nos módulos | [Arquitetura](../../research/architecture.md). Separar tempo efetivo e disponibilidade; limitar ao doente; preservar contradições e revisões |
| Regras delimitadas e fontes PT versionadas | Especificação/documentação existente; execução planeada | [Fontes farmacológicas](../../research/pharmacological-sources.md) e [investigação 002](../../research/investigations/002-semantic-medication-sources.md). Revisão médica/farmacêutica independente pendente |
| Painel, revisão médica e proveniência | Planeado | [Coordenação](../../research/architecture.md). Corrigir, recalcular, retirar alertas sem suporte e registar a decisão |
| Exportador HL7 | Planeado | [Exportação proposta](../../research/architecture.md). FHIR R4/JSON é proposta; destinatário, versão/perfil final e armazenamento por definir |
| Python, RDFLib 7.2.1, JSON, Turtle, SPARQL | Implementado apenas na PoC local | [PoC](../../poc/rdf-sparql/README.md), [código](../../poc/rdf-sparql/build_pilot.py), [consulta](../../poc/rdf-sparql/as_of_medication.sparql), [resultados](../../poc/rdf-sparql/results.json) e [dependências](../../poc/rdf-sparql/requirements.txt) |
| Python / SQL e RDF / SPARQL nos módulos | Alternativas propostas | A PoC compara filtros Python e SPARQL sobre os mesmos factos. Não há SQL implementado nesta PoC, nem triplestore remoto, nem inferência OWL |

Os 9 factos, 4 doentes fictícios, 87 triplos e 6/6 verificações são valores do código e `results.json` da PoC. Não são resultados clínicos nem experiências com um LLM. A PoC não foi alterada nem reexecutada para desenhar estes diagramas.

## Fluxos

### Módulo 1 — pré-consulta

1. O médico seleciona o doente sintético e pede um resumo ou coloca uma pergunta.
2. O contexto de doente e data de corte restringe o retrieval de passagens e eventos. As setas que partem das fontes representam a evidência devolvida; não representam uma escrita nos dados.
3. A interpretação temporal reconstrói o estado documentado; as verificações usam o conjunto delimitado de regras revistas e secções regulamentares.
4. Se faltar contexto, o fluxo regressa ao retrieval. A resposta apresenta datas, fontes e incertezas ao médico.

Este percurso reutiliza capacidades planeadas para o módulo principal. Não é um requisito para iniciar o módulo 2 e não recebe áudio da consulta.

### Módulo 2 — durante a consulta

1. O coordenador inicia o contexto do episódio e recebe segmentos sintéticos disponíveis. O agent A extrai afirmações e plano; o agent B pode pré-carregar o histórico e recebe depois os tópicos de A. A ligação A → B não implica esperar que A termine toda a consulta.
2. Ambos alimentam a combinação temporal por doente, episódio e revisão. Cada atualização utiliza a evidência disponível, mantendo um estado pendente quando necessário.
3. As verificações recebem estado e regras/evidência PT. Um predicado em falta origina novo retrieval. O painel mostra resultados progressivos com fontes e incerteza.
4. O médico corrige factos ou altera o plano; a seta laranja regressa à combinação temporal e força nova verificação, incluindo retirada de alertas desatualizados. O registo de revisão mantém a proveniência das alterações.
5. Só a revisão explicitamente aprovada segue para o exportador. O ficheiro JSON FHIR é uma proposta de demonstração local; não há ligação a um sistema hospitalar representada.

As etiquetas são contratos de informação: contexto, segmentos, afirmações, evidência, estado, regras, revisão e documento JSON. **HTTP, REST, WebSocket, SQL remoto e mensagens de broker não estão definidos** nos módulos; não foram atribuídos como protocolos reais. O detalhe dos identificadores e das revisões está na arquitetura fonte. As fontes regulamentares representam snapshots versionados a preparar, não pedidos livres à Web em runtime. Os labels/respostas de avaliação não entram no retrieval.

## Infraestrutura e fronteiras

Não foram encontrados frontend/backend de produto, API publicada, autenticação, fila, event bus, servidor de base de dados, infraestrutura como código, imagem de deployment ou serviços cloud configurados. Existem scripts de investigação e a PoC local. Não se escolheu uma stack em nome do projeto. As caixas lógicas não obrigam a microserviços, vários LLMs, bases de dados distintas ou Kubernetes.

## Regenerar

Requisitos: Python 3.10+ e `rsvg-convert` (librsvg). A execução original usou `rsvg-convert 2.58.4`. Para instalar o rasterizador, usar `brew install librsvg` em macOS ou `apt install librsvg2-bin` em Debian/Ubuntu.

Na raiz do repositório:

```sh
python3 docs/architecture/architecture.py
```

Para auditar novamente as fontes atuais e atualizar `sources.json`:

```sh
python3 docs/architecture/architecture.py --repo .
```

Para aumentar a resolução e usar uma pasta de saída distinta:

```sh
python3 docs/architecture/architecture.py --scale 2 --output /tmp/clinical-architecture
```

Os SVG não dependem da escala do PNG. Sem `--repo`, o gerador preserva o inventário de fontes anterior. Gerar os desenhos não reinspeciona semanticamente a arquitetura: depois de uma alteração no produto, rever primeiro a evidência, atualizar os componentes e as rotas em `module_one()` / `module_two()`, regenerar e confirmar visualmente os resultados. `--repo` exige os ficheiros de evidência e um checkout Git válido; não altera as fontes.

## Validação

O gerador verifica IDs de componentes, percursos ortogonais, origem/destino sobre o contorno correto e ausência de percursos pelo corpo de componentes alheios; analisa os SVG como XML e exige sucesso da rasterização PNG. `validation.json` regista os fluxos e checks. Estas verificações não substituem a revisão semântica ou visual.

Nesta entrega foram comparados os componentes com as fontes do repositório, revistas as direções das ligações e inspecionados ambos os PNG, incluindo tipografia, legendas, limites e laços de correção. Foram ajustados os espaços nos cabeçalhos e as notas inferiores e eliminados os cruzamentos de setas de dados. O resultado representa fielmente o estado documentado; não constitui validação clínica ou confirmação de uma arquitetura em produção.
