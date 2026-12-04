---
name: mapa-de-linhas
description: "Use quando escrever ou alterar qualquer linha de codigo: toda linha pertence a uma identificacao documentada, e ao passar numa tela o mapa cobre a tela inteira."
---

# Mapa de linhas

## Quando usar
- Depois de qualquer edicao de codigo (PHP, JS, CSS, SQL ou outra linguagem liberada) e ao criar arquivo de codigo.
- "O que e esse trecho?", "de quem e essa linha?", "altera essa tela/funcao".

## Consulte antes
- `../../references/DOCUMENTACAO.md`, secao "Identificacao e documentacao interna do codigo".
- Padrao tecnico do projeto: formato do cabecalho e da identificacao e o comando do mapa em VERIFICADORES (Mixupa: `node scripts/documentacao/faixas.js mapa <arquivos>`).
- Inventario de identificacoes do projeto.

## Passos
1. Antes de mexer numa tela, gerar o mapa de TODOS os arquivos dela (tela, script, estilo, acao, servico, repositorio, migrations usadas): faixa de linhas -> identificacao dona. Tela que existe tambem em app: incluir os arquivos da linha dela no Mapa do mobile (`offline-app`). Rodar de novo no fim.
2. Todo arquivo de codigo tem cabecalho: identificador do arquivo, modulo dono, finalidade e documento dono (sem cadastro falso, sem repetir regra de negocio). Sem convencao do projeto: `ARQUIVO_ID`, `MODULO_DONO`, `FINALIDADE`, `DOCUMENTO_CANONICO`.
3. Toda unidade (funcao, metodo, acao, handler, bloco de tela) tem identificacao `DNA_ID` junto dela, nao so no topo, com descricao que bate com o corpo. Auxiliar privado usa `DNA_AUX` e aponta o pai; SQL usa `SQL_ID`. Nao reduzir a granularidade nominal que o projeto ja exige.
4. Linha nova ou alterada fica dentro de uma identificacao; linha SEM DONO em arquivo tocado reprova.
5. Arquivo novo nasce 100% coberto. Arquivo antigo nao piora: o numero da divida registrada nao sobe e nenhum arquivo entra na lista; ao documentar, baixar o numero no mesmo lote.
6. O DNA e a identidade estavel da capacidade: nao sufixar nem trocar por numero de issue ou PR. Nao criar identificacao por linha, variavel local ou div decorativa; nao colar codigo sob identificacao alheia; nao duplicar identidade entre implementacoes.
7. Extracao ou renomeacao mantem o DNA da mesma capacidade, atualiza caminho e simbolo nos mapas e reconcilia carregamento, interface publica e consumidores.
8. DNA ajuda a localizar, mas nao prova desuso: busca textual vazia nao prova desuso dinamico. Codigo sem uso achado no mapa e apontado para remocao (`construir`).
9. Entrada publica ou contrato nao obvio documenta finalidade, parametros/tipos/unidades, retorno, erros e efeitos. Comentario explica so decisao ou cuidado que o codigo nao mostra; nao comentar cada linha nem repetir nome obvio. DNA ou comentario nao substitui contrato nem teste. Sem segredo nos exemplos. Limites e nomes de JS: `molde-de-modulo`.
10. Identificacao nova entra no inventario e no documento dono no mesmo lote (`documentacao`). O mapa calcula a linha atual; historico fixa SHA/caminho/trecho, conforme [localizacao e entrega](../../references/DOCUMENTACAO.md#rastreabilidade-dna-issue-pr-e-commit). Texto/asset sem DNA funcional usa identidade propria, sem faixa ficticia.
11. Trecho sem dono fora do pedido: mapear a tela inteira no mesmo lote se o responsavel aprovar; senao abrir ficha (`fila-de-pedidos`).

## Perguntas ao responsavel
Havendo linha SEM DONO fora do trecho pedido, perguntar uma vez, com a contagem:
"A tela X tem N linhas sem documentacao em M arquivos. Documento a tela inteira agora?"
1. Documentar a tela inteira (Recomendado): mapeia e identifica tudo no mesmo lote.
2. So a parte que vou tocar: o resto vira ficha na fila.
3. Outra: descreva.

## Onde documentar
- Identificacao: no proprio codigo.
- Inventario de identificacoes e documento da tela ou cadeia: no projeto (destinos em `documentacao`).

## O fiscal confere
Marca [maquina*] = verificador que o projeto declara; sem ele vira [leitura].
- Nenhuma linha sem identificacao nos arquivos tocados [maquina*].
- A divida nao cresceu e nenhum arquivo foi incluido nela [maquina*].
- Identificacoes novas estao no inventario [maquina*].
- Avisos de bloco grande do mapa lidos e tratados [leitura].
- A descricao da identificacao bate com o codigo [leitura].
- Nenhum DNA colado so para passar [leitura].
Laudo em `fiscal`.

## Sem recurso
- Sem script de mapa: percorrer cada arquivo e listar a mao "faixa -> identificacao" no aviso final, marcando as linhas sem dono.
- Sem menu de opcoes: numerar 1, 2, 3 e "Outra: descreva".