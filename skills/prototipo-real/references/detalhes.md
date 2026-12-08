# Prototipo para real: detalhes

Detalhe da skill [prototipo-real](../SKILL.md). A skill traz os passos; aqui fica o texto completo de cada regra.

## Preservacao por estagio e retirada apos aceite

Antes da edicao, identificar no dono a fonte editavel, ambiente/rota, mecanismo de carregamento, revisao aprovada anterior e candidata. A identidade da revisao usa commit/hash ou manifesto equivalente das fontes; mtime, nome do arquivo, cache mais novo ou ordem de copia nao provam aprovacao. Cache, HTML gerado, export ou copia-base sao derivados identificados dessa fonte, nunca alternativas editaveis ou fallbacks silenciosos. Se a fonte ou sua composicao estiver indisponivel/divergente, recusar a carga afetada com erro controlado; nao servir uma revisao antiga para aparentar sucesso.

Candidata nao aprovada: preservar a anterior aprovada identificada e os detalhes ainda validos no dono, sem mesclar seu carregamento com a candidata. Preservar nao significa oferecer outra fonte concorrente: conservar pelo Git/mecanismo existente; comparacao solicitada e identificada usa contexto separado, sem alterar o resolvedor da rota ativa. Correcao da candidata reabre apenas seu aceite afetado; silencio, teste passando ou aprovacao de outra versao nao autorizam descartar a anterior.

Aceite da revisao exata: registrar a decisao e completar um inventario DE/PARA no dono existente, com capacidade/DNA, fonte anterior e substituta, ambiente, consumidores, situacao de cada referencia e evidencia. No mesmo lote retirar os arquivos e vinculos exclusivos efetivamente substituidos: HTML/view, assets, imports/injetores, aliases/rotas/menu, geradores, caches derivados e referencias documentais operacionais. A retirada precisa impedir que boot, regenerador ou outro executor restaure o substituido. Consolidar antes os requisitos pertinentes que so existam na fonte antiga, sem promover simulacoes/valores de exemplo a regra aprovada. Nao deixar o descarte somente prometido em tarefa: conferir a ausencia das referencias e a continuidade dos consumidores; compartilhados, dados/historico e recortes ainda em revisao permanecem protegidos.

