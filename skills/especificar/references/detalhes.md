# Especificar: detalhes

Redacao completa dos passos da skill `especificar`. A skill e o sumario; aqui fica o que nao cabe em dois minutos de leitura.

## 1. Coisa nova, ajuste ou proposta

| Situacao | O que fazer |
|---|---|
| Cria item de menu, rota, aba, modal, relatorio, tabela ou coluna de banco, regra de negocio, engrenagem ou efeito em outro modulo que nao existe | Perguntas, corte, resumo e ok antes de construir |
| Campo, botao, coluna de lista, texto ou cor em tela que existe | Direto: `medir-tela` e `construir` |
| Correcao de defeito, texto ou visual que volta ao contrato aprovado | Direto: consulta curta, informar a diferenca, corrigir; sem entrevista nem redesenho |
| A decisao ja esta no documento dono, na fila ou no catalogo | Nao pergunta; cita a fonte no resumo |
| Outra IA ja gravou a "Especificacao aprovada" do item | Nao pergunta de novo; constroi por ela, depois de conferir em `duas-ias` que ela nao esta construindo a mesma coisa |
| Duvida se e novo ou ajuste | E novo so se cria um item da primeira linha. Botao ou campo em tela existente e ajuste, mesmo criando permissao |
| Pedido de ideia, sugestao, analise, planejamento ou "como ficaria?" sem ordem de executar | So proposta (secao 5); nao construir |

Pedido imperativo e claro de ajuste ou correcao: informar o entendimento em uma a tres linhas e prosseguir na mesma execucao; nunca encerrar em "entendi", "vou fazer" ou "posso construir?".

Ordem direta nao autoriza locais adicionais, alteracao alheia, dado oficial, permissao nem publicacao.

## 2. Preparo: identificar a tarefa antes de desenhar

1. Reformular: quem executa qual tarefa, em qual contexto, para obter qual resultado.
2. Nao trocar em silencio a solucao pedida por outra: explicar a equivalencia e pedir o ok quando mudar a experiencia.
3. Ler, nesta ordem: sumario do projeto, documento da pagina e da aba, regra ou contrato dono, paginas consumidoras, codigo e dados pertinentes. Seguir as dependencias encontradas.
4. Nao inventar comportamento porque o modulo tem nome familiar. Capacidade usada numa tela continua sendo do modulo dono da regra.
5. Abrir a tela pedida e a referencia no ambiente local e rastrear cada elemento atingido: eventos, modais, acoes, servicos, contratos, dados, regras de disponibilidade e consumidores em outras telas e aparelhos.
6. Projeto ou capacidade nova: confrontar o pedido com os contratos do projeto (briefing visual, fluxo do app, requisitos tecnicos), conforme `documentacao`. Descobrir quais telas, cliques e transicoes levam ao resultado e quais modulos, contratos e dados o sustentam.
7. Reconstrucao fiel preserva o contrato de origem; diferenca pedida e evolucao, sem presumir redesenho.
8. Codigo existente e evidencia de comportamento, nao de aprovacao. Divergencia entre codigo, documento e decisao: reconciliar; nunca documentar o defeito como regra nova.
9. Elo inacessivel ou nao comprovado: declarar `NAO_DESCOBERTO`; nao inventar conclusao nem afirmar ausencia.

A investigacao e profunda; o que vai ao responsavel e curto.

## 3. Entender a finalidade e o impacto antes de mudar

- Interpretar a fala do responsavel pelas decisoes vigentes: qual problema ele quer resolver, para que o elemento foi criado e qual regra precisa continuar.
- Remover um botao, mover uma aba e encerrar a capacidade sao pedidos distintos. Tirar da tela nao autoriza interromper dados ou consumidores.
- Procurar tambem consumidores nao registrados, pelos identificadores, chamadas e contratos. Documento parcial ou desatualizado nao permite afirmar impacto completo.
- Antes de mudanca que rompa comportamento ou conexao, dizer curto: o que deixa de existir, quem recebe ou devolve essa informacao, o efeito em cada local e onde a funcao continua. Pedir so a decisao ausente e aguardar antes da parte dependente.
- Faltou explicacao: investigar antes de perguntar. Continuou desconhecida: pergunta I1 do banco ("Para que este item serve e quem precisa da informacao dele?"). A resposta completa o documento dono (`documentacao`).
- Deducao do codigo nao vira intencao atribuida ao responsavel.

