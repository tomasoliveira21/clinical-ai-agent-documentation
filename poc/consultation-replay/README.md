# PoC — consulta sintética por áudio e por guiões

Implementada em **31 de outubro de 2026**, como percurso técnico de desenvolvimento do módulo 2 da [arquitetura](../../research/architecture.md). O cenário V01 e a regra R01 continuam **por validar clinicamente**. Esta PoC não altera a formalização aceite nem congela um corpus de avaliação.

## Áudio e modelos locais — 07/11/2026

**Implementado no módulo 2:** captação pelo microfone, upload de áudio, transcrição Whisper small, extração clínica com Qwen2.5-7B-Instruct em 4 bits, revisão dos intervenientes/factos, normalização SNOMED CT delimitada e relatório com exportação HL7 FHIR R4. O módulo 1 continua fora deste percurso. A opção **Guiões de demonstração** conserva o replay determinístico anterior.

### Iniciar neste Mac

Os modelos e o ambiente já foram instalados neste computador. Na raiz do repositório:

```sh
./poc/consultation-replay/start-local.sh
```

Abrir **http://127.0.0.1:8765**. Para instalar noutro Mac Apple Silicon, usar Python 3.12 e executar primeiro:

```sh
POC_PYTHON_BIN=python3.12 ./poc/consultation-replay/setup-local.sh
```

A instalação obtém dependências e cerca de **4,8 GB** de modelos; reservar espaço adicional para o ambiente e ficheiros temporários. O filtro de 7B foi escolhido após omissões no modelo de 1,5B. Verificado neste Mac com **16 GB de memória**, Python 3.12 e MLX. Não é um instalador para Windows/Linux/Intel. Depois da instalação, os caminhos locais são usados com os modos offline Hugging Face/Transformers ativos; não há API de inferência, chave, subscrição ou custo por chamada. O manifesto [local-models.json](data/local-models.json) fixa os repositórios/revisões; os pesos ficam na cache ignorada pelo Git. Instalar/descarregar exige rede, executar a inferência não.

### Experimentar

Está também disponível uma [consulta fictícia de 10 minutos](data/audio-tests/consulta-v01-10min/README.md), com dois timbres PT-PT, guião e tempos por fala. O suporte a ficheiros longos e as verificações estão no [registo de 07/11](results/audio-10min-2026-11-07.md).

O [áudio sintético usado nos testes](data/audio-tests/README.md) está guardado no repositório, com WAV, texto original, hash e instruções para repetir o upload.

1. Clicar em **Nova consulta**. Escolher médico, doente ou conversa com intervenientes por confirmar.
2. Gravar por turnos ou carregar WAV, MP3, M4A, OGG ou WebM (até **48 MB / 15 minutos por ficheiro**). Para uma conversa com duas pessoas, confirmar manualmente quem falou em cada segmento. Não há diarização automática; um segmento misto pode ser dividido no cursor e cada fala identificada; o segmento original permanece no rasto de revisões.
3. A transcrição aparece e o modelo seleciona trechos clínicos. Corrigir palavras/intervenientes e voltar a analisar. Os originais e revisões ficam preservados na sessão. O botão de conversa escrita permite testar o filtro real sem áudio, com texto de autoria, sem respostas PNA.
4. Rever as extrações, citações, secções, códigos e contexto. É possível retirar, corrigir ou acrescentar informação em falta, sempre com uma citação exata de suporte. Guardar as correções antes de preparar o relatório.
5. Rever o relatório, confirmar a aprovação **simulada** e descarregar o FHIR. Alterações na transcrição ou nas extrações anulam a aprovação anterior.

A captação usa recipientes MediaRecorder completos de **12 segundos**, processados em fila, com atualização por blocos. Não é streaming palavra a palavra nem uma garantia de resposta em tempo real; a fila pode crescer quando a inferência demora mais do que a captação. O primeiro carregamento é mais lento. O ficheiro áudio é descodificado num diretório temporário eliminado depois da transcrição; a sessão conserva texto, fontes e hashes em memória. Reiniciar o servidor elimina as sessões. O FHIR inclui o snapshot revisto, **não o áudio**.

