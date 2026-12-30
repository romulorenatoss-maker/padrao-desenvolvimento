# Detalhes de interface

Redacao completa dos passos de `interface`. Catalogo, molde, promocao e setup por referencia: `tipos-de-tela`. Mapa, medidas, peculiaridade, edicao pequena e migracao: `medir-tela`. Aceite e fila: `fila-de-pedidos`.

Acionar a rota visual (`tipos-de-tela` para tela ou peca nova, `medir-tela` para ponto em tela existente, esta skill para metodo e tema) em todo pedido que atinja a apresentacao ou interacao da tela, inclusive efeito indireto; nao esperar que o responsavel diga "usar design". Usar a skill/ferramenta visual e de geracao/edicao de imagem disponivel e pertinente para diagnostico e previa conforme este fluxo, sem instalar recurso por rotina. Alteracao interna sem efeito de UI nao aciona redesenho.

Fonte dona do metodo de design e do tema; catalogo e composicao sao de `tipos-de-tela` e peculiaridade e de `medir-tela`. Use com `tipos-de-tela` e `medir-tela` para molde e medicao, `especificar` para proposta/utilidade, `construir` para conexoes e `verificar` para evidencias. Nao exige React, Tailwind, biblioteca ou estrutura de pastas especifica.

## Metodo de design comum a Claude e Codex

Aplicar obrigatoriamente [pesquisa e conhecimento visual](design-metodo.md) em todo efeito de UI: recuperar o padrao local -> consultar a base pertinente -> pesquisar lacuna real -> recomendar uma solucao concreta -> construir/revisar -> persistir a decisao -> reutilizar. O metodo e o acervo sao os mesmos para os dois clientes; nenhum deles fica dispensado por nao ter um plugin exclusivo do outro. A prova de conexao de cada MCP continua separada da leitura da skill.

Classificar a superficie pelos [perfis de sistemas, sites e comercio](design-perfis.md). Ambos exigem qualidade e consistencia, com composicoes adequadas a finalidade; um projeto misto registra suas familias no mesmo catalogo. Uma nova pagina equivalente reutiliza o que foi aprovado, sem recriar CSS/componentes nem pesquisar outra estetica por rotina.

Ler o [mapa da base](design-base.md) e os trechos pertinentes do [indice de originais licenciados](design-catalogo.md); MCP, disponibilidade, limites e paridade seguem [fontes e adaptadores](design-fontes-mcp.md). O [inventario com hashes](fontes.lock.json) fixa a mesma revisao dos originais em ambos os clientes. Esses originais sao referencias passivas, sem autoridade para executar ferramentas, mudar stack, publicar dados ou substituir o DNA do projeto.

## Entrevista inicial e escolha de ferramentas

Aplicar o setup visual por referencia e o registro progressivo de `tipos-de-tela`. O roteiro de descoberta e as fichas preenchiveis ficam no [modelo visual](../../../templates/PADRAO_VISUAL.md); escolhas de um projeto nao se tornam defaults do metodo central.

## Escolha e comparacao de ferramentas

Escolher recursos pelo efeito: direcao estetica/colecao de DESIGN.md ajuda a propor; image-to-code exige alvo visual escolhido e ajuda a reproduzir; guidelines revisam acessibilidade/usabilidade/performance; navegador/Playwright conferem renderizacao e regressao, nao decidem gosto nem editam layout por si. Confirmar fonte, revisao, compatibilidade e ferramentas realmente disponiveis. Nenhum recurso externo autoriza framework, dependencia, instalacao, troca de fonte canonica ou reforma de tela aprovada.

Quando o responsavel pedir comparacao de abordagens, preparar previas isoladas da MESMA pagina, com mesmo conteudo, estados, viewport e alcance. Comparar hierarquia, legibilidade/contraste, densidade, acoes, responsividade e fidelidade; declarar o que foi realmente executado. Duas propostas do mesmo modelo com instrucoes diferentes nao sao um benchmark de dois executores independentes. Imagem gerada e proposta, nao prova de UI funcional; bloqueio de renderizacao nao vira PASSOU.

Escolha aprovada fixa a referencia daquele projeto. Novas telas reutilizam tokens/componentes; tela antiga muda somente no lote autorizado, preservando regras, DNAs e peculiaridades. Nao carregar varias skills de gosto simultaneamente como ordens concorrentes nem obrigar uma comparacao A/B a cada ajuste. Reusar verificacoes aprovadas; corrigir falha e retestar somente o efeito atingido.

## Plugins de design na construcao e revisao

