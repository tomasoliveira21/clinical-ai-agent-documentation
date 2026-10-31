# Exportação HL7 FHIR R4 — PoC

A PoC permite terminar o guião, rever o retrato final, acrescentar um comentário, aprovar a versão em simulação e descarregar um documento FHIR R4 JSON. A aprovação é fictícia, sem autenticação clínica, certificado ou assinatura profissional. O formato é a proposta R4 4.0.1 já documentada, sem um perfil nacional ou destinatário hospitalar acordado.

## Utilização

1. Terminar todas as frases do guião.
2. Clicar em **Rever e exportar** (ou em **Rever versão final**, na secção 3).
3. Ler contexto, medicação relatada, plano, avaliação e estado de informação sobre alergias.
4. Acrescentar um comentário opcional. O comentário não altera os factos estruturados extraídos.
5. Assinalar a revisão simulada e clicar em **Aprovar versão em simulação**.
6. Clicar em **Descarregar FHIR JSON**.

Alterar o comentário exige nova confirmação/aprovação na interface. Uma nova aprovação substitui o ID anterior para efeitos de download. Repetir ou mudar de guião elimina a aprovação da sessão. A sessão é volátil: atualizar a página inicia um novo guião; documentos já descarregados permanecem retratos imutáveis da sua aprovação.

## Documento e semântica

Segue a estrutura [FHIR R4 Documents](https://hl7.org/fhir/R4/documents.html): `Bundle.type=document`, identificador, timestamp e `Composition` como primeira entrada. As referências internas são `urn:uuid:` e os recursos referenciados estão incluídos.

- `Composition`: nota final gerada a partir do estado revisto, comentário complementar e secções de contexto, toma relatada, plano, avaliação, alergias não avaliadas e proveniência.
- `Patient`: identificador sintético Synthea, sem importar nomes ou dados pessoais de pessoas reais.
- `Encounter`: episódio simulado, início/fim segundo o guião.
- `Practitioner`: revisor explicitamente fictício. `Composition.attester.mode=personal` representa apenas esta ação simulada, sem assinatura legal.
- `MedicationStatement`: relato de ticagrelor. `active` corresponde a toma atual **relatada**; `not-taken` a ausência atual relatada; `unknown` mantém toma desconhecida ou conflito. Dose e posologia não são inventadas. O tempo da avaliação não é apresentado como data de início da terapêutica.
- `Binary`: retrato JSON aprovado, incluindo estado final, diálogo com revisões, evidência e notas elegíveis, regras/fontes versionadas e nota revista. O SHA-256 do estado fica associado à aprovação.
- `Provenance`: liga o documento e os recursos clínicos ao snapshot e ao revisor fictício.

Claritromicina em discussão ou retirada fica no texto do plano. **Não se gera `MedicationRequest`**: nenhuma ordem de prescrição foi emitida. **Não se gera `AllergyIntolerance`**: a PoC não avaliou alergias e não as infere de registos ausentes. Os recursos e a narrativa estão marcados como sintéticos, com revisão clínica pendente. Ver [MedicationStatement](https://hl7.org/fhir/R4/medicationstatement.html), [Composition](https://hl7.org/fhir/R4/composition.html) e [Provenance](https://hl7.org/fhir/R4/provenance.html).

## Aprovação e integridade

O servidor constrói o resumo a partir do estado da sessão, após a última frase. O browser recebe um token associado ao conteúdo e à instância da sessão; não pode aprovar um token de outro guião/sessão. A confirmação tem de ser o booleano `true`. A aprovação fixa os bytes completos do documento e o seu hash. Downloads repetidos devolvem exatamente esses bytes.

O exportador verifica que o estado atual ainda corresponde à aprovação. Não aceita um ID inventado, substituído ou pertencente a outra sessão. O comentário é escapado na narrativa XHTML e fica preservado no snapshot; não é interpretado como código ou nova evidência clínica.

## Verificação e limites

- **33 testes Python** passaram: os 19 anteriores e 14 testes de exportação/aprovação.
- Verificação no navegador: bloqueio antes do fim/aprovação, revisão, confirmação, download, edição e nova aprovação, IDs antigos, reset, preservação de incerteza e isolamento de sessões. Sem erros JavaScript; layout móvel sem overflow.
- Os sete guiões e um ficheiro efetivamente descarregado no browser passaram o **JSON Schema oficial HL7 FHIR R4**, com zero erros.
- Verificações locais adicionais: primeira entrada Composition, referências internas, XHTML, hash do estado aprovado e correspondência da nota final.

JSON Schema verifica apenas parte da conformidade. Não foi executado o validador Java completo com terminologia/invariantes, nem um perfil português. Não se demonstra aceitação por um sistema hospitalar, correção clínica ou uma assinatura profissional. Ver os [níveis de validação FHIR](https://hl7.org/fhir/R4/validation.html).

Resultados: `fhir-schema-checks.json`, `fhir-browser-checks.json`, exemplos em `fhir-r4/` e capturas `fhir-approved-*.png`. São dados de desenvolvimento da mesma família V01, não oito doentes independentes.

## Reproduzir

A aplicação e os testes continuam sem dependências externas:

```sh
python3 -m unittest discover -s poc/consultation-replay -p 'test_*.py' -v
```

A validação opcional por schema usa `jsonschema==4.25.1` num ambiente isolado:

```sh
python3 -m venv poc/consultation-replay/.venv
poc/consultation-replay/.venv/bin/python -m pip install -r poc/consultation-replay/requirements-validation.txt
poc/consultation-replay/.venv/bin/python poc/consultation-replay/validate_exports.py
```

O ZIP oficial em `source-cache/fhir-r4-schema.zip` fica fora do Git. Para recuperá-lo, usar `https://hl7.org/fhir/R4/fhir.schema.json.zip` e conferir o SHA-256 registado em `fhir-schema-checks.json`. O script valida os exemplos de `results/fhir-r4/`; aceita outros ficheiros como argumentos. A app não contacta um servidor FHIR ou de terminologia durante o replay/download.
