# Medicao, orcamentos e aceite

## Indice

- [Contrato de medicao](#contrato-de-medicao)
- [Orcamentos iniciais](#orcamentos-iniciais)
- [Cenarios de aceite](#cenarios-de-aceite)
- [Conferencia do inventario](#conferencia-do-inventario)
- [Avaliador de evidencias](#avaliador-de-evidencias)
- [Fontes tecnicas](#fontes-tecnicas)

## Contrato de medicao

Registrar no dono da tela e no perfil tecnico: revisao Git, build/artefato e
modo release/producao, dispositivo/modelo/RAM/SO, browser/WebView, volume e
distribuicao dos dados, tamanho da fila/anexos, estado de cache/processo,
rede/latencia/banda, temperatura/energia pertinentes, instrumentacao e comandos.
Evidencia sanitizada nao contem tokens, clientes reais nem payload sensivel.

Medir separadamente: primeiro acesso/provisionamento, abertura fria com dados,
abertura/retomada aquecida, navegacao, toque ate feedback, toque ate gravacao
local duravel e ate confirmacao remota, scroll, sync, update e uso prolongado.
Definir inicio/fim concretos de cada marco. Loader visivel nao e gravacao;
carregamento de HTML nao e tela utilizavel. Medir a primeira acao de negocio
para impedir que apenas se mova toda a demora para o primeiro toque.

Capturar amostras brutas e p50/p95 quando pertinente, com numero de amostras
definido pelo perfil e variabilidade; o numero nao e meta artificial de testes.
Comparar baseline e candidato no mesmo perfil/volume/rede. Nao selecionar so
a melhor rodada nem misturar cold start e warm start. Manter traces e logs
com timestamps/medidas por etapa, relacao ao artefato e local recuperavel.
Se perfil mudar, declarar nova serie; nao alegar melhoria comparavel.

Diagnosticar por etapa: processo/shell, concessao local, migration/banco,
consulta, integridade, projecao, serializacao, ponte, parse/execucao JS,
layout/paint e acao; no remoto, rede, backend, consultas e bytes. Instrumentacao
na fonte sem captura real fica NAO_EXECUTADO.

Usar ferramentas ja disponiveis: Performance/User Timing/DevTools e testes de
fluxo no navegador; Perfetto/Macrobenchmark no Android quando compativeis;
instrumentacao do runtime em Flutter/nativo. Lighthouse e evidencia de
laboratorio web, nao certifica APK, escrita offline ou INP de usuarios reais.
Emulador e throttling ajudam diagnostico, mas nao substituem o aparelho alvo.

Medir entrada JS/CSS por transferencia comprimida E bytes descomprimidos/parse,
payload inicial, numero de consultas/round trips, itens processados, bridge,
heap/RSS e crescimento apos ciclos, frame times/jank e tempo de tarefas longas.
Teto de seguranca de 32 MB nao e budget de performance. Limite de 300 linhas
tambem nao mede bytes carregados nem trabalho executado.

## Orcamentos iniciais

Os valores abaixo sao **propostas de partida**, a adaptar ao aparelho/fluxo e
registrar com origem. Nao sao resultado observado nem promessa universal.
Requisito aprovado do projeto prevalece; baseline ruim nao vira meta aceitavel.

| Metrica | Proposta e condicao |
|---|---|
| Abertura fria local utilizavel | p95 ate 1.500 ms, app provisionado, release, aparelho de referencia, sem rede. |
| Retomada local utilizavel | p95 ate 700 ms, contexto/armazenamento validos, mesmo aparelho. |
| Toque ate feedback visual | p95 ate 100 ms; medir tambem conclusao da acao, sem spinner como falso sucesso. |
| Toque ate commit local de acao simples | p95 ate 200 ms, transacao de dados + outbox; fotos grandes e operacoes distintas recebem perfil proprio. |
| Dependencia de rede antes de abrir local | Zero chamadas aguardadas no caminho critico quando existir concessao/local valido. Medir trace com API parada/lenta. |
| JS inicial web | Exemplo de 250 KiB gzip; incluir dependencias transitivas e justificar excecoes pelo fluxo, tambem medir parse/CPU. Nao e teto universal de APK. |
| Dados da primeira pagina | Budget de itens/bytes/consultas explicitado; o custo nao deve exigir percorrer todo o catalogo antes de recortar a pagina. |
| Regressao no mesmo perfil | Exemplo: reprovar aumento acima de 10% na metrica protegida mesmo dentro do teto absoluto, considerando variabilidade conforme contrato. |

Como referencia externa para **experiencia web de campo**, Core Web Vitals usa
p75 com LCP <= 2,5 s, INP <= 200 ms e CLS <= 0,1. Registrar origem das medidas
e separar campo de laboratorio; esses indicadores nao substituem marcos de
abertura/acao do app. Nao prometer 60 FPS constantes: medir frames fora do
budget da taxa do dispositivo e jank no fluxo representativo.

O fiscal nao pode aumentar teto, trocar aparelho, limpar dados ou reduzir
volume para fazer candidato passar. Mudanca de budget precisa justificativa,
origem da decisao e nova comparacao honesta; resultado antigo continua registrado.

## Cenarios de aceite

Selecionar pelo efeito real e incluir os obrigatorios do contrato local:

| Cenario | Evidencia exigida |
|---|---|
| API lenta/parada com dados e sessao local validos | Primeira acao dentro do budget; sync e update nao compoem a barreira. |
| Sem dados na primeira instalacao | Estado claro de provisionamento/offline, sem tarefas inventadas e sem espera infinita. |
| Base local pequena e volume operacional alto | Primeira pagina limitada na consulta, validacao, projecao, ponte e UI; registrar itens/bytes/consultas processados. |
| Mapa, badge ou atualizacao indisponiveis | Operacao principal continua; estado auxiliar honesto e retry limitado. |
| Navegacao, lista longa e uso repetido | Resposta, jank, memoria/listeners e primeira acao medidas; sem reload completo por toque. |
| Encerrar processo logo apos recibo local | Entidade, outbox e anexos prometidos reaparecem; memoria/mock nao serve de prova. |
| Servidor gravou, resposta se perdeu | Reenvio do mesmo ID nao duplica efeito; mesmo ID/payload diferente e recusado. |
| Fila antiga retorna apos prazo de deduplicacao | Reconciliar pelo efeito permanente ou recusar/revisar; nunca aplicar novamente porque o TTL expirou. |
| Duas abas/processos e retomada | Coordenacao recuperavel, sem duplicidade nem lock permanente. |
| Trocar usuario/empresa, expirar concessao, revogar acesso | Nenhum vazamento/envio cruzado; recusas preservadas e pendencias protegidas. |
| Quota cheia, transacao falha e cache removido | Nao anunciar "salvo"; preservar pendencias existentes e oferecer recuperacao prevista. |
| Sync interrompido/exclusoes/cursor expirado | Cursor avanca junto dos dados; nenhuma exclusao perdida ou outbox apagada por novo snapshot. |
| Update com formulario/fila pendentes | Estado duravel preservado, ativacao segura, compatibilidade de schema/API/bridge e retomada. |
| Pacote corrompido, assinatura/origem invalida ou replay | Rejeitar candidata; manter versao saudavel e dados. |
| Download/ativacao interrompidos ou crash do novo app | Em assets, fallback compativel quando suportado; em binario, recuperacao pelo canal real. Nao prometer downgrade silencioso nem apagar dados para reinstalar. |
| Mudanca de plugin/permissao nativa | Nova release binaria pelo canal correto; nao fingir que deploy web atualizou o APK. |
| APK release em aparelho e offline provisionado | Mesmo artefato assinado/identificado abre, responde, conserva fila e atualiza pelo canal ensaiado. |
| Interrupcao entre dados e outbox | Uma transacao confirma ambos ou nenhum; sem sucesso visual antecipado nem entidade sem evento correspondente. |
| Recibo perdido ou fora de ordem | Consultar/repetir mesmo ID, recuperar resultado duravel e comparar versao causal; falta de ACK permanece desconhecimento ate reconciliar. |
| Fechamento offline e cancelamento do escritorio | Exercitar nao aplicado comprovado, aplicado antes do fechamento e desconhecido; aplicar politica correspondente, preservar evidencias e alertar, sem sobrescrever snapshot integral. |
| Liberacao forcada e fechamento atrasado | Incremento/validacao atomicos de geracao; escrita velha nao substitui nova; fechamento conserva evidencia para reconciliacao autorizada. |
| Muitos aparelhos, evento invalido e dependencias | Lotes/concorrencia limitados, justica, erro definitivo fora do retry infinito; independentes avancam e dependentes mostram motivo. |
| Android, iOS e Windows escolhidos | Mesmos contratos/testes de negocio, adaptadores reais, login frio offline e fila duravel; build, assinatura/update e evidencia separados por destino. |

Fiscal confronta trace/artefato e diff, nao apenas o resumo do executor.
Nao certificar performance no aparelho por build, print, teste de parser,
types, numero de arquivos ou texto "offline first". Nao desativar permissao,
integridade, idempotencia ou durabilidade para atingir um tempo.

### Autenticacao offline

Aplicar quando entrada offline estiver autorizada, pelo [contrato de autenticacao](offline-atualizacao.md#autenticacao-e-autorizacao-sem-internet). Prova do pacote documental nao executa esses casos no app; registrar NAO_EXECUTADO sem ambiente/aparelho pertinente.

| ID | Cenario | Resultado exigido |
|---|---|---|
| AUTH-01 | Primeiro login sem rede com pacote offline autorizado | Importar somente pacote valido do contexto; usuario/senha validos liberam apenas a concessao local, sem chamada obrigatoria de API. |
| AUTH-02 | Encerrar/reiniciar com rede ausente e concessao valida | Abrir shell/login locais, autenticar e executar a tarefa offline; nenhuma espera por DNS, versao ou token remoto. |
| AUTH-03 | Senha incorreta repetida e reinicio | Negar acesso; contador/atraso persistem; nao registrar senha nem oferecer bypass. |
| AUTH-04 | Token da API expirou; concessao local ainda valida | Login e capacidade local continuam; sincronizacao pede reautenticacao pertinente sem perder fila. |
| AUTH-05 | Concessao expirada, relogio retrocedido ou tempo incerto | Aplicar limite especifico do perfil, preservar pendencias e informar recuperacao; nao inventar validade nem apagar dados. |
| AUTH-06 | Trocar usuario, empresa ou instalacao; copiar pacote | Isolar dados/fila; rejeitar destinatario errado, adulteracao/replay indevido; nenhum envio A autenticado como B. |
| AUTH-07 | Revogacao aconteceu enquanto offline; depois reconectar | Declarar limite enquanto desconhecida; ao conhece-la bloquear capacidades afetadas e reconciliar fila com autorizacao, sem aplicar tudo automaticamente. |
| AUTH-08 | Instalar sem identidade/concessao ou com pacote invalido | Estado nao provisionado e caminho autorizado de preparo; sem usuario ficticio, senha embutida ou carregamento infinito. |

## Conferencia do inventario

Ao revisar pagina/recurso, confrontar o [inventario e seus 31 criterios](construcao.md#inventario-de-desempenho-por-tela-e-recurso)
com pedido, mapa, codigo, contratos, configuracao ativa e evidencias pertinentes.
Derivar a cobertura independentemente do resumo do construtor: todos os IDs
precisam de classificacao ou vinculo ao dono comum, incluindo usos/estados da
tela inteira e capacidades preservadas fora do diff, em toda passagem.
Conferir a [cobertura por dominio](../../analisar/SKILL.md#cobertura-integral-da-tela-por-dominio);
reuso de prova valida reduz repeticao de ensaios, nao a reconciliacao da cobertura.
Lista parcial nao vira completa por conter somente os itens feitos.

Conferir se a consulta antecedeu a escrita dependente e se cada conclusao tem
fonte/revisao e alcance. Se a etapa foi omitida, registrar a omissao e realizar
consulta, revisao/correcao e nova conferencia reais; nao inventar leitura
retroativa nem reescrever codigo conforme somente para aparentar a ordem.

Para cada item/local, conferir separadamente aplicabilidade e motivo,
implementacao encontrada/delta, resultado da verificacao e o que falta/por que.
Inspecao de codigo pode comprovar uma propriedade estatica, mas nao substitui
resposta HTTP, consulta executada, trace, teste de falha ou tempo quando esses
forem a evidencia exigida. Reconciliar evidencias herdadas com recurso, ambiente
e condicoes atuais; mudanca invalida somente a prova dependente.

| Caso de conferencia | Resultado exigido |
|---|---|
| Item omitido, NAO_SE_APLICA sem motivo ou lista so dos concluidos | Corrigir cobertura/classificacao; falta de acesso ou escopo e limite, nao inexistencia. |
| Codigo/configuracao existe, mas comportamento pertinente nao foi exercitado | IMPLEMENTADO/PARCIAL conforme fonte e NAO_EXECUTADO na verificacao; nao declarar ganho medido. |
| Fonte comum verificada, mas rota/origem/ambiente consumidor mudou | Revalidar o vinculo e o efeito atingidos antes de herdar PASSOU. |
| Dez itens conferidos e restante desconhecido | Inventario/cobertura parcial; completar triagem dos IDs sem inventar verificacao. |
| Todos os IDs classificados, varios itens sem implementacao/prova | Inventario completo pode ter atendimento parcial; nao declarar tela otimizada/conforme integralmente. |
| Ajuste local com achado independente preexistente | Preservar achado/limite e concluir somente o recorte comprovado; nao exigir provisionamento/refatoracao global. |
| Item aplicavel faltante apenas anotado, sem correcao nem proposta | Cobrar a correcao ja autorizada ou a proposta concreta de ajuste/levantamento, preservando o alcance e o estado factual. |
| Falha aplicavel no alcance ou verificacao indispensavel ausente | Retornar correcao/reteste ou declarar parte bloqueada; nao dispensar requisito para fechar. |
| Skeleton rapido, UI otimista ou stream usados como prova de conclusao | Conferir primeira tarefa, persistencia/efeito oficial ou fim real do stream separadamente. |
| Mais cache/instancias/telemetria adicionados sem demonstrar necessidade | Conferir custo, limites e autorizacao; infraestrutura extra nao comprova otimizacao. |

Entregar no registro de revisao existente os IDs/locais analisados, o que ja
existia, o que mudou, o que passou/falhou/nao foi executado e os motivos dos
nao aplicaveis/indefinidos. O resumo pode agrupar resultados, mas cada item
permanece rastreavel no dono. Preservar lacunas fora do lote; nao esconde-las
nem tornar todo ajuste dependente de medi-las. Fiscal tecnico nao substitui
aceite visual quando houve efeito de interface.

Conferir as [propostas de ajuste](construcao.md#achados-e-proposta-de-ajuste):
IDs/locais, fato, mudanca sugerida ou levantamento, beneficio esperado, impacto,
dependencias e verificacao prevista. Confirmar que foram apresentadas no
alcance pertinente; anotar pendencia silenciosa nao satisfaz essa etapa.
Proposta aceita segue a execucao autorizada, sem marcar o item como feito antes.

Encaminhar somente checks aplicaveis e exigidos ao perfil/runner adotado.
O avaliador abaixo verifica medicoes fornecidas; nao valida este inventario
documental nem aceita NAO_SE_APLICA como PASSOU. Nao colocar os 31 IDs em
required_checks indiscriminadamente. Guardas da distribuicao protegem presenca
e roteamento da lista, sem medir o consumidor nem provar obediencia da IA.

## Avaliador de evidencias

Executar o script desta skill com Python 3.10+; nao precisa instalar pacotes.
Ele e uma guarda de resultados fornecidos, nao runner de navegador/aparelho.

```sh
python3 CAMINHO_DA_SKILL/scripts/verificar_desempenho.py \
  --profile PERFIL_APROVADO.json \
  --report RELATORIO_CANDIDATO.json \
  --revision SHA_COMPLETO_TESTADO \
  --evidence-root PASTA_DAS_EVIDENCIAS
```

Em otimizacao/comparacao, exigir `--baseline RELATORIO_ANTERIOR.json` e o
vinculo aprovado desse baseline no perfil. Primeira medicao sem baseline
precisa de motivo registrado e nao pode alegar regressao comparada.
Reutilizar o perfil/runner/evidencias do projeto; so materializar JSON quando
essa guarda for adotada. O [exemplo](../assets/perfil-desempenho.exemplo.json)
tem estado PROPOSTO: adaptar dispositivos, cenarios, checks, budgets e origem
da decisao antes de adota-lo; nao trocar o estado para simular aprovacao.

Contrato JSON do perfil:

- `schema_version: 1`, `profile_id`, `state: "APROVADO"`, `decision_ref`.
- `environment`: `device`, `os`, `runtime` e `physical_device`; a exigencia
  de aparelho fisico e controlada por `require_physical_device`.
- `max_regression_pct` e `budgets`: IDs unicos com `unit`, `stat`
  (`max`/`p50`/`p75`/`p95`/`p99`), `limit`, `min_samples`, `scenario`,
  `network`, `dataset` e `cache`.
- `required_checks`: IDs de cenarios funcionais que precisam de evidencia.
- `baseline`: `policy: "required"` para otimizar/comparar, com `revision`,
  `report_sha256` e `profile_sha256` do relatorio anterior exato. O perfil
  anterior pode ter outro hash; dispositivo/cenario/rede/dataset/cache/unidades
  precisam coincidir com os atuais. Primeira medicao usa `policy: "initial"` e
  `reason` documentado, sem afirmar comparacao; nao e dispensa para otimizacao.

Contrato JSON do relatorio:

- `schema_version: 1`, `profile_id`, `profile_sha256` (bytes exatos do perfil),
  `revision` (40 hex), `build_id`, `build_mode` (`release`/`production`),
  `evidence_type: "MEASURED"`, `environment` e `measured_at` (ISO 8601 com fuso).
- `metrics`: um item por budget com `id`, `unit`, `scenario`, `network`,
  `dataset`, `cache`, `samples` numericas nao negativas e `evidence`.
- `checks`: um item por check exigido com `id`, `status: "PASSOU"` e `evidence`.
- Cada `evidence` e lista nao vazia de objetos `path` relativo a raiz e
  `sha256` do arquivo real. Paths externos/symlinks e hashes divergentes falham.
  Referenciar capturas que permitam ao fiscal confrontar amostras e condicoes.

`count`/`bytes` usam amostras inteiras; `ratio` usa fracao de zero a um.
Data no futuro alem de cinco minutos de tolerancia falha. O baseline pode
exceder o teto atual e nao precisa ter todos os checks funcionais aprovados:
serve de comparacao, nunca de dispensa para os checks do candidato. O hash do
relatorio e a revisao vinculados impedem escolher outro baseline ao executar.

Percentil usa nearest rank (`ceil(p * n / 100)`), informado na saida.
Entrada ausente, duplicada, malformada, nao finita, perfil proposto, SHA/condicao
divergente, check sem execucao/evidencia ou limite excedido resulta em saida 1.
Nao preencher relatorio com numeros inventados. Hash e formato validos nao
atestam a origem verdadeira da medicao: o fiscal ainda verifica os artefatos.
Uma execucao aprovada vale apenas para esse perfil, candidato e alcance.

## Fontes tecnicas

- [Core Web Vitals e limiares](https://web.dev/articles/vitals).
- [User Timing para marcos de aplicacao](https://developer.mozilla.org/en-US/docs/Web/API/User_Timing_API).
- [Android: tempo de inicializacao](https://developer.android.com/topic/performance/vitals/launch-time).
- [Android: Macrobenchmark](https://developer.android.com/topic/performance/benchmarking/macrobenchmark-overview).
