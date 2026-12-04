---
name: documentacao
description: "Use quando mudar comportamento, tela, regra, contrato, dado, acesso ou decisao: gravar no documento dono certo, no mesmo lote, sem nota paralela."
---

# Documentacao

## Quando usar
- Depois de qualquer mudanca aprovada (codigo, tela, regra, dado, permissao, contrato).
- "Documenta isso", "onde esta escrito isso?", regra dita so no chat.
- Pedido da fila no estado APROVADO_FALTA_DOCUMENTAR (APROVADO_AUTO ainda nao: esperar o ok do responsavel).

## Consulte antes
- `DOCUMENTACAO_LOCAL` do AGENTS (sumario do projeto) e o sumario do modulo.
- Ficha do pedido em `fila-de-pedidos` (campo Documento dono).
- [destinos, formatos e fallback](../../references/DOCUMENTACAO.md) (fonte dona de formato e manutencao).
- Leitura dirigida de `analisar`.

## Passos
1. Achar o documento dono pelo sumario. Sem destino no projeto: fallback de DOCUMENTACAO.md. Ainda sem: pergunta abaixo.
2. Escolher o destino pelo tipo de mudanca:

| Mudanca | Destino |
|---|---|
| Acao, servico, repositorio | cadeia do assunto (entrada, regra, autorizacao, persistencia, erros, consumidores) |
| Tabela, constraint, policy, funcao | documento de dados (nome real, migration fonte, estado de aplicacao, rollback) |
| Tela, script, estilo, botao, modal, aba | documento da tela (coisa nova: secao Especificacao aprovada de `especificar`) |
| Contrato entre modulos | contratos (fornecedor, consumidores nominais, efeitos) |
| Permissao | seguranca e manifesto de permissoes |
| Peca ou tipo de tela | catalogo visual, so apos aprovacao (`interface`, `tipos-de-tela`) |
| Campo comum | padrao tecnico do projeto e dados do dono |
| Arquivo ou identificacao nova | inventario (`mapa-de-linhas`) |
| Decisao do responsavel | documento dono da regra: o que mudou e o que substitui |
| Remocao ou transferencia | mesmo documento dono: DE/PARA e consumidores reconciliados |

3. Escrever a regra VIGENTE. Regra substituida e apagada do documento (o Git guarda). Defeito do codigo nao vira regra. Ideia futura valida fica PREVISTO no dono atual, sem pagina, API ou identificacao ficticia. Documentar o comportamento efetivamente implementado: trabalho incompleto leva estado de implementacao PARCIAL, com fontes e testes; o so planejado nunca e atribuido como implementado.
4. Gravar no mesmo lote do codigo. Sem documento, o item nao fecha: estado APROVADO_FALTA_DOCUMENTAR (`fila-de-pedidos`).
5. Documento novo so em destino previsto e com entrada no sumario; um por responsabilidade real, nunca por arquivo, funcao, botao ou execucao.
6. Documento da tela: cabecalho (finalidade, rota, estado PROTOTIPO ou REAL, revisao); um item por funcao no formato da referencia; regra compartilhada tem um dono e os consumidores registram so o uso e o link de volta. `CONTEXTO_CONSOLIDADO: SIM` so depois de reconciliar o recorte, gravado no mesmo lote.
7. Rastreabilidade: ligar identificacao existente a issue, PR e commit reais (`DNA | repo#issue | repo#PR | commit`); nunca inventar identificacao nem numero.
8. Migrar texto de AGENTS ou CLAUDE: DE/PARA, destino validado antes de retirar a origem; protecao nao e enfraquecida ao mudar de lugar (`iniciar-projeto`).
9. Reconciliar vinculos (links, identificacoes, consumidores) do que mudou. Antes de editar ou remover contrato compartilhado, conferir os dois lados e as chamadas reais; busca vazia nao prova ausencia de consumidor.
10. Proibido: tarefa ou pergunta aberta dentro de documento canonico; PLANO, IMPACTO, SETUP, FINAL, V2, backup, memoria ou certificado paralelo; decisao que so existe no chat.

## Perguntas ao responsavel
- "Nao achei documento dono para [regra/tela]. Onde gravo?" — [documento mais proximo] (Recomendado): grava nele e cria entrada no sumario se faltar / Criar [destino previsto]: cria documento novo com entrada no sumario / Outra: descreva.

## Onde documentar
Tabela do passo 2. Historico de lote: documento de alteracoes do projeto, no mesmo commit (`salvar-no-git`). Perguntas e tarefas abertas ficam na fila (`fila-de-pedidos`), nunca no documento.

## O fiscal confere
- Documento da tela e de dados descreve o comportamento novo e nao guarda a regra antiga [leitura].
- Identificacoes do mapa e do inventario existem e batem com o codigo [maquina*].
- Ponteiros e links citados resolvem [maquina*].
- Nenhuma decisao existe so no chat ou em memoria [leitura].
- Nenhum documento novo fora de destino previsto, e todo documento novo esta no sumario [maquina*].

[maquina*] = verificador declarado pelo projeto (por exemplo conferencia de lote); sem ele, leitura.

## Sem recurso
- Sem hook ou verificador: percorrer a lista do fiscal [maquina*] a mao, por leitura, e dizer no aviso final que foi manual.
- Sem subagente: o mesmo executor confere o diff contra o documento, depois de uma pausa entre escrever e conferir.
- Sem menu de opcoes: perguntas numeradas (1, 2, 3 e "Outra: descreva"), recomendada primeiro.