### Terminologia e relatório

O [catálogo](data/snomed-subset.json) contém cinco conceitos verificados no guia público SNOMED/GPS: tosse, rinorreia, febre, dispneia e dor torácica. As descrições inglesas/códigos têm fonte; os rótulos clínicos PT são de autoria, não descrições oficiais da extensão portuguesa. O modelo seleciona os trechos e contextos; uma correspondência lexical delimitada liga os sintomas do catálogo aos códigos conhecidos. Não se permite criar códigos fora do catálogo. As frases são analisadas em unidades curtas; verificações explícitas de negação, familiar e condição futura complementam o modelo. Uma retirada explícita da proposta de claritromicina é conservada por uma verificação identificada como tal, mesmo se o modelo a omitir. Estas verificações são delimitadas e não constituem NLP clínico geral. Outros factos permanecem em texto para revisão. Uma frase vaga não deve receber um código apenas porque menciona o nariz ou respirar.

O registo final usa termos clínicos canónicos para os conceitos codificados e conserva as citações originais. Presença, negação, dúvida, passado, hipótese futura e familiar são contextos separados. Em FHIR, os achados atuais revistos são `Observation`: resultado verdadeiro/falso para presença/negação; incerteza usa `dataAbsentReason`. Achados passados, futuros e familiares não são convertidos em observações atuais do doente. Não foi implementada uma release RF2 completa, um servidor terminológico, pós-coordenação ou um perfil nacional. **Não existe ainda normalização SNOMED completa de toda a conversa, medicação ou relatório.** A extensão desse requisito permanece trabalho da tese, com os professores.

O plano, a avaliação e o seguimento são os ditos pelo médico e selecionados/revistos; o sistema não escolhe tratamentos. A verificação farmacológica continua limitada a **ticagrelor/claritromicina e R01**, por validar clinicamente. Uma retirada posterior da proposta, mesmo no mesmo segmento, prevalece sobre a proposta anterior. Não se verifica automaticamente outro fármaco nem se presume ausência de alergias. Dúvidas, intervenientes clínicos por identificar e extrações rejeitadas impedem a conclusão automática do percurso.

[Alterações, testes reais e limites](results/audio-local-2026-11-07.md). A avaliação aqui é funcional de desenvolvimento; não fornece sensibilidade, especificidade ou desempenho clínico do modelo.

## Referência didática para os próximos casos

Em **07/11/2026** foi registado o [material enviado por Christophe](../../research/datasets/pna-christophe/README.md), com 1095 explicações de questões PNA. O [plano de adaptação](../../research/datasets/pna-christophe/plano-adaptacao.md) identifica três referências para discutir casos futuros. A receção e preparação estão documentadas; não foram acrescentados novos percursos executáveis nem regras clínicas a partir dessas explicações. A família V01 existente tem origem independente e o JSONL não é carregado por nenhum agente ou retrieval desta aplicação.

## Terminologia clínica indicada

No seguimento registado em **07/11/2026**, Christophe indicou **SNOMED CT** para apoiar a normalização dos conceitos clínicos. A [nota de integração](../../research/terminology/snomed-ct.md) liga esta indicação à evolução do registo final. O percurso por áudio integra agora um subconjunto de cinco conceitos, contexto e revisão antes de FHIR. A cobertura completa, edição RF2 e descrições oficiais PT continuam pendentes; os guiões anteriores mantêm o processamento determinístico.

## Consulta V01 completa

O guião recomendado é agora **«Consulta completa: da tosse ao plano final»**, com nove falas: motivo da consulta, medicação relatada, alerta, decisão do médico, plano de cuidados, reavaliação e sinais de alarme. Depois da confirmação do doente, pode rever e exportar o resumo com esse plano. [Alterações, fundamentação e verificações](results/v01-consulta-completa-2026-11-03.md).

