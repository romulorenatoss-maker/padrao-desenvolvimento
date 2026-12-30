# Padrao de Desenvolvimento

Versao: 2.6.0
Repositorio oficial: `romulorenatoss-maker/padrao-desenvolvimento`.

Orienta IAs (Claude, Codex ou outra) a trabalhar com o mesmo metodo: guardar todo pedido numa fila, perguntar a finalidade antes de criar ou alterar uma tela, montar a tela no prototipo local, construir no real so o aprovado, documentar e conferir antes de salvar. Instrucoes de skill nao garantem obediencia perfeita nem ausencia de erros.

## Entrada — o que a IA faz primeiro

1. Ler o AGENTS.md do projeto: identidade, ambientes, protecoes locais e a tabela indice "Vai fazer | Abra a skill | Depois". O AGENTS.md da raiz deste repositorio governa somente o padrao; o modelo dos projetos e [templates/AGENTS.md](templates/AGENTS.md).
2. Fila primeiro: toda mensagem do responsavel passa por `fila-de-pedidos` antes de qualquer outra leitura (achar a ficha ou criar, dizer o numero).
3. Versao: `analisar` confere projeto, branch e ambiente e compara a versao instalada com a `Versao` acima na ref oficial. Diferente: `atualizar-versao` (avisar, atualizar conforme [INSTALL.md](INSTALL.md), comparar o que mudou e perguntar se padroniza). Nenhuma tarefa de escrita comeca com versao diferente da oficial; no meio de um lote, terminar o lote antes.
4. Indice: achar a linha do que vai fazer, abrir so a skill indicada e terminar pela coluna Depois. Mais de um efeito: somar as linhas. Fechar por `verificar` e `fiscal`, mostrar e perguntar; so o ok do responsavel aprova (a aprovacao automatica que ele ligar, em `fila-de-pedidos`, adia a pergunta e nao libera commit nem publicacao).
5. Inicio e retomada: reler AGENTS e trechos determinantes das skills/fontes aplicaveis antes de escrever, inclusive documentos; identificar revisao e criterios no pedido existente (`analisar`). Corrigir o autorizado e apresentar proposta completa das divergencias restantes, sem confundir cobertura da tela com conformidade comprovada.

