# Fila de pedidos — detalhes: ficha, estados e rito de aceite

Detalhe da skill `fila-de-pedidos`. Os numeros dos passos sao os mesmos do SKILL.md.

## Modelo do arquivo da fila

O projeto declara o caminho no campo `FILA_DE_PEDIDOS` do AGENTS. Um arquivo so, em pasta privada e ignorada pelo Git (a mesma dos backups e segredos locais). Exemplo Mixupa: `backup/temp/pedidos-tela.md`.

```
Ultimo numero usado: 312
Aprovacao automatica: DESLIGADA

## Sistema

### Pedido 305 — listas com 50 por pagina
- Modulo: Sistema
- Tela/aba: Sistema
- Plano: REAL
- Pedido do dono: "toda lista tem que ter 50 por pagina e exportar"
- Alcance e autorizacao: todas as listas; autorizado na conversa de 03/12
- Dependencias: nenhuma
- Estado: ABERTO
- Evidencia:
- Resposta do dono: pendente
- Documento dono: a definir
- O que falta: aplicar em Estoque e Compras

## Financeiro

### Pedido 311 — data de vencimento no modal de pagar
- Modulo: Financeiro
- Tela/aba: Financeiro > Movimentacoes > modal Pagar | /financeiro/movimentacoes
- Plano: PROTOTIPO
- Pedido do dono: "coloca a data de vencimento do lado do valor"
- Alcance e autorizacao: so o modal Pagar; autorizado em 04/12
- Dependencias: nenhuma
- Estado: FEITO_AGUARDA_OK
- Evidencia: abrir /financeiro/movimentacoes, clicar Pagar = campo ao lado do valor, grava e reabre com a data; perguntado em 04/12
- Resposta do dono: pendente
- Documento dono: docs/.../movimentacoes/TELA.md
- O que falta:

## Encerrados
- Pedido 309 — selo "a conferir" na lista — commit 4af5ad8
- Pedido 310 — botao duplicar — cancelado pelo dono em 04/12 (sem commit)
```

## Estados e transicoes

| Estado | Significa | Sai para |
|---|---|---|
| ABERTO | Nao feito, ou feito em parte e ainda nao mostrado | FEITO_AGUARDA_OK ao terminar e mostrar |
| FEITO_AGUARDA_OK | Construido e conferido; falta o ok do responsavel | APROVADO_FALTA_DOCUMENTAR com o ok; ABERTO com "precisa de alteracao" ou se o mesmo local mudar |
| APROVADO_FALTA_DOCUMENTAR | Ok dado; falta a regra no documento dono, o commit ou o push | Sai da fila (linha em Encerrados) depois do commit |
| APROVADO_AUTO | Verificado e sem reprovacao do fiscal com a aprovacao automatica ligada; o responsavel nao viu; so no disco | APROVADO_FALTA_DOCUMENTAR com o ok na revisao (marca MANUAL); ABERTO com ajuste ou falha |
| A_CONFIRMAR | Nao ha prova do estado | Qualquer um dos tres, pela prova ou pela resposta |

Marcas de pedido parado (inicio de `O que falta`, com Estado ABERTO): `PAUSADO pelo dono em <data>`, `BLOQUEADO por <impedimento>`, `RESPOSTA DO DONO a <pergunta>`. Cancelado pelo responsavel sai da fila com linha em Encerrados: "cancelado pelo dono em <data>".

## Passos — redacao completa

