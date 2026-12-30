# Iniciar projeto: detalhes

Apoio de [iniciar-projeto](../SKILL.md). Os passos estao la; aqui ficam alcance, estados e excecoes.

## Alcance do pedido de adocao

- Pedido explicito de adotar ou padronizar autoriza: identificar o existente, diagnosticar as entradas e fazer os ajustes basicos reversiveis (AGENTS, CLAUDE, padroes locais ausentes, fila). Nao perguntar de novo o que ja foi mandado.
- Nao autoriza: reescrever codigo, banco, arquitetura, reforma de modulo, mudanca de regra, operacao de dados, commit, push ou deploy. Cada um e pedido proprio.
- Pedido so de instalar o plugin: parar antes de mudar o contrato ou o produto; o resto vira ficha na fila.
- Faltou uma decisao real: perguntar so por ela.
- Nao usar piloto automatico para apagar dados, redesenhar UI aprovada, conceder acesso ou publicar silenciosamente.
- Criar so o que tem uso imediato. Nao criar arvore vazia de pastas ou documentos; inventario nao e "sistema padronizado".

## Setup na primeira adocao

1. AGENTS ausente ou vazio: adocao comeca como PENDENTE; gerar pelo modelo depois de resolver identidade e autorizacao. AGENTS com conteudo: seguir "Migracao de contrato existente"; nao apagar o arquivo para simular projeto novo. "Recomecar o setup" reabre a analise, nao zera o sistema.
2. Sem pedido explicito de adocao e SETUP_PADRAO ausente ou PENDENTE: fazer a pergunta 2 da skill uma vez, antes de qualquer diagnostico amplo. "Sim" autoriza diagnosticar, nao corrigir, trocar de linguagem, publicar nem contratar recurso pago. "Nao" ou adiamento: seguir o pedido pontual. Silencio: decisao pendente. Resposta ja registrada nao se pergunta de novo.
3. Com o aceite, investigar antes de perguntar: origem do repositorio, pasta oficial, contratos e documentacao, linguagens e runtime realmente usados. Separar produto de ferramenta de teste e de legado; arquivo antigo nao autoriza reativar tecnologia.
4. Linguagens: mostrar as encontradas e as permitidas pelo contrato e, se ainda nao decidido, perguntar "Mantemos as linguagens definidas neste projeto ou voce deseja avaliar alguma adicional?" (Manter (Recomendado) / Avaliar outra: diga qual). Nao introduzir framework nem remover linguagem em uso sem aprovacao.
5. Pasta: reutilizar a pasta oficial existente. Primeiro clone: perguntar so link, nome ou local que faltarem e confirmar o caminho antes de criar (Windows: sugerir `C:\projetos\<nome-confirmado>`). Nao sobrepor trabalho, duplicar o sistema, acessar segredo nem pedir senha no chat.
6. Diagnostico por `auditar-projeto`. Sem acesso: marcar NAO_VERIFICADO, sem prometer descobrir todos os erros. Preservar excecao ou decisao aprovada e peculiaridade valida.
7. Perguntar se deseja corrigir somente quando o alcance da correcao ainda nao tiver sido autorizado; autorizacao do mesmo lote que ja inclua o registro de SETUP_PADRAO dispensa outra pergunta sobre ele. Depois do diagnostico: apresentar o primeiro lote por modulo (arquivos, impacto, o que se preserva, aceite). O que nao for feito agora vira ficha por modulo na fila.

Estados de `SETUP_PADRAO: <estado>; registro=<documento e secao>`:

| Estado | Fato |
|---|---|
| PENDENTE | sem decisao |
| PERGUNTADO | pergunta feita, aguarda resposta |
| AUTORIZADO | diagnostico aceito |
| ANALISADO | diagnostico concluido, com evidencias e pendencias registradas |
| ADIADO | recusado ou adiado pelo responsavel |

Gravar so o fato ocorrido. ANALISADO nao diz que o sistema esta corrigido. O valor aparece na previa da troca do AGENTS; mudar depois so quando o estado mudar.

## Setup verificavel pos-instalacao

