---
name: fila-de-pedidos
description: "Use quando chegar qualquer mensagem do responsavel, ao retomar trabalho e ao terminar um pedido: procurar na fila, criar ou atualizar a ficha, mostrar e perguntar se esta bom."
---

# Fila de pedidos

## Quando usar

- Toda mensagem do responsavel, antes de qualquer outra skill; inicio de turno; fim de pedido.
- "Cade aquele pedido?", "ja pedi isso", "esta bom", "para", "desfaz".

## Consulte antes

- Campo `FILA_DE_PEDIDOS` do AGENTS do projeto: arquivo unico da fila.
- `DOCUMENTACAO_LOCAL` do AGENTS: documento dono da tela, regra ou dado citado na mensagem.
- `references/detalhes.md`: redacao completa dos passos (mesmo numero), modelo e cenarios.

## Passos

1. FILA PRIMEIRO: a cada mensagem, procurar na fila (tela/rota, modulo, palavras do pedido e sinonimos, `## Sistema` e `## Encerrados`) e depois na documentacao local se aquilo ja esta pedido ou decidido.
2. Ja existe: repetir o que consta (numero, frase, estado), lido da ficha ou do documento, nunca da memoria, e atualizar ou remover a ficha; acrescimo ao que ja existe atualiza essa ficha, nunca cria outra; decisao ja documentada: citar o documento e nao perguntar de novo. Nao existe: pedido cria a ficha antes de comecar; pergunta de estado ("como ficou?") recebe "nao esta registrado", sem ficha. Dado pedido que nao existe na fonte: nao inventar campo; anotar em `Dependencias` "depende de criar o campo X" e perguntar.
3. Numero, regra unica: ficha nova = 1 + o maior entre `Ultimo numero usado: N` (primeira linha da fila, regravada na hora) e o maior `### Pedido N`; linha ausente, menor ou em formato antigo: criar ou corrigir no mesmo ato, sem pedir ok, e avisar; numero nunca e reaproveitado nem ganha letra. Fichas sob `## <Modulo>` (pasta do modulo na documentacao; geral em `## Sistema`; mais de um: `a definir`); `## Encerrados` no fim.
4. Ficha, campos fixos: `### Pedido N — titulo curto`, `- Modulo:`, `- Tela/aba: <rotulo do menu>[ > aba ou modal] | <rota>` (ou Sistema), `- Plano: PROTOTIPO | REAL` (sem ordem para o real: PROTOTIPO), `- Pedido do dono:` (frase dele), `- Alcance e autorizacao:`, `- Dependencias:`, `- Estado:`, `- Evidencia:`, `- Resposta do dono:`, `- Documento dono:`, `- O que falta:`. Tela nomeada no pedido: usar essa; sem tela ou com mais de uma candidata: a primeira pergunta e qual tela.
5. Estados, so estes: ABERTO, FEITO_AGUARDA_OK, APROVADO_FALTA_DOCUMENTAR, A_CONFIRMAR. Pedido parado comeca `O que falta` com PAUSADO, BLOQUEADO ou RESPOSTA DO DONO e nao e executado ate liberar. A_CONFIRMAR: provar o estado (git log, tela, documento) e regravar; sem prova, perguntar.
6. Afirmar sempre, em uma linha da resposta: `Fila: Pedido N criado` | `Fila: Pedido N ja existia (voce pediu X): atualizei Y` | `Fila: Pedido N removido (motivo)` | `Fila: nada a registrar (so pergunta)`. Duvida apenas informativa nao vira ficha.
7. Mensagem no meio da tarefa nao interrompe; classificar: (a) sem relacao: responder curto e seguir; (b) ajuste do que esta sendo feito: incorporar na mesma ficha e citar no aviso final; (c) pedido novo: ficha nova, sem perguntas agora, e seguir a tarefa atual; (d) "para", "desfaz" ou contradicao: unica que interrompe (parar em ponto seguro, liberar registros, confirmar). Duvida entre b e c: tratar como c.
8. Antes de toda tarefa: buscar as fichas ABERTO e APROVADO_FALTA_DOCUMENTAR da mesma tela e as de Sistema e fazer no mesmo lote (nao as paradas; data ou ordem do responsavel na ficha prevalece); citar as que ficaram. Depois seguir `analisar` e, se for coisa nova, `especificar`.
9. Terminou: `verificar` e `fiscal`; Estado FEITO_AGUARDA_OK; abrir a tela no ambiente local do AGENTS e perguntar um pedido por vez; gravar `perguntado em DD/MM` na Evidencia. Enquanto espera, seguir os pedidos que nao dependem da resposta; nao trocar a tela nem a fonte mostrada; alterar o mesmo local reabre o aceite. Havendo ficha executavel, responder ou terminar um pedido nao encerra o turno: dizer qual retoma e fazer o proximo passo; so decisao, aceite ou recurso ausente bloqueiam, e so o dependente. Diagnostico sem correcao nao termina. Sem servico em segundo plano: nao prometer atividade futura.
10. So o ok do responsavel aprova: silencio, outro assunto, "mostrado" ou teste passando nao aprovam; fala que ja aprova ("esta bom", "isso e padrao") vale como ok; aceite visual sozinho nao fecha o funcional pendente. Gravar a fala literal e a data em `Resposta do dono`. "Precisa de alteracao": volta a ABERTO com o ajuste em `O que falta`.
11. Aprovado: APROVADO_FALTA_DOCUMENTAR -> gravar a regra no Documento dono (`documentacao`) -> commit citando os numeros (`salvar-no-git`) -> so entao apagar a ficha e deixar a linha em `## Encerrados`.
12. Pedido incompleto: ainda nao mostrado = a ficha continua ABERTO com o feito em Evidencia e o resto em `O que falta`. Parte entregue e aprovada com resto por fazer = a ficha N fecha so com o aprovado e o resto vira pedido novo "continuacao do Pedido N". Parcial e por arquivo inteiro e nao e aprovado nem publicavel.
13. Mudanca de ideia: identificar a decisao anterior, a nova e os locais atingidos; destino dos locais anteriores nao dito: perguntar remover, transferir ou manter. Antes de tocar local fora do alcance liberado, fazer a pergunta de escopo. Proibido: pergunta aberta ou fila em documento de tela, memoria, segundo arquivo de fila, fila por agente.