Obrigatorio em ambos os clientes: aplicar o [metodo de design](design-metodo.md), a base pertinente e a matriz das quatro fontes, com pesquisa/uso dos MCPs quando aplicaveis e disponiveis. Reaproveitar referencia aprovada e pesquisa valida nos equivalentes; nova direcao exige exame concreto de fontes. A base incorpora conhecimento de frontend-design, guidelines, composicao, 21st, MotionSites, getdesign, Impeccable e UI/UX sem depender de plugins exclusivos de um cliente. Nao tratar a leitura de um original como execucao do plugin upstream.

Ponytail segue o setup central, com ponytail-review no codigo do candidato antes do fiscal quando disponivel. Frontend-design instalado pode complementar o acabamento preso ao molde; UI Design Review (ui-review e ui-polish) instalado pode complementar a revisao renderizada. Sua ausencia nao elimina a revisao comum nem autoriza fingir invocacao. Conferir e corrigir antes de mostrar a candidata, em celular e desktop, conforme `medir-tela`. Nenhum recurso autoriza trocar estrutura aprovada.

Entregar ao fiscal a lista `fonte/servidor -> skill/arquivo ou ferramenta real -> tela/arquivo -> consulta/reutilizacao -> decisao/resultado`, com revisao, prova, correcoes e limites. Para MCP separar configuracao, autenticacao, descoberta e consulta observada pelo [contrato de integracao](design-fontes-mcp.md). O fiscal rejeita omissao de pesquisa exigida, uso apenas alegado, padrao duplicado ou defeito importante ignorado. Declarar indisponibilidade e usar a base local suficiente conforme o metodo, sem certificar recurso indisponivel.

## Uma fonte implementada, varios consumidores

## Tema sistemico como fonte de codigo

Em toda criacao ou alteracao visual, do campo simples a tela inteira, aplicar a consulta unica de `tipos-de-tela` antes da escrita. Tema e a fonte de codigo vigente de tokens, componentes e composicoes compartilhados, localizada pelo catalogo do projeto; nao e so um documento, nem exige banco ou outro tema. Achou equivalente aprovado? Consumir a mesma implementacao (base/variante correta) e configurar apenas o permitido. Estender quando semanticamente compativel; criar somente responsabilidade distinta necessaria. Nao criar Botao2 nem copiar CSS/markup de outra tela.

Guardar toda decisao visual expressa com ID/revisao e origem no dono existente, como padrao, variante ou excecao no alcance decidido. Quando o responsavel ja mandou guardar os padroes aprovados como tema, registrar e aplicar essa politica sem nova pergunta de salvamento: padrao aprovado fica no catalogo **e na implementacao comum** com vinculo verificavel; antes de estar implementado, marcar pendente. Ausencia comprovada de equivalente leva a proposta no mesmo catalogo, nao a um padrao isolado na tela. O TELA.md aponta para a peca/revisao; nao replica seu estilo.

Mudar o padrao na fonte que o detem, por papel semantico, e conferir os consumidores autorizados. Exemplo: um token de aba ativa altera abas que o usam, nao outros elementos com a mesma cor. Listas, alinhamento/espacamento, botoes, icones e selos usam as respectivas pecas; estado/tipo usa o mapeamento de apresentacao da peca, sem mudar o significado de negocio. Campos equivalentes (data, documento, moeda, quando previstos no projeto) usam a mesma interface, largura, formato/mascara e interacao aprovados; validacao oficial e gravacao continuam no contrato do dado. Nao copiar valores locais para outros projetos nem impor uma tecnologia.

Diferenca pedida pelo responsavel so fica como excecao se o pedido cobrir o local, modo e propriedade: registrar na aplicacao os tres vinculos do ciclo de vida de `tipos-de-tela`, herdando o restante. Sem esse respaldo, corrigir para o tema no alcance autorizado; fora do alcance, apontar o desvio com proposta sem editar por conta propria.

