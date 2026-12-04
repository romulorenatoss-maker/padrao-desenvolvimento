---
name: especificar
description: 'Use quando o pedido criar algo que ainda nao existe (tela, aba, modal, relatorio, tabela, regra, engrenagem, ligacao entre modulos, offline): perguntar antes, com opcoes prontas, e so construir com o ok do resumo.'
---

# Especificar

Redacao completa: [references/detalhes.md](references/detalhes.md).

## Quando usar
- "Quero uma tela de...", "cria um relatorio", "faz uma aba para...".
- "A partir de agora, quando X entao Y."
- "Liga o modulo A no B", "isso precisa funcionar sem internet".
E novo somente se cria item de menu, rota, aba, modal, relatorio, tabela ou coluna de banco, regra, engrenagem ou efeito em outro modulo que ainda nao existe.

Nao usar: campo, botao, coluna de lista, texto ou correcao em tela existente (direto por `medir-tela` e `construir`); decisao ja escrita no documento dono, na fila ou no catalogo (citar a fonte e construir); pedido de ideia ou analise (so proposta).

## Consulte antes
1. Entrada da tarefa ja feita por `analisar`; ficha do pedido e pedidos da mesma tela: `fila-de-pedidos`.
2. Documento dono da tela ou da regra (pelo sumario do projeto).
3. Catalogo de tipos de tela do projeto (`tipos-de-tela`), com a tela de referencia mais parecida aberta no ambiente local.
4. [references/banco-de-perguntas.md](references/banco-de-perguntas.md): texto pronto das perguntas.
5. `## Especificacao aprovada` do item: se outra IA ja gravou, nao perguntar de novo; conferir em `duas-ias` se ela ainda esta ativa nos arquivos e construir por ela.

## Passos
1. **Preparo.** Marcar cada tema (objetivo, entrada, responsabilidade, regras, informacao, acoes, integracao, visual, aceite) como `RESOLVIDO_PELO_PEDIDO`, `RESOLVIDO_PELO_SISTEMA`, `PRECISA_DECISAO` ou `NAO_SE_APLICA`. So `PRECISA_DECISAO` vira pergunta. Decisao anterior achada: apresentar primeiro, com a fonte.
2. **Primeira pergunta = tipo de tela** (T1). Antes, abrir a Tabela de tipos de `tipos-de-tela` (references/detalhes.md): a pergunta tipica do tipo entra nas 10; catalogo sem tela molde: perguntar qual e. Pedido sem tela (regra, dado): registrar `NAO_SE_APLICA` e comecar por "Isto entra onde?" (O1).
3. **Ate 10 perguntas, uma por vez**, com a tela aberta, comecando por "Pedido N: <resumo em uma frase>". Cada pergunta ja traz a resposta tirada da referencia como primeira opcao, com "(Recomendado)": "Em [ref] e assim: [...]. Faco igual?". Zero pergunta em aberto: ir direto ao resumo.
4. **Escolha das 10.** Classe 1, entra sempre: banco, dinheiro, estoque, permissao, menu e modulo dono (O1), carga da lista ao abrir (Carga), termo de negocio ambiguo (venda, receita), efeito em outro modulo. Classe 2, se sobrar vaga: abas, colunas, filtros, botoes, tela x modal, em um pacote por referencia. Classe 3, nunca: cor, tamanho, posicao, borda. Passou de 10: o resto segue a referencia e aparece em "Assumi igual a".
5. **Pergunta de corte** (ocupa uma das 10): listar o que a IA pensou em criar sem ser pedido; a recomendada e nao criar. Item nao marcado nao e construido e entra em "NAO vou construir". Nada alem do pedido: declarar no resumo e nao perguntar.
6. **Resumo (sempre, curto) e ok.** So o ok libera construir no ambiente local; esse ok NAO e o aceite da tela pronta. "Ajustar" refaz so o ponto e repete o resumo. Silencio ou outro assunto nao aprovam.
7. **Gravar e seguir.** Com o ok, gravar `## Especificacao aprovada` no documento da tela e seguir para `tipos-de-tela` (tela) ou `molde-de-modulo` (modulo, regra, dado) e `construir`.
8. **Contrato de utilidade.** Todo botao e campo tem tarefa, usuario, rotulo-verbo, efeito e evidencia. `SEM_TAREFA_COMPROVADA` nao entra. Cancelar, voltar, fechar, tentar de novo e acessibilidade entram sem pedido.
9. **Offline ou app.** Nao construir antes: as perguntas e a arvore de tecnologia sao de `offline-app`; o resumo traz tecnologia pela arvore, Mapa do mobile e atualizacao ao entrar; o teto de 10 e do pedido inteiro.
Duvida bloqueia so a parte dependente. O ok do resumo nao autoriza dado oficial, permissao concedida, commit nem publicacao (`banco-de-dados`, `seguranca`, `salvar-no-git`, `prototipo-real`).

