# Detalhes de verificar

Vale para a skill [verificar](../SKILL.md). Estados: PASSOU, FALHOU, NAO_EXECUTADO, NAO_SE_APLICA; ausencia de evidencia nao e PASSOU e nao se declara ausencia universal de defeitos. O que e conferencia do candidato (escopo, autoria, coordenacao, codigo, banco, documentacao, visual) esta na lista do `fiscal`.

## Execucao das nove etapas

O [roteiro do pedido ao atendimento](../../analisar/references/detalhes.md#roteiro-do-pedido-ao-atendimento) seleciona os resultados do pedido. Qualquer intervenção no projeto mantém aqui todas as nove etapas técnicas, inclusive quando o pedido também envolve divulgação. Começar na análise e acompanhar até o último marco técnico autorizado. A comprovação de uma ação externa fica no destino correspondente.

Usar os nove passos de [verificar](../SKILL.md) como sequência de decisão. Começar na análise e conferir a última alteração antes de mostrar a entrega. Usar a ficha, a rotina de testes e o laudo existentes. Uma etapa validada libera a próxima decisão técnica dentro do escopo autorizado. O aceite do responsável continua nos pontos previstos.

| Etapa | Como executar | Como decidir se pode avançar |
|---|---|---|
| 1. Regras | Ler o pedido, as regras vigentes e os consumidores. Para cada ação, definir entrada, resultado observável, erro esperado, dependências e forma de conferir. Incluir o que deve desaparecer. Identificar o estágio e as autorizações. | Conferir o plano contra o pedido completo. Descrever cada efeito com um critério testável. Conferir a [entrevista](#controle-da-entrevista) de toda criação ou alteração de tela ou função e resolver lacunas antes de iniciar o trecho dependente. |
| 2. Código e testes | Implementar o menor lote completo. Automatizar o comportamento com o executor do projeto. Para defeito, reproduzir a falha antes da correção. Selecionar os testes novos na rotina automática e executar sintaxe, análise e compilação aplicáveis. | Conferir o diff, a cadeia e a descoberta dos casos pelo executor. Exigir saída válida das verificações de código. Falta de um elo ou de teste obrigatório mantém a implementação parcial. |
| 3. Ambiente | Executar o preparo local do projeto. Confirmar qual revisão está servida, alvo isolado, serviços, esquema, credenciais de teste, dados sintéticos e limpeza possível. Executar os testes unitários e uma operação mínima conhecida. | Comparar resposta e revisão com o esperado. Confirmar os casos executados e os serviços prontos antes de iniciar integrações. Se o alvo for incerto, não gravar. Docker é uma opção quando adotada pelo projeto. |
| 4. API e banco | Usar a API real de ensaio com IDs próprios. Conferir pelo contrato ou banco local independente da tela. Reabrir, testar entrada inválida e cancelamento. Exercitar integridade, concorrência e repetição segura conforme o risco. Ensaiar migração e reversão quando aplicável. | Confrontar valores antes e depois, inclusive saldo, estoque e registros relacionados. Recusa ou cancelamento preservam os dados. Checar os consumidores. Uma resposta de sucesso sozinha é insuficiente. |
| 5. Interface | Executar o caminho do usuário com Playwright ou ferramenta equivalente do projeto. Interagir com a tela efetivamente servida, provocar cada condição, conferir efeitos, cancelar, recarregar e voltar pela navegação. Medir desempenho aplicável sem concorrência que distorça a medição. | Conferir asserções por ação, rota, estado e reflexos nas demais telas. Confrontar gravação com a etapa 4 quando relacionada. Reprovar interação sem efeito e erro inesperado. Manter revisão visual e testes físicos exigidos. |
| 6. Acesso | Fazer a triagem da tela inteira. Executar testes autorizados com perfis sintéticos permitidos e negados, inclusive entre empresas quando houver. Conferir o resultado no servidor e nos dados. | Demonstrar que o autorizado cumpre a regra e que a recusa não revela nem altera dados. Falta de autoridade real no protótipo é pendência da integração. Esconder um botão não comprova proteção. |
| 7. Correção | Ao primeiro erro, mesmo nas etapas anteriores, congelar a passagem, recolher as saídas independentes e identificar a causa. Corrigir no alcance, invalidar provas atingidas e retomar na primeira etapa afetada. | Exigir que o caso original passe e conferir a dependência direta. Se não houve falha, registrar a conferência dos resultados. Repetir enquanto houver erro corrigível, sem enfraquecer testes ou descartar execução instável. |
| 8. Regressão | Confirmar os casos corrigidos sobre o candidato final, repetir as provas invalidadas e executar regressão da cadeia, dependências e controles obrigatórios. Ampliar até a suíte completa quando exigida ou quando o impacto não puder ser delimitado. Limpar apenas dados próprios e conferir a limpeza. | Conciliar casos previstos, executados, aprovados, pulados e falhos. Exigir cobertura de todos os obrigatórios. Não repetir prova válida sem motivo. Qualquer falha reabre a correção. |
| 9. Liberação | Conferir 1 a 8 com o fiscal antes do aceite. Depois do aceite aplicável, consolidar documentos, reconferir o candidato com o fiscal e comparar o índice exato antes do commit. Verificar os marcos autorizados de Git, integração e publicação. | Conferir cada marco antes do seguinte. Para publicar no real, seguir a ordem de [conversão](../../prototipo-real/SKILL.md), incluindo manutenção, recuperação, banco antes do envio, versão servida e teste essencial antes de reabrir. Distinguir construído, testado e publicado. Encerrar só no último marco exigido. |

**Aplicabilidade.** A prévia visual pode ser exibida após a checagem mínima de `prototipo`, identificando as simulações. Aceite visual libera a construção local combinada. Até a prova funcional, manter abertos os efeitos reais pendentes. Para edição exclusivamente documental ou visual, validar o efeito efetivo sem criar serviço ou banco artificial. Uma ação local sem persistência pode dispensar banco com justificativa. Falta de acesso, ferramenta, aparelho ou tempo para um teste aplicável resulta em NAO_EXECUTADO. Registrar o obstáculo e bloquear a passagem afetada, mesmo com aprovação automática ligada.

**Prova.** Na ficha, vincular cada critério ao escopo e revisão do conteúdo efetivo, inclusive alterações ainda sem commit, ambiente, comando ou rota e clique, esperado, observado, código de saída, duração, evidência sanitizada, estado e pendência. Medir também o tempo total do grupo. Usar os limites do projeto para diagnosticar lentidão. Tempo esgotado nunca aprova. Antes da entrega, reconciliar todo o pedido e as fichas autorizadas. O fiscal valida a aplicabilidade, a suficiência da prova e os oito blocos da sua lista. Não duplicar o laudo.

## Execucao paralela e conferencia

1. Preferir os comandos e controles nativos declarados no padrão técnico. Adotar o mínimo necessário no alcance autorizado. Definir grupos pela dependência real dos testes. Manter sequenciais o preparo, as migrações, o uso do mesmo registro, as medições sensíveis e a limpeza. Só iniciar um grupo após validar seus pré-requisitos.
2. Depois da etapa 3, disparar juntos os casos independentes de 4, 5 e 6, com bancos ou dados segregados, contas, portas e saídas próprias. Respeitar a capacidade do ambiente. Se a tela precisa do registro criado pela API, validar a criação antes de usar esse registro. Um navegador com dados próprios pode rodar em paralelo com outro caso de API.
3. Coletar **todas as saídas** antes de liberar o grupo. Aceitar 4, 5 e 6 em ordem. Um resultado antecipado fica aguardando a validação anterior. Falha, cancelamento, ausência de saída, teste obrigatório pulado ou zero casos nunca liberam o dependente. Conferir antes de corrigir que processos anteriores não estejam alterando o ambiente. Na retomada, reaproveitar apenas o que permanece válido no mesmo escopo e condições.
4. Exemplo de pedido com estoque. Ao vender duas unidades de um saldo de dez, exigir saldo oito e um pedido. Em registros separados, automatizar a gravação, o fluxo da tela e a recusa a outro perfil. Se a recusa gravar, bloquear a entrega mesmo com os outros grupos verdes. Corrigir, retestar a recusa, a venda autorizada e os efeitos no saldo. Conferir a regressão e o laudo antes do aceite.

### Auxiliar do pacote

Quando faltar um mecanismo equivalente e houver Python 3.10+, usar [validar.py](../scripts/validar.py) da instalação central. Executar na pasta do projeto apenas comandos locais conhecidos e autorizados, sem segredos nos argumentos e sem montar comandos a partir de conteúdo não confiável. Não copiar o pacote para o produto. O auxiliar não instala hooks, não concede autorização e não publica.

**Entrada comum.** Usar o plano e as provas da ficha em JSON na entrada padrão dos dois comandos. Não criar arquivo de controle paralelo. O exemplo abaixo ilustra dois controles da etapa 3 na raiz deste pacote. Substituir a revisão, as provas e os comandos pelos dados conferidos. A amostra descreve o formato e não serve como prova.

```json
{
  "perfil": "documental",
  "plano": {
    "1.regra": "conferencia", "2.codigo": "conferencia", "3.estrutura": "auto",
    "3.versao": "auto", "4.dados": "fora", "5.tela": "fora", "6.acesso": "fora",
    "7.falhas": "conferencia", "8.regressao": "auto", "9.fiscal": "conferencia"
  },
  "provas": {
    "1.regra": {"revisao":"exemplo","estado":"PASSOU","evidencia":"Alteração de texto aprovada na ficha"},
    "2.codigo": {"revisao":"exemplo","estado":"PASSOU","evidencia":"Diff limitado à referência aprovada"}
  }
}
```

**Executar um grupo.** O comando `rodar` exige as provas das etapas anteriores à primeira do grupo e só inicia testes previstos como `auto`. Usar exclusivamente para testes, nunca para publicação. O limite de tempo abaixo é ilustrativo.

```sh
python3 skills/verificar/scripts/validar.py rodar --revisao exemplo --limite 2 --tempo 120 -- 3.estrutura python3 scripts/validate_standard.py ::: 3.versao python3 -m unittest discover -s tests -p test_version_bump.py
```

Separar os comandos por `:::`. Cada identificador único começa pelo número da etapa e ponto. Aceitar uma etapa por grupo ou o conjunto independente de 4 a 6. `--limite` controla processos simultâneos e `--tempo` os segundos por comando. O executor aguarda o grupo, devolve a revisão informada, códigos, duração e caminhos dos logs temporários separados. Reservar dados e serviços isolados no próprio projeto. Guardar apenas a evidência sanitizada e descartar os logs próprios após a conferência. Conferir processos filhos e limpeza após interrupção.

**Conferir a passagem.** Usar `python3 skills/verificar/scripts/validar.py conferir --revisao exemplo --ate 2` com a mesma entrada. Para o próximo avanço, incorporar ao registro os resultados reais e mudar o número da etapa.

- Usar perfil `funcional` para mudanças de comportamento. Reservar `visual` e `documental` para alterações exclusivamente desses tipos. O perfil visual exige conferir a interface na etapa 5. Listar cada critério obrigatório no plano desde a análise. Manter testes obrigatórios locais. Ajustar o plano somente com mudança de escopo ou descoberta justificada, nunca para apagar falha.
- `conferencia` exige revisão correspondente, PASSOU e evidência verificável. Para `auto`, trazer o resultado do executor, verificar o relatório nativo e acrescentar os campos `estado`, `evidencia`, `executados` e `faltam`. Exigir código zero, ao menos um caso executado e zero obrigatórios faltantes. Um resultado conferido pode ter o formato `{"revisao":"exemplo","estado":"PASSOU","evidencia":"relatorio de versao","codigo":0,"executados":2,"faltam":0}`. Saída zero do processo é insuficiente. `fora` só cabe em 4 a 6 com revisão, NAO_SE_APLICA e `motivo` confirmado pelo fiscal.
- Usar `--ate N` a cada avanço para conferir todo o prefixo até N. Prova contraditória ou com falha registrada bloqueia inclusive itens dispensados. A etapa 9 começa com `--ate 8`. Incluir em 9 os marcos exigidos pelo alcance e conferir cada um no momento devido. Só usar `--ate 9` ao fechar. Em ambos os comandos, saída 0 indica êxito do controle solicitado, 1 indica bloqueio e 2 entrada inválida. Qualquer erro impede a passagem. O auxiliar valida a consistência do registro, sem autenticar o conteúdo, determinar se o plano cobre o pedido ou substituir a fiscalização.

## Teste de acoes da tela

Nas etapas 1 e 2 aplicar o [contrato de utilidade](../../especificar/references/detalhes.md#utilidade-e-equivalencia-das-acoes). Nas etapas 5 e 8 automatizar a comparação antes e depois no navegador. Separar cada contexto por tela, perfil, estado, seleção, camada ativa e largura. Abrir menus e conferir as variantes de cada contexto. Incluir links, ícones e controles acessíveis por teclado. Um mesmo controle acessível por mouse e teclado conta uma vez.

1. Gerar a lista esperada a partir dos efeitos e alvos aprovados e a observada a partir dos controles reais, com identificadores de teste distintos para localizá-los. Não derivar as duas do mesmo DOM. Rastrear a execução por controle com dados isolados. Agrupar pelo resultado normalizado e alvo mesmo se rótulo, função ou endpoint diferirem. Não usar o nome do botão como chave nem ignorar controles desconhecidos.
2. Conferir com o executor da tela ou com `python3 skills/verificar/scripts/validar.py acoes`, passando um contexto por vez como JSON pela entrada padrão. Este exemplo deve reprovar por dois acessos ao mesmo resultado.

```json
{
  "previstas": [{"alvo":"pedido-A","efeito":"gravar"}],
  "observadas": [
    {"controle":"rodape-salvar","alvo":"pedido-A","efeito":"gravar"},
    {"controle":"menu-confirmar","alvo":"pedido-A","efeito":"gravar"}
  ]
}
```

3. O padrão é uma entrada por alvo e efeito. Para exceção aprovada, informar na ação prevista `quantidade` e `motivo` da decisão. Usar identificadores sintéticos. Verificar separadamente a existência da aprovação e a correspondência com a tela. O comparador só confere o inventário fornecido. Uma opção que grava duas vezes exige outra asserção sobre as operações efetivas. Falha nova bloqueia o lote. Legado fora do pedido segue a decisão prevista no contrato de utilidade, sem inventar dispensa.
4. Admitir um contexto vazio apenas quando previsto e comprovado, por exemplo, perfil sem ações. Confirmar renderização e ausência intencional no navegador antes de usar listas vazias. Uma tela que não abriu fica NAO_EXECUTADO.

## Coleta automatica de controles

Ao entrar ou voltar à tela, seguir o [mapa de ações](../../medir-tela/references/detalhes.md#mapa-de-acoes). Com a ferramenta local de testes, obter um recorte sanitizado do HTML renderizado de cada contexto ativo. Excluir valores, URLs reais, identificadores pessoais, texto de negócio e scripts. No recorte, conservar atributos de interação com valores sintéticos. Manter identificadores de teste únicos por controle. Não salvar o HTML no repositório. Complementar com a árvore de acessibilidade, código e testes de execução, inclusive delegação de eventos, formulários, teclado, componentes encapsulados e frames autorizados.

Usar o executor do projeto ou passar um objeto por vez pela entrada padrão de `python3 skills/verificar/scripts/validar.py mapear`. Com apenas `html`, o auxiliar enumera candidatos. Ele não abre sites, executa scripts ou clica. Reconhece controles nativos, links, papéis e sinais de interação. Um candidato por elemento. Usa `data-controle` ou `data-testid` sintético. Na falta deles, @1, @2 etc. são posições válidas só no mesmo recorte. Acrescentar `data-controle` na cópia de teste para controles descobertos apenas pelo código ou por outros meios. Não alterar o produto para isso.

Em seguida cruzar com os `vinculos` apurados de forma independente na mesma captura. A IA rastreia o evento até a função, o destino e o resultado, sem inferir comportamento de um rótulo. Informar tarefa, função, destino, alvo, efeito normalizado e referência da prova sanitizada por controle. Para ausência de efeito comprovada, usar `sem_efeito` verdadeiro com prova. Este exemplo deve sinalizar dois acessos equivalentes e um controle sem verificação.

```json
{
  "html":"<button data-testid='salvar'>Salvar</button><a href='#' data-controle='confirmar'>Confirmar</a><span role='button'></span>",
  "vinculos":{
    "salvar":{"tarefa":"salvar pedido","funcao":"salvar","destino":"pedidos","alvo":"A","efeito":"gravar","prova":"teste-1"},
    "confirmar":{"tarefa":"salvar pedido","funcao":"confirmar","destino":"pedidos","alvo":"A","efeito":"gravar","prova":"teste-2"}
  }
}
```

Saída 1 exige investigação, inclusive captura vazia, controle desconhecido, vínculo sem controle, identificador repetido, tarefa ausente, ligação incompleta ou possível duplicidade. O retorno 0 apenas indica consistência do recorte. Resultado 2 indica entrada inválida. Identificar duplicidades pelo mesmo alvo e efeito dentro do contexto. Reconciliar alertas e exceções reais pelo [teste de ações](#teste-de-acoes-da-tela) e pelo contrato de utilidade. Uma captura parcial, HTML oculto ou elemento sem evento explícito não demonstra ausência de ligação. Registrar legado fora do escopo separadamente. Não dar como resolvido o que continuar sem prova.

## Controle da entrevista

Etapa 1, antes de criar algo ou alterar uma tela ou função, até mesmo um texto. Verificar a [entrevista no chat](../../especificar/references/detalhes.md#entrevista-no-chat) e a aprovação contra a fonte protegida. Usar o controle do projeto ou `python3 skills/verificar/scripts/validar.py entrevista --revisao r1`. Entrada padrão com todos os itens enviados no mesmo pedido, inclusive em sessões anteriores. Não copiar conversas privadas. A revisão identifica o escopo e o resumo apresentados, não a versão do plugin.

```json
{
  "finalidade":"Distinguir salvar rascunho de enviar",
  "perguntas":[
    {"tipo":"decisao","resposta":"respondida"},
    {"tipo":"resumo","resposta":"aprovado","revisao":"r1","evidencia":"registro-12"}
  ],
  "pendencias":[]
}
```

Cada pergunta enviada conta uma vez. Usar `decisao` inclusive para corte e `resumo` para confirmação. Preservar recusas e pedidos de ajuste. O último resumo deve estar aprovado explicitamente na revisão atual, com referência à evidência. Em ajuste na quinta, manter o bloqueio. Se houver aprovação espontânea posterior, registrar no mesmo item de confirmação o resultado atualizado e a prova do novo resumo, preservando o histórico real na ficha. Não gerar pergunta adicional. Incluir em `pendencias` as lacunas do escopo que se pretende executar. A consulta sem edição não exige esse controle.

Saída 0 confere apenas a consistência do registro. O fiscal confere autenticidade, sequência, finalidade, opções, cobertura, efeitos e ausência de perguntas escondidas. Saída 1 indica bloqueio e 2 erro de entrada. Não iniciar implementação dependente com falha ou aprovação ausente. O auxiliar não intercepta edições nem autoriza mudanças por conta própria.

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
- No fim, deixar ate tres exemplos uteis testados por tipo (contando os existentes e respeitando limite local mais restrito). Usar rollback real quando cobrir o teste, ou limpar por IDs proprios e confirmar a limpeza, sem tocar em dado alheio. Limpeza insegura: registrar e bloquear o fechamento afetado.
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
- Botao sem acao, contrato sem chamada e chamada sem efeito reprovam. Distinguir simulacao, real, aceite visual e NAO_EXECUTADO. Corrigir no alcance aprovado. Sinalizar legado fora do pedido e preservar até decisão.
- Fonte dona dos estados, da auditoria seletiva e dos cenarios de aceite: a rastreabilidade bidirecional em `documentacao`; nao duplicar aqui.
