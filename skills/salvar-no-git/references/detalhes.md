# salvar-no-git: detalhes

Consulta: [conceitos](#diff-commit-e-pr-finalidade) · [commit](#commit-seletivo) · [push](#push) · [PR](#issue-pr-e-publicacao-sem-atrasar-o-prototipo) · [etapas](#conferencia-por-etapa) · [rastreabilidade](#rastreabilidade-de-entrega) · [historico](#historico-de-entregas).

## Diff, commit e PR: finalidade

| Termo | Utilidade no trabalho |
|---|---|
| Diff | Comparar conteudos e revisar adicoes, alteracoes e remocoes; declarar quais revisoes/estados foram comparados. |
| Commit | Registrar uma revisao no Git, com identidade, autoria e mensagem, para localizar, comparar e recuperar mudancas. Nao comprova teste, aceite ou envio remoto. |
| Branch | Nome que aponta para uma linha de desenvolvimento; segue o fluxo autorizado e nao reserva arquivo nem substitui a coordenacao de `duas-ias`. |
| Push | Enviar commits/referencias ao remoto; pode acionar automacoes configuradas. Conferir destino e SHA recebido. |
| PR | Propor a integracao e reunir contexto, commits, diff, discussoes, revisoes e checks. Draft registra trabalho em andamento; nao esta integrada. |
| Merge | Integrar no destino; conferir resultado e revisao efetivos. Publicacao e versao ativa dependem do fluxo/ambiente. |

Consultas de leitura, substituindo os nomes ilustrativos por revisoes/caminhos reais:

| Consulta | O que mostra |
|---|---|
| `git status --short` | Situacao do indice/disco e novos nao rastreados, que o diff comum nao inclui. |
| `git diff` | Alteracoes de arquivos rastreados no disco contra o indice. |
| `git diff --cached` | Indice contra HEAD; conteudo selecionado para o proximo commit normal. |
| `git diff A B -- caminho` | Diferenca direta entre dois estados no caminho. |
| `git diff A...B` | Alteracoes do ancestral comum de A/B ate B; conferir o diff efetivo da PR. |
| `git log --follow -p -- caminho` | Historico e patches de um arquivo, acompanhando renomeacoes detectadas. |
| `git blame -L inicio,fim SHA -- caminho` | Atribuicao das linhas naquela revisao; nao prova causa do bug ou aprovacao. |

Diff local, diff do indice e diff da PR podem ser diferentes. Ler o conteudo e seu contexto; estatistica de arquivos nao comprova escopo, funcionamento ou aparencia. Referencias: [Git diff](https://git-scm.com/docs/git-diff), [commit](https://git-scm.com/docs/git-commit), [log](https://git-scm.com/docs/git-log), [blame](https://git-scm.com/docs/git-blame) e [PR](https://docs.github.com/en/pull-requests/reference/pull-requests).

## Salvamento frequente
- Salvar arquivos no disco durante o trabalho, inclusive revisoes pendentes. Salvar nao e aprovar.
- Gatilho do commit e push: a cada pedido aprovado e verificado, dentro do salvamento automatico autorizado e do destino de entrega permitido. Nao pedir de novo a mesma autorizacao. Ficha APROVADO_AUTO nao e pedido aprovado: fica fora do commit e do push, inclusive em "salvar aprovados", ate o ok do responsavel.
- Antes disso, salvar o lote aprovado quando o responsavel disser "salvar tudo", "salvar aprovados" ou encerrar o lote. Pendencias ficam no disco e na fila, fora do commit.
- "Salvar tudo" nao aprova pendencia. Pedido com varias telas fecha uma vez, depois do fechamento valido de todos os itens. EDICAO_PEQUENA dispensa previa quando elegivel, mas nao o aceite final (`medir-tela`, `fila-de-pedidos`). Sem efeito visual: justificar NAO_SE_APLICA ao aceite visual, sem screenshot ficticio; preservar os demais aceites/autorizacoes.
- Reabrir pedido ainda nao enviado tira a elegibilidade ate novo aceite. Rejeitado, cancelado, substituido ou sem confirmacao nao entra. Nunca reaproveitar aprovacao anterior para codigo posterior.
- Lote e elegibilidade vivem na fila (`fila-de-pedidos`), sem contador solto na memoria.
- E obrigacao do executor na sessao, nao servico em segundo plano. Nao muda permissao, nao instala automerge, nao converte prototipo em real.

## Commit seletivo
- Conferir diff completo, indice, arquivos novos e excluidos, dependencias e historico a enviar.
- Comparar o indice exato a commitar com o candidato identificado na [conferencia obrigatoria do fiscal](../../fiscal/references/lista.md#conferencia-obrigatoria-do-fiscal), incluindo documentos consolidados depois do aceite. Registrar a identidade da arvore/conteudo no mecanismo existente; status "PASSOU" sem correspondencia nao libera.
- Mudanca posterior no codigo, documento, contrato, referencia determinante, base integrada ou selecao de hunks invalida a prova dependente. Reconciliar o delta com `verificar` e `fiscal` e conferir o candidato resultante antes do commit, sem repetir testes ainda validos. Somente transcricao fiel de decisao ja aprovada nao pede novo aceite; mudanca substantiva segue a autorizacao/aceite pertinente.
- Incluir so o aprovado e o que ele exige: codigo, fontes de prototipo sem registros de exemplo, documentos, testes e remocoes pertinentes. Fonte unica de prototipo nao e descartavel. A [classificacao de dados](../../../references/DADOS.md#isolamento-de-dados-simulados) separa codigo gerador, teste minimo, cadastro tecnico e base demonstrativa proibida no Git.
- Adicionar caminhos explicitos; selecao de hunks so quando permitida pelo contrato, entre unidades completas/aprovadas, com verificacao do candidato exato. Nao usar selecao parcial para contornar arquivo incompleto (`fila-de-pedidos`) ou a exigencia de arquivo compartilhado inteiro (`duas-ias`).
- Trabalho alheio fora do alcance nao e incluido nem removido.
- Com outra IA no mesmo arquivo, aplicar a protecao de `duas-ias`: o arquivo inteiro precisa estar completo, integrado, conferido e com os aceites pertinentes; nao separar hunks para deixar parte pendente no disco e publicar o restante. Coordenador reserva a vez do Git, compara pedido, DNA, base/diff atuais e indice; respeita os numeros/tela do lote. Falta de aceite ou conflito com o alcance de entrega bloqueia somente esse arquivo/lote; preservar e resolver a decisao necessaria, sem incluir trabalho alheio por conveniencia nem usar reset/stash. Outros arquivos independentes elegiveis seguem.
- Antes de atualizar a pasta a partir do remoto, salvar o pedido em andamento. Com alteracao pendente ou trabalho alheio sem commit, nao atualizar por cima: avisar e preservar.
- Conferir o indice contra escopo, evidencias e base; liberar a vez depois.

## Push
- Branch de entrega autorizada; nunca force-push, bypass de checks ou publicacao implicita.
- Aplicar a [fiscalizacao de dados no Git e no deploy](../../fiscal/references/lista.md#fiscalizacao-de-dados-no-git-e-no-deploy): conferir todos os commits novos a enviar e a arvore candidata completa, alem do indice. Dump adicionado e removido continua no historico; ignore nao o remove. Achado bloqueia o envio afetado e exige saneamento autorizado, sem reescrever historico por atalho.
- Prototipo nao vai para branch que dispare deploy. Confirmar a configuracao do destino; nao presumir que branch nova nao publica.
- Sem remoto, acesso ou destino seguro: BLOQUEADO, lote preservado, sem alegar push.
- Confirmar a ref remota com o SHA esperado antes de dar baixa no lote. No reinicio, reconciliar registro, Git local e ref remota antes de enviar de novo.

## Issue, PR e publicacao sem atrasar o prototipo
So quando o projeto declara esse fluxo.
- Toda tarefa logica de correcao, melhoria ou funcao nova tem issue no repositorio dono. Buscar equivalente aberto antes de criar; ajustes do mesmo pedido atualizam a mesma issue (nao uma por arquivo, clique ou teste). Registrar objetivo, alcance PROTOTIPO/REAL, criterios de aceite e IDs ou documentos atingidos, sem copiar a especificacao. Criar e atualizar uma vez por marco util. Issue indisponivel nao bloqueia a alteracao local autorizada, mas se reconcilia antes de integrar ou publicar.
- Integrar e publicar com PR ligada a cada issue pertinente. A descricao traz problema e resultado, alcance, documentos e DNA, validacao e limites. `Closes #numero` so quando a entrega cumpre o aceite da issue; parcial apenas referencia. PR de prototipo nao autoriza conversao nem deploy real (`prototipo-real`). Draft cedo quando util; uma PR por pedido, atualizada a cada ajuste.
- Salvar e integrar sao coisas separadas: commits continuam frequentes; o lote autorizado vai para branch de entrega e PR para a oficial, sem push direto que contorne o fluxo. E permitido criar e enviar ref de entrega a partir do commit conferido sem checkout, worktree, stash ou reset na pasta compartilhada. Conferir base remota e todos os commits e diffs da ref, para nao carregar trabalho acumulado fora do lote. Sem como isolar com seguranca, combinar a estrategia antes de mexer na pasta.
- Merge e publicacao exigem autorizacao aplicavel e checks e revisao requeridos; sem bypass. Confirmar separadamente PR integrada, SHA publicado e versao ativa quando houver deploy. Nao instalar automerge, protecao de branch ou pipeline sem configuracao autorizada e ensaio.
- Mudancas concorrentes (humanas ou de IAs) tem dono ou revisor identificado no fluxo existente. Antes de integrar, ver se head, dependencias ou base mudaram desde a evidencia; refazer so a verificacao atingida. CODEOWNERS e checks obrigatorios sao opcoes de instrumentacao, nao protecao instalada pelo padrao.
- No localhost a entrega visual apos a checagem pertinente continua imediata; nao esperar auditoria global ou servico opcional. Checks obrigatorios cumprem-se antes de integrar.
- Projeto com contrato local conflitante migra explicitamente, sem trocar de politica no meio de um lote.

## Conferencia por etapa

A mesma entrega avanca com provas que ja podem existir; o fiscal usa esta tabela junto da [varredura de rastreabilidade](../../fiscal/references/lista.md#varredura-de-rastreabilidade-e-decisoes). Cada resultado declara etapa, alcance e revisoes. Nao exigir artefato futuro nem antecipar sucesso.

| Etapa | Conferir antes de avancar |
|---|---|
| Candidata / antes do commit | Universo real de arquivos/unidades, base/conteudo recuperavel, documentos/sumario, diff completo e novos, decisoes/aceites pertinentes, testes e indice exato. Mensagem proposta identifica pedidos/donos; SHA proprio ainda nao existe. |
| Commit / push | Commit real e sua arvore/mensagem correspondem ao candidato; autorizacao e destino; confirmar SHA na ref remota. Falha preserva a ficha e o commit existente. |
| PR / antes da integracao | Repositorio e base/head efetivos, todos os commits e arquivos, diff sem trabalho estranho, documentos/decisoes vinculados, checks e revisoes exigidos no head atual. Nova base/head ou resolucao de conflito invalida a prova atingida. |
| Integracao | Estado integrado e SHA/intervalo resultante reais, inclusive squash/rebase conforme politica autorizada; conferir conteudo e validacao do resultado. Fechada sem merge nao e integrada. |
| Publicacao, quando no alcance | Revisao/artefato aplicado, banco e versao ativa no ambiente exigido; fiscalizacao dos dados antes de promover e depois de publicar, antes de liberar uso; conservar prova e recuperacao. Merge/push nao substituem essa verificacao. |

Encerrar a ficha somente no **ultimo marco exigido pelo alcance autorizado**. Se termina em salvar no remoto, basta o push conferido; se exige integracao ou publicacao, esses marcos tambem precisam de prova. Enquanto faltar, preservar a mesma ficha com a etapa em `O que falta`, sem novo estado global, sem reexecutar commit pronto e sem declarar entregue. Nao acrescentar deploy a um pedido que termina em PR. Autorizacao ja valida continua valida; esta tabela nao cria permissao para escrita externa.

## Rastreabilidade de entrega
- Em cada issue funcional, registrar DNA_IDs existentes e links dos documentos donos. Desconhecido: DNA_PENDENTE com motivo, nunca identidade inventada. Uma issue pode ter varios DNAs e um DNA varias issues. Sem DNA funcional (ex.: so CI): SEM_DNA_FUNCIONAL com explicacao. Mudanca so documental nao exige ID.
- No PR, relacionar todas as issues, os DNAs efetivamente alterados, documentos donos, migrations, consumidores, testes e riscos, usando o template de PR do projeto se houver.
- Conferir IDs existentes, registrar pendencias e evidencias e conciliar o diff real antes de integrar.
- Inventario historico: nao altera issue ou PR encerrado. Recuperar numero, URL, titulo, estado e SHA de merge comprovados; DNA como CONFIRMADO, INFERIDO_A_CONFIRMAR ou NAO_IDENTIFICADO; nunca promover titulo, numero ou hipotese a DNA confirmado. Sem cadastro paralelo obrigatorio nos projetos.
- Aplicar o [contrato documental de rastreabilidade](../../../references/DOCUMENTACAO.md#rastreabilidade-dna-issue-pr-e-commit): sumario e dono chegam a entrega, decisoes, diff e revisoes; cada arquivo/unidade do lote tem destino, inclusive texto, configuracao, teste e asset. Ao alterar documento dono, reconciliar os links comprovados da entrega pertinente.
- Automacao valida presenca dos campos, nao que o DNA corresponde ao codigo; protecao de branch pede configuracao e ensaio separados.

## Historico de entregas
Toda entrega publicada ganha, no mesmo commit, entrada no topo do historico de lote que o projeto declara (destinos em `documentacao`) com QUEM (IA ou pessoa), COMMITS, FEZ (o que do pedido aprovado ficou construido), CONFERIU, FALTA e DESFAZER. Ancora/pedido/versao ligam donos, decisoes e evidencias. COMMITS segue a [regra sem SHA circular](../../../references/DOCUMENTACAO.md#rastreabilidade-dna-issue-pr-e-commit): identificar a entrega antes de commitar e resolver a revisao real pelo Git/PR depois, sem hash inventado nem amend. E por essa entrada que outra IA localiza o construido e a historia. Lote nao fecha sem os registros e o ultimo marco exigido conferidos; antes de limpar a fila, preservar a proveniencia autorizada das decisoes.
