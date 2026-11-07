# Áudio local, filtro clínico e SNOMED CT — 07/11/2026

## Resultado implementado

O módulo 2 da PoC aceita microfone e upload, transcreve com Whisper small e usa Qwen2.5-7B-Instruct 4-bit para selecionar trechos clínicos. A sessão começa com o histórico sintético V01 já documentado. O exemplo escrito inclui motivo, medicação, proposta/retirada de claritromicina, cuidados, reavaliação em 48 horas e sinais de alarme; continua a ser de autoria e por validar clinicamente. O JSONL PNA não é carregado pelo runtime nem usado como respostas de referência.

O médico pode corrigir transcrição/intervenientes, separar falas, retirar/corrigir/acrescentar factos com citações, rever o registo e aprovar uma versão fixa em simulação. Qualquer correção revoga a aprovação. Há cinco conceitos SNOMED verificados, com descrições inglesas e rótulos clínicos PT de autoria; os restantes conceitos permanecem em texto para revisão. O plano é atribuído ao médico, não gerado como recomendação terapêutica.

## Modelos e reprodução

O [WAV original do teste](../data/audio-tests/doente-tosse-pt-pt.wav) foi preservado no repositório, com [manifesto e instruções de repetição](../data/audio-tests/README.md). É uma fala sintética do doente; não é o áudio da consulta completa do exemplo escrito.

Instalados num ambiente `.venv` próprio, Python 3.12, neste Mac Apple Silicon com 16 GB de memória. Os comandos estão no [README](../README.md). Inferência por caminhos locais, com modos offline de Hugging Face/Transformers, sem serviço remoto ou chave de API. Instalação/download exigem rede; os pesos/ambiente são ignorados pelo Git.

- [Whisper small em MLX](https://huggingface.co/mlx-community/whisper-small-mlx): transcrição em português. Implementação [MLX Whisper](https://github.com/ml-explore/mlx-examples/tree/main/whisper).
- [Qwen2.5-7B-Instruct 4-bit](https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit): modelo geral com instruções de extração clínica, não um modelo clinicamente validado. Implementação [MLX LM](https://github.com/ml-explore/mlx-lm).
- Repositórios, revisões, tamanhos e SHA-256 dos pesos em [local-models.json](../data/local-models.json). Uma exploração inicial de 1,5B apresentou omissões e não foi selecionada. Isto não é uma comparação experimental controlada entre modelos.

O modelo seleciona citações e contexto. Frases curtas, correspondência lexical com um catálogo fechado e verificações explícitas de familiar, negação e condição futura complementam a extração. As saídas iniciais chegaram a juntar contextos e omitir uma retirada de proposta. Para essa correção de segurança, uma verificação delimitada conserva a retirada explícita de claritromicina com fonte e marcador `explicit_plan_correction_guard`; não se atribui essa extração ao modelo. A indicação pronominal «retiro essa proposta» só é ligada automaticamente quando existe um único medicamento R01 nomeado no mesmo segmento. A ordem das citações dentro do segmento conserva a retirada posterior. Outras formulações/contextos podem continuar a falhar e requerem revisão.

## Verificações executadas

- **66 unit tests** passaram: replay anterior, revisão/exportação, negação/incerteza, citação/código inválido, separação de intervenientes, correções, isolamento e retirada de proposta. As respostas do modelo são substituídas por stubs apenas nestes testes unitários.
- **Transcrição real:** áudio PT-PT de 6,99 s produzido pela voz sintética Joana do macOS. Whisper devolveu tosse, negação de febre/dispneia e frase sobre futebol. Primeira medição: 3594 ms. [Resultado](audio-local-2026-11-07/asr-real-check.json).
- **Chrome + upload + MediaRecorder:** WAV sintético e dispositivo de microfone simulado pelo Chrome, com ASR e LLM reais. Confirmados seleção clínica, intervenientes por identificar a bloquear relatório, correção de papéis a permitir revisão, adição manual e separação de uma fala no cursor. O teste de microfone teve um pequeno erro de transcrição («o tosse») e truncou a última frase informal quando a gravação terminou; não foi uma avaliação com vozes humanas. [Resultado](audio-local-2026-11-07/audio-device-checks.json).
- **Contextos reais:** familiar com tosse, doente sem tosse, febre no passado/negada hoje e aviso futuro de dor torácica/dispneia. As afirmações atuais, familiares, históricas e futuras ficaram separadas após as verificações descritas. [Resultado](audio-local-2026-11-07/context-real-check.json).
- **Exemplo completo no Chrome:** cuidados, 48 horas, sinais de alarme e duração da queixa preservados; retirada de claritromicina produz `non-trigger` para R01; quatro observações atuais (tosse/rinorreia presentes, febre/dispneia negadas). Alterar texto oculta a revisão e desativa o download. Replay anterior carrega; viewport de 390 px sem overflow horizontal. [Resultado](audio-local-2026-11-07/browser-checks.json).
- **FHIR:** Bundle document, Composition inicial, referências resolvidas, snapshot imutável e integridade local; quatro códigos/valores correspondem aos factos aprovados. O [documento produzido no browser](audio-local-2026-11-07/consulta-audio-fhir.json) passou no JSON Schema oficial FHIR R4 sem erros. Não há MedicationRequest ou AllergyIntolerance inferidas. Esta verificação não é validação de perfil nacional nem aprovação clínica.

A duração de cada análise está nos JSON. No teste do ficheiro curto, o filtro demorou cerca de 14 s; no exemplo escrito completo, cerca de 49 s, sem compromisso de latência. A captação usa blocos completos de 12 s em fila, não streaming palavra a palavra; a fila pode crescer. Os resultados são testes de desenvolvimento, não métricas de sensibilidade/especificidade ou um corpus de teste independente.

## Limites que continuam abertos

Diarização automática; cobertura SNOMED integral e descrições oficiais PT/release RF2; validação de conceitos, medicamentos e regras por clínicos; interpretação temporal geral, prescrições, outras interações e alergias; autenticação/assinatura de um médico real; perfil/destinatário HL7. V02/V03 continuam documentados, não convertidos em novos percursos executáveis.

O médico pode falar naturalmente. A normalização acontece no texto revisto; não se exige que fale códigos. A aplicação só garante a preservação dos códigos do catálogo nas estruturas que verifica, não a correção clínica de toda a linguagem livre. Texto, citações, qualificadores e revisão permanecem necessários.

## Imagens verificadas

[Início desktop](audio-local-2026-11-07/inicio-desktop.png) · [Início mobile](audio-local-2026-11-07/inicio-mobile.png) · [Revisão após captação sintética](audio-local-2026-11-07/revisao-microfone.png).
