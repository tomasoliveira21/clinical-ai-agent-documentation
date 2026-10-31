# Critérios e avaliação por artigo

## Inclusão no núcleo técnico

| Código | Regra |
| --- | --- |
| C1 | Consulta/QA, recuperação, síntese ou raciocínio temporal sobre registos de doentes; reconciliação de medicação/alergias ou segurança delimitada com evidência individual. Não é necessário que todas as componentes coexistam no mesmo artigo. |
| C2 | Método computacional ou benchmark com avaliação empírica da tarefa. Comparadores de regras/NLP/ontologias são aceites sem LLM. |
| C3 | Relatório integral permite identificar tarefa, dados, método e avaliação. |
| C4 | Artigo de revista/conferência/workshop ou preprint substantivo identificável. Assinalar preprints e procurar versão publicada. |
| C5 | Publicação de 01/01/2018 até 31/10/2026, com diferenças de campos de data documentadas por fonte. Fundamentos anteriores podem ficar no enquadramento. |
| C6 | Relatório integral em inglês ou português. Língua dos dados e língua do artigo são variáveis diferentes. |

Literatura médica QA baseada apenas em guidelines/literatura, exames de medicina, geração de moléculas, previsão de risco isolada, extração de entidades isolada e criação de notas apenas a partir de diálogo não entram automaticamente em C1. Geração/validação de dados sintéticos, terminologias, modelos de recuperação gerais e métricas podem permanecer como enquadramento. A ausência de acesso aberto não é um critério de exclusão.

## Exclusão por ordem

| Código | Motivo | Evidência necessária |
| --- | --- | --- |
| E1 | Fora do período | Ano/data de publicação claramente identificados. |
| E2 | Língua fora de inglês/português | Confirmar língua do relatório. Não inferir a partir da língua do corpus. |
| E3 | Tipo de publicação fora do núcleo | Revisão, editorial, comentário, protocolo sem resultados ou material sem relatório substantivo. Um artigo com revisão e benchmark empírico exige avaliação individual. |
| E4 | Não realiza tarefa C1 elegível | Título/resumo ou texto integral estabelecem outra tarefa. Se houver ambiguidade, manter como incerto. |
| E5 | Sem método/benchmark empírico C2 | Confirmar ausência de avaliação elegível. Não confundir falta de uma palavra-chave com falta de método. |
| E6 | Método/avaliação insuficientes após avaliação integral | Registar o que falta e a secção inspecionada. Não usar para texto não recuperado. |

Duplicados são removidos antes da triagem, sem E1–E6. Texto integral não recuperado tem estado próprio. Registar **um motivo principal** de exclusão segundo a ordem, podendo explicar motivos secundários nas notas. As referências antigas preservadas podem ser contexto e estar fora do núcleo; preservação não implica inclusão.

## Preencher a folha

1. Abrir a fonte e confirmar título, autores, ano, versão e relação com outros IDs.
2. Ler o resumo e, nos candidatos, obter o relatório integral. Atualizar o estado de texto integral.
3. Escolher `Incluir`, `Excluir`, `Contexto` ou `Incerto` na decisão do estudante. `Incluir` é decisão de elegibilidade após verificar C1–C6, não significa que a síntese ou avaliação de qualidade esteja terminada.
4. Se excluir, indicar E1–E6 e uma justificação específica. Se não obtiver o texto, usar `Não recuperado` no estado e não inventar E6.
5. Preencher o formulário de extração/qualidade para os candidatos centrais. Registar data/revisor no próprio formulário.

As notas de leitura anteriores mantêm a informação comunicada pelo estudante para 66 referências; verificar a versão antes de reutilizar resultados. As células em branco significam por confirmar, não zero, não aplicável ou leitura não feita.

## Avaliação técnica (sem pontuação PRISMA)

Extrair tarefa e pergunta clínica, origem do corpus, real/sintético, língua/país, modalidade narrativa/estruturada, unidade de análise, tamanho e splits, acesso temporal aos dados, risco de fuga temporal e contaminação, modelo/ferramentas/ontologia, baselines e ablações, referência de verdade, correção e métricas, citações/proveniência, omissões/alucinações/abstenção, métricas de alertas e falsos positivos, participação de clínicos e acordo, custos/latência, código/dados e limitações de transferência.

Usar `Adequado`, `Problema`, `Não descrito` ou `Não aplicável` com evidência de secção/página. Não transformar ausência de descrição em desempenho negativo. Não aplicar uma escala de risco de viés de ensaios clínicos a benchmarks NLP sem justificar a adaptação. Não somar uma pontuação arbitrária de qualidade para ordenar a inclusão.

Mapear cada candidato às comparações da tese: H1 narrativa vs estruturado vs combinado; H2 consciência temporal/estado em T; H3 representação semântica e consultas; H4 seleção de ferramentas/agência quando relevante. Resultados num benchmark público ou em dados reais de outro país não validam automaticamente casos sintéticos PT-PT.
