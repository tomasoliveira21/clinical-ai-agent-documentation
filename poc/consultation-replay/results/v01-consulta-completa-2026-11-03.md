# V01 — consulta com motivo, avaliação e plano final

Atualização de 03/11/2026. O novo guião recomendado `complete-consultation` tem nove falas. Os sete guiões anteriores continuam disponíveis como testes curtos.

1. O doente procura ajuda por tosse e corrimento nasal há três dias; nega febre, falta de ar e dor no peito.
2. Confirma o relato de toma de ticagrelor. O médico pondera claritromicina; R01 apresenta a preocupação documentada.
3. O médico retira a proposta. Depois da observação, regista que não encontra indicação de antibiótico naquele momento e que o antecedente cardíaco exige acompanhar a evolução.
4. Regista cuidados de suporte, respeitando restrições de líquidos já indicadas, reavaliação dentro de 48 horas e procura de ajuda mais cedo perante agravamento ou sinais de alarme.
5. O doente confirma que percebeu. O médico pode então rever o resumo, aprovar a versão em simulação e exportá-la.

O motivo, avaliação e plano são afirmações de autoria atribuídas ao médico fictício, com origem `authored_pt_dialogue`. Não são inferências diagnósticas do software nem factos originais Synthea. O plano não substitui claritromicina por outro antibiótico automaticamente. A decisão de não prescrever é uma decisão clínica estipulada para este caso, além da verificação R01; o alerta de interação, sozinho, não permite concluir se existe indicação de antibiótico.

## Fundamentação e revisão

[NICE NG120](https://www.nice.org.uk/guidance/ng120/chapter/Recommendations), §§1.1.1/1.1.7–1.1.8/1.1.15–1.1.17, distingue avaliação clínica, cuidados, sinais de agravamento e maior risco por comorbilidade. [NICE NG237](https://www.nice.org.uk/guidance/ng237/chapter/Recommendations) recomenda avaliar o quadro e explicar quando procurar ajuda. São referências para construir a história, sem transformar uma recomendação para doentes de baixo risco numa regra automática para este doente com antecedente cardíaco. Os resultados de pesquisa oficiais foram consultados em 03/11; a abertura direta dos capítulos devolveu403. Não se reivindica uma nova versão verificada de RCM ou uma norma nacional PT para este plano.

A escolha de 48 horas é um detalhe de autoria para revisão, não um prazo atribuído às recomendações citadas. Contexto, observação, necessidade de exames, plano e acompanhamento precisam de revisão clínica independente. Não foram inventados resultados de exames, doses ou uma prescrição substituta. R01 mantém a fonte Brilique e a sua interpretação provisória anterior.

## Comportamento implementado

O plano só aparece à medida que as falas chegam. Os sete controlos anteriores e as suas decisões mantêm-se. A nota final e as secções do documento FHIR incluem motivo, avaliação, cuidados, acompanhamento, sinais de alarme e confirmação do doente. Continua a não ser emitido `MedicationRequest`.

Verificação:39 testes automáticos, incluindo ausência de informação futura, manutenção/retirada do alerta, impedimento de revisão antecipada e presença do plano no ficheiro exportado. A verificação do navegador fica em `v01-completa/browser-checks.json`.
