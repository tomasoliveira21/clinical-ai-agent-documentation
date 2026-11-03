# Adjudicação de versões e famílias de contribuição

Data: 3 novembro 2026. O cutoff das queries permanece 31 outubro 2026.

Foram inspecionados individualmente os **153 pares candidatos**, incluindo **106/106** do ficheiro congelado e 47 pares adicionais provenientes das notas de versões/relatos. Há ainda duas relações de fontes consultadas externas: P56/R1699 e P61/R0756. A identidade foi verificada por título, autoria, datas e tarefa/método/resultados do resumo ou por ligação editorial/arXiv explícita. A igualdade de título isolada não determinou qualquer união.

- 127 pares de relatos do catálogo: mesma contribuição, versões confirmadas.
- 26 pares: contribuições distintas.
- 0 pares sem resolução bibliográfica entre os candidatos avaliados.
- 114 famílias com vários relatos confirmados, cobrindo 235 registos.
- 1476 registos sem ligação de versão confirmada; 1590 componentes no catálogo completo de 1711.

**Estas componentes do catálogo completo não são o número de estudos incluídos PRISMA.** As decisões finais de elegibilidade são aplicadas a este mapa na consolidação. Cada relato mantém o seu record_id; as 192 referências protegidas permanecem intactas. Ausência de ligação confirmada não prova independência de todos os estudos fora destes candidatos.

Famílias prioritárias confirmadas: LongHealth R0130/R1542, MedAlign R0172/R1532, MedAgentBench R0756/R0959, HELIOT R1563/R1692, emrQA R1500/R1669, DrugEHRQA R1520/R1665, EHRNoteQA R1546/R1667 e RGAR R1576/R1690. HELIOT R1692 permanece NR. MedAgentBench R0756 foi apreciado por versão de autor identificada arXiv2501.14654v2; o texto editorial NEJM continua não recuperado e Qeios R0959 permanece NR. A relação de versões não transfere leitura de um texto para outro.

HELIOT tem Related DOI explícito no arXiv 2409.16395. P56/R1699 tem Related DOI explícito no arXiv 2508.14817v2 e **nove** autores correspondentes. Esse arXiv externo documenta a versão consultada; não é novo registo, hit de query ou relato dos 1711. O corpo final JAMIA não é alegado como consultado.

Contribuições distintas que não devem ser fundidas: equipas diferentes MEDIQA-CORR/MEDEC/MedGuards; NeuralArchEHR2025 versus2026; Traj-CoA versusTraj-Evolve; NaranjoR0213/R0214; MRI608casosmultiespecialidade versus250casoscoluna (R0729/R0939); CD-Tron versus prompting/ensemble no mesmo corpus (R1098/R1132); coleção de testes versus indexação contextual (R1422/R1440); taxonomia de queriesR1402 versus avaliaçãoIRR1427/R1434. Reutilização de coorte/benchmark/autores não basta para identidade da contribuição.

Diferenças editoriais de amostra, modelos, resultados ou autoria estão documentadas no motivo de cada relação. Datas conflitantes emR1601,R1602,R0944 eR1699 permanecem explícitas no JSON de resumo; não foram corrigidas por inferência.

Artefactos: study-version-adjudication.json (provas e decisões), study-version-family-map.json (record_id→família), study-version-families.json (membros/arestas/fontesexternas), study-version-primary-evidence.json e study-version-summary.json. Validação: cobertura106/106e153/153, quotes≤20palavras com localizaçãoexata,1711registos mapeados uma vez, nenhuma arestaDISTINCT dentro de componenteSAME. Nenhuma decisãoTA/FT ou referência protegida foi alterada.

Atualização final: a 155.ª adjudicação associa R0756 à fonte externa arXiv2501.14654v2 por sete autores,300tarefas/100perfisFHIR e resultado69,67% coincidentes. O mapa de famílias não foi refeito nem alterado; apenas se acrescentou a versão consultada à família existente. Não há novo record_id ou hit.
