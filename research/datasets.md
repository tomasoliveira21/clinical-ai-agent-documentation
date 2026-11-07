# Datasets sintéticos candidatos para a tese aceite

Decisão atualizada em **30 de outubro de 2026**; as contagens de inspeção abaixo continuam a corresponder aos snapshots de **13 de outubro**. A [Investigação 001](investigations/001-longitudinal-data.md) documenta a inspeção efetiva de ficheiros públicos, amostras de doentes, hashes e limitações. O desenvolvimento e a avaliação continuam a exigir históricos inteiramente sintéticos e notas em português, conforme a [formalização aceite](../docs/proposal/accepted-formalization.md).

## Direção aceite após a reunião

Segundo o [relato da reunião](../docs/meetings/2026-10-30-status.md), os orientadores aceitaram **eventos Synthea + NHS como referência de organização das notas + notas PT criadas para a tese**, com 2–3 casos a rever por médicos antes de construir o corpus. Os [três cenários para revisão](clinical-scenarios/README.md) são a primeira proposta. Ainda não correspondem a doentes instanciados em Synthea nem a históricos clínicos extraídos do NHS.

Usar os exemplos NHS para a organização documental. A terminologia PT exige revisão própria e os factos de doentes NHS não devem ser fundidos com doentes Synthea. Synthetic Hospital mantém-se como comparador secundário opcional. Ainda não há cohort final, mapping local de produtos ou revisão clínica concluída.

## Material didático recebido de Christophe — 07/11/2026

Foi acrescentado [explicacoes.jsonl, com 1095 explicações de questões](datasets/pna-christophe/README.md), associado à partilha discutida na reunião de 03/11. É referência de formação para preparar cenários, com metadados de modelo/confiança e sem enunciados ou gabarito oficial em campos próprios. A inspeção confirma estrutura e integridade; a autoria das notas e a revisão clínica não estão estabelecidas. A [seleção inicial e o plano de adaptação](datasets/pna-christophe/plano-adaptacao.md) mantêm os factos sintéticos e as respostas de avaliação separados das explicações. Este material não é um corpus de históricos de doentes e não altera a base Synthea/NHS/PT.

## Evidência dos snapshots inspecionados

| Recurso | Snapshot verificado e função | Trabalho necessário para a tese |
| --- | --- | --- |
| [Synthea CSV sample](https://synthetichealth.github.io/downloads.html) | ZIP inspecionado: 108 doentes, 5 571 episódios, 3 850 linhas de medicação e 105 linhas de alergias. Base estruturada preferida | Acrescentar notas PT verificadas, availability time separado, estados de verificação e mapping delimitado de produtos/regras locais. Interpretar intervalos abertos e point events explicitamente |
| [NHS synthetic notes, Silver](https://huggingface.co/datasets/NHSEDataScience/synthetic_clinical_notes) | Ficheiros inspecionados: 50 doentes distintos em 69 linhas de doentes, 69 admissões e 1 602 notas. Referência de organização de notas em episódios curtos | Usar exemplos de organização; escrever notas PT a partir do ledger escolhido. Antes de reutilizar linhas/textos de origem, resolver os problemas documentados de identidade, datas, encoding e termos de utilização |
| [Synthetic Hospital](https://github.com/sparkcpark/synthetic_hospital) | JSONL inspecionado: 1 268 doentes e 5 602 episódios. Comparador secundário de retrieval entre episódios | Auditar disponibilidade de estados/labels, contradição de medicação observada, exposição de labels pelo simulador, termos de terminologia e adaptação PT. Labels/splits SQLite não auditados neste passe |

Registar as licenças e condições de utilização dos snapshots exatos selecionados. A disponibilidade pública e uma licença de software não estabelecem todos os direitos de redistribuição de dados/terminologias. O data card NHS declara MIT; o de Synthetic Hospital inclui condições próprias de terminologia/fontes; o gerador Synthea usa Apache-2.0. O material médico-educativo enviado por Christophe está guardado separadamente em `research/datasets/pna-christophe/`, com condições de utilização não especificadas no anexo; os corpora públicos completos desta tabela não foram importados para o Git.

A direção aceite é **Synthea com uma camada controlada de cenários PT sujeita a revisão independente**, ficando os casos/fontes finais e a revisão clínica por concluir. A decisão segue a adequação dos campos inspecionados. Os corpora em inglês são referências úteis, mas nenhum dos inspecionados oferece um benchmark PT longitudinal completo de medicação/alergias com labels revistos independentemente.

## Referências adicionais e exclusões

- [LongHealth](papers/P17-longhealth.md): notas longitudinais fictícias e QA escritos por médicos; útil para isolamento de doentes, cronologia e informação em falta. Nova inspeção dos ficheiros originais pendente.
- [ACI-BENCH](https://github.com/wyim/aci-bench): pares diálogo/nota de consulta encenada, sem ligação longitudinal entre doentes. Avaliação documental anterior; sem novo download neste passe.
- [Brazilian Portuguese anaphylaxis](https://huggingface.co/datasets/matos1012/brazilian-portuguese-anaphylaxis): apenas o subconjunto documentado como sintético é candidato a referência linguística; sem nova auditoria de ficheiros/composição ou validação de labels longitudinais de segurança.
- [MIMIC-IV-Note](https://physionet.org/content/mimic-iv-note/2.2/): notas reais desidentificadas, excluídas do corpus do protótipo; os estudos relevantes continuam na literatura.
- MTSamples: proveniência inteiramente sintética e termos atuais não verificados; não adotar como fonte sintética elegível.

## Requisitos de aquisição e avaliação

Usar o manifesto URL/data/hash da [Investigação 001](investigations/001-longitudinal-data.md) e fixar uma release/commit antes das experiências. Preservar IDs de doente/episódio, event/effective time, recording/availability time, passagens de origem, tipo de afirmação de medicação e verificação de alergia. Doentes sintéticos de fontes diferentes não correspondem entre si.

Verificar alterações de datas, negação, ingredientes, dose/via quando utilizadas e factos acrescentados/omitidos nas notas. Separar factos de origem, alterações do cenário e geração narrativa. Fazer o split por doente/família de cenários e manter reference labels fora de retrieval e tools dos agents. Plausibilidade sintética e resultados de benchmark não validam, por si, segurança clínica.