1. **Fila primeiro.** Ler a mensagem, abrir a fila e procurar por: rota ou rotulo da tela, modulo, palavras do pedido e sinonimos, todas as fichas de `## Sistema` e a lista de `## Encerrados`. Depois procurar na documentacao local (documento dono da tela ou regra) se a decisao ja esta gravada. So entao abrir outra skill. Ao retomar trabalho ou iniciar turno, reconciliar a fila com a conversa e com o estado atual das fontes: nenhum pedido falado fica fora da fila.
2. **Ja existe ou nao.** Existe na fila: dizer "Pedido N: voce pediu [frase], esta [estado]" e acrescentar o ponto novo na mesma ficha, corrigir o que mudou ou remover se o responsavel desistiu. Existe na documentacao como decisao aprovada: citar o documento e a regra, nao perguntar de novo; se a mensagem contradiz a decisao, ir ao passo 13. Acrescimo a pedido ou decisao que ja existe atualiza essa ficha, nunca cria outra. Nao existe: pedido cria a ficha antes de ler codigo ou escrever; pergunta de estado ("como ficou?") recebe "nao esta registrado", sem ficha nova e sem resposta pela memoria. Receber outro pedido nunca cancela, aprova nem apaga o que estava aberto.
3. **Numero e arquivo.** Regra unica: ficha nova = 1 + o maior entre a primeira linha (`Ultimo numero usado: N`, acima das fichas) e o maior `### Pedido N` do arquivo (ficha encerrada sai do arquivo, por isso a linha tambem conta), gravado na ficha e na linha na mesma edicao. Sem a linha, linha menor ou cabecalho em formato antigo: criar ou corrigir no mesmo ato, sem pedir ok, e avisar. `Modulo` = nome da pasta do modulo na documentacao; pedido que atravessa modulos grava `a definir` ate a resposta da tela. Numero de ficha removida ou cancelada nao volta. Correcao mantem o numero. Ao abrir a passada seguinte (primeiro pedido do dia seguinte), apagar a lista de Encerrados anterior: o commit com os numeros e o registro permanente.
4. **Ficha.** Os doze campos, nessa ordem, sempre presentes (vazio quando nao ha o que dizer). `Pedido do dono` e a frase dele, sem reescrever. `Tela/aba` usa o rotulo que ele ve no menu e a rota do ambiente local; pedido que vale para varias telas lista cada local, e cada local recebe o seu ok (anotar em Evidencia "ok em <local> DD/MM"). `Evidencia` e o que foi executado e o resultado (comando rodado, ou rota e clique = resultado); com os testes executados e os nao executados e os arquivos tocados; item sem Evidencia nao esta feito. `Plano` diz se o pedido vale para o prototipo ou para o real; sem ordem expressa para o real, PROTOTIPO. Tela nomeada no pedido: usar essa, sem perguntar. `Alcance e autorizacao`: locais liberados e onde o responsavel liberou. `Dependencias`: pedidos ou itens de que este depende. `Resposta do dono`: texto literal e data, ou "pendente". `Documento dono`: caminho, ou "a definir" (resolver pela `documentacao`; sem destino, perguntar). A ficha aponta para a regra; nao a copia.
5. **Estados.** Somente os cinco da tabela. Quem esta trabalhando no pedido nao e dito pela ficha: e dito pelo registro por arquivo da `duas-ias`. A_CONFIRMAR e ficha em formato antigo: provar pelo git log, pela tela no ambiente local ou pelo documento dono, e regravar; sem prova, fazer a pergunta "Ja foi feito?" (Ja foi feito: pedir o ok e seguir o passo 11 / Ainda falta: volta a ABERTO / Cancelar: sai da fila com o motivo em Encerrados).
6. **Afirmar o que fez na fila.** Uma linha `Fila:` em toda resposta a mensagem do responsavel, com o numero e o que mudou. Varias fichas: uma linha por ficha. Pergunta informativa: `Fila: nada a registrar (so pergunta)`.
7. **Mensagem no meio da tarefa.** Classificar antes de agir, sem reiniciar o trabalho. (a) responde em ate duas frases e diz qual pedido retoma; (b) entra na ficha ativa, com teste e reapresentacao do trecho; (c) ficha nova pelo passo 3, aviso `Fila: Pedido N criado`, e segue a tarefa atual; (d) parar so o trecho atingido em ponto seguro (nada pela metade no disco), liberar os registros de arquivo, gravar `PAUSADO pelo dono em <data>` ou o novo pedido e confirmar. Ordem de pausa vale ate retomada expressa.
8. **Antes de toda tarefa.** Juntar no mesmo lote as fichas ABERTO e APROVADO_FALTA_DOCUMENTAR da mesma tela e as de Sistema que a atingem; cada uma mantem numero, evidencia e aceite proprios. Fichas relacionadas por componente, causa ou dependencia, cuja correcao conjunta evita retrabalho, tambem entram no mesmo lote, com IDs, alcances e aceites identificaveis. Nao juntar assuntos de telas diferentes so para perguntar menos. Prioridade dita pelo responsavel prevalece; sem ela, terminar o lote em curso e depois as fichas prontas mais antigas. Citar no aviso final as que ficaram e por que.
9. **Terminou.** Ver "Rito de aceite" abaixo. Diagnosticar a causa de um erro corrigivel sem corrigir nao termina o pedido. Terminar um pedido, responder, mostrar uma tela ou atualizar a fila nao encerra o turno se houver ficha executavel: depois de resposta intermediaria, dizer qual pedido retoma e executar o proximo passo no mesmo turno; levar o item ativo ao proximo aceite ou verificacao em vez de so anunciar; seguir ate nao restar nenhuma, e entao dizer exatamente o que depende do responsavel. Decisao, aceite visual, permissao especifica, conflito de escrita ou recurso ausente bloqueia so o que depende dele: registrar motivo e proximo passo e continuar os independentes. Nada executavel: dizer exatamente o que depende do responsavel; nao presumir silencio como autorizacao nem contornar protecao. Esta regra orienta a sessao ativa: nao instala servico de fila em segundo plano nem promete atividade depois do turno.
10. **So o ok aprova.** "Sim", "esta bom", "aprovado", "beleza", "isso e padrao" ou equivalente inequivoco aprova somente o pedido, o local e a versao mostrados. Resposta ambigua: esclarecer aquele pedido. Autorizacao para construir nao e aceite do resultado. "Precisa de alteracao" sem dizer o que: apontar o problema visivel, propor uma melhora concreta com opcoes e nao escolher visual por conta propria. Toda resposta (ok, ajuste, adiamento) e gravada literal e com data em `Resposta do dono`.
11. **Aprovado.** Nesta ordem: Estado APROVADO_FALTA_DOCUMENTAR; regra gravada no documento dono (a regra antiga substituida e apagada; o Git guarda); commit com os numeros dos pedidos (mais de um numero so quando sao da mesma tela); so depois apagar a ficha e escrever a linha em Encerrados. Aceite visual sozinho nao fecha trabalho funcional pendente e nao autoriza publicar no real nem mudar banco ou permissao: isso segue `prototipo-real` e `banco-de-dados`. Encerrada a ficha, conduzir ao proximo pedido pendente da mesma tela, abrindo o local e apresentando.
12. **Pedido incompleto.** Quatro casos. (1) Parte feita, nada mostrado: ABERTO, feito em Evidencia, resto em `O que falta`; commit de salvamento cita o numero e a ficha fica. (2) Parte mostrada e aprovada, resto por fazer: a ficha N segue o passo 11 so com o aprovado; o resto vira ficha nova "continuacao do Pedido N", com a frase original e o que falta. (3) Passagem a outra IA com parte feita: a ficha traz o feito, o que falta, arquivos e hash ou candidata identificavel, testes rodados ou nao e o proximo passo; vincular os IDs de identificacao existentes e documentar no dono so o implementado, sem criar identificacao por fragmento. PARCIAL nao e aprovado nem elegivel a publicacao. (4) Arquivo com parte feita e parte por fazer nao entra em commit: parcial e por arquivo inteiro.
13. **Mudanca de ideia.** Achar a decisao vigente (fila e documento dono), a nova e todos os locais onde a anterior foi aplicada. O que a ordem nova ja decide nao e perguntado; o destino nao dito dos locais anteriores e perguntado (ver abaixo). Pedido substituido sai da fila com "substituido pelo Pedido M" em Encerrados e nao reaparece. O historico fica no Git; nunca reconstruir o descartado. Local fora do alcance liberado: fazer a pergunta de escopo do SKILL.md antes de tocar; sem resposta, `O que falta: BLOQUEADO por escopo` so para aquele local. No mesmo lote sai o que ficou sem uso (`construir`) e o documento passa a descrever so a versao atual (`documentacao`). Proibicoes: pergunta aberta, tarefa pendente ou "falta resposta" em documento de tela ou modulo, em memoria, em rascunho, em segundo arquivo de fila ou em fila por agente.

