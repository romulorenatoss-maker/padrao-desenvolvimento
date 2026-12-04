---
name: fila-de-pedidos
description: "Use quando chegar qualquer mensagem do responsavel, ao retomar trabalho e ao terminar um pedido: procurar na fila, criar ou atualizar a ficha, mostrar e perguntar se esta bom."
---

# Fila de pedidos

## Quando usar

- Toda mensagem do responsavel, antes de qualquer outra skill; inicio de turno; fim de pedido.
- "Ja pedi", "esta bom", "para", "liga a aprovacao automatica".

## Consulte antes

- Campo `FILA_DE_PEDIDOS` do AGENTS do projeto: arquivo unico da fila.
- `DOCUMENTACAO_LOCAL`: documento dono do que a mensagem cita.
- `references/detalhes.md`: passos completos (mesmo numero), modelo e cenarios.

## Passos

1. FILA PRIMEIRO: a cada mensagem, procurar na fila (tela, modulo, palavras e sinonimos, `## Sistema`, `## Encerrados`) e depois na documentacao local; ler a linha `Aprovacao automatica:` no topo (passo 14).
2. Ja existe: repetir o que consta (numero, frase, estado), lido da ficha ou do documento, nunca da memoria, e atualizar ou remover essa ficha, sem criar outra; decisao ja documentada: citar e nao perguntar de novo. Nao existe: pedido cria a ficha antes de comecar; pergunta de estado recebe "nao esta registrado", sem ficha. Dado que nao existe na fonte: nao inventar campo; anotar em `Dependencias` e perguntar.
3. Numero, regra unica: ficha nova = 1 + o maior entre `Ultimo numero usado: N` (primeira linha, regravada na hora) e o maior `### Pedido N`; linha ausente ou errada: corrigir no ato e avisar; numero nunca e reaproveitado nem ganha letra. Fichas sob `## <Modulo>` (geral em `## Sistema`; mais de um: `a definir`); `## Encerrados` no fim.
4. Ficha: `### Pedido N — titulo curto` e os campos fixos `Modulo`, `Tela/aba` (rotulo e rota, ou Sistema), `Plano` (PROTOTIPO | REAL; sem ordem para o real: PROTOTIPO), `Pedido do dono` (frase dele), `Alcance e autorizacao`, `Dependencias`, `Estado`, `Evidencia`, `Resposta do dono`, `Documento dono`, `O que falta`. Tela indefinida: a primeira pergunta e qual tela.
5. Estados, so estes: ABERTO, FEITO_AGUARDA_OK, APROVADO_FALTA_DOCUMENTAR, A_CONFIRMAR, APROVADO_AUTO (so pelo passo 14). Pedido parado comeca `O que falta` com PAUSADO, BLOQUEADO ou RESPOSTA DO DONO e nao e executado ate liberar. A_CONFIRMAR: provar (git, tela, documento); sem prova, perguntar.
6. Afirmar sempre, em uma linha: `Fila: Pedido N criado` | `... ja existia (voce pediu X): atualizei Y` | `... removido (motivo)` | `Fila: nada a registrar (so pergunta)`.
7. Mensagem no meio da tarefa nao interrompe; classificar: (a) sem relacao: responder curto e seguir; (b) ajuste do atual: incorporar na ficha e citar no aviso final; (c) pedido novo: ficha nova, sem perguntas agora, e seguir a tarefa; (d) "para", "desfaz" ou contradicao: unica que interrompe (ponto seguro, liberar registros, confirmar). Duvida entre b e c: c.
8. Antes de toda tarefa: fazer no mesmo lote as fichas ABERTO e APROVADO_FALTA_DOCUMENTAR da mesma tela e as de Sistema (nao as paradas; data ou ordem do responsavel prevalece); citar as que ficaram. Depois `analisar` e, se for coisa nova, `especificar`.
9. Terminou: `verificar` e `fiscal`. Modo automatico LIGADO no alcance: passo 14. Senao: FEITO_AGUARDA_OK; abrir a tela no ambiente local, perguntar um pedido por vez e gravar `perguntado em DD/MM`. Enquanto espera, seguir os pedidos que nao dependem da resposta, sem trocar a tela mostrada; mexer no mesmo local reabre o aceite. Havendo ficha executavel, o turno nao termina; bloqueia so o dependente de decisao, aceite ou recurso. Diagnostico sem correcao nao termina. Nao prometer atividade em segundo plano.
10. So o ok do responsavel aprova (APROVADO_AUTO nao e ok dele): silencio, outro assunto, "mostrado" ou teste passando nao aprovam; fala que ja aprova ("esta bom") vale; aceite visual nao fecha o funcional pendente. Gravar fala literal e data em `Resposta do dono`. Pediu alteracao: ABERTO.
11. Aprovado: APROVADO_FALTA_DOCUMENTAR -> gravar a regra no Documento dono (`documentacao`) -> commit citando os numeros (`salvar-no-git`) -> so entao apagar a ficha e deixar a linha em `## Encerrados`.
12. Pedido incompleto: nao mostrado = continua ABERTO (feito em Evidencia, resto em `O que falta`); aprovado em parte = a N fecha so com o aprovado e o resto vira "continuacao do Pedido N". Parcial e por arquivo inteiro e nao e aprovado nem publicavel.
13. Mudanca de ideia: identificar a decisao anterior, a nova e os locais atingidos; destino dos anteriores nao dito: perguntar remover, transferir ou manter. Local fora do alcance: pergunta de escopo antes de tocar. Fila e pergunta aberta so neste arquivo.
14. APROVACAO AUTOMATICA: desligada por padrao; so o responsavel liga (pedido, modulo ou projeto) e desliga. Segunda linha da fila: `Aprovacao automatica: LIGADA desde DD/MM, alcance: X` ou `DESLIGADA` (sem linha = DESLIGADA); vale entre sessoes e IAs. LIGADA, so no alcance: perguntas de antes de construir continuam; no fechamento, com `verificar` depois da ultima alteracao e `fiscal` sem reprovacao, nao perguntar se esta boa (vale sobre o FECHAMENTO do AGENTS): APROVADO_AUTO, `Resposta do dono: AUTO em DD/MM`, evidencia, e seguir. Falhou: corrigir; sem conserto, ABERTO com motivo. So local: nunca automatico commit, push, publicar ou construir no real, migration no banco oficial, apagar dado ou arquivo, alterar AGENTS ou skill, gravar peca como tema padrao, criar conta ou gasto. Desligar nao apaga marcas. Revisao com o modo DESLIGADO: uma por vez; ok dele: marca AUTO vira MANUAL (vista por ele), APROVADO_FALTA_DOCUMENTAR e passo 11; ajuste: ABERTO. Casos em references/detalhes.md.

