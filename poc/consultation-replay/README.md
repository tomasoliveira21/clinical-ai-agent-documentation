# An Evidence-Grounded Clinical Agent for Real-Time Medication and Allergy Tracking

## Âmbito da aplicação

O módulo 2 acompanha a consulta à medida que decorre. Organiza a conversa e combina a informação sobre medicação e alergias com o histórico do utente. O médico consulta as fontes e pode corrigir a transcrição ou o registo. As decisões que o médico menciona ficam documentadas na fala de origem.

A pergunta da dissertação é se conseguimos reconstruir o estado documentado da medicação e das alergias numa dada data e indicar as fontes que o sustentam. O âmbito segue a [reunião de 18 de novembro](../../docs/meetings/2026-11-18-status.md). As regras farmacológicas para alertas de interação, as sugestões de prescrição e a verificação de medicamentos no SNS ficam para trabalho futuro.

[Diagrama da arquitetura](../../docs/architecture/README.md) · [Percurso técnico](../../research/architecture.md) · [Plano de avaliação da dissertação](../../research/evaluation.md)

## Percurso da consulta

1. O microfone capta a conversa em blocos de 12 segundos. O Whisper large-v3-turbo transcreve localmente e o Qwen 2.5 7B Instruct filtra a informação clínica. Sherpa-ONNX executa pyannote para detetar turnos de fala e CAM++ para comparar vozes entre blocos. O Qwen infere o papel de médico ou utente pelo contexto de cada voz, com uma fala de suporte. Os segmentos ambíguos ficam por confirmar na interface e podem ser corrigidos.
2. O SPARQL seleciona os registos de medicação e alergias do utente pela data do acontecimento e pela data em que ficaram disponíveis. O RAG combina pesquisa por palavras e por menções explícitas com similaridade vetorial entre a conversa recente e as notas elegíveis. Os vetores são obtidos localmente a partir do Qwen instalado. O modelo recebe até seis notas como contexto. Cada extração da conversa continua a exigir uma citação exata da transcrição.
3. Os registos em JSON conservam o utente, a data clínica, a data de disponibilidade, a referência de origem e as revisões. Na extração de áudio, o estado é associado ao momento em que a declaração foi ouvida. A expressão literal «desde 2024» fica também guardada com precisão de ano. A data da fala continua a ordenar os relatos. A data referida fica guardada e o cálculo do estado usa o momento em que o relato ficou disponível.
4. O algoritmo acompanha a toma referida, as suspensões, as alergias e as dúvidas. Assinala relatos contraditórios e revê o estado quando recebe uma correção explícita. Uma nota antiga aparece como histórica. Uma negação de alergia em conflito com um registo anterior conserva ambas as fontes. Uma correção do utente substitui apenas as falas anteriores do próprio utente nessa consulta. A evidência trazida por outro interveniente, como o médico a ler uma ficha anterior, mantém-se como fonte do conflito, na consulta e depois de guardar e reabrir o histórico. Uma suspensão referida de um medicamento pode representar uma mudança posterior e conserva o relato anterior como contexto. Uma receita documenta a prescrição. Uma data de fim passada do Synthea documenta o fim do registo. A toma efetiva continua por confirmar quando estas são as únicas fontes. A disponibilidade da data de fim é assumida a partir da própria data, pois a amostra não fornece um timestamp independente para essa alteração. A ausência de uma nota deixa a informação sobre alergias em aberto.
5. Para cinco sintomas do subconjunto SNOMED CT (tosse, corrimento nasal, febre, dispneia e dor torácica), o código vem de um catálogo verificado e nunca do modelo. Cada conceito conserva o contexto de presença, negação ou dúvida, aparece no relatório e segue na exportação FHIR. O subconjunto não é uma edição RF2 completa e os termos em português são de autoria.
6. O médico pode consultar a fala ou nota de origem, rever e corrigir as extrações e guardar a versão revista. A exportação FHIR R4 JSON conserva o snapshot e as referências. As alergias por confirmar ficam no texto da secção e no snapshot. A aprovação na beta é simulada.

