---
name: medir-tela
description: "Use quando visitar, revisar ou mudar tela, aba ou modal para mapear ações, comparar com o padrão e conferir a entrega."
---

# Medir tela

## Quando usar
- Toda passagem da IA por tela, aba ou modal, inclusive análise e retomada.
- "Muda esse botao", "tira essa coluna", "troca esse campo de lugar".
- "Padroniza essa tela", "pega tal tela como referencia".
- Qualquer efeito visual em tela, aba ou modal que ja existe (efeito indireto por CSS ou componente compartilhado conta).

## Consulte antes
- Catalogo visual do projeto: campo `PADRAO_VISUAL` do AGENTS (o projeto declara o caminho; Mixupa: `docs/architecture/componentes/sistema.padrao_visual.md`, "Mapa rapido" e "Indice de usos"). Formato das secoes: `../../templates/PADRAO_VISUAL.md` (Mapa visual da tela, Matriz de composicao, Medidas e evidencia, Diferencas e excecoes).
- Documento da tela (TELA.md ou dono equivalente), com o mapa visual atual.
- `tipos-de-tela` para a linha de cada peca.
- `references/detalhes.md` (mapa, conferencia, medidas, peculiaridade, edicao pequena, migracao).

## Passos
1. Em cada passagem, iniciar pelo [mapa de ações](references/detalhes.md#mapa-de-acoes). Inventariar automaticamente a tela inteira antes de propor ou construir e repetir ao final. Abrir no ambiente local e medir peça por peça contra o catálogo em desktop e celular. Só análise encerra com achados, sem editar. Toda alteração exige a entrevista de `especificar` antes da implementação.
2. Com o escopo confirmado, fazer o ponto pedido com a peca do catalogo; o alcance da escrita e o pedido. Nunca copiar CSS/markup de outra tela nem dar cor, fonte ou espacamento proprios a peca que ja tem padrao. Verificar a [utilidade e equivalencia](../especificar/references/detalhes.md#utilidade-e-equivalencia-das-acoes) antes e depois, inclusive em menus. Para pecas com a mesma funcao perguntar so o alcance ainda indefinido. Rotulo igual pode ter alvo ou efeito diferente.
3. Entregar a lista curta do que esta fora do padrao e perguntar (abaixo); N = pecas fora do catalogo contadas pela propria IA na tela aberta. A pergunta de aceite do pedido (`fila-de-pedidos`) vem antes desta.
4. "Padronizar a tela inteira" abre ficha nova na fila, com aceite proprio. "Manter por enquanto" vira ficha parada por modulo, oferecida de novo ao passar pela tela.
5. Atualizar o mapa visual da tela no documento dono: grupos e presenca, contrato visual, selecao, fonte usada, conformidade e evidencia.
6. Peculiaridade aprovada: fica registrada como excecao e a padronizacao nao a "corrige"; mudar peculiaridade exige pedido do responsavel.
7. EDICAO_PEQUENA: somente texto nao semantico que cumpra todas as condicoes de `references/detalhes.md`; dispensa só a prévia em imagem do retoque. Manter entrevista, cobertura, proposta dos outros desvios encontrados, fiscal e aceite final aplicável. Cor, medida, forma, funcao ou retorno visual ao padrao seguem o rito normal e o alcance de `tipos-de-tela`.
8. Migrar ao padrao tela por tela, sem lote global sem ordem. Tela fora do catalogo e defeito: apontar e corrigir so no alcance autorizado.
9. Layout aprovado so muda com pedido do responsavel; mudanca de estrutura visual por iniciativa do executor e revertida.
10. Decisao de tema ou visual sem referencia: `interface`.
11. Fechar: `verificar`; depois o `fiscal` (outro agente, em modelo barato; sem subagente: passada separada declarada) repassa a tela no ambiente local, peca por peca, antes da pergunta de aceite e do aviso.

## Perguntas ao responsavel
"A tela X tem N pontos fora do padrao: [lista curta]. Padronizo a tela inteira?"
- Padronizar a tela inteira (Recomendado): abre pedido proprio e mostro no fim.
- So o ponto pedido: nada mais muda agora.
- Manter por enquanto: vira ficha parada na fila.
- Outra: descreva.

## Onde documentar
- Mapa visual e padronizacao: documento da tela.
- Excecao ou variante: catalogo visual, secao Diferencas e excecoes.
- Pendencia e "manter por enquanto": fila (`fila-de-pedidos`).

## O fiscal confere
- Medicao da tela inteira feita no mesmo turno e pergunta enviada [leitura].
- Ponto alterado usa a peca do catalogo [leitura].
- Composicao e medidas conferidas na tela aberta, nao em print antigo [leitura].
- Commit que muda estrutura visual declara o pedido (`Estrutura-visual` com `Pedido-do-dono`) [maquina*].
- Mapa visual da tela atualizado e coerente com o diff [leitura].
- Cor solta ou estilo de aba/botao no CSS do modulo [maquina*].

## Sem recurso
- Sem menu de opcoes: numerar (1 Padronizar a tela inteira, 2 So o ponto pedido, 3 Manter por enquanto, 4 Outra: descreva) e aceitar a resposta pelo numero.
- Sem subagente: medir e conferir em sequencia, depois reler o mapa contra a tela aberta.
- Sem navegador ou captura: registrar medicao NAO_VERIFICADO e nunca afirmar conformidade nem aceite.
- Sem verificador do projeto ([maquina*]): conferir por leitura do diff.
