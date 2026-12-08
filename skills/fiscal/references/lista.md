# Lista do fiscal

Lista unica do que conferir no candidato antes do commit e nos marcos de build/deploy. Dona: skill `fiscal`. E um indice de comando e recusa; a regra de cada item mora na skill citada.

Consulta: [oito blocos](#1-escopo-e-autoria) · [dados no Git/deploy](#fiscalizacao-de-dados-no-git-e-no-deploy) · [laudo](#formato-do-laudo) · [conferencia final](#conferencia-obrigatoria-do-fiscal) · [rastreabilidade e decisoes](#varredura-de-rastreabilidade-e-decisoes) · [cobertura da tela](#cobertura-integral-da-tela-por-dominio).

## Como ler

- (a) como conferir. (b) tipo. (c) o que reprova.
- [maquina*]: verificador que o projeto declara e que recusa sozinho. O projeto lista comando e codigo de recusa no padrao tecnico, secao "Verificacao e fiscal". Sem verificador declarado, o item vira [leitura] e o laudo diz isso.
- [declaracao]: a maquina so confere que alguem escreveu, nao que o fato ocorreu. O fiscal confere o fato.
- [leitura]: so o fiscal confere.
- Coluna "Exemplo (Mixupa)": comandos e codigos reais de um projeto, como modelo. Cada projeto usa os seus.
- Ordem: primeiro os [maquina*], depois o resto. Verificador que so roda depois do push (CI) nao barra o commit: antes do commit conta como [leitura].
- Recusa de maquina nunca e contornada (pular guarda, refazer manifesto, apagar registro, afrouxar teste).

## 1. Escopo e autoria

| Item | (a) Como conferir | (b) | (c) Reprova | Exemplo (Mixupa) |
|---|---|---|---|---|
| 1.1 O candidato contem so o lote autorizado | Lista de arquivos do candidato contra o pedido | [maquina*] manifesto x candidato; pertencer ao pedido e [leitura] | Arquivo que o pedido nao cobre; manifesto refeito para acomodar arquivo alheio | `git diff --cached --name-status`; `node scripts/documentacao/lote.js estado`; `MANIFESTO_AUSENTE`, `ARQUIVO_OMITIDO`, `CONTEUDO_DIVERGENTE`, `ARQUIVO_FORA_DO_CANDIDATO`, `ARVORE_DIVERGENTE` |
| 1.2 Autoria na mensagem do commit | Corpo do commit com os campos que `salvar-no-git` exige | [declaracao] | Campo falso: "sem mudanca visual" com diff que muda posicao, medida ou estrutura; pedido citado que nao existe na fila | Hook `commit-msg`: `Executor:`, `Pedido-do-dono:`, `Estrutura-visual:` |
| 1.3 Arquivo protegido so com a autorizacao propria | Candidato filtrado pelos arquivos protegidos do projeto; autorizacao do responsavel na conversa | [maquina*] para a trava; a autorizacao real e [leitura] | Trava liberada sem a autorizacao do responsavel para aquele arquivo | `AGENTS.md`, `SKILL.md`, `skills/`; variavel `AGENTS_SENHA` |
| 1.4 Pasta privada fora do Git | Candidato sem caminho privado | [maquina*] | Qualquer caminho privado no candidato | `BACKUP_LOCAL_NO_GIT`, `CAMINHO_NAO_PERMITIDO` |
| 1.5 Arquivo novo previsto e no destino certo | Gate de arquivo novo de `analisar`; destino por `documentacao` | [maquina*] formato e destino; a necessidade e [leitura] | Arquivo novo sem consumidor real ou fora do gate; diretorio vazio | `DOCUMENTO_NOVO_SEM_FORMATO`, `DOCUMENTO_NOVO_SEM_CAMPO`, `ARQUIVO_NOVO_SEM_MAPA` |
| 1.6 Sem atalho proibido | Historico de comandos e do Git | [leitura] | Pular guarda, amend, force, reset destrutivo, perda de trabalho alheio | `git reflog -5`; `--no-verify`; `RASTRO_LIMPO=1` sem justificativa |
| 1.7 Pedidos que o commit leva | Resumo do candidato e corpo do commit contra as fichas citadas (`fila-de-pedidos`) | [maquina*] numero com ficha; o resto e [leitura] | Numero sem ficha; ficha sem Evidencia; pedidos de telas diferentes no mesmo commit; arquivo com parte feita e parte por fazer | `git diff --cached --stat`; verificador "numero com ficha" no `commit-msg` (previsto; hoje leitura) |
| 1.8 Dados simulados fora do Git e do pacote | [Protocolo de dados](#fiscalizacao-de-dados-no-git-e-no-deploy): indice, historico novo, arvore completa, contexto/artefato | [maquina*] onde instrumentado; classificacao e [leitura] | Registro demonstrativo, dump/volume/exportacao, gerador no artefato final ou prova ausente; `.gitignore` sozinho nao libera | Comandos declarados no perfil tecnico; sem verificador, conferencia manual equivalente |

## 2. Duas IAs

Regra em `duas-ias`.

| Item | (a) Como conferir | (b) | (c) Reprova | Exemplo (Mixupa) |
|---|---|---|---|---|
| 2.1 Registro proprio em cada arquivo do candidato | Registro por arquivo (quem, pedido, estado) | [maquina*] | Arquivo sem registro, com outro escritor ou alterado depois do registro | `lote.js coordenar` com acao `conferir`; `SEM_RESERVA`, `OUTRO_ESCRITOR`, `ARQUIVO_RESERVADO`, `FONTE_MUDOU` |
| 2.2 Impacto na outra IA conferido | Evidencia do registro: diff da outra IA lido e tela recarregada | [declaracao] | Evidencia generica | `INTEGRACAO_NAO_CONFERIDA` aceita qualquer texto |
| 2.3 Trabalho da outra IA mostrado ao responsavel | Estado e diff dos arquivos da tela, com autor; aviso e ok na conversa | [leitura] | Commit que leva linha da outra IA sem ok; trabalho dela sobrescrito | `git status --short`; aviso "na aba X ha trabalho do <outra IA>" |
| 2.4 Arquivo comum com um escritor por vez | Registro do arquivo compartilhado | [maquina*] pelo registro; conflito na mesma linha e [leitura] | Conflito resolvido sem o responsavel | `base.css`, `app.js`; `ARQUIVO_RESERVADO` |
| 2.5 Arquivo de instrucao modificado fora do candidato | Aviso da guarda | [leitura] | Aviso ignorado sem identificar de quem e a mudanca | `AGENTS.md` ou `CLAUDE.md` sujo no disco |
| 2.6 Teste nao vencido | Painel dos arquivos do pedido: teste feito depois da ultima alteracao | [maquina*] | Vencido, sem teste ou alterado sem registro; ensaio de tela sem rota e clique | `lote.js coordenar` com acao `painel`; `ENSAIO_VENCIDO`, `ENSAIO_AUSENTE`, `ALTERADO_SEM_REGISTRO`, `TRABALHO_DE_OUTRA_IA_NAO_APROVADO` |

## 3. Codigo

Regras em `molde-de-modulo`, `mapa-de-linhas`, `construir`, `seguranca` e `leveza`.

| Item | (a) Como conferir | (b) | (c) Reprova | Exemplo (Mixupa) |
|---|---|---|---|---|
| 3.1 Cabecalho do arquivo | Verificador de identificacao | [maquina*] | Arquivo sem cabecalho ou fora do inventario | `IDENTIFICACAO`, `ARQUIVO_SEM_INVENTARIO_COHERENTE` |
| 3.2 Identificacao de cada unidade tocada | Verificador; ler se o texto descreve o que o codigo faz | [maquina*] presenca; o texto e [leitura] | Identificacao colada so para passar; descricao que nao bate com o corpo | `UNIDADE_ALTERADA_SEM_DNA`, `DNA_DE_OUTRA_UNIDADE`, `VINCULO_DOCUMENTAL` |
| 3.3 Acesso ao banco so na camada de persistencia | Verificador e leitura do diff | [maquina*] contagem; outro caminho e [leitura] | Acesso ao banco em tela, acao ou servico | `SQL_FORA_DO_REPOSITORY` |
| 3.4 Remocao sem resto | Busca do nome removido em codigo, rotas e documentos | [maquina*] referencia; codigo antigo empilhado e [leitura] | Codigo substituido que continua no arquivo; referencia ao removido; unidade criada sem consumidor | `php scripts/rastro_do_artefato.php <nome>`; `REFERENCIA_REMOVIDA`, `ROTA_REMOVIDA_COM_REFERENCIA`, `DNA_REMOVIDO_COM_REFERENCIA` |
| 3.5 Permissao propria para aba, configuracao e botao | Manifesto de permissoes e recusa no servidor | [maquina*] manifesto; o resto e [leitura] | Botao ou aba nova sem codigo proprio; acao que nao recusa no servidor; caso negado sem teste | `manifesto_permissoes.php`; `CONTRATO_NOVO_SEM_MANIFESTO` |
| 3.6 Sintaxe | Verificador de sintaxe de cada linguagem do candidato | [maquina*] | Qualquer erro de sintaxe | `node --check`: `JS_COM_ERRO_DE_SINTAXE`; `php -l` so no CI (leitura antes do commit) |
| 3.7 Molde, nomes, segredo e validacao de entrada | Diff completo contra o padrao tecnico do projeto | [leitura] | Segredo no diff; entrada sem validacao no servidor; nome ou pasta fora do molde | `docs/architecture/componentes/sistema.padrao_tecnico.md` |
| 3.8 Resposta de acao alterada | Buscar todos os consumidores da acao ou do contrato compartilhado e conferir cada um | [leitura] | Consumidor nao conferido; campo retirado ou renomeado que alguem ainda le | Busca do nome da action e de `Contratos::chamar` |
| 3.9 Linguagem, arquivo e pasta | Stack liberada, extensao, nome, raiz aprovada, consumidor real; ver "Arquivos, nomes e autorizacoes" | [leitura] | Tecnologia introduzida sem decisao; copia; camada vazia | Padrao tecnico, "Stack por escopo" |
| 3.10 Leveza, so no novo ou alterado | Diff contra a regra de `leveza`; peso dos arquivos | [maquina*] `select *` e peso; o resto e [leitura] | Lista nova sem paginacao no servidor e sem total; `select *` em linha nova; leitura de banco em laco; arquivo novo acima do peso ou antigo que cresceu acima dele; aba nova que busca dado ao abrir a tela; filtro novo sem citar o indice | `SELECT_ASTERISCO`, `ARQUIVO_NOVO_ACIMA_DO_PESO` |
| 3.11 Mapa do mobile | Arquivos do candidato contra as linhas do mapa do mobile (`offline-app`); busca do campo alterado nas outras linguagens | [maquina*] mapa parcial; o resto e [leitura] | Arquivo de uma linha do mapa alterado sem os outros e sem pedido de continuacao citado; copia nova de regra sem linha; chave ou tabela local nova sem escopo de usuario e empresa e sem "quando apaga" | `git diff --cached --name-only`; `MAPA_MOBILE_PARCIAL` (previsto) |

## 4. Banco

Regra em `banco-de-dados`.

| Item | (a) Como conferir | (b) | (c) Reprova | Exemplo (Mixupa) |
|---|---|---|---|---|
| 4.1 Formato da migration | Verificador de formato | [maquina*] | Formato recusado, numero repetido, sem rollback | `php scripts/aplicar_migration.php --conferir-pasta`; `MIGRATION_NOVA_SEM_CABECALHO` |
| 4.2 Rotina nova documentada | Verificador | [maquina*] | Rotina sem mapa | `SQL_ROTINA_NOVA_SEM_MAPA` |
| 4.3 Onde foi aplicada | Saida do aplicador: pendentes e conferencias | [leitura] | Codigo publicado que depende de migration pendente no banco oficial | `scripts/aplicar_migration.ps1 -Arquivo pendentes` (0 = nenhuma, 7 = ha pendente) |
| 4.4 Rollback real | Bloco de desfazer e ensaio no banco local | [leitura] | Rollback que nao desfaz o que a migration cria, ou nao ensaiado | Ensaio em `mixupa-proto-db` |
| 4.5 Estado no documento de dados | Documento de dados contra a saida do aplicador | [leitura] | "Aplicado" escrito sem a saida do aplicador | `docs/modulos/<dono>/dados/` |
| 4.6 Isolamento e publicacao sem exemplos | Identidade efetiva do banco/volume, guardas do gerador e [pos-deploy](#fiscalizacao-de-dados-no-git-e-no-deploy) | [maquina*] guardas/consultas declaradas; identidade e [leitura] | Previa no oficial, seed de demonstracao no start/migration/deploy, registros de ensaio no real ou prova obrigatoria ausente | Consulta de proveniencia somente leitura e revisao/digest realmente ativo |

## 5. Teste

Como testar: `verificar`. Aqui o fiscal confere a prova.

| Item | (a) Como conferir | (b) | (c) Reprova | Exemplo (Mixupa) |
|---|---|---|---|---|
| 5.1 Qual teste rodou, sobre qual revisao | Comando exato, saida e revisao testada | [declaracao] | PASSOU sem saida do comando; teste rodado antes da ultima alteracao do arquivo | `php tests/<arquivo>`; `FECHAMENTO_SEM_RESULTADO` aceita "PASSOU" escrito |
| 5.2 Cada acao da tela tocada | Clicar, ver o efeito descrito no documento da tela, recarregar e ver que ficou; cancelar e ver que nao gravou; reflexo nas telas consumidoras | [leitura] | Botao, campo ou link que nao faz nada (ou conecta ou sai, com aviso ao responsavel); prova so por aviso de sucesso, print ou simulacao; gravacao sem releitura | Tela aberta na 8080 |
| 5.3 Cancelar, recusa e permissao negada, onde o contrato exigir | Provocar a condicao e ver o resultado | [leitura] | Regra "se X entao Y" sem X provocado | |
| 5.4 Dados de ensaio temporarios limpos | Identificadores proprios removidos ou rollback confirmado; base demonstrativa persistente preservada conforme `banco-de-dados` | [leitura] | Residuo temporario alem do limite; dado alheio ou exemplo confirmado apagado sem ordem | Separar ensaio descartavel dos exemplos locais mantidos para revisao |
| 5.5 Teste novo entrou na rotina automatica | Lista de testes da rotina | [leitura] | Teste novo fora da lista | `.github/workflows/ci.yml` |
| 5.6 Offline exercitado | Ambiente local com a rede desligada: executar a acao que grava offline, tocar duas vezes, ver "pendente de envio" e UMA entrada na fila local; fechar e reabrir; religar; conferir UMA gravacao no banco e a fila vazia; repetir o envio e ver que nao duplicou; abrir tela so online e ver a mensagem de indisponivel | [leitura] | Sucesso sem gravacao local; prova so por tela, sem mostrar fila e banco; duplicidade; tela so online que simula dado; carregamento sem fim | Acao `offline_grava`, tela `so_online` |
| 5.7 Atualizacao sem lixo | Conferir caches/chaves contra mapa e recuperacao; nao recarregar formulario ativo. Preservar IDs/conteudo/estados da fila; consulta de versao ausente nao bloqueia por si capacidade offline autorizada, mas concessao/seguranca valem. Fila antiga tem caminho autenticado compativel ou reconciliacao; falha conserva dados | [leitura] | Descarte de pendencia, retry eterno de recusa definitiva ou promessa de capacidade nao provada | KDS |
| 5.8 Login e protocolo offline | Executar cenarios AUTH e recibos/conflitos de `desempenho-mobile` no perfil adotado | [leitura] | Primeiro login preparado depende da rede; senha em claro; ACK de recebimento tratado como aplicacao; geracao antiga sobrescreve nova; fechamento perde evidencia | Contrato offline e matriz por destino |

Sem aparelho fisico, 5.6 e 5.7 no aparelho ficam NAO_EXECUTADO; nunca "funciona no celular". Estagios no laudo: os de `offline-app`.

## 6. Documentacao

Regra em `documentacao` e `mapa-de-linhas`.

| Item | (a) Como conferir | (b) | (c) Reprova | Exemplo (Mixupa) |
|---|---|---|---|---|
| 6.1 Fechamento cobre todo arquivo do candidato | Bloco de fechamento do lote | [maquina*] forma; o conteudo e [declaracao] | Evidencia que nao corresponde ao que foi executado | `FECHAMENTO_AUSENTE`, `FECHAMENTO_INCOMPLETO`, `FECHAMENTO_REVISAO_DIVERGENTE` |
| 6.2 Inventario | Verificador | [maquina*] | Arquivo ou identificacao fora do inventario | `ARQUIVO_SEM_INVENTARIO`, `INVENTARIO_ID_DUPLICADO` |
| 6.3 Mapa cita a identificacao; citacao aponta para algo que existe | Verificador | [maquina*] | Ponteiro quebrado | `MAPA_SEM_IDENTIDADE`, `CITACAO` |
| 6.4 Mapa de linhas | Mapa dos arquivos da tela e do candidato | [maquina*]; aviso de bloco grande e [leitura] | Trecho tocado sem 100% de cobertura; arquivo pior que antes; divida aumentada ou arquivo incluido na lista de divida | `node scripts/documentacao/faixas.js mapa <arquivos>`; `LINHA_SEM_IDENTIDADE`, `DIVIDA_DE_LINHAS_AUMENTOU` |
| 6.5 Documento da tela e de dados descrevem o comportamento novo | Ler o documento dono contra o diff | [leitura] | Regra antiga ainda vigente; tarefa aberta dentro do documento da tela; decisao que so existe no chat | `TELA.md` |
| 6.6 Historico de entregas | Entrada com quem, commits, fez, conferiu, falta e desfazer | [maquina*] limite; a entrada e [leitura] | Entrega sem entrada | `HISTORICO_ACIMA_DO_LIMITE` |
| 6.7 Pendencia de prototipo | Marcas de "falta publicar" contra o que foi publicado (`prototipo-real`) | [leitura] | Marca retirada antes de publicar; falha do conferidor ignorada | `node scripts/prototipo/conferir.js --resumo` |
| 6.8 Arquivo temporario | Pasta de trabalho, candidato e ciclo de retencao | [leitura] | Temporario descartavel publicado; prova unica apagada; trabalho aberto removido para aparentar limpeza | |
| 6.9 Rastreabilidade de toda escrita | Varredura abaixo: diff/lista real contra sumario, donos, unidades e entregas | [maquina*] cobertura/links se instrumentados; conteudo e [leitura] | Arquivo/unidade alterado sem dono ou entrega; link quebrado; remocao/renomeacao sem rastro; omissao escondida como NAO_SE_APLICA | Mapa e comandos do projeto |
| 6.10 Revisoes, diff, commit e PR | Marcos de salvar-no-git, endpoints reais e links de ida/volta | [leitura] | SHA/PR inventado; diff diferente do revisado; branch mutavel como prova fixa; PR integrada sem confirmacao; etapa futura marcada PASSOU | Git/plataforma e registro existente |

## 7. Visual

Regras em `tipos-de-tela`, `medir-tela` e `interface`.

| Item | (a) Como conferir | (b) | (c) Reprova | Exemplo (Mixupa) |
|---|---|---|---|---|
| 7.1 Pecas pelo catalogo | Catalogo visual do projeto contra a tela aberta no ambiente local | [leitura] | Peca com forma diferente da linha do catalogo sem excecao registrada; copia visual que nao usa a peca do tema | `docs/architecture/componentes/sistema.padrao_visual.md`, "Mapa rapido" |
| 7.2 Nenhuma cor solta nem estilo de aba ou botao no CSS do modulo | Linhas adicionadas de CSS de modulo | [maquina*] | Cor nova fora do tema | `COR_SOLTA_NO_MODULO` |
| 7.3 Tela inteira conferida e proposta completa | Cobertura, esperado/observado, fonte/revisao, DE/PARA, consumidores/documentos, riscos e verificacao; decisao pertinente ou autorizacao ja existente | [leitura] | Cobertura omitida; divergencia so contada sem proposta; reforma fora do alcance; conformidade alegada sem prova | `medir-tela` |
| 7.4 Tela repassada pelo fiscal | Tela aberta pelo proprio fiscal, peca por peca, desktop e celular | [leitura] | Aviso de conclusao sem esse repasse | 8080 |
| 7.5 Ok do responsavel | Pergunta enviada e resposta original, ligadas a mesma revisao | [leitura] | Silencio tratado como aceite; mudanca de estrutura visual sem pedido | `Estrutura-visual: sim` com pedido "nenhum" |
| 7.6 Padrao novo gravado no catalogo | Catalogo e a resposta a "gravo como padrao?" | [leitura] | Peca que virou padrao sem a resposta; peca aprovada que nao foi gravada | |

## 8. Pedido

Regra em `fila-de-pedidos`.

| Item | (a) Como conferir | (b) | (c) Reprova | Exemplo (Mixupa) |
|---|---|---|---|---|
| 8.1 Ficha do pedido | Fila e documento dono | [leitura] | Commit cujo pedido nao corresponde a ficha nem a conversa | `backup/temp/pedidos-tela.md` |
| 8.2 Estado do pedido | Ficha confrontada ponto por ponto com o diff: esperado, observado, evidencia | [leitura] | Item entregue em parte marcado como concluido; parcial sem feito, falta e proximo passo | |
| 8.3 Pedido nao some | Fila antes/depois e origem da decisao | [leitura] | Retirada sem aceite/marco exigidos ou sem cancelamento/substituicao autorizados; proveniencia perdida | |
| 8.4 Encerramento pelo marco exigido | Push e integracao/publicacao quando fizerem parte do alcance; proveniencia preservada | [maquina*] se instrumentado; resultado e [leitura] | Ficha encerrada antes do ultimo marco exigido; prova unica apagada; push confundido com merge/deploy | `node scripts/documentacao/lote.js encerrar`; `PUSH_NAO_CONFIRMADO`; `/health.php` |
| 8.5 Perguntas e decisoes de todo o lote | Criterio aplicavel, pergunta enviada ou ordem previa, original/resposta, alcance/revisao e resultado | [leitura] | Aprovacao inferida; recusado executado; pergunta obrigatoria omitida; resposta de outra revisao; AUTO usado para commit/push | Fila e fonte protegida; contrato de proveniencia |

## Fiscalizacao de dados no Git e no deploy

Classificar pelo [contrato de isolamento de dados simulados](../../../references/DADOS.md#isolamento-de-dados-simulados), dono `banco-de-dados`. A obrigacao vale para o conteudo completo a enviar/publicar, mesmo que o dado nao esteja no diff deste pedido. Nao confundir receita de geracao, entrada minima de teste e cadastro tecnico aprovado com registro operacional de demonstracao. Revisar origem e consumidores; procurar apenas `mock`, `seed` ou nomes de exemplo nao prova ausencia.

### Antes do commit e do push

Identificar repositorio, remoto/ref de destino, indice candidato e base remota efetivamente consultada. Revisar nomes E conteudos do indice inteiro e de cada commit novo a enviar, incluindo arquivos ja rastreados, binarios, dumps compactados, LFS e dependencias por submodulo quando existirem. Um arquivo adicionado e removido antes do ultimo commit continua no historico do push. Base ausente/divergente exige resolver o alcance; nao presumir intervalo vazio nem usar somente `HEAD` como prova.

Comandos de leitura de apoio, com revisoes/caminhos reais e sem imprimir dados privados: `git status --short`, `git ls-files --stage`, `git diff --cached --name-status`, `git diff --cached`, `git log --name-status BASE..CANDIDATO`, `git ls-tree -r --name-only SHA`, `git show SHA:caminho`. `git check-ignore --no-index -v -- caminho` confere a regra de ignore, nao remove rastreamento nem prova exclusao do build. O fiscal relaciona conteudo, origem e destino; uma busca textual isolada nao encerra a conferencia.

Recusar registros simulados embutidos em JS/PHP/JSON/CSV/SQL, bases populadas e copias em documentacao/fontes de prototipo. Conferir `.gitignore` e a seletividade do indice; nao apagar o arquivo local para tira-lo do Git. Dado ja registrado exige saneamento autorizado, sem reescrever historico por conta propria. Declarar o resultado para o indice e o intervalo exatos; mudanca posterior invalida a prova atingida.

### Antes de promover o deploy

Antes do push que pode publicar, revisar a arvore completa candidata, migrations e chamadas transitivas de build/start/release/jobs, configuracao e destino efetivo. Gerador de demonstracao nao entra no caminho produtivo e nao executa por banco vazio ou fallback; seed tecnico revisado segue seu instrumento proprio. Conferir exclusoes do contexto real, inclusive `.dockerignore` quando usado, COPY/ADD, downloads e assets gerados; um teste realizado so no diff nao basta.

Depois de construir e antes de promover, inspecionar o artefato efetivamente produzido, com digest/hash ligado ao SHA: imagem e suas camadas publicadas, bundles, source maps, public/, arquivos gerados e pacotes incorporados. Excluir registros/dumps/volumes e geradores/fixtures exclusivos de teste da saida de producao. Apagar um dump numa camada posterior nao corrige a camada anterior. Configuracao de build limpa sem inspecao da saida nao e prova do artefato.

Se o build acontece remotamente depois do push, separar os marcos: pre-push fiscaliza fonte/receita; o pipeline real precisa pausar/bloquear a promocao ate o exame do artefato. Sem essa etapa, separar construcao e publicacao pelo mecanismo autorizado existente; sem caminho seguro, bloquear o push que dispara publicacao. Nao instalar/desativar pipeline por inferencia. Citar apenas controle observado e ensaiado; Markdown ou flag de skip nao instala bloqueio.

### Depois do deploy, antes de liberar uso

O fiscal confirma ambiente, SHA e digest efetivamente servidos contra o candidato examinado; identifica a conexao ativa, perfil e banco sem expor credenciais. Conferir inicio/release/migrations e logs pertinentes sem vazar conteudo. Executar consultas SOMENTE LEITURA no banco pelos identificadores/proveniencia/lotes de exemplo declarados, incluindo entidades e anexos relevantes; inspecionar respostas reais e rotas/arquivos publicos para descartar fallback ou fontes demonstrativas. Nao inserir um exemplo em producao para testar a proibicao. Nomes genericos como "Teste" sozinhos nao identificam registros apagaveis.

Comparar com a observacao previa quando disponivel, para separar contaminacao preexistente de introduzida pelo deploy; ambas impedem declarar o alcance limpo. Identidade ou proveniencia nao comprovada, consulta incompleta e destino inacessivel ficam NAO_EXECUTADO, nunca PASSOU. Caso sem banco pode ser NAO_SE_APLICA com motivo comprovado somente para a consulta de banco; Git e artefato continuam aplicaveis. Concluir apenas o alcance efetivamente examinado.

Encontrou dados/gerador indevido ou faltou prova obrigatoria: BLOQUEADO no marco afetado, manter a manutencao/contencao prevista por `prototipo-real`, informar o responsavel e devolver ao construtor. Corrigir ou recuperar pela via ja autorizada; nao apagar registros reais, volumes, backups ou historico para aparentar limpeza. Contaminacao no real gera tratamento proprio com identificacao, preservacao e autorizacao para qualquer remocao. Laudo pre-deploy nao substitui este retorno.

### Evidencia e recusas

Registrar na ficha/historico de deploy existente: etapa, ambiente, base/indice/SHA, digest do artefato, banco/volume por identidade nao secreta, consultas/comandos e saidas sanitizadas, cobertura e limites, achados com origem e resultado. Nao copiar registros ou segredos para logs/PR. Usar PASSOU, FALHOU, NAO_EXECUTADO ou NAO_SE_APLICA por etapa; prova pos-deploy ainda futura fica pendente, sem impedir commit seguro sem publicacao.

No laudo de 10 linhas, os blocos 1 e 4 resumem Git/artefato e banco/pos-deploy, apontando para as evidencias existentes. Sem verificador automatico, fazer leitura/inspecao equivalente e declarar a limitacao; cobertura obrigatoria indisponivel bloqueia a promocao. Automacao adotada deve recusar tambem erro de execucao ou falta de artefato, nunca tratar ausencia de resultado como sucesso.

Cenarios de adocao a ensaiar no ambiente local/CI isolado: arquivo ja rastreado apesar do ignore; dump adicionado e apagado em commits anteriores; registro em fonte de prototipo; gerador chamado indiretamente pelo start; dado em camada/bundle; artefato de SHA diferente; gerador apontado a destino de ensaio nao permitido; recusa de configuracao ausente; repeticao sem sobrescrever; volume preservado ao recriar; seed tecnico legitimo; falta de acesso/prova. Nenhum desses negativos autoriza escrita no banco real. Teste textual deste pacote nao executa tais cenarios nos consumidores.

## Verificadores que mais valem

Sugestao ao projeto: cada um troca um item de leitura por recusa de maquina. O projeto os declara no padrao tecnico; cada verificador novo entra com teste proprio.

| Verificador | O que recusa | Item |
|---|---|---|
| Cor solta | Cor em linha adicionada de CSS de modulo (com excecao para peca "so nesta tela") | 7.2 |
| Sintaxe | Erro de sintaxe nos arquivos do candidato | 3.6 |
| Divida de linhas | Numero de linhas sem identificacao maior que o da revisao anterior (comparar revisao x candidato, nunca o disco) | 6.4 |
| `select *` | `select *` em linha adicionada | 3.10 |
| Peso | Arquivo novo acima do teto; arquivo alterado so avisa | 3.10 |
| Citacao | Ponteiro para arquivo ou secao que nao existe | 6.3 |
| Numero com ficha | Commit que cita pedido sem ficha na fila | 1.7 |
| Especificacao ausente | Tela nova sem especificacao aprovada no documento da tela (`especificar`) | 1.5 |
| Mapa parcial | Linha do mapa do mobile alterada pela metade | 3.11 |
| Isolamento de dados na publicacao | Registros/dumps no indice, historico ou artefato; gerador no caminho produtivo; identidade/prova ausente; consulta pos-deploy com origem de ensaio | 1.8 e 4.6; integrar ao fluxo real e ensaiar antes de declarar bloqueio automatico |

## Formato do laudo

Ate 10 linhas, devolvidas ao coordenador:

```
FISCAL <ia ou "sem fiscal separado"> - candidato <arvore ou SHA> - pedido <numeros> - etapa <ACEITE, COMMIT, PR, INTEGRACAO ou PUBLICACAO>
1 Escopo/autoria: <estado> - <evidencia, dados no Git/artefato por etapa>
2 Duas IAs:       <estado> - <registro, trabalho da outra IA, teste vencido>
3 Codigo:         <estado> - <recusas ou achado com arquivo:linha>
4 Banco:          <estado> - <migration, pendentes, rollback, isolamento/pos-deploy>
5 Teste:          <estado> - <comando, resultado, acoes clicadas>
6 Documentacao:   <estado> - <cobertos/total, lacunas, donos/entrega, diff/commit/PR da etapa>
7 Visual:         <estado> - <N pontos fora, ok do responsavel sim ou nao>
8 Pedido:         <estado> - <decisoes/perguntas/aceites, proveniencia, ultimo marco exigido>
RESULTADO: PRONTO PARA ACEITE | PODE COMMITAR | PR CONFERIDA | INTEGRACAO CONFERIDA | PUBLICACAO CONFERIDA | BLOQUEADO | VOLTA PARA CORRECAO: <motivo>. Maquina: <verificadores rodados, ou "nenhum: tudo leitura">
```

`<estado>` e PASSOU, FALHOU, NAO_EXECUTADO ou NAO_SE_APLICA.

PRONTO PARA ACEITE nao autoriza commit. PODE COMMITAR exige aceites/autorizacoes
aplicaveis, documentos finais e conteudo exato conferidos. Falta de autorizacao
de publicacao pode bloquear essa etapa sem transformar validacao tecnica em
FALHOU; indicar a condicao concreta. Laudo de ACEITE e prova reutilizavel apenas
no que nao mudou, nunca liberacao antecipada do COMMIT. PR/INTEGRACAO/PUBLICACAO
CONFERIDA descreve somente a etapa comprovada, sem conceder autorizacao ou
substituir checks/revisoes exigidos pelo repositorio.

## Conferencia obrigatoria do fiscal

- Ler o diff completo, os arquivos novos nao rastreados e os donos e consumidores atingidos. Confrontar o pedido e todas as exigencias das skills usadas com o candidato real; nao parar em "funciona" nem confiar no resumo do construtor.
- Consultar por conta propria as fontes/revisoes e trechos aplicaveis pela [leitura dirigida](../../analisar/references/detalhes.md#leitura-dirigida). Conferir consulta anterior a escrita; omissao leva a revisao/correcao real, sem inventar evidencia retroativa.
- Reconciliar determinacoes, codigo, consumidores e documentos finais pela [manutencao do conhecimento](../../../references/DOCUMENTACAO.md#manutencao-e-limpeza-do-conhecimento-vigente). Apos consolidacao documental/aceite, conferir o delta e identificar o candidato completo; alteracao posterior invalida a prova atingida e volta a esta conferencia antes do commit.
- Executar a [varredura de rastreabilidade e decisoes](#varredura-de-rastreabilidade-e-decisoes) em todo o lote e no marco atual, sem exigir PR/commit futuros nem aceitar cadastro vazio como prova.
- Executar a [fiscalizacao de dados no Git e no deploy](#fiscalizacao-de-dados-no-git-e-no-deploy) nos marcos pertinentes; conteudo fora do diff tambem pode bloquear a publicacao.
- Proposta de divergencia visual/documental cobre locais, esperado/observado, fonte, DE/PARA, consumidores/documentos, risco e verificacao. Corrigir o alcance autorizado; achado independente fora dele permanece explicito, sem reprovar ajuste independente nem afirmar tela inteira conforme.
- Tela ou regra substituida: conferir a revisao de fato servida, a continuidade depois de reabrir e reiniciar, o de-para e os restos; confirmar o estagio autorizado antes de retirar a anterior (`prototipo-real`).
- Aceite visual: conferir a pergunta de fato enviada, a resposta original do responsavel e a evidencia da mesma revisao. Status ou resumo do executor nao bastam. Alegacao de aceite sem essa cadeia e FALHOU. Espera registrada com honestidade nao e falha nem aceite: a pendencia fica. APROVADO_AUTO (`fila-de-pedidos`, passo 14) tambem nao e aceite nem falha de 7.5 e 8.3: conferir modo ligado no alcance, evidencia e nada commitado, publicado ou retirado da fila.
- EDICAO_PEQUENA (`medir-tela`): conferir primeiro se cumpre todas as condicoes e tem prova; dispensa de pergunta previa nao e aceite.
- Recorte visual, mesmo de um campo: seguir do identificador ate o token ou componente de fato carregado. Aparencia igual obtida por copia, cor ou medida local, ou override sem pedido, e FALHOU. Cada suposta excecao e comparada com a instrucao original do responsavel.

| Efeito | O fiscal confronta |
|---|---|
| Troca de modelo ou economia alegada | Selecao e ganho de fato observados (`economia-de-tokens`); texto nao prova |
| Linguagem e arquivo | Stack liberada, extensao, nome, estrutura interna, finalidade e consumidor real |
| Pastas e modulo | Raiz aprovada, fronteiras e contratos, reutilizacao, sem copia nem camada vazia (`molde-de-modulo`) |
| Abertura e resposta de app | Amostras no aparelho, volume e rede do contrato (`desempenho-mobile`); nota, print ou build nao provam velocidade |
| Offline e atualizacao | Gravacao local e fila, sem duplicar, conflito e retomada, ativacao e rollback ensaiados; publicar a web nao atualiza app instalado (`offline-app`) |
| Documentacao | Documento dono atualizado junto do codigo, links certos, nenhuma regra contraditoria ou duplicada |
| Interface | Catalogo, composicao, medidas, estados, desktop e celular, efeito indireto em outras telas |
| Paridade | A mesma peca nas telas tocadas e nas vizinhas tem a mesma forma; um icone por significado |
| Cobertura e aceite | Consumidores de fato conferidos, evidencias de teste e aceite, pendencias preservadas |

Decisao para cada diferenca visual:

| Evidencia encontrada | Resultado naquele ponto |
|---|---|
| Excecao registrada com os tres vinculos (catalogo, marca no codigo, linha na tela) | PASSOU so se a diferenca observada e a autorizada; o resto segue o padrao. Faltando um vinculo, FALHOU |
| Variante aprovada ou configuracao permitida | PASSOU so dentro da condicao de uso prevista |
| Desvio sem cobertura de peca aprovada | FALHOU; corrigir no alcance. Nao mudar a referencia para aceitar o desvio |
| Peca so observada, a definir ou de origem incerta | Registrar a diferenca e devolver ao coordenador a decisao que falta; nao presumir excecao nem padrao |
| Peca proposta sem promocao decidida | Nao certificar como padrao; proposta recusada nao volta como padrao |

Falha corrigivel volta ao construtor com criterio, local e correcao; o fiscal confere o corrigido e o efeito nas dependencias. Impedimento: declarar entrega parcial ou bloqueada e o ponto concreto.

## Varredura de rastreabilidade e decisoes

1. Derivar o universo do pedido, Git e fontes, independentemente da lista do construtor: arquivos criados, alterados, removidos e renomeados, indice/disco e novos nao rastreados; incluir texto, skills, configuracao, testes, assets, visual e banco. Distinguir candidato, trabalho alheio e exclusoes justificadas. Na PR, conferir todos os commits/arquivos contra base/head efetivos. Sem acesso a parte do universo, declarar cobertura limitada.
2. Confrontar cada arquivo e unidade atingidos com o [contrato comum](../../../references/DOCUMENTACAO.md#contrato-comum-de-escrita-e-rastreabilidade). Conferir ida/volta entre sumario, dono/ancora, identidade, fonte atual, consumidores e entrega; trechos sem DNA funcional usam identidade documental/tecnica real. Linhas atuais sao calculadas; evidencia historica fixa SHA/caminho/trecho. Renomeacao/retirada preserva DE/PARA e origem recuperavel.
3. Registrar cobertura no mecanismo existente do lote: caminho/unidade ou agrupamento enumerado -> dono/ID -> decisao/pedido -> revisao/diff/entrega -> estado e lacuna. Agrupar somente unidades com mesmos dono, decisao e tratamento; conferir cobertura contra a lista real, sem amostrar e chamar de integral. Detalhes ficam nesse mecanismo; laudo curto traz cobertos/total e impedimentos. Nao criar certificado ou cadastro paralelo.
4. Conferir cada decisao exigida por escopo, especificacao, visual, dados, seguranca, remocao, padrao, arquivo protegido e entrega contra a [proveniencia da fila](../../fila-de-pedidos/references/detalhes.md#proveniencia-das-decisoes-e-retencao): criterio que exige pergunta, envio real OU ordem previa suficiente, resposta original, decisor/momento, alcance/revisao e resultado. Nao refazer pergunta ja resolvida. Recusa/ajuste/adiamento pendentes nao viram aceite; APROVADO_AUTO conserva seus limites. Pergunta obrigatoria omitida ou aprovacao alegada sem prova reprova; espera honesta fica pendente e bloqueia somente a etapa dependente.
5. Conferir [rastreabilidade e historia](../../../references/DOCUMENTACAO.md#rastreabilidade-dna-issue-pr-e-commit) e [marcos de entrega](../../salvar-no-git/references/detalhes.md#conferencia-por-etapa). Antes do commit, conferir a candidata; depois, o SHA real; na PR, base/head/diff/checks/revisoes; na integracao, resultado efetivo. Nao exigir auto-SHA no conteudo nem aceitar numero previsto. Mensagem/template preenchido nao prova aprovacao, execucao de teste ou correspondencia ao codigo.
6. Antes de encerrar/limpar, conferir ultimo marco exigido e proveniencia duravel acessivel no mecanismo autorizado, sem copiar conversa privada/segredos para Git. Se a fonte necessaria expirar, desaparecer ou ficar inacessivel, registrar NAO_VERIFICADO e preservar a prova existente. Documento vigente guarda regra; historico guarda alteracao/decisao; fila guarda o aberto.
7. Reprovar elo ausente, campo vazio usado como concluido, falsa aprovacao, pendencia ocultada ou evidencia de outra revisao; devolver criterio/local/correcao ao executor. Atualizacao do candidato invalida apenas as provas dependentes. Corrigir e reconferir antes do marco, sem nova auditoria global para alteracao local; lacunas legadas fora do alcance ficam encaminhadas e limitam a alegacao de cobertura.

## Arquivos, nomes e autorizacoes

- Reconciliar cada arquivo criado, alterado, removido ou renomeado e os novos nao rastreados do trabalho. Arquivo novo sem previsao exige a autorizacao especifica anterior a criacao; nunca presumir autorizacao retroativa (`analisar`).
- Codigo criado ou separado: tamanho e responsabilidade dentro do limite do projeto, fonte legivel, consumidor e ordem de carregamento reais, identificacao junto do trecho e preservada ao mover (`mapa-de-linhas`).
- Contagem e marcador nao provam funcao nem autorizam apagar legado ou mudar layout.
- Instalacao ou migracao do padrao: AGENTS sem catalogo duplicado, nenhuma protecao local perdida, links de destino validos (`iniciar-projeto`). Mudar o arquivo nao prova que a sessao carregou a versao nova.

## Cobertura integral da tela por dominio

- Em toda passagem por tela, conferir a cobertura que `analisar` exige, inclusive o que ja existia fora do diff. Derivar por conta propria o universo de locais, funcoes, estados e contratos.
- Confrontar o que existe, o que deveria existir e o que continua desconhecido. Funcao ausente so vira requisito com fonte vigente, nao por preferencia do fiscal.
- Conferir separadamente descoberta, aplicabilidade, implementacao e prova; revalidar prova herdada quando a fonte mudou.
- Reprovar dominio omitido, NAO_SE_APLICA sem fundamento e conclusao sem evidencia.
- Achado fora do diff nao some e nao autoriza reforma global: vai ao laudo com local, esperado, observado e proposta.
- Resultado do ajuste, cobertura da tela e conformidade sao tres conclusoes separadas.

## Cobertura do inventario de desempenho

- Pagina web ou mobile: aplicar a [conferencia do inventario](../../desempenho-mobile/references/medicao-aceite.md#conferencia-do-inventario), derivando a cobertura por conta propria.
- Conferir consulta anterior a escrita, justificativa de aplicabilidade, implementacao, resultado e limite por item.
- Reprovar omissao, nao aplicabilidade sem fundamento e "tela otimizada" com cobertura parcial.
- Inventario completo, conformidade do recorte e desempenho medido sao coisas separadas. Regra do dia a dia: `leveza` (item 3.10).

## Cobertura do mapa visual e dos estados

- Confrontar o mapa visual da tela, o catalogo, o pedido, o diff e as fontes de fato carregadas (`medir-tela`, `tipos-de-tela`).
- A consulta ao catalogo vem antes da escrita: link ou declaracao acrescentados depois de construir nao provam a etapa e o requisito fica FALHOU.
- Todos os grupos da tela sao conferidos em cada passagem, inclusive fora do diff. Grupo omitido e FALHOU; sem acesso ou dados e NAO_EXECUTADO, nao "ausente".
- Sem referencia: conferir a proposta, a pergunta e a resposta (`interface`). Reprovar composicao inventada havendo equivalente aprovado.
- Para cada item: peca e variante, estado, esperado na fonte aprovada, observado, resultado. Mesma classe, identificador escrito ou import isolado nao provam uso da peca. Campo ou modal compartilhado inclui validacao e retorno, nao so a casca.
- Exercitar os estados que se aplicam: menu aberto e fechado, expansao, troca e quebra de abas, foco e fechamento, conteudo longo, carregando, vazio e erro.
- "Tela inteira padronizada" exige mapa e evidencia de todo o alcance. Revisar dois controles permite concluir so sobre eles.
- Arquivo de evidencia escrito pelo executor nao prova que o cenario rodou.

## Conferencia da composicao e das medidas

- Confrontar a matriz e as medidas da tela (`medir-tela`) com a fonte aprovada, o diff e a tela renderizada: regioes, centro e ancoras, condicoes de quebra, distancias, tipografia, densidade e estados.
- Registrar esperado e origem, observado, condicoes e diferenca. Mesmo token ou classe nao basta se um override muda o resultado.
- Pedido so de largura preserva o resto e exercita a quebra prevista.
- Print sem fonte e escala nao certifica medida; sem renderizacao fica NAO_EXECUTADO.
- Definicao salva e ainda nao construida nao reprova; reprova a alegacao de implementacao ou aceite sem evidencia.
- Desvio antigo fora do alcance vai ao laudo com local e evidencia e nao e confundido com excecao aprovada.

## Referencias, qualidade e heranca do design

- Confrontar o [metodo de design](../../interface/references/design-metodo.md) com a fonte consultada, a decisao registrada e o resultado: adequacao ao perfil, hierarquia, tipografia e ritmo, identidade, composicao, responsividade e acesso, movimento e velocidade, conteudo e estados.
- Lista de links ou nome de skill nao prova pesquisa nem qualidade. Estetica de site aplicada a sistema sem adequacao falha.
- Antes de encerrar: peca equivalente reutiliza o componente aprovado; peca nova escolhida ficou gravada no catalogo unico; o proximo uso tem regra de selecao clara. Candidato sem aceite nao vira heranca.
- Integracao alegada (fonte de design, MCP): provar configuracao, ferramenta descoberta e consulta executada em cada cliente. Sem prova, declarar o limite e o caminho alternativo usado; ler documento nao prova ferramenta ativa.
