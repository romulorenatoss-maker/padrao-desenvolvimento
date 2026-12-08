# Detalhes de verificar

Vale para a skill [verificar](../SKILL.md). Estados: PASSOU, FALHOU, NAO_EXECUTADO, NAO_SE_APLICA; ausencia de evidencia nao e PASSOU e nao se declara ausencia universal de defeitos. O que e conferencia do candidato (escopo, autoria, coordenacao, codigo, banco, documentacao, visual) esta na lista do `fiscal`.

## Checklist de fechamento por edicao

Conferir cada edicao, inclusive pequena, antes de fechar o estagio. Executar o que se aplica agora; real nao integrado aparece como pendencia, nunca como aprovado por mock.

- Pedido: item por item (esperado, observado, evidencia, estado), inclusive o que o responsavel mandou retirar. Identificar pedido, revisao, rota, delta e limites.
- Tela inteira: tipografia, cores, dimensoes, botoes, campos, menus, abas, modais e estados, inclusive fora do diff; reuso da fonte aprovada ou excecao vinculada (`medir-tela`, `interface`).
- Codigo e documentos: finalidade, regra dona, caminho e simbolo, consumidores reais, links no mapa, ausencia de duplicata e residuo (`construir`, `documentacao`). No prototipo, antes do aceite, o registro minimo factual da candidata; depois do aceite, a consolidacao para o real, sem exigir backend para mostrar front-end.
- Determinacoes: fontes/revisoes relidas, criterios aplicaveis e esperado/observado do candidato. Confrontar codigo, documentos finais e consumidores; lacuna de regra nao se resolve documentando defeito como padrao. Usar o registro existente, sem certificado paralelo.
- Testes e aceite: fonte e revisao servidas, checks proporcionais ao risco e ao estagio; prototipo usa dados ficticios separados do real; pergunta e resposta explicitas ligadas a mesma revisao (`fila-de-pedidos`). EDICAO_PEQUENA nao dispensa aceite final; APROVADO_AUTO segue a regra propria da fila e nao autoriza commit.

Documentacao consolidada apos o primeiro laudo volta ao fiscal antes do commit. Mudou codigo, documento, contrato ou fonte determinante: revalidar so a parte e dependencias atingidas, conferindo o candidato completo resultante. Uma revisao anterior nao cobre conteudo posterior por proximidade de nome ou horario.

Fora do padrao no alcance autorizado: FALHOU, apontar requisito e correcao e devolver ao unico construtor responsavel. Sem separacao de agentes, o mesmo executor assume a correcao, reserva a vez e depois refaz o checklist como fiscal, sem alegar revisao independente. Repetir so a evidencia invalidada. Sem autorizacao para corrigir: registrar o achado e pedir so a decisao faltante. Nao manter trava de escrita durante espera passiva.

## Testar, corrigir e entregar sem repeticao desnecessaria

- Sem quantidade fixa de testes ou tentativas. Escolher cenarios proporcionais ao pedido e aos consumidores realmente afetados; ao informar, distinguir cenarios, assercoes e execucoes.
- Executar o recorte. Falhou: corrigir a causa e retestar o cenario que falhou e as dependencias atingidas pela correcao; continuar enquanto houver falha corrigivel no alcance. Bloqueio externo concreto e informado; repetir sem evidencia nova nao resolve.
- Comportamento pedido e pontos afetados validados: parar de ampliar e entregar. Nova rodada exige motivo concreto (nova alteracao, falha, dependencia afetada, duvida aberta). Isso nao dispensa a cobertura da tela inteira (`medir-tela`) nem as verificacoes obrigatorias do projeto; nao trocar criterio de aceite por rapidez.
- Prototipo iterativo: mostrar o recorte depois da checagem minima (`prototipo`), dizendo o que ainda nao foi verificado. Executor/testador pode corrigir dentro do pedido apos combinar a propriedade dos arquivos; fiscal independente continua somente leitura e devolve ao escritor. So marcar verificado depois da evidencia; entrega visual nao e integracao real.

## Perfil de qualidade e testes para entregar rapido