## Perguntas complementares

- Pedido sem tela identificada (passo 4): "Pedido N: [frase]. Em qual tela?" Opcoes: as telas candidatas achadas, a mais provavel primeiro com (Recomendado); "Sistema: vale para todas as telas"; "Outra: descreva".
- Mudanca de ideia (passo 13): "Voce havia pedido [anterior] em [locais]. Agora pediu [novo]. O que faco com [locais]?" Opcoes: "Remover de la (Recomendado): fica so a decisao nova"; "Transferir: levo para [novo local]"; "Manter: os dois ficam valendo"; "Outra: descreva".

## Aprovacao automatica (passo 14)

- Ligar e desligar: so por fala do responsavel; regravar a segunda linha da fila na mesma hora. Fora do alcance vale o rito de aceite normal.
- Fiscal sem reprovacao: nenhum item FALHOU, e o cenario do pedido executado (NAO_EXECUTADO nele nao aprova: fica ABERTO com o motivo). Sem fiscal separado, dizer isso na Evidencia.
- A ficha APROVADO_AUTO fica na fila: nao vai a Encerrados, nao se documenta a decisao e nao entra em commit, inclusive onde o AGENTS declara "commit antes do ok". Pedido local que depende dela pode seguir.
- O que esta na lista do "nunca automatico" continua pedindo a ordem ou o ok proprios.
- Mexeu no mesmo local depois da marca: a evidencia vence; `verificar` e `fiscal` de novo; falhou, volta a ABERTO.
- Aviso final: "Aprovados automaticamente, sem voce ver: Pedidos N, M".
- Revisao (modo desligado): uma ficha por vez, com a tela aberta e a pergunta de aceite. Com o ok, `Resposta do dono` troca AUTO por `MANUAL (vista por ele)` mais a fala e a data.

