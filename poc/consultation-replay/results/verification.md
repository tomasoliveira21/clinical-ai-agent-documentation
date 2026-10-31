# Verificação da PoC — 31/10/2026

## Execução

- Python 3.14.3; biblioteca standard para preparação e execução da PoC.
- `python3 -m unittest discover -s poc/consultation-replay -p 'test_*.py' -v`: **19 testes, todos passaram**.
- Sete variantes da mesma família V01 executadas. Sequências de labels/alertas em `scenario-results.json`.
- Replay de correção: `indeterminate → trigger → non-trigger`; alertas ativos `0 → 1 → 0`. Rasto em `correction-trace.json`.
- Fontes locais verificadas por SHA-256: ZIP Synthea, CSV NHS e PDF EMA. Preparação dos fixtures reexecutada com verificação dos hashes.
- Synthea: 55 eventos para um doente; 55 notas curtas PT geradas; mais duas afirmações/notas de autoria no cenário positivo. A suite verifica descrição/data e suporte, não a adequação clínica da história.

## Painel

Verificado com Playwright e Google Chrome headless, numa instância separada: carregamento, avanço por segmentos, ausência de segmento futuro no painel de evidência, alerta na proposta, retirada na correção, incerteza no controlo e ausência de overflow horizontal a 390 px. Sem erros JavaScript. Capturas desktop e mobile inspecionadas visualmente; tipografia, quebras e cartões legíveis. Os testes do browser são QA da interface, não testes clínicos.

- `panel-alert.png`: desktop, segundo segmento, alerta provisório.
- `panel-mobile.png`: mobile, controlo indeterminado.

Os screenshots podem diferir apenas na apresentação de estados após ajustes de tradução; não são resultados experimentais. O código clínico não depende do browser.

## Limites

Não houve ensaio com LLM, áudio, doentes reais, revisão médica/farmacêutica ou validação linguística independente. A extração reconhece frases exatas. O caso ligado ao Synthea inclui acréscimos de autoria, separados dos dados originais. Sete variantes não são sete doentes nem um benchmark. Os tempos internos registados são diagnósticos locais, não um estudo de latência ou uma demonstração de funcionamento em tempo real.

## Redesign da interface

Em 31/10/2026, a interface foi atualizada e novamente verificada no Chrome em desktop e mobile. O percurso de ativação/retirada e o controlo indeterminado passaram sem erros JavaScript. As capturas atuais correspondem ao novo visual; as anteriores estão em `previous-ui/`. Ver `redesign.md` para alterações, escopo e limite de disponibilidade do Higgsfield. O motor e os fixtures permaneceram iguais.
