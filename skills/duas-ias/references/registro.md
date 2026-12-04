# Registro por arquivo entre IAs

Detalhe da skill `duas-ias`. O padrao guarda o metodo e o formato; o comando, o caminho do registro e a lista de arquivos comuns sao do projeto (AGENTS, campo `VERIFICADORES`).

## Pasta compartilhada entre IAs
- Todas as IAs usam a mesma pasta, a mesma branch e o mesmo ambiente local. Vale o estado atual aprovado pelo responsavel, independente de quem fez por ultimo.
- As IAs se entendem so pelo registro e pela ficha do pedido: sem conversa direta e sem o responsavel levar recado.
- Antes de atualizar a pasta a partir da branch remota: havendo alteracao pendente ou trabalho alheio sem commit, nao atualizar por cima; avisar o responsavel e preservar a pasta. Nao commitar pendencia para contornar.
- Tela local: as duas olham a mesma fonte ativa (`prototipo`); pasta igual com copia carregada diferente nao serve.

## Formato do registro
Uma entrada por arquivo alterado, guardada fora do versionamento (Exemplo Mixupa: `.git/coordenacao-ias/estado.json`).

| Campo | Conteudo |
|---|---|
| quem | IA/sessao da ultima escrita registrada; lista de autores desde o ultimo commit do arquivo |
| pedido | "Pedido N: frase" |
| estado | em edicao (reserva ativa) ou parado (com nota opcional do que falta) |
| impressao | hash do conteudo (sha256) na ultima escrita registrada, com a hora |
| ensaio | hash do conteudo testado, hora, quem testou e como (comando rodado, ou rota e o que foi clicado) |
| aprovacao | hash do conteudo que o responsavel viu, pedido e hora |

Estados calculados na leitura, nunca gravados:
- ALTERADO SEM REGISTRO: o conteudo do disco difere da impressao.
- SEM TESTE: nao ha ensaio.
- VENCIDO: o conteudo do disco difere do ensaio ou da aprovacao.
- Em dia: TESTADO ou APROVADO.

Regras do formato:
- Vale a impressao do conteudo, nao a hora: so mudanca de conteudo vence ensaio e aprovacao. Reservar de novo nao vence.
- A reserva cobre so os caminhos em edicao e cai ao parar, por tempo sem atividade ou por processo morto.
- Arquivo ja alterado sem registro no momento da reserva entra com autor "sem registro".
- Ensaio de tela lista os arquivos da tela e os arquivos comuns de que ela depende: mexer no arquivo comum vence o ensaio de todas as telas que o usam.
- Aprovacao so se grava com ensaio em dia.
- Limpeza: ao parar e ao fechar o commit, some a entrada do arquivo igual ao ultimo commit e fora de reserva ativa. Se o Git falhar, nada e limpo. Nunca apaga nem reverte arquivo de trabalho.

## Modo aviso x bloqueio
O projeto declara o modo na configuracao dele. Comeca em aviso (o commit passa e o painel mostra o que esta sem teste ou vencido) e so passa a bloqueio por ordem do responsavel. Em aviso, a protecao depende de o fiscal ler o painel.

## Sequencia de comandos equivalentes
Cada projeto mapeia estas acoes para o comando dele. Sem hook, todas sao chamadas a mao.

| Momento | Acao | Exemplo Mixupa (`node scripts/documentacao/lote.js ...`) |
|---|---|---|
| Antes de escrever | ver quem esta em cada arquivo | `painel <arquivos>` (so le) |
| Antes de escrever | reservar com dono, pedido e arquivos | `coordenar '{"acao":"reservar","dono":"codex-<assunto>","pedido":"Pedido N: frase","arquivos":[...]}'` |
| Mais arquivos | ampliar a reserva | `"acao":"ampliar"` |
| Reserva caiu | reler o diff e reservar de novo | `"releitura_confirmada":true` |
| Escreveu | carimbar so os arquivos escritos | `"acao":"atualizar","arquivos":[os escritos]` |
| Testou | gravar o ensaio | `"acao":"ensaio","arquivos":[...],"como":"..."` |
| Responsavel deu ok | gravar a aprovacao | `"acao":"aprovar","arquivos":[...],"pedido":"Pedido N"` |
| Parou de escrever | liberar a propria reserva, com nota do que falta | `"acao":"parar","nota":"..."` |
| Commit | reservar so o candidato, classificar o impacto, commitar, fechar e liberar | `git-iniciar`; `atualizar` com `classificacao` e `evidencia`; commit com `MIXUPA_IA` igual ao dono; `git-finalizar`; `parar` |
| Mecanismo ocupado | esperar 2 segundos e repetir ate 3 vezes; persistindo, parar e avisar | `COORDENACAO_OCUPADA` |