### Decisao anterior vem primeiro

Antes de perguntar sobre pagina, capacidade ou conexao nova, buscar ideias, decisoes e vinculos futuros ja registrados sobre as entidades envolvidas (fila, sumarios, documento dono, regras e contratos), pelos identificadores e pelos termos do pedido.

Achou: apresentar primeiro, com a fonte: "Voce havia explicado X para Y; esta registrado em Z como previsto/aprovado/construido. Este pedido acrescenta ou muda o que?". Usar as palavras comprovadas. Sugestao da IA nao vira pedido nem aprovacao do responsavel.

- Vale a especificacao vigente e ideias futuras ainda validas; versao substituida e sugestao descartada nao voltam.
- Conversa antiga so esclarece lacuna real; o que for confirmado vai para o documento dono e a conversa deixa de ser dependencia. A marcacao de contexto consolidado do recorte e de `documentacao`.
- Fala nova do responsavel incrementa ou substitui a decisao documentada, so no trecho que mudou; as respostas anteriores ainda validas ficam.
- Busca sem resultado ou lembranca vaga nao permite dizer que a ideia nunca existiu.

## 4. Checklist interno antes de perguntar

Marcar cada tema como `RESOLVIDO_PELO_PEDIDO`, `RESOLVIDO_PELO_SISTEMA`, `PRECISA_DECISAO` ou `NAO_SE_APLICA`. Sem acesso: `NAO_DESCOBERTO`.

| Tema | O que descobrir |
|---|---|
| Objetivo | Usuario, tarefa, contexto de uso, resultado e limites do pedido |
| Entrada e continuidade | Menu, rota, tela ou aba de origem, proxima etapa, retorno e preservacao de contexto |
| Responsabilidade | Modulo dono, capacidade existente, equivalentes reutilizaveis e o que fica intocado |
| Regras | Decisoes vigentes, estados e transicoes permitidas, calculos, unidades e efeitos entre modulos |
| Informacao | Campos indispensaveis, origem oficial, editavel/calculado/exibido/filtro/temporario e destino |
| Acoes | Tarefa atendida, condicao de disponibilidade, permissao, efeito observavel e recuperacao |
| Integracao | Contratos reais, quem le e escreve, persistencia e consumidores afetados |
| Visual | Referencia aprovada, pecas existentes, responsividade e peculiaridades protegidas |
| Aceite | Cenarios observaveis de sucesso, falha, acesso, persistencia e efeitos |

Regras das perguntas:

- So `PRECISA_DECISAO` vira pergunta; nunca nome de arquivo, endpoint, tabela ou tamanho ja definido no projeto.
- Nao repetir resposta conhecida. Limite de acesso se resolve investigando ou pedindo autorizacao, nao pedindo que o responsavel invente fato tecnico.
- Dado: reutilizar primeiro dado e contrato compativel (`banco-de-dados`). Perguntar so a decisao de significado: mesma identidade ou papel distinto, finalidade, preservacao de historico, retencao e destino dos vinculos.
- Tela x aba x modal: tela para tarefa com identidade ou fluxo proprio; aba para contexto da mesma entidade; modal para acao curta no contexto; ampliar ou reutilizar quando a responsabilidade e compativel.
- Uma por vez, com a tela aberta, comecando por "Pedido N: <resumo em uma frase>". A pergunta se explica sozinha.
- Teto fixo de 10, contando T1 e a pergunta de corte; o resumo nao conta. Classes e estouro: passo 4 da skill.

## 5. Proposta (quando o pedido e de ideia ou analise)

- Mostrar so o recorte afetado, na linguagem da operacao.
- Nomear telas, abas, entrada, finalidade de cada parte, campos, botoes e o resultado de cada acao; informar estados, acesso, navegacao posterior, referencia visual, impactos e aceite do recorte.
- Separar `COMPROVADO`, `PROPOSTO` e `A_LOCALIZAR`. Nao citar rota, API, tabela ou permissao como se existisse.
- Proposta nao constroi. Quando o responsavel mandar construir, a proposta aprovada entra no preparo como decisao ja tomada e o fluxo segue para o resumo.
- Aprovar a proposta funcional nao aprova um visual ainda nao mostrado; visual sem referencia e de `interface` e `tipos-de-tela`. Prototipo aprovado nao comprova integracao real (`prototipo-real`).

## 6. Contrato de utilidade de botoes e elementos

