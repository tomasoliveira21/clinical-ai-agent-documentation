# PoC — consulta sintética por segmentos

Implementada em **31 de outubro de 2026**, como percurso técnico de desenvolvimento do módulo 2 da [arquitetura](../../research/architecture.md). O cenário V01 e a regra R01 continuam **por validar clinicamente**. Esta PoC não altera a formalização aceite nem congela um corpus de avaliação.

## Referência didática para os próximos casos

Em **07/11/2026** foi registado o [material enviado por Christophe](../../research/datasets/pna-christophe/README.md), com 1095 explicações de questões PNA. O [plano de adaptação](../../research/datasets/pna-christophe/plano-adaptacao.md) identifica três referências para discutir casos futuros. A receção e preparação estão documentadas; não foram acrescentados novos percursos executáveis nem regras clínicas a partir dessas explicações. A família V01 existente tem origem independente e o JSONL não é carregado por nenhum agente ou retrieval desta aplicação.

## Terminologia clínica indicada

No seguimento registado em **07/11/2026**, Christophe indicou **SNOMED CT** para apoiar a normalização dos conceitos clínicos. A [nota de integração](../../research/terminology/snomed-ct.md) liga esta indicação à evolução do registo final. A implementação atual continua a preservar falas e secções narrativas; a identificação de conceitos SNOMED, o subconjunto/edição e as descrições PT ainda não estão implementados.

## Consulta V01 completa

O guião recomendado é agora **«Consulta completa: da tosse ao plano final»**, com nove falas: motivo da consulta, medicação relatada, alerta, decisão do médico, plano de cuidados, reavaliação e sinais de alarme. Depois da confirmação do doente, pode rever e exportar o resumo com esse plano. [Alterações, fundamentação e verificações](results/v01-consulta-completa-2026-11-03.md).

Os sete guiões anteriores são testes curtos da mesma família. O plano clínico foi escrito para demonstração e continua por rever clinicamente; a PoC preserva o que o médico fictício diz, sem diagnosticar ou escolher tratamentos.

## Exemplos mais fáceis de ler

Atualização de **03/11/2026**: falas mais simples, explicação dos medicamentos, notas legíveis e fontes do alerta acessíveis. O [resumo das alterações e verificações](results/clareza-2026-11-03.md) explica também os ajustes de datas e exportação FHIR apoiados pela revisão.

A aplicação executa **um caso, V01, com uma consulta completa e sete testes curtos**. Os outros dois exemplos, V02 e V03, estão no [dossier simplificado](../../research/clinical-scenarios/README.md); ainda não são percursos executáveis nesta PoC.

## Pergunta e resultado

É possível combinar um segmento da consulta com histórico narrativo/estruturado, respeitar a disponibilidade temporal e atualizar um alerta fundamentado após uma correção?

A demonstração executa duas tarefas lógicas concorrentes: A extrai afirmações de frases PT previamente definidas; B recupera os eventos e notas do doente disponíveis no instante do replay. Combina as afirmações, distingue toma relatada de registo de medicação e aplica apenas R01. O painel mostra conversa, evidência, notas, alerta e o seu percurso. A concorrência usa `asyncio.gather`; não demonstra inferência paralela, velocidade de LLMs ou desempenho em áudio.

## Executar

Requisito: **Python 3.10+**, apenas biblioteca standard; verificado com Python 3.14.3. Não é necessária uma API key, instalação de modelos ou acesso à rede para executar os fixtures já preparados.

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

**Notas próprias PT-PT.** `data/notes-pt.json` contém 55 notas curtas de autoria, geradas por templates a partir do ledger, com identificadores de suporte. Os dois acréscimos do cenário têm notas próprias. As verificações automáticas confirmam ligações e preservação de descrição/data; não substituem revisão linguística independente nem verificação médica da plausibilidade. Esses dois estados permanecem `pending`. Não há geração de narrativa por um LLM nesta versão.

## Regra e evidência PT

Só se executa **R01**, já proposta na documentação: toma contemporânea de ticagrelor relatada e proposta de claritromicina. A fonte é o [RCM Brilique em português, EMA](https://www.ema.europa.eu/pt/documents/product-information/brilique-epar-product-information_pt.pdf), §§4.3/4.5, pp.3/6. O PDF foi descarregado e as secções verificadas em 31/10/2026; o hash coincide com o snapshot de 13/10. Metadados, hash e paráfrase curta estão em `data/rules.json`. O snapshot local está em cache ignorada pelo Git. A regra executável é uma interpretação provisória, não uma adjudicação clínica.

Os estados são `trigger`, `non-trigger` e `indeterminate`. `non-trigger` significa apenas que os predicados de R01 não se verificam no cenário. Não é uma declaração de segurança geral. Relatos desconhecidos, contraditórios ou frases não suportadas produzem avaliação incompleta. Uma prescrição ou um intervalo Synthea aberto não confirma toma efetiva.

## Contratos e fronteiras

Cada atualização transporta `patient_id`, `encounter_id`, `event_id`, `revision`, `speaker`, `effective_at`, `available_at` e origem. A e B recebem apenas o segmento/prefixo disponível e a evidência elegível; não recebem a lista futura de segmentos nem respostas esperadas. Primeiro filtra-se por doente e disponibilidade; depois interpreta-se o tempo clínico. Os dados originais não têm availability time: assumir disponibilidade no início do evento é uma **anotação de autoria**, identificada em cada evento. Um fim de intervalo posterior ao corte é ocultado. Este protocolo não reconstrói disponibilidade real de sistemas clínicos.

Uma revisão substitui a afirmação anterior com o mesmo `event_id`, preservando o diálogo/auditoria. Revisões fora de ordem são rejeitadas. O último relato temporal elegível informa o estado; relatos contraditórios no mesmo instante mantêm `conflict`. Afirmações históricas permanecem visíveis, sem se confundirem com o estado atual. Uma frase fora da gramática controlada invalida a completude da avaliação em vez de manter silenciosamente um alerta antigo.

O alerta tem um ID estável por doente/episódio/regra. Alterações recalculam, atualizam ou retiram esse alerta; as menções repetidas não criam vários alertas ativos. A correção do plano volta a ser avaliada. Inclui agora revisão, aprovação **simulada** de uma versão fixa e download de um documento HL7 FHIR R4 JSON. Ver [exportação e verificações](results/fhir-export.md).

A extração é um adapter de frases exatas em `GRAMMAR`, não um extrator genérico de entidades/negação. B faz retrieval delimitado de eventos do ingrediente e das notas ligadas; não é um motor vetorial nem uma comparação experimental de RAG. Os nomes «agente A/B» representam papéis lógicos com orquestração fixa.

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
