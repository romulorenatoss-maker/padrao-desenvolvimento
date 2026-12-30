# Especificar: detalhes

Redacao completa dos passos da skill `especificar`. A skill e o sumario; aqui fica o que nao cabe em dois minutos de leitura.

## 1. Coisa nova, ajuste ou proposta

| Situacao | O que fazer |
|---|---|
| Nova capacidade, mesmo num protótipo ou em tela existente, inclusive botão, campo, filtro, link, coluna, permissão, regra ou destino novo | Investigar, entrevista no chat com possibilidades, resumo e ok antes de implementar |
| Qualquer mudança de tela ou função, incluindo texto, aparência, remoção, correção e efeito indireto | Mapear e confirmar no chat a finalidade e o resultado antes de alterar, ainda que tudo caiba numa pergunta |
| Decisão já tomada sobre parte do pedido | Citar a fonte e levar ao resumo. Não repetir a pergunta nem dispensar a confirmação do novo conjunto |
| Mesma especificação já aprovada para o mesmo pedido e revisão | Conferir validade, alcance e trabalho concorrente em `duas-ias`. Retomar sem refazer a entrevista |
| Dúvida entre restaurar e ampliar | Comparar o efeito com o contrato anterior. Tratar a possível ampliação como nova até esclarecer |
| Pedido de ideia, sugestao, analise, planejamento ou "como ficaria?" sem ordem de executar | So proposta (secao 5); nao construir |

Pedido direto de ajuste ou correção também exige confirmação. Mostrar o que muda, o que continua funcionando e qual problema se pretende resolver. Depois do ok, prosseguir sem repetir a entrevista a cada correção interna do mesmo escopo.

Ordem direta nao autoriza locais adicionais, alteracao alheia, dado oficial, permissao nem publicacao.

## 2. Preparo: identificar a tarefa antes de desenhar

1. Reformular: quem executa qual tarefa, em qual contexto, para obter qual resultado.
2. Nao trocar em silencio a solucao pedida por outra: explicar a equivalencia e pedir o ok quando mudar a experiencia.
3. Ler, nesta ordem: sumario do projeto, documento da pagina e da aba, regra ou contrato dono, paginas consumidoras, codigo e dados pertinentes. Seguir as dependencias encontradas.
4. Nao inventar comportamento porque o modulo tem nome familiar. Capacidade usada numa tela continua sendo do modulo dono da regra.
5. Abrir a tela pedida e a referencia no ambiente local e rastrear cada controle da tela, inclusive fora do trecho pedido, com `medir-tela`: eventos, modais, acoes, servicos, contratos, dados, regras de disponibilidade e consumidores em outras telas e aparelhos.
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
- Faltou explicacao: investigar antes de perguntar. Continuou desconhecida: considerar I1 do banco dentro do limite da entrevista. A resposta completa o documento dono (`documentacao`).
- Deducao do codigo nao vira intencao atribuida ao responsavel.

### Decisao anterior vem primeiro

Antes de perguntar sobre pagina, capacidade ou conexao nova, buscar ideias, decisoes e vinculos futuros ja registrados sobre as entidades envolvidas (fila, sumarios, documento dono, regras e contratos), pelos identificadores e pelos termos do pedido.

Achou: apresentar primeiro, com a fonte: “Você havia explicado X para Y. Está registrado em Z como previsto/aprovado/construído.” Só perguntar pela diferença se ainda indefinida. Usar as palavras comprovadas. Sugestao da IA nao vira pedido nem aprovacao do responsavel.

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

### Entrevista no chat

