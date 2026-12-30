---
name: interface
description: "Use quando precisar decidir visual sem referencia aprovada, criar ou mudar o tema, desenhar site, loja ou sistema novo, ou escolher ferramenta de design."
---

# Interface

## Quando usar
- "Deixa mais bonito", "cria o visual do site", "qual tema", "usa o getdesign/21st".
- Primeira tela de um projeto; site, loja ou sistema novo; criar ou mudar o tema.
- Decidir botoes, estados (carregando, vazio, erro), movimento ou comportamento de lista sem padrao aprovado.
- Nao e aqui: tela nova com molde -> `tipos-de-tela`; ponto em tela existente -> `medir-tela`.

## Consulte antes
- [metodo](references/design-metodo.md), [perfis](references/design-perfis.md), [base](references/design-base.md), [catalogo de referencias](references/design-catalogo.md), [MCPs por cliente](references/design-fontes-mcp.md), [inventario](references/fontes.lock.json).
- Catalogo visual do projeto: campo `PADRAO_VISUAL` do AGENTS (o projeto declara o caminho), feito pelo [modelo visual](../../templates/PADRAO_VISUAL.md).
- [references/detalhes.md](references/detalhes.md): redacao completa de cada passo, pelo titulo citado entre parenteses.

## Passos
1. Pedido com efeito visual sem referencia aprovada -> classificar a finalidade (sistema, site ou comercio) pelo perfil -> familia registrada no catalogo do projeto (Metodo de design).
2. Antes de pesquisar fora -> procurar a composicao aprovada do projeto; fonte externa complementa, nunca substitui -> equivalente reutilizado ou lacuna comprovada.
3. Lacuna real -> pesquisar so o recorte necessario do acervo/MCP; ferramenta ausente: declarar o estado factual, nao inventar uso -> referencia com fonte e revisao (Escolha e comparacao de ferramentas).
4. Tema sistemico -> tokens e pecas numa fonte implementada (arquivo de tema que o projeto declara), varios consumidores; modulo so posiciona -> sem CSS/markup copiado nem peca duplicada (Tema sistemico).
5. Desktop e celular -> mesma peca e contrato, com variantes nomeadas e condicao de troca -> mesmos dados e tarefas nos dois modos (Desktop e mobile).
6. Botoes -> comparar fluxos e efeitos pelo [contrato de utilidade](../especificar/references/detalhes.md#utilidade-e-equivalencia-das-acoes) antes de criar uma acao. Usar rotulo com o verbo do resultado, semantica nativa, estados (indisponivel, carregando, falha) e confirmacao em acao destrutiva -> acao previsivel por mouse e teclado (Botoes com sentido).
7. Estados -> tratar carregamento, vazio e erro com o componente existente; movimento so com finalidade -> `motion-principles` (Estados de carregamento).
8. Listas -> contrato comum de paginacao, ordenacao, exportar o filtrado, carregamento e estados, com o [inventario de desempenho](../desempenho-mobile/references/construcao.md#inventario-de-desempenho-por-tela-e-recurso); medicao e orcamentos -> `desempenho-mobile` (Contrato de listas).
9. Proposta nova (direcao, tema ou peca) -> mostrar renderizada e levar ao responsavel por `tipos-de-tela` ("gravo como padrao?") -> sem resposta fica PROPOSTO, nunca vira padrao sozinha.
10. Codigo -> o executor principal escreve; nao acionar gerador remoto por iniciativa; recurso externo nao autoriza framework, dependencia nem reforma de tela aprovada.
11. Antes do `fiscal` -> entregar a lista fonte/ferramenta -> tela/arquivo -> consulta -> decisao, com prova e limites (Plugins de design).
12. Efeito em outra tela da cadeia -> so no alcance autorizado (Conexoes funcionais); revisao entre duas IAs -> `duas-ias`.

## Perguntas ao responsavel
Primeira adocao visual, uma vez, com ate 3 direcoes mostradas renderizadas: "Qual destas direcoes usamos como base?"
- Direcao A (Recomendado): vira a base do tema e do catalogo visual.
- Direcao B: vira a base no lugar da A.
- Direcao C: vira a base no lugar da A.
- Outra: descreva.

Demais perguntas ficam em `tipos-de-tela` e `medir-tela`. Decisao ja dita pelo responsavel nao e perguntada de novo.

## Onde documentar
- Perfil, referencias de design usadas (fonte e revisao), setup e decisoes vigentes: catalogo visual do projeto.
- Tokens e pecas: arquivo de tema que o projeto declara. Exemplo (Mixupa): `base.css` (visual) e `app.js` (comportamento).
- Contrato de cada tipo de lista e estados aplicados: catalogo visual e documento da tela.
- Pergunta sem resposta: `fila-de-pedidos`.

## O fiscal confere
- Referencias usadas registradas com fonte [leitura]
- Acervo integro pelo validador central [maquina]
- Nenhuma peca redefinida fora do tema (verificador que o projeto declara em VERIFICADORES; sem ele, leitura) [maquina]
- Estados de carregamento, vazio e erro presentes [leitura]
- Desktop e celular conferidos no mesmo padrao [leitura]
- Ferramenta ou MCP citado tem uso observado, nao so alegado [leitura]

## Sem recurso
- Sem hook: rodar a mao os verificadores que o projeto declara e anotar a saida.
- Sem subagente: a mesma IA confere em passada separada e avisa "sem fiscal separado".
- Sem menu de opcoes: numerar (1 Direcao A, 2 Direcao B, 3 Direcao C, 4 Outra: descreva) e aceitar a resposta pelo numero.
- Sem MCP ou plugin de design: usar a base local pelo metodo e declarar a indisponibilidade; nunca alegar consulta ou invocacao.
- Sem navegador: verificacao visual fica NAO_EXECUTADO; imagem gerada e proposta, nao prova.
