---
name: construir
description: "Use para implementar funcionalidades, corrigir bugs ou alterar codigo dentro do Padrao de Desenvolvimento, depois de analisar e antes de verificar."
---

# Construir

Construa o menor lote coerente que cumpra integralmente o pedido.

Fluxo: pedido/decisao -> impacto -> implementacao -> documentacao canonica atingida -> verificacao -> confirmacao do resultado aplicavel.

Preserve a arquitetura real. Quando o projeto usa separacao equivalente, respeite responsabilidades de interface/entrada, normalizacao, regra/autorizacao, persistencia/contrato e integridade de banco. Nao crie camada vazia apenas para satisfazer nomes.

Consultar e aplicar os [padroes locais](../../references/DOCUMENTACAO.md#padroes-locais-preenchiveis) em cada criacao/correcao, atualizando o dono pertinente junto da implementacao, com exemplos e consumidores reais. A conferencia obrigatoria do fiscal em `verificar` abrange codigo e documentacao do candidato, nao apenas o funcionamento.

Reutilize antes de criar. Arquivo novo exige responsabilidade nova ou separacao tecnicamente necessaria e consumidor real. Nao fabrique CRUD completo, dashboard, configuracao, exportacao ou abstracao para o futuro.

Bug: reproduzir/evidenciar -> localizar menor cadeia responsavel -> corrigir causa -> repetir cenario -> verificar dependencia direta.

Frontend apresenta; servidor decide efeitos oficiais; banco protege invariantes. Nao confie em campo do cliente para empresa, permissao, preco, saldo, estoque ou propriedade.

Nao misture refatoracao conveniente com o alcance pedido. Nao reverta trabalho alheio.

Em criacao ou separacao de JavaScript autorizada, aplicar [responsabilidades, nomes e limites](../../references/ARQUITETURA.md#javascript-por-responsabilidade-e-tamanho) e [cabecalho/DNA junto da unidade funcional](../../references/DOCUMENTACAO.md#identificacao-e-documentacao-interna-do-codigo). Reconciliar carregamento, interface publica, mapas e consumidores; comentario/ID nao substitui contrato ou teste. Prototipo segue a mesma organizacao reutilizavel, com simulacao isolada.

Em tela/funcao, aplicar antes e depois a [cobertura integral por dominio](../analisar/SKILL.md#cobertura-integral-da-tela-por-dominio), mesmo em ajuste pontual. Reconciliar capacidades preservadas e entregar ao fiscal cobertura, fontes, evidencias e achados; executar somente o alcance autorizado. Aplique seguranca nas superficies identificadas e documentacao quando o conhecimento canonico mudar. Termine com verificar.

## Construcao de app e velocidade de uso

Criar app web/mobile ou alterar abertura, resposta, offline, APK ou atualizacao exige [desempenho-mobile](../desempenho-mobile/SKILL.md) desde a primeira capacidade. Aplicar sua receita de arquivos, caminho critico e medicao, mantendo a stack autorizada e os donos existentes. Preparar shell e primeira pagina utilizavel antes de sync/update/recursos auxiliares; pagina limitada no DOM com leitura/validacao integral previa nao cumpre. Implementar atualizacao no canal escolhido e medir o artefato; nao encerrar com promessa de otimizar depois.

## Modulos, limites e remocao
Modulo novo so nasce quando a responsabilidade foi aprovada e nao pertence a modulo existente; criar somente arquivos usados pela primeira capacidade. Nao acessar tabela interna de outro modulo para contornar seu contrato. Nao copiar modulo para criar outro.

Limpeza separa:
- temporario/gerado reproduzivel: remover somente em destino descartavel, sem fonte unica nem trabalho pendente;
- codigo/doc aparentemente orfao: buscar caminho, nome, ID, simbolo, rota, imports, chamadas, menu, jobs, contratos, testes, assets e referencias dinamicas; classificar ATIVO, COMPARTILHADO, HISTORICO, COMPATIBILIDADE, GERADO/TEMPORARIO, CANDIDATO_A_REMOCAO ou FINALIDADE_NAO_COMPROVADA (este ultimo nao autoriza apagar);
- dados persistentes: nunca apagar por limpeza de codigo.

Substituicao de tela/regra segue a [preservacao por estagio e retirada apos aceite](../prototipo-real/SKILL.md#preservacao-por-estagio-e-retirada-apos-aceite): concluir o DE/PARA e a retirada correspondente ao aceite exato, preservando a anterior enquanto a candidata aguarda confirmacao e o real enquanto a conversao autorizada nao foi ensaiada. Nao fechar o lote com gerador ou referencia operacional capaz de restaurar a fonte substituida.

Remover e apagar de verdade o codigo e seus vinculos; nunca esconder (CSS, flag, condicao, comentario) o que foi mandado remover. Antes de remover, analisar o impacto nas correlacoes com outras telas e consumidores (rotas/menu, chamadas, contratos, permissao exclusiva, dados, docs, inventario, testes e mapas) e reconciliar tudo no mesmo lote; se a remocao quebrar regra aprovada sem substituto, parar e informar o responsavel. Historico fica no Git; nao criar copias `old`, `backup` ou `v2`.

Rastrear nos dois sentidos: requisito/DNA -> dono -> codigo/assets -> entrada/contrato/RPC -> dados e consumidores -> teste, conforme os elos realmente existentes. Substituir uma ponta exige conferir as demais e retirar residuos exclusivos comprovados; mapa tecnicamente exigido continua nominal e atualizado. Busca textual vazia nao prova desuso dinamico. Migrations publicadas, auditoria e dados historicos nao sao residuos de codigo; sem prova ou autorizacao, declarar o limite em vez de apagar.

Limpeza dos registros de trabalho: perguntas abertas e trabalho a construir vivem somente na pasta temp (abaixo); definicao visual ja escolhida segue o registro persistente de `interface`, por referencia na fila. Andamento/fila, pendencias, mapas de construcao e marcas de "falta publicar" guardam so o que esta aberto. O lote que constroi e publica uma entrega retira, no mesmo commit, tudo o que ela concluiu nesses registros (linha do andamento, item da fila, pendencia, marca). Decisao fica no documento do modulo dono, nunca somente no registro. Nenhum lote fecha deixando registro de coisa ja entregue; o historico fica no Git. Item sem confirmacao visual continua aberto; implementacao ou teste passando nao autoriza remove-lo da fila.

### Conducao continua da fila de pedidos

A fila existente na pasta privada abaixo e a fonte unica do trabalho aberto para todos os executores. Ao receber uma mensagem durante a tarefa, classificar antes de agir: pergunta/assunto sem relacao recebe resposta curta sem reiniciar o trabalho; ajuste do trecho ativo entra no mesmo pedido e candidata; pedido novo recebe ID estavel e entra imediatamente sob o modulo dono, sem substituir os anteriores. Avisar "Pedido [ID] foi adicionado" e seguir o trabalho atual. Ordem expressa de parar, desfazer ou contradicao ao que esta sendo construido exige parar somente o trecho atingido no ponto seguro, registrar a mudanca e liberar suas reservas. Na duvida entre ajuste e outro assunto, registrar outro pedido relacionado, sem inventar alcance.

Cada entrada guarda ID, texto/origem do pedido, modulo/local, alcance e autorizacao, executor, estado, proximo passo, dependencias e evidencia/revisao quando existente. Registrar a resposta recebida no mesmo item; nao abrir copias por agente, conversa ou arquivo. Antes da escrita e a cada retomada/transicao, reconciliar a fila com a conversa e o estado atual das fontes. Receber outro pedido nao cancela, aprova nem faz perder o que estava aberto.

Agrupar no mesmo lote pedidos relacionados quando compartilham componente, causa ou dependencia e a correcao conjunta evita retrabalho; manter seus IDs, alcances, evidencias e aceites identificaveis. Nao juntar assuntos apenas para reduzir perguntas. Nova correcao no que esta sendo editado e incorporada na mesma rodada autorizada, com teste e apresentacao da candidata atual. Prioridade expressa prevalece; nos demais casos continuar o lote coerente em curso e depois os itens prontos mais antigos do alcance atribuido.

Continuar ate resolver todos os pedidos executaveis e autorizados desse alcance, inclusive os recebidos durante a execucao. Terminar um item, responder uma pergunta, mostrar uma tela ou atualizar a fila nao e motivo para encerrar enquanto existir outro item pronto. Decisao, aceite visual, permissao especifica, conflito de escrita ou recurso indispensavel ausente bloqueiam somente os dependentes: registrar motivo e proximo passo e continuar os independentes. Se nada estiver executavel, informar exatamente o que depende do responsavel ou do recurso externo; nao apagar bloqueios, presumir silencio como autorizacao, contornar protecao nem prometer atividade depois do fim do turno. Ordem de pausa do responsavel permanece ate retomada expressa.

Apresentacao e aceite visual seguem a secao 6 de interface: uma pergunta de aceite por vez, sem bloquear a construcao independente. Preservar a revisao mostrada enquanto aguarda resposta; se outra alteracao atingir o mesmo local, registrar a nova candidata e reapresentar o trecho afetado antes de aproveitar qualquer aceite. Nao trocar a tela que o responsavel esta conferindo sem combinar a passagem. Quando a ferramenta permite pergunta nao bloqueante, continuar o trabalho independente enquanto ela esta pendente; sem isso, nao fingir execucao paralela.

Delegar somente quando autorizado, nos papeis e limites do projeto. O coordenador passa pedido, arquivos/unidade, candidata, dependencias e criterio de verificacao; um escritor por arquivo. Um agente que termina avisa o coordenador, libera reservas/vez de Git pertinentes e devolve o proximo passo; o coordenador encaminha o proximo item pronto ao executor disponivel, sem aguardar novo "continue" do responsavel. Conferir pelo canal existente quando disponivel, sem alegar notificacao ou leitura que nao ocorreu.

Entrega verificada e aceite pertinente retiram o item da fila de execucao; quando falta commit/push autorizado, transferir o mesmo ID e evidencias para o estado/registro de publicacao pendente existente. So o SHA remoto confirmado encerra essa pendencia. Nao manter como aberto o que ja foi entregue, nem remover item apenas implementado, mostrado, bloqueado, pausado ou de outro executor. Antes de encerrar, conferir os itens restantes com verificar; fila vazia significa ausencia comprovada de trabalho aberto no alcance, nao exclusao de registros para aparentar conclusao. Esta regra orienta a sessao ativa, nao instala um servico de fila em segundo plano.

### Pasta temp de perguntas e fila temporarias

- Unico lugar de perguntas abertas ao responsavel, respostas a construir e confirmacoes pendentes; definicao visual expressamente escolhida e registrada imediatamente no dono pelo [registro progressivo](../interface/SKILL.md#registro-progressivo-das-decisoes-visuais), sem aguardar implementacao. Criar somente quando houver pergunta ou trabalho/aceite pendente: subpasta `temp/` dentro da pasta privada e nao versionada do projeto (a mesma que guarda backups e segredos locais, ex.: `backup/`), com o arquivo de perguntas organizado por modulo (titulo do modulo e suas perguntas abaixo). Sem essa pasta privada, cria-la ja ignorada pelo Git. `temp/` nunca e publicada nem versionada.
- O responsavel responde uma pergunta por vez. Registrar a resposta e a tarefa pendente; para definicao visual ja salva, guardar somente ID/revisao/link e o que falta construir/conferir, sem duplicar a regra. O registro pode passar o trabalho aos construtores autorizados.
- Depois de construido e publicado, retirar a pergunta/tarefa concluida no mesmo lote; o porque da decisao fica no documento dono canonico (pagina da tela/TELA.md ou equivalente), preservando definicoes visuais ja salvas. Item sem confirmacao visual ou lote interrompido continua aberto.
- Limpar somente registros comprovadamente concluidos do alcance entregue. Retirar arquivos temporarios sem consumidor apenas depois de conferir que nao guardam pedido, pergunta, publicacao pendente, pausa ou trabalho de outro executor; nao excluir a `temp/` inteira por terminar a propria tarefa.
- Documento dono guarda a decisao construida e, desde a escolha expressa, a definicao visual com estado de implementacao/aceite separado. Proibido: pergunta aberta ou fila de respostas/tarefas em documento de tela/modulo, registro de perguntas versionado, historico de entregas (ex.: "falta resposta do responsavel"), memoria, scratch ou outra pasta; definicao visual escolhida guardada so na `temp/`; `temp/` esquecida depois da entrega.
- Registro de perguntas versionado ou secao de perguntas em documento de um consumidor migra para a `temp/` no proximo lote, com a autorizacao local, e sai da origem sem perder item aberto.

Substituicao de decisao pelo responsavel: identificar o comportamento anterior, a nova regra e seus consumidores antes de alterar. Quando a nova ordem nao definir o destino dos locais anteriores, perguntar se devem ser removidos, transferidos ou mantidos, conforme `interface` secao 6; nao inferir remocao nem duplicacao. No mesmo lote autorizado, retirar efetivamente codigo, validacoes, textos, controles e referencias que ficaram sem uso ou contradizem a nova decisao; reconciliar pedidos/perguntas/fila e mapas documentais, inclusive prototipo, para descrever a versao atual. Nao acumular regras antigas como alternativas ativas nem pedir aprovacao de pedido substituido. Preservar historico no Git, dados persistentes e trabalho alheio; remocao depende de consumidores conferidos. Testar a nova regra e a ausencia do comportamento antigo no alcance atingido, apresentando inclusoes e remocoes para aceite. Sem evidencia de retirada, nao afirmar limpeza concluida.


Historico de entregas: toda entrega publicada ganha, no mesmo commit, uma entrada no topo do historico de lote do projeto ([destinos documentais](../../references/DOCUMENTACAO.md)) com QUEM (qual IA ou pessoa), COMMITS, FEZ (o que do prototipo/pedido aprovado ficou construido no real), CONFERIU, FALTA e DESFAZER. E por ela que outra IA responde o que ja foi construido. Lote publicado sem essa entrada nao fecha.

Nao abrir auditoria global nem refatorar modulo inteiro para corrigir defeito local conhecido.

Implementar a decisao de propriedade/reuso pelo contrato publico do dono e persistencia existente. Capturar contato no chat nao cria automaticamente cadastro paralelo: validar e ligar ao dono canonico, mantendo conteudo de conversa separado. Nao substituir o telefone confirmado por extracao de IA sem regra/autorizacao. Aplicar integridade, escopo e tratamento de concorrencia; uma coluna ID ou vinculo previsto nao prova conexao funcional.

Remocao segue [retirada segura](../../references/DADOS.md#retirada-segura-de-dados-e-modulos): diferenciar vinculo, registro, conteudo, estrutura e modulo; remover apenas o alcance autorizado e preservar compartilhados. Migracao de dono reconcilia contratos, consumidores, documentacao, testes e transicao. Nao contar alteracao como completa para lote enquanto conexao obrigatoria ou compatibilidade estiver pendente.

## Reconstrucao fiel de modulo

Confirmar origem/revisao, destino e alcance autorizados; consultar o [guia de reconstrucao](../../references/DOCUMENTACAO.md#contratos-de-projeto-e-reconstrucao) e conferir fontes, assets, contratos, dados/RPCs, configuracao e consumidores reais. Reutilizar a implementacao aprovada na ordem de suas dependencias, preservando stack, limites, interface e DNAs da mesma capacidade; nao criar arquitetura paralela nem importar identidade, dados privados ou segredos de outro projeto. Dependencia ausente e lacuna a resolver no dono, nao oportunidade de fabricar substituto.

Criar/aplicar banco, instalar dependencias e publicar sao autorizacoes distintas. Ensaiar a cadeia no destino permitido com dados controlados e comparar comportamento/interface com a referencia; registrar dependencias externas nao exercitadas. Reconstrucao parcial nao e copia completa certificada; corrigir desvios do alcance e atualizar o guia existente, sem duplicar a regra de negocio em prosa.

## Entrada obrigatoria e construcao conectada
Antes de criar/alterar, consultar `especificar` e a revisao aprovada aplicavel; efeito de interface chama `interface`. Correcao fiel ao contrato usa o caminho curto dessas skills, nao dispensa leitura. Pedido direto claro ja autoriza construir no prototipo conforme `especificar` e `prototipo-real`; informar entendimento curto e executar na mesma sessao, sem parar em promessa/pergunta de inicio. Decisao indispensavel ou autorizacao especifica ausente bloqueia somente a parte dependente, nao o trecho independente pedido. Confirmacao visual do resultado continua posterior e obrigatoria.

Para UI, seguir a [consulta unica dos padroes visuais](../interface/SKILL.md#consulta-unica-dos-padroes-visuais), resolver o [mapa visual documentado da tela](../interface/SKILL.md#mapa-visual-documentado-da-tela) e registrar [consulta e justificativa antes da escrita](../interface/SKILL.md#consulta-e-justificativa-antes-da-escrita). Reutilizar primeiro tela/composicao aprovada compativel; ausencia segue a [proposta estrutural com pergunta](../interface/SKILL.md#proposta-estrutural-quando-falta-referencia), sem construir a parte indefinida por suposicao. Montar com a composicao/pecas escolhidas e entregar a [conferencia integral em cada passagem](../interface/SKILL.md#conferencia-integral-em-cada-passagem); nao substituir consulta por aparencia lembrada ou justificativa escrita depois do codigo.

Ao criar/editar pagina web/mobile ou dependencia, consultar e manter o [inventario de desempenho](../desempenho-mobile/references/construcao.md#inventario-de-desempenho-por-tela-e-recurso), aplicar criterios pertinentes e entregar ao fiscal o que existia, mudou, foi verificado e falta, com motivo/fonte por item/local. Reutilizar os mecanismos comuns e preservar visual, contratos e seguranca; item fora do alcance nao vira nao aplicavel nem permite afirmar otimizacao integral.

Toda alteracao visual/interativa, inclusive indireta em consumidor compartilhado, entra na fila persistente de `interface` secao 6. Autorizar antes da escrita somente locais fora do alcance vigente; migracao global expressa dos equivalentes dispensa nova permissao por tela conforme `interface`. Mostrar uma tela/modal por vez depois da implementacao, com print real e confirmacao explicita. Nao encerrar o pedido nem promover regra pendente antes de conferir todos os locais atingidos. Verificacao tecnica nao substitui a resposta do responsavel.

Cada elemento novo/alterado precisa da tarefa e do efeito definidos no contrato de utilidade. Nao fabricar botoes, abas, campos ou funcoes para parecer completo. Preserve requisito aprovado: remover/esconder um botao necessario nao corrige sua implementacao.

Implemente uma capacidade vertical coerente: entrada/navegacao -> tela/acao -> contrato -> regra/autorizacao -> persistencia quando aplicavel -> resposta -> estado/consumidores -> teste e documentacao. Essas sao responsabilidades, nao obrigacao de criar arquivo/camada para cada seta.

Classifique a acao: LOCAL, NAVEGACAO, CONSULTA ou MUTACAO. Fechar modal/trocar aba nao exige API; mutacao oficial nao pode ser fingida no estado local. Campo pode ser persistido, calculado, exibido, filtro ou temporario; nao inventar coluna para todo input.

Localize contratos/dados/consumidores reais antes de conectar. Capacidade ausente nasce no dono correto com necessidade aprovada, nao como modulo paralelo. Reutilize componentes/validacao/controle de acesso e preserve compatibilidade dos consumidores.

Sucesso do efeito oficial so apos confirmacao oficial; resultado incerto por falha de rede exige reconciliacao antes de repetir mutacao critica. Operacao offline autorizada pode confirmar "salvo neste aparelho; envio pendente" apos commit local duravel de dados + outbox, conforme [contrato offline](../desempenho-mobile/references/offline-atualizacao.md#operacao-e-sincronizacao); isso nao confirma o efeito no servidor. Defina queries/dados/consumidores a atualizar, inclusive outras sessoes quando a regra exigir. Invalidacao de cache nao garante sincronizacao universal. Planeje erro, timeout, recuperacao, repeticao/concorrencia e estados pertinentes com `seguranca`.

Execute integracao real em ambiente autorizado com dados de teste controlados. Nao usar operacao real de cliente em producao para demonstracao. Fixture isolada de teste nao e fallback de producao.

## Ciclo de correcao ate o aceite
Construir -> executar -> observar -> corrigir a causa -> repetir verificacao e dependencias atingidas. Defeito tecnico corrigivel no alcance nao vira entrega encerrada apenas como pendencia. Se uma tentativa nao resolver, mudar diagnostico a partir das evidencias; nao repetir a mesma tentativa nem ampliar escopo silenciosamente.

Parar a parte dependente somente diante de decisao de negocio ausente, autorizacao especifica, confirmacao visual aguardada, risco fora do alcance ou recurso externo indispensavel indisponivel. Informar impedimento concreto, tentativas e o que falta; nao prometer execucao futura nem inventar sucesso. Concluir exige o aceite pertinente de `verificar` e, quando ha efeito de UI, a fila de `interface`.

## Previsao de arquivos e estrutura
Antes de qualquer arquivo novo, aplicar o gate de `analisar` e os [destinos e nomes](../../references/ARQUITETURA.md). Sem previsao expressa e necessidade comprovada, exigir `0393` especifico; nao executar gerador antes desse exame. Organizacao ampla usa `auditar-projeto`. Sem equivalente, usar o fallback autorizado, sem inventar arvore ou perguntar convencao que ja esta definida.

## Salvamento frequente no Git
Salvar os arquivos no disco durante o trabalho, inclusive revisoes pendentes, sem confundir salvamento com aprovacao. Fazer commit e push automaticamente a cada 5 alteracoes logicas integralmente aprovadas e verificadas, dentro da autorizacao vigente de salvamento automatico e do destino de entrega permitido. Nao pedir novamente a mesma autorizacao a cada quinto item. Antes desse limite, salvar o lote aprovado quando o responsavel pedir "salvar tudo", "salvar aprovados" ou encerrar explicitamente o lote; pendencias continuam preservadas no disco e na fila, fora do commit/push.

Uma alteracao logica e um ajuste coerente de comportamento, interface ou regra com todos os seus consumidores, testes e documentos, nao uma tecla, arquivo, screenshot ou resposta. Pedido com varias telas conta UMA vez, somente depois do aceite de todos os itens afetados. Correcoes antes do aceite nao aumentam o contador. Sem efeito visual, registrar NAO_SE_APLICA ao aceite visual com justificativa; continuam obrigatorios escopo autorizado, aceite pertinente e checks, sem fabricar screenshot.

Manter no registro existente os IDs/revisoes elegiveis e o lote a enviar; derivar a contagem desses itens, sem contador solto na memoria. Reabrir uma revisao ainda nao enviada retira sua elegibilidade ate novo aceite. Rejeitados, cancelados, substituidos, nao apresentados ou sem confirmacao nao contam. Nunca reaproveitar aprovacao de uma revisao anterior para incluir codigo posterior.

Antes do commit, conferir o diff completo, indice, arquivos novos/excluidos, dependencias e historico a enviar. Incluir somente os itens integralmente aprovados do lote e seus codigo, fontes de prototipo, documentos, testes e remocoes pertinentes. "Salvar tudo" nao aprova automaticamente pendencias. Adicionar caminhos/trechos explicitamente, nunca `git add -A`. Se o mesmo arquivo misturar trecho aprovado e pendente, isolar com seguranca e testar o candidato exato; se nao for possivel, bloquear o lote e explicar, sem sobrescrever trabalho ou levar pendencias junto. Trabalho alheio fora do alcance nao e incluido nem removido. Excluir segredos, dados privados e gerados descartaveis; fonte unica de prototipo nao e descartavel.

Executar guardas e verificacoes proporcionais antes do commit; nao contornar falhas, protegidos ou autorizacoes especificas. Confirmar SHA e arquivos gravados. Fazer push para a branch de entrega autorizada, conforme issue/PR abaixo, nunca force-push, bypass de checks ou publicacao implicita. Prototipo nao vai para branch que dispare deploy; confirmar a configuracao do destino, sem presumir que uma branch nova nao publica. Sem remoto/acesso/destino seguro confirmado, informar BLOQUEADO e preservar o lote, sem alegar push.

Confirmar separadamente que a ref remota recebeu o SHA esperado. So consumir os cinco IDs do lote depois dessa confirmacao; excedentes aprovados continuam para o proximo lote. Se o commit ocorreu e o push falhou, registrar COMMITADO_PUSH_PENDENTE com o mesmo SHA e IDs, e retomar esse envio na proxima execucao autorizada sem criar commit duplicado ou zerar a fila. No reinicio, reconciliar registro, Git local e ref remota antes de contar/enviar novamente. Contagem de salvamento nao apaga pendencias de merge/publicacao nem aprova entrega funcional por si.

Este automatismo e uma obrigacao do executor durante a sessao em que o gatilho ocorre, nao um servico em segundo plano, hook ou autosave instalado por Markdown. A autorizacao de cinco alteracoes nao permite mudar permissoes, instalar automerge, converter prototipo ao real ou ignorar protecoes locais. Conflito local exige migracao autorizada antes do envio; informar a falta em vez de deixar o gatilho desaparecer.

## Issue, PR e publicacao sem atrasar o prototipo

Toda tarefa logica de correcao, melhoria ou nova funcao tem issue no repositorio dono. Buscar equivalente aberto antes de criar; ajustes do mesmo pedido atualizam a mesma issue, nao geram uma por arquivo, clique, teste ou pergunta. Registrar objetivo, alcance PROTOTIPO/REAL, criterios de aceite e IDs/documentos atingidos, sem copiar toda a especificacao. Criar e atualizar uma vez por marco util; indisponibilidade externa fica explicita no registro existente e nao bloqueia a alteracao local ja autorizada, mas deve ser reconciliada antes da integracao/publicacao.

Para integrar/publicar, trabalhar com PR ligada a cada issue pertinente. A descricao informa problema e resultado, alcance, documentos/DNA, validacao e limites; usar `Closes #numero` somente quando a entrega cumpre o aceite daquela issue. Entrega parcial referencia a issue sem encerra-la. PR de prototipo nao autoriza conversao/deploy real; seguir `prototipo-real`. Abrir draft cedo quando util, atualizar a mesma PR; nao abrir outra por rodada de ajuste.

Separar salvar de integrar: commits dos lotes aprovados continuam frequentes; enviar o lote autorizado para uma branch de entrega e abrir PR para a branch oficial, sem push direto que contorne esse fluxo. A pasta compartilhada conserva sua branch e os arquivos atuais: e permitido criar/enviar uma ref de entrega a partir do commit conferido sem fazer checkout, worktree, stash ou reset nessa pasta. Conferir base remota e todos os commits/diffs da ref; nao carregar por acidente trabalhos acumulados fora do lote. Se nao for possivel isolar a entrega com seguranca, combinar a estrategia antes de mexer na pasta. Nao atualizar a copia a partir da branch oficial enquanto houver trabalho paralelo nao salvo.

Merge/publicacao exigem autorizacao aplicavel e checks/revisao requeridos; nao desativar guardas nem usar bypass. Confirmar separadamente PR integrada, SHA publicado e versao ativa quando houver deploy. Nao instalar automerge, protecao de branch ou pipeline de produto por esta regra; requer configuracao autorizada e verificacao. Projeto com contrato local conflitante migra explicitamente, sem aplicar a nova politica no meio de um lote.

Mudancas concorrentes, humanas ou de IAs, precisam de dono/revisor identificados no fluxo existente e base/candidato conferidos. Antes de integrar, verificar se head, dependencias ou base de integracao mudaram desde a evidencia; atualizar somente a verificacao atingida e revisao aplicavel. CODEOWNERS e checks obrigatorios sao opcoes de instrumentacao com configuracao/ensaio autorizados, nao protecao instalada pelo manual. Na pasta compartilhada, combinar propriedade de arquivos antes de editar; nao adotar isolamento/troca de branch contra o contrato local.

No localhost, a entrega visual apos a checagem pertinente continua imediata; registrar issue e fazer verificacoes independentes em paralelo quando ja autorizado. Nao aguardar auditoria global, cobertura total ou servico opcional para mostrar o recorte; cumprir os checks obrigatorios antes de integrar. Documentacao usa os [vinculos DNA/issue/PR](../../references/DOCUMENTACAO.md#rastreabilidade-dna-issue-pr-e-commit).

## Modo manutencao ao mexer no real

Toda alteracao no ambiente real que grava no banco publicado (migration, publicacao de lote com migration ou ajuste de dados) acontece com o sistema em modo manutencao: gravacoes pausadas para todos, consultas liberadas e faixa visivel em todas as telas avisando o motivo e a previsao de volta. Ligar imediatamente antes de aplicar e desligar somente depois de conferir migration e publicacao; o modo tem prazo maximo e desliga sozinho ao vencer, para nunca travar o dia. O mecanismo de aplicar migration do projeto liga e desliga sozinho; quando houver passo fora dele, ligar e desligar pelo controle do proprio sistema. Projeto sem esse mecanismo: construi-lo antes da proxima migration (trava central no ponto unico de entrada das gravacoes, controle restrito ao responsavel maximo, registro de quem ligou e quando). Nao contornar a trava para gravar durante a manutencao.

## Pasta compartilhada entre IAs
Quando mais de uma IA (Claude, Codex ou outra) trabalha no mesmo projeto, todas usam a mesma pasta e o mesmo prototipo; o que vale e o estado atual aprovado pelo responsavel, independente de qual IA fez ou alterou por ultimo.
1. A pasta permanece na branch combinada, normalmente a oficial no projeto existente. Nela e proibido trocar de branch, criar worktree, usar stash, reset, checkout de arquivo, restore ou clean: esses comandos tiram dos arquivos o trabalho de outra IA. A branch oficial remota recebe entregas por PR conforme a secao anterior; isso nao exige trocar a branch desta pasta.
2. Antes de alterar um arquivo, reler como ele esta no disco naquele momento e alterar por cima. Nunca gravar uma copia inteira guardada antes (cache, scratch, versao do Git): isso apaga a alteracao feita depois por outra IA. A ultima alteracao feita sobre o estado atual e a que vale como fonte de trabalho, mantendo separado o que ainda aguarda confirmacao.
   Para telas locais, seguir a [fonte unica ativa de prototipo-real](../prototipo-real/SKILL.md#fonte-unica-ativa-da-tela-local); compartilhar a pasta nao basta se cada acesso carrega uma copia diferente.
3. Commit leva somente o candidato aprovado e conferido dos pedidos autorizados, sem separar autoria, inclusive lotes aprovados acumulados quando o responsavel manda "salvar tudo"; seguir Salvamento frequente no Git e adicionar somente caminhos/trechos conferidos, nunca `git add -A` da pasta inteira. Pendencia visual nao entra por compartilhar arquivo com item aprovado.
4. Antes de atualizar a pasta a partir da branch oficial remota, salvar o pedido em andamento conforme o gate de aprovacao. Se houver alteracao pendente ou trabalho alheio sem commit, nao atualizar por cima: avisar o responsavel e preservar a pasta, sem commitar pendencias para contornar o bloqueio.
5. Analisar o trabalho de outra IA e somente leitura, com relatorio ao responsavel (certo, errado, pela metade). Mexer, mover, juntar ou publicar esse trabalho so com ordem expressa do responsavel.

Para testes e criterio de parada, seguir [verificar](../verificar/SKILL.md#testar-corrigir-e-entregar-sem-repeticao-desnecessaria): validar o pedido, corrigir falhas e retestar os pontos atingidos; validou, apresentar para o aceite pertinente, sem repeticao ou ampliacao tecnica sem motivo.

Perfil otimizado e mecanismos por cliente seguem [iniciar-projeto](../iniciar-projeto/SKILL.md#perfil-de-execucao-otimizado-por-cliente); configuracao nao comprova ativacao.

## Encerramento e reset da sessao do executor

Antes do reset: verificar aceite/checks e fiscal exigido, salvar fonte e documentacao canonica, conferir Git/recibo pertinentes e registrar resultado/pendencias e proxima tarefa no registro existente. Pendencia que impede fechar o proprio recorte, aprovacao aguardada, agente ainda ativo ou escrita compartilhada sem liberacao impedem o reset. Pendencias externas ao alcance entregue ficam no dono, sem inventar conclusao.

Depois desse fechamento, executar o reset real somente na sessao do executor e pelo mecanismo suportado/configurado do cliente, conforme autorizacao vigente; `/clear` nao e um comando universal de shell. Nao resetar o coordenador, interromper trabalho, apagar memoria/documentos/dados ou criar outro executor concorrente. Se o host nao expoe esse mecanismo, declarar reset nao executado; nao simular limpeza dizendo que esqueceu.

Confirmar o novo contexto/identificador quando aplicavel, preservando projeto/caminho/ambiente e regras de acesso. A proxima tarefa carrega AGENTS -> mapa de `analisar` -> skills pertinentes -> registro/DNA, sem recuperar historico inteiro. Essa diretriz nao instala hooks nem garante economia de creditos. Nao fazer reset a cada pequena correcao da mesma tarefa.

## Conexoes funcionais no alcance autorizado

Completar UI/evento/estado/calculo/contrato/resposta e efeito no consumidor obrigatorio do alcance autorizado. Nao duplicar regra nem declarar capacidade completa por interface pronta; elo faltante conserva conclusao parcial e pendencia nominal. Fonte dona: [conexoes funcionais e rastreabilidade bidirecional](../../references/DOCUMENTACAO.md#conexoes-funcionais-e-rastreabilidade-bidirecional), incluindo estados, auditoria seletiva e cenarios de aceite; nao duplicar esse esquema aqui.

## Integracao de trabalhos concorrentes

Antes de escrever, consultar andamento/fila e trabalhos ativos por pedido, DNA, arquivo/trecho, rota/modal, contrato produtor/consumidor e servico. Usar reserva atomica existente por arquivo ou unidade coesa isolavel, identificada por executor/processo/base e recuperacao segura; texto em Markdown nao e trava. Sem reserva mecanica disponivel, nao prometer exclusao mutua: coordenar um escritor confirmado e bloquear somente a escrita conflitante, continuando partes independentes. Ao liberar, reler a fonte atual e aplicar o delta sem sobrescrever WIP. Nao instalar coordenador paralelo por esta regra.

Mapear impacto entre arquivos e pedidos, inclusive dados/eventos/API/queries/estados. Classificar o lote INDEPENDENTE, COMPATIVEL_COMPROVADO, DEPENDENTE ou IMPACTO_NAO_VERIFICADO com evidencia; o ultimo nao e seguro por suposicao. Dependentes formam grupo de integracao funcional: commit/push seletivos podem preservar o trabalho no destino permitido, mas merge/deploy exigem compatibilidade testada e autorizacao do grupo. Estrategia transitoria exige teste e reversao definidos; nunca publicar metade incompativel.

A cada mudanca de arquivos, contratos, revisao candidata, fase, erro ou publicacao, atualizar o andamento/fila compartilhados existentes com executor, pedido, caminhos/trechos, hashes/revisao e dependencias; nao esperar o fim da conversa. Antes de assumir um arquivo, a outra IA consulta esse estado e o diff atual; conflito exige passagem explicita e confirmacao da revisao relida. Usar canal de coordenacao entre agentes ja disponivel/autorizado para avisar alteracao que afete o outro. Sem canal ativo, declarar que nao ha notificacao automatica e manter a passagem no registro compartilhado, sem alegar que a outra sessao leu ou recarregou a skill.

Um coordenador controla staging/indice do grupo. Preservar candidatos de outros executores; nao git add -A nem reset/force/stash destrutivo para esconder conflito. Cinco alteracoes so contam quando integralmente aprovadas e verificadas; nao autorizam deploy de prototipo. Paridade, espelhos, composicao de fontes e residuos seguem a fonte dona [instancia e fonte ativa verificaveis](../prototipo-real/SKILL.md#instancia-e-fonte-ativa-verificaveis).

### Rastreabilidade de entrega — complemento

Aplicar [registro obrigatório de Issue, PR e histórico](../../references/DOCUMENTACAO.md#registro-obrigatorio-de-issue-pr-e-historico-emenda-2026-10-31). Conferir IDs existentes, não inventar DNA, registrar pendências e evidências, e conciliar o diff real antes da integração.
