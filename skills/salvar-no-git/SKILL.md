---
name: salvar-no-git
description: "Use quando salvar commit, push ou PR de pedido aprovado e fiscalizado, sem incluir trabalho alheio."
---

# salvar-no-git

## Quando usar
- Pedido conferido e autorizado para commit, push ou PR; comandos "salva", "commita", "sobe" e "salvar aprovados".
- Publicacao do produto: consultar `prototipo-real`, nao inferir autorizacao de deploy.

## Consulte antes
- AGENTS: branch, autoria, protecoes e destino; ficha em `fila-de-pedidos`; laudo sem falha de `fiscal`; reservas de `duas-ias`.
- Abrir apenas a secao pertinente de [detalhes](references/detalhes.md): [commit](references/detalhes.md#commit-seletivo), [PR](references/detalhes.md#issue-pr-e-publicacao-sem-atrasar-o-prototipo), [marcos](references/detalhes.md#conferencia-por-etapa), [rastro](references/detalhes.md#rastreabilidade-de-entrega).

## Passos
1. Salvar no disco nao e aprovar. Commit exige ok; `APROVADO_AUTO` nao autoriza commit/push. Excecao: AGENTS permite commit antes do ok, **sem publicar**; marcar `FEITO_AGUARDA_OK` (nao vale para `APROVADO_AUTO`).
2. Um commit por pedido; agrupar so pedidos aprovados da mesma tela, citando todos os numeros. Mensagem: `Pedido N[, M]` e campos de autoria do AGENTS (executor, pedido e efeito visual quando exigidos); nunca "nenhum pedido" para ficha atendida.
3. Conferir diff integral, novos/excluidos e documentos; selecionar caminhos exatos, nunca `git add -A`. Separar hunks so se o contrato permitir, entre unidades completas/aprovadas e com verificacao propria. Arquivo compartilhado por outra IA entra **inteiro**, integrado e aprovado; caso contrario fica fora. Excluir incompletos, segredos, dados privados, registros simulados, dumps/volumes e descartaveis, inclusive nas fontes de prototipo.
4. Rodar guardas e comparar indice exato com candidato fiscalizado. Qualquer delta posterior invalida provas afetadas: repetir `verificar`/`fiscal`. Proibido pular guardas, force, reset, stash, checkout de arquivo ou reescrever historico.
5. Push somente ao destino autorizado; aplicar a [fiscalizacao de dados no Git e no deploy](../fiscal/references/lista.md#fiscalizacao-de-dados-no-git-e-no-deploy) ao indice/historico a enviar. Se publicar, cumprir as etapas de fonte/artefato e migration no banco oficial (`prototipo-real`). Prototipo usa marcador anti-deploy quando existir; isso nao libera dados no Git. Confirmar SHA remoto; se falhar, registrar SHA e "commit feito, push pendente", retomando **sem duplicar commit**.
6. Projeto com issue/PR: seguir [fluxo de PR](references/detalhes.md#issue-pr-e-publicacao-sem-atrasar-o-prototipo). Conferir as [etapas](references/detalhes.md#conferencia-por-etapa); encerrar so apos push e ultimo marco exigido (merge/deploy quando aplicavel), preservando proveniencia e fila.
7. Registrar no mesmo commit quem fez, conferiu, mudou, falta e como desfazer. Antes do SHA, usar ID da entrega; resolver vinculo depois pelo Git/PR, sem amend circular.

## Perguntas ao responsavel
- Nenhuma propria; conflito com outra IA: `duas-ias`; publicacao: `prototipo-real`.

## Onde documentar
- Commit: pedido e autoria; issue/PR: [detalhes](references/detalhes.md#rastreabilidade-de-entrega); publicacao: historico de entregas.

## O fiscal confere
- Autoria valida e cada pedido com ficha [maquina*]; indice so com lote aprovado, sem trabalho alheio [leitura].
- Nenhum atalho proibido; guardas e laudo do candidato exato [leitura].
- Registros simulados ausentes do indice e de todos os commits novos a enviar, mesmo os adicionados e depois removidos [leitura].
- Push/SHA e ultimo marco confirmados; proveniencia preservada; historico presente se publicado [leitura].
- [maquina*] so quando houver verificador declarado; sem ele, leitura e `NAO_EXECUTADO` para prova mecanica.

## Sem recurso
- Sem guardas: relatar lista exata de arquivos e mensagem; nao afirmar validacao automatica.
- Sem subagente: fiscal em passada separada, declarar ausencia de independencia.
- Sem hook/menu: conferir `git diff --cached --stat` e `git status`; perguntas em texto numerado.
