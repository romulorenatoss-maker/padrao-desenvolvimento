# Modelo de padrao visual e de comportamento do projeto

Usar para completar catalogo/briefing equivalente, conforme [DOCUMENTACAO](../references/DOCUMENTACAO.md#padroes-locais-preenchiveis) e [interface](../skills/tipos-de-tela/references/detalhes.md#catalogo-local-e-promocao-de-uma-peca). Sem equivalente, destino: `docs/architecture/componentes/sistema.padrao_visual.md`. Resolver links no destino; perfil de outro projeto so mediante adocao expressa conforme a consulta abaixo, sem importar valores automaticamente nem salvar placeholders como fatos.

## Identidade e fontes

Registrar projeto, dono do briefing/identidade, implementacao comum, sumario e revisao conferida. Valor tem um dono: se paleta/tipografia ja vivem no briefing ou tokens, referencia-los aqui. Preservar IDs e pecas parciais existentes. Este modelo define o que decidir; nao e uma colecao de escolhas previamente aprovadas.

## Perfil e referencias de design

Aplicar o [metodo comum de design](../skills/interface/references/design-metodo.md) e os [perfis](../skills/interface/references/design-perfis.md). Registrar no mesmo catalogo a superficie/familia de SISTEMA, SITE ou COMERCIO e seu objetivo; projeto misto pode compartilhar identidade e componentes, com composicao, densidade e movimento distintos por finalidade. Nao criar catalogos concorrentes por cliente, ferramenta ou pagina.

| Campo | Registro no dono, sem copiar valores compartilhados |
|---|---|
| Superficie e familia | Perfil, publico, tarefa, dispositivos, composicoes abrangidas e selecao padrao por contexto. |
| Referencia local consultada | ID/revisao, composicao, peca, implementacao e excecao encontradas antes da criacao; motivo concreto se faltar equivalente. |
| Pesquisa externa | Fonte, URL/ID/arquivo, revisao/data disponivel, aspecto examinado, status CONSULTADO/REUTILIZADO/BASE_LOCAL/NAO_SE_APLICA/indisponibilidade e motivo. Avaliar as quatro fontes em pesquisa nova. |
| Decisao de design | O que adotar/adaptar/rejeitar, porque serve a tarefa, vinculo a tokens/pecas e fonte da escolha. Licenca/direitos do recurso efetivamente incorporado. |
| Persistencia autorizada | Alcance da politica expressa de guardar e reutilizar padroes aprovados; nao repetir pergunta de armazenamento quando ja autorizada. |
| Heranca e prova | Default/variantes, consumidores reais, fonte/revisao implementada, aprovacao da definicao e evidencia/aceite da candidata separados. |

Guardar configuracao/autenticacao/consulta do MCP por cliente no perfil de ferramentas ja existente; aqui fica o vinculo da pesquisa a decisao visual. Arquivo DESIGN.md ou .21st/design.json sugerido por ferramenta externa nao cria uma segunda fonte: usar o dono existente, ou projecao derivada justificada e nao editavel em paralelo. Nova pagina equivalente reutiliza a peca/composicao aprovada; atualizar a base externa nao muda automaticamente o DNA local.

## Entrada unica e indice de consulta

O sumario do projeto aponta para UM catalogo visual vigente, com caminho e ancora exatos. Esse e o ponto de entrada de qualquer decisao de aparencia/comportamento, inclusive borda, titulo, barra de titulo, coluna, campo ou botao. Aplicar a [consulta unica dos padroes](../skills/tipos-de-tela/references/detalhes.md#consulta-unica-dos-padroes-visuais): primeiro procurar tela/composicao aprovada compativel; depois resolver suas pecas. TELA.md registra a aplicacao, sem outro cardapio nem copia de valores.

Usar a matriz abaixo como indice: ligar grupo, papel/termos de busca e contexto aos IDs/revisoes e ancoras das fichas adotadas. A ficha informa selecao padrao, variantes e fonte implementada; seu nome sozinho nao decide a escolha. Acrescentar sinonimos locais quando facilitarem localizar a mesma peca, sem criar outro ID por rotulo. Distinguir barra de titulo, titulo textual e acao do cabecalho quando tiverem contratos diferentes.

Registrar na identidade o perfil adotado, origem/revisao e alcance, se houver biblioteca compartilhada entre projetos. A entrada local resolve o perfil vigente e suas adaptacoes aprovadas; um valor continua com um dono (token/fonte ou definicao local autorizada), sem copias editaveis concorrentes. Atualizar perfil ou pacote nao altera automaticamente a identidade de outros consumidores.

## Setup e decisoes vigentes

Aplicar o [setup por referencia](../skills/tipos-de-tela/references/detalhes.md#setup-visual-por-referencia): primeiro recuperar decisoes e exemplos aprovados; perguntar somente o que falta ao recorte, uma decisao por vez, com opcoes concretas, recomendacao e motivo. A ordem abaixo orienta a descoberta, nao e um questionario a copiar no documento do projeto nem exige decidir todas as familias antes de trabalhar.

| Descobrir quando pertinente | Por que decidir ou recuperar essa referencia |
|---|---|
| Tarefa, usuarios e dispositivos | Determinar quais dados, acoes e modos precisam caber e continuar acessiveis. |
| Tela matriz por tipo de tarefa | Reutilizar uma composicao aprovada de lista, formulario, detalhe ou operacao. |
| Menu, topo, titulo, abas e contexto | Fixar ordem, alinhamentos, ocupacao e distancias entre regioes antes de inserir conteudo. |
| Tipografia e densidade | Preservar hierarquia, legibilidade, quantidade de informacao e altura efetiva dos elementos. |
| Tema, cores, bordas e selos | Definir peso visual, papeis semanticos e estados sem inventar outra identidade por tela. |
| Acoes, busca, filtros e configuracao | Tornar localizacao, hierarquia, presenca e resposta ao clique previsiveis. |
| Abertura, fechamento e retorno | Preservar contexto, foco, selecao e entradas em menus, modais e paineis. |
| Espaco insuficiente, zoom e estados | Definir quebra, rolagem e prioridades sem reduzir arbitrariamente fontes/alvos ou ocultar tarefa essencial. |

Salvar cada definicao expressamente escolhida de imediato conforme [registro progressivo](../skills/tipos-de-tela/references/detalhes.md#registro-progressivo-das-decisoes-visuais). Usar a ficha da peca/matriz como dono, sem manter uma segunda tabela com os mesmos valores. Perguntas abertas e tarefas/aceites pendentes ficam na fila temporaria, por link. Campos minimos da decisao:

| Campo | Como preencher |
|---|---|
| Identidade e alcance | ID/revisao existente; propriedade/peca e padrao do projeto, variante ou tela/modo excepcional. |
| Regra escolhida | Condicao e resultado concretos; distinguir invariantes de configuracao permitida. |
| Motivo e autoria | Motivo conhecido e origem/data do pedido; justificativa sugerida pela IA identificada como tal. |
| Referencia | Tela/rota, trecho/componente e revisao aprovados, evidencia disponivel e modos realmente vistos. |
| Definicao e aplicacao | Estado da definicao e autorizacao de migracao separados de implementacao, verificacao, apresentacao e aceite. |

Uma regra escolhida pode estar APROVADA e NAO_IMPLEMENTADA. Uma captura aprovada pode ainda ter medidas A_DEFINIR. Uma medicao de codigo existente pode estar OBSERVADA sem ser o alvo aprovado. Registrar essas diferencas; nenhuma delas autoriza preencher lacunas por palpite ou certificar a tela futura.

## Matriz de cobertura

Preencher progressivamente IDs/revisoes e links para as fichas donas, estado da definicao e implementacao. Estados de definicao: A_DEFINIR, OBSERVADO, PROPOSTO, APROVADO ou NAO_APLICAVEL justificado. Estado da definicao nao substitui cobertura dos consumidores. A matriz aponta para as decisoes vigentes; nao guarda perguntas abertas nem fila de trabalho. GV-01 a GV-16 identificam grupos de descoberta, nao DNAs funcionais nem IDs novos para as pecas existentes.

| Grupo | Familia | Procurar tambem por | Contrato a documentar conforme usada |
|---|---|---|---|
| GV-01 | Estrutura da pagina | tela, shell, layout, container, largura util | Composicoes por tarefa, limites/colunas da area util, alturas/larguras fixas/minimas/maximas/fluidas, alinhamento, margens/padding/gap e distancias entre menu, conteudo e bordas. |
| GV-02 | Cabecalho da tela | topo, barra de titulo, empresa, engrenagem, ajuda | Ordem/posicao de titulo/subtitulo, abas, contexto/empresa, ajuda, configuracao e acoes; altura, ancoras, condicao de presenca/quebra e configuracao pendente com indicador, contagem, local e quem pode resolver. |
| GV-03 | Menu e navegacao | lateral, submenu, breadcrumb, retorno, atalhos | Largura, itens/estados, recuos, icones, expandido/recolhido, abertura/fechamento, navegacao/retorno e contexto; teclado e atalhos com escopo e conflitos com campos. |
| GV-04 | Abas | tab, guia, subaba, aba ativa | Area de centralizacao/alinhamento, ordem, dimensoes, espacamento, bordas/cores, selecao, foco/teclado, contexto, URL/retorno quando pertinentes e quebra do conjunto quando faltar espaco. |
| GV-05 | Tipografia | fonte, letra, titulo, subtitulo, label, descricao | Familia/arquivo e fallback, pesos reais, tamanhos, entrelinha, espaco entre letras e hierarquia de tela/secao, rotulos, dados e textos auxiliares. |
| GV-06 | Cores e acabamento | tema, fundo, superficie, borda, linha, raio, sombra | Papeis semanticos, valores/tokens, contraste e temas; borda por lado/espessura/estilo/cor, divisorias, cantos, sombras e camadas em cada estado. |
| GV-07 | Botoes e icones | principal, secundario, destrutivo, botao de icone | Tipo semantico, dimensoes, padding, texto/icone, alvo, alinhamento e estados; icone pequeno nao exige alvo clicavel pequeno; origem unica e um icone por significado com desenho/espessura/nome acessivel; cancelar x apagar com verbo, motivo e rastro pertinentes. |
| GV-08 | Campos e formularios | input, select, autocomplete, textarea, checkbox, radio, switch | Tipo de dado/controle, texto/lista/sugestoes/cadastro, moeda/data/mascara/anexo; alturas/larguras, colunas/ordem, labels, ajuda, obrigatoriedade, foco, validacao, leitura e preservacao das entradas. |
| GV-09 | Busca e filtros | pesquisa, barra de filtros, avancados, filtros ativos | Posicao, medidas, prioridades, combinacao, gatilho, aplicacao/limpeza, filtros ativos, reset/retorno e comportamento da barra e do painel aberto. |
| GV-10 | Listagens e tabelas | lista, tabela, cabecalho, linha, celula, densidade | Cabecalho/linhas, fonte/padding/bordas, colunas e conteudo longo, pai/filhos; ciclo da consulta inicial, atualizacao, filtros/ordem/pagina, concorrencia, erro/retry e retorno apos mutacao. |
| GV-11 | Colunas e dados | nome, descricao, codigo, valor, data, status, tipo | Papel semantico, largura/limites, alinhamento, quebra/truncamento e acesso ao completo/multiplos valores/ausencia; selos, links e anexos com semantica, cores, estados, visualizacao, acao e acesso; data/hora/fuso, numero, moeda, unidade/quantidade/percentual, sinal/cor de entrada/saida, zero, casas decimais e preco sem sinal. |
| GV-12 | Acoes da linha e controles da lista | acoes, menu da linha, expandir, ordenar, lote | Gatilho/icone, borda e alvo do botao distintos do painel aberto, ancora, itens/estados e fechamento; ordenacao inicial/direcao/preservacao, expansao/detalhe, selecao em lote, contagem, limpeza e barra de acoes. |
| GV-13 | Paginacao e rodape | pagina, quantidade, contagem, total, exportar, imprimir | Posicao, dimensoes e navegacao, quantidade por pagina, totais, acoes fixas; exportacao do filtrado/dados pertinentes e impressao de recibo/etiqueta com ordem de carregamento, tamanho e cortes. |
| GV-14 | Cards e modos de apresentacao | card, indicador, resumo, secao, acordeao, lista/grade | Composicao, densidade, agrupamentos e alternancia; graficos com paleta/legenda/escala/estados/leitura equivalente; etapas/linha do tempo com andamento/ordem/estados/eventos/rastro; mapas com pinos/agrupamento/cores/numeracao/legenda/selecao, somente quando usados. |
| GV-15 | Modais e sobreposicoes | modal, drawer, painel, dropdown, popover, tooltip | Dimensoes/limites, posicao/ancora/camadas, cabecalho/corpo/rodape, acoes, abertura/colisao, foco/retorno e fechamento; ajuda acessivel, confirmacao/pagamento/senha/confirmacao forte quando pertinentes, incluindo quando pedir, formato e falha. |
| GV-16 | Estados e mensagens | skeleton, loading, vazio, erro, alerta, toast, notificacao | Inicial/atualizacao/sem registros/sem resultados/falha/sucesso, aviso local/rapido; foco, selecionado, desabilitado, somente leitura e motivo; permissao/sem acesso e o que fica visivel, offline com indicacao/funcionalidades disponiveis/sync, notificacoes/contagem/leitura/destino; movimento com finalidade/duracao/reducao e preservacao da operacao. |

Em todos os grupos pertinentes, registrar desktop/mobile, condicao de troca, larguras intermediarias/zoom, toque/teclado, reflow/overflow/rolagem e preservacao das tarefas/contexto; tabela/cartoes podem ser variantes da mesma peca. Nao limitar a quantidade de pecas a esta matriz: incluir responsabilidades novas e extensoes especializadas no mesmo indice, sem perder contratos anteriores. Familia ausente na tela nao exige criar um controle nem implementar algo futuro.

## Tipos de tela

Catalogo de tipos de tela com molde aprovado; o metodo e de `tipos-de-tela` ([detalhe](../skills/tipos-de-tela/references/detalhes.md)). Tela nova copia os arquivos do molde e muda so os dados; tipo sem molde: construir, mostrar e perguntar se grava como padrao.

| Tipo | Tela de referencia | Arquivos do molde | O que muda | Estado |
|---|---|---|---|---|
| <lista, ficha, modal de cadastro, aba, relatorio, configuracao> | <tela aprovada e rota no ambiente local> | <view, script, estilo> | <so os dados: colunas, campos, acoes> | <APROVADO, CANDIDATO ou SEM_MOLDE> |

## Ficha de peca

Repetir no dono somente para a peca realmente necessaria. Reutilizar ID existente; criar ID estavel conforme convencao local, nao um por pixel.

| Campo | Conteudo |
|---|---|
| Identidade | ID, nome, finalidade e quando usar/nao usar. |
| Busca e enquadramento | Grupo(s) do indice, papel semantico, termos/sinonimos usados no projeto e contexto; localizar a mesma peca por nome funcional sem duplicar seu ID. |
| Definicao | Estado, origem/data e motivo conhecido da decisao, revisao aprovada e alcance; observado nao equivale a aprovado. |
| Contrato comum | Aparencia, medidas/tokens por referencia, composicao, conteudo permitido, semantica, acoes, estados e acessibilidade. |
| Desktop | Composicao, campos/acoes prioritarios e evidencia real da revisao. |
| Mobile | Composicao, acesso as tarefas e evidencia real da revisao; nao inferir do desktop. |
| Condicao de troca | Breakpoint/container/regra concretos da implementacao; larguras intermediarias pertinentes. |
| Implementacao | Fonte canonica do tema em codigo: arquivo e simbolo/token/componente/composicao de fato consumido, estilo e controle compartilhado. Registrar pendente se so a definicao foi aprovada. |
| Medidas e comportamento | Referenciar fichas abaixo com propriedades, condicoes e evidencia; separar regra aprovada do resultado efetivamente medido. |
| Configuracao permitida | Dados, colunas, textos e acoes que consumidores podem informar sem criar outro padrao. |
| Selecao padrao | Base/variante e revisao usadas automaticamente por contexto, condicoes de selecao e origem da escolha; sem dois defaults concorrentes. |
| Variantes | Nome, condicao, propriedades diferentes e decisao; sem duplicar regra comum. |
| Consumidores | Rotas/telas/modais e DNAs/fontes reais, diretamente ou por mapa existente. |
| Excecoes | Links para excecoes nominais, propriedades protegidas e limites. |
| Evidencias | Referencia/revisao, estado implementado/verificado/apresentado/aprovado por modo/local. |
| Migracao | Alcance autorizado e cobertura factual; fila aberta permanece no mecanismo temporario previsto. |

Aprovacao de um exemplo como padrao nao prova que todos os consumidores ja usam a implementacao ou foram vistos pelo responsavel.

Itens descobertos ainda nao adotados ficam OBSERVADO/PROPOSTO. Para sua inclusao como referencias reutilizaveis, apresentar o conjunto faltante e obter a decisao prevista no catalogo de `interface`; registrar a origem, o alcance aprovado e a selecao padrao. Autorizacao de inclusao ja expressa dispensa nova pergunta; ausencia de resposta nao promove o conjunto nem itens omitidos.

### Aplicacao em botoes, campos e colunas

Resolver a composicao aprovada antes de encaixar a peca. Mesmo nome nao basta; procurar papel, contexto e variante compativeis e completar o indice se o equivalente implementado nao estiver localizavel.

| Ao criar ou editar | Recuperar na ficha e na composicao | Configuracao da tela |
|---|---|---|
| Botao | Hierarquia/variante, dimensoes/padding, fonte, cores/borda/icone/alvo, estados e posicao da acao na barra. | Rotulo, acao e permissao previstos pelo contrato; nao CSS proprio para repetir o mesmo botao. |
| Campo | Tipo de controle/dado, altura/largura, label/ajuda, fonte/borda/cores, foco/erro/leitura e encaixe no formulario. | Nome, valor, opcoes e regra de negocio; outro assunto nao exige outro estilo de input/select. |
| Coluna | Papel de nome/descricao/numero/status/tipo/acoes, largura minima/flexivel, alinhamento, densidade, formato, texto longo/multiplos valores e estado vazio. | Campo de origem, rotulo e acoes autorizadas; renderizador/apresentacao compartilhados sem confundir significados de negocio. |
| Titulo ou barra de titulo | Nivel tipografico e composicao do cabecalho, altura, fundo/borda, espacos ate subtitulo/abas/conteudo e relacao com acoes/contexto. | Texto e presenca das acoes/contextos previstos; nao escolher nova fonte/altura por modulo. |
| Cor, borda ou espacamento | Propriedade da peca no estado/modo pertinente, token/fonte dona e relacao de espacamento da composicao. | Somente configuracao permitida ou delta autorizado; uma borda nova nao recebe cor/espessura arbitrarias. |

## Matriz de composicao

Preencher para cada tipo de tela realmente usado, dentro do catalogo existente, reaproveitando sua identidade e as pecas. Uma tela concreta pode ser a referencia da matriz; registrar a revisao aprovada, nao apenas uma URL mutavel. TELA.md referencia a matriz/pecas e documenta seus dados, acoes e peculiaridades, sem copiar valores comuns.

| Campo da matriz | Conteudo verificavel |
|---|---|
| Identidade e finalidade | ID/revisao, tipo de tarefa e tela/rota de referencia; escopo e modos aprovados. |
| Fonte reutilizavel | Shell/layout/partial/componente e estilos realmente usados, com arquivo/simbolo/revisao. |
| Regioes | Menu, topo/titulo, abas, contexto/empresa, configuracao/ajuda, barra de acoes/filtros, conteudo e rodape, somente quando existentes. |
| Ordem e ancoragem | Ordem das regioes e dos controles, container de referencia e alinhamento horizontal/vertical de cada uma. |
| Presenca | Quando regiao/acao existe ou fica indisponivel, por contexto/aba/permissao; ausencia nao cria controle vazio. |
| Espaco e distribuicao | Largura util/maxima, alturas, padding/gap/bordas e colunas que crescem, encolhem ou conservam medida. |
| Quebra e rolagem | Condicao concreta de troca; conjunto ou item que muda de linha, nova ordem/alinhamento, overflow e rolagem da pagina ou do conteudo. |
| Invariantes | Propriedades que todos os consumidores equivalentes preservam; configuracoes e variantes permitidas por referencia. |
| Consumidores e prova | Telas/fontes reais, revisao implementada, evidencia e estado de cobertura por modo. |

Exemplos de precisao, validos somente se escolhidos no projeto: abas no centro geometrico da area de conteudo, conjunto inteiro na segunda linha quando colidir; acao principal na direita da barra com quebra definida; engrenagem junto ao seletor de empresa quando o contexto oferecer configuracao. Uma captura isolada pode mostrar a posicao, mas nao comprova a condicao de quebra nem o comportamento de abertura.

### Relacoes de espacamento

Registrar as distancias pertinentes entre bordas identificadas, com direcao, condicao e token/regra dona. Distinguir borda externa, borda interna e caixa de conteudo; nao registrar apenas "espaco = pequeno". Usar os pares que existem na matriz:

- menu -> inicio da area de conteudo e limite direito do conteudo -> borda da area util;
- topo/titulo -> abas e borda inferior do cabecalho/abas -> primeira barra ou conteudo;
- titulo -> acao, seletor de contexto -> configuracao/ajuda e distancia entre botoes;
- filtros/busca -> tabela, cabecalho -> primeira linha, celula -> texto/icone e lista -> paginacao;
- titulo de secao -> campos, label -> input, input -> ajuda/erro e distancia entre grupos;
- borda de modal/painel -> cabecalho/corpo/rodape e controle disparador -> menu/popover.

Se a distancia resultar da soma de padding, margin, gap e borda, registrar essa composicao e os tokens donos; nao criar uma segunda margem para compensar sem localizar a causa.

## Mapa visual da tela

Preencher no TELA.md/dono de cada tela, conforme [mapa documentado](../skills/medir-tela/references/detalhes.md#mapa-visual-documentado-da-tela). O catalogo e dono de fundamentos, pecas e composicoes; a tela apenas referencia esses contratos e registra sua configuracao. Usar tabela/arvore equivalente existente, sem outro catalogo nem copia manual de cores/medidas.

| Campo do mapa | Registro necessario |
|---|---|
| Ações | Vincular o [mapa de ações](../skills/medir-tela/references/detalhes.md#mapa-de-acoes) por contexto à especificação e às provas existentes. |
| Identidade e cobertura | Tela/rota, plano, revisao das fontes, composicao adotada e partes inventariadas ou ainda nao verificadas. |
| Grupos e presenca | Percurso de todos os grupos do indice: PRESENTE com locais/estados, AUSENTE com fundamento ou NAO_VERIFICADO com limite. Inacessivel/oculto por estado nao significa ausente; distinguir descoberta de conformidade. |
| Regiao/local e responsabilidade | Hierarquia/localizador real e finalidade da parte; incluir overlays/estados acionados, sem ID por pixel ou registro de dados. |
| Contrato visual | ID/revisao da composicao/peca no catalogo e vinculo ao DNA funcional/ELEMENTO_ID/COMPONENTE_ID existentes. |
| Selecao | Padrao ou variante escolhida, condicao de uso e origem; ausencia de escolha especifica usa o padrao vigente. |
| Fonte efetivamente usada | Arquivo/simbolo/componente/partial, estilos/tokens e comportamento compartilhados; planejado nao e implementado. |
| Configuracao local | Dados, rotulos, campos/colunas por papel, acoes/permissoes e regioes de extensao permitidas; somente o que difere entre consumidores. |
| Estados e cenarios | Estados pertinentes, como acionar, contrato esperado por referencia e localizador/identidade da evidencia. |
| Diferenca autorizada | Variante ou excecao com propriedades/modos/locais delimitados; o restante herda o comum. |
| Conformidade e evidencia | Por local/estado, referencia esperada, classificacao da diferenca e resultado/evidencia da revisao; prova nova ou reutilizada com fonte/revisao/condicoes e validade conferidas. Grupo presente nao equivale a conforme. |

Em cada criacao, edicao, revisao ou padronizacao, aplicar a [conferencia integral da tela](../skills/medir-tela/references/detalhes.md#conferencia-integral-em-cada-passagem): reconciliar todos os grupos e locais da tela solicitada antes/depois do trabalho, inclusive estados abertos/condicionais e partes fora do diff. A linha repetida usa a mesma peca e cenarios de dados pertinentes; nao cadastrar cada registro. Reutilizar o mapa e prova validos, atualizando os vinculos/deltas necessarios, sem reconstruir o restante nem copiar valores. Ausencia de mapa/ID exige descoberta do existente; nao autoriza presumir aprovacao nem criar uma versao visual concorrente.

Registrar consulta e justificativa anteriores a escrita no plano/andamento temporario previsto em [interface](../skills/tipos-de-tela/references/detalhes.md#consulta-e-justificativa-antes-da-escrita), por referencia ao mapa. O dono permanente guarda a decisao vigente, e o mecanismo de revisao guarda a evidencia do lote; nao publicar historico de perguntas pendentes nesta ficha.

## Medidas e evidencia

Usar uma ficha/tabela por peca ou grupo coerente, somente com propriedades pertinentes. Referenciar o valor no seu dono; os valores computados sao fotografias de uma revisao/condicao, nao outra fonte manual de tokens.

| Campo da medicao | Registro |
|---|---|
| Propriedade e alvo | Nome CSS ou relacao entre elementos; ID da peca, elemento/estado e seletor/componente real. |
| Regra aprovada | Valor ou referencia ao token/contrato na revisao escolhida; A_DEFINIR se ainda nao determinado. |
| Tipo e unidade | Fixa, minima, maxima, fluida ou derivada; px CSS, rem, %, formula ou conteudo, conforme a fonte. |
| Declarado e origem | Valor/formula no arquivo, token, seletor, revisao e regra vencedora relevante; observado nao significa aprovado. |
| Computado e caixa | Estilo computado e dimensao renderizada quando medidos; altura de linha, padding, bordas e min/max que explicam a caixa. |
| Condicoes | Rota/instancia, estado, viewport/container, zoom, tema, fonte carregada, dados controlados e modo. |
| Evidencia e delta | Metodo/data/revisao, captura ou medicao disponivel, esperado x observado e classificacao da diferenca. |

Guardar unidade/formula original e resultado em CSS px quando medido; rem depende da fonte raiz e % depende do container. Altura minima nao equivale a altura fixa. Nao transformar medidas de captura em px CSS exatos, adivinhar a fonte ou assumir que o CSS do destino e a referencia aprovada. Sem acesso a fonte/renderizacao, registrar OBSERVADO/ESTIMADO ou NAO_VERIFICADO e a lacuna especifica.

Cobrir quando usado: fonte/tamanho/peso/entrelinha; largura/altura/min/max; margens/padding/gap; bordas (lado, espessura, estilo e cor), raio e sombra; cor de texto/fundo por estado; dimensao/espessura do icone e area interativa; alinhamento, camadas e overflow. Medida fluida continua sendo um contrato preciso; nao fixar todas as dimensoes em px para simular padronizacao. Metas de acessibilidade e comportamento no zoom permanecem aplicaveis.

### Densidade de listas e tabelas

Definir por variante aprovada e reutilizar nos consumidores equivalentes, independentemente do numero de registros e dos nomes das colunas:

- tipografia de cabecalho, dado principal/secundario, numeros e totais; peso/entrelinha e alinhamento;
- altura fixa ou minima de cabecalho/linha, padding vertical/horizontal, borda divisoria e espaco entre colunas;
- largura fixa/minima/flexivel por papel de coluna, distribuicao da area util e alinhamento de numeros/acoes;
- tamanho e padding de selos, checkbox, icones e botoes da linha, que tambem podem determinar sua altura;
- selecao, hover, foco, agrupamento pai/filhos, indentacao, expansao, total e acao em lote quando usados;
- conteudo longo: quebra, truncamento e acesso ao conteudo completo; variante para multiplas linhas quando necessaria;
- relacao com filtros, carregamento/vazio/erro e paginacao, conforme o contrato de comportamento.

Aumentar a largura util nao aumenta fonte, padding ou altura da linha. Mesma densidade nao significa mesma altura absoluta para conteudos que quebram em mais linhas; registrar a regra e comparar com dados/estados equivalentes. Diferenca visual de peso tambem depende de cores, bordas, fundos e quantidade de selos; nao inferir maior altura so pela aparencia.

### Interacao e estados

Para botoes, abas, menus, configuracoes, overlays e listas, registrar gatilho, resultado/destino, ancora/posicao, largura/altura, direcao de abertura e colisao com bordas, foco inicial/retorno, teclado, clique fora/Escape/fechamento quando pertinentes e preservacao de dados/contexto. Registrar carregando, atualizado, vazio, erro, selecionado, desabilitado e somente leitura conforme usados, incluindo aparencia e resposta; nenhum percentual ou prazo ficticio. Valores e regras vem do projeto, sem comportamento universal presumido por este modelo.

## Exemplo de preenchimento: lista de dados

Exemplo de estrutura, sem escolher valores ou declarar aprovacao por antecipacao:

- Peca: lista compartilhada do projeto; usar seu ID real. A tela informa colunas, rotulos, fonte de dados e acoes autorizadas.
- Contrato comum: preencher carregamento inicial/atualizacao, filtros/ordem, pagina, estados vazio/sem resultado/erro, respostas fora de ordem e retorno apos editar/excluir conforme interface.
- Desktop: registrar a composicao decidida, por exemplo tabela quando escolhida.
- Mobile: registrar a composicao decidida, por exemplo cartoes quando escolhidos; ambos consomem o mesmo contrato e preservam as tarefas essenciais.
- Referencia: arquivo/simbolo, rota, revisao e capturas reais quando disponiveis. Exemplo sem implementacao fica PROPOSTO, sem links ficticios.
- Promocao: apos o aceite da peca, perguntar se deve virar padrao global quando ainda nao decidido. Pedido global ja expresso dispensa repeticao.
- Aplicacao: encontrar equivalentes e migrar somente o alcance autorizado, com verificacao e aceite por local; nao usar CSS copiado por tela.

## Diferencas e excecoes

| Campo | Registro necessario |
|---|---|
| Classificacao | PADRAO_BASE, VARIANTE_APROVADA, CONFIGURACAO_PERMITIDA, EXCECAO_A_PEDIDO ou DIVERGENCIA_NAO_ESCLARECIDA. |
| Escopo | Tela/modal/elemento, consumidor, modo desktop/mobile e condicao. |
| Base | ID e revisao do padrao herdado. |
| Diferenca | Propriedades/comportamentos exatos; restante continua herdado. |
| Motivo e origem | Pedido/decisao comprovados e motivo conhecido; sem motivo adicional, registrar esse fato. |
| Protecao | Limite de alteracao, dependencia compartilhada e evidencia/revisao pertinente. |

Variante responsiva aprovada pertence ao padrao. Sem origem nao escrever "a pedido". Uma solicitacao local nao muda todos os consumidores nem autoriza alterar propriedades adicionais.

Tabelas do dono, conforme o [ciclo de vida](../skills/tipos-de-tela/references/detalhes.md#ciclo-de-vida-de-uma-peca). Numeros `E##`, `V##` e `D##` nunca sao reaproveitados.

### Excecoes registradas

| ID | Peca (rev.) | Escopo | Diferenca exata | Origem | Aplicado em (arquivo + DNA) | Tela (doc) | Estado |
|---|---|---|---|---|---|---|---|

Estado da definicao: VIGENTE, AGUARDANDO_DONO ou ENCERRADA; aplicacao e evidencia ficam separadas. Excecao aplicada exige o marcador `PADRAO_EXCECAO: E## <peca>` em comentario abaixo do DNA e a linha correspondente no documento da tela. Definicao autorizada antes da implementacao registra aplicacao pendente, sem inventar arquivo/DNA ou marcar conformidade. Na aplicacao, completar os tres vinculos no mesmo lote. TELA.md detalha o delta local por referencia; o catalogo permite localizar seu alcance, sem outra copia de valores comuns.

### Variantes aprovadas

| ID | Peca (rev.) | Condicao/modo de uso | Diferenca | Origem | Estado |
|---|---|---|---|---|---|

O padrao de selecao fica na ficha da peca, por referencia ao ID, sem repetir valores. Uma variante aprovada pode ser alternativa; aprovacao sozinha nao a torna default. Registrar regras que nao disputem o mesmo contexto; mudar o default exige decisao expressa. Uma diferenca exclusivamente local continua excecao, sem virar alternativa reutilizavel por inferencia.

### Divergencias

| ID | Assunto | Detalhe | Situacao | Perguntado em |
|---|---|---|---|---|

Situacao: FALTA_APLICAR (peca APROVADA, corrigir), AGUARDANDO_DONO (peca OBSERVADO/A_DEFINIR, uma pergunta por vez pela pasta temp) ou ENCERRADA.

## Cobertura e conferencia

Usar mapa existente com consumidor/DNA, peca/revisao, modo, classificacao, diferenca, implementacao e evidencias. Separar encontrado, migrado, verificado, apresentado e aprovado; locais inacessiveis ficam NAO_VERIFICADO. Nao marcar sistema inteiro conforme por um teste ou por um componente atualizado.

Conferir o percurso integral dos grupos em toda passagem na tela, mesmo quando a entrega so altera um botao, campo ou borda. Registrar omissao, ausencia fundamentada e limite de descoberta separadamente do resultado visual. O fiscal deriva a cobertura das fontes/estados, sem aceitar a lista reduzida do construtor como universo; isso nao exige refazer teste inalterado com prova ainda valida nem autoriza alterar outro local.

No mecanismo de revisao existente, confrontar cada parte/estado pertinente com a evidencia real:

| Local/peca e variante | Candidata/contexto | Estado/cenario | Esperado (referencia) | Observado/evidencia | Resultado |
|---|---|---|---|---|---|

Derivar a cobertura do mapa e das fontes, nao so da lista do construtor. Controle fechado nao comprova painel aberto; borda do gatilho e borda do menu sao propriedades distintas. Registrar PASSOU/FALHOU/NAO_EXECUTADO/NAO_SE_APLICA justificado, reutilizando prova ainda valida quando compativel. Lacuna nao vira PASSOU. Testes estruturais do mapa, verificacao de codigo, verificacao renderizada e aceite humano sao evidencias diferentes.

O fiscal compara candidato, catalogo, matriz, medidas, implementacao comum, diferencas e consumidores reais em toda criacao/correcao. Excecao so cobre a base/revisao, propriedades, modos e locais autorizados; ter `E##` nao aprova o restante. Falhas corrigiveis voltam a construcao; atualizacao da referencia para esconder desvio e invalida. Definicoes visuais escolhidas ficam imediatamente no dono, com aplicacao/aceite separados e historico no Git. Perguntas, tarefas e confirmacoes abertas ficam somente na pasta temp de construir, por referencia.
