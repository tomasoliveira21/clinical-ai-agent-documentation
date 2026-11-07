# Áudio sintético para repetir o teste — 07/11/2026

[Descarregar/ouvir o WAV](doente-tosse-pt-pt.wav). É o ficheiro efetivamente usado no teste de upload e como entrada do dispositivo de microfone simulado do Chrome. Foi preservado sem alterações; o [manifesto](manifest.json) regista hash, duração e formato.

É uma única fala do **doente**, gerada pela voz sintética Joana do macOS em PT-PT, com velocidade de 155 palavras/minuto:

> Bom dia. Tenho tosse há três dias. Não tenho febre nem falta de ar. Ontem vi um jogo de futebol.

Não contém uma conversa completa entre médico e doente. O exemplo completo de consulta continua em [audio-example.json](../audio-example.json), como texto de autoria.

Para um teste mais longo entre médico e doente, usar a [consulta fictícia de 10 minutos](consulta-v01-10min/README.md), com duas vozes sintéticas, guião e tempos por fala. Nesse ficheiro, escolher «Conversa · confirmar intervenientes depois».

## Repetir na aplicação

1. Iniciar a aplicação com `./poc/consultation-replay/start-local.sh` na raiz do repositório e abrir http://127.0.0.1:8765.
2. Clicar em **Nova consulta** e escolher **Doente** em «Quem vai falar?».
3. Carregar `poc/consultation-replay/data/audio-tests/doente-tosse-pt-pt.wav` no campo de ficheiro.
4. Aguardar a transcrição/análise e rever o resultado: tosse presente; febre e falta de ar negadas; cumprimento e futebol fora da informação clínica.
5. Preparar o relatório, rever e aprovar em simulação antes de exportar o FHIR. Não adicionar sintomas nem um plano que não constem desta fala.

Para testar a confirmação manual dos intervenientes, escolher **Conversa · confirmar intervenientes depois** antes do upload. A conclusão exige identificar quem falou e voltar a analisar.

Os resultados podem variar com modelos/configuração e condições de captação. No upload, é usado o WAV completo de cerca de 7 segundos. Na simulação de microfone, o navegador recaptou este WAV e a paragem manual pôde truncar a última frase; os bytes dessa recaptura não foram preservados. As [verificações anteriores](../../results/audio-local-2026-11-07.md) conservam os resultados observados. O objetivo é testar o percurso funcional, não medir desempenho clínico.