O seletor **Utente** da beta dá acesso aos 111 utentes da amostra Synthea (V01 e S001–S110) e aos dois casos de demonstração escritos para o projeto (V02 e V03). A coorte inclui 3 216 registos de medicação e 101 de alergias, ligados às linhas de origem. As notas em português são criadas a partir desses registos. V01 conserva as notas adicionais do guião. Utentes sem registos de medicação ou alergias mantêm uma ficha pesquisável. O histórico e a consulta por áudio são carregados pelo identificador do utente. A consulta em curso de cada utente fica em memória durante a sessão beta. A consulta revista é guardada ao clicar no botão de aprovação e reaparece no histórico do mesmo utente depois de sair ou reiniciar a app. A revisão guarda um documento FHIR JSON e disponibiliza a nota e as novas observações de medicação e alergias para consultas futuras. Os guiões pertencem ao V01 e usam falas previamente escritas para testar o acompanhamento de forma repetível. A cache dos modelos é local. A atualização do áudio decorre por blocos e pode acumular atraso, consoante o tamanho da consulta e o tempo de inferência.

O ficheiro `data/synthea-cohort.json.gz` é distribuído com a beta para arrancar sem obter a amostra original. Para o regenerar, coloque a amostra identificada em [source-manifest.json](data/source-manifest.json) em `source-cache/synthea.zip` e execute `python poc/consultation-replay/prepare_data.py --cohort` na raiz do repositório.

Em **Escrever consulta**, introduza as falas começando cada turno com «Médico:» ou «Utente:» e escolha **Guardar e analisar conversa**. O modo escrito usa o mesmo percurso de análise e revisão do modo por áudio.

A beta guarda as consultas aprovadas em SQLite, em `local-data/consultations.sqlite3` junto ao código da aplicação. O argumento `--data-dir` permite usar outra pasta local. Uma nova consulta recebe o histórico revisto disponível quando é iniciada. Os guiões de demonstração usam as suas próprias fontes fixas.

