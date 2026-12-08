# Modelo de padrao tecnico do projeto

Modelo de preenchimento para o TRD ou documento equivalente, conforme [DOCUMENTACAO](../references/DOCUMENTACAO.md#padroes-locais-preenchiveis). Completar o dono existente; criar `docs/architecture/TRD.md` apenas sem equivalente. Resolver links no destino. Este modelo nao instala stack, nao cria arvore e nao aprova tecnologias.

## Identidade e fontes

Registrar projeto, repositorio/ref/revisao conferida, ambiente e alcance; sumario, arquitetura/contratos existentes e catalogo visual. Sem segredos. Distinguir observado, proposto e aprovado, com fonte/data/alcance da decisao. Remover instrucoes de preenchimento do documento adotado; lacunas reais recebem A_DEFINIR, nao exemplos como fatos.

## Stack por escopo

| Escopo | Linguagem/runtime e versao | Framework/ferramenta | Estado e origem | Fontes reais |
|---|---|---|---|---|
| Aplicacao no navegador | Preencher pelo projeto | Somente adotado | Evidencia/decisao | Entradas/configuracao |
| Aplicacao no servidor | Preencher se houver | Somente adotado | Evidencia/decisao | Entradas/configuracao |
| Persistencia e migrations | Preencher se houver | Instrumento existente | Evidencia/decisao | Dono/contratos |
| Testes, scripts e build | Separar do produto | Comandos existentes | Evidencia/decisao | Configuracao/runner |

Uma ferramenta de teste escrita em TypeScript nao transforma o produto PHP em React. Projeto misto delimita onde cada tecnologia pode ser usada e como se integra. Nova tecnologia exige decisao pertinente, nao nasce da sugestao de um gerador.

## Estrutura e nomes

Registrar raizes reais de entrada/rotas, modulos, UI comum, assets, testes, scripts e documentos; fronteiras publicas e consumidores. Reutilizar convencao existente. Sem equivalente, aplicar os [exemplos de financeiro PHP/React](../references/ARQUITETURA.md#exemplos-de-modulo-financeiro-por-stack), selecionando apenas arquivos necessarios. O exemplo adotado passa a orientar os outros modulos da mesma stack.

| Tipo de arquivo | Responsabilidade | Caminho/extensao e nome | Estrutura interna/API publica | Documento e exemplo conferido |
|---|---|---|---|---|
| Entrada/pagina/view | Compor capacidade e integrar rota | Perfil da stack | Imports/entrada/saida | Dono/revisao |
| Componente local | Apresentacao do dominio | Perfil da stack | Props/contrato e exportacao | Dono/revisao |
| Componente compartilhado | Peca comum com consumidores | Raiz comum existente | Variantes/contrato | ID do catalogo |
| Hook, quando React | Estado/efeitos de responsabilidade definida | Prefixo use e destino local/comum | Entrada, retorno, propriedade e ciclo | Consumidores/revisao |
| Servico/adaptador | Contrato com fornecedor/dominio | Perfil da stack | Entrada/saida, erros, autorizacao aplicavel | Contrato/revisao |
| Persistencia, quando servidor | Acesso ao dado pelo dono | Perfil da stack | Consultas/escopo/transacao pertinente | Contrato de dados |
| Tipos/validacao | Contrato realmente compartilhado | Perfil da linguagem | Simbolos publicos e consumidores | Dono/revisao |
| Estilo/token/asset | Identidade ou composicao permitida | Convencao adotada | Escopo e consumo | Catalogo visual |
| Teste | Comportamento/risco relevante | Runner e sufixo vigentes | Cenario e comando | Regra testada |
| Documento Markdown | Conhecimento de responsabilidade definida | Destinos documentais vigentes | Finalidade, regras, vinculos e evidencia | Sumario/dono |

Completar o perfil para CADA linguagem usada, inclusive formato interno e exemplo real; eliminar linhas nao aplicaveis ou justifica-las. Nao criar pastas/arquivos vazios para completar a tabela. Nomes de dominio seguem o vocabulario local; simbolos e extensoes seguem a linguagem. Sem partes numeradas, copias v2 ou deposito generico de utilitarios.

## Escrita, indice e rastreabilidade

Aplicar o [contrato comum de escrita](../references/DOCUMENTACAO.md#contrato-comum-de-escrita-e-rastreabilidade) e a [consulta rapida](../references/DOCUMENTACAO.md#sumario-e-consulta-rapida). Preencher os destinos reais abaixo no dono existente; incluir instrucoes, textos, assets, testes, configuracao e banco. Nao criar um documento por arquivo nem DNA para item sem capacidade funcional.

| Convencao do projeto | Destino/formato real |
|---|---|
| Entrada e donos | Sumario geral/modular, termos/IDs/ancoras, catalogos e documento da capacidade. |
| Localizacao atual e historica | Mapa/simbolo/chave/seletor conforme o artefato; linha calculada; permalink com repositorio/SHA/caminho para historia. |
| Entrega e comparacao | Historico adotado, ancora por pedido/entrega, base/candidato, diff e issue/PR/commit conforme o fluxo. |
| Decisao e retencao | Onde guardar fato/alcance/revisao/decisor/momento, original protegido recuperavel e condicao de limpeza da fila. |
| Conferencia por marco | Comandos/cobertura de arquivos e unidades, laudo, checks, aceite e ultimo marco exigido (push/integracao/publicacao). |

Documento atual referencia apenas sua entrega/decisao pertinente; historico/Git preservam mudancas anteriores. Reusar fontes equivalentes e indicar lacunas reais; sem SHA proprio antecipado, conversa privada publicada ou link ficticio.

## Modulos e contratos

Registrar capacidade/dono, finalidade, entradas publicas, USA/USADO_POR, dados que possui/consome, seguranca e limites. Interface do modulo consome contratos, sem acessar internos de outro dono. Apontar para a documentacao modular existente, sem copiar toda a regra aqui.

No exemplo financeiro, a pagina coordena, a lista compoe a UI comum, o hook controla o estado pertinente, o adaptador consulta a API e o backend decide efeitos oficiais. Registrar apenas elos realmente implementados; prototipo identifica sua simulacao.

## Referencias por linguagem

Para cada tipo adotado, apontar arquivo/simbolo e revisao exemplares, por que serve de referencia e como criar/corrigir seguindo-o. Um caminho ilustrativo nao e prova de arquivo existente. Conferir imports/exports, nomes, contratos, erros, testes e documento/DNA; seguir [identificacao interna](../references/DOCUMENTACAO.md#identificacao-e-documentacao-interna-do-codigo), sem repetir manual em comentarios.

Quando ainda nao houver referencia real, documentar a convencao necessaria, construir a primeira capacidade e conferir antes de aponta-la como exemplo. Atualizar a referencia se o arquivo mudar; historico nao e contrato vigente automaticamente.

## Molde de modulo

Preenchido pelo projeto; o metodo e de `molde-de-modulo` ([detalhe por linguagem](../skills/molde-de-modulo/references/detalhes.md)). Um molde por linguagem liberada em "Stack por escopo"; tela, modulo ou arquivo novo copia a referencia real e muda so o conteudo.

| Tipo de arquivo | Pode conter | Nao pode conter | Referencia real |
|---|---|---|---|
| <tela, acao, servico, repositorio, teste, script de tela, estilo> | <responsabilidade unica> | <o que pertence a outro elo> | <arquivo real conferido; SEM_REFERENCIA ate existir> |

Cadeia e travas: `<tela -> acao -> servico -> repositorio -> banco>`, com a trava de cada elo (sessao, permissao, entrada validada, escopo de empresa, transacao).

| Decisao de molde | Valor do projeto | Fonte |
|---|---|---|
| <arvore do modulo; nomes; cabecalho e identificacao; onde fica o SQL; teste por mudanca; documentacao por mudanca> | <valor> | <documento dono> |

## Padrao de banco

Preenchido pelo projeto; o metodo e de `banco-de-dados` e de [DADOS](../references/DADOS.md).

| Item | Valor do projeto |
|---|---|
| Pasta e nome da migration e do rollback | <ex.: `database/schema/NNN_<modulo>_<assunto>.sql` e `database/rollback/NNN_<mesmo nome>.sql`> |
| Cabecalho e linha de conferencia | <formato> |
| Nomes de tabela, coluna, indice, funcao e policy | <regra> |
| Aplicador e check de formato | <comandos reais> |
| Banco local de ensaio e banco oficial | <onde fica cada um; quem pode aplicar no oficial> |

### Isolamento de dados simulados

Preencher no dono existente conforme [banco-de-dados: isolamento](../references/DADOS.md#isolamento-de-dados-simulados). Registros da previa persistem no banco Docker local; receita de geracao, testes minimos e cadastros tecnicos tem classificacao propria. Nao copiar credenciais, registros ou dumps para este documento.

| Controle | Valor comprovado no projeto |
|---|---|
| Identidade local e oficial | <servico/container, banco, escopo, volume/montagem e backend por ambiente; somente identificadores nao secretos> |
| Persistencia dos exemplos | <volume local exclusivo, ensaio de reload/reinicio/recriacao sem reset e resultado> |
| Gerador local e guardas | <comando explicito, perfil permitido, habilitacao desligada por padrao, prova da identidade e recusa antes de escrever> |
| Proveniencia dos exemplos | <mecanismo existente de origem/lote e consultas de leitura que os identificam; lacuna impede certificar promocao> |
| Seed tecnico autorizado | <cadastros indispensaveis, dono e comando separado do gerador demonstrativo> |
| Exclusoes | <caminhos locais em .gitignore e regra real de build/.dockerignore; conferir tambem rastreados, historico novo e artefato> |
| Git e artefato antes da promocao | <comandos, revisoes/digest, etapa que recusa e resultado; build remoto tem barreira antes da publicacao> |
| Pos-deploy antes de liberar uso | <consulta somente leitura, identidade ativa, rotas/arquivos, resultado e historico existente> |

Sem valor/evidencia: NAO_VERIFICADO, nunca presumir isolamento pela porta 8080. Conferencia manual segue a mesma cobertura; bloqueio automatico exige integracao e ensaio reais no fluxo de deploy.

## Desempenho (regra leve)

Limites do projeto para codigo novo ou alterado; o metodo e de `leveza`. Sem valor proprio, valem os iniciais da skill.

| Regra | Limite do projeto |
|---|---|
| Linhas por pagina de lista (padrao e maximo) | <50 e 150> |
| Leitura de banco dentro de laco | <proibida> |
| Colunas da consulta | <so as usadas; sem select *> |
| Consultas por abertura (nucleo e tela) | <4 e 12> |
| Aba e modal | <carregam ao abrir> |
| Filtro e ordenacao | <usam indice; filtro novo cita o indice> |
| Contagem por linha (badge) | <fora da lista, carrega depois> |
| Script ou estilo novo; tela alem do global | <60 KB; 300 KB> |
| Imagem e icone | <200 KB; 50 KB> |
| Abertura (servidor, conteudo principal, toque) | <0,6 s; 2,5 s; 200 ms; condicao de medicao> |

## Execucao web mobile e desempenho

Preencher desde a primeira capacidade de app, usando [desempenho-mobile](../skills/desempenho-mobile/SKILL.md). Em legado, aplicar ao recorte autorizado e preservar decisoes/guardas. O perfil pertence a este dono; TELA/contratos/reconstrucao referenciam os trechos correspondentes. Exemplos de budget sao propostas ate adaptacao e decisao registradas.

### Abertura e resposta

| Campo | Definicao verificavel do projeto |
|---|---|
| Plataforma e dispositivo | Web/PWA/APK hibrido/nativo; aparelho/modelo/RAM/SO/browser/WebView e versoes; build release/producao. |
| Primeira acao utilizavel | Acao real que o usuario consegue executar e marcos de inicio/fim; separar splash, dados locais, handlers, commit local e aceite remoto. |
| Entradas e volume | Primeiro acesso, abertura fria provisionada, retomada e troca de rota; cardinalidade/distribuicao, fila e anexos representativos. |
| Prioridades | Essencial para operar, adiado e sob demanda; quais arquivos/chunks/consultas entram em cada etapa. |
| Limites de trabalho | Bytes JS/CSS/dados/ponte, itens processados, consultas, DOM, concorrencia e memoria; paginacao de ponta a ponta. |
| Orcamentos | Metrica/unidade, cenario, dispositivo/rede/cache/dataset, percentil/numero de amostras, teto absoluto e regressao permitida, origem da decisao. |
| Evidencias | Comandos/instrumentacao, baseline/candidato/SHA/artefato, traces recuperaveis e limites NAO_EXECUTADO; nao usar print como medicao. |

### Inventario de desempenho

Registrar no dono existente o [inventario por tela e recurso](../skills/desempenho-mobile/references/construcao.md#inventario-de-desempenho-por-tela-e-recurso).
TELA.md guarda aplicacao local e vinculos; API/consulta/job ficam nos respectivos
contratos; este perfil ou processo equivalente guarda decisoes comuns de CDN,
compressao/cache HTTP, cache de dados, pool, regioes, escala e observabilidade.
Identificar consumidores, implementacao, revisao e ambiente, sem copiar os 31
contratos em cada documento nem criar arquivos vazios para completar campos.

| Campo local | Conteudo |
|---|---|
| Cobertura | IDs de criterio e locais/operacoes da tela inteira, inclusive capacidades preservadas fora do diff; vinculos aos donos comuns. |
| Aplicabilidade | APLICA/NAO_SE_APLICA/A_DEFINIR e motivo factual, independente da implementacao. |
| Implementacao | Estado do codigo/configuracao real e acao do lote: existente, alterado, herdado ou somente analisado. |
| Verificacao | PASSOU/FALHOU/NAO_EXECUTADO/NAO_SE_APLICA, evidencia, revisao/ambiente/condicoes e esperado x observado. |
| Limite | O que falta e por que; acompanhamento temporario usa o mecanismo existente por referencia. |

Triar a lista completa inicialmente. Em toda passagem, reconciliar a cobertura
da tela inteira pela [cobertura por dominio](../skills/analisar/references/detalhes.md#cobertura-integral-da-tela-por-dominio),
inclusive usos preservados; reaproveitar o inventario e provas validas.
Reexecutar somente testes afetados ou necessarios a risco/lacuna concreta.
Configurado nao equivale a ativo/medido; pendencia independente nao vira
NAO_SE_APLICA nem autoriza alegacao integral.

### Offline e sincronizacao

Aplicar o [contrato tecnico de offline](../skills/desempenho-mobile/references/offline-atualizacao.md); registrar aqui as decisoes do projeto, sem copiar o manual nem segredos.

| Campo | Definicao verificavel do projeto |
|---|---|
| Acao e disponibilidade | Permitida offline, rascunho, leitura ou exclusivamente online; autoridade oficial e estados exibidos. |
| Provisionamento e login local | Online ou pacote offline autorizado; primeiro uso e reabertura sem rede; autenticidade/destinatario/anti-replay, verificador/KDF/parametros, protecao de chaves, tentativas persistentes e estado nao provisionado. |
| Contexto e validade | Usuario/tenant/ambiente, concessao offline/prazo/relogio/expiracao, troca de conta e revalidacao online. |
| Autenticacao e revogacao | Separar verificador local, concessao offline e credencial da API; capacidades por escopo, tempo incerto, revogacao conhecida, recuperacao/troca de senha e destino protegido das pendencias. |
| Persistencia | Adaptador web/nativo, projecoes/indices, limites/quota/retencao, schema/migrations e anexos; sem segredo no documento. |
| Escrita | Transacao dados + outbox, ID de operacao, idempotencia no servidor, dependencias, ordem por entidade, recibo local e confirmacao remota. |
| Recebimento | Cursor/snapshot, pagina e cursor atomicos, exclusoes, conflito, cursor expirado e preservacao de pendencias. |
| Recibos e precedencia | Enfileirado/enviado/recebido/aplicado/aceito ou recusado; operacao, entidade, versoes e contexto; ACK perdido e ordem causal; regra de fechamento versus alteracao/cancelamento e alerta de atualizacao nao confirmada. |
| Atribuicao e liberacao | Destinatario/geracao, prazo, trava de negocio, liberacao forcada com permissao/motivo, fencing atomico, fechamento tardio e reconciliacao sem perder evidencia. |
| Agendamento | Gatilhos de inicio/retomada/conexao, lock/lease entre instancias, limites de lote/CPU/IO, retry/backoff e limites do SO. |
| Alto volume | Eventos/bytes/anexos por lote, concorrencia e justica por tenant/aparelho, backpressure, quarentena, idade da fila, alertas e reprocessamento idempotente autorizado. |
| Recuperacao | Processo encerrado, quota/erro, migration interrompida, fila legada, conta expirada e procedimentos sem apagar pendencias. |

### Matriz por destino

Preencher so destinos autorizados pelo [perfil por destino](../skills/desempenho-mobile/references/offline-atualizacao.md#perfil-por-destino); mesma UI nao significa mesmo build ou mesma protecao. Caminhos/referencias concretos, com estado e evidencia; nao instalar todas as alternativas.

| Destino | UI/runtime e versoes | Adaptador transacional e migrations | Cofre/cifragem e limites | Build/assinatura | Distribuicao/update | Evidencia |
|---|---|---|---|---|---|---|
| <web/PWA, Android, iOS ou Windows> | <base compartilhada e partes especificas> | <implementacao e testes> | <mecanismo verificado; sem chaves> | <toolchain/comandos/artefato> | <canal e recuperacao> | <revisao, aparelho/SO, PASSOU/FALHOU/NAO_EXECUTADO> |

### Atualizacao e pacote

| Campo | Definicao verificavel do projeto |
|---|---|
| Canal | Web/PWA, Android, iOS, Windows ou MDM comprovado; identificar canal real e diferenciar dados, assets, schema e binario. |
| Atualizador | Implementacao/versao/manutencao, checagem depois da abertura, downloads limitados, origem/autenticidade/integridade e estados reais. |
| Compatibilidade | Shell/bridge/plugins/API/schema, versoes suportadas, pendencias e migrations; alteracao nativa requer binario. |
| Ativacao | Ponto seguro, rascunho salvo, transacoes/abas, reinicio/confirmacao quando exigidos e verificacao da primeira acao. |
| Recuperacao de update | Versao saudavel/candidata, rollback compativel com dados, quarentena de falha e recuperacao sem descartar fila. |
| Build e distribuicao | Toolchain/lockfile/wrapper, assets locais, appId/versionCode, comandos, assinatura por referencia segura, artefato/hash e pipeline autorizado. |
| Prova e alcance | CODIGO_CONSTRUIDO, BUILD_GERADO, OFFLINE_VERIFICADO, DESEMPENHO_MEDIDO, ATUALIZACAO_VERIFICADA e PUBLICADO, cada qual com estado/revisao/evidencia. |

### Mapa do mobile

Uma linha por campo ou regra que vive em mais de um lugar (servidor, tela online, copia sem rede, outra linguagem); o metodo e de `offline-app`. Coluna sem conteudo recebe "nao existe". Projeto sem app ou offline: NAO_SE_APLICA, com o documento dono de offline AUSENTE.

Documento dono de offline: `<caminho>`.

| Item | Campos (nome exato no banco/JSON) | Tabela e migration | Fonte oficial (servidor) | Tela online | Copia que roda sem rede | Outra linguagem | Banco local: chave, escopo, quando apaga | Formato na fila | Teste | Estado |
|---|---|---|---|---|---|---|---|---|---|---|
| <campo ou regra> | <nomes> | <tabela; migration> | <arquivo> | <arquivo> | <arquivo ou "nao existe"> | <arquivo ou "nao existe"> | <chave; usuario e empresa; quando apaga> | <formato> | <arquivo de exemplos> | <estado> |

## Decisoes e excecoes

Cada decisao implementada guarda escopo, propriedades, justificativa conhecida, fonte/data, revisao e consumidores. Excecao nomeia exatamente arquivos/modulos e aspectos diferentes; o restante herda o padrao. Mudanca de stack/convencao nao e correcao cosmetica. Observacao sem origem comprovada nao vira "aprovado pelo responsavel".

Perguntas e respostas a construir seguem a pasta temp prevista em construir, sem fila no TRD. Decisao construida fica neste dono ou no documento especifico por referencia. Preservar decisoes vigentes e atualizar o mesmo dono conforme o projeto cresce.

## Verificacao e fiscal

Registrar comandos reais por linguagem/efeito, runner/ambiente, referencia do candidato e limites. O fiscal compara TODO arquivo criado/modificado/removido/renomeado e unidade do lote com o perfil aplicavel, documentos e consumidores; ausencia de check/evidencia nao e PASSOU. Desvio corrigivel retorna a construcao e exige nova conferencia. Resultado de interface inclui suas variantes e estados.

No registro existente do pedido/laudo: fontes/revisoes e trechos relidos antes da escrita, determinacoes aplicaveis, candidato conferido, documentos finais e indice exato do commit. Delta posterior invalida somente a evidencia atingida. Propostas de divergencia mostram esperado/observado, DE/PARA, consumidores/documentos, risco, alcance autorizado e verificacao; nao declarar conformidade integral com lacunas.

Seguir a [varredura de rastreabilidade e decisoes](../skills/fiscal/references/lista.md#varredura-de-rastreabilidade-e-decisoes), incluindo perguntas/ordens, respostas, alcance/revisao, diff/commit/PR por etapa e preservacao antes da limpeza.

Incluir a [fiscalizacao de dados no Git e no deploy](../skills/fiscal/references/lista.md#fiscalizacao-de-dados-no-git-e-no-deploy): indice/historico a enviar, artefato exato antes de promover e verificacao somente leitura depois do deploy. Achado ou prova obrigatoria ausente bloqueia o marco afetado. Declarar comandos e resultados reais abaixo; nao instalar hook/pipeline apenas preenchendo o modelo.

Manter evidencias no registro existente. Nao criar certificado paralelo nem afirmar que um documento instala ferramentas ou garante obediencia do executor.

Verificadores que o projeto declara (os mesmos do campo VERIFICADORES do AGENTS); o `fiscal` so marca `[maquina]` no que tem linha aqui.

| Verificador | Comando | O que recusa | Modo (aviso ou bloqueio) |
|---|---|---|---|
| <conferencia de commit; mapa de linhas; cor solta; sintaxe; formato de migration; mapa do mobile> | <comando real> | <condicao> | <aviso ou bloqueio> |

### Fila e registro entre IAs

| Item | Valor do projeto |
|---|---|
| Arquivo unico da fila (campo FILA_DE_PEDIDOS) | <caminho> |
| Registro por arquivo entre IAs (`duas-ias`) | <comando para consultar, reservar, ensaiar e liberar; AUSENTE se nao houver> |
| Ambiente local para mostrar a tela (campo AMBIENTE_LOCAL) | <endereco e como subir> |

Ficha da fila, campos fixos e nesta ordem (metodo e estados em `fila-de-pedidos`): `### Pedido N — titulo curto`, `- Modulo:`, `- Tela/aba:`, `- Plano: PROTOTIPO | REAL`, `- Pedido do dono:`, `- Alcance e autorizacao:`, `- Dependencias:`, `- Estado:`, `- Evidencia:`, `- Resposta do dono:`, `- Documento dono:`, `- O que falta:`. Primeira linha do arquivo: `Ultimo numero usado: N`.
