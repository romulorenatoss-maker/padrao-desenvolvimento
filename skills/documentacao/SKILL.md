---
name: documentacao
description: "Use quando escrever ou alterar codigo, visual, dados, documentos, instrucoes, configuracao, teste ou decisao: padronizar e rastrear no dono, sem nota paralela."
---

# Documentacao

## Quando usar
- Toda escrita consultada pela IA, inclusive skill, comentario, asset, manifesto e CI; registrar fatos/estado; depois do aceite, consolidar a decisao aprovada.
- "Documenta isso", "onde esta escrito isso?", regra dita so no chat.
- Pedido APROVADO_FALTA_DOCUMENTAR. APROVADO_AUTO permite registro factual; promover decisao/peca a padrao e fechar/publicar esperam o ok aplicavel.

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
| Instrucao, documento, configuracao, teste, texto ou asset | dono tecnico/documental/visual, identidade real e registro de entrega; sem DNA funcional inventado |

3. Escrever a regra VIGENTE. Regra substituida e apagada do documento (o Git guarda). Defeito do codigo nao vira regra. Ideia futura valida fica PREVISTO no dono atual, sem pagina, API ou identificacao ficticia. Documentar o comportamento efetivamente implementado: trabalho incompleto leva estado de implementacao PARCIAL, com fontes e testes; o so planejado nunca e atribuido como implementado.
4. Gravar fatos e estado no mesmo lote do codigo, sem esperar o fiscal. Consolidar o aprovado apos aceite e voltar ao `fiscal` com o candidato completo, inclusive esse delta documental, antes de `salvar-no-git`; reusar so prova valida. Sem documento, o item nao fecha: APROVADO_FALTA_DOCUMENTAR.
5. Documento novo so em destino previsto e com entrada no sumario; um por responsabilidade real, nunca por arquivo, funcao, botao ou execucao.
6. Documento da tela: cabecalho (finalidade, rota, estado PROTOTIPO ou REAL, revisao); um item por funcao no formato da referencia; regra compartilhada tem um dono e os consumidores registram so o uso e o link de volta. `CONTEXTO_CONSOLIDADO: SIM` so depois de reconciliar o recorte, gravado no mesmo lote.
7. Aplicar o [contrato comum](../../references/DOCUMENTACAO.md#contrato-comum-de-escrita-e-rastreabilidade) e a [consulta pelo sumario](../../references/DOCUMENTACAO.md#sumario-e-consulta-rapida): cada arquivo/unidade do lote chega ao dono, decisao, diff, commit e PR conforme a etapa; local atual e historico separados, sem ID/SHA inventado.
8. Migrar texto de AGENTS ou CLAUDE: DE/PARA, destino validado antes de retirar a origem; protecao nao e enfraquecida ao mudar de lugar (`iniciar-projeto`).
9. Reconciliar determinacoes relidas, codigo, documentos finais e consumidores conforme [manutencao do conhecimento](../../references/DOCUMENTACAO.md#manutencao-e-limpeza-do-conhecimento-vigente). Conferir ambos os lados dos contratos; busca vazia nao prova ausencia. Desvio fora da escrita autorizada recebe proposta completa, nunca regra inventada para legitimar defeito.
10. Proibido: tarefa ou pergunta aberta dentro de documento canonico; PLANO, IMPACTO, SETUP, FINAL, V2, backup, memoria ou certificado paralelo; decisao que so existe no chat.

## Perguntas ao responsavel
- "Nao achei documento dono para [regra/tela]. Onde gravo?" — [documento mais proximo] (Recomendado): grava nele e cria entrada no sumario se faltar / Criar [destino previsto]: cria documento novo com entrada no sumario / Outra: descreva.

## Onde documentar
Tabela do passo 2. Historico de lote: documento de alteracoes do projeto, no mesmo commit (`salvar-no-git`). Perguntas e tarefas abertas ficam na fila (`fila-de-pedidos`), nunca no documento.

## O fiscal confere
- Documento da tela e de dados descreve o comportamento novo e nao guarda a regra antiga [leitura].
- Identificacoes do mapa e do inventario existem e batem com o codigo [maquina*].
- Ponteiros e links citados resolvem [maquina*].
- Toda unidade alterada tem dono/localizador e entrega; sumario chega a decisao/diff/commit/PR da etapa, sem omissao silenciosa [leitura].
- Nenhuma decisao existe so no chat ou em memoria; fonte/alcance/revisao e resultado sao recuperaveis sem expor dado privado [leitura].
- Nenhum documento novo fora de destino previsto, e todo documento novo esta no sumario [maquina*].

[maquina*] = verificador declarado pelo projeto (por exemplo conferencia de lote); sem ele, leitura.

## Sem recurso
- Sem hook ou verificador: percorrer a lista do fiscal [maquina*] a mao, por leitura, e dizer no aviso final que foi manual.
- Sem subagente: o mesmo executor confere o diff contra o documento, depois de uma pausa entre escrever e conferir.
- Sem menu de opcoes: perguntas numeradas (1, 2, 3 e "Outra: descreva"), recomendada primeiro.
