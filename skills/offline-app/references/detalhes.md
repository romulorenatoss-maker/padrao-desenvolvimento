# Detalhes de offline-app

Apontado por `offline-app`. Tres partes: perguntas e arvore; Mapa do mobile; atualizacao.

## Perguntas do offline e arvore de decisao

A forma geral das perguntas e do resumo e de `especificar`.

### Regras do bloco

- Gatilho: "offline", "sem internet", "modo aviao", "app", "APK", "instalar no celular/no computador", ou pedido que torna tela ou acao utilizavel sem rede, cria app instalavel ou muda como o app atualiza.
- Usar a entrevista no chat com a tela aberta no ambiente local quando disponível. Só o ok do resumo libera construir.
- Antes de perguntar: ler o documento da tela, a linha dela no Mapa do mobile e `desempenho-mobile`.
- Pergunta ja respondida em documento ou no proprio pedido nao e feita; aparece no resumo como "voce ja disse: Android e Windows" ou "ja decidido em [documento]".
- Conferir todos os temas aplicáveis, inclusive recursos do celular, alcance do mapa e corte. Só dúvidas entram na [entrevista única](../../especificar/references/detalhes.md#entrevista-no-chat). Sem vaga, manter a parte crítica pendente. Nunca presumir política de conflito ou permissão.
- "(Recomendado)" so quando o documento da tela ou a referencia indicar; nas perguntas 1 e 2 a opcao indicada pelo documento da tela vem primeiro e marcada.
- Resposta que contraria regra ja documentada do projeto (ex.: "sem sessao guardada no aparelho") muda aquele documento no mesmo lote, com o ok do responsavel no resumo.

### Perguntas

| # | Pergunta | Opcoes | O que fecha |
|---|---|---|---|
| 1 | Onde isso vai ser usado? (pode marcar mais de um) | Tablet ou computador, pelo navegador / Celular Android / Computador Windows, com icone proprio na area de trabalho / iPhone | Destinos. Destino nao marcado fica fora |
| 2 | Quanto tempo essa pessoa fica sem internet de uma vez? | Alguns minutos / O dia inteiro / Varios dias | Nivel da arvore e tamanho da base local |
| 3 | Quais destas a pessoa tem de conseguir fazer sem internet? O sistema guarda e envia quando o sinal voltar. | Nenhuma, tudo so com internet (Recomendado) / So [a acao principal da tela] / [a principal + a segunda] / Outra: diga quais. Com mais de 3 acoes na tela, a lista numerada vai dentro da pergunta; as opcoes continuam 4 | Perfil por acao: `so_online`, `offline_le`, `offline_grava` |
| 4 | A pessoa fechou [o registro] na rua, sem internet. Antes de chegar ao sistema, alguem no escritorio cancelou ou mudou o mesmo [registro], e o aparelho ainda nao tinha recebido essa mudanca. O que vale? | Vale o que foi feito na rua; o valor e recalculado pelo servidor com o dado oficial e o gestor recebe um alerta / Vale o escritorio, e o da rua vira pendencia para revisar / Um gestor decide caso a caso | Politica de conflito por operacao |
| corte | A de `especificar` ("isso precisa existir agora?") | ja existe | O que nao construir |

Limites da pergunta 4: se ha prova de que o cancelamento pertinente ja estava aplicado no contexto do fechamento, a rua nao tem prioridade automatica. Recebimento nao prova aplicacao; ACK ausente e desconhecimento. Reconciliar pela [regra de recibos, conflitos e atribuicao](../../desempenho-mobile/references/offline-atualizacao.md#recibos-conflitos-e-atribuicao). Dinheiro, estoque e pagamento externo nunca sao "o ultimo vence".

**Extra, so quando a resposta 1 incluir celular:** "O app precisa de alguma destas coisas?" - Nada disso (Recomendado) / Avisar com som mesmo com o app fechado / Acompanhar a localizacao com a tela apagada / Impressora ou leitor ligado ao aparelho. E ela que decide a arvore; o responsavel nao escolhe tecnologia.

### Decidido pela IA sem perguntar (aparece no resumo)

- dados separados por usuario e empresa em todo aparelho;
- o app fala so com a API do sistema, nunca direto com o banco;
- aviso "pendente de envio" em todo registro nao confirmado;
- esconder o botao nao substitui o servidor conferir a acao;
- fica no aparelho so o subconjunto autorizado para o periodo de trabalho definido, inclusive varios dias quando decidido;
- entrada offline autorizada usa usuario/senha locais, provisionamento online ou pacote offline confiavel, concessao e credencial da API separadas: [contrato de autenticacao](../../desempenho-mobile/references/offline-atualizacao.md#autenticacao-e-autorizacao-sem-internet);
- revogacao conhecida bloqueia as capacidades afetadas e preserva fila protegida para reconciliacao autorizada; nao aplicar tudo antes de apagar nem prometer apagamento remoto de aparelho desconectado;
- atualizacao pelo canal do nivel escolhido (nivel 1: pelo navegador).

### Arvore de decisao

O nivel e decidido **por destino**; a regra e a base local sao as mesmas em todos; so a casca muda. Sobe de nivel so por resposta do responsavel ou motivo medido.

```
NIVEL 1 = o proprio sistema, instalado pelo navegador (nenhuma linguagem nova)
  quando: navegador (tablet/PC), Windows sem hardware, iPhone pelo navegador,
          Android com quedas de minutos, Android o dia inteiro SEM nenhuma das "coisas" da pergunta extra.
  limite do perfil basico: continuidade do app aberto/logado; reabertura e login local
          exigem shell/dados provisionados e protecoes comprovadas no destino.
          PWA pode abrir offline; isso nao garante cofre, retencao ou todas as capacidades.
  base local nova nao vai em armazenamento sem transacao (ex.: localStorage).

NIVEL 2 = app que aproveita as telas atuais (casca; a tecnologia da casca vem de `desempenho-mobile` e do padrao tecnico)
  quando: Android + (som com app fechado, localizacao com tela apagada, impressora/leitor, loja)
          OU varios dias sem internet OU o navegador apagou dado no ensaio
          OU entrada offline exige protecoes nao atendidas pelo perfil do navegador.
  condicao obrigatoria: credencial no cofre do aparelho e banco local cifrado.
  novo: a casca, os adaptadores e a pagina de entrada (HTML gerado no servidor nao vai para o aparelho).

NIVEL 3 = aplicativo novo em outra linguagem
  quando: so por decisao registrada do responsavel, com data, no documento dono e em "Stack por escopo".
  custo dito na pergunta: telas refeitas; passam a existir duas versoes para manter.

Computador com impressora direta, arquivo local ou hardware -> programa instalado de verdade:
  so com decisao do responsavel; pesquisar a fonte oficial na hora.
iPhone na loja -> fora ate o responsavel pedir. Persistencia e remocao de dados no navegador dependem do SO/perfil: conferir fonte oficial e ensaiar; nao prometer retencao absoluta.
```

Documentos do projeto que se contradizem sobre a tecnologia: nao escolher; levar ao responsavel como pergunta com opcoes (a que nao refaz nada primeiro) e registrar a decisao com data.

Preencher a matriz de [perfil por destino](../../desempenho-mobile/references/offline-atualizacao.md#perfil-por-destino): UI/runtime, adaptador transacional, cofre/cifragem, build/assinatura, distribuicao/update e evidencia em web, Android, iOS e Windows selecionados. UI compartilhada nao elimina esses adaptadores nem cria um binario unico. Usar a stack existente; comparar alternativas somente quando o requisito ou medicao justificar.

### Contrato e onde mora cada linguagem

Os caminhos sao os de `molde-de-modulo` e do padrao tecnico do projeto; pasta de plataforma nova e definida no resumo do primeiro app aprovado.

| O que | Onde |
|---|---|
| Regra oficial e API | servidor, na cadeia do modulo; revalida tudo que o aparelho envia |
| Regra que roda no aparelho, base local e fila (nivel 1) | pasta de script do modulo; reaproveitar a fila ja aprovada no projeto |
| Casca (nivel 2) | pasta propria; codigo nativo so em adaptador; nenhuma regra de negocio |
| App separado (nivel 3) | pasta propria |
| Exemplos de regra | um arquivo por regra (entrada -> resultado esperado), sem linguagem, junto do teste do modulo |

1. A regra oficial e a do servidor; ele nunca aceita um resultado porque "o app ja validou".
2. Copia de regra em outro arquivo ou linguagem so existe com linha no Mapa do mobile.
3. Cada regra copiada tem um arquivo de exemplos, e os mesmos exemplos rodam em cada linguagem.
4. A tela chama a regra; a regra pede ao adaptador. Tela nao chama armazenamento, rede nem fila direto.
5. Condicao de plataforma (`if android`, `if windows`) so dentro de adaptador; regra de negocio nunca em casca ou adaptador.
6. App nao le tabela, banco nem chave administrativa: so a API do sistema.
7. Arquivo gerado por maquina nao e editado a mao.
8. Chave de assinatura: fora do repositorio, com duas copias; onde, o responsavel decide no resumo do primeiro app. Perder a chave impede atualizar quem ja instalou.

Bilhete para outra IA (formato de `dividir-agentes`, sem campo novo):

```
Papel: construtor | Escreve: <pasta da plataforma>/** | Devolve: comando que roda os exemplos de <arquivo de exemplos> = resultado; o que nao fez.
Ordem: construir pela versao N dos exemplos e pela linha do Mapa do mobile; nao alterar os exemplos nem arquivo fora de Escreve; campo que faltar volta como pergunta ao coordenador.
```

Os exemplos tem um unico responsavel por alteracao em andamento.

### Desde a primeira capacidade offline autorizada

Aplicar somente o que o perfil exige, desde o primeiro fluxo correspondente;
nao adiar identidade, persistencia ou protocolo para depois de todas as telas.

- Login offline: provisionamento, verificador local, concessao, tentativas, expiracao e recuperacao do contrato tecnico; nao guardar senha em claro.
- Escrita offline: transacao dados + outbox, envelope/versionamento, idempotencia, recibos e reconciliacao. Atribuicao/fechamento ativam sua regra de precedencia e liberacao forcada.
- Dados: subconjunto, volume, retencao, anexos, quota, cofre/cifragem e migrations pertinentes; limite nao definido com risco de acesso/perda de dados fica explicito antes da operacao real.
- Destino instalado autorizado: pastas/adaptadores, toolchain, build, assinatura e canal. iOS/loja, gerador de contrato, servico pago ou outra linguagem nao entram sem necessidade/decisao pertinente.
- Alto volume ativa limites, justica, idade da fila e recuperacao previstos no contrato tecnico; sem infraestrutura antecipada por checklist.
- Construir primeiro um fluxo completo pequeno: entrar, carregar o necessario, executar offline, fechar/reabrir, sincronizar e conferir efeito oficial. Metas e cenarios: [medicao e aceite](../../desempenho-mobile/references/medicao-aceite.md#cenarios-de-aceite).

## Mapa do mobile

Uma linha por campo ou regra que existe em mais de um lugar (servidor, tela online, copia que roda sem rede, outra linguagem, banco local, fila).

**Onde fica:** secao "Mapa do mobile" do documento dono de offline do projeto; o caminho e declarado no padrao tecnico do projeto.

### Regras

1. Alterou campo ou regra que esta no mapa: ler **so a linha dele** e respeitar o alcance ja autorizado. Se faltar decisao sobre outras copias, perguntar "Isto tambem existe em [arquivos da linha]. Mudo em todos agora?" (Mudar em todos agora (Recomendado) / So aqui e abrir pedido para o resto). Sem repetir permissao nem novo bloco de perguntas.
2. Antes de mudar qualquer campo: procurar o nome exato dele nas pastas de script que rodam no aparelho (declaradas pelo projeto). Apareceu em arquivo que le armazenamento local ou a fila e nao ha linha: criar a linha no mesmo lote. Nao apareceu: "campo fora do Mapa do mobile", segue o caminho normal de campo.
3. Criou copia de regra em outro arquivo ou linguagem: linha nova no mesmo lote.
4. Chave ou tabela local nova: entra com escopo (usuario e empresa) e "quando apaga"; sem isso reprova.
5. Campo que viaja na fila: manter recepcao autenticada compativel ou recuperacao/reconciliacao das pendencias antigas, conforme "Consulta de versao ao entrar". Retirar formato da recepcao normal e pedido separado, com janela/clientes/filas atingidos e caminho de recuperacao comprovados; ausencia de aparelho conectado nao prova fila vazia. Receber nao autoriza aplicar negocio.
6. Celulas: caminho completo entre crases desde a raiz; a unidade e a funcao ou a identificacao de `mapa-de-linhas`, nunca numero de linha.
7. No documento so entra celula conferida. O que nao foi conferido vira ficha em `fila-de-pedidos`, nao pergunta aberta dentro do documento.

Ao introduzir pre-cache ou resposta pelo cache primeiro, a troca incondicional de versao do service worker (`skipWaiting`) sai no mesmo lote.

### Formato (colunas)

Item | Campos (nome exato no banco/JSON) | Tabela e migration | Fonte oficial (servidor) | Tela online | Copia que roda sem rede | Outra linguagem | Banco local: chave, escopo, quando apaga | Formato na fila | Teste | Estado

Coluna sem conteudo recebe "nao existe"; nunca fica em branco.

### Exemplo (Mixupa)

Linhas do levantamento, so para mostrar o formato; celula NAO_EXECUTADO nao entra no documento do projeto (regra 7): vira ficha.

| Item | Campos | Fonte oficial (servidor) | Tela online | Copia sem rede | Banco local | Teste | Estado |
|---|---|---|---|---|---|---|---|
| Fechamento de consignacao: contagem <= deixado, perda <= contado, motivo obrigatorio, total | `deixado`, `preco`, `custo_perda` | `app/modules/comercial/service/ConsignacaoFechamentoService.php` | `app/modules/cadastros/js/cliente-fechamento.js` | `app/modules/execucao/js/execucao-vendas.js` | NAO_EXECUTADO (rascunho de contagem) | nao existe | 3 copias nao comparadas; pedido aberto para componente unico |
| Fila de eventos da Execucao | `op_id` + evento | tabela `execucao_eventos`, `op_id` unico | nao existe | `app/modules/execucao/js/outbox.js` | `mixupa.execucao.outbox.v1:<usuario>`; sai com aceite do servidor ou vai para recusados | `tests/modulos/execucao/outbox.js` | `localStorage`, sem transacao |

### Verificador sugerido (o projeto declara o seu)

- le as linhas do mapa e extrai os caminhos entre crases;
- o commit toca um arquivo da linha e nao toca os outros: avisa `MAPA_MOBILE_PARCIAL: <item>: faltou <arquivos>`;
- cala se o corpo do commit citar o pedido de continuacao (ex.: `Mapa-mobile: Pedido N`);
- limite: acusa arquivo, nao campo (pode dar aviso falso; nao pega arquivo fora do mapa). Comeca como aviso.
- Enquanto nao existir, a regra e leitura: comparar a mao as linhas do mapa com a lista de arquivos alterados.

## Atualizacao ao entrar, sem lixo

A receita tecnica (atualizador, canais, pacote, medicao) e de `desempenho-mobile`; aqui fica so o acrescimo: versao minima ao entrar, tela "Atualizando", migracao local e o que e lixo. Os valores (canal, versoes, constantes ja existentes a reaproveitar) o projeto declara em "Atualizacao e pacote" do padrao tecnico.

Sinteses deste padrao, nao texto de fonte oficial unica (conferir a fonte oficial da plataforma antes de construir): versao minima ao entrar; "atualiza ao entrar" no navegador; ordem copiar -> conferir -> apagar; apagar o instalador apos sucesso.

### Caminho por plataforma

| Plataforma | Caminho | Limite |
|---|---|---|
| Sistema instalado pelo navegador (nivel 1) | A versao nova do service worker fica em espera; a troca e feita no ponto seguro (entrada/login, sem formulario aberto), com aviso, e a pagina recarrega uma vez so | "Atualiza ao entrar" e inferencia: a fonte so descreve a espera e a troca por mensagem. O navegador pode apagar dado; armazenamento persistente precisa ser verificado no aparelho |
| Android pela loja (nivel 2 ou 3) | Atualizacao dentro do app da loja: fluxo flexivel para "recomendada", imediato para "abaixo da minima" | So para app instalado pela loja. A minima do sistema e a prioridade da versao na loja sao dois controles separados e mudam juntos |
| Outra (instalador proprio, programa de computador, iPhone) | Pesquisar a fonte oficial na hora do pedido | Instalador proprio: sem garantia de atualizacao silenciosa, o sistema pode pedir confirmacao. `.appinstaller` do Windows vale so para pacote MSIX e por padrao confere a cada 24 h, nao a cada entrada |

Ao declarar o canal em "Atualizacao e pacote": diferenciar dados, assets, schema e binario; registrar a compatibilidade (shell, bridge, plugins, API, schema e versoes suportadas) e a recuperacao de update (rollback compativel com os dados, quarentena da versao ruim). O que cada campo exige: `desempenho-mobile`, `references/offline-atualizacao.md`.

### Consulta de versao ao entrar

1. O app mostra a tela de entrada com o que ja tem; nao espera a rede.
2. Com rede, envia versao e plataforma; o servidor responde versao minima, recomendada e de onde atualizar. Espera curta; passou do tempo, segue.
3. Abaixo da minima conhecida: orientar atualizacao e limitar capacidades incompativeis conforme o contrato, preservando dados e caminho de recuperacao. Entre minima e recomendada: aviso que nao bloqueia. Em dia: nada.
4. Falta/falha da consulta de versao nao bloqueia por si uma capacidade offline ainda autorizada. Limites da concessao e controles de seguranca ja conhecidos continuam valendo; nao exigir rede para o login local valido.
5. Fila antiga nao e descartada por versao minima. Manter recepcao autenticada compativel OU recuperacao/reconciliacao, separando receber de autorizar/aplicar. Formato incompativel ou recusa desconhecida preserva evidencia em estado recuperavel; classificar erro temporario, reautenticacao, conflito e recusa definitiva, sem repetir indefinidamente esta ultima.
6. Antes de subir a minima, conferir que a versao nova ja esta disponivel no canal.

Ja existe par de versao (atual/minima) no projeto: a regra geral nasce estendendo esse par, nao criando outro.

### Tela "Atualizando"

- Ordem dos passos: enviando pendentes (se houver rede) -> baixando -> guardando o que sobrou -> pronto.
- Texto: "Atualizando o aplicativo. Seus lancamentos pendentes (N) estao guardados."
- Mostra os pendentes e envia quando autenticacao, compatibilidade e politica permitem; caso contrario preserva e informa recuperacao. Nao exige esvaziar toda a fila para update compativel nem oferece "limpar dados".
- Depois de reiniciar, uma vez so: "Atualizado para a versao X".
- Falha: no navegador segue na versao anterior e tenta na proxima entrada. Em app instalado nao se promete voltar a versao anterior; os dados ficam e a saida e uma versao corretiva.

### Migracao do banco local, ordem fixa

1. Contar a fila pendente e os rascunhos.
2. Copiar para o formato novo.
3. Conferir contagem, IDs, conteudo e estados/dependencias; contagem igual sozinha nao prova preservacao.
4. So entao, com commit/recuperacao comprovados e sem consumidor ativo dependente, retirar o formato velho.
5. Qualquer falha: manter o banco antigo e nao marcar como concluida.

Toda mudanca de formato leva numero de versao e uma migracao por salto, ensaiada a partir de cada versao ainda suportada, com a fila cheia. A unidade transacional, coordenacao de instancias e rollback compativel seguem o contrato tecnico; copiar/contar nao substitui essas garantias.

### O que e lixo e quando sai

| O que ficou velho | Quando apagar |
|---|---|
| Copia anterior do mesmo arquivo no cache | Apos ativacao/recuperacao comprovadas e sem cliente dependente; so prefixos e assets reconstituiveis do app |
| Chaves e tabelas locais de formato antigo | Depois do passo 4 da migracao |
| Instalador baixado | Depois de instalar com sucesso; em falha, fica para repetir |
| Base do dia e outros dados guardados | Pela coluna "Banco local" do Mapa do mobile |
| Fila pendente e rascunhos | NUNCA sao lixo. Nao saem em atualizacao, logout, troca de operador nem limpeza de cache; so com aceite do servidor ou revisao de alguem |

### Proibido

- apagar banco, cache ou fila no inicio da atualizacao ou como conserto;
- migracao destrutiva;
- trocar a versao ou recarregar com formulario aberto;
- baixar e executar codigo nao assinado ou desligar a verificacao de assinatura;
- prometer atualizacao silenciosa no Android fora da loja;
- perder ou versionar a chave de assinatura;
- subir a minima antes de a nova estar disponivel;
- dizer "atualizado" antes do reinicio.

### O fiscal exercita

- Depois de trocar a versao: conferir caches/chaves contra o mapa e a politica de recuperacao/clientes ativos; nenhuma pendencia vira lixo.
- Com formulario ou operacao em andamento a tela nao recarrega sozinha.
- Havendo tela de atualizacao: preservar IDs/conteudo/estados da fila; consulta de versao sem rede nao bloqueia por si capacidade autorizada; concessao/seguranca continuam valendo; falha no meio deixa dados e fila recuperaveis; "Atualizado para a versao X" aparece uma vez.
- Offline (acao `offline_grava`), com a rede desligada: executar, tocar duas vezes no botao, ver "pendente de envio" e UMA entrada na fila local; fechar e reabrir; religar a rede; conferir no banco UMA gravacao e a fila vazia; repetir o envio e ver que nao duplicou; abrir uma tela `so_online` e ver a mensagem de indisponivel. Reprova: sucesso sem gravacao local; prova so por tela, sem mostrar fila e banco; duplicidade; tela so online que simula dado; carregamento sem fim.
- Estagio no laudo, um dos seis de "Prova e alcance" do padrao tecnico: CODIGO_CONSTRUIDO, BUILD_GERADO, OFFLINE_VERIFICADO, DESEMPENHO_MEDIDO, ATUALIZACAO_VERIFICADA, PUBLICADO (criterio de cada um: `desempenho-mobile`); sem aparelho fisico, NAO_EXECUTADO.

## Redacao completa dos trechos encurtados no SKILL.md

8. Construir -> seguir a receita de `desempenho-mobile` desde a primeira capacidade: shell e primeira pagina utilizavel antes de sincronizacao/atualizacao, atualizacao implementada no canal escolhido e artefato medido; pagina limitada no DOM com leitura/validacao integral previa nao cumpre; nao encerrar prometendo otimizar depois.

- Padrao tecnico do projeto: linha em "Stack por escopo" so depois da decisao do responsavel; em "Offline e sincronizacao": persistencia, contexto e validade, escrita, recebimento, agendamento e recuperacao; em "Atualizacao e pacote": canal, compatibilidade, atualizador, build, recuperacao de update e "Prova e alcance" (o que cada campo exige: `desempenho-mobile`, `references/offline-atualizacao.md`).