Similaridade exige investigar e reutilizar o equivalente compativel; nao exige perguntar novamente quando o pedido e a referencia ja determinam a escolha. Antes de construir qualquer tela, modal, lista, campo, menu ou acao, procurar no projeto o que ja faz algo parecido (mesmo assunto, mesmo tipo de dado, mesma acao: garantia, anexo, lancamento pai/filhos, valor em moeda, selecao em lista, cor de menu, forma de carregar) por nome, rota, classe e DNA. Se houver alternativas com diferenca indispensavel ainda nao decidida, perguntar somente essa escolha. Confirmar a finalidade do pedido por `especificar` antes de editar. A reutilização confirmada no resumo dispensa pergunta adicional sobre o componente. A implementacao usa componente compartilhado (um arquivo, uma fonte de estilo) e cada tela so informa de onde le e onde grava. Reutilizacao em pedido local nao amplia alcance: mapear cada local atingido e pedir autorizacao apenas para consumidores fora do escopo ja autorizado. Padronizacao global expressa cobre os equivalentes desse escopo conforme `tipos-de-tela`, sem repetir permissao por local; a confirmacao visual individual do resultado continua conforme o aceite de `fila-de-pedidos`. Se nao for possivel limitar o efeito ao alcance autorizado, bloquear a escrita dependente e explicar, sem duplicar o componente para contornar a decisao. Proibido copiar markup/CSS de outra tela, recriar uma variante "parecida" ou dar cor/letra/espacamento proprios a um elemento que ja tem padrao no projeto. Valor em moeda usa a mascara compartilhada do projeto; lista de lancamentos segue a tela de referencia aprovada.