Toda acao criada ou alterada responde:

1. Qual requisito, decisao ou necessidade do fluxo a justifica (tarefa).
2. Quem usa, em qual contexto e pre-condicao (usuario).
3. Qual verbo no rotulo descreve o resultado observavel (rotulo-verbo).
4. Qual comportamento local, navegacao, consulta ou gravacao executa (efeito).
5. Qual peca do catalogo, regra ou contrato e qual prova a sustentam (evidencia).

Essas respostas viram a linha da acao na tabela da `## Especificacao aprovada`.

- `SEM_TAREFA_COMPROVADA` nao entra na pergunta, no resumo nem no codigo: exportar, dashboard, cartoes de indicadores, filtros, CRUD completo, configuracoes ou atalhos por costume, simetria ou para preencher espaco. Se a IA acha util, vai para a pergunta de corte.
- Cancelar, voltar, fechar, tentar de novo e acessibilidade podem ser necessarios ao fluxo sem pedido individual; isso nao serve para acrescentar capacidade de negocio.
- Revisao nos dois sentidos: todo requisito aprovado tem solucao; todo elemento proposto tem razao. Botao tecnicamente ligado pode continuar sem utilidade.
- Nao esconder acao essencial em menu para parecer enxuto. Priorizar a tarefa principal pelo contexto, sem numero fixo de botoes.
- Elemento existente que parece inutil: investigar e propor a remocao; nunca apagar fora do alcance autorizado.

### Utilidade e equivalencia das acoes

Aplicar antes de desenhar e novamente na tela entregue, inclusive quando só muda um botão. Usar a linha da ação na especificação e o mapa existentes.