## Rito de aceite (passos 9 e 10)

- Uma tela ou modal por vez, uma pergunta por vez. Abrir a rota, a aba e o modal certos no ambiente local, com o elemento alterado visivel, e conferir que a versao servida e a atual. Endereco enviado ou navegador oculto nao provam que ele viu.
- A pergunta e a do SKILL.md, feita de fato na conversa ou no menu de opcoes do cliente; nunca criar modal dentro do produto para colher aceite.
- Resposta antes da proxima tela: nao mostrar outro pedido sem resposta sobre o atual. Se ele mandar ir para outra tela sem responder, a ficha fica FEITO_AGUARDA_OK e entra na linha "Aguardam seu ok: Pedidos N, M" do aviso final; reapresentar um por vez quando ele pedir. Nao repetir a pergunta sem nova interacao.
- Enquanto espera: construir o que nao depende da resposta, sem trocar a tela nem a fonte que ele esta conferindo. Se o mesmo local mudar (por esta ou por outra IA), o aceite reabre: testar de novo e reapresentar se algo visivel mudou.
- Trava de encerramento: antes de dizer "concluido" ou tirar a ficha, conferir na ficha e na conversa a cadeia completa: mesmo pedido e local; tela certa aberta na versao atual; resultado visto renderizado (codigo salvo nao basta); pergunta efetivamente enviada (`perguntado em`); resposta explicita dele sobre aquela versao. Faltou um elo: reabrir o local, mostrar e perguntar de fato. Estado escrito pela propria IA nao substitui a resposta. APROVADO_AUTO nao reabre para perguntar com o modo ligado, mas nao conta como concluido com ok nem tira a ficha.
- Sem como mostrar a tela: dizer o limite e manter FEITO_AGUARDA_OK sem `perguntado em`; nunca inventar apresentacao ou aceite.
- Trabalho existente sem prova de aprovacao nao e aprovado para tras: vira ficha A_CONFIRMAR.