**Um pacote por pedido de criação ou alteração de tela ou função.** Preparar após a leitura e o [mapa de ações](../../medir-tela/references/detalhes.md#mapa-de-acoes). Apresentar no próprio chat antes de criar código, layout, prévia executável ou banco. Não criar questionário dentro do produto. Reunir o que já foi decidido e montar alternativas específicas para esse contexto. Não devolver uma lista genérica de campos ao responsável.

1. Abrir com a tarefa em uma frase, achados, referência e limitações. Classificar cada alternativa como reaproveitar, adaptar, criar ou deixar de fora. Preferir a solução mais simples que resolve o pedido. Distinguir ligação real verificada de integração que ainda teria de ser construída. Nenhuma hipótese vira botão.
2. Se a finalidade ainda não estiver clara, perguntar primeiro qual tarefa a pessoa precisa resolver. Se estiver clara, incluí-la na confirmação. Para cada mudança, escolher entre possibilidades que mudem algo de verdade. Mostrar verbos usados na operação e o que a pessoa verá depois do clique. Se um único fluxo é viável, oferecer esse fluxo, ajuste livre e cancelamento. Nunca pedir que a pessoa escolha código, API, tabela ou tecnologia.
3. Compartilhar uma contagem de **1 a 5 perguntas no total**, não cinco por componente ou especialidade. Pode enviar as independentes juntas. Só apresentar escolha dependente quando souber a anterior. Uma decisão por item, sem perguntas compostas, rodadas extras ou reinício na retomada. Reusar a ficha e contar cada pergunta enviada, inclusive sem resposta. Um pedido com várias novidades cobre todas no pacote. Pedidos novos distintos recebem pacotes próprios. Nenhum desmembramento artificial para furar o teto.
4. Reservar uma pergunta para confirmar o resumo atualizado. As demais resolvem lacunas prioritárias, como resultado, entrada, informação exibida, fluxo, perfis, condição de uso, acionamento, destino e falha. Tipo, molde, carga inicial, ações offline, conflitos, alcance entre cópias e corte disputam as mesmas vagas. Reaproveitar o que já está decidido. Mostrar padrões visuais de baixo risco no resumo. Sem referência, dizer isso. Só recomendar com fundamento. Sem extras pertinentes, declarar os cortes sem perguntar.
5. Resumir a opção resultante, comandos mantidos e novos, quem usa, quando, origem, destino real ou a criar, resultado observável, falha, cancelamento, exclusões e teste. Incluir as decisões técnicas exigidas pelo projeto em linguagem breve. Mesmo totalmente especificada, a criação ou alteração recebe a confirmação no chat. Só uma resposta explícita ao resumo vigente libera a construção daquele escopo. A opção marcada por padrão, silêncio, resposta parcial, “Ajustar” e mudança de assunto não aprovam. “Cancelar” encerra sem executar.
6. Se faltar espaço para resolver dúvida essencial, retirar apenas o trecho independente que possa ficar de fora e indicar a pendência no resumo. Se a dúvida impedir todo o pedido, mostrar o bloqueio e aguardar os detalhes. Nunca escolher por conta própria regras financeiras, estoque, exclusão, permissões, persistência ou efeito externo. Ajuste após a quinta pergunta permite apresentar o resumo revisto como informação e aguardar aprovação espontânea, sem sexta pergunta. Isso não dispensa o aceite da entrega nem as autorizações de operações protegidas.
7. Anotar na ficha a contagem, decisões, revisão, escopo e evidência da aprovação conforme `fila-de-pedidos`. Ao retomar, recuperar a contagem antes de perguntar. Fiscalizar a ordem e a correspondência do resumo com o mapa antes de editar. O [controle da entrevista](../../verificar/references/detalhes.md#controle-da-entrevista) auxilia a conferência.

**Exemplo fictício de tela e modal.** “Pedido 12 — enviar pedidos à produção. A lista já tem ‘Detalhes’ que abre a conferência. ‘Ver pedido’ abre a mesma conferência. Proponho aproveitar ‘Detalhes’ e manter os dois acessos existentes até decidir sobre a retirada. O serviço de produção já recebe pedidos confirmados. A lista ainda não chama esse serviço.”

| Nº | Pergunta na caixa do chat | Opções ilustrativas, além da resposta livre |
|---|---|---|
| 1/5 | Que pedidos devem aparecer? | Prontos para envio / Todos com situação visível |
| 2/5 | Como prefere conferir os itens? | Usar o modal de Detalhes / Abrir uma página com histórico |
| 3/5 | Quando a produção deve receber o pedido? | Só ao tocar em Enviar à produção / Automaticamente ao confirmar, sem botão adicional |
| 4/5 | Se a produção recusar, o que deve ficar visível? | Motivo no modal aberto / Pendência na lista com motivo |
| 5/5 | Posso construir assim? | Construir assim / Ajustar / Cancelar |

Na quinta, após as primeiras opções, mostrar antes da pergunta o resumo real. “Vou listar os pedidos prontos da primeira página. O atendente abre Detalhes e vê os itens. Enviar à produção chama o serviço de produção uma vez e atualiza a situação após a confirmação. Se recusar, o modal mostra o motivo. Fechar não envia. Não criarei outro Ver pedido nem apagarei os existentes. Registro no documento de pedidos e testo envio, recusa, duplo clique e reabertura.” Se a terceira resposta for automática, o resumo elimina o botão de envio e especifica o gatilho. Se a opção 2 mudar o contexto, adaptar a pergunta seguinte.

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

- `SEM_TAREFA_COMPROVADA` fica fora da construção. Não oferecer exportação, indicadores, filtros, CRUD completo ou atalhos por costume. Relatar achados existentes. Só levar uma alternativa ao corte quando houver necessidade identificada e ainda não autorizada.
- Cancelar, voltar, fechar, tentar de novo e acessibilidade podem ser necessarios ao fluxo sem pedido individual; isso nao serve para acrescentar capacidade de negocio.
- Revisao nos dois sentidos: todo requisito aprovado tem solucao; todo elemento proposto tem razao. Botao tecnicamente ligado pode continuar sem utilidade.
- Nao esconder acao essencial em menu para parecer enxuto. Priorizar a tarefa principal pelo contexto, sem numero fixo de botoes.
- Elemento existente que parece inutil: investigar e propor a remocao; nunca apagar fora do alcance autorizado.

### Utilidade e equivalencia das acoes

Aplicar antes de desenhar e novamente na tela entregue, inclusive quando só muda um botão. Usar a linha da ação na especificação e o mapa existentes.

1. **Partir da tarefa.** Identificar quem precisa fazer o quê, em qual estado, sobre qual registro ou seleção e qual resultado deve aparecer. Percorrer o caminho atual. Se a função existe e está difícil de achar, propor melhorar o rótulo ou o acesso no alcance autorizado. Não acrescentar outro comando por conveniência.
2. **Inventariar a tela inteira.** Verificar cabeçalho, rodapé, barras fixas, menus abertos, linhas, atalhos, ícones, abas e modais por perfil, estado e largura. Rastrear cada controle até o destino, função, contrato e efeito observado. Comparar também as propostas entre si antes de implementar. Nome, ícone, posição, código e URL sozinhos não determinam equivalência.
3. **Comparar referências.** Começar pela própria tela e pela tarefa equivalente já aprovada no sistema. Para fluxo novo, escolha de comportamento, lacuna ou referência solicitada, [pesquisar na web](../../analisar/references/detalhes.md#pesquisa-e-entrevista) e examinar a tela, demonstração ou documentação acessível de outro sistema com a mesma tarefa, conforme `interface`. Anotar fonte, fluxo observado, passos, erro evitado ou tempo poupado quando medido, o que aproveitar, o que descartar e por quê. Captura de tela só comprova o visível. Referência indisponível fica explícita. Nunca importar botões ou regras de outro produto por padrão.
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
| "Corrigir o salvar" | Rastrear a cadeia, confirmar finalidade, resultado e o que preservar em uma pergunta se estiver claro. Aguardar o ok antes de restaurar |
| Criar tela nova ou adicionar um botão a um modal | Inventário, possibilidades, entrevista com resumo, ok, registro e só então construção |
| Pedido completamente definido | Mostrar o fluxo e as ligações numa só pergunta de confirmação |
| Mesmo pedido retomado com quatro perguntas | Só resta o resumo. Sem ok vigente, nenhuma implementação |
| "Adicionar exportar porque cabe no cabecalho" | Nao incluir; no maximo item da pergunta de corte, sem tirar requisito legitimo |
| "Reaplicar o padrao" | Preservar peculiaridade aprovada e perguntar antes de muda-la (`medir-tela`) |
| Segunda IA recebe o mesmo pedido | Le a "Especificacao aprovada" e nao pergunta de novo |

## 9. Conexoes entre telas e modulos

- Perguntar pelo nome a ligacao com outra tela ou modulo somente quando houver efeito que o pedido nao autorizou (grupo F do banco). Detalhe tecnico indispensavel dentro do pedido nao pede nova autorizacao.
- Separar evidencia de hipotese ao descrever a ligacao.
- Toda ligacao aprovada aparece na coluna "Efeito em outro modulo" da tabela. O registro nos dois lados, com estados e rastro, e de `documentacao`.
