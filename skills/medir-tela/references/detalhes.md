# Detalhes de medir-tela

## Mapa visual documentado da tela
- Dono: TELA.md (ou documento dono existente). Guarda a aplicacao, os dados e as peculiaridades da tela; o catalogo guarda fundamentos, pecas e composicoes. Nao copiar valores comuns. Campos do mapa: `../../../templates/PADRAO_VISUAL.md`, secao "Mapa visual da tela".
- Construir a partir do documento (contrato, medidas, implementacao, selecao por ID); a renderizacao confere e esclarece lacuna, nao redescobre o estilo.
- Sem mapa: inventariar pelas fontes, documentos e renderizacao: menu, cabecalho, abas, barras, campos, listas e colunas, cards, rodape, modais, menus, expansoes e estados que so aparecem por interacao. Regioes e responsabilidades, nunca cada div, pixel ou registro repetido.
- Vinculo por aplicacao: DNA funcional existente -> composicao/peca e revisao -> base/variante e condicao -> fonte compartilhada consumida -> configuracao local -> estados -> excecao, se houver. ID visual nao substitui o DNA funcional; nao criar outro identificador para a mesma peca.
- Legado sem decisao comprovada fica OBSERVADO; condicao inacessivel fica NAO_VERIFICADO, sem bloquear a documentacao factual.
- Tela nova: montar pelas composicoes aprovadas (`tipos-de-tela`). Telas equivalentes trocam campos, dados, colunas, permissoes e acoes sem recriar busca, abas, densidade, menus ou CSS. Mesmo rotulo nao prova equivalencia: usar o papel semantico. Peca realmente nova fica PROPOSTO ate a decisao.
- Documento reservado ou desatualizado: conciliar o delta com o dono, preservar o trabalho concorrente (`duas-ias`), sem catalogo paralelo.

## Conferencia integral em cada passagem
Em toda criacao, edicao, correcao ou padronizacao de tela, antes e depois do trabalho, mesmo que o pedido mude so um botao, campo ou borda. Nao substitui a cobertura por dominio de `analisar`.
1. Percorrer todos os grupos do indice do catalogo contra o mapa, as fontes atuais e a renderizacao: regioes, composicoes, pecas por contexto, abas, modais, menus, expansoes e estados condicionais.
2. Registrar no mapa, por grupo: PRESENTE (locais), AUSENTE (fundamento) ou NAO_VERIFICADO (limite). Falta de acesso, permissao ou dado nao prova ausencia.
3. Vincular cada local presente a peca/revisao, selecao, configuracao ou excecao e fonte usada. Registrar lacuna ou divergencia; nunca certificar por aparencia geral. Nada fica fora por estar fora do diff.
4. Ao terminar, reconciliar adicoes, remocoes e movimentos. Prova anterior so vale com origem, revisao e condicoes validas; mudou token, fonte, componente, ambiente, dado ou dependencia: refazer a afetada. Controle fechado nao comprova painel aberto.
5. Corrigir o autorizado e reconferir. Para divergencia visual/documental fora da escrita autorizada, apresentar proposta completa no pedido existente: local/DNA, determinacao e revisao, esperado/observado, classificacao e causa conhecida ou hipotese, DE/PARA, componentes/consumidores e documentos afetados, risco/preservacoes e verificacao. Agrupar causas comuns sem ocultar locais nem lacunas. Dizer o que ja esta autorizado e pedir somente a decisao faltante; abrir continuacao na fila para o restante. Nao remodelar por iniciativa propria nem entregar apenas "ha pontos fora do padrao".
6. "Ver e padronizar esta tela" autoriza aplicar o padrao aos equivalentes da tela indicada; "so ver/analisar" nao autoriza alterar. NAO_VERIFICADO nunca vira PASSOU.

## Matriz de composicao e medidas verificaveis
Formato: `../../../templates/PADRAO_VISUAL.md`, secoes "Matriz de composicao" e "Medidas e evidencia".
- Por tipo de tela usado: regioes (menu, topo, titulo, abas, contexto, configuracao, ajuda, barra de acoes, conteudo, rodape), ordem, alinhamento relativo a qual container, distancias entre bordas, condicao de presenca, regra de quebra e rolagem. Ausencia de uma acao nao autoriza cria-la nem preencher o espaco com decoracao.
- Posicao precisa de condicao: "centralizado" diz o centro de qual area; "a direita" diz regiao e comportamento sem espaco; configuracao diz quando existe e quem acessa. Conjunto de abas que desce uma linha: registrar gatilho e alinhamento na segunda linha.
- Medida: propriedade ligada a token/componente, com unidade, tipo (fixa, minima, maxima, fluida, derivada), condicao e origem. Distinguir declarado no CSS, computado, caixa renderizada e alvo aprovado. Medir em CSS px; manter a unidade original (rem, %, clamp). Registro de medicao e evidencia datada, nao segunda lista de tokens. Print sem escala nem fonte conferida e estimativa identificada, nunca px exato.
- Conferir no elemento real: fonte carregada, peso, entrelinha, padding, gap, borda, box-sizing, min/max, tema, seletores vencedores, heranca e ordem dos estilos. Classe igual ou `base.css` existente nao prova fonte unica. Divergencia: achar a regra causadora e corrigir no dono, sem empilhar override.
- Pedido de ampliar so a largura preserva tipografia, densidade, alturas, espacamentos internos, cores, bordas, raios e comportamento; distribuir a largura pela matriz; nao escalar a interface nem aumentar fonte.
- Conversao de prototipo ao real mantem matriz, pecas e revisao (`prototipo-real`).
- Consumidor referencia matriz e pecas por ID/revisao e registra so a composicao ou excecao local autorizada; reusar shell, partial e componente reais.

