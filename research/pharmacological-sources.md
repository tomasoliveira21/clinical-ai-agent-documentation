# Conhecimento farmacológico para a experiência sintética no contexto português

Atualização de **30 de outubro de 2026**. As verificações originais das fontes mantêm a data de 13 de outubro; a nova verificação para os cenários está identificada abaixo. A [investigação de fontes portuguesas](investigations/002-semantic-medication-sources.md) contém o registo de fontes verificadas, os predicados das regras candidatas, as secções/páginas, os hashes dos snapshots e as limitações de acesso. É o registo detalhado de referência para esta investigação de recursos.

## Decisão atual

Priorizar os requisitos portugueses de reconciliação da medicação e registo de alergias, juntamente com um conjunto delimitado de passagens de RCM/SmPC aprovados em português para a primeira experiência. Usar recursos terminológicos para o mapping de ingredientes e produtos. Distinguir regras dos processos de prestação de cuidados no SNS, critérios de utilização/acesso a medicamentos e interações específicas dos produtos.

| Família de fontes | Função prevista | Evidência atual e limites |
| --- | --- | --- |
| Normas DGS de reconciliação/alergias; SPMS/CTC CPARA | Requisitos de informação no contexto português, reconciliação de fontes e registo de alergias | Fontes verificadas na Investigação 002; não constituem uma tabela completa de pares de medicamentos |
| INFARMED FNM/CNFT | Critérios de utilização de medicamentos e procedimentos de acesso específicos do SNS | Selecionar e verificar um módulo terapêutico quando necessário; não transformar critérios de acesso/económicos em labels de risco para o doente |
| INFOMED e RCM aprovados; SmPC da EMA em português | Evidência versionada de contraindicações/interações específicas de produto | Existe um registo de evidência R01–R03; R04 é uma nova candidata de hipersensibilidade a amoxicilina para revisão médica. Identificadores nacionais, comercialização e adjudicação clínica das regras continuam pendentes |
| RxNorm/RxNav | Mapping de nomes/códigos de medicamentos provenientes de Synthea | Recurso de mapping; não está previsto para deteção de DDI. A funcionalidade de interações de RxNav foi descontinuada; verificar a correspondência com as identidades locais |
| openFDA labels | Texto regulamentar suplementar opcional | Contexto de produtos dos EUA e campos variáveis; não é a fonte principal de regras PT nem um catálogo completo de pares |
| DDInter | Descoberta opcional de pares e comparação de cobertura | Candidato anterior, sem download ou correspondência com produtos PT neste passe; verificar release, campos e condições de utilização antes de usar |
| DrugBank / DrugCentral | Mapping e conhecimento suplementares, sujeitos a condições | Acesso, licença e cobertura da tarefa exigem verificação atual. A implementação do protótipo PT não deve depender de acesso por confirmar |

As observações anteriores sobre disponibilidade/licenças foram verificadas em 22 de setembro e não devem ser apresentadas como acesso atual novamente confirmado. Não foi importado ou redistribuído um corpus farmacológico.

## Requisitos das regras e do mapping

Registar ID da regra, ingrediente/produto abrangido, predicados de contexto, título e secção da fonte, versão/hash exatos, categoria da proposição, link de evidência e estado de adjudicação. Preservar as condições da fonte, em particular a diferença entre contraindicação e precaução e as condições dependentes da indicação terapêutica. O RCM de um produto é evidência documental; a sua transformação em predicados executáveis é uma etapa separada que exige verificação.

No mapping PT, preservar DCI, identidade de marca/genérico, forma/dosagem, CNP/registo quando verificado, titular da AIM e provenance. Um código terminológico dos EUA, uma autorização europeia e a comercialização atual em Portugal são factos distintos. Identificar explicitamente os mappings por resolver.

## Significado da avaliação

Se os alertas de referência e as regras do sistema usarem a mesma fonte, a experiência mede o retrieval e a aplicação corretos desse conhecimento delimitado; não estabelece verdade clínica independente. Testar separadamente entity/state extraction, suporte da fonte, aplicabilidade das regras e alertas end-to-end. Não tratar pares ausentes como negativos seguros ou alergias não documentadas como ausência confirmada. O [protocolo de avaliação](evaluation.md) define os estados de referência `trigger`, `non-trigger` e `indeterminate`.

A cobertura inicial fundamentada nas fontes inclui exposição contemporânea a ticagrelor/claritromicina, hipersensibilidade confirmada a ticagrelor e uma precaução apixabano/NSAID (AINE). A extensão de 30 de outubro documenta hipersensibilidade à própria amoxicilina (R04), apoiada no texto de RCM harmonizado alojado no INFARMED, ainda por verificar quanto ao produto/versão e à interpretação clínica. Os [três cenários para revisão](clinical-scenarios/README.md) aplicam R01, R04 e R03 sem afirmar validação. Outros pares, alergias com reatividade cruzada, ajustes de dose e cobertura abrangente de medicamentos PT ficam fora do conjunto inicial até terem fontes explícitas e revisão.
