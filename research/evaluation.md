# Avaliação da dissertação

A avaliação mede se a [aplicação durante a consulta](architecture.md) reconstrói o estado documentado da medicação e das alergias, apresenta as fontes corretas e conserva dúvidas e contradições. A unidade de avaliação é um caso sintético com um utente, histórico, sequência de falas e um ou mais instantes de corte. O [problema da dissertação](problem-statement.md) descreve as perguntas clínicas.

## Referências dos casos

- Preparar históricos e diálogos de autoria em português de Portugal. Incluir suspensão ou reinício referido, receita sem confirmação de toma, fim de registo, alergia documentada e negada, correção, dados em falta e fontes de outro utente ou disponibilizadas mais tarde.
- Para cada instante de corte, anotar o estado esperado, quando a informação passou a estar disponível, as falas e notas que o sustentam e o que deve ficar por esclarecer. Nos casos de correção, indicar que relato é substituído e que fontes independentes devem permanecer.
- Pedir uma revisão independente antes de fixar as referências de teste. Quando houver participação clínica, o revisor lê o histórico e a conversa e propõe ou verifica o estado esperado antes de ver a resposta da aplicação. Registar o revisor, a data, os desacordos e a respetiva resolução.
- Separar os casos de desenvolvimento do conjunto final por utente, família de cenários e variantes muito próximas. As referências de avaliação ficam fora das fontes consultáveis pela aplicação. As notas geradas a partir de registos Synthea servem de dados sintéticos para a aplicação. A avaliação final requer casos e referências revistos de forma independente.

## Comparações

| Experiência | Condições | Medidas |
| --- | --- | --- |
| Reconstrução de estado | Percurso completo e baseline que recebe o histórico e a transcrição em contexto longo, com o mesmo Qwen | Estado correto, fontes exatas, estado e fontes exatos em conjunto, itens adicionais e erros |
| Recuperação de notas | Ordenação por menções e recência, comparada com pesquisa híbrida sobre o mesmo histórico elegível | Recall@3, recall@6 e tempo de recuperação |
| Representação e inferência | Seleção em Python, SPARQL por tipos explícitos e a mesma pergunta genérica em SPARQL com e sem OWL RL | Fontes recuperadas, equivalência e diferenças, por exemplo na consulta por classe ou na ligação às notas de um conflito |
| Extração clínica | Texto com papéis indicados e áudio com transcrição e atribuição automáticas, usando as mesmas referências | Precisão e recall por categoria, casos exatos e erros por componente |
| Consulta por áudio ao vivo | Replay por blocos de 12 segundos em condições fixas, com a mesma conversa e apenas a evidência já disponível | Tempo até à transcrição e ao estado atualizado, filas de processamento, precisão e cobertura da atribuição de papéis |

A medida principal de estado e fontes exige que ambos coincidam com a referência. Aplicar o mesmo critério de fontes exatas às condições comparadas. A cobertura, medida separadamente, indica se a resposta inclui todas as fontes esperadas. Reportar os denominadores e distinguir uma fonte verdadeira de uma fonte que sustenta o facto apresentado. Os casos com dúvidas e contradições exigem verificar a apresentação do estado e das fontes relevantes.

Fixar, antes da avaliação final, o hardware, as versões e configuração dos modelos, as perguntas, os casos e o critério de pontuação. Registar a latência por etapa e verificar se os blocos de áudio acumulam atraso ao longo de uma consulta. Para diagnosticar erros, comparar a extração sobre a transcrição de referência com a extração sobre a transcrição do Whisper. Os replays com frases fixas são testes da lógica de estado e devem ser apresentados separadamente das medições do modelo de extração.

## Evidência de desenvolvimento disponível

| Ensaio | Resultado observado | Material reproduzível |
| --- | --- | --- |
| Estado, recorte temporal e fontes | Testes determinísticos de suspensões, dúvidas, contradições e correções. Verificação da representação RDF e dos exemplos OWL RL. | [Avaliador de estado](../poc/consultation-replay/evaluate_tracking.py) e [referências](../poc/consultation-replay/data/tracking-reference.json) |
| Extração por texto e áudio sintético | 26/27 casos exatos em texto e 20/27 com Whisper large-v3-turbo no áudio sintetizado. | [Avaliador de extração](../poc/consultation-replay/evaluate_extraction.py) e [resultados](../poc/consultation-replay/results/extraction-2026-11-28/) |
| Comparação com contexto longo | 8/10 casos exatos em estado e fontes no percurso completo e 4/10 na baseline. | [Avaliador da baseline](../poc/consultation-replay/evaluate_baseline.py) e [resultados](../poc/consultation-replay/results/baseline-2026-11-29/baseline.jsonl) |
| Recuperação e intervenientes | Conjuntos sintéticos e scripts para medir ordenação de notas e precisão e cobertura de atribuição de papéis. | [Recuperação](../poc/consultation-replay/evaluate_retrieval.py) e [intervenientes](../poc/consultation-replay/evaluate_speakers.py) |

Os casos ligados acima são de desenvolvimento e as suas referências aguardam revisão clínica independente. As conclusões da dissertação devem indicar os limites da amostra e do áudio sintético. Se houver apreciação por profissionais de saúde, registar também se conseguem localizar as fontes, perceber dúvidas e corrigir o registo. A exportação FHIR pode ser verificada quanto à correspondência com a versão aprovada e à integridade das referências.

O protocolo inicial de outubro, incluindo os exemplos de alertas farmacológicos, está disponível na revisão `f59bd42` deste ficheiro. Esses alertas pertencem ao trabalho futuro.
