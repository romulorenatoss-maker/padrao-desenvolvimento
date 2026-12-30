# Tipos de tela e catalogo de pecas: regras completas

Detalhe da skill [tipos-de-tela](../SKILL.md). O padrao central guarda o metodo e os formatos; tipos adotados, telas de referencia, arquivos e valores ficam no catalogo do projeto (campo PADRAO_VISUAL do AGENTS), feito pelo [modelo visual](../../../templates/PADRAO_VISUAL.md).

## Tabela de tipos

| Tipo | O que e | Quando usar | O que o molde declara | Perguntas tipicas |
|---|---|---|---|---|
| Lista com filtros | Registros em linhas, com busca, filtros, acoes da linha e paginacao | Consultar e agir sobre muitos registros | Barra de acoes, filtros, colunas por papel, menu da linha, linha pai/filhos, paginacao, exportar, estados vazio/erro | Quais colunas, filtros e acoes da linha? |
| Ficha com abas | Um registro aberto, dividido em abas | Ver e editar um cadastro com varios assuntos | Cabecalho da ficha, ordem e estilo das abas, corpo de cada aba, acoes fixas | Quais abas e o que cada uma mostra? |
| Modal de cadastro | Formulario curto sobre a tela | Criar ou editar um registro sem sair da lista | Largura, cabecalho, grade de campos, rodape com Cancelar e principal, validacao | Quais campos e quais obrigatorios? |
| Modal de conferencia/acao | Modal que mostra um registro e pede uma decisao | Conferir, aprovar, pagar, cancelar | Bloco do registro, itens, bloco proprio da acao, anexos, rastro, botoes | O que e conferido e o que a acao grava? |
| Relatorio | Dados agregados, so leitura | Analisar periodo, totais e comparacoes | Filtros de periodo, indicadores, tabela/grafico, exportar e imprimir | Quais medidas, cortes e periodo padrao? |
| Configuracao por engrenagem | Regras da tela abertas pela engrenagem | A regra muda de empresa para empresa | Onde fica a engrenagem, abas internas, salvar so com alteracao, aviso de configuracao pendente | O que e configuravel e quem pode mudar? |
| Painel/operacao em tablet | Tela de toque para quem executa | Operacao em pe, tablet ou celular | Cartoes grandes, alvos de toque, estados da operacao, comportamento sem rede (ver `offline-app`) | Quais etapas e o que aparece em cada cartao? |
| Fluxo em passos | Sequencia guiada com avancar e voltar | Tarefa longa com ordem fixa | Indicador de passos, o que cada passo valida, resumo final, retorno | Quais passos e o que trava o avanco? |
| Tela publica de site/loja | Pagina vista por quem nao e usuario interno | Vitrine, pagina de produto, checkout | Familia SITE/COMERCIO, secoes, movimento, responsivo (metodo: `interface`) | Qual o objetivo da pagina e a acao principal? |

Tipo que o projeto nao usa nao entra no catalogo. Tipo novo do projeto entra na mesma tabela, depois da pergunta de gravar como padrao.

## Formato da linha do tipo no catalogo do projeto

`Tipo | Tela de referencia | Arquivos do molde | O que muda | Estado`

- Tipo: um dos nomes acima (ou o nome novo aprovado).
- Tela de referencia: tela/rota real e a revisao aprovada, nao so um endereco que muda.
- Arquivos do molde: tela, estilo, script e demais arquivos que a tela nova copia, com caminho.
- O que muda: dados, rotulos, colunas, permissoes. Tudo o que nao esta aqui NUNCA muda (estrutura, pecas, espacamento).
- Estado: A_DEFINIR, OBSERVADO, PROPOSTO, APROVADO ou NAO_APLICAVEL justificado. So APROVADO e molde.

Exemplo (Mixupa, valores do projeto, nao do padrao central):