Os sete guiões anteriores são testes curtos da mesma família. O plano clínico foi escrito para demonstração e continua por rever clinicamente; a PoC preserva o que o médico fictício diz, sem diagnosticar ou escolher tratamentos.

## Exemplos mais fáceis de ler

Atualização de **03/11/2026**: falas mais simples, explicação dos medicamentos, notas legíveis e fontes do alerta acessíveis. O [resumo das alterações e verificações](results/clareza-2026-11-03.md) explica também os ajustes de datas e exportação FHIR apoiados pela revisão.

A aplicação executa **um caso, V01, com uma consulta completa e sete testes curtos**. Os outros dois exemplos, V02 e V03, estão no [dossier simplificado](../../research/clinical-scenarios/README.md); ainda não são percursos executáveis nesta PoC.

## Pergunta e resultado

É possível combinar um segmento da consulta com histórico narrativo/estruturado, respeitar a disponibilidade temporal e atualizar um alerta fundamentado após uma correção?

A demonstração executa duas tarefas lógicas concorrentes: A extrai afirmações de frases PT previamente definidas; B recupera os eventos e notas do doente disponíveis no instante do replay. Combina as afirmações, distingue toma relatada de registo de medicação e aplica apenas R01. O painel mostra conversa, evidência, notas, alerta e o seu percurso. A concorrência usa `asyncio.gather`; não demonstra inferência paralela, velocidade de LLMs ou desempenho em áudio.

## Executar apenas os guiões anteriores

Requisito: **Python 3.10+**, apenas biblioteca standard; verificado com Python 3.14.3. Não é necessária uma API key, instalação de modelos ou acesso à rede para executar **apenas os fixtures** já preparados. O percurso por áudio exige o ambiente/modelos acima.

Na raiz do repositório:

```sh
python3 poc/consultation-replay/server.py
```

Abrir **http://127.0.0.1:8765**. O servidor aceita apenas loopback, mantém uma sessão por browser e não envia dados para serviços externos. Terminar com `Ctrl+C`. Se necessário, usar `--port 8766` e abrir a porta escolhida.

1. Escolher «Consulta completa: da tosse ao plano final» e clicar em «Começar consulta».
2. Avançar: o doente explica a queixa e o que toma; o médico pondera claritromicina e surge o alerta.
3. Continuar: o médico retira a proposta, regista a avaliação e apresenta cuidados, reavaliação e sinais de alarme.
4. Depois de o doente confirmar que percebeu, rever o resumo e aprovar em simulação para descarregar o FHIR JSON.
5. Os restantes guiões permitem testar isoladamente correções, histórico e informação desconhecida.

O painel identifica a PoC como módulo 2 e apresenta instruções, descrições dos guiões e a explicação de cada atualização. «Explorar o histórico e as fontes» revela os registos e as notas; a ligação no alerta abre a fonte exata que o sustenta. Os detalhes técnicos continuam disponíveis. Ver [percurso guiado e verificações](results/usability.md).

Outras variantes: toma positiva, recuperação da toma relatada no histórico, correção da toma, última toma histórica, toma desconhecida e plano negado. São **sete variantes de uma família de desenvolvimento**, não sete doentes ou casos independentes de teste. As horas são sintéticas e em UTC; não são tempos medidos de uma consulta.

Sem browser:

```sh
python3 poc/consultation-replay/engine.py --scenario correction --output poc/consultation-replay/results/correction-trace.json
python3 -m unittest discover -s poc/consultation-replay -p 'test_*.py' -v
```

## Synthea, NHS e contexto português

