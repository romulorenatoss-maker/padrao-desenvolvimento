---
name: especificar
description: 'Use quando o pedido criar algo ou mudar uma tela ou função, inclusive para corrigir ou remover. Investigue as ações, ofereça possibilidades no chat e aguarde a aprovação antes de construir.'
---

# Especificar

[Detalhes e exemplos](references/detalhes.md).

## Quando usar

- Toda construção ou alteração de tela ou função exige entrevista no chat. Inclui tela, aba, modal, botão, link, filtro, campo, coluna, relatório, menu, regra, tabela, engrenagem, integração, app ou comportamento novo em algo existente, inclusive no protótipo.
- Inclui ajustar texto, aparência ou posição, corrigir defeito, remover, padronizar e alterar indiretamente por regra, dado ou componente compartilhado. Perguntar a finalidade mesmo em edição pequena. Só análise ou ideia sem execução entrega a proposta sem exigir entrevista.
- Retomada do mesmo pedido com resumo já aprovado e vigente mantém o ok. Cada novo pedido de mudança tem seu próprio pacote, mesmo com referência pronta.

## Consulte antes

1. Entrada de `analisar`, ficha e respostas em `fila-de-pedidos`, inclusive trabalho de outra IA em `duas-ias`.
2. Documento dono, contratos, código, dados, permissões e consumidores.
3. Catálogo de `tipos-de-tela`, tela atual e referência local mais próxima.
4. [Banco de perguntas](references/banco-de-perguntas.md) e, quando aplicável, árvore de `offline-app`.

## Passos

1. **Mapear antes de propor.** Em cada passagem, levantar automaticamente todas as ações da tela, abas e modais com `medir-tela`. Rastrear até o resultado. Para tela inédita, mapear entrada e referência e separar o proposto. Repetir na entrega.
2. **Comparar.** Seguir o [contrato de utilidade](references/detalhes.md#utilidade-e-equivalencia-das-acoes). Informar no chat o que já existe, o que parece duplicado, sem tarefa ou sem ligação, com evidência e recomendação. Não apagar legado nem criar mais um atalho por conta própria.
3. **Preparar o pacote.** Usar a [pesquisa do roteiro](../analisar/references/detalhes.md#roteiro-do-pedido-ao-atendimento) para explicar as diferenças de uso. Em pedido misto, incluir canal e destino sem presumir publicação, anúncio ou contato. Conferir objetivo, entrada, responsabilidade, informação, regras, ações, integrações, visual e aceite. Marcar RESOLVIDO_PELO_PEDIDO, RESOLVIDO_PELO_SISTEMA, PRECISA_DECISAO, NAO_SE_APLICA ou NAO_DESCOBERTO. Citar decisões e fontes. Converter só as dúvidas de negócio em escolhas concretas.
4. **Entrevistar.** No máximo 5 perguntas por pedido, incluindo corte e aprovação do resumo. Reservar a última para o resumo. Até quatro decisões, uma por pergunta. Mostrar juntas no chat as independentes, adaptar as dependentes à resposta. Contar também as de outras skills, agentes e retomadas. Seguir o [roteiro](references/detalhes.md#entrevista-no-chat).
5. **Escolher.** Priorizar o resultado desejado, o que ver e como operar, quais comandos fazem sentido e onde cada um atua. Explicar consequências e riscos. Não deduzir acesso, dinheiro, estoque, exclusão, destino ou dado oficial. Usar tipo, molde, carga, mapa e corte como verificações internas quando resolvidos.
6. **Confirmar sempre a finalidade.** Se o resultado desejado for incerto, a primeira pergunta esclarece a tarefa. Mesmo com tudo definido, enviar uma pergunta com a solução concreta e opções de confirmar, ajustar ou cancelar. Sem ok expresso do resumo vigente, não construir. Ajuste invalida o trecho e consome o saldo ao reconfirmar. Nunca fazer sexta pergunta. No limite, registrar o que falta e aguardar manifestação espontânea. Só liberar parte independente explicitamente aprovada.
7. **Gravar e seguir.** Com o ok, atualizar a especificação antes do primeiro arquivo da construção. Seguir por `tipos-de-tela` ou `molde-de-modulo` e `construir`. O ok local é distinto de aceite da entrega, permissão, banco oficial, commit e publicação.

## Perguntas ao responsavel

Abrir com “Pedido N — [objetivo]. Encontrei [função e efeito].” Usar a caixa de perguntas do chat, numerar n/5 e aceitar resposta livre. Mostrar opções reais, recomendação fundamentada primeiro e consequência em linguagem simples.

- “O que você quer conseguir em [local]?” Oferecer as alternativas viáveis descobertas, como consultar ou também editar.
- “Como prefere fazer isso?” Indicar tela, aba ou modal e o conteúdo essencial de cada caminho.
- “Qual ação deve ficar disponível em [estado]?” Mostrar o que dá para reutilizar.
- “Ao [ação], o que deve acontecer em [destino]?” Explicar o que muda e o que permanece.
- Corte opcional, no lugar de uma decisão. “Isso precisa existir agora?” Recomendar manter só o pedido.
- Resumo obrigatório. “Para [finalidade], vou fazer o seguinte. Vou construir [fluxo, campos e perfis]. [Botão] → [função e destino] → [resultado]. [Origem, falha, cancelar e desfazer]. Assumi igual a [referência]. NAO vou construir [cortes]. Registro em [dono] e confiro [teste]. É esse o resultado que você quer que eu implemente?” Oferecer Construir assim / Ajustar / Cancelar.

Para ajuste simples, resumir em uma frase. “Para evitar confundir salvar com enviar, vou mudar ‘Confirmar’ para ‘Salvar rascunho’ e manter a gravação sem envio. É esse o resultado que você quer?” Confirmar / Ajustar / Cancelar. Se a finalidade for desconhecida, esclarecer antes de oferecer o resumo.

## Onde documentar

| Informação | Destino |
|---|---|
| Resumo aprovado | `## Especificacao aprovada` no documento da tela ou regra. Primeira linha “Pedido N, DD/MM/AAAA”. Atualizar no lugar, uma subseção por aba ou modal. |
| Cada ação, filtro ou link | Tabela `Acao \| O que faz \| Efeito em outro modulo \| Como confiro`, ligada ao mapa da tela. |
| Contagem, respostas, pendências e estado | Ficha existente em `fila-de-pedidos`. “Depois” vira ficha própria quando pedido. Sem arquivo por tarefa. Documento novo segue `documentacao`. |

## O fiscal confere

- Mapa anterior e final, opções derivadas das fontes, contagem e ok antes da construção em toda criação ou mudança, inclusive pontual. [leitura]
- Especificação vigente, cada ação útil ligada ao resultado e testada, nenhum corte no diff. [leitura] [maquina*] quando disponível
Fechar por `verificar` e `fiscal`.

## Sem recurso

- Sem caixa de opções, numerar no próprio chat e oferecer “Outra resposta”. Corte múltiplo aceita números ou zero.
- Sem navegador, declarar o limite. Usar fontes acessíveis, sem alegar prova visual ou recomendar referência não lida. Sem subagente, fazer passada separada e informar “sem fiscal separado”.
