# An Evidence-Grounded Clinical Agent for Real-Time Medication and Allergy Tracking

## Âmbito do spike

O módulo 2 acompanha a consulta à medida que decorre. Organiza a conversa e combina a informação sobre medicação e alergias com o histórico do utente. O médico consulta as fontes e pode corrigir a transcrição ou o registo. As decisões que o médico menciona ficam documentadas na fala de origem.

A pergunta que orienta o spike é se conseguimos reconstruir o estado documentado da medicação e das alergias numa dada data e indicar os registos que o sustentam. O âmbito segue a [reunião de 18 de novembro](../../docs/meetings/2026-11-18-status.md). As regras farmacológicas, os alertas de interação, as sugestões de prescrição e a verificação de medicamentos no SNS ficam fora deste spike.

## Percurso da consulta

1. O microfone capta a conversa em blocos de 12 segundos. O Whisper transcreve localmente e o modelo Qwen filtra a informação clínica. Sherpa-ONNX deteta turnos de fala, separa-os também nas pausas e compara segmentos de voz isolados entre blocos. O Qwen distingue médico e utente pelo contexto de cada voz, com uma fala de suporte. Os segmentos ambíguos ficam por confirmar na interface e podem ser corrigidos.
2. O SPARQL seleciona os registos de medicação e alergias do utente pela data do acontecimento e pela data em que ficaram disponíveis. O RAG combina pesquisa por palavras e por menções explícitas com similaridade vetorial entre a conversa recente e as notas elegíveis. Os vetores são obtidos localmente a partir do Qwen instalado. O modelo recebe até seis notas como contexto. Cada extração da conversa continua a exigir uma citação exata da transcrição.
3. Os registos em JSON conservam o utente, a data clínica, a data de disponibilidade, a referência de origem e as revisões. Na extração de áudio, o estado é associado ao momento em que a declaração foi ouvida. A citação conserva expressões temporais como «já não tomo».
4. O algoritmo acompanha a toma referida, as suspensões, as alergias e as dúvidas. Assinala relatos contraditórios e revê o estado quando recebe uma correção explícita. Uma nota antiga aparece como histórica. Uma receita documenta a prescrição. A toma tem de ser sustentada por um relato próprio. A ausência de uma nota deixa a informação sobre alergias em aberto.
5. O médico pode consultar a fala ou nota de origem, rever e corrigir as extrações e guardar a versão revista. A exportação FHIR R4 JSON conserva o snapshot e as referências. As alergias por confirmar ficam no texto da secção e no snapshot. A aprovação na beta é simulada.

O seletor **Utente** da beta dá acesso aos 111 utentes da amostra Synthea (V01 e S001–S110) e aos dois casos de demonstração escritos para o projeto (V02 e V03). A coorte inclui 3 216 registos de medicação e 101 de alergias, ligados às linhas de origem. As notas em português são criadas a partir desses registos. V01 conserva as notas adicionais do guião. Utentes sem registos de medicação ou alergias mantêm uma ficha pesquisável. O histórico e a consulta por áudio são carregados pelo identificador do utente. A consulta em curso de cada utente fica em memória durante a sessão beta. A consulta revista é guardada ao clicar no botão de aprovação e reaparece no histórico do mesmo utente depois de sair ou reiniciar a app. A revisão guarda um documento FHIR JSON e disponibiliza a nota e as novas observações de medicação e alergias para consultas futuras. Os guiões pertencem ao V01 e usam falas previamente escritas para testar o acompanhamento de forma repetível. A cache dos modelos é local. A atualização do áudio decorre por blocos e pode acumular atraso, consoante o tamanho da consulta e o tempo de inferência.

O ficheiro `data/synthea-cohort.json.gz` é distribuído com a beta para arrancar sem obter a amostra original. Para o regenerar, coloque a amostra identificada em [source-manifest.json](data/source-manifest.json) em `source-cache/synthea.zip` e execute `python poc/consultation-replay/prepare_data.py --cohort` na raiz do repositório.

Em **Escrever consulta**, introduza as falas começando cada turno com «Médico:» ou «Utente:» e escolha **Guardar e analisar conversa**. O modo escrito usa o mesmo percurso de análise e revisão do modo por áudio.

A beta guarda as consultas aprovadas em SQLite, em `local-data/consultations.sqlite3` junto ao código do spike. O argumento `--data-dir` permite usar outra pasta local. Uma nova consulta recebe o histórico revisto disponível quando é iniciada. Os guiões de demonstração usam as suas próprias fontes fixas.

## RDF, SPARQL e OWL