**Synthea fornece a base de eventos.** Foi descarregada a [amostra CSV oficial](https://synthetichealth.github.io/downloads.html) em 31/10/2026. O snapshot contém 111 doentes, 5 059 episódios, 3 216 linhas de medicação e 101 alergias. Não é o mesmo snapshot da inspeção de 13/10; ver hashes em `data/source-manifest.json`. O doente selecionado, adulto e sem óbito registado, tem um registo original de ticagrelor (`1116635`, descrição `ticagrelor 90 MG Oral Tablet`), com início/fim em **24/12/2024**. O importador conserva 55 eventos desse doente (episódios, medicação e alergias existentes), IDs e ligações aos episódios. Não inventa alergias quando faltam linhas, nem interpreta ausência como «sem alergias».

**Adaptação PT separada.** O snapshot tem origem sintética dos EUA; não é uma população portuguesa. `data/scenarios.json` acrescenta, explicitamente, a prescrição do cenário de setembro de 2026, uma reconciliação de outubro e o diálogo. Estes factos são de autoria, não saídas nativas Synthea. O V01 é uma instanciação técnica adaptada do dossier, não uma reprodução integral da sua história clínica nem uma extensão clinicamente validada do doente escolhido. Não se infere toma atual a partir do registo histórico de 2024, nem se importa uma dose para a conversa. A correspondência `1116635 → ticagrelor` é limitada à descrição presente no CSV; não estabelece CNP, comercialização ou equivalência de produtos PT.

**NHS fornece apenas referência documental.** Foram inspecionadas duas notas de triagem/seguimento do [dataset NHS Silver](https://huggingface.co/datasets/NHSEDataScience/synthetic_clinical_notes), na revisão fixa `d7d81d80e9fbac31d0b12cf376c19107eeab4fa4`. Foram aproveitados os princípios de data/hora, histórico documentado, relato atual e plano em discussão. Os IDs e hashes estão no manifesto. Não se traduziram as notas, nem se juntaram factos, nomes, identificadores ou doentes NHS ao doente Synthea. O NHS não é uma fonte de factos em runtime.

**Notas próprias PT-PT.** `data/notes-pt.json` contém 55 notas curtas de autoria, geradas por templates a partir do ledger, com identificadores de suporte. Os dois acréscimos do cenário têm notas próprias. As verificações automáticas confirmam ligações e preservação de descrição/data; não substituem revisão linguística independente nem verificação médica da plausibilidade. Esses dois estados permanecem `pending`. Estas notas de histórico continuam a usar templates; o novo percurso por áudio usa um LLM para selecionar e reformular factos para revisão.

## Regra e evidência PT

Só se executa **R01**, já proposta na documentação: toma contemporânea de ticagrelor relatada e proposta de claritromicina. A fonte é o [RCM Brilique em português, EMA](https://www.ema.europa.eu/pt/documents/product-information/brilique-epar-product-information_pt.pdf), §§4.3/4.5, pp.3/6. O PDF foi descarregado e as secções verificadas em 31/10/2026; o hash coincide com o snapshot de 13/10. Metadados, hash e paráfrase curta estão em `data/rules.json`. O snapshot local está em cache ignorada pelo Git. A regra executável é uma interpretação provisória, não uma adjudicação clínica.

Os estados são `trigger`, `non-trigger` e `indeterminate`. `non-trigger` significa apenas que os predicados de R01 não se verificam no cenário. Não é uma declaração de segurança geral. Relatos desconhecidos, contraditórios ou frases não suportadas produzem avaliação incompleta. Uma prescrição ou um intervalo Synthea aberto não confirma toma efetiva.

## Contratos e fronteiras

Cada atualização transporta `patient_id`, `encounter_id`, `event_id`, `revision`, `speaker`, `effective_at`, `available_at` e origem. A e B recebem apenas o segmento/prefixo disponível e a evidência elegível; não recebem a lista futura de segmentos nem respostas esperadas. Primeiro filtra-se por doente e disponibilidade; depois interpreta-se o tempo clínico. Os dados originais não têm availability time: assumir disponibilidade no início do evento é uma **anotação de autoria**, identificada em cada evento. Um fim de intervalo posterior ao corte é ocultado. Este protocolo não reconstrói disponibilidade real de sistemas clínicos.

Uma revisão substitui a afirmação anterior com o mesmo `event_id`, preservando o diálogo/auditoria. Revisões fora de ordem são rejeitadas. O último relato temporal elegível informa o estado; relatos contraditórios no mesmo instante mantêm `conflict`. Afirmações históricas permanecem visíveis, sem se confundirem com o estado atual. Uma frase fora da gramática controlada invalida a completude da avaliação em vez de manter silenciosamente um alerta antigo.

O alerta tem um ID estável por doente/episódio/regra. Alterações recalculam, atualizam ou retiram esse alerta; as menções repetidas não criam vários alertas ativos. A correção do plano volta a ser avaliada. Inclui agora revisão, aprovação **simulada** de uma versão fixa e download de um documento HL7 FHIR R4 JSON. Ver [exportação e verificações](results/fhir-export.md).

Nos guiões, a extração é um adapter de frases exatas em `GRAMMAR`. No percurso por áudio, é a extração local documentada acima, com revisão humana obrigatória. B faz retrieval delimitado de eventos do ingrediente e das notas ligadas; não é um motor vetorial nem uma comparação experimental de RAG. Os nomes «agente A/B» representam papéis lógicos com orquestração fixa.

## Reproduzir a preparação

Os fixtures normalizados já permitem a execução offline. Para reconstruí-los:

```sh
python3 poc/consultation-replay/prepare_data.py --download
python3 poc/consultation-replay/build_scenarios.py
```

O primeiro comando obtém apenas fontes em falta e exige os hashes registados. O URL Synthea `latest` é mutável; se o conteúdo mudar, o script recusa-o. Não trocar hashes silenciosamente: recuperar o snapshot arquivado localmente ou rever e versionar novos fixtures. NHS está fixado por revisão. Uma alteração no PDF EMA também causa recusa. Downloads e linhas originais por evento ficam em `source-cache/`, excluída pelo `.gitignore` do projeto. Os fixtures derivados preservam referências de linha/hash; não é necessário redistribuir os corpora completos. A página oficial Synthea permite utilização dos dados; o data card NHS declara MIT, sendo usado aqui apenas como referência de organização. Não se reivindica uma licença geral para terminologias ou RCM.

`prepare_data.py` conserva os campos de origem e acrescenta a disponibilidade assumida; `build_scenarios.py` mantém os acréscimos separados. Não incluir reference labels em notas ou retrieval. Esta pasta é de desenvolvimento; não há split final ou avaliação clínica.

## Verificação e próximos passos

A suite cobre ativação/retirada, correções de toma/plano, citações, duplicados, negação, desconhecido, contradição, isolamento do doente, informação futura, documentação tardia, revisões inválidas e consistência factual limitada dos templates. Os resultados e a inspeção do painel estão em `results/verification.md`. São verificações do código, não resultados clínicos ou métricas de LLM.

Para a reunião: rever plausibilidade da ligação entre o histórico Synthea e os acréscimos PT, predicados/linguagem de R01, interpretação de exposição e prioridade do alerta. Depois: revisão independente das notas/casos, mais famílias Synthea, adapter LLM com avaliação própria, áudio sintético, comparação de condições do protocolo e adequação da exportação ao formato/perfil que vier a ser acordado com o destinatário. A PoC não implementa o módulo pré-consulta, diagnóstico, gravação de consultas reais, aprendizagem automática com correções ou integração hospitalar.

## Rever e exportar a consulta

Depois da última frase, clicar em **Rever e exportar**, ler o resumo e assinalar a revisão simulada. É possível acrescentar um comentário complementar, que não altera os factos estruturados. Clicar em **Aprovar versão em simulação** e depois em **Descarregar FHIR JSON**. Alterar o comentário exige nova aprovação; mudar ou repetir o guião limpa a aprovação anterior. O ficheiro contém apenas o retrato aprovado, com incertezas e proveniência. Propostas de medicamentos não se transformam em prescrições e alergias não avaliadas não são inventadas.

A exportação é local, sem assinatura profissional ou integração hospitalar. A PoC continua a exigir revisão clínica independente. O [registo da exportação](results/fhir-export.md) descreve o mapping, os 33 testes, os limites da validação por schema e os comandos de reprodução.