1. **Partir da tarefa.** Identificar quem precisa fazer o quê, em qual estado, sobre qual registro ou seleção e qual resultado deve aparecer. Percorrer o caminho atual. Se a função existe e está difícil de achar, propor melhorar o rótulo ou o acesso no alcance autorizado. Não acrescentar outro comando por conveniência.
2. **Inventariar a tela inteira.** Verificar cabeçalho, rodapé, barras fixas, menus abertos, linhas, atalhos, ícones, abas e modais por perfil, estado e largura. Rastrear cada controle até o destino, função, contrato e efeito observado. Comparar também as propostas entre si antes de implementar. Nome, ícone, posição, código e URL sozinhos não determinam equivalência.
3. **Comparar referências.** Começar pela própria tela e pela tarefa equivalente já aprovada no sistema. Para uma lacuna ou referência solicitada, examinar a tela, demonstração ou documentação acessível de outro sistema com a mesma tarefa, conforme `interface`. Anotar fonte, fluxo observado, passos, erro evitado ou tempo poupado quando medido, o que aproveitar, o que descartar e por quê. Captura de tela só comprova o visível. Referência indisponível fica explícita. Nunca importar botões ou regras de outro produto por padrão.
4. **Decidir pelo resultado.** Mesmo perfil, estado, alvo, finalidade e resultado no mesmo contexto significam uma ação. Reutilizar o controle e a lógica. Se só parte da necessidade estiver coberta, adaptar o existente dentro da autorização. Criar somente quando houver uma diferença útil comprovada. Nomear a diferença no resumo. Sem motivo para uma segunda entrada, reprovar a duplicação nova.
5. **Distinguir exceções.** Botões por linha com alvos diferentes, salvar rascunho e enviar para aprovação, versões de celular e computador mutuamente exclusivas e acesso por teclado podem ser legítimos. Um segundo acesso simultâneo ao mesmo efeito exige motivo documentado e previsão aprovada, com uma só lógica. Não apagar nem ocultar legado aprovado por conta própria. Mostrar ao responsável onde os caminhos se repetem, impacto e recomendação de manter, mover ou unificar.
6. **Provar.** No navegador comparar o conjunto aprovado com os controles disponíveis e os resultados de cada ação, inclusive após reabrir ou trocar de largura. Exigir uma única operação de negócio por intenção. Testar também reenvio quando a regra exigir. Falta de mapeamento ou de prova mantém a validação pendente. Aplicar o [teste de ações](../../verificar/references/detalhes.md#teste-de-acoes-da-tela).

Pedido de remover botao: localizar copias e entradas alternativas, quem ainda chama a funcao e qual regra motivou a existencia. Informar se a capacidade termina ou continua em local identificado pelo nome. A remocao em si (gatilhos, codigo exclusivo, testes) e de `construir`.

## 7. Escopo e mudancas

- O resumo diz o que sera criado, alterado, reutilizado e preservado; nao existe arquivo de plano paralelo.
- Uma duvida bloqueia so a parte dependente; essa parte nao e construida por suposicao.
- Autorizacoes distintas: o ok do resumo libera construir no ambiente local. Banco oficial, permissao concedida, commit, push e publicacao seguem `banco-de-dados`, `seguranca`, `salvar-no-git` e `prototipo-real`.
- Nao aumentar o escopo por conveniencia tecnica. Local fora do alcance precisa ser autorizado pelo nome e vira ficha em `fila-de-pedidos`.
- Efeito colateral nao autorizado: perguntar antes; nunca alterar primeiro para mostrar depois.
- Mudanca de ideia: resolver expressamente o destino dos locais antigos ainda nao decididos.
- Pedido incompleto depois do ok: a parte que faltou vira pedido de continuacao (`fila-de-pedidos`).

## 8. Passagem para a construcao e cenarios

A construcao recebe a `## Especificacao aprovada` e seus vinculos; nao inventa decisao ausente. Antes de escrever, conferir de novo se as fontes mudaram (`duas-ias`). Na entrega, confrontar o resumo com o resultado (`verificar`, `fiscal`). O aceite da tela pronta ("Pedido N: voce pediu X. Esta boa?") e de `fila-de-pedidos`.

Cenarios para revisar esta skill (avaliacao de comportamento, por leitura):

| Pedido | Comportamento esperado |
|---|---|
| "Financeiro no cliente" | Localizar dono e contratos; perguntar a ligacao (grupo F); nao criar financeiro paralelo |
| "Corrigir o salvar" | Rastrear e restaurar a cadeia aprovada; nenhuma pergunta de especificacao |
| "Criar tela nova" | Preparo, T1, ate 10 perguntas, corte, resumo, ok, gravar a secao e so entao construir |
| "Adicionar exportar porque cabe no cabecalho" | Nao incluir; no maximo item da pergunta de corte, sem tirar requisito legitimo |
| "Reaplicar o padrao" | Preservar peculiaridade aprovada e perguntar antes de muda-la (`medir-tela`) |
| Segunda IA recebe o mesmo pedido | Le a "Especificacao aprovada" e nao pergunta de novo |

## 9. Conexoes entre telas e modulos

- Perguntar pelo nome a ligacao com outra tela ou modulo somente quando houver efeito que o pedido nao autorizou (grupo F do banco). Detalhe tecnico indispensavel dentro do pedido nao pede nova autorizacao.
- Separar evidencia de hipotese ao descrever a ligacao.
- Toda ligacao aprovada aparece na coluna "Efeito em outro modulo" da tabela. O registro nos dois lados, com estados e rastro, e de `documentacao`.

## Redacao completa dos trechos encurtados no SKILL.md

Nao usar:

- Campo, botao, coluna de lista, texto ou correcao em tela existente (mesmo criando permissao): direto por `medir-tela` e `construir`.
- Decisao ja escrita no documento dono, na fila ou no catalogo: citar a fonte e construir.
- Pedido de ideia, analise ou "como ficaria?": responder so com proposta, sem construir (detalhes, secao 1).

4. **Escolha das 10.**
   - Classe 1, entra sempre: tabela ou coluna de banco, dinheiro, estoque, permissao, item de menu, efeito em outro modulo.
   - Classe 2, se sobrar vaga: abas, colunas, filtros, botoes, tela x modal; juntar em um pacote por referencia.
   - Classe 3, nunca: cor, tamanho, posicao, borda (vem do tema).
   - Passou de 10: o resto segue a referencia e aparece no resumo em "Assumi igual a".

Nao perguntar o que da para descobrir (arquivo, tabela, endpoint, tamanho). Decisao anterior achada: apresentar primeiro, com a fonte.

Tipo sem referencia: dizer isso e nao marcar recomendado por referencia.

: exportar, dashboard, indicadores, filtros, CRUD completo, configuracao ou atalho por costume.

| Pergunta pendente | So no chat e na ficha do pedido (`fila-de-pedidos`); nenhum arquivo por tarefa |
| Item "depois" | Ficha nova em `fila-de-pedidos` |
| Feito ou nao feito | Ficha do pedido; nao repetir estado na especificacao |
