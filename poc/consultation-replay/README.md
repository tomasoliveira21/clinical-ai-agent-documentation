# An Evidence-Grounded Clinical Agent for Real-Time Medication and Allergy Tracking

## Âmbito do spike

O módulo 2 acompanha a consulta à medida que decorre. Organiza a conversa e combina a informação sobre medicação e alergias com o histórico do utente. O médico consulta as fontes e pode corrigir a transcrição ou o registo. As decisões que o médico menciona ficam documentadas na fala de origem.

A pergunta que orienta o spike é se conseguimos reconstruir o estado documentado da medicação e das alergias numa dada data e indicar os registos que o sustentam. O âmbito segue a [reunião de 18 de novembro](../../docs/meetings/2026-11-18-status.md). As regras farmacológicas, os alertas de interação, as sugestões de prescrição e a verificação de medicamentos no SNS ficam fora deste spike.

## Percurso da consulta

1. O microfone capta a conversa em blocos de 12 segundos. O Whisper transcreve localmente e o modelo Qwen filtra a informação clínica. Sherpa-ONNX separa e associa vozes entre blocos. O Qwen distingue médico e utente pelo contexto de cada voz, com uma fala de suporte. Os segmentos ambíguos ficam por confirmar na interface e podem ser corrigidos.
2. O SPARQL seleciona os registos de medicação e alergias do utente pela data do acontecimento e pela data em que ficaram disponíveis. A recuperação junta as notas correspondentes e dá prioridade às que citam nomes mencionados na conversa. O modelo recebe até seis notas como contexto. Cada extração da conversa continua a exigir uma citação exata da transcrição.
3. Os registos em JSON conservam o utente, a data clínica, a data de disponibilidade, a referência de origem e as revisões. Na extração de áudio, o estado é associado ao momento em que a declaração foi ouvida. A citação conserva expressões temporais como «já não tomo».
4. O algoritmo acompanha a toma referida, as suspensões, as alergias e as dúvidas. Assinala relatos contraditórios e revê o estado quando recebe uma correção explícita. Uma nota antiga aparece como histórica. Uma receita documenta a prescrição. A toma tem de ser sustentada por um relato próprio. A ausência de uma nota deixa a informação sobre alergias em aberto.
5. O médico pode consultar a fala ou nota de origem, rever e corrigir as extrações e guardar a versão revista. A exportação FHIR R4 JSON conserva o snapshot e as referências. As alergias por confirmar ficam no texto da secção e no snapshot. A aprovação na beta é simulada.

O histórico é o do caso sintético V01. Os guiões usam falas previamente escritas para testar o acompanhamento de forma repetível. A interface conserva a consulta e o histórico em memória durante a sessão beta. A cache dos modelos é local. A atualização do áudio decorre por blocos e pode acumular atraso, consoante o tamanho da consulta e o tempo de inferência.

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

## Beta local

Num Mac Apple Silicon com os modelos instalados, iniciar na raiz do repositório.

```sh
./poc/consultation-replay/start-local.sh --beta
```

A beta abre em [http://127.0.0.1:8766](http://127.0.0.1:8766) e pede as credenciais de acesso criadas no terminal. As áreas **Conversa**, **Registo** e **Histórico** ficam disponíveis após o login. A sessão é guardada no processo local. Atualizar a página recupera o estado enviado ao servidor.

Para preparar os modelos e dependências noutro Mac Apple Silicon com Python 3.12, executar `POC_PYTHON_BIN=python3.12 ./poc/consultation-replay/setup-local.sh`. A primeira instalação precisa de espaço para cerca de 4,8 GB de pesos. Se o ambiente local já existir, instalar as dependências com `poc/consultation-replay/.venv/bin/python -m pip install -r poc/consultation-replay/requirements-local.txt` e executar `poc/consultation-replay/.venv/bin/python poc/consultation-replay/setup_speaker_models.py` para obter os modelos de voz.

Para correr apenas os guiões, usar `python poc/consultation-replay/server.py --beta` no ambiente com as dependências semânticas. Na interface, escolher **Experimentar demonstração**. A área de áudio inclui exemplos de [gravações sintéticas](data/audio-tests/README.md). Os [resultados anteriores](results/) documentam experiências de desenvolvimento de versões passadas.
