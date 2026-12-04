---
name: economia-de-tokens
description: "Use quando o responsavel falar de consumo, contexto, modelo, esforco, MCP ou reiniciar a sessao do executor no Claude Code ou no Codex."
---

## Quando usar

- "Estou gastando muito token", "o contexto encheu", "compacta", "limpa a sessao".
- "Qual modelo ou esforco usar para isso?", "troca para o modelo barato".
- "Desliga os MCPs que nao uso", "o que esta pesando na sessao?".
- Fim de um recorte fechado e a proxima tarefa e independente.

## Consulte antes

- [references/clientes.md](references/clientes.md): comandos por cliente, medicao e a [matriz por situacao](references/clientes.md#roteamento-de-capacidade-por-situacao) (R3, R2, R0, R1).
- [construir](../construir/SKILL.md): encerramento e fiscal exigido antes de qualquer reset.
- [iniciar-projeto](../iniciar-projeto/SKILL.md): dono do perfil otimizado (pergunta, registro, PREFERIDO/CONFIGURADO/ATIVO).
- [interface](../interface/SKILL.md): consulta de design continua nela.
- Registro de continuidade ou fila privada que o projeto ja tem.

## Passos

1. **Contexto.** Mesma tarefa: manter a sessao e compactar pelo mecanismo nativo, com resumo de objetivo, decisoes, pendencias e proximo passo. Tarefa independente: contexto novo so apos o passo 6. Nao limpar a cada mensagem; `/clear` nao devolve cota.
2. **Continuidade.** Antes de compactar ou resetar com trabalho a recuperar, gravar no registro que ja existe (nunca memoria paralela): objetivo e aceite, repo/branch/revisao, fontes donas, o que mudou, testes e resultados, decisoes, pendencias, proximo passo. Sem segredos. Na retomada, conferir esse registro sem reler o transcript.
3. **Modelo e esforco.** Classificar pela matriz em `references/clientes.md` (o risco comprovado vale mais que o tamanho do diff) e mapear o nivel ao cliente real, sem nome fixo. Respeitar perfil aprovado e escolha expressa. Nao trocar no meio de lote aberto nem de chamada: ativar no proximo ponto seguro. Registrar numa linha nivel, recomendado e efetivo; se nao der para confirmar, dizer NAO_VERIFICADO.
4. **MCP.** Preferir ferramenta nativa. Consultar so os servidores pertinentes. Distinguir nao invocado, esquema adiado e servidor desativado. Desligar so com controle nativo autorizado; nao remover servidor nem mudar configuracao persistente fora do alcance.
5. **Uso.** Diagnosticar em checkpoint ou a pedido, nao a cada turno. Separar contexto ativo, tokens reais, limite do plano e custo. Advisor le a conversa e soma tokens. Sem metrica, marcar NAO_MEDIDO; nao prometer economia, percentual ou cota recuperada.
6. **Reset do executor.** Gatilho: recorte fechado e proxima tarefa independente. Impedem o reset: pendencia que impede fechar o recorte, aprovacao aguardada, agente ativo, escrita compartilhada sem liberacao. Se nada impede, resetar so a sessao do executor, pelo mecanismo do cliente. Nunca resetar o coordenador, nem criar executor concorrente, nem apagar dados ou documentos. Sem mecanismo no host, declarar "reset nao executado". Nao resetar a cada pequena correcao. Na nova sessao, seguir AGENTS, mapa de `analisar`, skills pertinentes.

## Perguntas ao responsavel

Nenhuma aqui. A pergunta "Deseja usar o modo otimizado sempre neste projeto?" e feita uma vez por [iniciar-projeto](../iniciar-projeto/SKILL.md); recusa ou adiamento registrados nao a repetem.

## Onde documentar

- Continuidade: registro ou fila privada existente do projeto.
- Nivel, modelo e esforco efetivos: andamento ou perfil existente, uma linha.
- Perfil otimizado e configuracao: dono definido em `iniciar-projeto`.
- Comando ou capacidade nova de cliente: `references/clientes.md`.

## O fiscal confere

- [leitura] Cliente, versao, modelo e esforco efetivos batem com a alegacao; senao, NAO_VERIFICADO.
- [leitura] Mudanca realmente aplicada; estados de MCP distintos; continuidade registrada antes do reset.
- [leitura] Nenhuma obrigacao do projeto cortada; nenhuma reducao de capacidade em tarefa R3.
- [leitura] Antes/depois so com metrica, tarefa e janela comparaveis; sem ganho prometido sem medicao.
- [leitura] Reset so apos fechamento conferido, so no executor; senao "reset nao executado".
- [maquina] Links `](references/clientes.md)` e `](references/clientes.md#roteamento-de-capacidade-por-situacao)` presentes (validate_standard.py).

## Sem recurso

- Sem hook ou telemetria: nao instalar; usar o registro existente e marcar NAO_MEDIDO.
- Sem subagente ou advisor: seguir sozinho e registrar que o fiscal independente nao rodou.
- Sem menu de opcoes ou seletor de modelo: recomendar o nivel por texto, dizer que a troca e do responsavel e marcar NAO_VERIFICADO.
- Sem comando de reset no host: "reset nao executado"; nao simular limpeza.