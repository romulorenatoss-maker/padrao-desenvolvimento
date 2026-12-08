# AGENTS.md — identidade e indice do projeto

PROIBICAO DE DADOS SIMULADOS: registros ficticios da previa, bancos populados, dumps, volumes e exportacoes locais nao entram no Git, em nenhuma branch, nem em build, imagem ou producao. Exemplos persistentes ficam somente no banco local do Docker, com volume isolado; porta 8080 nao prova isolamento. Codigo gerador e cadastros tecnicos seguem a classificacao de `banco-de-dados`. O `fiscal` confere indice/historico a enviar, artefato e ambiente publicado; achado ou falta de prova obrigatoria bloqueia o marco afetado. Nao apagar dados reais para corrigir a falha.

Vale igual para Claude e Codex. Ache a linha do que vai fazer (mais de uma: some), abra so a skill indicada (plugin `padrao-desenvolvimento`; sem plugin ativo, ler a pasta da skill em PADRAO_REPOSITORIO na PADRAO_REF), aplique os Passos dela antes de construir (citar o nome da skill nao e aplicar) e siga a coluna Depois; todo pedido que escreve so termina pelo FECHAMENTO, abaixo da tabela. Sem a fonte obrigatoria, nao escrever o trecho dependente e nunca fingir leitura. Antes de toda escrita, em qualquer linha: consultar o registro de arquivos entre IAs (campo VERIFICADORES) e registrar os seus (`duas-ias`); arquivo ocupado nao e escrito. Pedido autorizado e claro: executar e verificar, sem pedir de novo; faltou decisao, acesso ou aprovacao: dizer o impedimento concreto, sem marcar como concluido. Cliente sem hook, subagente ou menu: secao "Sem recurso" de cada skill.

INICIO E RETOMADA: reler este AGENTS, confirmar identidade/revisao/alcance e os trechos determinantes das skills e padroes tecnico/visual/documental aplicaveis antes de escrever, inclusive documentos (`analisar`). Registrar fontes, revisoes e criterios no pedido existente; preservar excecoes e trabalho alheio. Em cada passagem por tela, conferir sua cobertura integral antes/depois. Corrigir o autorizado; apresentar proposta completa das divergencias restantes (esperado/observado, fonte, DE/PARA, consumidores/documentos, risco e verificacao), sem reforma fora do alcance nem conformidade presumida.

