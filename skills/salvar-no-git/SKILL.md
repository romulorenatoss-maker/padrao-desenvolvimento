---
name: salvar-no-git
description: "Use quando for fazer commit, push ou PR: levar so o que foi aprovado e conferido, citar os numeros dos pedidos e nunca levar trabalho de outra IA sem o ok."
---

# salvar-no-git

## Quando usar
- Depois do ok do responsavel: "salva", "commita", "sobe", "salvar tudo", "salvar aprovados".
- Pedido aprovado e conferido que precisa virar commit, push ou PR.
- Publicar no real nao e esta skill: use `prototipo-real`.

## Consulte antes
- AGENTS do projeto: BRANCH_OFICIAL, regras de autoria de commit, PROTECOES_LOCAIS.
- Laudo do `fiscal` sem falha.
- Registro dos arquivos em `duas-ias` (trabalho de outra IA no mesmo arquivo).
- Ficha(s) do pedido em `fila-de-pedidos`.
- Consulte apenas a secao necessaria de [detalhes](references/detalhes.md): [commit](references/detalhes.md#commit-seletivo), [PR](references/detalhes.md#issue-pr-e-publicacao-sem-atrasar-o-prototipo), [marcos](references/detalhes.md#conferencia-por-etapa) ou [rastreabilidade](references/detalhes.md#rastreabilidade-de-entrega).

## Passos
1. Durante o trabalho, salvar no disco. Commit so do que tem ok do responsavel. Se o AGENTS declara "commit antes do ok, sem publicar", o commit sai antes e a ficha fica FEITO_AGUARDA_OK. Ficha APROVADO_AUTO nao tem o ok: sem commit nem push, mesmo com essa regra (`fila-de-pedidos`, passo 14).
2. Um commit por pedido aprovado. Mais de um pedido no mesmo commit so quando sao da mesma tela, com todos os numeros.
3. Mensagem: o corpo cita `Pedido N[, M]` e as linhas de autoria que o projeto exigir (quem executou, pedido do responsavel, se mudou estrutura visual). Commit que atende ficha nunca diz "nenhum pedido".
4. Conferir diff completo, novos e excluidos; adicionar caminhos exatos, nunca `git add -A`. Separar hunks so se o contrato permitir e as unidades estiverem completas/aprovadas; a selecao recebe verificacao propria. Arquivo com trabalho de outra IA segue `duas-ias`: commit inteiro, integrado e aprovado; pendencia nesse arquivo o mantem fora. Arquivo incompleto, segredo, dado privado e gerado descartavel nao entram.
5. Rodar as guardas e comparar o indice exato com o candidato do laudo final, incluindo documentos consolidados. Delta posterior invalida a prova afetada e volta a `verificar`/`fiscal` antes do commit (`references/detalhes.md`). Nunca pular guarda, forcar, reescrever historico, resetar, stash ou checkout de arquivo.
6. Push para o destino autorizado. Push que publica: antes, migration aplicada e conferida no banco oficial (`prototipo-real`). Commit de prototipo usa o marcador do projeto que evita deploy, se existir. Confirmar que a ref remota recebeu o SHA. Falhou: anotar "commit feito, push pendente" na ficha, com o SHA; na proxima execucao retomar o push sem criar commit duplicado.
7. Encerrar so apos push e ultimo marco exigido conferidos (integracao/publicacao se no alcance), com proveniencia preservada: [etapas](references/detalhes.md#conferencia-por-etapa). Ficha e registro seguem `fila-de-pedidos`/`duas-ias`.
8. Projeto que declara entrega por issue e PR: seguir `references/detalhes.md`.
9. Historico no mesmo commit: quem, commits, fez, conferiu, falta e desfazer; usar identidade da entrega antes de existir SHA proprio e resolver pelo Git/PR depois (referencia), sem amend circular.

## Perguntas ao responsavel
Nenhuma propria. Trabalho de outra IA no arquivo: perguntas de `duas-ias`. Publicar no real: `prototipo-real`.

## Onde documentar
- O commit e o registro permanente do pedido (numero, autoria).
- Entrega publicada: historico de entregas do projeto.
- Issue e PR: conforme `references/detalhes.md`.

## O fiscal confere
- Linhas de autoria presentes e validas [maquina*].
- Todo numero citado tem ficha na fila [maquina*].
- Indice contem so o lote autorizado, sem trabalho alheio [leitura].
- Nenhum atalho proibido no historico de comandos (add -A, force, reset, stash, --no-verify) [leitura].
- Push e ultimo marco exigido confirmados antes de encerrar; proveniencia preservada [leitura].
- Entrada no historico de entregas presente quando houve publicacao [leitura].

[maquina*] = verificador declarado pelo projeto; sem ele, leitura.

## Sem recurso
- Sem guardas no projeto: colar no aviso final a lista de arquivos do commit e a mensagem.
- Sem subagente: o mesmo executor confere o indice e depois o `fiscal` roda em outra passada.
- Sem hook ou menu de opcoes: `git diff --cached --stat` e `git status` a mao antes de commitar; pergunta ao responsavel em texto numerado.
