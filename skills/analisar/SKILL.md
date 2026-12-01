---
name: analisar
description: "Use antes de toda tarefa tecnica: consultar o sumario central e fontes locais, identificar responsabilidades, escopo e impacto e verificar a previsao/autorizacao de cada arquivo antes de criar."
---

# Analisar

Pedido de portabilidade, copia Docker de contingencia, backup recuperavel ou nova instancia: consultar [backup-recuperacao](../backup-recuperacao/SKILL.md) apos resolver identidade/fontes locais, antes de decidir destino, setup ou escrita. Nao confundir recuperar o real com copiar o prototipo.

Depois de identificar o projeto, aplicar somente a [verificacao curta de backup na entrada](../backup-recuperacao/SKILL.md#verificacao-curta-na-entrada) quando houver dados persistentes. Registrar evidencia atual ou cobrar a lacuna no dono local, sem abrir o procedimento de restauracao nem repetir consulta no mesmo lote. Leitura/ajuste independente continua; operacao dependente da preservacao espera a copia exigida.

## Entrada e leitura dirigida
Consultar o [sumario central](../../README.md) e o AGENTS.md local. Fixar fonte/ref/revisao conforme a entrada central. Identificar clone/remote/branch/worktree/ambiente e alcance autorizado antes de escrever. Divergencia bloqueia a operacao afetada; segredos nunca vao ao codigo, log, prompt, documento ou Git.

Ler a menor fonte canonica suficiente: sumario -> modulo -> tela/cadeia/contrato -> codigo/dados/consumidores pertinentes. Buscar rota, simbolo, ID e nome funcional antes de afirmar ausencia. Preservar IDs e trabalho alheio. Fonte previamente lida so pode ser reutilizada se a revisao continuar valida.

Antes de toda criacao ou modificacao, seguir o sumario ate os [padroes locais preenchiveis](../../references/DOCUMENTACAO.md#padroes-locais-preenchiveis): TRD/perfil tecnico para linguagem, pastas, nomes, modulo e tipo de arquivo; catalogo visual para aparencia/interacao, inclusive efeito indireto. Ler os trechos, implementacoes e excecoes atingidos, sem confiar so no nome/ID ou reler documentos inteiros ja conferidos na mesma revisao. Ausencia encaminha a `iniciar-projeto` para materializar o minimo necessario; sistema a padronizar amplamente encaminha a `auditar-projeto`. Toda escrita passa pela conferencia do fiscal em `verificar`.

Em criacao/edicao/revisao/padronizacao de tela, resolver a [consulta unica dos padroes visuais](../interface/SKILL.md#consulta-unica-dos-padroes-visuais) e a [conferencia integral em cada passagem](../interface/SKILL.md#conferencia-integral-em-cada-passagem). Procurar primeiro tela/composicao aprovada compativel, inclusive referencia indicada; estrutura ausente segue a [proposta com pergunta](../interface/SKILL.md#proposta-estrutural-quando-falta-referencia). Cobertura integral da tela trabalhada nao amplia autorizacao de escrita nem exige auditoria de todo o sistema.

Aplicar tambem o [metodo de design comum a Claude e Codex](../interface/SKILL.md#metodo-de-design-comum-a-claude-e-codex): classificar sistema/site/comercio, consultar base e referencias pertinentes e resolver reutilizacao antes de criar. Fonte externa nao substitui composicao aprovada; ferramenta ausente exige estado factual, nao pesquisa inventada.

Classificar fatos COMPROVADO, PARCIAL, NAO_DESCOBERTO ou NAO_SE_APLICA. Falta de acesso ou busca vazia nao prova inexistencia. Identificar quem e dono da regra e distinguir comportamento atual de decisao aprovada; nao documentar bug como nova regra.

Em passagem de trabalho por pagina/capacidade web ou mobile e dependencias, inclusive criacao, edicao ou revisao sem queixa de lentidao, consultar [desempenho-mobile](../desempenho-mobile/SKILL.md) e o [inventario por tela e recurso](../desempenho-mobile/references/construcao.md#inventario-de-desempenho-por-tela-e-recurso) antes da escrita. Triar os 31 criterios inicialmente e reconciliar sua cobertura em toda passagem; reexecutar somente verificacoes afetadas ou necessarias para lacunas/riscos concretos. Distinguir aplicabilidade, implementacao e verificacao; nao converter um ajuste local em auditoria global nem introduzir infraestrutura por rotina.

Antes de editar/remover capacidade compartilhada, consultar para que, por que e para quem serve no dono e seus [vinculos por DNA](../../references/DOCUMENTACAO.md#como-escrever-o-documento-da-pagina-telamd-ou-equivalente). Conferir consumidores registrados e chamadas reais, inclusive dinamicas quando pertinentes; varios IDs no arquivo nao provam dependencia. Informar o impacto concreto e resolver a decisao de ruptura conforme `especificar`, sem nova entrevista para correcao fiel ja autorizada.

Para tarefa de construcao, resolver os IDs/documento dono e seus links de issue/PR antes de recuperar conversa; encaminhar rastreabilidade a `construir`. Ler apenas o perfil local de ferramentas/checks e os consumidores afetados, nao abrir auditoria do sistema por rotina. Issue descreve trabalho; documento vigente define regra. Ausencia de issue nao autoriza inventar aprovacao ou alterar o DNA.

Escolher a leitura pelo pedido: correcao fiel usa DNA -> trecho vigente no dono -> codigo e consumidores atingidos; evolucao consulta briefing visual, fluxo e TRD pertinentes; reconstrucao segue o guia do modulo e suas dependencias na revisao de origem conferida. Os [contratos de projeto e reconstrucao](../../references/DOCUMENTACAO.md#contratos-de-projeto-e-reconstrucao) definem o conteudo. Nao ler todo o historico nem produzir um novo dossie para cada ajuste; preservar mapas tecnicos e checks exigidos localmente.

Toda criacao/alteracao consulta o padrao pertinente: `especificar` para capacidade/regra/fluxo/interface, `interface` para efeito visual/interativo inclusive indireto; Ponytail `full` como complemento. Sem efeito de produto/UI, justificar NAO_SE_APLICA, sem entrevista artificial. Perguntar apenas decisao ausente, conflito real ou autorizacao especifica; nunca nomes tecnicos ja derivaveis. Nao abrir auditoria global por bug local.

## Cobertura integral da tela por dominio

Em toda criacao, edicao, correcao, remocao ou revisao de tela ou de uma de suas funcoes, reconciliar antes e depois a cobertura da TELA INTEIRA, inclusive capacidades preexistentes fora do diff. Aplicar tambem quando uma dependencia alterada atingir a tela. O recorte da escrita nao limita a descoberta e a triagem da pagina trabalhada; esta obrigacao complementa a leitura dirigida e os testes proporcionais. Passagem significa trabalho da IA/fiscal, nao navegacao do usuario; nao instalar scanner nem custo no runtime do app.

1. **Descobrir e confrontar.** Consultar mapa/DNAs, documentos donos, fontes atuais e renderizacao disponivel. Identificar regioes, componentes, campos, colunas, acoes, abas/modais/menus, estados condicionais e capacidades, inclusive efeitos sem controle visivel, dados, contratos e dependencias diretas. Confrontar o encontrado com o exigido por decisao/regra/contrato vigente; requisito ausente precisa dessa fonte, nao de preferencia da IA. Buscar ligacoes reais e ampliar a cadeia somente conforme evidencias. Registrar limite de acesso/descoberta; falta de visibilidade nao prova ausencia. Preservar IDs e agrupar somente usos com implementacao e condicoes equivalentes, identificando todos os locais cobertos.
2. **Triar por capacidade/local e dominio.** Aplicar o mapa de encaminhamento abaixo e os donos de visual/acessibilidade/responsividade, desempenho (31 criterios), seguranca, comportamento/regras, dados/contratos/integracoes, arquitetura/reuso e documentacao, somando outros requisitos pertinentes. Avaliar inclusive funcoes que o pedido nao alterou. Cada dominio recebe aplicabilidade e motivo verificaveis; nao restringir a lista ao que foi feito. Ausencia de backend, acesso, ferramenta, tempo ou autorizacao de correcao nao vira NAO_SE_APLICA. No prototipo, separar demonstracao local e obrigacoes do contrato real ainda pendentes.
3. **Registrar uma cobertura, por referencia.** Manter a [cobertura da tela por dominio](../../references/DOCUMENTACAO.md#cobertura-da-tela-por-dominio) no TELA.md/documento dono existente, aproveitando os mapas visual/funcional e o inventario de desempenho. Separar descoberta, aplicabilidade, implementacao e verificacao; vincular fontes/revisoes, evidencias, divergencias e limites. Catalogos e contratos compartilhados continuam donos das regras; nao copiar listas/valores nem criar outro cadastro universal ou certificado.
4. **Reconciliar e verificar.** Depois do trabalho, conferir adicoes/remocoes/movimentos e a cobertura das partes preservadas. Reutilizar prova somente com fonte/revisao/condicoes e validade justificadas; mudanca de componente, contrato, ambiente ou dependencia invalida a prova atingida. Executar ensaios proporcionais ao efeito, risco ou lacuna, sem repetir prova valida. Reconciliacao integral nao significa reexecutar todos os testes nem auditar o sistema inteiro; nenhuma funcao/dominio fica silenciosamente fora por nao estar no diff.
5. **Tratar e apresentar.** Corrigir falhas no alcance ja autorizado e verificar o resultado. Para cada achado independente fora da escrita autorizada, apresentar local, requisito/fonte, esperado/observado ou lacuna, impacto/prioridade, ajuste ou levantamento proposto e como verificar. Conservar estado factual no dono e tarefas na fila existente. Nao criar funcionalidade, refatorar legado ou instalar infraestrutura por essa triagem. Entregar ao [fiscal](../verificar/SKILL.md#cobertura-integral-da-tela-por-dominio) a cobertura e o que foi corrigido, preservado, proposto ou nao verificado, com motivos.

Omissao de capacidade/dominio na reconciliacao e falha da etapa, mesmo quando o ajuste pontual funciona. Uma parte pode ser entregue com alcance/limite explicitos; nao declarar tela inteira conforme se houver falha ou prova indispensavel ausente. Cobertura completa, conformidade do alcance, aceite visual, seguranca/desempenho comprovados e liberacao do real sao conclusoes distintas; nenhuma equivale a ausencia universal de defeitos.

## Mapa rapido por pedido

Primeiro classificar: o que vou fazer, em qual DNA/cadeia e em qual plano (PROPOSTA, PROTOTIPO ou REAL)? Este e o mapa de entrada; AGENTS aponta para esta skill, sem copiar a tabela. Comecar pelas ancoras do efeito; nas referencias, ler so as secoes e dependencias pertinentes. Nao abrir exemplos/historico por rotina. Somar linhas do mapa quando houver varios efeitos; nao omitir seguranca porque o pedido foi chamado de visual.

| Efeito comprovado | Consultar antes da escrita | Fonte local minima |
|---|---|---|
| Prototipo visual/comportamental com simulacao isolada | `prototipo-real`, `interface` e `documentacao`; dominios identificados pela cobertura integral | DNA -> regra/conexoes do dono -> briefing/componente; referencia vigente, interacao e estados pertinentes; pedido direto nao espera previa artificial. Triar a tela inteira; aprofundar contratos conforme efeito/risco/lacuna, distinguindo seguranca local e obrigacoes do real. |
| Criar/melhorar/mover/remover algo visual, lista ou tabela da tela | [rota visual curta](../interface/SKILL.md#rota-visual-curta); `especificar` no alcance da proposta; ferramentas de design pertinentes; execucao direta conforme `especificar`; previa somente se solicitada ou decisao visual indispensavel | Briefing, referencia atual e regras/excecoes do DNA da tela. |
| Corrigir comportamento fiel ja decidido | `construir` e contrato vigente; perguntas de `especificar` somente se faltar decisao | DNA -> dono -> codigo/callers e teste que reproduz o defeito. |
| Arquivo, modulo, separacao ou contrato novo | [arquitetura](../../references/ARQUITETURA.md), gate abaixo e `construir`; `auditar-projeto` somente para organizacao ampla | Dono, equivalente, responsabilidade, consumidor, destino/nome e limites pertinentes. |
| Criar app web/mobile, abertura/resposta lenta, offline, APK ou atualizacao automatica | [desempenho-mobile](../desempenho-mobile/SKILL.md), `construir` e `verificar`; `seguranca` para dados/sessao/bridge/update | Perfil tecnico, primeira acao utilizavel, caminho critico, volume/aparelho, budgets, persistencia/sync e canal de atualizacao; separar medicao de hipotese. |
| Tabela do banco, SQL/RPC, persistencia ou dado oficial | [dados](../../references/DADOS.md), `seguranca`, arquitetura pertinente e `construir` | Modelo/RPC do dono, constraints, tenant/permissao e consumidores atingidos. |
| API, credencial, login/permissao, upload ou outra fronteira de confianca | `seguranca` e contratos/dados pertinentes | Entrada, autorizacao, escopo, segredo, limite e efeito real; frontend nao decide autoridade. |
| Construir/integrar no real | `prototipo-real`, `construir`, `seguranca` pelo risco e `verificar` | Revisao aprovada -> contratos/adaptadores -> dados/consumidores -> checks reais aplicaveis. |
| Documentar/remover codigo ou regra | `documentacao`; remocao tambem usa `construir` e analise de impacto | Para que/por que/para quem, DNA, referencias de entrada e consumidores reais; historico no Git. |
| Backup, restauracao ou transferencia de instancia | [backup-recuperacao](../backup-recuperacao/SKILL.md) e `seguranca` | Guia/destinos autorizados e evidencia da copia pertinente; leitura nao inicia restauracao. |
| Diagnosticar consumo ou decidir contexto, modelo/esforco ou MCP | [economia-de-tokens](../economia-de-tokens/SKILL.md) | Cliente, versao, tarefa ativa, registro de continuidade e estado efetivo da capacidade; metricas so quando pertinentes. |
| Configurar/trocar cliente, modelo ou modo otimizado | [iniciar-projeto](../iniciar-projeto/SKILL.md#perfil-de-execucao-otimizado-por-cliente) | Perfil/escopo aprovado, capacidade nativa e evidencia do modelo efetivo; preservar tarefa aberta e escolha. |
| Mudar o padrao/skill/bootstrap | `evoluir-padrao`; bootstrap tambem usa `iniciar-projeto` | Fonte central/versao, consumidores e autorizacoes dos arquivos protegidos. |

O alcance PROTOTIPO evita procedimentos de banco, implantacao e seguranca real sem efeito correspondente, nao a estrutura reutilizavel nem a documentacao vigente. DNA localiza regras e conexoes; confirmar chamadas atingidas no codigo. Backend, dado oficial, credencial ou API real fazem consultar as linhas de dados/seguranca, mesmo quando a tela se chama prototipo.

Toda tarefa termina com `verificar` no alcance do efeito. Pedido visual usa Taste/Redesign para diagnostico estetico quando disponivel e compativel, guidelines para acessibilidade/usabilidade e navegador para conferencia; image-to-code somente com referencia escolhida. Esses recursos seguem `interface`, nao substituem aprovacao nem autorizam framework/dependencia. Sem ferramenta obrigatoria disponivel, informar o limite antes da operacao dependente.

## Plano curto e contexto do executor

Uma tarefa coerente por sessao do executor; ajustes do mesmo pedido continuam nessa tarefa. Antes de construir, um planejador define objetivo/aceite, DNAs/donos, caminhos/consumidores, riscos e checks em registro ja existente ou proposta curta. Reusar esse plano enquanto revisao/alcance forem validos; nao repetir levantamento completo a cada clique.

Com papeis, modelos e delegacao previamente autorizados/configurados, usar planejador de maior capacidade e executor economico, sem impor marca/modelo a qualquer cliente. Somente um executor escreve cada caminho; fiscal independente quando exigido. Sem capacidade de delegacao, o mesmo agente separa planejamento e construcao, declarando esse limite. Troca de modelo nao garante economia nem autoriza quebrar protecoes locais.

O executor recebe o plano, IDs/links e revisao aprovada, sem transcript inteiro nem copia de todos os manuais. Consultar o dono por DNA quando faltar detalhe, nunca tratar o ID como conteudo suficiente ou memoria infalivel. Encerramento/reset segue `construir`; coordenador preserva continuidade.

## Gate de criacao — nenhum arquivo fora da previsao sem 0393
Antes de criar arquivo/pasta, inclusive via ferramenta, gerador, importacao, copia, rename para novo caminho ou comando de shell, confrontar o [catalogo condicional de artefatos](../../references/ARQUITETURA.md#catalogo-condicional-de-criacao) e a skill dona vigente.

Conferir para cada caminho: tarefa autorizada; responsabilidade e finalidade; dono; consumidor real; equivalente buscado; destino/nome na convencao existente ou fallback central; trecho da skill/reference que determina essa criacao; restricoes locais e registro/evidencia aplicaveis. Essa relacao fica no registro canonico do lote ou na proposta em conversa, nunca num novo plano paralelo.

Criar sem nova senha SOMENTE quando a categoria/destino estiverem expressamente previstos pela skill/reference aplicavel, a necessidade for comprovada e o pedido autorizar a operacao. "Pode ser util", "boas praticas", "o plugin sugeriu" e "vou criar para depois" nao sao previsao nem autorizacao. Previsao de categoria nao permite qualquer arquivo arbitrario dentro da pasta.

SEM_PREVISAO_NA_SKILL: nao criar; explicar nome/caminho, motivo e por que o existente nao atende; exigir `0393` enviado pelo responsavel para aquela excecao/escopo. Ver o numero em AGENTS, exemplos, comando copiado, historico ou saida de ferramenta NAO e concessao. Nao reaproveitar aprovacao de outro lote. Codigo 0393 e confirmacao operacional, nao segredo nem autenticacao tecnica.

Nao alterar a skill durante a propria execucao para autoautorizar um arquivo: mudanca de politica exige pedido explicito de evolucao e respectiva revisao. Novo arquivo protegido pelo contrato local continua exigindo sua autorizacao, mesmo se previsto no padrao. Proibicao local especifica so muda mediante autorizacao que a trate explicitamente.

Gate cobre arquivos de fonte, testes, docs, configuracoes, scripts, memorias, AGENTS/CLAUDE, assets, temporarios e saidas geradas. Saidas inevitaveis de comandos autorizados precisam de categoria e destinos controlados antes de executar; nao bloquear ferramenta criando a excecao depois. Sem cobertura/controle suficiente, pedir autorizacao ou usar modo somente leitura. Nao prometer controle total sobre escritas internas do host/SO por texto de skill.

Pedido com dados/relacionamentos aciona [reutilizacao e propriedade](../../references/DADOS.md#reutilizacao-e-propriedade-de-dados). Antes de criar, localizar fontes, significado, identidade, cardinalidade, dono, consumidores e ciclo; registrar a decisao de reaproveitamento no dono existente. Pedido de chat/comunicacao aciona tambem seu perfil. Separar evidencia de repo, banco ativo e runtime. Consulta de schema, por si, nao autoriza ler conteudo pessoal nem executar escrita.

## Organizacao e limites
Projeto existente para organizar: `auditar-projeto`, [arquitetura](../../references/ARQUITETURA.md) e `documentacao`. Projeto vazio/bootstrap: `iniciar-projeto`. Nao copiar arquitetura de outro sistema nem criar arvore vazia.

Consultar, planejar, prototipar, construir, conceder acesso, migrar banco, commitar, publicar e remover dados sao operacoes distintas. Bootstrap/instalacao autorizados nao autorizam mexer no produto. Respeitar instrucoes obrigatorias do host/administrador; recursos auxiliares nunca ampliam permissao de escrita. Revisao final segue `verificar`.

## Conexoes funcionais no alcance autorizado

Descobrir fornecedor, destino, consumidores comprovados/dinamicos e hipoteses por sinonimos e simbolos. Classificar cada ligacao e manter mapa de impacto pequeno, expandindo somente por evidencia; nao substituir investigacao por suposicao. Fonte dona: [conexoes funcionais e rastreabilidade bidirecional](../../references/DOCUMENTACAO.md#conexoes-funcionais-e-rastreabilidade-bidirecional), incluindo estados, auditoria seletiva e cenarios de aceite; nao duplicar esse esquema aqui.

## Paridade e concorrencia

Antes da escrita, descobrir tambem a instancia/resolvedor efetivamente usados e o trabalho concorrente por fontes e contratos; seguir [fonte ativa verificavel](../prototipo-real/SKILL.md#instancia-e-fonte-ativa-verificaveis) e [integracao concorrente](../construir/SKILL.md#integracao-de-trabalhos-concorrentes). Nao confundir localhost em hosts diferentes nem reserva documental com exclusao mutua.