| Tipo | Tela de referencia | Arquivos do molde | O que muda | Estado |
|---|---|---|---|---|
| Lista com filtros | Movimentacoes, no ambiente local do projeto | a tela, o estilo e o script de Movimentacoes, pelos caminhos do catalogo do projeto | colunas, filtros, itens do menu da linha, permissoes | APROVADO |

## Consulta unica dos padroes visuais

Aplicar antes de criar ou alterar qualquer propriedade visual ou interacao, mesmo so borda, cor, letra, titulo/barra de titulo, coluna ou campo. O ponto de entrada e o catalogo visual vigente indicado pelo projeto; sem equivalente, o destino previsto e `docs/architecture/componentes/sistema.padrao_visual.md`. Completar esse dono pela [entrada e indice](../../../templates/PADRAO_VISUAL.md#entrada-unica-e-indice-de-consulta); nunca abrir um segundo cardapio. O modelo central define o metodo; as fichas locais ou o perfil expressamente adotado definem o visual aprovado.

Ordem de consulta obrigatoria:

1. Recuperar o pedido, o mapa da tela e o catalogo com caminho/ancora/revisao reais. Localizar primeiro o tipo e a tela/composicao aprovada compativel, incluida a referencia indicada pelo responsavel. Tela semelhante muda dados, campos, colunas e acoes permitidas; isso sozinho nao justifica inventar outra estrutura. Referencia indicada localiza o recorte escolhido; nao aprova implicitamente todos os seus elementos/estados.
2. Percorrer o [indice de grupos](../../../templates/PADRAO_VISUAL.md#matriz-de-cobertura) e procurar a peca por papel semantico, termos/sinonimos e contexto/modo/estado. Ler a ficha/ID/revisao, sua selecao padrao e a composicao onde encaixa; a [aplicacao em botoes, campos e colunas](../../../templates/PADRAO_VISUAL.md#aplicacao-em-botoes-campos-e-colunas) detalha a consulta. Nome de modulo, rotulo igual ou aparencia lembrada nao provam equivalencia.
3. Resolver a base/variante padrao daquele contexto e a configuracao permitida. Aplicar excecao vigente somente nas propriedades/modos/locais nomeados; o restante herda o comum. Duas formas aprovadas com selecao ambigua exigem resolver essa escolha, sem decidir por gosto ou frequencia. Ficha OBSERVADO/PROPOSTO nao substitui a base aprovada.
4. Seguir os links da ficha ate tokens, estilos, componente/layout e controle de comportamento realmente consumidos. Recuperar valores/unidades, espacamento/composicao e estados; reutilizar a implementacao compativel. Borda/cor vem do contrato da peca e do estado, nao de escolha livre a cada uso. Novo rotulo de coluna/campo nao autoriza novo renderizador/estilo se a configuracao existente atende.
5. Sem equivalente documental, procurar a implementacao e as referencias aprovadas existentes antes de concluir que falta. Completar a indexacao dos fatos encontrados, preservando IDs e estado de aprovacao. Somente ausencia comprovada de composicao compativel permite estrutura nova; continuar reutilizando as pecas existentes. Fonte inacessivel e lacuna, nao prova de inexistencia.

Regras da referencia:

- Inspecionar a renderizacao existente quando o ambiente permitir; sem navegador, declarar a verificacao visual nao executada, nunca inventar captura.
- O estilo mais repetido nao e necessariamente o melhor nem o aprovado. Se os locais divergem e nao ha referencia aprovada, mostrar a diferenca e propor a referencia antes de uniformizar.
- Uma referencia util mostra formulario, tabela, botoes, abas/modal quando pertinentes e estados reais, nao so uma imagem decorativa.
- Ajuste local nao autoriza alterar os outros locais; migrar consumidores compartilhados precisa de alcance aprovado. Catalogo novo nao autoriza uniformizar telas antigas nem remover peculiaridades aprovadas.
- Padrao GLOBAL e a identidade compartilhada dentro daquele projeto. Reutilizar perfil/biblioteca de outro projeto exige adocao expressa: registrar origem/revisao, contexto, compatibilidade e adaptacoes aprovadas na entrada local; um dono declarado por valor, sem dois conjuntos editaveis concorrentes.
- Padroes por tarefa (os tipos de tela) compoem o mesmo sistema. Excecao e desvio da referencia aprovada, nao variacao de layout ja prevista.
- Nao construir catalogo inteiro para uma unica funcao. Com referencia aprovada: reutilizar, sem reabrir perguntas resolvidas.

Faltando referencia ou escolha indispensavel, seguir [proposta estrutural](#proposta-estrutural-quando-falta-referencia). Referência suficiente resolve o molde. Continua obrigatória a confirmação da finalidade do pedido por `especificar`. Registrar o percurso pela [consulta e justificativa](#consulta-e-justificativa-antes-da-escrita); o `fiscal` confere a origem da escolha, nao so a existencia de um link.

## Catalogo local e promocao de uma peca

Desde a primeira interface, materializar o catalogo DENTRO do projeto conforme [padroes locais preenchiveis](../../../references/DOCUMENTACAO.md#padroes-locais-preenchiveis), usando o [modelo visual](../../../templates/PADRAO_VISUAL.md) para completar o equivalente existente. O modelo central lista o que decidir; o projeto guarda identidade, valores, comportamento, implementacao e aprovacoes. Nao copiar identidade de outro projeto em silencio nem criar catalogo concorrente ao ja usado.

Antes de criar OU alterar, consultar as pecas pertinentes, variantes desktop/mobile, estados, excecoes e consumidores, e conferir a fonte implementada. Cadastrar progressivamente cada peca nova pela [ficha de peca](../../../templates/PADRAO_VISUAL.md#ficha-de-peca): ID estavel, finalidade, contrato, implementacao, revisao e origem; lacunas ficam A_DEFINIR/PROPOSTO, sem assumir aprovacao. Preservar IDs e definicoes parciais existentes, completando so o que falta. A quantidade de pecas nao e fixa.

Promocao (peca ou tipo ainda sem padrao):

1. Construir, mostrar e perguntar "Gravo como padrao de [tipo]?" (pergunta 1 da skill). Para varias pecas achadas juntas, reunir o conjunto coerente e perguntar uma vez, informando nomes/finalidades, fonte/revisao, medidas/comportamentos conhecidos, modos, selecao padrao e alternativas, sem esconder lacunas.
2. A resposta vale so para o conjunto explicitamente apresentado; nao aprova itens omitidos nem modo nao mostrado. Uma escolha indispensavel ausente e resolvida por vez; aprovar o conjunto nao decide implicitamente o default nem uma diferenca ainda ambigua.
3. Achado OBSERVADO/PROPOSTO nao e padrao aprovado. "Esta bom" confirma o item mostrado (aceite do pedido: `fila-de-pedidos`), mas sozinho nao promove a tela toda nem autoriza migracao global.
4. Nao repetir autorizacao de salvar/promover ja dada, nem perguntar a cada reutilizacao.

"Use esta lista como padrao em todo o sistema" / "isso e padrao": registrar no mesmo turno, sem outra pergunta. Identificar exatamente a peca/propriedades e os equivalentes abrangidos; registrar referencia/revisao aprovada, variantes confirmadas e alcance da migracao. Aprovar um menu nao aprova titulos, graficos e campos da mesma tela. Separar os fatos: aprovacao da peca como padrao, autorizacao de migracao, implementacao por consumidor, verificacao, apresentacao e aceite de cada resultado.

Com alcance global autorizado, varrer o sistema e migrar os equivalentes compativeis em lotes, sem pedir de novo permissao por tela (medicao da tela inteira: `medir-tela`). Se so a definicao futura foi aprovada, aplicar nos novos usos e registrar a migracao antiga como nao autorizada. Decisao ausente, efeito fora do alcance, mudanca de regra/tecnologia e propriedade de excecao protegida exigem resolver so esse ponto; nao bloquear partes independentes ja autorizadas.

O padrao vigente continua obrigatorio nas proximas criacoes/correcoes. Alteracao posterior, direta ou indireta por token/estilo/componente/dependencia, exige confrontar a revisao aprovada e os consumidores. Registrar nova decisao quando o responsavel mudar o padrao; nao substituir a referencia para encobrir regressao. Historico fica no Git; atualizar a skill central nao troca valores locais. Pedido de mudar peca APROVADA: listar os consumidores e resolver so o alcance ausente (pergunta 2 da skill): substituir o padrao, manter outra variante reutilizavel para uma condicao definida ou abrir excecao local.

Pedido expresso de "padronizar, guardar e reutilizar nas proximas paginas" autoriza o registro continuado dos padroes futuros APROVADOS no alcance indicado: registrar essa politica no catalogo e, depois do aceite da peca/revisao, salvar definicao, selecao, implementacao e referencias sem perguntar de novo. O proximo equivalente consome essa fonte. Essa autorizacao nao transforma prototipo pendente em padrao, nao mistura familias de sistema/site, nao troca default nem migra legado fora do alcance.

## Ciclo de vida de uma peca

1. Catalogo na primeira interface: a primeira tela do projeto ja cria o catalogo local pelo modelo visual, com as pecas que ela usa.
2. Promocao: perguntar "Gravo como padrao?" somente se esse alcance ainda nao foi decidido, nomeando peca, tela, revisao e modos vistos. Pedido expresso de padrao ja autoriza salvar a definicao.
3. Escolha explicita = definicao APROVADA na revisao identificada, preservando ID e revisoes existentes. Sem resposta, a candidata continua PROPOSTO, sem virar heranca obrigatoria; conservar a base aprovada, se houver. Recusa de promocao conserva o aceite local que existir; rejeicao da forma retira a candidata dos usos futuros. Nao ressuscitar proposta recusada.
4. Heranca: novas criacoes/correcoes consultam a definicao vigente; registrar separadamente qual revisao cada consumidor efetivamente implementa. Aprovar a definicao nao comprova nem autoriza por si a migracao de todos.
5. Troca, variante ou excecao:
   - Troca ("em todas") = nova revisao (Rn+1) no catalogo e migracao dos equivalentes no alcance e lotes autorizados.
   - Variante reutilizavel = preservar base/contrato comum e registrar o proximo `V##`, com condicao de uso, diferencas, implementacao e origem.
   - Excecao local ("so nesta") = proximo `E##`, com tres vinculos no mesmo lote de aplicacao: (a) linha no catalogo; (b) marcador `PADRAO_EXCECAO: E## <peca>` em comentario abaixo da identificacao da unidade alterada (`mapa-de-linhas`); (c) linha correspondente, com link ao catalogo, no documento da tela.
   - Numeros `E##`, `V##` e `D##` nunca sao reaproveitados. Antes de aplicar, registrar a definicao autorizada e deixar implementacao/marcador pendentes, sem inventar caminho ou evidencia.
   - Dados, rotulos e acoes dentro da configuracao permitida continuam usando a mesma peca, sem novo ID ou variante.
6. Diferenca sem pedido: dizer "nao esta no padrao (`<id>` Rn)" e procurar excecao registrada. Sem excecao: peca APROVADA e corrigida no lote autorizado; peca OBSERVADO/A_DEFINIR vira divergencia `D##` e a pergunta vai ao responsavel, uma por vez, pela `fila-de-pedidos`.

Paridade entre telas: a mesma peca com forma diferente em duas telas e defeito, salvo excecao ou variante registrada. ID de peca e neutro, sem nome de modulo; tela citada numa peca e so referencia. Icones: um icone por significado, mesma origem, desenho e tamanho; tela nova usa o do catalogo; icone novo e peca nova e pergunta ao responsavel.

Selecao padrao: cada peca/composicao tem uma regra de selecao inequivoca por contexto de uso, registrada na ficha. Sem escolha excepcional, usar essa base/variante automaticamente. Duas formas aprovadas nao sao dois defaults concorrentes: a alternativa informa quando pode ser usada ou exige escolha expressa. Aprovar uma alternativa nao troca em silencio o padrao vigente; ordem de substituicao explicita atualiza a selecao e o alcance. Duas formas sem padrao definido ou com condicoes sobrepostas: perguntar so essa escolha, sem decidir por novidade, frequencia ou gosto. Variantes responsivas ja aprovadas seguem sua condicao, sem nova pergunta por tela.

## Consulta e justificativa antes da escrita

Antes da primeira escrita de interface do lote, seguir a [consulta unica](#consulta-unica-dos-padroes-visuais) e registrar na ficha do pedido (`fila-de-pedidos`):

- entrada/indice, tipo de tela e tela/composicao de referencia;
- local/grupo afetado;
- ID/revisao e fonte efetivamente consultada;
- selecao padrao/variante;
- decisao: reutilizar, configurar, estender, propor peca nova ou aplicar excecao;
- justificativa concreta do delta e consumidores atingidos.

A consulta responde quais busca, lista, campos, abas, modal ou acoes ja atendem, quais medidas/comportamentos herdar e onde inserir/remover o recorte. Extrair o que esta documentado ou e derivavel, sem perguntar ao responsavel como algo ja aprovado foi criado.

Prova da leitura: identificar a fonte/revisao consultada e a ordem verificavel da leitura em relacao a escrita (mensagem, evento ou resultado de ferramenta, quando disponivel). Caminho, trecho ou SHA sozinhos identificam a fonte, mas nao provam quando foi consultada. Link colado depois e "segui o padrao" nao comprovam consulta previa. Nao inventar data, evento ou leitura retroativa. Consulta anterior comprovada pode ser reutilizada se fonte/revisao/alcance continuam validos; dependencia alterada exige renovar o trecho pertinente. Decisoes e vinculos vigentes ficam nos donos; trabalho e questoes pendentes ficam na fila, sem segundo catalogo.

Sem resolver a referencia de uma parte dependente, nao inventar sua identidade para apresentar como padrao: procurar/completar o dono ou tratar a criacao sem equivalente como proposta identificada. Lacuna nao autoriza duplicar estilo nem impede trabalho independente. Consulta previa omitida: registrar a falha e devolver para revisao contra a referencia; nao preencher o registro depois como se o processo tivesse sido cumprido. Apos consulta real, correcao e reconferencia com evidencia, o resultado pode ser concluido, mantendo registradas a omissao e a reparacao. Nao reescrever codigo ja conforme so para simular a ordem temporal.

## Setup visual por referencia

1. Localizar o catalogo, os pedidos explicitos ja dados e as telas/componentes aprovados antes de perguntar. Materializar ou completar somente o dono previsto, ligado ao sumario; "DNA visual" e o contrato local com identidade estavel, nao outro arquivo concorrente nem identificacao por pixel.
2. Escolher a referencia por tipo de tela no alcance ja aprovado. Examinar fonte, revisao e renderizacao disponiveis; identificar o que a referencia realmente define e o que falta. Uma tela aprovada fornece composicao e pecas, sem impor seus campos/dados a outro modulo.
3. Sem referencia aprovada suficiente (primeira adocao), inspecionar as candidatas do projeto e perguntar "Quais telas uso como referencia?" (pergunta 3 da skill), com a candidata real, a familia e o motivo. Sem pagina util, propor composicao minima como PROPOSTO. Extrair medidas/estados da fonte, sem pedir numeros que a IA pode recuperar. Uma decisao por vez; sem resposta, nao eleger a pagina por conta propria.
4. Definida a referencia, se a migracao global ainda nao foi decidida e ha equivalentes com desvio real, perguntar uma vez: "Aplico este padrao a todas as telas equivalentes identificadas ou so as novas e as que forem editadas?" (So novas e editadas (Recomendado) / Todas as equivalentes / Outra: descreva), mostrando alcance e impacto. Sem aceite, preservar o legado fora do alcance e seguir no autorizado. Nao repetir preferencia, recusa ou adiamento validos por tarefa.
5. Registrar cada escolha pelo [registro progressivo](#registro-progressivo-das-decisoes-visuais) e continuar o trecho autorizado. Nao aguardar catalogo completo; lacuna bloqueia so a parte que depende dela. Familias ainda nao usadas ficam A_DEFINIR ou NAO_APLICAVEL justificado. Reabrir apenas decisao nova ou contradicao indispensavel; defeito, tela semelhante e escolha ja expressa nao repetem a entrevista.

## Proposta estrutural quando falta referencia

Quando a consulta nao acha tipo/composicao aprovada compativel:

1. Criação ou alteração passa antes por `especificar`; a pergunta que depende de tipo sem referencia diz isso no texto e nao marca "(Recomendado)" por referencia.
2. Construir o recorte no ambiente local com uma estrutura concreta: ordem e posicao de titulo/subtitulo, abas, contexto/acoes, busca/filtros, conteudo e rodape conforme a tarefa. Usar as pecas existentes mesmo quando a composicao e nova; nao adicionar controle sem finalidade so para preencher a estrutura.
3. Mostrar e fazer a pergunta 1 da skill, dizendo o que foi reutilizado, o que e novo, a adaptacao de largura/modo e o motivo.
4. Se o responsavel indicar uma tela como exemplo: consultar sua fonte/revisao, explicitar o que sera herdado e perguntar so a lacuna que restar. Referencia inacessivel: obter a fonte/recorte necessario, sem alegar que nao existe nem inventar seu conteudo.
5. Sem resposta: a construcao fica PROPOSTO, a pergunta fica na `fila-de-pedidos` e nenhuma outra tela copia essa forma; seguir o que nao depende dela.
6. Escolha expressa grava a definicao no catalogo. Resposta a proposta nao aprova por antecipacao a tela final nem a migracao global.

## Registro progressivo das decisoes visuais

Salvar imediatamente cada definicao visual expressamente escolhida no catalogo, mesmo antes de construir. Registrar ID/revisao, regra concreta, fonte/data da decisao, motivo conhecido, referencia e alcance: padrao do projeto, variante ou excecao nominal. Motivo tecnico sugerido pela IA fica identificado como sugestao; nao atribui-lo ao responsavel. Proposta ainda nao escolhida permanece PROPOSTO, nunca APROVADO por existir codigo ou silencio.

Separar definicao aprovada, autorizacao de aplicacao, implementacao, verificacao, apresentacao, aceite visual e cobertura. Uma regra pode estar APROVADA e sua implementacao NAO_IMPLEMENTADA; isso nao aprova a tela futura. Perguntas abertas, trabalho a executar e aceite pendente ficam na `fila-de-pedidos`, apontando para ID/revisao, sem duplicar a regra nem adiar seu registro.

Alcance da decisao:

- "Padrao", "sempre" ou equivalencia abrangida: atualiza o trecho comum do catalogo.
- "Somente nesta tela": registra a peculiaridade no documento da tela, com os tres vinculos da excecao.
- Alcance ambiguo: conservar o padrao vigente e resolver so a escolha entre substituicao, variante reutilizavel ou excecao local; nao generalizar aprovacao pontual.

Registrar cada incremento na mesma ficha, manter explicita a selecao padrao e preservar as escolhas nao alteradas. Revogar/substituir somente o trecho decidido; o historico fica no Git.

## Montar tela nova por regioes

Sem molde: montar a partir da tela de referencia aberta, regiao por regiao (titulo/subtitulo, abas, contexto/acoes, busca/filtros, conteudo, rodape), registrar o mapa visual no documento da tela e montar os estados (vazio, carregando, erro). A tela so esta pronta quando cada regiao bate com a peca do catalogo e os estados existem.
