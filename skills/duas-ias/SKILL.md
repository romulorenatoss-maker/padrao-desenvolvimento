---
name: duas-ias
description: "Use quando outra IA ou outra sessao trabalhar na mesma pasta ou no mesmo arquivo: registrar quem mexe em cada arquivo, nunca sobrescrever, testar de novo o que mudou depois do teste."
---

# Duas IAs

## Quando usar
- Claude e Codex (ou duas sessoes) no mesmo projeto e na mesma pasta.
- O arquivo tem mudanca que nao e sua; "o outro mexeu", "esta ocupado", "quem alterou isso?".
- Antes de escrever em arquivo comum (tema, script ou estilo compartilhado).
- Antes de TODA escrita, mesmo de um rotulo, em projeto cujo AGENTS declara registro entre IAs em `VERIFICADORES`.

## Consulte antes
- AGENTS do projeto, campo `VERIFICADORES`: o mecanismo de registro que o projeto declara (Exemplo Mixupa: `node scripts/documentacao/lote.js painel|coordenar`).
- Ficha do pedido: `fila-de-pedidos`.
- `references/registro.md`: campos, estados, comandos equivalentes, classificacao de impacto e limites.

## Passos
1. Pasta unica na branch combinada. Proibido trocar de branch, criar worktree, usar stash, reset, checkout/restore de arquivo ou clean: tiram do disco o trabalho da outra IA.
2. Antes de escrever: ver o registro dos arquivos (quem, pedido, desde quando) e registrar os seus. O registro e POR ARQUIVO, nao por tela; arquivos diferentes da mesma tela andam em paralelo. Campos: quem, pedido, estado (em edicao | parado), ensaio (o que foi testado e a impressao do conteudo naquele momento) e aprovacao (ok do responsavel naquele conteudo; APROVADO_AUTO nunca grava este campo).
3. Arquivo ocupado: quem registrou primeiro fica com ele ate liberar; so ele fica intocado: fazer o resto do pedido (os arquivos que nao dependem dele) e voltar ao fim; liberou: antes de escrever nele, reler o arquivo e o diff da outra IA (passo 4), e dizer isso no plano; nunca sobrescrever nem apagar o registro alheio; liberar somente a propria reserva; registro alheio duvidoso nao se quebra por suposicao. Tentar de novo antes do aviso final; continuou ocupado: gravar na ficha, em `O que falta`, "BLOQUEADO: <arquivo> em edicao por <outra IA> desde HH:MM" e avisar "Pedido N nao feito: <arquivo> em edicao por <outra IA> desde HH:MM".
4. Antes de alterar, e sempre ao pegar um arquivo que estava ocupado, reler o arquivo como esta no disco e, se outra IA mexeu, o diff dela; alterar por cima preservando o trabalho dela. Nunca gravar copia inteira guardada antes (cache, rascunho, versao do Git). Registro que caiu por tempo: reler o diff e registrar de novo antes da proxima escrita.
5. Escreveu: atualizar o registro so dos arquivos escritos. Testou: gravar o ensaio; o teste vale so depois da ultima alteracao, inclusive a feita ao pegar arquivo antes ocupado. Ensaio VENCIDO: arquivo alterado depois do teste, por qualquer IA, perde o ensaio e e testado de novo antes de mostrar.
6. Arquivo comum: registrar, escrever e liberar no mesmo turno. Registro e sinal de edicao ativa: nao segurar ate o aceite, o commit ou o push.
7. Mudanca que alcanca o trabalho da outra IA (contrato, dado, evento, consulta, estado): classificar o impacto com evidencia conforme `references/registro.md`. Parte dependente nao e publicada pela metade.
8. Arquivo com trabalho das duas so entra em commit inteiro (`salvar-no-git`): recarregar a tela, avisar "na aba X ha trabalho de <outra IA>: ...", mostrar e so com o ok gravar a aprovacao. Sem ok fica no disco, fora do commit. So um dos pedidos tem ok: pergunta 3.
9. Conflito na mesma linha ou regra vai ao responsavel com as duas alternativas (pergunta 1); nao vale "quem mexeu mais".
10. Arquivo parado pela outra IA de que voce precisa: perguntar (pergunta 2).
11. O registro se limpa no commit, pelo mecanismo do projeto ou a mao logo depois. Proibido arquivo de passagem, relatorio ou checkpoint.
12. Ler a tela, o prototipo ou o trabalho de outra IA nao exige reserva de edicao; analisar e so leitura; mexer, juntar ou publicar so com ordem do responsavel. Nao alegar que a outra sessao foi avisada, leu ou recarregou.
13. Pedido dividido entre as duas: bilhetes de `dividir-agentes` na ficha.

## Perguntas ao responsavel
1. "Em [tela], [IA A] e [IA B] mudaram o mesmo trecho de [arquivo]: A = ..., B = .... Qual fica?"
   - Ficam as duas, nesta ordem (Recomendado): junto as duas mudancas e mostro.
   - So A: a mudanca de B sai desse trecho.
   - So B: a mudanca de A sai desse trecho.
   - Outra: descreva.
2. "O arquivo X ficou pela metade por [outra IA] (Pedido M, parou HH:MM). O que faco?"
   - Termino o que falta (Recomendado): concluo o Pedido M nesse arquivo e sigo o meu.
   - Deixo e faco so o meu: o Pedido M continua aberto na fila.
   - Desfaco o dela: retiro so a parte do Pedido M.
   - Outra: descreva.
3. "O arquivo da tela X tambem tem a mudanca de [outra IA] (Pedido M), ainda sem seu ok. Mostro agora para aprovar junto?"
   - Mostrar e aprovar junto (Recomendado): os dois pedidos entram no mesmo commit.
   - Esperar o Pedido M; o N fica so no disco: nada e salvo no Git agora.
   - Outra: descreva.

## Onde documentar
- Quem mexe, ensaio e aprovacao: so no registro do mecanismo do projeto.
- Aviso de arquivo ocupado, resposta do responsavel e bilhetes: ficha do pedido (`fila-de-pedidos`).
- Nada versionado: nenhum arquivo novo nasce desta skill.

## O fiscal confere
- Registros dos arquivos do pedido sem VENCIDO, SEM TESTE nem ALTERADO SEM REGISTRO [maquina*].
- Reserva propria em cada arquivo do commit [maquina*].
- Trabalho da outra IA mostrado ao responsavel antes do commit [leitura].
- Nenhum arquivo temporario de passagem deixado [leitura].
- Lista completa do fechamento: `fiscal`. [leitura]

## Sem recurso
- Sem hook (Codex ou shell): os mesmos passos por comando a mao, na ordem de `references/registro.md`.
- Sem mecanismo nenhum no projeto: `git status` e `git diff` do arquivo antes de escrever; anotar na ficha "<IA> editando <arquivo> desde HH:MM" e apagar a anotacao no commit. Anotacao nao e trava: reler o disco antes de cada escrita.
- Sem verificador do projeto ([maquina*]): conferir por leitura do registro e do diff.
- Sem menu de opcoes: numerar as respostas (1, 2, 3 e "Outra: descreva") e aceitar pelo numero.
- Sem subagente: nada muda; esta skill nao depende de subagente.