A identificação só junta nomes completos: uma combinação como «amoxicilina com ácido clavulânico» mantém identidade própria e não é tratada como amoxicilina, esteja a combinação escrita com ou sem parênteses. Só as etiquetas SNOMED como «(substance)» são ignoradas. A identificação normaliza acentos, espaços, plurais simples, etiquetas SNOMED como «(substance)» e, nas descrições de medicação do Synthea, doses, formas farmacêuticas e sais, por exemplo «aspirin 325 MG Oral Tablet». Uma tabela curta, em [`clinical_identity.py`](clinical_identity.py), liga nomes portugueses, ingleses e comerciais à mesma substância, como Brilique e ticagrelor, látex e latex, Ben-u-ron e paracetamol. Os códigos ATC foram conferidos no [índice ATC/DDD da OMS](https://atcddd.fhi.no/atc_ddd_index/) e o de Brilique também no [EPAR da EMA](https://www.ema.europa.eu/en/medicines/human/EPAR/brilique). A aspirina não tem código porque a classe ATC depende da indicação. A penicilina usa o código de classe J01C. As designações originais permanecem nas fontes. Nomes fora da tabela mantêm a identidade própria e não são agrupados por semelhança. A tabela não substitui RxNorm, SNOMED CT ou o Infarmed e não cobre doses, formulações nem associações.

## RDF, SPARQL e OWL

A recuperação em execução usa RDF e SPARQL. O grafo preserva os tipos dos registos, o utente, as duas datas, o estado documentado e as ligações às notas. O estado da consulta é calculado em Python sobre esses registos. Em **Registo**, o comando **Descarregar estado e fontes em RDF** materializa esse resultado e permite consultar em SPARQL o estado, as datas e as fontes, incluindo os conflitos. A [ontologia OWL](data/tracking-ontology.ttl) é avaliada em separado.

A experiência usa uma classe genérica, `TrackingEvidence`, que agrupa evidência de medicação e de alergias. Compara quatro condições.

- Seleção de referência em Python.
- SPARQL com a lista explícita dos tipos de registo.
- SPARQL com a classe genérica antes da inferência.
- A mesma consulta genérica depois da inferência OWL RL.

No caso sintético, a consulta genérica com inferência recupera as mesmas três fontes que Python e SPARQL com tipos explícitos. Sem inferência, a consulta genérica devolve zero. O contributo demonstrado é a identificação de registos por uma classe comum. Uma segunda experiência usa uma cadeia de propriedades OWL para obter diretamente as notas ligadas a um estado em conflito. O teste compara os resultados com o percurso explícito em SPARQL. A inferência relaciona o estado com as fontes e o Python continua a calcular o estado a partir das declarações documentadas.

Uma terceira experiência liga cada substância às suas classes ATC (por exemplo, amoxicilina J01CA04 pertence a J01CA e a J01C, penicilinas). Perguntar por registos de «J01C» devolve só a alergia registada como penicilina sem inferência, e devolve também a amoxicilina com OWL RL. O caso mostra uma pergunta em que a ontologia acrescenta resultados que a consulta direta não recupera. A hierarquia serve para recuperar evidência por classe e não gera alertas de interação ou de alergia cruzada, que ficam fora do âmbito.

O estado calculado também é materializado em RDF e consultado em SPARQL (`query_tracking`). O avaliador verifica que o estado, as datas e as fontes devolvidos pelo grafo coincidem com os de Python em cada caso. O cálculo do estado continua em Python, e o grafo é a representação consultável e exportável desse resultado.

## Avaliação

As [respostas de referência](data/tracking-reference.json) definem estados, fontes e o momento esperado antes da execução. O avaliador cobre o relato e a suspensão de toma, o registo e a correção de uma alergia, o histórico e a dúvida. Um segundo caso verifica contradição, isolamento entre utentes, exclusão de registos futuros e atraso na disponibilização de notas. Sete casos adicionais cobrem uma negação do doente contra uma alergia documentada (estado `conflict` com as duas fontes), a mesma substância com nomes diferentes (látex/latex, Brilique/ticagrelor, «aspirin 81 MG Oral Tablet»/aspirina), uma suspensão referida que conserva o relato anterior como contexto e o fim de um registo de medicação. Um fim de registo documenta o fim do registo e não a suspensão pelo doente. Uma receita sem relato do doente fica por esclarecer. São testes sintéticos de desenvolvimento para preparar a avaliação da dissertação.

O replay usa uma gramática de frases de referência e por isso só testa o algoritmo de acompanhamento. Para medir a extração independentemente dessa gramática, correr `poc/consultation-replay/.venv/bin/python poc/consultation-replay/evaluate_extraction.py` na raiz do repositório (`--mode text|audio`, `--case <id>` para selecionar). Os 27 [casos escritos para o ensaio](data/extraction-reference.json) cobrem suspensões, incertezas, negações, correções, nomes comerciais, vários factos na mesma frase, respostas curtas e distratores (proposta do médico, familiares, avisos condicionais, intolerâncias, conversa informal). O script usa o percurso normal da aplicação e reporta precisão e recall por categoria, contando correspondências exatas de substância e estado, e os casos exatos por tipo.

Resultados de 28 de novembro de 2026, guardados em [results/extraction-2026-11-28](results/extraction-2026-11-28/). A pasta `antes-das-correcoes` conserva a primeira execução.

| Modo | Casos exatos | Medicação (precisão / recall) | Alergias (precisão / recall) |
| --- | --- | --- | --- |
| Texto, 27 casos, primeira execução | 22/27 | 0,90 / 0,64 | 1,00 / 0,89 |
| Texto, 27 casos, após as correções | 26/27 | 0,93 / 0,93 | 1,00 / 1,00 |
| Áudio sintetizado, 27 casos, Whisper small (já não usado) | 16/27 | 0,75 / 0,43 | 0,86 / 0,67 |
| Áudio sintetizado, 27 casos, Whisper large-v3-turbo | 20/27 | 0,82 / 0,64 | 1,00 / 0,78 |

A primeira execução mostrou três problemas, corrigidos a seguir. As frases com dois factos («Tomo metformina e já não tomo atorvastatina») são agora divididas em orações antes do modelo, para que cada facto tenha a sua citação exata. Uma suspensão no pretérito («Deixei de tomar metformina») deixou de ser rebaixada a `unknown`, desde que a citação contenha uma expressão de suspensão. Quando o modelo indica o segmento errado, uma citação que existe em exatamente um segmento é associada a esse segmento e ao seu interveniente. A citação continua a ter de ser exata. O único erro em texto é «Sim.» como resposta a «Toma ticagrelor?». O nome do fármaco não consta da citação, e o sistema não o extrai a partir da pergunta, por isso fica `unknown`.

No áudio, o erro dominante é a transcrição dos nomes pelo Whisper small, que deixou de ser usado («ticagrelor» como «tomoteca grelor», «omeprazol» como «homem prazo», «Ben-u-ron» como «bem o rum»). Um prompt inicial com os nomes da tabela melhorou os 7 casos centrados em fármacos de 2 para 4 exatos. O Whisper large-v3-turbo (1,6 GB), o transcritor predefinido, sobe o áudio de 16 para 20 casos exatos de 27. Os erros restantes são nomes ainda deformados («bem o rum» por Ben-u-ron) e falas cujo interveniente fica por confirmar em diálogos de apenas duas falas, o que impede a extração. Uma extração sobre um nome deformado gera itens como «brilhique» ou «cilina», e uma proposta do médico foi lida como relato de toma de claritromicina. Estes itens aparecem na interface com a marca «Nome não reconhecido», num aviso da análise e no texto da exportação FHIR, para o médico confirmar a grafia na transcrição. A marca aplica-se a nomes ditos na consulta que não constam da tabela de substâncias. Os registos de origem não são marcados. A normalização não resolve nomes que já chegam deformados. As vozes são sintéticas do macOS, pelo que o áudio real pode dar valores diferentes.

São casos de desenvolvimento com referências de autoria e ainda sem verificação clínica independente. O total de fichas Synthea mede cobertura de dados da beta. As notas geradas a partir desses registos servem como fontes sintéticas e partilham a origem com as referências de recuperação, pelo que não constituem validação independente.

### Comparação com uma baseline de contexto longo

`evaluate_baseline.py` compara o percurso completo com um LLM de contexto longo no mesmo modelo Qwen, sobre os 10 [casos de estado](data/state-reference.json). Cada caso tem um histórico sintético e uma conversa curta, com o estado final de referência e as fontes que o sustentam. O percurso completo recupera notas, extrai factos citados, normaliza nomes e calcula o estado. A baseline recebe todas as notas e a transcrição numa só chamada e devolve o estado e as fontes, sem recuperação, normalização nem algoritmo de acompanhamento. Os nomes são comparados com a mesma normalização nas duas condições, de modo a que só o estado difira. Uma resposta sem JSON válido conta como sem resposta.

As fontes têm dois critérios, aplicados às duas condições. O critério exato exige que o conjunto citado seja igual ao de referência. O critério por inclusão só exige que as fontes de referência estejam entre as citadas, sem penalizar citações a mais.

| Condição | Estado correto | Fontes (exato) | Fontes (inclusão) | Estado e fontes (exato) | Estado e fontes (inclusão) |
| --- | --- | --- | --- | --- | --- |
| Percurso completo | 8/10 | 8/10 | 8/10 | 8/10 | 8/10 |
| Baseline de contexto longo | 5/10 | 6/10 | 8/10 | 4/10 | 5/10 |

O critério principal é o exato. O percurso completo cita só as fontes que sustentam o estado, e a baseline tende a citar também a nota do histórico.

A baseline falha onde o estado depende de regras explícitas. Responde `refuted` a uma negação contra uma alergia documentada, onde o esperado é `conflict`, lê o histórico sem relato do doente como `current`, e confunde a alergia de uma familiar com a do doente. Em dois casos não devolveu JSON válido. O percurso completo falha em dois casos de alergia ao látex em que a conversa repete uma alergia que já consta do histórico: o Qwen 7B não extrai a fala e o estado fica `documented`, sem o relato do doente. Alterações ao prompt não resolveram o problema de forma estável e uma tentativa piorou a extração de 26 para 23 casos exatos, por isso foi revertida. São 10 casos de autoria, com um só modelo e sem verificação clínica, e indicam apenas uma tendência. Resultados em [results/baseline-2026-11-29](results/baseline-2026-11-29/).

### Limitações conhecidas

- O Qwen 7B pode ignorar uma fala que repete ou nega um registo do histórico. Foi o erro de dois dos dez casos de estado e não é corrigível só com o prompt.
- Respostas curtas («Sim.») não herdam o fármaco da pergunta anterior. O sistema regista `unknown`, porque a citação tem de conter o nome.
- A data de um relato é o momento em que a frase foi ouvida. A data referida («desde 2024») fica guardada com precisão de ano e não reordena o estado.
- A tabela de substâncias é curta (22 medicamentos e 4 alergénios) e cobre os nomes das fichas e dos casos de avaliação. Fora dela, nomes equivalentes não se juntam.
- Uma receita ou um registo de medicação sem relato do doente fica `unknown`, e um fim de registo fica `record_ended`. Nenhum dos dois prova toma ou suspensão.
- A hierarquia ATC recupera evidência por classe e não avalia interações nem reações cruzadas.

Executar na raiz do repositório com um ambiente Python que tenha as dependências semânticas.

```sh
python -m pip install -r poc/consultation-replay/requirements-semantic.txt
python poc/consultation-replay/evaluate_tracking.py
python -m unittest discover -s poc/consultation-replay -p 'test_*.py'
```

Para comparar a recuperação original com o RAG híbrido, corra `poc/consultation-replay/.venv/bin/python poc/consultation-replay/evaluate_retrieval.py` na raiz do repositório. Os [doze exemplos sintéticos de recuperação](data/retrieval-reference.json) definem a nota relevante e incluem fontes de outro utente e de uma data posterior ao corte. O ensaio mede a proporção de referências recuperadas entre as primeiras três e seis notas e o tempo de recuperação. O ensaio inclui reformulações, nomes comerciais e perguntas com várias fontes relevantes.

### Atribuição de intervenientes

A associação acústica deixa por confirmar segmentos curtos, casos de sobreposição e comparações de voz ambíguas. O Qwen identifica os papéis de médico ou utente com apoio numa fala da mesma voz. Uma correção manual que contradiz uma atribuição a um grupo suspende a atribuição automática das restantes falas desse grupo.

Para repetir o ensaio local, correr `poc/consultation-replay/.venv/bin/python poc/consultation-replay/evaluate_speakers.py` na raiz do repositório. O ensaio usa a [gravação sintética de dez minutos](data/audio-tests/consulta-v01-10min/README.md) e duas conversas geradas no Mac, com alternância de vozes, falas curtas, sobreposição, ruído e acompanhante. A opção `--live --case alternancia --case interrupcoes` mede também os papéis disponíveis à chegada de cada bloco. A precisão é calculada entre os segmentos atribuídos. A cobertura indica a proporção do tempo de fala de referência com etiqueta. As referências são sintéticas e os resultados descrevem apenas os ensaios executados.

## Beta local

Num Mac Apple Silicon com os modelos instalados, iniciar na raiz do repositório com o Whisper large-v3-turbo, que é o transcritor predefinido.

```sh
./poc/consultation-replay/start-local.sh --beta
```

Se o terminal ainda tiver `POC_WHISPER_MODEL=whisper-small`, execute `unset POC_WHISPER_MODEL` antes de arrancar para usar o transcritor predefinido.

A beta abre em [http://127.0.0.1:8766](http://127.0.0.1:8766) e pede as credenciais de acesso criadas no terminal. Após o login, o menu dá acesso a **Conversa**, **Registo**, **Histórico**, **Arquitetura** e **Por Validar**. A aba Arquitetura mostra o diagrama e os conceitos usados no percurso. A aba Por Validar reúne duas perguntas e mostra um exemplo de conflito de alergia num caso sintético. As respostas ficam na sessão do separador do navegador. A sessão é guardada no processo local. Atualizar a página recupera o estado enviado ao servidor.

Para preparar os modelos e dependências noutro Mac Apple Silicon com Python 3.12, executar `POC_PYTHON_BIN=python3.12 ./poc/consultation-replay/setup-local.sh`. A primeira instalação descarrega cerca de 5,9 GB de pesos de Whisper large-v3-turbo e Qwen, além dos modelos de voz e das dependências. Se o ambiente local já existir, instalar as dependências com `poc/consultation-replay/.venv/bin/python -m pip install -r poc/consultation-replay/requirements-local.txt` e executar `poc/consultation-replay/.venv/bin/python poc/consultation-replay/setup_speaker_models.py` para obter os modelos de voz.

Para demonstrações externas, a opção adotada é uma instância local da beta com base de dados sintética separada e acesso via **Cloudflare Tunnel**. O túnel trata do acesso HTTPS e os modelos continuam a executar no Mac. A versão do servidor neste repositório só aceita `Host` e `Origin` locais. A instância de demonstração testada usou uma configuração separada que aceita explicitamente o endereço HTTPS do túnel. Os comandos acima arrancam a instância local.

Para correr apenas os guiões, usar `python poc/consultation-replay/server.py --beta` no ambiente com as dependências semânticas. Na interface, escolher **Experimentar demonstração**. A área de áudio inclui exemplos de [gravações sintéticas](data/audio-tests/README.md). Os [resultados anteriores](results/) documentam experiências de desenvolvimento de versões passadas.
