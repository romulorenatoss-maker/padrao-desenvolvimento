# Receita de construcao para abertura e resposta rapidas

## Indice

- [Inventario por tela e recurso](#inventario-de-desempenho-por-tela-e-recurso)
- [Criterios de desempenho](#criterios-de-desempenho)
- [Perfil e estrutura](#perfil-e-estrutura)
- [Sequencia de abertura](#sequencia-de-abertura)
- [Interacao e carregamento](#interacao-e-carregamento)
- [Persistencia e contratos](#persistencia-e-contratos)
- [Preparacao do APK](#preparacao-do-apk)
- [Fontes tecnicas](#fontes-tecnicas)

## Inventario de desempenho por tela e recurso

Ao analisar, criar, editar ou revisar uma pagina/capacidade web ou mobile,
consultar seu inventario antes da escrita. Na primeira passagem sem inventario,
triar os 31 criterios abaixo a partir do mapa da tela, fontes e dependencias
reais. Incluir abas, modais, buscas/autocompletes, listas e estados acionados
pertinentes. Criterio pode atingir varios locais: conferir cada uso ou grupo
com implementacao/condicoes equivalentes, identificando os locais cobertos.
Os IDs PERF-01 a PERF-31 identificam criterios, nao substituem DNA funcional.

Guardar a aplicacao local no TELA.md/documento dono existente, junto do mapa e
por referencia ao [perfil tecnico](../../../templates/PADRAO_TECNICO.md#inventario-de-desempenho).
API/consulta/job guardam contrato no seu dono; CDN, compressao, cache comum,
pool, regioes, escala e observabilidade ficam no TRD/processo de infraestrutura
equivalente. A tela aponta para o trecho comum, recurso, revisao e ambiente
efetivamente consumidos. Nao copiar configuracoes nem criar um arquivo por item.

Manter separados os campos abaixo, em tabela/bloco equivalente preenchido:

| Campo do inventario | Registro factual |
|---|---|
| Item e local | PERF-##, rota/operacao/regiao, modo e DNAs existentes; ocorrencias cobertas. |
| Dono e contrato | Link/ancora, fonte/revisao, criterio esperado, mecanismo compartilhado e configuracao pertinente. |
| Aplicabilidade | APLICA, NAO_SE_APLICA ou A_DEFINIR, sempre com condicao e motivo verificaveis. |
| Implementacao | IMPLEMENTADO, PARCIAL, NAO_IMPLEMENTADO ou NAO_VERIFICADO, com arquivos/configuracao; usar NAO_SE_APLICA somente quando a pratica nao se aplicar. |
| Acao no lote | Ja existia e foi preservado, alterado agora, herdado por referencia ou somente analisado/nao alterado neste lote; identificar o delta real. |
| Verificacao | PASSOU, FALHOU, NAO_EXECUTADO ou NAO_SE_APLICA, sem converter implementacao em prova de resultado. |
| Evidencia e validade | Inspecao/teste/medicao, esperado e observado, fonte/candidata, artefato/ambiente, dados/rede/cache/aparelho pertinentes, data e local recuperavel. |
| Limite e motivo | O que falta saber, implementar ou comprovar e por que; dependencia/decisao/impedimento concreto. |

Nao omitir IDs da triagem; itens com a mesma justificativa podem compartilhar
um registro que os enumere. NAO_SE_APLICA exige ausencia da condicao de uso ou
decisao tecnica sustentada, nao falta de acesso, ferramenta, tempo ou escopo.
Redis ausente nao prova que cache seja desnecessario. Configuracao encontrada
nao prova resposta HTTP, deploy, trace ou uso real. Perfil APROVADO nao prova
implementacao nem aprova automaticamente todos os consumidores.

Em TODA passagem, reconciliar a cobertura dos 31 criterios e seus usos/estados
na tela inteira, incluindo capacidades preservadas fora do diff, conforme a
[cobertura por dominio](../../analisar/SKILL.md#cobertura-integral-da-tela-por-dominio).
Confrontar inventario e fontes atuais para descobrir usos/requisitos omitidos
e reavaliar aplicabilidade/limites; classificacao anterior nao dispensa essa
conferencia. Reaproveitar o inventario e as provas validas, sem reconstrui-los
do zero; reexecutar somente testes afetados ou necessarios a risco/lacuna concreta.
Nao repetir ensaios de infra inalterada por correcao local. Mudanca de origem,
rota, build, dataset, contrato, ambiente ou configuracao invalida a evidencia
dependente. Fonte comum verificada so sustenta a tela quando seu vinculo
efetivo e as condicoes tambem conferem.

Aplicar as regras pertinentes no alcance autorizado e corrigir falhas desse
alcance; achado independente fica factual, sem virar NAO_SE_APLICA para fechar
o lote. Registrar tarefas/perguntas abertas na temp privada ja prevista, por
referencia a lacuna no dono; nao duplicar backlog no inventario. Uma inspecao
nao autoriza refatorar outras telas, contratar servicos ou mover producao.
Respeitar pedido somente leitura. Esta passagem e trabalho da IA/fiscal;
nao instalar varredura dos 31 itens em cada navegacao do usuario.

### Achados e proposta de ajuste

Antes de encerrar a edicao/revisao, tratar cada item aplicavel ausente, parcial,
falho ou sem verificacao exigida. Corrigir e conferir o que ja estiver no
alcance autorizado; para o restante, apresentar proposta concreta por ID/local,
agrupando somente ajustes coerentes. Informar fato encontrado, ajuste sugerido,
beneficio esperado sem ganho inventado, prioridade/motivo, impacto em visual,
funcao, dados ou infraestrutura, dependencias e como verificar o resultado.
Se aplicabilidade for A_DEFINIR, propor o levantamento necessario, sem inventar
uma otimizacao antes de conhecer o problema. Nao pedir de novo autorizacao ja dada.

Registrar proposta/tarefa aberta no plano/temp existente e apresenta-la ao
responsavel; o dono permanente conserva estado factual, limite e referencias.
Proposto nao vira implementado/verificado. Na entrega, identificar o que foi
corrigido e o que foi proposto, nao apenas dizer que ha pendencias. Proposta
de melhoria independente nao bloqueia a conclusao do ajuste comprovado, mas
sua ausencia nao cumpre a obrigacao de apresentar os achados pertinentes.

## Criterios de desempenho

Usar os mecanismos existentes e a stack escolhida; cumprir o contrato quando
a condicao se aplicar. Comparar custo/beneficio antes de acrescentar servico,
dependencia, cache, worker ou camada de renderizacao. Valores de debounce,
timeout, pagina, pool e cache pertencem ao perfil local, com motivo/medida;
nao impor numeros universais. Preservar seguranca, semantica e visual aprovado.
Dados seguem [DADOS](../../../references/DADOS.md#desempenho-e-prova-de-consolidacao),
acesso/telemetria seguem [seguranca](../../seguranca/SKILL.md), estados visuais
seguem [interface](../../interface/SKILL.md) e resultados seguem
[medicao e aceite](medicao-aceite.md#conferencia-do-inventario).

| ID | Pratica e aplicabilidade | Contrato e evidencia pertinente |
|---|---|---|
| PERF-01 | Skeleton: regiao assincrona com espera perceptivel e conteudo ainda desconhecido. | Reutilizar estado de carregamento aprovado, reservar geometria, acessibilidade e movimento reduzido; preservar dados ja conhecidos e nao criar espera artificial. Conferir carregando/vazio/erro/conteudo e medir primeira tarefa utilizavel separadamente. |
| PERF-02 | WebP/AVIF: imagens raster servidas pela pagina. | Preferir formato moderno quando bytes, qualidade e custo de decodificacao forem adequados aos clientes; tamanhos responsivos/miniaturas, dimensoes e fallback quando necessario. Preservar SVG/vetor apropriado; conferir arquivo efetivamente servido e bytes, nao apenas extensao. |
| PERF-03 | Deduplicacao: leituras API equivalentes simultaneas ou repetidas sem necessidade. | Reutilizar uma consulta em voo/cache valido por operacao, parametros, usuario/empresa/permissao e contexto. Conferir rede em montagem, troca de aba e navegacao; evitar listeners/polls duplicados. Nao fundir mutacoes distintas; efeito repetido usa idempotencia propria. |
| PERF-04 | Debounce: busca e autocomplete que disparam trabalho durante digitacao. | Aplicar intervalo adequado do perfil sem atrasar o texto digitado; preservar confirmacao explicita, cancelar quando suportado e descartar resposta obsoleta por identidade/contexto. Ensaiar digitacao rapida, resposta fora de ordem e troca de empresa; medir chamadas e resposta. |
| PERF-05 | Paginacao: API/consulta de colecoes potencialmente crescentes. | Filtrar e limitar na origem, impor teto no servidor, ordenar de modo estavel com desempate e cursor/offset adequado. Medir itens/bytes/consultas; nao baixar tudo para recortar ou contar. Exportacao completa e operacao distinta, com limites/fila quando pertinente. |
| PERF-06 | CDN: entrega de estaticos quando topologia/volume/latencia justificarem. | Reutilizar CDN do provedor quando adequada; registrar origem, cache, versionamento e invalidacao. Conferir resposta/latencia e falha do destino; nao cachear resposta privada publicamente nem tornar CDN requisito da abertura offline com assets locais. |
| PERF-07 | Fila de jobs: tarefa lenta que pode concluir depois da interacao. | Reutilizar worker/fila duravel com ID/status, idempotencia, retry/backoff limitados, timeout/lease, concorrencia e recuperacao/falhas. Confirmar aceite duravel antes de dizer agendado; conclusao e separada. Testar reentrega/crash; nao adiar validacao critica nem confundir job, Web Worker e outbox offline. |
| PERF-08 | N+1: consulta/chamada por linha ou entidade em uma colecao. | Usar lote/join/projecao pertinente, preservando cardinalidade e autorizacao. Medir numero de idas e volume em pagina representativa; nao trocar N+1 por join que multiplica dados ou busca ilimitada. |
| PERF-09 | Brotli/gzip: respostas HTTP compressiveis. | Negociar Accept-Encoding/Content-Encoding e Vary corretos; conferir headers e bytes recebidos no ambiente real. Nao recomprimir midia ja comprimida; medir CPU e, em streaming, flush/buffering por rota, sem desativar compressao globalmente por tentativa. |
| PERF-10 | Redis/cache de dados: leituras repetidas com ganho e tolerancia a desatualizacao demonstrados. | Reutilizar cache adequado; Redis quando houver necessidade. Definir chave isolada por contexto/permissao, TTL/invalidacao, limite de memoria, protecao contra recomputacao simultanea e falha/recuperacao. Conferir hit/miss, escrita, troca de contexto e indisponibilidade; cache nao concede acesso nem substitui fonte oficial. |
| PERF-11 | Dependencias sem uso: pacotes/imports/recursos do cliente ou servidor. | Comprovar desuso incluindo imports dinamicos, build, plugins e consumidores; retirar dependencias exclusivas e reconciliar manifesto/lockfile. Conferir build/cadeia afetada e bytes quando objetivo for bundle; busca vazia nao autoriza remover. |
| PERF-12 | Timeout: chamadas a APIs/servicos externos. | Definir limites de conexao, inatividade/resposta e total conforme cliente/operacao, cancelamento e erro recuperavel; retry so quando seguro, limitado e com backoff/jitter. Testar lentidao/queda; timeout ou abort local nao prova que mutacao remota nao ocorreu. |
| PERF-13 | Streaming de IA: resposta interativa incremental suportada pelo provedor/canal. | Encaminhar deltas/eventos conforme chegam, medir primeira parcela e conclusao, tratar parcial/erro/cancelamento, renderizar lotes pequenos e conferir proxy/buffering. Nao simular digitacao apos receber tudo nem exigir um evento por token; sanitizar conteudo incremental e preservar decisao/moderacao exigida pelo fluxo. |
| PERF-14 | UI otimista: acao reversivel cujo contrato permita antecipar apresentacao. | Mostrar estado pendente, manter ultimo confirmado e reconciliar/voltar em recusa ou conflito. Efeito oficial/financeiro depende da confirmacao adequada; offline exige recibo duravel conforme contrato. Ensaiar sucesso, erro, repeticao e concorrencia; feedback nao e falso salvo. |
| PERF-15 | Lazy loading: imagens fora da primeira area util e do caminho critico. | Adiar carregamento com mecanismo nativo/compativel e dimensoes reservadas; conferir rolagem e trafego. Nao aplicar lazy a imagem principal/LCP; preservar descoberta/prioridade dos recursos essenciais. |
| PERF-16 | Paralelismo: requisicoes realmente independentes. | Disparar com concorrencia limitada e falhas/cancelamento isolados; manter dependencias de sessao, permissao e ordem. Conferir waterfall e tempo util; nao esperar todos os complementos para liberar a tela nem disparar lote ilimitado. |
| PERF-17 | Indices: consultas frequentes/custosas com plano e seletividade pertinentes. | Usar filtros, joins, ordenacao, cardinalidade e custo de escrita para decidir; conferir plano/tempo antes e depois. Nao criar indice por coluna por rotina. EXPLAIN ANALYZE executa a consulta: usar ambiente/operacao autorizados; migration segue contrato de dados. |
| PERF-18 | OpenTelemetry: diagnostico por etapas de requisicoes lentas/distribuidas. | Reutilizar instrumentacao existente ou OTel quando adotado, propagacao de contexto e spans de API/banco/provedor com exportacao em lote, amostragem e limite de custo. Capturar trace real correlacionado e sanitizado; nao coletar corpos, tokens ou dados pessoais por padrao. Configurado sem captura nao e verificado. |
| PERF-19 | Proximidade app/banco: comunicacao remota no caminho critico. | Registrar regioes/rede/topologia reais e medir latencia entre aplicacao e banco; preferir proximidade quando compativel com disponibilidade, residencia e custo. Mudanca de regiao exige alcance/autorizacao e recuperacao; nome da regiao sozinho nao prova latencia. |
| PERF-20 | Renderizacao no servidor/build: conteudo cuja entrega inicial possa se beneficiar. | Escolher SSR/SSG/CSR ou combinacao pela tarefa, personalizacao, atualidade e perfil offline, preservando a stack adequada. Medir TTFB, JS/hidratacao e interatividade; build nao inclui dados privados. Nao reescrever toda tela por sigla nem confundir HTML recebido com tarefa pronta. |
| PERF-21 | Terceiros: scripts/widgets nao essenciais a primeira tarefa. | Adiar por defer/async/import ou gatilho adequado, preservando ordem/dependencias e consentimento pertinente. Conferir rede/CPU/falha sem bloquear tarefa; nao adiar controle de seguranca indispensavel nem inserir terceiro que o projeto nao usa. |
| PERF-22 | JavaScript por pagina: app com rotas/recursos que nao sao todos essenciais na entrada. | Separar entradas/chunks por uso e carregar recursos pesados sob demanda; verificar grafo/bundle e rede inicial, dependencias transitivas e duplicacao. Um arquivo por funcao nao basta; nao introduzir build/framework apenas para satisfazer o item em pagina simples. |
| PERF-23 | Virtualizacao: lista longa cujo DOM/layout custe trabalho relevante. | Combinar janela de renderizacao com paginacao na origem; preservar foco, teclado, leitura assistiva, selecao e altura/rolagem. Medir DOM/jank/memoria e acessibilidade; lista curta nao exige virtualizador. |
| PERF-24 | Projecao: consultas/payloads com campos alem do necessario ao contrato. | Solicitar/retornar somente colunas autorizadas usadas, incluindo identidade/cursor/versao necessarios; nao SELECT * nem objetos privados descartados apenas no frontend. Conferir SQL, payload e consumidores. |
| PERF-25 | Pool: conexoes ao banco/servico reutilizaveis no runtime adotado. | Reutilizar pool/driver adequado, limite total somando instancias/workers, espera/timeout e devolucao em erro. Conferir saturacao/latencia e compatibilidade de transacao/sessao/prepared statements no modo escolhido; nao abrir pool novo por requisicao. |
| PERF-26 | Re-render: atualizacoes de UI que repetem trabalho desnecessario. | Estado localizado, seletores/keys estaveis e atualizacao do afetado; cleanup de listeners/timers. Usar profiler para medir renders/DOM/heap; memoizacao somente com beneficio, preservando consistencia e sem remontar a pagina em cada toque. |
| PERF-27 | Cache de estaticos no navegador: recursos HTTP reutilizaveis. | Assets versionados/hash podem ter cache longo/immutable; HTML/configuracao/manifesto/SW seguem revalidacao e atualizacao compatibilizadas. Conferir headers, cache frio/quente e nova versao; nao aplicar cache publico a privado nem conservar HTML antigo indefinidamente. |
| PERF-28 | Varias instancias: carga/disponibilidade justificam escala horizontal. | Medir capacidade antes de escalar; balanceamento, readiness, drenagem, sessao/arquivos compartilhados, jobs idempotentes e teto do banco/pools. Conferir concorrencia/falha no alcance; uma instancia suficiente nao exige mais por checklist. |
| PERF-29 | Fontes: webfonts usadas na interface. | Preferir hospedagem propria/embarcada quando adequada, respeitar licenca, limitar familias/pesos/subsets realmente usados e politica font-display/fallback. Medir bytes, conexoes, texto visivel e deslocamento; preload so essencial, preservar tipografia aprovada e caracteres necessarios. |
| PERF-30 | RUM: experiencia real em ambiente com usuarios. | Definir coleta de campo por versao/rota/dispositivo/rede, metricas/alertas e canal existentes, amostragem, privacidade e orcamento. Conferir recebimento de amostras sanitizadas; sem trafego/amostra registrar limite. Laboratorio nao representa usuarios reais e telemetria nao deve bloquear a interacao. |
| PERF-31 | Celular e rede lenta: paginas pertinentes ao uso mobile e caminho de rede. | Testar build de producao, aparelho/perfil, volume representativo, rede lenta, cache frio/quente e offline quando contratado; comparar baseline/candidato. Separar emulacao/throttling de aparelho fisico; falta de dispositivo e NAO_EXECUTADO, sem certificar velocidade por screenshot/score. |

## Perfil e estrutura

Usar a raiz/convencao existente. A tabela e referencia para a primeira
capacidade de um frontend TypeScript autorizado, nao ordem para criar
arquivos vazios. Em JavaScript manter responsabilidades com contratos
documentados; em React, a view pode ser TSX. Separacao de arquivos nao implica
baixar um script separado para cada arquivo: o build define chunks por uso.

| Arquivo de referencia | Responsabilidade, entrada e limite |
|---|---|
| `src/app/iniciar.ts` | Compor dependencias, abrir sessao local/primeira tela, registrar lifecycle e tempos. Nao sincronizar toda a base nem importar todos os modulos. |
| `src/modules/execucao/ui/ExecucaoView.ts` | Renderizar estado/projecao e emitir intencoes. Sem SQL, IndexedDB, token, API ou regra oficial dentro do componente. |
| `src/modules/execucao/application/registrar-acao.ts` | Validar a intencao local e pedir uma transacao ao repositorio; devolver recibo local/pendencia. Nao fazer duas gravacoes independentes para entidade e fila. |
| `src/modules/execucao/domain/contratos.ts` | Tipos, IDs, unidades, estados e versoes compartilhados do dominio. Nao duplicar o contrato por tela. |
| `src/modules/execucao/data/repositorio-local.ts` | Consultar projecoes/indexes paginados; transacionar dados e outbox por usuario/empresa. Nao carregar a tabela inteira para montar o primeiro item. |
| `src/platform/web/armazenamento.ts` | Adaptador IndexedDB, transacoes/migrations, erros de quota e troca de contexto. Nunca usar localStorage para uma base operacional crescente. |
| `src/platform/android/armazenamento.ts` | Adaptador SQLite/bridge quando adotado, com mesma semantica observavel. Plugin exige manutencao/compatibilidade conferidas; SQLite nao e criptografia por si. |
| `src/sync/coordenador.ts` | Conciliar outbox e deltas remotos com concorrencia limitada, prioridade e cancelamento; uma rodada ativa por contexto. |
| `src/updates/coordenador.ts` | Checar/baixar/validar e ativar versao em ponto seguro, sem bloquear entrada regular. Seguir o contrato de atualizacao. |
| `src/platform/contratos.ts` | Portas minimas realmente usadas para persistencia, rede, relogio e lifecycle. Sem framework de abstracoes universais. |
| `capacitor.config.ts` e `android/` | Configuracao e projeto Android quando o APK fizer parte do lote. Assets compilados locais; configuracao de release separada de desenvolvimento. |
| Testes e documentos no destino existente | Fluxo real, isolamento, falhas, budgets e build; nao copiar o exemplo como evidencia de implementacao. |

A raiz comum so e extraida quando existirem consumidores reais. Codigo de
dominio nao importa WebView, DOM, React ou Capacitor. Isolar deteccao de
plataforma na composicao/adaptadores; nao espalhar `if Android` por botoes.
Backend continua no dono atual; evitar dois sistemas independentes de regra.

## Sequencia de abertura

Construir e instrumentar nesta ordem:

1. **Entrada do processo/documento:** carregar somente shell, estilos criticos,
   fonte local/fallback e codigo necessario a primeira acao.
2. **Contexto local:** abrir armazenamento com migration minima compativel e
   conferir identidade/empresa/concessao offline. Nao pedir GPS, push, contatos
   ou atualizar pacotes antes disso. Nao retirar validacao de acesso para acelerar.
3. **Primeira projecao:** consultar campos e indices da primeira pagina/viewport
   com filtro/ordenacao estaveis. Fazer autorizacao e integridade pertinentes
   sobre esse conjunto ou projecao validada equivalente.
4. **Tela utilizavel:** mostrar dados locais autorizados, estado de sincronizacao
   verdadeiro, handlers e acao principal operantes. Registrar marco so depois
   de a tarefa poder ser executada; medir tambem sua conclusao.
5. **Trabalho posterior:** agendar envio/recebimento incremental, atualizacao,
   contadores e prefetch limitado. Pausar/ceder CPU/IO quando houver interacao;
   falha auxiliar tem tratamento independente.

Nao colocar `await sincronizarTudo()`, atualizacao, inventario completo, hash de
toda a base, bootstrap de todas as abas ou `Promise.all` de dependencias
opcionais antes da primeira tela. Um `async` com parse/loop pesado continua
ocupando a thread da interface; timer zero nao prova ausencia de bloqueio.

**Paginar de ponta a ponta:** limitar consulta, verificacao, transformacao,
serializacao, ponte e renderizacao. `listarTudo().slice(0, 50)` continua lendo
tudo. Buscar blocos em loop ate acabar e depois recortar tambem falha. Manter
projecoes/indices de forma incremental, com consistencia, invalidacao e
integridade equivalentes; nao simplesmente apagar verificacoes de seguranca.
Medir com volume operacional alto para descobrir custo proporcional ao total.

**Preparar o shell uma vez:** produzir assets estaticos no build e validar
pacotes na instalacao/atualizacao. Nao reconstruir HTML completo, reescrever CSS,
incorporar todos os recursos em base64 ou transferir a pagina inteira pela ponte
a cada abertura. Verificar integridade na leitura conforme o modelo de ameaca,
com manifestos/indices e caches validos; hash aprovado no passado nao autoriza
conteudo mutavel atual. Batches e projecoes pequenas limitam custo sem remover
isolamento, verificacao de origem ou autenticidade.

Distinguir quatro entradas: primeiro acesso sem dados, abertura fria com dados,
retomada de processo e troca de rota. Nao usar cache aquecido para provar
primeira instalacao. Sem dados locais, exibir estado honesto de provisionamento
ou indisponibilidade; nunca fabricar tarefas nem aguardar infinitamente.

## Interacao e carregamento

| Construir | Evitar e medir |
|---|---|
| Entrada/chunk por rota ou capacidade; import sob demanda | Importar painel administrativo, mapa, editor, PDF, graficos ou todas as abas na Execucao. Separar arquivo sem reduzir import inicial nao resolve. |
| Estado com dono unico; seletores e atualizacao do item afetado | Recarregar documento/WebView ou renderizar lista inteira a cada toque/autosave/sync; estado duplicado que exige conciliacao constante. |
| Consulta paginada + virtualizacao quando o DOM exigir | Milhares de linhas/componentes invisiveis. Virtualizar DOM sozinho nao reduz consulta nem serializacao. Preservar foco, teclado e acessibilidade. |
| Busca com debounce adequado, cancelamento e identidade da requisicao | Resposta atrasada sobrescrevendo filtro/empresa atual; polls sobrepostos, retry sem limite e listeners duplicados. |
| Worker/isolate para CPU pesada comprovada | JSON gigante, hashes, compressao ou imagem na thread da UI; transferir buffers/deltas quando disponivel e medir custo de copia/ponte. |
| Imagens dimensionadas, thumbnails e limites de anexos | Base64 em JSON/estado/global/localStorage; decodificar fotos originais para miniatura. |
| Atualizacao incremental e batches curtos | Consultas N+1, varredura completa por badge e locks longos na fila/banco durante interacao. |
| Liberar listeners, timers, observadores e recursos ao sair | Crescimento de heap apos cada ida/volta de tela; assinatura realtime duplicada. |
| Fontes/assets essenciais embarcados ou cacheados no perfil offline | CDN obrigatoria no primeiro toque, fontes bloqueantes, videos/imagens pesadas antes do conteudo util. |
| Feedback imediato, estado honesto e erro recuperavel | Spinner rapido usado para esconder demora da gravacao; esconder botao/funcao para cumprir budget. |

No servidor, aplicar a fonte de [desempenho de dados](../../../references/DADOS.md#desempenho-e-prova-de-consolidacao):
escopo autorizado, campos limitados, paginas, consultas em lote e indices
comprovados. Medir DNS/conexao, TLS, TTFB, cold start, pool, consulta, bytes e
renderizacao; nao culpar o navegador por espera do backend ou vice-versa.

## Persistencia e contratos

Definir interfaces pequenas que permitam testar o comportamento dos adaptadores.
Contrato minimo ilustrativo, a adaptar ao dominio e nao copiar como API pronta:

```ts
interface RepositorioExecucao {
  lerPagina(escopo: EscopoAutorizado, cursor?: string): Promise<PaginaLocal>;
  registrarComPendencia(comando: ComandoLocal): Promise<ReciboLocal>;
}
// registrarComPendencia confirma UMA transacao de dados + outbox.
// ReciboLocal identifica operacao e estado PENDENTE, nunca aceite do servidor.
interface Sincronizador {
  solicitarRodada(escopo: EscopoAutorizado): void;
  encerrarContexto(): Promise<void>;
}
// A abertura aguarda lerPagina; nao aguarda uma rodada de sincronizacao.
```

Especificar cancelamento, erros, schema, tenant/usuario, concorrencia e limites
nos contratos reais. Os tipos ilustrativos acima sao vocabulario, nao
implementacao. Testar IndexedDB e SQLite com a mesma suite de comportamentos.
Nao usar uma implementacao em memoria como prova de durabilidade.

Aplicar [offline e atualizacao](offline-atualizacao.md). A migracao de fila
legada importa pendencias de forma transacional/idempotente, valida contagem e
IDs e preserva a origem ate confirmar recuperacao; nunca limpar localStorage
antes de confirmar a conversao. Nao transformar recusas antigas em enviadas.

## Preparacao do APK

1. Confirmar frontend estatico empacotavel, `index.html` e build de producao.
   PHP continua no servidor via API; remover dependencia de HTML gerado
   remotamente para abrir offline. Reaproveitar contratos, nao empacotar sessao
   ou dados de uma pessoa no bundle.
2. Fixar versoes compativeis de runtime/CLI/Android/plugins, Node, JDK, SDK e
   Gradle pela documentacao da versao adotada; lockfile e wrapper reproduziveis.
   Nao gravar "latest" nem comandos com versoes inventadas.
3. Configurar appId, nome, `webDir` apontando ao build e origens de API. Em
   release, omitir `server.url` de live reload; desativar cleartext, mixed
   content e debug. HTTPS/allowlist e politica CSP compativeis com a aplicacao.
4. Rodar os comandos reais do projeto; sequencia de referencia:
   `npm ci` -> `npm run build` -> `npx cap sync android` ->
   `./gradlew assembleRelease` ou `./gradlew bundleRelease` dentro de `android/`.
   Node/npm e comandos so valem se adotados; Windows usa `gradlew.bat`.
5. Assinar pelo canal aprovado, com chaves fora do Git/logs e referencias
   seguras. Validar assinatura, appId, versionCode, permissoes, ABI, tamanho
   instalado e compatibilidade. APK debug nao e entrega release; AAB e pacote
   para distribuicao por loja, nao APK diretamente instalavel.
6. Instalar e testar o artefato exato em aparelho de referencia: abertura,
   operacao, encerramento/reabertura, offline apos provisionamento e upgrade
   preservando fila/dados. Conferir navegador e APK separadamente.

Permissoes nativas so quando a capacidade for usada. Origin allowlist nao
substitui autorizacao da API. Rotas externas nao confiaveis abrem fora da
WebView privilegiada; bridge nao aceita JavaScript, SQL, metodo ou caminho
arbitrarios. Tokens/chaves seguem [seguranca](../../../references/SEGURANCA.md).
Nao criar endpoints de debug nem desativar autenticacao para simplificar APK.

## Fontes tecnicas

Conferir compatibilidade na versao realmente adotada:

- [Capacitor: runtime web/nativo](https://capacitorjs.com/docs).
- [Configuracao Capacitor, webDir e server](https://capacitorjs.com/docs/config).
- [Workflow de build e sincronizacao](https://capacitorjs.com/docs/basics/workflow).
- [Arquitetura offline Android](https://developer.android.com/topic/architecture/data-layer/offline-first).
- [Dividir tarefas longas na web](https://web.dev/articles/optimize-long-tasks).
- [Riscos de bridge WebView](https://developer.android.com/privacy-and-security/risks/insecure-webview-native-bridges).
- [Imagens criticas e prioridade de carregamento](https://web.dev/articles/optimize-lcp/).
- [Cache HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) e [compressao](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Compression).
- [Reentrega de jobs e idempotencia](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html).
- [Cache-aside Redis, validade e invalidacao](https://redis.io/docs/latest/develop/use-cases/cache-aside/).
- [Eventos incrementais/SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events).
- [Planos e execucao de consultas](https://www.postgresql.org/docs/current/sql-explain.html).
- [Dimensionamento de pools entre instancias](https://node-postgres.com/guides/pool-sizing) e [compatibilidade PgBouncer](https://www.pgbouncer.org/features.html).
- [Escolha da renderizacao](https://web.dev/articles/rendering-on-the-web) e [carregamento de fontes](https://web.dev/articles/font-best-practices).
- [Custo do OpenTelemetry](https://opentelemetry.io/docs/specs/otel/performance/) e [dados sensiveis](https://opentelemetry.io/docs/security/handling-sensitive-data/).