## Pasta da fila

- Criar somente quando houver o primeiro pedido; se a pasta privada nao existir, cria-la ja ignorada pelo Git. Nunca versionar nem publicar.
- Limpar somente fichas comprovadamente encerradas do proprio alcance; nunca apagar a pasta ou o arquivo inteiro por ter terminado a propria tarefa; fichas paradas e de outra IA ficam.
- Escrever a fila com a reserva do projeto quando ele declarar uma (`duas-ias`); sem ela, reler e trocar so o proprio trecho.
- Fila vazia significa ausencia comprovada de pedido aberto, nao registros apagados.

## De-para de filas antigas

| Na fila antiga | Vira |
|---|---|
| APROVADO (qualquer fila) | APROVADO_FALTA_DOCUMENTAR |
| MOSTRADO, AGUARDANDO_CONFIRMACAO_VISUAL, ou aguardando o responsavel com algo construido | FEITO_AGUARDA_OK |
| Aguardando o responsavel por duvida, sem construcao | ABERTO, `O que falta: RESPOSTA DO DONO a <pergunta>` |
| A FAZER, REGISTRADO, EM_REVISAO | ABERTO |
| EM_CONSTRUCAO_PROTO | A_CONFIRMAR |
| NAO_SE_APLICA | Sem efeito visual: justificar em Evidencia; aceite sem tela |
| FAZENDO, EM_CONSTRUCAO, IMPLEMENTADO_NAO_APRESENTADO, PENDENTE_DE_REVISAO sem prova | A_CONFIRMAR |
| BLOQUEADO, AGUARDANDO_AUTORIZACAO_DE_ESCOPO | ABERTO, `O que falta: BLOQUEADO por <impedimento>` |
| PAUSADO | ABERTO, `O que falta: PAUSADO pelo dono em <data>` |
| PARCIAL | ABERTO, feito em Evidencia e resto em `O que falta` |
| CANCELADO pelo responsavel | Sai; linha em Encerrados "cancelado pelo dono em <data>" |
| Linha de fila separada de publicacao pendente | Ficha APROVADO_FALTA_DOCUMENTAR, `O que falta: commit e push` |
| Arquivo de perguntas, secao de perguntas em documento versionado, fila por modulo ou por agente | Cada item vira ficha ou vai ao documento dono; a origem e apagada no mesmo lote, sem perder item aberto |
| Numero com letra (247a) | Numero novo; a ficha cita o antigo no titulo |

## Cenarios

- "Ja pedi isso": achou a ficha 311 em FEITO_AGUARDA_OK. Resposta: "Pedido 311: voce pediu a data de vencimento ao lado do valor; esta feito e aguarda o seu ok." Abre a tela e pergunta. `Fila: Pedido 311 ja existia (voce pediu a data de vencimento): reapresentei`.
- Pedido novo no meio de outro: cria a 313, avisa `Fila: Pedido 313 criado` e continua a 311.
- "Esta bom" sobre a 311 e "falta a mesma coisa no modal de receber": a 311 segue o passo 11; nasce a 314 "continuacao do Pedido 311".
- Mensagem "qual a diferenca entre as duas abas?": responde e escreve `Fila: nada a registrar (so pergunta)`.
- "Para": para em ponto seguro, libera os registros, grava `PAUSADO pelo dono em 04/12` na ficha ativa e confirma.
- Decisao ja documentada: "isso ja esta decidido em <documento>: <regra>"; nao cria ficha nem pergunta; se ele quer mudar, passo 13.
