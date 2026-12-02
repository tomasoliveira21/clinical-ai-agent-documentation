# Diagramas de sequência de outubro de 2026

Código PlantUML preparado em 31 de outubro de 2026. Os ficheiros 01–02 representam o desenho proposto na altura. Os ficheiros 03–04 documentam a implementação no commit `7f9bba4d2bd1a812b4a884037e15a97b3f6b8ed9`. O [diagrama em uso na dissertação](../../../docs/architecture/README.md) acompanha a implementação posterior.

## Ficheiros

| Código | Conteúdo | Estado |
| --- | --- | --- |
| `01-pre-consultation-planned.puml` | Módulo 1: resumo e perguntas antes da consulta, acesso a evidência, tempo e verificações | Planeado |
| `02-live-consultation-planned.puml` | Módulo 2: papéis A/B concorrentes, recuperação do histórico, reconciliação, regras e correções | Arquitetura planeada mais ampla que a PoC |
| `03-poc-replay-implemented.puml` | Replay de outubro, com guião, frases exatas, tarefas concorrentes, filtro temporal e alerta R01 | Implementado |
| `04-poc-fhir-export-implemented.puml` | Revisão, aprovação simulada ligada à versão e download de bytes FHIR imutáveis | Implementado |

Cada código tem uma pré-visualização `.svg` e `.png` com o mesmo nome. O SVG permite ampliar sem perder legibilidade. Os diagramas 03 e 04 documentam a demonstração de outubro. Os diagramas 01 e 02 preservam as propostas discutidas nessa reunião.

## Visual Paradigm Desktop

Estes são scripts `.puml`, não projetos nativos `.vpp`. A sintaxe foi validada e renderizada localmente; a importação na instalação concreta do Visual Paradigm não foi executada.

### Via documentada do Visual Paradigm

A [documentação oficial do AI Chatbot V2](https://video.visual-paradigm.com/video/edit-plantuml-sequence-diagrams-with-ai-chatbot/) descreve a importação de scripts de sequência PlantUML e a ação **Import to Visual Paradigm**, que os converte em modelos editáveis no Desktop.

1. Abrir o AI Chatbot integrado no ecossistema Visual Paradigm, quando disponível na tua edição/conta.
2. Colar o conteúdo de **um** ficheiro `.puml`, incluindo `@startuml` e `@enduml`.
3. Pedir a importação preservando participantes, mensagens, fragmentos `par`, `loop`, `alt`/`opt` e as indicações `PLANNED`/`IMPLEMENTED`.
4. Usar **Import to Visual Paradigm** para transferir o modelo para o Desktop.
5. Rever o resultado: a conversão por AI pode mudar conteúdo ou layout, mesmo quando o PlantUML original é válido.

O percurso exato e a disponibilidade das ações dependem da edição e integração instalada. Não se assume um comando universal `File > Import > PlantUML` no Desktop.

### Alternativa com plugin

O [plugin PlantUML-VP da NTUA](https://github.com/ntua/PlantUML-VP) declara suporte para importar/exportar diagramas de sequência no Desktop. Se já o usares, estes são os scripts de origem para importar. A instalação e a conversão dependem dessa extensão e da tua versão do Visual Paradigm; não foram testadas nesta entrega. Seguir a documentação do autor para a distribuição compatível.

### Pré-visualização sem conversão do modelo

O [VPasCode](https://www.visual-paradigm.com/features/vpascode/) aceita PlantUML diretamente para edição e renderização. Abrir ou colar o código nesse editor não é, por si só, importação de um modelo editável no Desktop. Os SVG/PNG incluídos também permitem apresentar os diagramas sem converter o modelo.

## Fidelidade ao projeto

- A/B são papéis lógicos; os diagramas não impõem modelos diferentes, microserviços ou bases de dados remotas.
- No diagrama 03, o utilizador avança frases escritas antecipadamente; não submete conversa clínica livre.
- A tarefa B da PoC filtra eventos e devolve notas ligadas; não interpreta semanticamente a prosa dessas notas.
- As correções da PoC são novas revisões em segmentos preparados. A decisão da regra continua delimitada a R01.
- O ator da PoC é um utilizador de demonstração, sem autenticação profissional.
- O export inclui aprovação simulada, sem receita ou assinatura clínica. JSON Schema foi usado em QA separada, não como chamada a um servidor FHIR em cada download.
- Os diagramas de implementação abstraem alguns ramos de erro e detalhes de UI. O código e os testes continuam a ser a referência para esses detalhes.

Fontes de implementação consultadas: `poc/consultation-replay/engine.py`, `server.py`, `fhir_export.py` e respetivos testes. Fontes de desenho: `research/architecture.md` e `research/evaluation.md`.

## Validação local

PlantUML **1.2026.9**, Java 21. Os quatro scripts passaram `-checkonly` e foram renderizados como SVG/PNG. Os quatro PNG foram inspecionados visualmente. Não há imagens de erro ou texto cortado; as mensagens têm largura de quebra ajustada para leitura. Importadores externos podem alterar o layout ou ignorar opções de estilo.

Para reproduzir com um JAR oficial PlantUML instalado localmente:

```sh
java -Djava.awt.headless=true -jar /caminho/plantuml.jar -charset UTF-8 -checkonly '*.puml'
java -Djava.awt.headless=true -jar /caminho/plantuml.jar -charset UTF-8 -tsvg '*.puml'
```