- Reusar comandos, guardas e runners existentes; o perfil concreto do projeto fica no documento dono (`documentacao`). Confirmar execucao, versao e escopo antes de marcar CONFIGURADO ou VERIFICADO; ferramenta citada ou check criado nao e PASSOU. Projeto sem perfil recebe so a configuracao necessaria ao lote autorizado, sem instalar lista inteira nem mudar arquitetura, runtime ou build.
- Sintaxe, lint, contratos e codigo sem consumidor seguem a linguagem real: Biome (JS, CSS, JSON) nao valida PHP, que precisa de verificacao propria; Knip (JS/TS) exige entradas reais, inclusive carregamento dinamico por PHP, e achado nao autoriza remover consumidor; `commitlint` valida mensagem, nao funcao. Nome ambiguo ou produto nao confirmado se resolve antes de instalar.
- Unitario cobre regra local; integracao cobre persistencia, contrato e consumidores atingidos; ponta a ponta cobre os fluxos reais afetados ou criticos. Playwright e opcao de navegador, sem impor framework de produto. Fixture isolada e relogio controlado podem acelerar; nao fingem hardware nem producao.
- Cobertura (Codecov) acompanha o que os runners produzem e nao prova regra correta; mutacao (StrykerJS, so JS/TS) mede eficacia dos testes em logica critica e nao roda a cada rotulo. Meta de cobertura ou mutacao so conforme risco e contrato do projeto, sem porcentagem universal nem teste que repete o codigo.
- Antes de mostrar o prototipo: checar o pedido e a cadeia afetada e a renderizacao (`prototipo`). Depois: checks obrigatorios e validacao de entrega. Verificacoes independentes rodam em paralelo com dados e ambientes separados; as que dependem de correcao rodam em sequencia. Cache seguro e evidencia da mesma revisao e alcance se reusam; fonte ou dependencia alterada invalida a evidencia correspondente.
- CI de PR roda os checks requeridos e as suites proporcionais, sem relaxar seguranca. Corrigir causa, retestar o afetado, validou, entregar; sem auditoria global nem mutacao completa para pedido pontual e sem esconder falha relevante para ganhar velocidade.
- Issue, PR, vinculos por DNA, base e diff do lote, checks exigidos e autorizacao de integrar ou publicar: `salvar-no-git`. Protecao de branch ou CI so vale com configuracao e ensaio no repositorio; regra em .md orienta a IA e nao prova bloqueio.
- Deploy de produto: conferir a revisao ou artefato efetivamente testado, fontes e assets, configuracao sem segredo, migrations aplicadas (`banco-de-dados`) e compatibilidade dos consumidores. Publicar conteudo diferente do testado exige nova verificacao do atingido; nao inventar build para PHP/JS puro. Confirmar a versao ativa e rodar o smoke test autorizado da cadeia; falha para a promocao e aciona a recuperacao prevista compativel com os dados (voltar codigo nao desfaz escrita nem migration).
- Construir no real exige os testes, lint e build que existem na stack do projeto; nao instalar build ou framework nem rodar check sem relacao so para preencher lista. Recurso, decisao ou autorizacao ausente bloqueia a parte dependente, sem PASSOU. Reset do executor (`economia-de-tokens`) so depois do encerramento conferido de `construir`.

## Ensaio funcional local e fiscal