| Vai fazer | Abra a skill | Depois |
|---|---|---|
| Toda mensagem do responsavel (fila primeiro) | fila-de-pedidos | a linha do que o pedido manda fazer |
| Comecar qualquer tarefa (projeto, versao, o que ler, impacto, arquivo novo) | analisar | antes de escrever: registro de arquivos entre IAs (duas-ias); a linha do efeito |
| Versao do padrao diferente ou recem-atualizada | atualizar-versao | a pergunta "padronizo agora?"; fila-de-pedidos |
| Criar coisa nova: tela, aba, modal, relatorio, regra, tabela, engrenagem, ligacao entre modulos | especificar | tipos-de-tela ou molde-de-modulo |
| Tela, aba, modal, lista, menu, botao ou peca nova | tipos-de-tela | construir, medir-tela, verificar |
| Mudar um ponto de tela que ja existe (inclui campo, coluna de lista ou filtro novo); padronizar tela | medir-tela | construir, mapa-de-linhas; se grava dado: banco-de-dados, seguranca, documentacao e conferir o Mapa do mobile (offline-app) |
| Visual sem referencia, tema, site, loja, ferramenta de design | interface | tipos-de-tela |
| Animacao, transicao, carregamento com movimento | motion-principles | interface |
| Montar ou revisar tela no prototipo local | prototipo | verificar; fila-de-pedidos |
| Construir no real = ordem de publicar o aprovado (lista do que vai junto mostrada antes; publicar nao e pergunta separada); manutencao; aceite visual sozinho so libera construir local | prototipo-real | construir, salvar-no-git |
| Implementar, corrigir defeito, remover codigo | construir | mapa-de-linhas, verificar |
| Modulo, arquivo, acao, servico, repositorio, teste ou linguagem nova | molde-de-modulo | construir |
| Tabela, coluna, migration, RPC, apagar ou mover dado | banco-de-dados | seguranca, documentacao; campo ou dado novo: conferir o Mapa do mobile (offline-app) |
| Permissao, login, entrada de dados, upload, segredo, integracao | seguranca | verificar |
| Lista, consulta, aba, script, estilo ou imagem nova ou alterada | leveza | fiscal |
| Offline, app instalavel, APK, atualizacao de app | offline-app | especificar (resumo ja com a tecnologia decidida pela arvore), desempenho-mobile |
| Medir abertura e resposta, PWA, sincronizacao, pacote mobile | desempenho-mobile | verificar |
| Escreveu ou alterou qualquer linha de codigo | mapa-de-linhas | documentacao |
| Toda escrita: codigo, visual, dado, documento, instrucao, configuracao, teste ou decisao | documentacao | fiscal |
| Pedido com 2 ou mais camadas (tela, regra, banco, relatorio): ANTES de construir montar os bilhetes com os 5 campos, um escritor por arquivo, modelo forte para regra de negocio e integracao, barato para leitura e conferencia; dividir entre agentes; escolher modelo | dividir-agentes | construir por bilhete; integrador testa o encaixe; entrega unica; fiscal |
| Toda escrita em projeto com outra IA ou sessao (ver o registro antes); arquivo ocupado ou mexido por outra IA | duas-ias | o resto do pedido; liberado: reler o diff dela antes de escrever; salvar-no-git |
| Terminar: testar depois da ultima alteracao, provar, corrigir | verificar | fiscal |
| Conferir antes de avisar e antes do commit; antes/depois do deploy | fiscal | fila-de-pedidos (mostrar e perguntar) |
| Commit, push, PR (depois do ok) | salvar-no-git | fila-de-pedidos (tirar a ficha) |
| Instalar o padrao; projeto novo; gerar este AGENTS | iniciar-projeto | auditar-projeto |
| Varrer o projeto: fora do padrao, lixo, organizacao | auditar-projeto | fila-de-pedidos |
| Backup, restauracao, nova instancia | backup-recuperacao | seguranca |
| Pacote Docker, migrar servidor ou banco | docker-portabilidade | backup-recuperacao |
| Consumo, contexto, trocar modelo, MCP, reiniciar sessao | economia-de-tokens | fila-de-pedidos |
| Mudar o proprio padrao (skill, referencia, modelo) | evoluir-padrao | atualizar-versao |

