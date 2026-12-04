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
- [references/detalhes.md](references/detalhes.md): salvamento frequente, commit seletivo, issue e PR, rastreabilidade, historico de entregas.

## Passos
1. Durante o trabalho, salvar no disco. Commit so do que tem ok do responsavel. Se o AGENTS declara "commit antes do ok, sem publicar", o commit sai antes e a ficha fica FEITO_AGUARDA_OK. Ficha APROVADO_AUTO nao tem o ok: sem commit nem push, mesmo com essa regra (`fila-de-pedidos`, passo 14).
2. Um commit por pedido aprovado. Mais de um pedido no mesmo commit so quando sao da mesma tela, com todos os numeros.
3. Mensagem: o corpo cita `Pedido N[, M]` e as linhas de autoria que o projeto exigir (quem executou, pedido do responsavel, se mudou estrutura visual). Commit que atende ficha nunca diz "nenhum pedido".
4. Antes de commitar: conferir diff completo, arquivos novos e excluidos. Adicionar caminhos exatos, nunca a pasta inteira (`git add -A`). Separar hunks quando o arquivo tem trabalho independente de outra IA e isso for seguro; se nao for, nao commitar o arquivo e avisar. Arquivo com parte feita e parte por fazer nao entra. Segredo, dado privado e gerado descartavel ficam fora.
5. Rodar as guardas do projeto. Nunca pular guarda, forcar, reescrever historico, resetar, stash ou checkout de arquivo.
6. Push para o destino autorizado. Push que publica: antes, migration aplicada e conferida no banco oficial (`prototipo-real`). Commit de prototipo usa o marcador do projeto que evita deploy, se existir. Confirmar que a ref remota recebeu o SHA. Falhou: anotar "commit feito, push pendente" na ficha, com o SHA; na proxima execucao retomar o push sem criar commit duplicado.
7. So depois do push confirmado: a ficha sai da fila (`fila-de-pedidos`) e o registro dos arquivos e limpo (`duas-ias`).
8. Projeto que declara entrega por issue e PR: seguir `references/detalhes.md`.
9. Entrega publicada ganha entrada no historico de entregas que o projeto declara (quem, commits, fez, conferiu, falta, desfazer), no mesmo commit.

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
- Push confirmado antes de tirar a ficha da fila [maquina*].
- Entrada no historico de entregas presente quando houve publicacao [leitura].

[maquina*] = verificador declarado pelo projeto; sem ele, leitura.

## Sem recurso
- Sem guardas no projeto: colar no aviso final a lista de arquivos do commit e a mensagem.
- Sem subagente: o mesmo executor confere o indice e depois o `fiscal` roda em outra passada.
- Sem hook ou menu de opcoes: `git diff --cached --stat` e `git status` a mao antes de commitar; pergunta ao responsavel em texto numerado.