A recuperação em execução usa RDF e SPARQL. O grafo preserva os tipos dos registos, o utente, as duas datas, o estado documentado e as ligações às notas. O estado da consulta é calculado em Python sobre esses registos. A [ontologia OWL](data/tracking-ontology.ttl) é avaliada em separado para a mesma pergunta sobre fontes disponíveis num dado momento.

A experiência usa uma classe genérica, `TrackingEvidence`, que agrupa evidência de medicação e de alergias. Compara quatro condições.

- Seleção de referência em Python.
- SPARQL com a lista explícita dos tipos de registo.
- SPARQL com a classe genérica antes da inferência.
- A mesma consulta genérica depois da inferência OWL RL.

No caso sintético, a consulta genérica com inferência recupera as mesmas três fontes que Python e SPARQL com tipos explícitos. Sem inferência, a consulta genérica devolve zero. O contributo demonstrado é a identificação de registos por uma classe comum. O estado clínico e a resolução das contradições continuam a depender das declarações documentadas.

## Avaliação

As [respostas de referência](data/tracking-reference.json) definem estados, fontes e o momento esperado antes da execução. O avaliador cobre o relato e a suspensão de toma, o registo e a correção de uma alergia, o histórico e a dúvida. Um segundo caso verifica contradição, isolamento entre utentes, exclusão de registos futuros e atraso na disponibilização de notas. São testes sintéticos de desenvolvimento para preparar a avaliação da dissertação.

Executar na raiz do repositório com um ambiente Python que tenha as dependências semânticas.

```sh
python -m pip install -r poc/consultation-replay/requirements-semantic.txt
python poc/consultation-replay/evaluate_tracking.py
python -m unittest discover -s poc/consultation-replay -p 'test_*.py'
```

Para comparar a recuperação original com o RAG híbrido, corra `poc/consultation-replay/.venv/bin/python poc/consultation-replay/evaluate_retrieval.py` na raiz do repositório. Os [seis exemplos sintéticos de recuperação](data/retrieval-reference.json) definem a nota relevante e incluem fontes de outro utente e de uma data posterior ao corte. O ensaio mede a proporção de referências recuperadas entre as primeiras três e seis notas e o tempo de recuperação. Nesta amostra, a recuperação entre as seis primeiras notas passou de 2 para 4 respostas corretas. Entre as três primeiras, ambos os métodos recuperaram 2.

### Atribuição de intervenientes

A associação acústica deixa por confirmar segmentos curtos, casos de sobreposição e comparações de voz ambíguas. O Qwen identifica os papéis de médico ou utente com apoio numa fala da mesma voz. Uma correção manual que contradiz uma atribuição a um grupo suspende a atribuição automática das restantes falas desse grupo.

Para repetir o ensaio local, correr `poc/consultation-replay/.venv/bin/python poc/consultation-replay/evaluate_speakers.py` na raiz do repositório. O ensaio usa a [gravação sintética de dez minutos](data/audio-tests/consulta-v01-10min/README.md) e duas conversas geradas no Mac, com alternância de vozes, falas curtas, sobreposição, ruído e acompanhante. A opção `--live --case alternancia --case interrupcoes` mede também os papéis disponíveis à chegada de cada bloco. A precisão é calculada entre os segmentos atribuídos. A cobertura indica a proporção do tempo de fala de referência com etiqueta. As referências são sintéticas e os resultados descrevem apenas os ensaios executados.

## Beta local

Num Mac Apple Silicon com os modelos instalados, iniciar na raiz do repositório.

```sh
./poc/consultation-replay/start-local.sh --beta
```

A beta abre em [http://127.0.0.1:8766](http://127.0.0.1:8766) e pede as credenciais de acesso criadas no terminal. As áreas **Conversa**, **Registo** e **Histórico** ficam disponíveis após o login. A sessão é guardada no processo local. Atualizar a página recupera o estado enviado ao servidor.

Para preparar os modelos e dependências noutro Mac Apple Silicon com Python 3.12, executar `POC_PYTHON_BIN=python3.12 ./poc/consultation-replay/setup-local.sh`. A primeira instalação precisa de espaço para cerca de 4,8 GB de pesos. Se o ambiente local já existir, instalar as dependências com `poc/consultation-replay/.venv/bin/python -m pip install -r poc/consultation-replay/requirements-local.txt` e executar `poc/consultation-replay/.venv/bin/python poc/consultation-replay/setup_speaker_models.py` para obter os modelos de voz.

Para correr apenas os guiões, usar `python poc/consultation-replay/server.py --beta` no ambiente com as dependências semânticas. Na interface, escolher **Experimentar demonstração**. A área de áudio inclui exemplos de [gravações sintéticas](data/audio-tests/README.md). Os [resultados anteriores](results/) documentam experiências de desenvolvimento de versões passadas.
