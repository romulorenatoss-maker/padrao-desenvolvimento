---
name: tipos-de-tela
description: 'Use quando for criar tela, aba, modal, lista, menu, botao ou qualquer peca: achar o tipo e o molde aprovado, copiar e mudar so os dados; sem molde, construir, mostrar e perguntar se grava como padrao.'
---

# Tipos de tela

## Quando usar

- "Faz uma tela igual a..."
- "Cria a aba", "novo modal", "nova lista", "novo botao".
- "Isso e padrao", "salva como padrao", "esta tela toda e padrao".
- "Muda este botao/esta aba" quando a peca veio do catalogo.

## Consulte antes

1. Campo PADRAO_VISUAL do AGENTS do projeto: aponta o catalogo visual unico, feito pelo [modelo visual](../../templates/PADRAO_VISUAL.md) (Entrada unica e indice de consulta, Tipos de tela, Ficha de peca, Matriz de cobertura).
2. [Padroes locais](../../references/DOCUMENTACAO.md#padroes-locais-preenchiveis): onde o catalogo mora no projeto.
3. A tela de referencia aberta no ambiente local.
4. A Especificacao aprovada de `especificar` antes de criar ou alterar tela ou função.
5. [references/detalhes.md](references/detalhes.md): tabela de tipos, formato da linha e regras completas de consulta, promocao e ciclo de vida.

## Passos

1. Classificar o TIPO DE TELA: lista com filtros, ficha com abas, modal de cadastro, modal de conferencia/acao, relatorio, configuracao por engrenagem, painel/operacao em tablet, fluxo em passos ou tela publica de site/loja. Antes de perguntar, abrir a [Tabela de tipos](references/detalhes.md#tabela-de-tipos): verificar os temas de “Perguntas tipicas” (relatório inclui medidas, cortes e período padrão). Só lacunas entram na entrevista única de `especificar`, inclusive molde e alcance.
2. Abrir a linha do tipo no catalogo do projeto: tela de referencia, arquivos do molde, o que muda (dados, rotulos, colunas, permissoes) e o que NUNCA muda (estrutura, pecas, espacamento). Abrir a tela de referencia (a primeira da linha do tipo) no ambiente local e cita-la pelo nome em toda pergunta, nunca por marcador. Catalogo sem a linha do tipo ou sem tela de referencia, havendo tela candidata no projeto: perguntar qual e o molde (pergunta 3) e registrar a linha, nunca escolher sozinho; sem nenhuma candidata: passo 4.
3. Reutilizar o molde e mudar so os dados. Filtrar as acoes pelo [contrato de utilidade](../especificar/references/detalhes.md#utilidade-e-equivalencia-das-acoes) antes de montar. Nao importar botoes da referencia sem tarefa aprovada. Cada peca e montada pela linha dela no catalogo; uma peca tem uma forma so no sistema. Proibido cor ou estilo de peca comum no estilo do modulo (tema: `interface`).
4. Sem referencia (tipo ou peca fora do catalogo): após o ok do resumo, construir reutilizando as pecas que existem, mostrar e fazer a pergunta 1. Sem resposta fica em aberto (PROPOSTO). Nada vira padrao sozinho.
5. "Isso e padrao" / "esta tela toda e padrao": gravar no catalogo no mesmo turno (linha do tipo ou ficha da peca, tela de referencia, indice de usos) e aplicar onde a peca aparece, sem perguntar de novo.
6. Pedido de mudar peca que veio do catalogo: fazer a pergunta 2, salvo alcance ja dito. "Em todas" troca na fonte do tema e no catalogo (nova revisao); "so nesta" vira excecao registrada (`E##`, tres vinculos em [detalhes.md](references/detalhes.md#ciclo-de-vida-de-uma-peca)).
7. Registrar cada decisao visual no catalogo assim que escolhida, mesmo antes de construir, com o estado da definicao separado do estado de implementacao.
8. Depois: `construir`, `medir-tela` (tela inteira), `verificar` e `fiscal` (outro agente, em modelo barato, repassa a tela no ambiente local peca por peca antes do aviso).

## Perguntas ao responsavel

Uma por vez, recomendada primeiro.

1. "Nao existe molde aprovado para [tipo/peca]. Construi assim: [onde ver]. Gravo como padrao de [tipo]?"
   - Gravar como padrao (Recomendado): proximas telas copiam esta.
   - So neste caso: vira excecao registrada.
   - Precisa de alteracao: diga.
   - Outra: descreva.
2. "Isso vem do padrao (peca X, usada em [telas]). Muda so nesta tela ou em todas?"
   - Em todas (Recomendado): troca na fonte do tema e no catalogo.
   - So nesta: vira excecao registrada.
   - Outra: descreva.
3. Primeira adocao, sem catalogo: "Quais telas uso como referencia?" com a lista das candidatas reais do projeto, uma opcao por tela, e "Outra: descreva". So marcar "(Recomendado)" na candidata que tiver motivo concreto.

Decisao ja dita pelo responsavel nao e perguntada de novo.

## Onde documentar

| O que | Onde |
|---|---|
| Tipo de tela, molde e tela de referencia | Catalogo visual do projeto, tabela "Tipos de tela" |
| Peca nova, revisao, variante `V##`, excecao `E##`, divergencia `D##` | Catalogo visual do projeto, ficha da peca e tabelas do dono |
| Onde cada peca e usada | Catalogo visual do projeto, indice de usos |
| Aplicacao e excecao na tela | Documento da tela, parte de padronizacao visual |
| Pergunta sem resposta | `fila-de-pedidos` |

O padrao central guarda so o formato; valores, telas de referencia e arquivos do molde ficam no projeto.

## O fiscal confere

- Cada peca da tela bate com a linha do catalogo, conferida na tela aberta. [leitura]
- Nenhuma cor ou estilo de peca comum em estilo de modulo. [maquina*]
- Padrao novo so com resposta do responsavel e gravado no catalogo. [leitura]
- Excecao aplicada tem os tres vinculos (catalogo, marcador no codigo, documento da tela). [maquina*]

[maquina*] = verificador declarado pelo projeto; sem ele, leitura.

## Sem recurso

- Sem menu de opcoes: opcoes numeradas (1, 2, 3 e "Outra: descreva"), respondidas pelo numero.
- Sem subagente: o mesmo agente repassa a lista de `fiscal` no fim, peca por peca.
- Sem hook ou verificador: os itens [maquina*] viram leitura do estilo do modulo.
- Sem navegador: declarar a conferencia visual NAO_EXECUTADA; nunca inventar captura nem marcar a tela como conferida.