Exemplo Mixupa, recusas no commit: `SEM_RESERVA`, `OUTRO_ESCRITOR`, `FONTE_MUDOU`, `ENSAIO_AUSENTE`, `ENSAIO_VENCIDO`, `TRABALHO_DE_OUTRA_IA_NAO_APROVADO`; as tres ultimas obedecem ao modo aviso ou bloqueio. Arquivos comuns do Mixupa: `public/assets/css/base.css` e CSS/JS compartilhado.

## Passagem de vez
- Nunca dois escritores no mesmo arquivo ao mesmo tempo. Com reserva alheia: nao editar nem remover; tocar so o independente.
- Liberar a propria reserva ao parar de escrever; reservar de novo antes de voltar a escrever. Esperar aceite nao segura o arquivo.
- Quem assume um arquivo parado (reserva ja liberada: sem pedir liberacao ao executor anterior ausente) rele a fonte e o diff, preserva o que a outra IA fez e registra em seu nome.
- Mudanca em arquivo que ja estava em revisao pelo responsavel exige novo ensaio e novo ok.
- A passagem e o proprio registro (estado, nota, ensaio): nao existe linha ou arquivo de passagem.

## Integracao de trabalhos concorrentes
Antes de escrever, olhar o trabalho ativo por pedido, arquivo, rota/modal, contrato produtor/consumidor e servico. Classificar o lote com evidencia que cite o diff da outra IA lido e a tela recarregada:

| Classe | Significado | Pode |
|---|---|---|
| INDEPENDENTE | nao toca o que a outra IA usa | commit e publicacao proprios |
| COMPATIVEL_COMPROVADO | toca, e o conjunto foi testado junto | commit e publicacao proprios |
| DEPENDENTE | um so funciona com o outro | forma grupo: commit seletivo preserva o trabalho; merge e publicacao so com o grupo testado e autorizado |
| IMPACTO_NAO_VERIFICADO | nao foi conferido | nao e seguro por suposicao: conferir antes |

- Nunca publicar metade incompativel; arranjo transitorio exige teste e reversao definidos.
- Um coordenador por vez controla o indice do Git; quem separa trechos e monta o commit e `salvar-no-git`.
- Nao instalar um segundo mecanismo de coordenacao ao lado do que o projeto declara.

## Paridade e concorrencia
- Paridade: as duas IAs conferem a mesma instancia e a mesma fonte carregada. Enderecos locais em maquinas diferentes nao sao a mesma instancia.
- Aprovar um item nao aprova os outros do mesmo arquivo; candidato pendente da outra IA e preservado.
- Anotacao em texto nao e exclusao mutua, e teste de texto nao prova bloqueio mecanico: sem mecanismo, nao prometer trava.
- Conferencia do fechamento: `verificar` e `fiscal`.

## Limites declarados
- "Testou" e "o responsavel deu ok" sao declaracao da propria IA. A maquina prova so "mudou depois" e "quem registrou".
- Escrita sem registro prova "mudou depois de X as HH:MM", nao o autor.
- Hook cobre so a ferramenta de edicao do cliente que o tem; shell e cliente sem hook sao 100% manuais.
- A reserva barra so colisao simultanea; cai por tempo e no fim do turno.
- O registro nao some sozinho no ato do commit: some no fechamento do commit pelo mecanismo ou ao parar logo depois.
- O modo comeca em aviso e so depois bloqueia.
