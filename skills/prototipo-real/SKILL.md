---
name: prototipo-real
description: Use na revisao visual iterativa de prototipos e quando uma interface, fluxo ou regra aprovada for convertida, integrada, publicada ou comparada com o real.
---

# Prototipo para Real

Prototipo especifica a mudanca aprovada; nao comprova backend, persistencia, seguranca ou publicacao.

App web/mobile aplica [desempenho-mobile](../desempenho-mobile/SKILL.md) desde a composicao do prototipo: shell e carregamento modular reutilizaveis, contratos locais/remotos e estados honestos. Conversao para offline/APK troca adaptadores/simulacoes por implementacoes verificadas; empacotar HTML/PHP remoto nao comprova abertura local. Medicao de mock ou computador desktop nao certifica velocidade, durabilidade ou atualizacao no celular.

Desde a criacao, aplicar a [divisao JavaScript por responsabilidade](../../references/ARQUITETURA.md#javascript-por-responsabilidade-e-tamanho) e a [identificacao interna por DNA](../../references/DOCUMENTACAO.md#identificacao-e-documentacao-interna-do-codigo). Usar fontes e interfaces reutilizaveis no real; manter simulacao separada e substituir somente o adaptador/contrato necessario na conversao autorizada, preservando IDs e interface. Isso reduz reescrita, sem fingir backend pronto nem importar dados ficticios.

## Ambiente padrao e limites

Pedido direto de interface/acao sem ambiente expresso usa PROTOTIPO por padrao; nao perguntar "prototipo ou real?" por rotina. Respeitar ambiente explicitamente indicado. "Faca no real" aciona a construcao real e suas salvaguardas, nao publicacao; "publique" exige destino e autorizacao proprios. Proposta/analise sem ordem de executar segue `especificar`.

Prototipo deve ser isolado e reversivel, sem banco/dados/rotas de producao nem push que dispare deploy. Sem ambiente seguro existente, declarar o bloqueio concreto; nao escrever no real, criar infraestrutura ou inventar isolamento por conveniencia. Executar somente partes independentes e autorizadas. Protecoes especificas, inclusive 0393 e acesso, continuam exigidas.

## Leitura proporcional e documento reutilizavel

Prototipo visual/comportamental com simulacao isolada consulta DNA/documento dono, regras/conexoes e briefing/componentes, aplicando a [cobertura integral da tela por dominio](../analisar/SKILL.md#cobertura-integral-da-tela-por-dominio). Aprofundar conforme efeito, risco ou lacuna; nao cria banco, API real nem executa checks de implantacao por rotina. Preservar modularidade, separacao de dados e guardas locais. Dados reais, credenciais, acesso ou integracao reais exigem a consulta de seguranca pertinente antes da operacao, mesmo no prototipo.

Usar o mesmo documento canonico e DNA na conversao: registrar finalidade (para que/por que/para quem), regras, gatilhos/estados, origem/saida, fornecedor/consumidores e contrato real previsto no detalhe do recorte, sem repetir o manual tecnico. Marcar PROTOTIPO/PENDENTE e distinguir decidido, simulado e construido. Na ordem de construir no real, completar somente lacunas tecnicas indispensaveis, substituir adaptadores simulados pelos contratos autorizados e validar a cadeia atingida; nao inventar backend pronto nem recriar a especificacao.

## Front-end primeiro na fonte ativa

Pedido visual iterativo usa o front-end da rota/view que o projeto ja serve no ambiente seguro (por exemplo, localhost:8080 quando for a rota autorizada). Conferir a fonte e a revisao carregadas. Nao criar HTML avulso, segunda tela, overlay concorrente ou trocar a porta por conveniencia. Se essa rota acionar producao ou nao puder isolar a simulacao, bloquear apenas o recorte dependente e explicar; nao ligar dados reais nem inventar outra fonte.

Escolher a profundidade pelo pedido: edicao visual direta faz so o delta da tela atual, sem reconstruir regra ou criar simulacao funcional nova. Se o responsavel pedir "quero ver como ficaria funcionando", montar na mesma fonte ativa uma simulacao executavel dos cliques, estados, validacoes e respostas que ele quer experimentar, com logica e dados ficticios isolados. Simular o resultado demonstrado nao equivale a implementar o backend real.

1. Um construtor por trecho (um agente dedicado quando a delegacao for permitida/disponivel) altera primeiro somente o front-end e o adaptador/simulacao isolado com dados ficticios. Recorte e estados demonstraveis, mesma peca compartilhada, DNA/decisao minima correspondente e campos dispensados fora da candidata. Nao expandir para schema, API, regras finais de negocio, integracao, deploy ou documentacao exhaustiva para poder mostrar a tela.
2. Conferir renderizacao, teste funcional simulado proporcional e [checklist do fiscal](../verificar/SKILL.md#checklist-de-fechamento-por-edicao) no estagio PROTOTIPO; salvar fonte/revisao e apresentar a tela atual. Perguntar se ficou bom no item/revisao exatos, salvo a unica EDICAO_PEQUENA comprovada. Se pedirem ajuste, reapresentar a candidata; nao gastar trabalho consolidando requisito nao aprovado.
3. Durante a iteracao registrar fatos, DNA/ID, escolhas expressas, simulacao e pendencias no dono/fila; depois do aceite, documentador autorizado consolida **o que ficou aprovado e a proposta para o real** no dono existente (finalidade, como/quem usa, estados, dados, contratos, arquivos/simbolos, limites e consumidores). Encaminhar efeito funcional a etapa local abaixo. No rito pequeno, documentar quando fiscal conclui, sem fingir aceite humano. Sem outro agente, o mesmo executor separa etapas. Aprovacao visual e proposta documentada nao autorizam integrar/publicar no real.

## Construcao funcional local apos o aceite visual

Aceite explicito da revisao, inclusive "aprovado, vamos para a proxima", libera apenas a construcao funcional LOCAL do escopo combinado; silencio ou novo assunto nao liberam. Se o ajuste for realmente so visual, ou seguir o rito pequeno comprovado, nao inventar banco, contrato ou nova bateria funcional. Regra faltante bloqueia apenas o trecho dependente. Para efeito funcional, usar a mesma fonte e rota ativa autorizada (8080 quando configurada), com contratos e persistencia no ambiente de ensaio isolado, sem dados/credenciais oficiais nem efeitos externos reais.

No andamento existente, ligar pedido/DNA, revisao visual aceita, candidato funcional e evidencia. Estados: `EM_CONSTRUCAO_LOCAL` -> `EM_ENSAIO_LOCAL` -> `PROTOTIPO_APROVADO_TESTADO`, aguardando ordem para o real. O coordenador continua a proxima revisao visual; construtor local e testadores autorizados trabalham em paralelo no que for independente. Usar as reservas existentes; nao disputar arquivo, mudar schema compartilhado, recarregar aba com edicao ou reiniciar servico em uso sem coordenar. Fila registra passagem; sem executor/runner ativo, nao afirmar continuidade em segundo plano.

Aplicar o [ensaio funcional local e fiscal](../verificar/SKILL.md#ensaio-funcional-local-e-fiscal). Atualizar o mesmo documento dono com regras, fontes, resultados e lacunas para o real. So guardar como aprovado e testado com evidencia suficiente no candidato exato e aceite visual ainda valido. Mudou o resultado visual/funcional aprovado? Reabrir a decisao afetada. Nem aceite, nem ensaio local, nem commit de prototipo autorizam "construir no real", deploy ou gravacao em producao.

## Revisao rapida do prototipo e documentacao paralela

No trabalho iterativo definido como prototipo, manter o contexto e as correcoes na conversa coordenadora e na fila persistente do projeto. Encaminhar ao construtor pedidos curtos e fieis, com alvo e resultado esperado, sem ampliar pedido visual para construcao real. Reconciliar a cobertura integral da tela e aprofundar a cadeia conforme efeito, risco ou lacuna; executar a alteracao ja autorizada sem repetir autorizacao de construcao. A confirmacao visual posterior segue a triagem de `interface`; checklist e evidencia continuam exigidos.

Pedido direto claro segue `especificar`: informar entendimento curto e construir na mesma execucao no ambiente seguro definido acima, sem parar na explicacao. Previa de imagem somente quando solicitada ou quando ha decisao visual indispensavel, conforme `interface` secao 4. Depois de construir/testar, mostrar a tela renderizada na mesma aba visivel apos cada entrega. Conferir que a fonte alterada foi realmente carregada; editar arquivo, abrir URL ou enviar mensagem nao comprova atualizacao visual. Preservar edicoes nao salvas; segunda aba somente se o responsavel pedir. Sem acesso visual, declarar o limite e preservar a pendencia.

Aplicar a [fila de construcao e confirmacao visual obrigatoria](../interface/SKILL.md#6-fila-de-construcao-e-confirmacao-visual-obrigatoria): screenshot real por local/estado afetado, uma tela/modal por vez e [aceite ou rito pequeno conforme interface](../interface/SKILL.md#edicao-pontual-e-previa-quando-necessaria). Nos casos que exigem pergunta, sem resposta explicita o item permanece AGUARDANDO_CONFIRMACAO_VISUAL; novo pedido independente ou mudanca de assunto nao autorizam documentar a versao como aprovada. Depois do aceite, salvar a decisao no dono e conduzir ao proximo item, sem esperar que o responsavel procure as outras telas. Registrar proposta, trabalho tecnico e pendencia nao equivale a aprovar regra. A pergunta generica "Posso documentar assim?" nao substitui o aceite visual especifico.

Apos o aceite da candidata ou o fechamento comprovado pelo rito pequeno, com documentacao autorizada e delegacao disponivel, outro agente aplica `documentacao` aos destinos canonicos existentes enquanto o construtor continua. Entregar ao documentador o recorte/revisao mostrada, decisoes, arquivos e evidencias; separar propriedade dos arquivos para evitar sobrescrita e conferir a correspondencia antes de salvar o lote. Documentador nao acrescenta regras nem altera codigo sem autorizacao. Quando o responsavel autorizar tambem revisao e correcao, pode testar e corrigir desvios do pedido no recorte entregue, apos combinar propriedade dos arquivos; seguir o ciclo de testes de `verificar`. Correcao que mude o resultado mostrado reabre o aceite afetado. Sem delegacao disponivel ou autorizada, concluir a documentacao no mesmo agente sem prometer paralelismo.

Documentar ou aprovar o prototipo nao autoriza construir, integrar ou publicar no real. Exigir pedido explicito para essa conversao. Novo pedido nao cancela trabalho anterior em execucao quando o responsavel mandou aguardar sua conclusao.

Issue e PR seguem `construir`, sem atrasar a entrega visual local por check externo opcional. Registrar alcance PROTOTIPO e fechar somente o que esse alcance entrega; tarefa de conversao real permanece aberta ate seu proprio aceite. Vincular DNA/issue/PR no dono, sem mapa paralelo. Publicar a skill ou atualizar plugin nao autoriza alterar interfaces de todos os projetos; adocao e incremental, preservando o lote em curso.

## Conferencia antes do fechamento do prototipo

Antes de declarar o prototipo concluido/conferido e sua documentacao consolidada como referencia para conversao, aplicar a [cobertura integral do fiscal](../verificar/SKILL.md#cobertura-integral-da-tela-por-dominio) na revisao concreta. Confrontar o inventario da tela inteira, visual/estados, 31 criterios, seguranca e demais dominios pertinentes, com fontes e evidencias; alcance pequeno do pedido nao dispensa essa cobertura.

Registrar no dono e na revisao existentes o que foi demonstrado, verificado e aceito, lacunas/limites e obrigacoes para a implementacao real por capacidade/contrato. Falha corrigivel do alcance atual volta para correcao; ausencia de cobertura ou prova indispensavel impede declarar esse fechamento completo/conforme. Requisito pertinente ao real ainda nao implementado/verificado fica pendente nesse estagio, com criterio de aceite e vinculo; falta de backend nao e NAO_SE_APLICA nem obriga criar infraestrutura no mock.

Salvar imediatamente fontes, fatos, propostas e decisoes continua obrigatorio, sem esperar o fiscal. Aceite visual (quando exigido) segue a pergunta/resposta da fila; nem ele nem a dispensa restrita substituem a conferencia tecnica. Concluir o prototipo com limites e contratos reais explicitos nao certifica o real nem autoriza sua construcao/publicacao. Na conversao autorizada, revalidar a cobertura, implementar os contratos pertinentes e comprovar os efeitos reais antes de declarar o alcance integrado.

## Fonte unica ativa da tela local

Cada tela ou regra tem uma unica fonte editavel e um conjunto ativo identificado por ambiente. Claude, Codex e outros executores editam essa mesma fonte atual, seguindo a [pasta compartilhada de construir](../construir/SKILL.md#pasta-compartilhada-entre-ias). Alterar a tela significa editar essa implementacao; nao montar uma segunda tela por cima, esconder a antiga ou manter uma versao alternativa concorrente. Tela nova somente com pedido explicito do responsavel.

Registrar no documento dono existente a rota canonica, seus aliases/acessos locais, a view, JS e CSS ativos e o mecanismo que os serve. Todos os acessos locais daquela tela no mesmo ambiente de prototipo carregam essa mesma fonte. Uma fonte preservada em `docs/prototipo/<modulo>/fontes/` precisa estar ligada ao carregamento do prototipo; guardar ali sem o servidor a usar nao entrega a alteracao. Nao misturar a view antiga com assets de outra revisao. Copia gerada e cache nao sao fontes editaveis concorrentes: reutilizar o mecanismo existente para regenerar copias e invalidar caches a partir da fonte ativa ou servir essa fonte diretamente, sem voltar silenciosamente a uma versao antiga.

A ultima alteracao autorizada da implementacao deve ser salva imediatamente nos arquivos da fonte ativa, independentemente de commit, push ou fechamento da sessao. A proxima carga local e a reabertura apos queda/reinicio devem usar essa ultima fonte salva; nunca retomar silenciosamente uma implementacao anterior. Se a fonte atual estiver indisponivel, informar o impedimento em vez de servir uma copia antiga sem aviso. Commit preserva historico; nao ativa a tela. Preservar trabalho alheio e propriedade dos arquivos. Salvar codigo nao autoriza gravar campos de formulario ou mutacoes de negocio ainda nao confirmados pelo usuario; preservar essas edicoes sem recarregar a aba para cumprir um check.

Fonte local salva pode ser candidata em revisao: registrar separadamente a ultima revisao aprovada e o estado da candidata, sem promover pendencias a regra vigente. Confirmacao atualiza o mesmo dono/DNA da tela/modal e substitui somente o trecho aprovado; historico e contexto antigo nao sao fontes concorrentes. Ao iniciar nova prototipacao de capacidade ja convertida, partir exclusivamente do real atual conferido, documentando o novo delta no mesmo dono; nunca recuperar prototipo descartado. Desfazer/restaurar exige ordem explicita, analise do impacto e nova confirmacao visual.

Dados de exemplo e alteracoes confirmadas no prototipo devem usar o mecanismo persistente existente, isolado dos dados oficiais e dos outros ambientes/escopos pertinentes. Inicializar exemplos somente quando ainda ausentes; abrir, fechar, recarregar ou reiniciar o servico/sessao nao pode zerar, recriar nem repor valores anteriores sobre o estado confirmado. Reset, descarte ou substituicao de exemplos exige ordem explicita no alcance correspondente. Se o mecanismo existente nao preservar esse estado, corrigir a persistencia no recorte autorizado antes de declarar preservacao; nao criar banco ou armazenamento paralelo por rotina.

Antes de entregar ou passar para outra IA, ensaiar no ambiente autorizado: salvar a implementacao e confirmar uma alteracao de exemplo -> recarregar -> reiniciar o servico local -> reabrir a tela; conferir em cada etapa que a implementacao atual e os exemplos confirmados permanecem. Preservar edicoes nao confirmadas antes do ensaio e nao usar dados oficiais. Conferir rota/aliases, origem da view/assets e renderizacao conforme a revisao visual acima. Para arquivo/asset servido sem transformacao, comparar os bytes ou hash da fonte salva com a resposta carregada; quando houver transformacao/renderizacao, conferir a identidade da revisao/fontes e o resultado servido. HTTP 200, arquivo editado ou screenshot isolado nao comprova essa correspondencia nem persistencia. Divergencia exige corrigir o carregamento/persistencia e retestar o atingido; etapa indisponivel fica NAO_EXECUTADO com motivo concreto, sem declarar preservacao comprovada.

Conferir tambem autoload, dependencias PHP e contratos da cadeia que renderiza a fonte ativa. Uma copia-base obsoleta deve ser reconciliada com o codigo ja existente/autorizado, sem exigir novo commit ou deploy apenas para ativar trabalho local e sem sobrescrever WIP. Conferir a presenca da dependencia no clone e na revisao usada pela copia antes de afirmar que falta implementar ou publicar.

Adocao em projeto existente: reconciliar a fonte e os acessos da tela atingida, retirar do carregamento as versoes concorrentes e atualizar seus vinculos no dono, apos conferir consumidores. Nao apagar dados, historico ou referencias validas. Esta regra nao promove o prototipo ao real nem exige que ambientes publicados mostrem trabalho local nao publicado; a conversao continua exigindo a autorizacao abaixo.

### Preservacao por estagio e retirada apos aceite

Antes da edicao, identificar no dono a fonte editavel, ambiente/rota, mecanismo de carregamento, revisao aprovada anterior e candidata. A identidade da revisao usa commit/hash ou manifesto equivalente das fontes; mtime, nome do arquivo, cache mais novo ou ordem de copia nao provam aprovacao. Cache, HTML gerado, export ou copia-base sao derivados identificados dessa fonte, nunca alternativas editaveis ou fallbacks silenciosos. Se a fonte ou sua composicao estiver indisponivel/divergente, recusar a carga afetada com erro controlado; nao servir uma revisao antiga para aparentar sucesso.

Candidata nao aprovada: preservar a anterior aprovada identificada e os detalhes ainda validos no dono, sem mesclar seu carregamento com a candidata. Preservar nao significa oferecer outra fonte concorrente: conservar pelo Git/mecanismo existente; comparacao solicitada e identificada usa contexto separado, sem alterar o resolvedor da rota ativa. Correcao da candidata reabre apenas seu aceite afetado; silencio, teste passando ou aprovacao de outra versao nao autorizam descartar a anterior.

Aceite da revisao exata: registrar a decisao e completar um inventario DE/PARA no dono existente, com capacidade/DNA, fonte anterior e substituta, ambiente, consumidores, situacao de cada referencia e evidencia. No mesmo lote retirar os arquivos e vinculos exclusivos efetivamente substituidos: HTML/view, assets, imports/injetores, aliases/rotas/menu, geradores, caches derivados e referencias documentais operacionais. A retirada precisa impedir que boot, regenerador ou outro executor restaure o substituido. Consolidar antes os requisitos pertinentes que so existam na fonte antiga, sem promover simulacoes/valores de exemplo a regra aprovada. Nao deixar o descarte somente prometido em tarefa: conferir a ausencia das referencias e a continuidade dos consumidores; compartilhados, dados/historico e recortes ainda em revisao permanecem protegidos.

Limite entre ambientes: aceite do prototipo nao autoriza apagar o real anterior. Retirar a implementacao real substituida somente depois de conversao expressamente autorizada, comparacao com a revisao aprovada e ensaio da cadeia real no ambiente permitido, conforme [fechamento da conversao](#fechamento-da-conversao-prototipo-x-real). Nao confundir retirar o prototipo substituido naquele ambiente com retirar codigo real ainda usado. Falta de aceite, conversao ou evidencia bloqueia apenas a retirada dependente; manter a anterior identificada e a pendencia no registro existente.

Fiscalizacao do estagio: conferir a revisao servida contra a aprovada/candidata identificada, por bytes/hash quando sem transformacao e por manifesto de fontes mais resultado quando renderizada. Ensaiar indisponibilidade sem cache antigo, reload, reabertura, reinicio e aliases no alcance afetado; preservar formularios e dados confirmados. Depois do aceite, confrontar o DE/PARA com arquivos, leitores, geradores e docs reais, inclusive residuos e tarefas concluidas; apos conversao autorizada, conferir tambem o real. O fiscal independente exigido pelo projeto verifica o candidato exato e esses limites; ausencia de execucao fica NAO_EXECUTADO, nunca PASSOU por texto. Esta regra vale para Claude, Codex e demais executores; distribuicao de instrucoes nao instala hook nem garante obediencia universal sem mecanismo e teste no consumidor.

## Prototipo nunca publica
Pedido de prototipo altera somente a copia local do prototipo. Nao editar arquivo que o real usa (codigo publicado, migracao, dado oficial) e nao fazer commit/push que dispare deploy (ex.: branch com deploy automatico) antes da ordem explicita do responsavel "construir no real". Para nao perder trabalho, salvar as fontes alteradas do prototipo em `docs/prototipo/<modulo>/fontes/`, no mesmo caminho relativo do arquivo real (copia fiel, que mantem o identificador do original); commit/push seguem a selecao de alteracoes aprovadas de `construir`. Finalidade unica dessa pasta: guardar o prototipo sem publicar; o real nunca le dela. Registrar cada copia no sumario de prototipo do modulo. Na ordem de construir, levar a copia aprovada ao arquivo real e apagar a copia e o registro no mesmo lote. A guarda local de arvore documental deve aceitar esse destino. Protótipo deve parecer igual em qualquer aparelho: letra carregada pela pagina (nao a do sistema) e alertas de trabalho conforme o contrato aprovado, respeitando reducao de movimento sem perder a informacao/atencao; seguir `interface` e nao alterar alertas existentes automaticamente. Na ordem de construir, levar o aprovado ao real, testar e so entao publicar. Ambiente omitido segue o padrao acima; perguntar antes da escrita somente se houver contradicao concreta ou destino indispensavel nao identificavel.

Antes da conversao identifique: finalidade, usuario/tarefa, gatilho, campos/origem, validacoes, estados, contrato, autorizacao/escopo, efeitos/consumidores, erros/recuperacao, aceite e impacto pertinentes.

Conferir no [documento dono](../../references/DOCUMENTACAO.md#contratos-de-projeto-e-reconstrucao) a revisao/fontes aprovadas, DNAs e regras de cada item do recorte, simulacoes e contratos reais correspondentes. Documentacao ausente indispensavel e completada antes da implementacao dependente, sem repetir entrevista resolvida ou copiar regra para um novo dossie. Preservar a entrega visual rapida e a documentacao paralela autorizada; pendencia documental fica no registro existente ate o fechamento, nao equivale a backend pronto.

Reconciliar a cobertura da tela inteira e aprofundar a comparacao da cadeia conforme efeito, risco ou lacuna. Preserve interface e regras aprovadas. Troque simulacoes pelos contratos reais necessarios. Nao redesenhe durante a integracao sem aprovacao.

Direcao dos dados: real -> prototipo, nunca prototipo -> real. Nao transporte contas, usuarios, lancamentos, anexos, IDs, valores de exemplo, fixtures, localStorage/sessionStorage ou banco de prototipo para producao.

Na versao real, sem cadastro real autorizado, mostre estado vazio. Nao invente fallback ficticio.

Mantenha como PENDENTE/NAO_VERIFICADO tudo que nao foi construido, testado ou publicado. Codigo local pronto nao significa producao ativa.

Antes de marcar REAL, retire fontes ficticias da cadeia publicada, teste o backend pertinente e confirme a separacao de dados.

Dados seguem [prototipo x real nos dados](../../references/DADOS.md#prototipo-x-real-nos-dados): simulacao antes do aceite, persistencia de ensaio quando pertinente apos aceite; migration e persistencia no ambiente oficial somente na ordem de construir no real.

Prototipo demonstra tambem as conexoes de dados pertinentes: alterar contato via chat deve refletir no cadastro local pelo contrato correspondente; limpar conversa local deve preservar contato/vinculo. Simulacao segue as mesmas identidades e formatos previstos, sem gravar no oficial. Na conversao ao real, substituir adaptadores autorizados e comprovar integridade/retirada, sem refazer o modelo por conveniencia. Fonte: [perfil de comunicacao e chat](../../references/DADOS.md#perfil-de-comunicacao-e-chat).

## Complementos
Quando o usuario pedir proposta visual no chat, seguir a previa em imagem de `interface`; construir o prototipo interativo somente quando solicitado, reutilizando a proposta aprovada. Pedido direto de simulacao/interacao respeita esse alcance e executa no prototipo; previa explicitamente solicitada e ainda nao aprovada permanece uma decisao pendente. Divergencia da proposta aprovada exige nova aprovacao antes de editar.

Campo so vem preenchido no real quando o valor foi efetivamente registrado e continua valido e autorizado; nunca selecionar opcao automaticamente. Verificar o cenario sem cadastro e confirmar que nenhum dado do prototipo foi gravado no banco oficial.

Opcao ficticia encontrada no real exige rastrear e corrigir a origem; nao autoriza apagar cadastros legitimos ou historico.

Nao apagar proposta aprovada pendente porque outra parte foi publicada.

## Especificacao e visual na conversao
Aplicar `especificar` para confrontar a revisao aprovada e as conexoes reais; nao reabrir decisoes ja respondidas. Aplicar `interface` para preservar referencia e peculiaridades. Prototipo aprovado nao autoriza novas telas, botoes ou regras durante a conversao. Mostrar o resultado real de cada local alterado pela fila de confirmacao visual; aprovacao do prototipo nao comprova nem aprova automaticamente a implementacao real ainda nao apresentada.

Falha tecnica corrigivel dentro do alcance segue o ciclo de `construir`; nao encerrar apenas marcando pendencia. Preservar os estados documentais de publicacao quando depender de autorizacao externa. Verificar a implementacao com `verificar` antes de declarar integracao real.

## Fechamento da conversao: prototipo x real
Ao publicar o real de uma tela, aba ou modal prototipado:
1. Comparar prototipo x real item por item (abas, modais, botoes, campos, filtros, estados e acoes), com a tela renderizada dos dois lados quando possivel. Dado ficticio nao conta como diferenca.
2. Item do prototipo que nao foi construido vira linha no andamento/fila do projeto como "diferenca prototipo x real a decidir", com nome/ID e referencia ao detalhe aprovado no dono; nunca e descartado em silencio nem reduzido a um nome sem suas regras/fontes.
3. Item construido diferente do aprovado: corrigir ou registrar a decisao do responsavel no documento da tela.
4. Somente o recorte efetivamente convertido passa a descrever o real: retirar seus ponteiros ativos ao prototipo (rota, arquivo, comparacoes), preservando a origem historica da decisao quando pertinente. Itens ainda nao convertidos permanecem no MESMO documento dono, com detalhes/fontes aprovados e estado PROTOTIPO/PENDENTE explicito; publicar uma aba/modal nao autoriza apagar as demais. Retirar esses detalhes somente apos conversao ou descarte explicitamente autorizado.
5. Quando nao sobrar item do prototipo por construir ou decidir, apagar os arquivos do prototipo daquela tela e suas referencias no mesmo lote (`construir`, remocao autorizada e limpeza dos registros de trabalho).
6. A entrada no historico de entregas diz o resultado da comparacao: sem diferenca, ou quais diferencas foram para o andamento.

O fiscal independente exigido pelo projeto confere esse candidato e a revisao aprovada, nao apenas o texto do recibo. Mudanca posterior invalida a evidencia atingida; revisao/documentacao aprovadas nao substituem execucao real ou prova de versao ativa.

## Conexoes funcionais no alcance autorizado

No prototipo, isolar adaptadores/dados simulados e demonstrar apenas a persistencia existente. Na conversao autorizada, reinspecionar contratos reais, dados e consumidores, preservando a fonte unica aprovada; mock/localStorage nao vira REAL_CONECTADO. Fonte dona: [conexoes funcionais e rastreabilidade bidirecional](../../references/DOCUMENTACAO.md#conexoes-funcionais-e-rastreabilidade-bidirecional), incluindo estados, auditoria seletiva e cenarios de aceite; nao duplicar esse esquema aqui.

## Instancia e fonte ativa verificaveis

Esta secao e a fonte dona da paridade de implementacao entre IAs; nao e prova de bloqueio mecanico instalado.

Antes de editar uma interface, conferir o andamento/fila e o resolvedor real da rota. No documento dono existente, identificar host/porta, processo/PID ou identidade de instancia, raiz real/clone, revisao de base e candidata, URL canonica, perfil/dados/viewport e conjunto efetivamente carregado (view, assets, IDs de modal, injetores, aliases e contratos). localhost de maquinas ou containers diferentes nao identifica a mesma instancia. Para revisao compartilhada em rede, usar somente endereco autorizado com autenticacao/restricao; nao expor porta ou banco de teste a internet.

Uma identidade de tela/aba/modal tem um unico conjunto de fontes ativas por ambiente e estado de revisao. HTML/PHP, CSS e JS podem estar separados. Nao criar copia por IA, X2, rota alternativa ou overlay paralelo para contornar conflito. Diferenciar real publicado, prototipo candidato, prototipo aprovado e comparacao historica, conforme a [preservacao por estagio e retirada apos aceite](#preservacao-por-estagio-e-retirada-apos-aceite). Historico solicitado fica identificado em contexto separado, nunca fallback silencioso da rota ativa. Revisao pendente conserva sua identidade/fila; nao apagar nem promover por silencio.

Partir da ultima fonte salva atual. Nao restaurar origin/main, export _real, cache, worktree ou snapshot por conveniencia; Git so restaura historico por pedido explicito, com impacto e nova revisao visual. Antes de usar sincronizador/espelho, conferir se pode sobrescrever a fonte atual: comparacao de bytes ou sintaxe JS nao prova base recente, autoria ou aprovacao. Se houver risco comprovado, suspender somente a integracao afetada pelo mecanismo existente autorizado e preservar as duas revisoes; sem mecanismo disponivel, bloquear essa escrita e informar. Desativacao definitiva, limpeza e reinicio continuam exigindo alcance autorizado.

O resolvedor deve detectar mudanca de composicao de fontes (arquivo novo, removido ou renomeado), invalidar o mapa e atualizar com seguranca o servico/montagem pertinente antes da apresentacao. Nao afirmar revisao carregada porque o arquivo foi salvo. Evitar reinicio desnecessario e preservar dados e formularios nao salvos; quando nao puder recarregar com seguranca, avisar nova revisao. A regra nao cria automaticamente daemon, banco de coordenacao ou infraestrutura: reusar controles existentes e aplicar o gate de arquivos.

Na substituicao autorizada, comparar antes/depois apenas no recorte: criador do modal, DOM/IDs, abertura/fechamento, listeners, validacoes/requests, CSS/assets, imports/injetores, aliases/menu e consumidores. Retirar referencias ativas exclusivas comprovadamente substituidas; ocultar com CSS/flag nao remove a versao antiga. Gerados sao regenerados da fonte canonica, nao editados em dois lugares. Preservar dados, regras aprovadas, consumidores compartilhados, candidatos pendentes, backups e historico. Duvida fica CANDIDATO_A_REMOCAO; nao autoriza limpeza em massa.

### Evidencias proporcionais de paridade

No recorte autorizado, comparar a mesma rota/aba/modal em dois contextos independentes da mesma instancia, com mesmo perfil/estado e condicoes equivalentes. Conferir estrutura, revisao/hash dos recursos e screenshot real; separar diferencas legitimas de dados, localStorage e viewport. HTTP200, nome no disco e screenshot isolado nao provam origem unica.

Ensaiar salvar -> conferir nos dois contextos -> recarregar -> reiniciar somente o servico autorizado sem reset de dados -> conferir novamente. Quando pertinente ao defeito, provar que fonte nova passa a ser servida e que overlay retirado por ordem explicita nao volta apos reload/reinicio/troca de IA; nao criar/remover arquivo artificial ou parar outro trabalho so para preencher checklist.

Comprovar tambem edicoes independentes e conflito no mesmo arquivo sem perda, alem de produtor A/consumidor B: incompatibilidade impede publicacao isolada, compatibilidade exige teste executado. Registrar no dono por item: instancia/rota/contexto, fontes/revisao, diff, screenshot/aceite, paridade, residuos, fluxo e estado real de commit/push/merge/deploy. Resultados PASSOU, FALHOU, NAO_VERIFICADO ou NAO_SE_APLICA; indisponibilidade e motivo ficam explicitos. Teste textual da skill nao comprova paridade de navegador, reserva atomica, limpeza ou runtime.