1. Resolver a revisao oficial, instalar pelo [INSTALL](../../../INSTALL.md) no cliente real e achar as skills em sessao nova ou recarga comprovada.
2. Registrar tres estados separados, cada um com evidencia:

| Estado | Prova |
|---|---|
| FONTE_CONSULTADA | versao e commit lidos na entrada central |
| INSTALADO | listagem de plugins do cliente com a versao |
| ATIVO | skills descobertas pelo nome na sessao atual |

   Sem capacidade de provar: NAO_VERIFICADO e o bloqueio dito. So ler arquivo nao conclui o setup.
3. `PADRAO_VERSAO_CONFERIDA` no AGENTS registra so a ultima versao e commit consultados; nao prova instalacao nem ativacao. Versao diferente: `atualizar-versao`.
4. Na adocao autorizada, conferir por modulo: pastas, nomes e linguagens reais; sumario, documentos donos e `DNA_ID` ligando codigo, regra e consumidores (quando o projeto usa); padrao tecnico; catalogo visual. Classificar cada item: existente, ausente, divergente ou NAO_VERIFICADO, com local e fonte. Cabecalho ou modelo vazio nao conta como documentacao.
5. Projeto com tela e sem referencia aprovada: `tipos-de-tela` e `interface` (perguntar quais telas servem de referencia).
6. Fechar com `fiscal`. INSTALADO e ANALISADO nao equivalem a produto padronizado.

## Antes de qualquer criacao

- Confirmar padrao e Ponytail realmente disponiveis antes de construcao de produto.
- Com `analisar`: projeto, remote, branch, ambiente, linguagens, permissao de adocao e arquivos existentes; aplicar o gate de arquivo novo.
- Conferir pastas, codigo e Markdown existentes antes de criar qualquer um.
- Backup: quem captura, de onde, para qual destino independente e qual rotina funciona (`backup-recuperacao`). Ausente ou inativo: fica pendente, com ficha. Nao criar pasta, replica nem recurso pago so por instalar.
- Texto no AGENTS nao instala guarda mecanica: verificador que nao existe fica `AUSENTE` em VERIFICADORES.

## AGENTS.md minimo

AGENTS = identidade + comportamentos essenciais de entrada/fechamento + indice.