Limite entre ambientes: aceite do prototipo nao autoriza apagar o real anterior. Retirar a implementacao real substituida somente depois de conversao expressamente autorizada, comparacao com a revisao aprovada e ensaio da cadeia real no ambiente permitido, conforme [fechamento da conversao](#fechamento-da-conversao-prototipo-x-real). Nao confundir retirar o prototipo substituido naquele ambiente com retirar codigo real ainda usado. Falta de aceite, conversao ou evidencia bloqueia apenas a retirada dependente; manter a anterior identificada e a pendencia no registro existente.

Fiscalizacao do estagio: conferir a revisao servida contra a aprovada/candidata identificada, por bytes/hash quando sem transformacao e por manifesto de fontes mais resultado quando renderizada. Ensaiar indisponibilidade sem cache antigo, reload, reabertura, reinicio e aliases no alcance afetado; preservar formularios e dados confirmados. Depois do aceite, confrontar o DE/PARA com arquivos, leitores, geradores e docs reais, inclusive residuos e tarefas concluidas; apos conversao autorizada, conferir tambem o real. O fiscal confere o candidato exato e esses limites; ausencia de execucao fica NAO_EXECUTADO, nunca PASSOU por texto.

## Complementos

Antes da conversao identificar: finalidade, usuario/tarefa, gatilho, campos/origem, validacoes, estados, contrato, autorizacao/escopo, efeitos/consumidores, erros/recuperacao, aceite e impacto pertinentes. Conferir no documento dono a revisao/fontes aprovadas, as identificacoes e regras de cada item do recorte, as simulacoes e os contratos reais correspondentes. Documentacao indispensavel ausente e completada antes da implementacao dependente, sem repetir entrevista resolvida nem copiar regra para um novo dossie.

Direcao dos dados: nunca prototipo -> real. Real -> prototipo somente em procedimento de copia autorizado, com protecao/anonimizacao pertinente; nao e permissao automatica para copiar cadastros reais. Nao transportar contas, usuarios, lancamentos, anexos, IDs, valores de exemplo, fixtures, localStorage/sessionStorage ou banco de prototipo para producao. A [classificacao e o isolamento](../../../references/DADOS.md#isolamento-de-dados-simulados) tambem vedam registros demonstrativos no Git.

Campo so vem preenchido no real quando o valor foi efetivamente registrado e continua valido e autorizado; nunca selecionar opcao automaticamente. Sem cadastro real autorizado, mostrar estado vazio. Verificar o cenario sem cadastro e confirmar que nenhum dado do prototipo foi gravado no banco oficial.

Opcao ficticia encontrada no real exige rastrear e corrigir a origem; nao autoriza apagar cadastros legitimos ou historico.

Nao apagar proposta aprovada pendente porque outra parte foi publicada.

Antes de marcar REAL, retirar fontes ficticias da cadeia publicada, testar o backend pertinente e confirmar a separacao de dados. Tudo que nao foi construido, testado ou publicado fica PENDENTE/NAO_VERIFICADO; codigo local pronto nao significa producao ativa.

Copia do prototipo guardada pelo projeto (fonte salva fora do caminho que o real le): na ordem de construir, levar a copia aprovada ao arquivo real e apagar a copia e o seu registro no mesmo lote.

## Fiscalizacao na publicacao

Aplicar a [fiscalizacao de dados no Git e no deploy](../../fiscal/references/lista.md#fiscalizacao-de-dados-no-git-e-no-deploy), com a [classificacao de dados](../../../references/DADOS.md#isolamento-de-dados-simulados). A lista do que vai junto inclui toda a arvore e o historico novo; fontes de prototipo versionadas nao podem conter seus registros. O fiscal precisa de evidencia de origem, destino e conteudo, nao so uma busca por nomes.

Antes do push que publica, conferir fonte, configuracao, migrations e receita do artefato. Depois do build e antes da promocao, conferir a imagem/bundle reais e o digest. Em build remoto, o fluxo deve bloquear a promocao ate essa etapa; sem como separar/promover com seguranca pelo mecanismo autorizado, nao disparar o deploy. Nao afirmar que hook/CI existe porque a skill o exige.

Depois do deploy e antes de desligar a manutencao, o fiscal retorna: SHA/digest efetivamente ativos, banco e perfil corretos, verificacao de proveniencia SOMENTE LEITURA e ausencia de fontes/fallback de demonstracao em respostas e arquivos publicados. Reusar evidencias validas de `verificar`, conferindo sua revisao e cobertura. Sem prova obrigatoria ou com contaminacao, manter a contencao, avisar e corrigir/recuperar no alcance autorizado; nao apagar dados reais nem rodar gerador de exemplo no oficial. Registrar etapa, comandos/resultados sanitizados e limites no historico existente. Push, build e healthcheck isolado nao certificam esta verificacao.

## Especificacao e visual na conversao

Aplicar `especificar` para confrontar a revisao aprovada e as conexoes reais; nao reabrir decisoes ja respondidas. Aplicar `interface` para preservar referencia e peculiaridades. Prototipo aprovado nao autoriza novas telas, botoes ou regras durante a conversao; nao redesenhar durante a integracao sem aprovacao. Mostrar o resultado real de cada local alterado e pedir o ok conforme `fila-de-pedidos`; aprovacao do prototipo nao comprova nem aprova automaticamente a implementacao real ainda nao apresentada.

Falha tecnica corrigivel dentro do alcance segue o ciclo de `construir`; nao encerrar apenas marcando pendencia. Preservar os estados documentais de publicacao quando depender de autorizacao externa. Verificar a implementacao com `verificar` antes de declarar integracao real.

## Fechamento da conversao: prototipo x real

Ao publicar o real de uma tela, aba ou modal prototipado:

1. Comparar prototipo x real item por item (abas, modais, botoes, campos, filtros, estados e acoes), com a tela renderizada dos dois lados quando possivel. Dado ficticio nao conta como diferenca.
2. Item do prototipo que nao foi construido vira ficha na fila do projeto como "diferenca prototipo x real a decidir", com nome/ID e referencia ao detalhe aprovado no dono; nunca e descartado em silencio nem reduzido a um nome sem suas regras/fontes.
3. Item construido diferente do aprovado: corrigir ou registrar a decisao do responsavel no documento da tela.
4. Somente o recorte efetivamente convertido passa a descrever o real: retirar seus ponteiros ativos ao prototipo (rota, arquivo, comparacoes), preservando a origem historica da decisao quando pertinente. Itens ainda nao convertidos permanecem no MESMO documento dono, com detalhes/fontes aprovados e estado PROTOTIPO/PENDENTE explicito; publicar uma aba/modal nao autoriza apagar as demais. Retirar esses detalhes somente apos conversao ou descarte explicitamente autorizado.
5. Quando nao sobrar item do prototipo por construir ou decidir, apagar os arquivos do prototipo daquela tela e suas referencias no mesmo lote (remocao conforme `construir`).
6. A entrada no historico de alteracoes diz o resultado da comparacao: sem diferenca, ou quais diferencas foram para a fila.

O fiscal confere esse candidato e a revisao aprovada, nao apenas o texto do recibo. Mudanca posterior invalida a evidencia atingida; revisao/documentacao aprovadas nao substituem execucao real ou prova de versao ativa.

## Evidencias proporcionais de paridade

No recorte autorizado, comparar a mesma rota/aba/modal em dois contextos independentes da mesma instancia, com mesmo perfil/estado e condicoes equivalentes. Conferir estrutura, revisao/hash dos recursos e screenshot real; separar diferencas legitimas de dados, localStorage e viewport. HTTP 200, nome no disco e screenshot isolado nao provam origem unica.

Ensaiar salvar -> conferir nos dois contextos -> recarregar -> reiniciar somente o servico autorizado sem reset de dados -> conferir novamente. Quando pertinente ao defeito, provar que fonte nova passa a ser servida e que overlay retirado por ordem explicita nao volta apos reload/reinicio/troca de IA; nao criar/remover arquivo artificial ou parar outro trabalho so para preencher checklist.

Comprovar tambem edicoes independentes e conflito no mesmo arquivo sem perda, alem de produtor A/consumidor B: incompatibilidade impede publicacao isolada, compatibilidade exige teste executado. Registrar no dono por item: instancia/rota/contexto, fontes/revisao, diff, screenshot/aceite, paridade, residuos, fluxo e estado real de commit/push/merge/deploy. Resultados PASSOU, FALHOU, NAO_VERIFICADO ou NAO_SE_APLICA; indisponibilidade e motivo ficam explicitos. Teste textual da skill nao comprova paridade de navegador, reserva, limpeza ou runtime.

Na substituicao autorizada, comparar antes/depois apenas no recorte: criador do modal, DOM/IDs, abertura/fechamento, listeners, validacoes/requests, CSS/assets, imports/injetores, aliases/menu e consumidores. Retirar referencias ativas exclusivas comprovadamente substituidas; ocultar com CSS/flag nao remove a versao antiga. Gerados sao regenerados da fonte canonica, nao editados em dois lugares. Duvida fica CANDIDATO_A_REMOCAO; nao autoriza limpeza em massa.

## Conexoes funcionais

Na conversao autorizada, reinspecionar contratos reais, dados e consumidores, preservando a fonte unica aprovada; mock/localStorage nao vira REAL_CONECTADO. Completar interface/evento/estado/calculo/contrato/resposta e efeito no consumidor obrigatorio do alcance; elo faltante conserva conclusao parcial e pendencia nominal. Estados, auditoria seletiva e cenarios de aceite ficam em [DOCUMENTACAO](../../../references/DOCUMENTACAO.md), "Conexoes funcionais e rastreabilidade bidirecional"; nao duplicar esse esquema aqui.

Conexoes de dados demonstradas no prototipo (por exemplo: alterar contato pelo chat reflete no cadastro; limpar conversa preserva contato/vinculo) sao convertidas trocando os adaptadores autorizados e comprovando integridade/retirada, sem refazer o modelo por conveniencia.

## Modo manutencao ao mexer no real

Somente em lote com ordem explicita para o real e permissao de publicar conforme destino. Preparar candidato, testes, janela, copia/recuperacao e compatibilidade de dados antes de interromper o uso. Prototipo aprovado/testado e salvamento Git nao autorizam producao. Manter o ambiente local de prototipo independente da janela.

Antes da primeira operacao que altere/ative o real, inclusive push com deploy automatico, ativar e conferir bloqueio do uso normal no ambiente publicado, para sessoes novas e abertas. Navegador ve pagina de manutencao com aviso textual e indicador animado acessivel; APIs recebem 503. Manter apenas verificacoes de saude e via restrita de operacao/recuperacao autorizadas; coordenar operacoes em curso e workers com efeito no lote. Faixa com leituras liberadas ou trava so de POST nao atende. Sem mecanismo de bloqueio e recuperacao implementado/testado, nao iniciar a publicacao.

A trava de publicacao dura por toda a aplicacao, deploy e verificacao. Usar prazo para alertar e acionar recuperacao, nunca para reabrir automaticamente. Encerramento do script de migration, commit/push ou health isolado nao libera. Conferir revisao efetivamente servida, testes essenciais da aplicacao e readback/migration pertinentes; reabrir e verificar novamente o acesso. Se falhar, manter a janela, avisar e corrigir ou executar recuperacao previamente aprovada. Reabrir so depois de comprovar a versao recuperada e a compatibilidade do banco; rollback de codigo nao desfaz migration por si.
