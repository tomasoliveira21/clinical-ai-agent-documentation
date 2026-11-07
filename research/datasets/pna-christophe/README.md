# Material didático enviado por Christophe

Adicionado em **07/11/2026**, após o Tomás comunicar a receção do ficheiro. Corresponde à proposta de partilha de material de formação discutida na [reunião de 03/11](../../../docs/meetings/2026-11-03-status.md), sobretudo em 17:57–21:35 e 24:01–27:29. A reunião referia um possível Markdown; o anexo efetivamente fornecido é JSONL.

## O que está guardado

- [explicacoes.jsonl](explicacoes.jsonl): cópia integral do ficheiro fornecido, sem reescrever os registos.
- [source-manifest.json](source-manifest.json): origem comunicada, hash, data de importação e papel no projeto.
- [dataset-profile.json](dataset-profile.json): contagens e inspeção estrutural reproduzíveis.
- [audit_dataset.py](audit_dataset.py): verifica integridade e estrutura; não valida decisões médicas.
- [plano-adaptacao.md](plano-adaptacao.md): seleção inicial de referências para preparar cenários da PoC.

O ficheiro tem **1095 registos com IDs distintos**, identificados como PNA2018–PNA2025, distribuídos por **25 especialidades**. Todos têm `resumo`, `pistas`, explicações das opções A–E, `armadilha`, `conceitos`, `confianca`, `nota_docente`, `modelo` e `custo_usd`. Os IDs e a correspondência aos exames originais são dados fornecidos; não foram confirmados contra os enunciados oficiais.

## Como interpretar os campos

| Campo | Conteúdo observado | Uso no projeto |
| --- | --- | --- |
| `id`, `especialidade`, `tema` | Identificação e classificação do registo | Rastrear a fonte de inspiração de cada adaptação |
| `resumo`, `pistas` | Síntese do caso e explicações de elementos considerados relevantes | Apoiar a preparação de um caso; contêm já interpretação e conclusões, não são uma transcrição neutra do doente |
| `opcoes` | A–E, cada uma com `explicacao` e `seria_certa_se` | Material de estudo/revisão; não há campo autónomo para o texto original das opções ou a letra oficial correta |
| `armadilha`, `conceitos`, `nota_docente` | Comentários didáticos; 1046 notas não vazias | Rever limitações; o nome `nota_docente` não comprova autoria ou aprovação humana |
| `confianca` | `alta`:1032; `media`:62; `baixa`:1 | Metadado do material, sem calibração ou validação clínica documentada |
| `modelo`, `custo_usd` | Todos registam `claude-opus-5-5` e um custo numérico | Preservar como metadados fornecidos; não constituem escolha de modelo/custo para a tese nem verificação externa da execução |

Não há campos próprios `enunciado`, `pergunta` ou `resposta_oficial`. Algumas explicações indicam uma opção como correta, mas não se extrai automaticamente uma resposta de referência a partir dessa redação. O envio por Christophe não implica que cada explicação tenha sido validada por um médico. O ficheiro não fornece uma licença de redistribuição nem estabelece que as histórias sejam doentes reais ou inteiramente sintéticos. Trata-se de uma cópia local solicitada pelo estudante; não foi publicado numa plataforma externa.

## Utilização prevista na tese

Usar como **referência didática para escrever casos novos**, preservando o ID e os campos que inspiraram cada decisão. Os inputs dos agentes devem ser os factos, notas e trechos da conversa sintética que já estejam disponíveis naquele instante. Explicações, respostas esperadas e comentários avaliativos ficam separados para revisão e avaliação.

Synthea mantém-se como base dos eventos sintéticos, NHS como referência de organização das notas e RCM/fontes regulamentares verificadas como base das regras delimitadas. Uma explicação de exame não se transforma automaticamente numa regra de prescrição, num diagnóstico do assistente ou numa recomendação aplicável ao caso da PoC. Antes de fixar um novo caso, rever o enunciado/gabarito quando disponíveis e obter revisão clínica independente.

A [PoC atual](../../../poc/consultation-replay/README.md) continua com a família V01. Não se atribuiu retroativamente V01–V03 a este ficheiro. Esta coleção também não altera queries, contagens de artigos ou decisões PRISMA.

## Reproduzir a inspeção

Na raiz do repositório:

```sh
python3 research/datasets/pna-christophe/audit_dataset.py
```

O comando exige a hash do anexo recebido, verifica os 12 campos, IDs únicos, tipos e opções A–E e escreve o perfil. A inspeção automática é estrutural, não uma revisão do conteúdo clínico.
