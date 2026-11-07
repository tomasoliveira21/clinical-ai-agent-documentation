# Consulta fictícia V01 — 10 minutos

[Áudio MP3](consulta-v01-10min-pt-pt.mp3) · [Guião com tempos](guiao.md) · [Falas e tempos em JSON](timeline.json) · [Manifesto](manifest.json).

Consulta integral de autoria em **português de Portugal**, com **40 intervenções**, **1538 palavras** e **10:00 minutos** de áudio descodificado. O MP3 ocupa cerca de 4,8 MB. Há dois timbres sintéticos distinguíveis: ambos derivados localmente da voz Joana, com alteração de tom, mantendo PT-PT. As vozes são artificiais e não representam pessoas identificadas.

O diálogo desenvolve o V01 já documentado: tosse/rinorreia, negação de febre/dispneia/dor torácica, relato e confirmação de ticagrelor, proposta de claritromicina seguida da sua retirada, cuidados, reavaliação em 48 horas e sinais de alarme. Inclui conversa informal sobre trânsito/futebol, informação familiar e um sintoma passado para exercitar a distinção de contextos. Os factos adicionais são de autoria; não são eventos nativos Synthea. O plano e o caso continuam por validar clinicamente. Não foram usadas respostas do JSONL PNA na geração.

## Repetir o teste

1. Iniciar `./poc/consultation-replay/start-local.sh` na raiz do repositório e abrir http://127.0.0.1:8765. Se a página já estiver aberta, atualizá-la.
2. Escolher **Nova consulta** e **Conversa · confirmar intervenientes depois**.
3. Carregar `consulta-v01-10min-pt-pt.mp3`. A aplicação aceita agora até **15 minutos / 48 MB**.
4. Aguardar a transcrição e a análise local. A análise da consulta completa pode demorar vários minutos. Confirmar quem falou em cada segmento; dividir segmentos que juntem as duas pessoas. O guião e os tempos ajudam nessa revisão.
5. Corrigir palavras e voltar a analisar antes de preparar o relatório e aprovar em simulação. Rever sobretudo os nomes dos medicamentos. A proposta retirada não deve ser confundida com uma receita emitida; os sinais de alarme condicionais não são sintomas atuais.

O guião e a timeline são referências de autoria para comparação manual. Não são usados pelo transcritor para substituir o áudio nem para fingir diarização automática. A revisão dos intervenientes continua manual. Os tempos foram calculados na síntese e podem diferir das fronteiras que o Whisper escolhe.

## Verificações e limitações observadas

O ficheiro foi descodificado e transcrito integralmente com Whisper small local: 600 segundos e 129 segmentos na verificação inicial; os últimos segundos também foram transcritos. Foram observadas grafias erradas de claritromicina, como «Claritromocina» e «claretrumocina», e algumas palavras comuns. Não foram substituídas automaticamente pelas respostas do guião. Os números podem ser transcritos em algarismos, por exemplo «48 horas». Os limites técnicos e os testes estão no [registo da atualização](../../../results/audio-10min-2026-11-07.md).

Este é um teste funcional com vozes sintéticas; a fidelidade clínica, a diarização automática e o desempenho com pessoas reais continuam por avaliar.

## Regenerar localmente

Na raiz do repositório, num Mac com a voz Joana instalada e o ambiente local preparado:

```sh
poc/consultation-replay/.venv/bin/python poc/consultation-replay/data/audio-tests/consulta-v01-10min/generate_consultation.py
```

O script lê [dialogue.json](dialogue.json), sintetiza cada fala com `say`, aplica os dois timbres, junta as falas e ajusta moderadamente o ritmo para 600 segundos. O manifesto regista o fator aplicado e o SHA-256. Não se acrescentam longos silêncios para atingir dez minutos. Alterações de macOS/voz/FFmpeg podem produzir bytes diferentes; o MP3 fornecido é o input fixo para repetir exatamente o teste.