- No candidato local aprovado visualmente, derivar a bateria das regras e controles reais e dos consumidores atingidos, sem quantidade fixa nem um agente por botao. Testar a funcao principal de ponta a ponta.
- Cada regra "se X, fazer Y": provocar X, provar Y e o reflexo em outras telas, abas, listas ou relatorios.
- Gravacao: acionar no navegador, confirmar a persistencia pelo contrato ou banco local autorizado e reler depois de reabrir. Toast, print, mock ou consulta isolada nao substituem a cadeia. Acao de interface sem gravacao nao exige banco.
- Incluir editar, remover ou inativar, filtros, validacao, cancelamento, recusa e concorrencia apenas onde o contrato exigir.
- Cada agente cria dados sinteticos proprios, identificados por cenario e ID; pode passar ID, estado inicial e resultado esperado a outro agente para conferir em leitura. Escritas no mesmo registro seguem ordem e dono combinados; ciclo do mesmo ID roda em sequencia. Exemplo, nao receita: cadastrar e reler na outra tela; em outro registro, editar e conferir; em outro, remover ou inativar e conferir o efeito. Rollback do runner nao cobre a conexao do navegador.
- No fim, separar registros temporarios do ensaio dos exemplos confirmados da previa. Remover somente os temporarios proprios, por IDs ou rollback real, e conferir. Manter ate tres exemplos uteis por tipo, contando os existentes e respeitando limite local mais restrito; ao atingir o limite, nao acrescentar outros. Exemplos seguem o [isolamento de dados simulados](../../../references/DADOS.md#isolamento-de-dados-simulados): preservar no banco Docker local, nunca no Git/real; nao apagar os existentes para cumprir uma cota. Reset exige ordem. Limpeza insegura: registrar e bloquear o fechamento afetado.
- Fiscal independente (`fiscal`) confronta pedido, revisao aceita, candidato, funcao principal, cobertura e evidencias, ligando regra ou DNA, cenario, dados, esperado, observado, evidencia, resultado e destino dos exemplos. Elemento aprovado que parece inutil, duplicado ou mal localizado vira opcao ao responsavel (manter, mover para local nomeado ou remover), sem alterar por conta propria; so reabre o aceite afetado se a escolha mudar o aprovado. Prova indispensavel ausente: NAO_EXECUTADO e sem certificado local.

## Aceite por efeito (tabela integral)

| Efeito | O que provar |
|---|---|
| App web ou mobile, offline, APK, update | Matriz de aceite de `desempenho-mobile` no alcance aplicavel; baseline e candidato, perfis, artefatos e traces reais antes de aprovar velocidade; sem aparelho ou evidencia, NAO_EXECUTADO. Avaliador de JSON confere amostra e limite, nao autentica medicao; nao alterar budget para aprovar candidato lento. Regras de offline em `offline-app` |
| Docs | Explicam para que, por que e para quem; links, donos e consumidores compartilhados batem com os fatos, sem duplicar a regra (`documentacao`) |
| Bug | O cenario que falhava passa; dependencia compartilhada continua valida |
| Backend e acesso | Efeito e contrato reais; caminho permitido e recusa pertinente (`seguranca`) |
| Pagamento, saldo, estoque, repeticao | Integridade, concorrencia, idempotencia e recuperacao quando a garantia mudou |
| Migration e remocao | Ensaio, integridade, preservacao ou recuperacao e autorizacao (`banco-de-dados`) |
| Interface | Proposta de `especificar` e revisao renderizada de `interface`, com peculiaridades; comportamento da acao e fonte oficial conforme aplicabilidade |
| Prototipo | Fluxo local pertinente; ensaio de preservacao da fonte ativa e dos exemplos confirmados, com reload, reinicio do servico, reabertura e correspondencia da fonte com a resposta servida (`prototipo`); sem fingir persistencia nem seguranca real |
| Reconstrucao | Origem, revisao e dependencias conferidas; cadeia executada no destino autorizado; contratos, RPCs e controles exercitados; interface comparada com a referencia. Simulacao, dependencia externa e recorte nao executado ficam explicitos, sem promessa de zero bugs |

Conferencia nos dois sentidos: requisito sem entrega e elemento sem tarefa comprovada sao defeitos. Mutacao: reabrir, recarregar e conferir consumidores; botao local nao exige banco. Print nao prova persistencia, build nao prova clique, import nao prova fluxo.

- Mudar ou remover elemento: conferir a finalidade aprovada e a continuidade da informacao (`especificar`). Contrato compartilhado: conferir cada consumidor e o efeito nele; documento dono e paginas afetadas concordam sobre DNA, regra e destino. Declarar lacunas sem afirmar cobertura completa.
- Residuos do lote nos dois sentidos (`construir`): unidade criada sem consumidor ou referencia ativa ao removido e falha a corrigir; item compartilhado, historico ou dinamico sem desuso comprovado nao se apaga.
- Edicao pontual: posicao, dimensoes, cores, animacoes e comportamento do que esta fora do pedido foram preservados; efeito colateral em layout aprovado exige a aprovacao previa do responsavel, que o pedido do novo elemento sozinho nao e (`medir-tela`).
- Nova capacidade ou conexao: ideias anteriores pertinentes consultadas e decisoes ainda validas preservadas; vinculo previsto nao e consumidor implementado; sem documento existente, nenhuma referencia falsa nem estado construido.
- Documento dono permite entender a decisao atual sem o chat e nao guarda como vigente regra substituida ou sugestao descartada; limpeza nao apaga historico Git, dado, auditoria nem pendencia real. `CONTEXTO_CONSOLIDADO: SIM` vale so para o recorte conciliado, nao prova funcionamento nem publicacao; recorte conciliado sem a marca, ou ainda listado como pendente, e fechamento incompleto a corrigir antes do commit.
- Testes reais em ambiente autorizado com dados controlados; fixture isolada e legitima, fallback ficticio de producao nao. Executar os comandos pertinentes descobertos no projeto, nunca alegar execucao sem resultado.
- Registrar no dono: escopo, revisao ou SHA testado, ambiente, cenario ou rota, comando ou passos, resultado, evidencia e limites; sem segredo nem dado sensivel. Mudanca posterior invalida a evidencia dependente; amostra declarada nao comprova todos os consumidores.
- Lote real com dados: rodar o check de formato de toda migration nova e a trava de acesso ao banco fora da persistencia nos arquivos alterados, conforme o perfil local de dados (o projeto declara, `banco-de-dados`). Falha bloqueia a entrega, sem bypass.
- Perfis de dados, no candidato exato: registro canonico atualizado por consumidor, recusa fora do escopo, preservacao apos retirar o consumidor, historico, conflito de identidade, integridade e exclusao concorrente; chat com historico acima do limite, retomada, notas internas, anexos compartilhados e invariantes de cadastro. Modelo, regex ou check textual nao prova o comportamento do banco.
- Unificacao de dados concluida so com DE/PARA reconciliado, consumidores no contrato vigente, dados, permissao e historico corretos e medicao sem regressao sem decisao. Nao reprovar por numero de tabelas nem aceitar por reduzi-lo.

## Retorno a construcao e publicacao

- Falha corrigivel no alcance volta a `construir`, corrige a causa e retesta; nunca encerra como pendencia. Recurso externo ausente: impedimento concreto, sem prometer execucao futura. Nao afrouxar teste, esconder requisito, apagar baseline nem aceitar screenshot novo sem aprovacao para passar.
- Preservar guardas, hooks, CI e fiscal independente exigidos pelo contrato local.
- Erro corrigivel autorizado apenas diagnosticado nao encerra: voltar a construir, corrigir e verificar. Impedimento real, decisao indispensavel, ordem de parar ou limite de execucao ficam explicitos, sem contornar protecao nem alegar trabalho apos o turno.
- Mudanca incompleta sai como PARCIAL com feito, falta, arquivos ou revisao, testes e proximo passo; parcial nunca equivale a aprovado. O marcador "FAZENDO por <executor>" corresponde a atividade real; ao interromper, o marcador sai e o pedido permanece (`fila-de-pedidos`, `duas-ias`).
- Fila: manter a mesma ficha ate os aceites e o ultimo marco exigido conferidos, com proveniencia preservada (`fila-de-pedidos`, `salvar-no-git`). Etapa pendente fica em `O que falta`, sem novo estado nem retirada antecipada; cancelamento/substituicao seguem a regra dona. Itens bloqueados, pausados e de outras areas permanecem. Havendo item pronto no alcance, devolver ao coordenador; se todos dependem de decisao ou recurso, registrar os impedimentos e liberar reservas antes de aguardar. Nao certificar fila vazia por apagar registro nem por concluir so o ultimo pedido.
- Fechamento documental do lote (`documentacao`, `fiscal`): decisao no documento dono, entrada no historico de entregas, registros de trabalho limpos, inventario e vinculos reconciliados, migrations aplicadas e conferidas quando o codigo depende delas. Lote encerrado remove descartaveis somente depois de preservar a proveniencia exigida; lote interrompido preserva o aberto. Encerramento segue o ultimo marco exigido em `salvar-no-git`. Prototipo publicado: comparar prototipo x real e apagar o prototipo quando nada sobrou (`prototipo-real`).
- Commit, push confirmado, deploy e versao ativa sao coisas distintas. O candidato leva so o lote autorizado, sem `--no-verify`, reset destrutivo, amend ou force e sem perder trabalho alheio (`salvar-no-git`).

## Fechamento de seguranca por risco

- Em tela: triagem das superficies da tela inteira (`seguranca`), inclusive funcoes preservadas fora do diff. Nos demais trabalhos: aplicar seguranca quando o recorte tocar acesso, entrada, integracao ou efeito critico. Triar a pertinencia dos oito temas da matriz de riscos, sem exigir oito suites por ajuste; preservar recusas e checks locais obrigatorios.
- Achado traz evidencia sanitizada, revisao e ambiente, fonte, runtime e aplicacao, e estado COMPROVADO, SUSPEITA, NAO_VERIFICADO ou NAO_SE_APLICA.
- Retestar a correcao e os consumidores afetados em ambiente autorizado com dados controlados. Nao concluir controle ativo por leitura ou scanner, nao promover backend simulado, nao omitir risco comprovado relevante; limites de acesso e ensaio ficam no registro existente. Auditoria em leitura nao autoriza abrir segredo, modificar dado ou role, nem atacar producao.
- Resultado estrutural do padrao nao certifica a seguranca dos consumidores.

## Conexoes funcionais

- Gate por ligacao: testar entrada, contrato, persistencia aplicavel, consumidor e os reflexos de edicao e cancelamento, preservando o que nao foi autorizado.
- Botao sem acao, contrato sem chamada e chamada sem efeito reprovam. Distinguir simulacao, real, aceite visual e NAO_EXECUTADO. Nada sem ligacao: ou conecta ou sai, com aviso ao responsavel.
- Fonte dona dos estados, da auditoria seletiva e dos cenarios de aceite: a rastreabilidade bidirecional em `documentacao`; nao duplicar aqui.
