# Perfis visuais para sistemas, sites e comercio

Usar com o [metodo](design-metodo.md) e o catalogo aprovado do projeto. Estas receitas orientam a escolha; nao fixam cores, fontes, dimensoes ou tecnologia para todos os produtos. A identidade e os valores reais pertencem aos tokens/fichas do consumidor.

## Separar finalidade e preservar identidade

| Dimensao | SISTEMA: executar e consultar | SITE: apresentar e orientar | COMERCIO: escolher e comprar |
|---|---|---|---|
| Prioridade | Rapidez, legibilidade, precisao e contexto da operacao. | Mensagem clara, identidade reconhecivel e proximo passo evidente. | Produto compreensivel, comparacao, confianca e compra sem atrito. |
| Composicoes | Lista, formulario, detalhe, painel, operacao e configuracao. | Inicio, institucional, servico, conteudo, contato e campanha. | Categoria, busca, produto, carrinho, checkout e acompanhamento. |
| Densidade | Informacao compacta quando aprovada, com agrupamento, respiro entre regioes e alvos utilizaveis. | Ritmo entre secoes, areas de destaque e leitura, sem inflar conteudo nem esconder informacao. | Imagens e atributos suficientes para decidir; preco, condicoes e acao proximos. |
| Tipografia | Escala estavel, numeros alinhados quando pertinente, rotulos e estados claros. | Hierarquia editorial; titulos expressivos se compativeis com marca e conteudo. | Nome, variacao, preco e disponibilidade com prioridades consistentes. |
| Navegacao | Shell, menus, contexto, abas, filtros e retorno previsiveis. | Navegacao curta ou estrutura editorial coerente; CTA adequado ao objetivo. | Categorias, filtros, ordenacao, carrinho e retorno que preservam selecoes. |
| Movimento | Feedback curto de acao/estado; nenhuma coreografia bloqueando tarefa repetida. | Movimento orientado a mensagem; efeitos decorativos sao opcionais e condicionados ao desempenho. | Ajuda a compreender produto ou transicao; compra continua rapida e acessivel. |
| Prova de qualidade | Tarefa real com pouco/muito conteudo, teclado, erros e recuperacao. | Mensagem e acao entendidas, leitura em celular, imagem correta e fluxo de contato/acao. | Descoberta -> escolha -> carrinho -> conclusao, estados e regras visiveis. |

Site e sistema da mesma marca podem compartilhar tokens de identidade, icones e componentes semanticamente equivalentes, com familias de composicao e variantes distintas. Uma tabela operacional nao herda automaticamente o H1, a densidade ou as animacoes do site. Um site nao recebe menu de ERP apenas porque existe no mesmo repositorio. Registrar selecao padrao por superficie/contexto no MESMO catalogo; nao duplicar o dono de um valor comum.

## Receita de sistema

1. Recuperar tela matriz da mesma tarefa e seus contratos: shell, contexto, titulo, abas, acoes, busca/filtros, conteudo e rodape quando existentes. Trocar dados/campos/acoes configuraveis sem redesenhar essas regioes.
2. Dar prioridade visual a informacao que orienta a proxima acao. Usar cor para significado, status e foco, sem depender somente dela. Compactacao preserva leitura e alvo de interacao; icone pequeno pode ter alvo maior.
3. Em formularios, agrupar por tarefa, definir ordem de foco, labels persistentes, ajuda util, validacao e preservacao dos dados. Em listas, preservar alinhamento, formato de moeda/data, estados, acoes da linha e retorno apos mutacao.
4. Em mobile, reorganizar as prioridades pelo contexto real: cards/linhas, detalhes progressivos ou rolagem controlada quando justificados. Nao encolher a tela inteira, esconder tarefa essencial ou presumir que um grid desktop ja resolve o celular.
5. Revisar estados e impacto compartilhado. Aparencia sofisticada vem de hierarquia, alinhamento, tipografia e consistencia; decoracao nao corrige uma operacao confusa.

Pesquisar na base: UI/UX Pro Max (`app-interface`, `ux-guidelines`, `charts`, stack existente), Impeccable (`mode-operate`, `layout`, `component-review`, `polish`), 21st (`ui-build`, `ui-review`), guidelines e exemplos adequados de getdesign. Analise de site de uma marca nao comprova como funciona seu aplicativo: conferir o tipo de superficie descrito antes de usar como exemplo de sistema.

## Receita de site

1. Definir mensagem principal, publico, evidencia real e acao desejada. Reusar familia aprovada para servico, produto, conteudo ou campanha. Propor outra apenas quando a finalidade/conteudo exigir.
2. Construir hierarquia editorial com tipografia, composicao e imagens adequadas a marca. Alternar ritmo conforme conteudo; nao repetir a mesma grade de cards em todas as secoes nem aplicar gradiente, vidro ou hero gigante por automatismo.
3. Escolher referencias por aspectos concretos: entrada, leitura, apresentacao de produto, prova real, navegação ou transicao. Recomendar uma direcao coesa em vez de misturar estilos contraditorios de varias fontes.
4. Tratar imagens, recortes, proporcoes e legendas como parte do sistema. Usar assets aprovados ou direitos de uso comprovados. Fonte/logotipo de uma marca de referencia nao vem licenciado com uma analise DESIGN.md.
5. Se movimento ajudar a mensagem, especificar gatilho, finalidade, custo, fallback mobile/estatico e reducao de movimento. Conteudo e CTA permanecem acessiveis antes e sem a animacao. Conferir a pagina real em desktop e celular.

Pesquisar na base: getdesign, MotionSites (`craft`, `review` e tecnica pertinente), Anthropic frontend design, Impeccable (`mode-persuade` ou `mode-read`, `typeset`, `polish`), 21st e UI/UX Pro Max (`landing`, `typography`, `colors`). Efeito cinematico e uma opcao justificada, nunca definicao universal de bonito.

## Receita de comercio e experiencias 3D

Recuperar contrato de catalogo/produto/carrinho e regras reais de preco, variacao, disponibilidade, entrega e pedido. A interface usa dados e contratos existentes, sem inventar condicoes comerciais. Design do checkout privilegia clareza e recuperacao de erro; nao herda toda a decoracao da pagina institucional.

Visualizacao 3D, video ou rotacao de embalagem so entra quando pedida ou escolhida para a tarefa. Usar assets suficientes, alternativa em imagem/lista e carregamento progressivo; manter carrinho, selecao e acao utilizaveis sem esperar o efeito. Aplicar `motion-principles` e `desempenho-mobile` nos seus donos, com medicao e estado de verificacao explicitos. O exemplo nao autoriza instalar Three.js, GSAP ou outra biblioteca fora da stack/alcance.

## Guardar o que deu certo

Depois da escolha e do aceite pertinentes, ligar a receita realizada a composicao e pecas do catalogo local: perfil, finalidade, configuracao permitida, default, variantes, tokens/componentes, estados e origem da decisao. Proxima pagina equivalente deve partir dessa implementacao. Mudanca de assunto/conteudo nao e nova identidade; uma tarefa diferente pode justificar outra composicao dentro da mesma familia visual.