## Perguntas ao responsavel
**T1 (primeira).** "Pedido N: [resumo]. Que tipo de tela e esta?"
- [tipo da referencia mais parecida], igual a [tela ref] (Recomendado) / [outro tipo do catalogo] / Nao e tela: e regra ou dado / Outra: descreva
**Carga (sempre, em lista ou relatorio).** "Quanto de [lista] aparece ao abrir?" - Primeira pagina, 50 linhas (Recomendado) / So depois de filtrar / Tudo / Outra: descreva
**Corte.** "Pensei em incluir isto, que voce nao pediu: [lista]. Isso precisa existir agora?"
- Nenhum, so o que pedi (Recomendado) / [uma opcao por item] / Outra: descreva
**Resumo.** "Entendi assim:
- Vou construir: [tela/aba/modal, com as acoes].
- Ao salvar: [o que grava e o que gera em outro modulo]. Ao cancelar/desfazer: [efeito].
- Quem pode: [perfis].
- De onde vem o dado: [origem].
- Assumi igual a [ref]: [itens nao perguntados].
- NAO vou construir: [itens cortados].
- Vou documentar em: [documento dono]. O fiscal confere: [itens verificaveis].
Esta certo?"
- Construir assim (Recomendado) / Ajustar um ponto: diga / Cancelar / Outra: descreva
Demais perguntas: copiar de `references/banco-de-perguntas.md`, trocando [ref] pelo nome real.

## Onde documentar
| Coisa | Destino |
|---|---|
| Resumo aprovado de tela, aba ou modal | Secao de titulo fixo `## Especificacao aprovada` no documento da tela; uma subsecao `### <aba ou modal>` por item, substituida no lugar, nunca duplicada |
| Resumo aprovado de regra ou dado | Mesma secao, no documento dono da regra |
| Conteudo da secao | Primeira linha "Pedido N, DD/MM/AAAA"; o resumo; a tabela `Acao \| O que faz \| Efeito em outro modulo \| Como confiro`, uma linha por botao, filtro ou link |
| Pergunta pendente, item "depois", feito ou nao feito | Ficha do pedido em `fila-de-pedidos` ("depois" = ficha nova); nenhum arquivo por tarefa |
| Documento de tela nova e seus indices | `documentacao` |

## O fiscal confere
- Cada linha de "Vou construir" existe no ambiente local e faz o que a tabela diz. [leitura]
- Nada de "NAO vou construir" aparece no diff. [leitura]
- A secao `## Especificacao aprovada` existe para tela nova. [maquina*] (verificador do projeto; sem ele, leitura)
- Nenhum botao ou campo sem efeito ou sem tarefa. [leitura]
- Foram no maximo 10 perguntas, a primeira foi o tipo de tela e houve ok ao resumo antes do primeiro arquivo escrito. [leitura]
Fechamento: `verificar` e `fiscal`.

## Sem recurso
- **Sem menu de opcoes:** opcoes numeradas (1, 2, 3 e "Outra: descreva"), respondidas pelo numero.
- **Sem escolha multipla (pergunta de corte):** itens numerados e "responda os numeros, ou 0".
- **Sem navegador ou tela aberta:** citar a referencia pelo nome e documento e dizer "nao abri a tela"; nao marcar recomendado sem ler a referencia.
- **Sem subagente:** a mesma IA faz o preparo e a conferencia do fiscal em passada separada e avisa "sem fiscal separado".