## Peculiaridade protegida
- Padrao aprovado e obrigatorio, salvo excecao aprovada. Excecao ja pedida: informar diferenca e motivo e executar no alcance. Excecao adicional: apresentar diferenca, motivo, alcance e impacto e obter autorizacao antes. Peculiaridade nao vira padrao global sem decisao separada.
- Registro no mapa canonico: identificador, escopo (tela/aba/elemento e desktop/mobile), propriedades que diferem, referencia base, motivo conhecido, quem pediu e quando, revisao e limite de alteracao. Sem motivo informado: "pedido expresso do responsavel; motivo adicional nao informado". Nunca inventar justificativa nem escrever "a pedido" sem evidencia.
- A excecao sobrepoe SOMENTE as propriedades e os modos nomeados. Classificar: PADRAO_BASE, VARIANTE_APROVADA, CONFIGURACAO_PERMITIDA, EXCECAO_A_PEDIDO, DIVERGENCIA_NAO_ESCLARECIDA. Dados, colunas e textos do contrato sao configuracao; desktop e mobile aprovados sao variantes. Diferenca sem origem comprovada nao e excecao.
- Vinculos da excecao (`E##`, nunca reaproveitado): linha no catalogo, marcador `PADRAO_EXCECAO: E## <peca>` abaixo do DNA, linha no documento da tela. Detalhe do ciclo em `interface`.
- A tela deve permitir ver a peculiaridade: indicador discreto "Padrao especial aprovado" pelo modo de revisao existente, so para quem tem permissao. Indicador e verificacao leem a mesma fonte, nunca duas listas.
- Diferenca antiga sem registro: investigar; origem incerta, perguntar antes de uniformizar. Mudanca em token ou componente compartilhado que atinja propriedade protegida exige aprovar o impacto. A excecao nao desliga seguranca nem acessibilidade.

## Edicao pontual e previa quando necessaria
- Adicionar, retirar ou ajustar um elemento nao autoriza mexer em outros aprovados. Conferir a tela e os consumidores de CSS ou componente compartilhado; dizer em frase curta o que muda, sem chamar deslocamento de "pequeno" para dispensar aprovacao.
- Pedido direto e claro: construir no alcance, testar, abrir a tela e pedir o aceite depois (`fila-de-pedidos`). Nao exigir imagem nem segunda autorizacao para iniciar.
- Previa em imagem so quando o responsavel pedir ou faltar decisao visual indispensavel; resolver somente essa escolha. Pedido so de ideias ou previa nao autoriza construir.
- **EDICAO_PEQUENA**: vale so com TODAS as condicoes: pedido direto e exato; ajuste local de texto nao semantico (ex.: ortografia de rotulo nao critico); sem mudar estilo, medida, quebra, hierarquia, estado, acessibilidade, funcao, dado, contrato, componente compartilhado ou outra tela; sem escolha visual nova; sem exigencia de aceite mais estrita. Numero de linhas nao define tamanho. Cor, campo, nome de acao com novo sentido, abas, menu, modal, remover funcao, redefinir padrao ou aplicar excecao nao entram. Duvida vai ao rito normal.
- No rito pequeno: manter cobertura da tela, DNA pertinente, prova renderizada do trecho e quebra nos modos pertinentes; o fiscal registra criterio e evidencia, nao registra aprovacao do responsavel nem promove padrao por silencio. Sem navegador: IMPLEMENTADO_NAO_APRESENTADO ou BLOQUEADO.
- Depois da edicao, confrontar o recorte com a referencia anterior e as propriedades que deviam permanecer. Mudanca fora do pedido e regressao a corrigir, nao melhoria; nao alterar a referencia para aceitar o desvio.

## Migracao e verificacao visual
- Padronizacao ampla autorizada: varrer modulos, rotas, telas, modais e consumidores do escopo, incluindo estilo inline, tokens, componentes, variantes e estados; cruzar codigo, documentos e renderizacao (busca textual nao prova comportamento). Inventario no dono existente: local/DNA, peca/revisao, implementacao, modo, classificacao, diferenca, origem e cobertura; inacessivel e NAO_VERIFICADO.
- A referencia escolhida pelo responsavel rege os equivalentes; a mais frequente nao vira padrao sozinha. Manter DE/PARA e lotes. Alcance global ja autorizado nao repete permissao por lote; o aceite visual segue `fila-de-pedidos`. Pedido local fica limitado a sua cadeia.
- Depois, repetir a busca pelos usos atingidos para achar copias, overrides e fontes paralelas; retirar so residuo comprovado e autorizado. Distinguir encontrado, implementado, verificado, apresentado e aprovado por consumidor e modo. Nao declarar o sistema padronizado por um CSS.
- Prova do recorte e dos consumidores afetados:
  1. Renderizar e comparar com a referencia identificada por fonte e revisao, no mesmo viewport, zoom, tema, fontes, dados e estados; conferir a instancia e a rota efetivas.
  2. Confrontar matriz e medidas: esperado e origem, computado e caixa, delta e classificacao (tipografia, densidade, botoes, icones, espacamentos, bordas, campos, tabelas, modais, estados).
  3. Exercitar tarefa principal, teclado e foco, mobile e desktop, pouco e muito conteudo, rotulos longos, zoom conforme o efeito.
  4. Ler console e rede; separar erro introduzido de preexistente, sem registrar segredo.
  5. Usar os testes visuais ja disponiveis; acrescentar so a menor verificacao repetivel.
- Mudanca compartilhada: avaliar todos os consumidores atingidos; amostra nao autoriza dizer que todos foram executados. Nao atualizar baseline so para passar. Falha corrigivel: corrigir e renderizar de novo. Sem navegador, acesso ou referencia: informar o impedimento e nao declarar aceite.