## Perguntas ao responsavel

- Aceite com tela: "Pedido N: voce pediu [frase da ficha]. Esta boa a tela?"
  - Esta boa (Recomendado): aprovo, documento e salvo.
  - Precisa de alteracao: diga o que.
  - Outra: descreva.
- Aceite sem tela: "Pedido N: voce pediu [frase]. Esta bom?" (mesmas opcoes).
- Estado sem prova: "Pedido N: [frase]. Ja foi feito?" (Ja foi feito / Ainda falta / Cancelar).
- Escopo: "Esse pedido tambem afeta [local]. Altero la tambem?" (Sim, altero la tambem / Nao, so o pedido / Outra: descreva); sem resposta, `O que falta: BLOQUEADO por escopo`.

## Onde documentar

- Pedido aberto, resposta do dono e o que falta: so na fila.
- Decisao aprovada: documento dono da ficha (`documentacao`).
- Registro permanente: commit com os numeros (`salvar-no-git`).

## O fiscal confere

- Toda ficha FEITO_AGUARDA_OK tem `perguntado em` ou esta na linha "Aguardam seu ok: Pedidos N, M" do aviso final [leitura]
- Nenhuma ficha saiu da fila sem commit e sem a regra no documento dono [leitura]
- Commit cita numero com ficha existente na fila (verificador de VERIFICADORES; sem ele, leitura) [maquina]
- Formato da ficha e linha `Ultimo numero usado` (mesmo verificador; sem ele, leitura) [maquina]
- A resposta afirmou em uma linha `Fila:` o que fez na fila [leitura]

## Sem recurso

- Sem menu de opcoes: opcoes numeradas (1, 2, 3 e "Outra: descreva"), respondidas pelo numero.
- Sem hook: gravar com a reserva do projeto (`duas-ias`); sem ela, reler o arquivo antes e trocar so o proprio trecho.
- Sem subagente: a mesma IA faz a busca e a conferencia do fiscal em passada separada.