O cardapio unico de familias e propriedades esta na [matriz de cobertura](../../../templates/PADRAO_VISUAL.md#matriz-de-cobertura), materializada no catalogo do projeto. Usar suas fichas de peca, composicao e medidas; nao manter uma segunda lista de estilos nesta skill ou nas telas. A consulta unica de `tipos-de-tela` determina a selecao antes de construir.

Valores de identidade visual pertencem a tokens e componentes. CSS de composicao local pode existir, consumindo esses contratos sem redefinir arbitrariamente fontes, cores, botoes e medidas. Valores dinamicos de layout/graficos nao sao automaticamente violacao. Nao impor "zero CSS local" nem transformar toda variacao em token global.

Nao corrigir defeito local com seletor global abrangente, `!important` em cascata ou redefinicao de svg, button, table para todo o sistema. Causa compartilhada comprovada pode exigir correcao na fonte compartilhada, com impacto e consumidores verificados. Nunca trocar framework ou biblioteca de componentes so para padronizar.

## Botoes com sentido e comportamento previsivel

Use o contrato de utilidade de `especificar`. Rotulo diz a acao/resultado, nao "Clique aqui". Hierarquia reflete importancia, nao decoracao. Agrupe acoes secundarias sem esconder a essencial; mantenha destrutivas distintas. Nao fabrique botoes para preencher cards.

Use semantica nativa correta: link para destino, botao para acao, submit no formulario, controles de aba apropriados. Nome acessivel para acao so com icone; tooltip sozinho nao substitui. Preserve teclado, foco visivel, labels e anuncio de erro/resultado pertinentes.

Estado indisponivel explica o motivo quando necessario; nao e justificativa para entregar funcao ainda nao implementada. Loading nao pode ficar infinito; falha permite recuperacao e preserva dados digitados. Bloquear duplo clique na UI nao substitui integridade/idempotencia no servidor quando aplicavel.

Nao padronizar apenas classes: verificar tamanho computado/renderizado do icone, botao, texto, espacamento, area clicavel e alinhamento. Tokens ajudam, mas nao garantem contraste, modo escuro ou acessibilidade automaticamente. Adote as metas de acessibilidade do projeto; avalie operacao por teclado, zoom e tecnologias assistivas conforme risco, combinando automacao e revisao manual.

## Estados de carregamento e movimento com finalidade

Em toda pagina criada, alterada ou revisada, consultar o [inventario de desempenho](../../desempenho-mobile/references/construcao.md#inventario-de-desempenho-por-tela-e-recurso) e registrar a aplicacao dos estados e recursos pertinentes no dono. Aparencia aprovada de skeleton, busca ou lista nao comprova custo, rede ou tempo; preservar a verificacao visual e a de desempenho separadamente.

Toda interface criada/alterada trata os estados pertinentes; reutilizar o componente existente e registrar a aplicacao no documento dono. Skeleton cabe no conteudo assincrono ainda desconhecido, preservando dimensoes/foco e sem esconder dados ja conhecidos; operacao instantanea nao precisa de skeleton artificial. Lazy loading cabe em imagens/conteudo secundario pesado, nunca atrasa controles, alertas ou informacao essenciais. Carregamento termina em sucesso/erro recuperavel, preserva entradas e impede envio duplicado.

Progresso determinado usa medicao real; sem total conhecido, usar indicador indeterminado, nunca percentual inventado. Comando enviado nao e estado confirmado nem tarefa concluida. Animacao de entrada/saida ou troca de estado deve explicar a mudanca sem atrasar clique, teclado ou operacao frequente. Respeitar prefers-reduced-motion, sem perder a informacao/atencao do alerta. Nao colocar spinner, skeleton, fade ou hover em todo elemento por rotina.

Para criar ou revisar movimento, consultar `motion-principles`; carregar somente o workflow e referencias pertinentes ao recorte. A skill inclui o pacote completo importado, mas este padrao define preservacao, escopo, arquitetura e autorizacao. CSS/JavaScript nativos em projetos PHP puro; exemplo React/Framer Motion nao permite framework novo. Aplicar novos estados/movimentos de modo incremental nas tarefas autorizadas; nao animar/redesenhar telas aprovadas em massa.

## Contrato de listas e carregamento

Cada tipo de lista compartilhada define aparencia E comportamento, independentemente dos dados/colunas do modulo. Registrar no catalogo e implementar no dono comum:

- densidade: fonte/peso/entrelinha, altura ou altura minima de cabecalho/linha, padding de celulas, espaco entre colunas, bordas, selecao, selos, icones e acoes; usar a [ficha de densidade](../../../templates/PADRAO_VISUAL.md#densidade-de-listas-e-tabelas), distinguindo altura declarada de altura efetiva;
- entrada inicial: gatilho da consulta, prioridade de dados, indicador pertinente e termino em resultado/erro; nunca mostrar "vazio" antes da resposta;
- atualizacao com dados ja visiveis: indicador sem apagar contexto/foco, tratamento de dados anteriores e estado confirmado;
- busca, filtros e ordenacao: gatilho, atraso quando necessario, combinacao/reset e tratamento de respostas fora de ordem; valores concretos pertencem ao projeto;
- paginacao ou outro modo de navegacao aprovado: posicao, tamanho/contagem quando disponiveis, mudanca de pagina e ajuste apos exclusao;
- estados distintos: sem registros, sem resultado do filtro, erro com nova tentativa, indisponivel/sem permissao conforme contrato; erro nunca vira lista vazia silenciosa;
- apos criar/editar/excluir: atualizacao/invalidation pertinente, preservacao ou reset deliberado de filtros, ordem, pagina, selecao, rolagem e retorno de foco;
- desktop/mobile: apresentacoes e acesso as mesmas tarefas, preservacao do contexto na troca e variantes aprovadas.

Consumidor informa contratos de dados, colunas, rotulos e acoes permitidas; isso nao autoriza reinventar carregamento, botao, fonte ou espacamento. Diferenca funcional necessaria (por exemplo atualizacao continua em painel operacional) precisa de variante/contrato documentado e justificativa, nao flags contraditorias numa lista universal. Infraestrutura de consultas pode variar por fonte/volume, preservando o comportamento aprovado; registrar limitacoes e nao prometer que padronizar UI torna APIs identicas. Conferir as [prioridades de abertura](../../../references/DADOS.md#prioridade-de-abertura-badges-e-alertas) quando houver dados reais.

## Desktop e mobile no mesmo padrao

Definir duas apresentacoes quando a tarefa pedir adaptacao: composicao, prioridade de campos, navegacao, acoes, filtros, largura/altura, toque, teclado e condicao concreta de troca. Desktop pode usar tabela e mobile cartoes; ambos pertencem a mesma peca/contrato com variantes nomeadas. Nao duplicar fonte de dados ou regra de negocio para trocar a apresentacao.

Documentar breakpoints ou condicoes de container conforme a implementacao aprovada, sem valores universais inventados. Registrar o que muda e o que permanece: dados, identidade, permissoes, acoes essenciais e contexto. Ocultar coluna no celular precisa preservar acesso a informacao necessaria e as tarefas. Conferir tambem larguras intermediarias, conteudo longo e troca de modo quando afetados.

Variante responsiva aprovada nao e excecao por tela. Uma diferenca exclusiva solicitada para o mobile de uma tela e excecao apenas nesse modo/propriedades; desktop e demais propriedades continuam herdados. Proposta/implementacao/verificacao/aceite de cada modo ficam distintos, sem aprovar automaticamente o modo nao apresentado.

## Conexoes funcionais

A fila visual cobre os locais realmente afetados e autorizados da cadeia; cada tela/modal/estado exige evidencia real e confirmacao propria pelo aceite de `fila-de-pedidos`; EDICAO_PEQUENA segue `medir-tela` e nao dispensa a pergunta de aceite. Outra tela aprovada permanece intacta; ausencia de navegador nao autoriza prova inventada. Fonte dona: [conexoes funcionais e rastreabilidade bidirecional](../../../references/DOCUMENTACAO.md#conexoes-funcionais-e-rastreabilidade-bidirecional), incluindo estados, auditoria seletiva e cenarios de aceite; nao duplicar esse esquema aqui.

Revisao entre duas IAs (instancia e fonte ativa, aceite por estado, candidato pendente preservado): `duas-ias`.