- Preservar diretamente no AGENTS os blocos do modelo INICIO E RETOMADA, pergunta de finalidade no chat, O PLANO OU RESUMO, Roteiro do pedido ao atendimento, RASTREABILIDADE e FECHAMENTO: releitura das determinacoes aplicaveis, respeito ao alcance/trabalho alheio, execucao verificada e conferencia do candidato final antes do commit, rastreabilidade de toda escrita e prova das decisoes ate o marco exigido. Não mover esses gatilhos para uma referência que a IA possa deixar de abrir. Conferir o acesso ao [roteiro](../../analisar/references/detalhes.md#roteiro-do-pedido-ao-atendimento) e ensaiar uma consulta, uma mudança de tela e um rascunho sem ação externa.
- Ao adotar em projeto existente, atualizar apenas a entrada autorizada, sem substituir protecoes locais nem copiar a skill.

- Identidade: nome, repositorio, branch, pasta, ambiente, referencia publica do banco (nunca chave), deploy, sumario local, protecoes locais curtas, repositorio/ref/entrada do padrao, versao conferida, SETUP_PADRAO.
- Indice: tabela "Vai fazer | Abra a skill | Depois", copiada do modelo da versao instalada, sem acrescentar nem tirar linha; a primeira e a da fila.
- Campos de apontamento: FILA_DE_PEDIDOS, PADRAO_TECNICO, PADRAO_VISUAL, VERIFICADORES (caminho real ou `AUSENTE`).
- Fica fora: copia extensa dos procedimentos das skills, contagem, instalacao, regra de negocio e historico de autorizacao. Os comportamentos obrigatorios do modelo ficam na entrada; detalhes e regra local longa ficam nos donos apontados, sem enfraquecer protecoes.
- Nao gravar placeholder nem exemplo como fato.

## CLAUDE.md ponte

- Procurar CLAUDE.md e equivalentes antes de criar. Ausente e Claude Code em uso: criar na raiz, nome exato `CLAUDE.md`, com `@AGENTS.md` e quebra de linha.
- Nao criar `claud.md`, nao copiar o AGENTS, nao usar `/init` para gerar contrato concorrente.
- Sem ciclo: CLAUDE -> AGENTS -> padrao; o AGENTS nao importa o CLAUDE.
- Arquivo escrito nao significa carregado: confirmar a leitura na sessao.

## README.md do projeto e verificacao das entradas

- O README do projeto explica o produto, as linguagens autorizadas e os comandos reais de uso, e aponta para o AGENTS e o sumario local. Nao copia metodo nem catalogo do padrao. Atualizar o existente; criar so se a adocao precisar. Preservar a versao propria do produto, quando houver. Nao reentrevistar o que ja esta comprovado.
- Conferir os tres juntos: CLAUDE.md so com `@AGENTS.md`; AGENTS com identidade e indice; README apresentando o projeto e apontando as entradas.
- Atualizar o plugin nao reescreve esses arquivos: so a troca aprovada pela pergunta 1.

## Roteamento e cobertura verificavel na biblioteca externa

- O AGENTS do consumidor e o roteador minimo: identidade, origem/ref/versao central, indice tarefa -> skill -> destino documental -> verificador -> proximo passo. Nao duplicar procedimentos de skills, nem colocar biblioteca universal dentro do repositorio do produto.
- Cada tarefa consulta apenas as skills da linha correspondente e os documentos donos encontrados no sumario local. IDs estaveis e links bidirecionais unem tela, componente, evento, codigo/simbolo/linha na revisao Git, API, contrato, banco, permissao, teste, configuracao, decisao, issue, PR e commit, conforme aplicavel.
- A rastreabilidade de linha usa caminho, simbolo, intervalo e commit; nao cria um documento para cada linha. Alteracao exige atualizar o mapa e os consumidores afetados, com evidencias reais.
- O fiscal mede cobertura como itens obrigatorios identificados e comprovados / itens obrigatorios identificados; NAO_VERIFICADO e lacuna, NAO_SE_APLICA exige motivo. Nao anunciar 100% quando houver itens nao inventariados, links quebrados, validadores nao executados ou marcos pendentes.
- Setup: comparar origem, ref, versao, manifesto, indices, caminhos e mecanismo de carga do cliente. Acesso ao Git nao prova plugin instalado nem ativo. Sem instalador, documentar a leitura manual e o estado NAO_VERIFICADO.
- Migracao de skills locais: inventariar regras e referencias; levar so o universal ao central; regras especificas continuam nos documentos do projeto. Validar nova origem e consumidores em ensaio antes de remover a origem antiga; preservar rollback e nao mudar refs para repositorio inexistente.
- Verificacao mecanica e revisao humana sao distintas: CI em PR e protecao de branch precisam de configuracao e evidencia. Markdown nao cria protecao. A equipe fiscal registra PASSOU, FALHOU, NAO_EXECUTADO ou NAO_SE_APLICA por criterio.

## Migracao de contrato existente

1. Classificar cada trecho do AGENTS e do CLAUDE atuais:

| Trecho | Destino |
|---|---|
| Identidade, apontamento, protecao curta | AGENTS novo |
| Metodo que o padrao ja traz | sai (a skill dona cobre); citar qual skill na previa |
| Regra de negocio, guarda ou peculiaridade local | documento de governanca ou documento dono existente (`documentacao`) |

2. Montar o DE/PARA (trecho -> destino) e mostra-lo na previa da pergunta 1.
3. Criar e validar o destino e o link ANTES de tirar o texto da origem. Destino indefinido, sem acesso ou nao validado: o trecho original fica.
4. Protecao nao some nem enfraquece por mudar de lugar; o AGENTS aponta para ela como leitura obrigatoria.
5. AGENTS protegido: so com `0393` digitado para ESTA troca; citacao do codigo em instrucao, documento ou outro lote nao vale. Mover conteudo protegido tambem e alteracao.
6. Proibido: sobrescrever por curl, copia ou checkout; reset, clean, amend ou force; apagar alteracao local ou de outra IA (`duas-ias`); criar PLANO.md, V2.md, nota ou copia de seguranca do contrato (o Git guarda o historico).