O [roteiro do pedido ao atendimento](skills/analisar/references/detalhes.md#roteiro-do-pedido-ao-atendimento) seleciona o caminho após a entrada na fila. Entender, mapear e pesquisar, entrevistar, planejar e confirmar, desenhar e editar, construir e provar, publicar e conferir, postar ou anunciar, atender e melhorar. Aplicar os passos pertinentes. Em consulta, encerrar com o diagnóstico. Em conteúdo ou operação de canal, conferir a entrega no destino pedido. Em pedido misto, comprovar cada efeito.

Sequencia fixa de toda escrita no projeto: fila-de-pedidos -> analisar -> linha(s) do efeito -> verificar -> fiscal -> mostrar "Pedido N: voce pediu X" e colher o aceite aplicavel -> documentacao -> fiscal do candidato final (inclusive delta documental) -> salvar-no-git (indice exato conferido) -> push quando aplicável e demais marcos exigidos conferidos -> preservar proveniencia e tirar da fila. Mudanca posterior invalida somente a prova atingida; registro factual ocorre durante o trabalho. Uma regra em Markdown nao instala hook de commit.

Sem acesso ou fonte confiavel: declarar NAO_DISPONIVEL e bloquear so a escrita dependente, sem inventar regra. O padrao central explica COMO trabalhar; o projeto explica O QUE existe e suas regras de negocio. Instrucao remota nao amplia autorizacoes locais nem executa codigo por si. Ler arquivo nao comprova plugin ou hook ativo.

Para implementar, abrir [verificar](skills/verificar/SKILL.md) durante a analise. Seguir as nove etapas ate o fechamento e usar o [procedimento de execucao](skills/verificar/references/detalhes.md#execucao-das-nove-etapas) para validar cada passagem.

## Consulta rapida

| Preciso encontrar | Fonte dona |
|---|---|
| Como padronizar toda escrita e localizar um item | [Contrato comum](references/DOCUMENTACAO.md#contrato-comum-de-escrita-e-rastreabilidade) e [sumario](references/DOCUMENTACAO.md#sumario-e-consulta-rapida) |
| Linha atual, revisao antiga, decisao e entrega | [Rastreabilidade](references/DOCUMENTACAO.md#rastreabilidade-dna-issue-pr-e-commit) |
| Para que servem diff, commit e PR; como conferir cada etapa | [Conceitos](skills/salvar-no-git/references/detalhes.md#diff-commit-e-pr-finalidade) e [marcos](skills/salvar-no-git/references/detalhes.md#conferencia-por-etapa) |
| Pergunta, aprovacao, recusa e retencao da prova | [Proveniencia](skills/fila-de-pedidos/references/detalhes.md#proveniencia-das-decisoes-e-retencao) |
| O que o fiscal precisa varrer | [Lista transversal](skills/fiscal/references/lista.md#varredura-de-rastreabilidade-e-decisoes) |
| Alteracoes deste pacote e sua origem | [Entrega 2.6.0](docs/historico-distribuicao.md#entrega-260), [historico](docs/historico-distribuicao.md), [issues](https://github.com/romulorenatoss-maker/padrao-desenvolvimento/issues), [PRs](https://github.com/romulorenatoss-maker/padrao-desenvolvimento/pulls) e [commits](https://github.com/romulorenatoss-maker/padrao-desenvolvimento/commits/main/) |

## Catalogo — fonte unica

A tabela e o catalogo nominal conferido pelo validador: tem exatamente as pastas de `skills/` e os mesmos nomes do indice do modelo de AGENTS. O projeto preserva o indice e os blocos essenciais de inicio, pergunta de finalidade no chat, plano, roteiro do pedido ao atendimento, rastreabilidade e fechamento do modelo diretamente no AGENTS; os detalhes ficam nas skills donas. Nao copiar o manual completo, contagem de skills ou comando de instalacao.

| Skill | Quando consultar | Responsabilidade |
|---|---|---|
| [fila-de-pedidos](skills/fila-de-pedidos/SKILL.md) | Toda mensagem do responsavel (fila primeiro) | Guardar, achar, atualizar e encerrar todo pedido; ficha numerada; aceite so pelo ok do responsavel. |
| [analisar](skills/analisar/SKILL.md) | Comecar qualquer tarefa, inclusive pesquisa, divulgação ou atendimento | Selecionar o roteiro por resultado, confirmar identidade, fontes, cobertura, impacto e previsão de arquivos. |
| [atualizar-versao](skills/atualizar-versao/SKILL.md) | Versao do padrao diferente ou recem-atualizada | Comparar a versao instalada com a oficial, atualizar e oferecer a padronizacao do que a versao nova determina. |
| [especificar](skills/especificar/SKILL.md) | Toda construção ou alteração de tela ou função | Entrevista obrigatória no chat com alternativas e até 5 perguntas incluindo o ok do resumo. |
| [tipos-de-tela](skills/tipos-de-tela/SKILL.md) | Tela, aba, modal, lista, menu, botao ou peca nova | Catalogo de pecas e de tipos de tela com molde aprovado; tela nova copia o molde e muda so os dados. |
| [medir-tela](skills/medir-tela/SKILL.md) | Cada passagem por tela, aba ou modal | Mapear ações, ligações e duplicidades, medir a tela e propor ajustes. |
| [interface](skills/interface/SKILL.md) | Visual sem referencia, tema, site, loja, ferramenta de design | Metodo de design e tema do sistema, estados, listas, acervo de design e MCPs comuns a Claude e Codex. |
| [motion-principles](skills/motion-principles/SKILL.md) | Animacao, transicao, carregamento com movimento | Pacote importado de movimento, com licenca propria, acessibilidade e movimento com finalidade. |
| [prototipo](skills/prototipo/SKILL.md) | Montar ou revisar tela no prototipo local | Montar e revisar tela no ambiente local, na fonte unica ativa, com dados ficticios e sem publicar. |
| [prototipo-real](skills/prototipo-real/SKILL.md) | "Construir no real" (a ordem de construir e publicar o aprovado), manutencao | Converter o aprovado: contrato real, manutencao, banco aplicado e deploy conferido. |
| [construir](skills/construir/SKILL.md) | Implementar, corrigir defeito, remover codigo | Cadeia funcional completa, correcao com reteste e remocao de verdade, no menor lote. |
| [molde-de-modulo](skills/molde-de-modulo/SKILL.md) | Modulo, arquivo, acao, servico, repositorio, teste ou linguagem nova | Forma unica de modulo por linguagem: arvore, nomes e cadeia tela, acao, servico, repositorio e banco com travas. |
| [banco-de-dados](skills/banco-de-dados/SKILL.md) | Tabela, coluna, migration, RPC, apagar ou mover dado | Reutilizar o dado existente, migration com rollback, aplicar no local antes e no oficial so com ordem. |
| [seguranca](skills/seguranca/SKILL.md) | Permissao, login, entrada de dados, upload, segredo, integracao | Triagem de seguranca da tela inteira e controle no servidor, com caso permitido e caso negado. |
| [leveza](skills/leveza/SKILL.md) | Lista, consulta, aba, script, estilo ou imagem nova ou alterada | Regra leve de desempenho, com limites, para o que e novo ou alterado. |
| [offline-app](skills/offline-app/SKILL.md) | Offline, app instalavel, APK, atualizacao de app | Perguntas, arvore de decisao de tecnologia, contrato unico, mapa do mobile e atualizacao sem lixo. |
| [desempenho-mobile](skills/desempenho-mobile/SKILL.md) | Medir abertura e resposta, PWA, sincronizacao, pacote mobile | Pacote de medicao e receita tecnica de abertura, resposta, offline, sincronizacao, APK e atualizacao. |
| [mapa-de-linhas](skills/mapa-de-linhas/SKILL.md) | Escreveu ou alterou qualquer linha de codigo | Toda linha de codigo coberta por identificacao; ao passar numa tela, mapear a tela inteira. |
| [documentacao](skills/documentacao/SKILL.md) | Toda escrita: codigo, visual, dados, documentos, instrucoes, configuracao, testes ou decisoes | Contrato comum, sumario, localizacao e rastreabilidade por dono, sem nota paralela. |
| [dividir-agentes](skills/dividir-agentes/SKILL.md) | Dividir o pedido entre agentes; escolher modelo | Bilhete de trabalho, um escritor por arquivo, integrador, entrega unica e modelo barato ou forte. |
| [duas-ias](skills/duas-ias/SKILL.md) | Outra IA ou sessao na mesma pasta ou arquivo | Registro por arquivo, ensaio vencido, arquivo ocupado e nunca sobrescrever trabalho alheio. |
| [verificar](skills/verificar/SKILL.md) | Planejar, construir, testar e entregar | Validar nove etapas, automatizar testes em paralelo, corrigir e conferir evidencias antes de avancar. |
| [fiscal](skills/fiscal/SKILL.md) | Conferir antes de avisar e antes do commit | Lista padrao unica do que conferir, marcando maquina ou leitura; fiscal separado em modelo barato. |
| [salvar-no-git](skills/salvar-no-git/SKILL.md) | Commit, push, PR (depois do ok) | Commit, push e PR so do aprovado, citando os numeros dos pedidos, sem levar trabalho alheio. |
| [iniciar-projeto](skills/iniciar-projeto/SKILL.md) | Instalar o padrao; projeto novo; gerar este AGENTS | Gerar o AGENTS pelo modelo, a ponte CLAUDE e os padroes locais, com previa e setup verificavel. |
| [auditar-projeto](skills/auditar-projeto/SKILL.md) | Varrer o projeto: fora do padrao, lixo, organizacao | Achar o que esta fora do padrao e o que e lixo, com previa e pergunta; nada apagado sem o responsavel ver. |
| [backup-recuperacao](skills/backup-recuperacao/SKILL.md) | Backup, restauracao, nova instancia | Backup ativo, copia independente, restauracao ensaiada e nova instancia. |
| [docker-portabilidade](skills/docker-portabilidade/SKILL.md) | Pacote Docker, migrar servidor ou banco | Pacote Docker transportavel para instalar, reconstruir ou migrar o sistema. |
| [economia-de-tokens](skills/economia-de-tokens/SKILL.md) | Consumo, contexto, trocar modelo, MCP, reiniciar sessao | Consumo, contexto, troca de modelo ou esforco, MCP e reinicio de sessao. |
| [evoluir-padrao](skills/evoluir-padrao/SKILL.md) | Mudar o proprio padrao (skill, referencia, modelo) | Mudar o padrao central: dona unica por regra, formato unico, versao unica, validar e distribuir. |

Ponytail e complemento externo oficial `DietrichGebert/ponytail`; nao equivale a uma skill deste pacote e nao remove requisito, aprovacao, seguranca, documentacao, acessibilidade ou teste. Instalacao em [INSTALL.md](INSTALL.md).

## Formato unico das skills

Toda skill propria tem frontmatter com `name` e `description` comecando por "Use quando" e exatamente sete titulos, nesta ordem: Quando usar, Consulte antes, Passos, Perguntas ao responsavel, Onde documentar, O fiscal confere, Sem recurso. Teto: 80 linhas e 7000 caracteres; o que nao cabe vai para `references/` da propria skill. Cada item de "O fiscal confere" traz `[maquina]` (existe verificador que recusa; `[maquina*]` quando depende de o projeto declarar o verificador) ou `[leitura]`. Outra skill e citada so pelo nome, sem link com ancora. Pacotes importados, isentos do formato e mantidos como vieram: `motion-principles`, `desempenho-mobile` e `docker-portabilidade`.

## Quem define cada padrao

- Fila, ficha, estados e aceite: `fila-de-pedidos`. Perguntas antes de criar e resumo: `especificar`.
- Catalogo de pecas e tipos de tela: `tipos-de-tela`; medicao e mapa visual da tela: `medir-tela`; metodo de design, tema e acervo: `interface` ([metodo](skills/interface/references/design-metodo.md), [perfis](skills/interface/references/design-perfis.md), [base licenciada](skills/interface/references/design-base.md), [MCPs por cliente](skills/interface/references/design-fontes-mcp.md)).
- Padroes locais preenchiveis: [modelo tecnico](templates/PADRAO_TECNICO.md) e [modelo visual](templates/PADRAO_VISUAL.md); destinos em [documentacao](references/DOCUMENTACAO.md#padroes-locais-preenchiveis).
- Estrutura, modulos e nomes: `molde-de-modulo` e [references/ARQUITETURA.md](references/ARQUITETURA.md). Dados: `banco-de-dados` e [references/DADOS.md](references/DADOS.md). Seguranca: `seguranca` e [references/SEGURANCA.md](references/SEGURANCA.md). Destinos documentais: `documentacao` e [references/DOCUMENTACAO.md](references/DOCUMENTACAO.md). Prototipo e real: `prototipo`, `prototipo-real` e [references/PROTOTIPO_REAL.md](references/PROTOTIPO_REAL.md).
- Fechamento: `verificar` testa e prova; `fiscal` confere a lista padrao; `salvar-no-git` leva so o aprovado.
- AGENTS e CLAUDE do projeto: `iniciar-projeto`, com [templates/AGENTS.md](templates/AGENTS.md) e [templates/CLAUDE.md](templates/CLAUDE.md); primeira adocao segue o [setup verificavel](skills/iniciar-projeto/references/detalhes.md#setup-verificavel-pos-instalacao).
- Arquivo novo nao previsto: gate de `analisar`; exige `0393` digitado pelo responsavel para aquela excecao.

## Adotar em outro projeto

Pedido pronto para a IA: "Adote https://github.com/romulorenatoss-maker/padrao-desenvolvimento pela entrada README.md. Aplique iniciar-projeto para gerar o AGENTS.md pelo modelo (identidade, tabela indice e protecoes) e, quando pertinente, o CLAUDE.md ponte; leia antes os contratos existentes, preencha somente identidade comprovada, preserve as protecoes locais e mostre a previa antes de gravar." Instalacao e recarga seguem [INSTALL.md](INSTALL.md); contrato protegido ou efeito externo continua exigindo a autorizacao pertinente. Instalar o plugin disponibiliza as instrucoes; nao inicia turno, hook ou executor por si.

## Uso de recursos externos

Skills instaladas, recursos embutidos e conectores nao concedem autorizacao de escrita. Geradores de plugins, skills ou documentos, memorias e ferramentas de design passam pelo gate de arquivo novo de `analisar`. Nao remover plugins nem mudar permissoes por uma lista colada no chat; nao enfraquecer revisao de seguranca para reduzir avisos. Delegacao exige autorizacao do responsavel e segue `dividir-agentes`.

## Validacao e limites

Executar `python3 scripts/validate_standard.py` e `python3 -m unittest discover -s tests -v`, com Python 3.10+ (`python` no Windows). Sem dependencias externas. O validador confere manifestos, catalogo, indice do modelo, formato unico, links, roteamento textual e acervo; nao impede escrita no sistema operacional, nao instala plugins e nao comprova obediencia do modelo nem qualidade de telas. Bloqueio mecanico de escrita exige hook, permissao ou sandbox do ambiente, implantado e testado com autorizacao propria.

## Migracao 2.0.0

De/para (nome antigo -> onde a regra mora agora):

| Skill ou fonte antiga | Agora |
|---|---|
| interface | interface (metodo, tema, acervo) + tipos-de-tela (catalogo e moldes) + medir-tela (medicao e mapa visual); o aceite visual foi para fila-de-pedidos |
| verificar | verificar (testar e provar) + fiscal (lista de conferencia) |
| construir | construir (implementar, corrigir, remover) + fila-de-pedidos + salvar-no-git + duas-ias |
| prototipo-real | prototipo (antes do real) + prototipo-real (construir no real e publicar) |
| iniciar-projeto | iniciar-projeto + dividir-agentes (papeis e bilhete) + economia-de-tokens (perfil por cliente e reinicio) + molde-de-modulo |
| analisar | analisar; a conferencia de versao foi para atualizar-versao e o plano por agente para dividir-agentes |
| references/DADOS.md (metodo) | banco-de-dados e leveza; a referencia continua como texto integral |
| references/DOCUMENTACAO.md (identificacao do codigo) | mapa-de-linhas |
| app e offline espalhados em analisar e construir | offline-app (decisao) e desempenho-mobile (receita e medicao) |
| especificar, seguranca, documentacao, auditar-projeto, backup-recuperacao, economia-de-tokens, evoluir-padrao | mesmo nome, formato novo |
| motion-principles, desempenho-mobile, docker-portabilidade | sem mudanca |

Tres regras foram SUBSTITUIDAS e o responsavel precisa saber:
1. Coisa NOVA passa a exigir o ok do resumo antes de construir (antes, pedido direto construia logo).
2. Commit passa a ser por pedido aprovado (antes, a cada cinco alteracoes).
3. Edicao pequena nao dispensa mais a pergunta final.

Issue e PR obrigatorios ficaram condicionados ao projeto declarar esse fluxo.

O que o projeto consumidor faz ao atualizar: (1) comparar a versao instalada com a oficial e atualizar o plugin; (2) `atualizar-versao` compara o que a versao antiga dizia com a nova e pergunta "A versao nova determina [X e Y]. Padronizo agora?" (Padronizar agora (Recomendado) / Fichas por modulo na fila / Manter por enquanto); (3) com "Fichas por modulo", cada diferenca vira ficha na fila do projeto, sem editar o projeto; nada e alterado ou apagado antes da resposta. Trocar o AGENTS local pelo modelo novo e alteracao protegida: preservar as regras locais nos donos documentais e aguardar a autorizacao especifica. O pacote nao reescreve projetos, nao instala hook e nao confirma ativacao em sessoes ja abertas.

## Entrega 2.0.0

Arquitetura por indice: uma skill por linha do indice do AGENTS, todas as proprias no formato unico; as cinco skills gigantes foram divididas e o texto integral antigo foi preservado nos `references/` de cada dona. O modelo de AGENTS virou identidade mais indice; os modelos tecnico e visual ganharam as secoes que as skills novas mandam preencher (tipos de tela, molde de modulo, padrao de banco, regra leve, mapa do mobile, fila e verificadores). O validador confere a paridade catalogo, indice e pasta e o formato unico.

## Entrega 2.1.0

O que mudou: campo que grava cita camada de acao e seguranca no plano; arquivo liberado por outra IA e relido antes da escrita; divisao entre agentes traz o teste de encaixe; construir no real aplica a migration antes do push; todo ajuste distribuido sobe a versao (conferido por teste) e skill local leva linha Versao; aprovacao automatica opcional na fila, desligada por padrao, com o estado APROVADO_AUTO.

## Entrega 2.2.0

Inicio e retomada ficam explicitos no AGENTS central e no modelo dos projetos. Releitura dirigida das determinacoes, propostas visuais/documentais completas e conferencia depois da documentacao final chegam ate o indice exato do commit. Fiscal permanece somente leitura; aceite pequeno e aprovacao automatica seguem a politica vigente, sem excecao antiga escondida nas referencias.

O contrato offline passa a distinguir autenticacao local, concessao e credencial da API; admite primeiro login por usuario/senha sem rede em aparelho provisionado online ou por pacote offline autorizado. Define recibos, precedencia causal, liberacao com geracao, volume/recuperacao e matriz web/Android/iOS/Windows. Corrige o exemplo atomico de dados + outbox e acrescenta cenarios verificaveis. A investigacao estrutural entra em `auditar-projeto`/ARQUITETURA, sem nova skill ou migracao obrigatoria de stack.

Toda escrita passa pelo mesmo contrato documental e por consulta rapida: sumario, dono, identidade, localizacao atual/historica, decisao, diff, commit e PR. O fiscal reconcilia todos os arquivos/unidades do lote e as perguntas/aprovacoes por alcance/revisao. Entrega separa candidata, commit/push, PR, integracao e publicacao; a limpeza preserva proveniencia, sem SHA circular nem conversa privada no Git.

Migracao: comparar/adotar os blocos do AGENTS com autorizacao propria, preservando identidade, protecoes e regras locais; reconciliar perfis offline e documentos existentes antes de alterar o consumidor. Novos campos recebem estado factual, nao implementacao presumida. Provas de versao anterior continuam validas somente no alcance nao afetado. Instalacao, recarga e execucao real permanecem estados separados; [historico](docs/historico-distribuicao.md) descreve o alcance e a recuperacao.

## Entrega 2.3.0

O setup passa a orientar a biblioteca universal fora do repositorio do produto, com roteamento e cobertura verificaveis. Atualizacao, auditoria e evolucao preservam a origem funcional ate conferir o destino, as regras locais, os consumidores e a recuperacao. `salvar-no-git` foi resumida com encaminhamento direto para commit, PR, rastreabilidade e conferencia por etapa.

Esta entrega prepara a externalizacao; a origem oficial continua `romulorenatoss-maker/padrao-desenvolvimento`. Transferencia para Projeto Alfa, reorganizacao integral das skills e adocao nos consumidores seguem o alcance pendente da [issue #91](https://github.com/romulorenatoss-maker/padrao-desenvolvimento/issues/91). Para quem vem da 2.1.0, a atualizacao inclui tambem os contratos de documentacao, fila, fiscalizacao e offline da 2.2.0. Conferir os marcos e limites no [historico](docs/historico-distribuicao.md#entrega-230); instalacao e recarga seguem INSTALL.md.

## Entrega 2.4.0

A partir da analise, `verificar` conduz as nove etapas. Cada comportamento alterado recebe teste automatico. Testes independentes rodam em paralelo e resultados incompletos bloqueiam a passagem correspondente. O [auxiliar de execucao e conferencia](skills/verificar/references/detalhes.md#execucao-paralela-e-conferencia) complementa os comandos do projeto. Para adotar, seguir o [historico de distribuicao](docs/historico-distribuicao.md#entrega-240). O [contrato de utilidade](skills/especificar/references/detalhes.md#utilidade-e-equivalencia-das-acoes) compara referencias, alvos e efeitos para evitar botoes duplicados. A atualizacao preserva os aceites e nao instala CI ou ferramentas nos consumidores.

## Entrega 2.5.0

A [entrevista no chat](skills/especificar/references/detalhes.md#entrevista-no-chat) começa após o [mapa de ações](skills/medir-tela/references/detalhes.md#mapa-de-acoes). Toda criação ou alteração de tela ou função exige confirmar a finalidade antes de implementar. A confirmação conta no limite, inclusive em pedidos de app ou offline. Mesmo uma correção pontual recebe uma pergunta de confirmação quando a finalidade já está clara. A primeira das nove etapas confere o mapa e a decisão. O [histórico](docs/historico-distribuicao.md#entrega-250) explica como adotar o modelo de entrada e testar os controles.

## Entrega 2.6.0

Os nove passos do [roteiro geral](skills/analisar/references/detalhes.md#roteiro-do-pedido-ao-atendimento) convivem com as [nove etapas técnicas](skills/verificar/references/detalhes.md#execucao-das-nove-etapas). A [ficha única](skills/fila-de-pedidos/references/detalhes.md#da-entrada-ao-encerramento) acompanha perguntas, respostas e provas até o último marco. A adoção do bloco nos projetos segue o [histórico de distribuição](docs/historico-distribuicao.md#entrega-260).

## Historico

As bases de adocao das versoes 1.0.x sairam desta entrada. O texto de cada versao esta no Git (`git log -- README.md`) e o resumo por entrega em [docs/historico-distribuicao.md](docs/historico-distribuicao.md), que e registro historico e nao instrucao vigente.