## Perguntas ao responsavel

- Aceite com tela: "Pedido N: voce pediu [frase da ficha]. Esta boa a tela?"
  - Esta boa (Recomendado): aprovo, documento e salvo.
  - Precisa de alteracao: diga o que.
  - Outra: descreva.
- Sem tela: "... Esta bom?" (mesmas opcoes).
- Estado sem prova: "Pedido N: [frase]. Ja foi feito?" (Ja foi feito / Ainda falta / Cancelar).
- Escopo: "Esse pedido tambem afeta [local]. Altero la tambem?" (Sim, altero la tambem / Nao, so o pedido / Outra: descreva); sem resposta, `O que falta: BLOQUEADO por escopo`.

## Onde documentar

- Pedido, resposta e o que falta: so na fila.
- Decisao aprovada: documento dono da ficha (`documentacao`).
- Permanente: commit com os numeros (`salvar-no-git`).

## O fiscal confere

- FEITO_AGUARDA_OK tem `perguntado em` ou consta em "Aguardam seu ok" no aviso final [leitura]
- Nenhuma ficha saiu da fila sem commit e sem a regra no documento dono [leitura]
- Numero citado no commit, formato da ficha e `Ultimo numero usado` (VERIFICADORES; sem ele, leitura) [maquina]
- APROVADO_AUTO so com o modo ligado naquele alcance, com evidencia e sem commit [leitura]
- Resposta com a linha `Fila:` [leitura]

## Sem recurso

- Sem menu: opcoes numeradas e "Outra: descreva".
- Sem hook: gravar com a reserva do projeto (`duas-ias`); sem ela, reler o arquivo antes e trocar so o proprio trecho.
- Sem subagente: buscar e conferir em passada separada.