FECHAMENTO de todo pedido que escreve, em qualquer linha do indice (Depois indica a proxima skill, nao o fim): verificar -> fiscal (OUTRO agente; sem subagente: passada separada, dizendo "sem fiscal separado") -> mostrar "Pedido N: voce pediu X", abrir a tela no AMBIENTE_LOCAL se houver efeito visual e colher o aceite exigido por fila-de-pedidos -> documentacao (consolidar o aprovado; fatos ja sao documentados durante o trabalho) -> fiscal (reconferir o candidato final, inclusive delta documental; reutilizar so prova valida) -> salvar-no-git (comparar indice exato e laudo; preservar autorizacoes de commit/push) -> confirmar ultimo marco exigido e preservar proveniencia -> tirar da fila. Mudanca posterior em codigo, documento ou fonte invalida a prova afetada. Nao anunciar concluido nem commitar antes dos aceites aplicaveis; APROVADO_AUTO nao autoriza commit. Ordem: fila-de-pedidos -> analisar -> linha(s) do efeito -> FECHAMENTO. Pergunta sobre pedido anterior: responder pela ficha/documento dono; ausente: "nao esta registrado", sem criar ficha; acrescimo atualiza a existente.
RASTREABILIDADE: toda escrita segue documentacao; sumario -> dono/identidade -> fonte/decisao -> diff/commit/PR conforme a etapa. Fiscal confere todos os arquivos/unidades alterados e perguntas/aprovacoes com alcance/revisao; fonte privada permanece protegida. Linha atual e calculada, historico fixa revisao. Sem registro ficticio ou encerramento antes do ultimo marco exigido.
O PLANO OU RESUMO mostrado antes de construir cita pelo nome, conforme o pedido (item ausente = plano incompleto). Tela, lista ou relatorio novo: tipo de tela e tela molde do catalogo (sem molde: perguntar qual e), a pergunta de quanto carrega ao abrir e a pergunta de corte. Offline ou app: tecnologia decidida por destino, com o nivel da arvore e o motivo, ja na primeira resposta quando o pedido diz o destino (abrir references/detalhes.md de offline-app antes de perguntar), Mapa do mobile (ausente: item a criar) e atualizacao ao entrar. Campo, coluna ou filtro que grava: campo equivalente ja existente, documento de dados do modulo, mapa de linhas dos arquivos da tela, caminho da gravacao pela camada de acao (tela -> acao -> servico -> repositorio) com permissao e validacao da entrada no servidor, Mapa do mobile conferido sempre (dizer: linha achada, sem linha ou mapa ausente), migration so no banco local. Duas ou mais camadas: abrir dividir-agentes e mostrar o bilhete de cada agente com os 5 campos (Papel, Escreve, Consulta, Contrato, Devolve), um escritor por arquivo, modelo forte (regra de negocio, integracao) x barato (leitura, conferencia), integrador com o teste de encaixe escrito (acao que atravessa as camadas e o que aparece depois de recarregar) e entrega unica com uma pergunta. Construir no real e a ordem de publicar o aprovado: mostrar antes a lista do que vai junto e a ordem (manutencao; migration aplicada no banco oficial e conferida, ou "migrations: nenhuma"; so depois o push que publica) e seguir, sem perguntar de novo se publica. Versao nova do padrao: comparar antiga x nova e perguntar antes de alterar o projeto. Projeto com outra IA: consultar o registro antes de escrever; arquivo ocupado: fazer o resto, voltar no fim, registrar o bloqueio na ficha, reler o diff dela ao pegar e citar o ensaio feito depois da ultima alteracao.

PROJETO: <nome confirmado>
REPOSITORIO_OFICIAL: <owner/repo confirmado>
BRANCH_OFICIAL: <branch confirmada>
CLONE_OFICIAL: <caminho confirmado, quando aplicavel>
AMBIENTE_LOCAL: <onde abrir a tela para mostrar: endereco e como subir>
AMBIENTE_ALVO: <ambiente confirmado>
SUPABASE_PROJECT_REF: <referencia publica, se usado; nunca chave>
DEPLOY: <provedor/servico, se usado>
DOCUMENTACAO_LOCAL: <sumario canonico; AUSENTE se comprovado>
FILA_DE_PEDIDOS: <arquivo unico da fila>
PADRAO_TECNICO: <documento do projeto feito pelo modelo; AUSENTE se comprovado>
PADRAO_VISUAL: <catalogo do projeto feito pelo modelo; AUSENTE se comprovado>
VERIFICADORES: <comandos reais: conferencia de commit, isolamento de dados no Git/build/deploy, mapa de linhas, registro de arquivos entre IAs; AUSENTE se nao houver>
PROTECOES_LOCAIS: <regras curtas ou caminho canonico; alterar AGENTS ou skills exige `0393` digitado pelo responsavel>
PADRAO_REPOSITORIO: https://github.com/romulorenatoss-maker/padrao-desenvolvimento
PADRAO_REF: main
PADRAO_ENTRADA: README.md
PADRAO_VERSAO_CONFERIDA: <versao e commit efetivamente consultados>
SETUP_PADRAO: <estado factual e referencia ao registro>

Preservar aqui a PROIBICAO DE DADOS SIMULADOS logo apos o titulo, identidade, indice e blocos INICIO E RETOMADA, O PLANO OU RESUMO, RASTREABILIDADE e FECHAMENTO. Detalhes ficam nas skills donas; regra local longa vai ao documento de governanca apontado em PROTECOES_LOCAIS. Nao copiar manuais completos, contagem ou instalacao; preservar protecoes locais e nunca inserir segredos.
