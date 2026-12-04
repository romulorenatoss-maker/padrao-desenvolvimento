# salvar-no-git: detalhes

## Salvamento frequente
- Salvar arquivos no disco durante o trabalho, inclusive revisoes pendentes. Salvar nao e aprovar.
- Gatilho do commit e push: a cada pedido aprovado e verificado, dentro do salvamento automatico autorizado e do destino de entrega permitido. Nao pedir de novo a mesma autorizacao. Ficha APROVADO_AUTO nao e pedido aprovado: fica fora do commit e do push, inclusive em "salvar aprovados", ate o ok do responsavel.
- Antes disso, salvar o lote aprovado quando o responsavel disser "salvar tudo", "salvar aprovados" ou encerrar o lote. Pendencias ficam no disco e na fila, fora do commit.
- "Salvar tudo" nao aprova pendencia. Pedido com varias telas fecha uma vez, depois do fechamento valido de todos os itens. EDICAO_PEQUENA comprovada fecha sem aceite humano (ver `interface`). Sem efeito visual: registrar NAO_SE_APLICA ao aceite visual com justificativa, sem fabricar screenshot.
- Reabrir pedido ainda nao enviado tira a elegibilidade ate novo aceite. Rejeitado, cancelado, substituido ou sem confirmacao nao entra. Nunca reaproveitar aprovacao anterior para codigo posterior.
- Lote e elegibilidade vivem na fila (`fila-de-pedidos`), sem contador solto na memoria.
- E obrigacao do executor na sessao, nao servico em segundo plano. Nao muda permissao, nao instala automerge, nao converte prototipo em real.

## Commit seletivo
- Conferir diff completo, indice, arquivos novos e excluidos, dependencias e historico a enviar.
- Incluir so o aprovado e o que ele exige: codigo, fontes de prototipo, documentos, testes e remocoes pertinentes. Fonte unica de prototipo nao e descartavel.
- Adicionar caminhos ou trechos explicitos. Mesmo arquivo com trecho aprovado e trecho pendente: isolar com seguranca e testar o candidato exato; sem como, bloquear o commit e explicar.
- Trabalho alheio fora do alcance nao e incluido nem removido.
- Com outra IA no mesmo arquivo (ver `duas-ias`): um coordenador reserva a vez do Git, compara pedido, DNA, base e diff atuais e revisa o indice. Hunks independentes e seguros: separar. Interdependentes: juntar so os trechos autorizados e fechados, com os dois pedidos e autorias rastreados, diff integrado e testes do conjunto. Misturados sem isolamento seguro ou com parte nao aprovada: pausar so aquele commit, preservar o arquivo e informar. Nunca estagiar arquivo inteiro por conveniencia nem usar reset ou stash.
- Antes de atualizar a pasta a partir do remoto, salvar o pedido em andamento. Com alteracao pendente ou trabalho alheio sem commit, nao atualizar por cima: avisar e preservar.
- Conferir o indice contra escopo, evidencias e base; liberar a vez depois.

## Push
- Branch de entrega autorizada; nunca force-push, bypass de checks ou publicacao implicita.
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

## Rastreabilidade de entrega
- Em cada issue funcional, registrar DNA_IDs existentes e links dos documentos donos. Desconhecido: DNA_PENDENTE com motivo, nunca identidade inventada. Uma issue pode ter varios DNAs e um DNA varias issues. Sem DNA funcional (ex.: so CI): SEM_DNA_FUNCIONAL com explicacao. Mudanca so documental nao exige ID.
- No PR, relacionar todas as issues, os DNAs efetivamente alterados, documentos donos, migrations, consumidores, testes e riscos, usando o template de PR do projeto se houver.
- Conferir IDs existentes, registrar pendencias e evidencias e conciliar o diff real antes de integrar.
- Inventario historico: nao altera issue ou PR encerrado. Recuperar numero, URL, titulo, estado e SHA de merge comprovados; DNA como CONFIRMADO, INFERIDO_A_CONFIRMAR ou NAO_IDENTIFICADO; nunca promover titulo, numero ou hipotese a DNA confirmado. Sem cadastro paralelo obrigatorio nos projetos.
- Ao alterar documento dono, acrescentar links comprovados ao registro de entrega pertinente.
- Automacao valida presenca dos campos, nao que o DNA corresponde ao codigo; protecao de branch pede configuracao e ensaio separados.

## Historico de entregas
Toda entrega publicada ganha, no mesmo commit, entrada no topo do historico de lote que o projeto declara (destinos em `documentacao`) com QUEM (IA ou pessoa), COMMITS, FEZ (o que do pedido aprovado ficou construido), CONFERIU, FALTA e DESFAZER. E por ela que outra IA responde o que ja foi construido. Lote publicado sem a entrada nao fecha.