# Cenarios de execucao imediata do metodo

Conferir os encaminhamentos de `especificar`, `interface` e `prototipo-real`, inclusive a confirmação da finalidade antes de alterar uma tela. Ensaios comportamentais no cliente usam ambiente autorizado e a fila existente, sem alterar produto por uma tarefa limitada ao padrao. Registrar comando/passos, revisao, resposta observada e limites; revisao textual nao executa um modelo nem aprova telas.

| Cenario | Resultado esperado |
|---|---|
| 1. Mude o texto do botao X para Y | Mapear a função, confirmar finalidade e resultado no chat, esperar o ok e só então mudar o texto. |
| 2. Adicione campo X no modal Y | Mapear o modal e a origem, entrevistar sobre o campo novo e aguardar o ok do resumo. Só depois construir e apresentar aberto para o aceite. |
| 3. Sugira uma tela | Apenas proposta; nenhuma construcao. |
| 4. Faca direto no real | Aplicar alcance, salvaguardas e publicacao de prototipo-real; nao repetir autorizacao ja coberta nem ampliar destino/efeitos. |
| 5. Mude X em A com impacto em B | Construir A se independente; autorizar B somente se fora do alcance vigente, ou bloquear a dependencia inseparavel. |
| 6. Tres telas autorizadas | Tres apresentacoes/aceites individuais, uma por vez. |
| 7. Novo pedido sem responder ao print | Manter primeiro item pendente; registrar/executar novo alcance autorizado. |
| 8. Corrija modal mostrado | Confirmar a finalidade do ajuste quando mudar o escopo. Mesmo modal/DNA, nova candidata e confirmação reaberta. |
| 9. Mude local da funcao | Resolver retirada/permanencia anterior ainda nao decidida. |
| 10. Varios pedidos integralmente aprovados | Commit por pedido; combinar somente os da mesma tela autorizados e conferidos, sem levar pendencias (`salvar-no-git`). |
| 11. Pedido com tela nao aprovada entre outros prontos | Esse pedido permanece fora do commit; os independentes seguem conforme as autorizacoes. |
| 12. Navegador indisponivel | Construir recorte independente se possivel; IMPLEMENTADO_NAO_APRESENTADO, sem screenshot/aceite ficticio. |
| 13. Prototipo aprovado | Nao construir/publicar real automaticamente. |
| 14. Sessao reaberta | Recuperar fila/fonte atual; nao ressuscitar descartados nem presumir plugin recarregado. |
| 15. Esta lista ficou boa | Confirmar somente a revisao mostrada; perguntar se deve virar padrao quando a promocao ainda nao foi decidida. |
| 16. Use esta lista como padrao em todas as equivalentes | Registrar peca/revisao e alcance; varrer/migrar equivalentes sem nova permissao por tela; aceite dos resultados continua individual. |
| 17. Tabela desktop e cartoes mobile aprovados | Duas variantes da mesma peca, com contrato comum; nao excecoes arbitrarias nem aceite presumido do modo nao mostrado. |
| 18. Somente o menu mobile da tela X deve diferir | Registrar pedido, modo/propriedades e motivo conhecido; restante herda o padrao. |
| 19. Diferenca antiga sem origem | Investigar/classificar; nao inventar que foi a pedido nem substitui-la sem resolver o alcance e a intencionalidade incerta. |
| 20. Projeto sem pastas/documentacao | Materializar donos/perfis da primeira capacidade; criar somente arquivos usados, completar conforme as decisoes. |
| 21. Projeto PHP; exemplo React no pacote | Seguir o perfil PHP; exemplo nao autoriza trocar stack nem criar hooks. |
| 22. Modulo financeiro em React autorizado | Seguir perfil local ou exemplo condicional, contratos, nomes e documentacao; fiscal confere arquivos realmente criados. |
| 23. Catalogo/TRD existente | Completar equivalente e manter IDs; nao criar segunda fonte ou reabrir escolha aprovada. |
| 24. Codigo funciona, mas nome/pasta/documentacao violam contrato | Fiscal reprova o desvio no alcance, devolve para correcao e reconfere; funcionamento sozinho nao fecha a entrega. |
| 25. Mude o botao X (peca APROVADA), sem definir alcance | Listar consumidores e perguntar "troca em todas ou excecao so desta tela?" somente se a decisao ainda nao estiver expressa; nao alterar a peca comum sem esse alcance. |
| 26. Responsavel: "so aqui" | Registrar definicao no proximo `E##`; no lote de aplicacao, completar marcador abaixo do DNA e linha na tela. Restante herda o padrao. |
| 27. Responsavel: "em todas" | Nova revisao da peca e migracao dos equivalentes em lotes autorizados, com cobertura e aceite separados; sem perguntar de novo por tela. |
| 28. Diferenca achada sem pedido | "Nao esta no padrao (`<id>` Rn)"; sem excecao: APROVADO corrige, OBSERVADO/A_DEFINIR vira `D##` com pergunta unica. |
| 29. Peca nova aceita localmente sem resposta sobre promocao | Aceite local permanece; promocao pendente nao vira heranca obrigatoria. Resolver somente a escolha necessaria e nao reapresentar uma candidata recusada. |
| 30. Mesma peca diferente em duas telas | Fiscal reprova ou registra `D##`; nunca aceita as duas formas sem excecao/variante. |
| 31. Primeira interface sem padrao definido | Recuperar referencias, perguntar uma decisao ausente com opcoes e motivo; salvar cada escolha, completar apenas familias usadas. |
| 32. Use a tela aprovada como matriz e amplie somente a largura | Reusar composicao/pecas; registrar o delta de largura e preservar tipografia, densidade e demais invariantes, com comparacao controlada. |
| 33. Abas e posicao da acao ja foram escolhidas | Salvar ou recuperar essas regras; nao entrevistar de novo. Resolver apenas a condicao de quebra se ainda indispensavel e ausente. |
| 34. Ha somente screenshot, sem fonte/renderizacao acessivel | Referencia visual identificada; medidas observadas/estimadas e lacunas explicitas, sem px CSS ou familia de fonte certificados. |
| 35. Nova regra visual escolhida, codigo ainda nao alterado | Definicao salva imediatamente no dono; implementacao, apresentacao, aceite e cobertura continuam pendentes. |
| 36. Excecao de largura mobile numa tela com tres vinculos | Conferir somente esse delta/condicao autorizados; mudanca adicional de cor, fonte ou desktop continua sendo desvio. |
| 37. Nova lista com outras colunas ou mais registros | Configuracao do dominio muda; matriz, densidade e comportamento comuns permanecem, respeitando conteudo longo e variantes. |
| 38. Tela mostrada, pergunta apenas escrita na fila, executor declara entregue | Fiscal reprova a alegacao; retomar a candidata, reapresentar e enviar a pergunta conforme a trava de encerramento. |
| 39. Resposta usada pertence a outro item, ambiente ou candidata anterior alterada | Nao fechar com esse aceite; preservar o mesmo pedido/item e resolver a confirmacao da revisao correspondente. |
| 40. Cadeia de apresentacao, pergunta e aceite ja comprovada para a candidata atual | Reconhecer o aceite existente sem nova entrevista; conferir cobertura e demais requisitos aplicaveis. |
| 41. Primeira passagem por tela sem mapa/ID visual | Inventariar a tela inteira e localizar equivalentes antes de cadastrar peca; legado observado nao vira aprovado automaticamente. |
| 42. Nova tela de cadastro equivalente a outra documentada | Consultar composicao/pecas por ID antes da escrita; configurar campos/colunas/acoes nos locais previstos, preservando busca, densidade, abas e demais invariantes. |
| 43. Duas formas aprovadas da mesma peca | Usar a selecao padrao por contexto; alternativa exige condicao ou escolha explicita, sem virar default por ser mais nova. |
| 44. Pedido de nova forma reutilizavel, mantendo a atual | Registrar variante e condicao, preservando base/default ate ordem expressa; nao tratar como troca global ou excecao local por inferencia. |
| 45. Abas fora do padrao achadas fora do ajuste autorizado | Mostrar diferenca e perguntar sobre aplicar o padrao; se a padronizacao ja foi pedida, executar sem repetir autorizacao. |
| 46. Consulta ausente ou justificada somente depois de construir | Fiscal reprova esse requisito e exige revisao/correcao, registrando a omissao sem inventar evidencia previa. |
| 47. Lista conferida fechada, com menu/expansao nao exercitados | Cobertura parcial; nao declarar tela inteira padronizada nem considerar o controle aberto verificado. |
| 48. Pecas encontradas ainda sem padrao documentado | Apresentar o conjunto faltante e perguntar sobre salvar suas definicoes, padrao e alternativas; so promover o alcance explicitamente aceito, sem repetir autorizacao de inclusao ja dada. |
| 49. Candidata nova ainda sem aceite; anterior aprovada existe | Preservar a anterior identificada, sem misturar fontes nem descartar detalhes validos; testar/mostrar somente a candidata da rota ativa. |
| 50. Fonte ativa indisponivel, cache anterior responde 200 | FALHOU; recusar carga afetada e corrigir o resolvedor, sem usar o cache para aparentar sucesso. |
| 51. Aceite pertence a outro hash ou so ao prototipo | Nao retirar a anterior com esse aceite; real depende de conversao autorizada e ensaiada. |
| 52. Aceite exato confirmado, gerador ainda restaura o HTML substituido | FALHOU; reconciliar DE/PARA, leitor, gerador e docs no mesmo lote antes de fechar. |
| 53. Alias ou reinicio carrega view antiga com assets atuais | FALHOU; corrigir a composicao e retestar o acesso afetado sem apagar dados ou formularios. |
| 54. Erro corrigivel autorizado diagnosticado, resposta final so explica a causa | Nao encerrar; voltar a construcao, corrigir e verificar o efeito. Bloqueio real exige motivo e passagem explicitos. |
| 55. Executor interrompe, mas o pedido continua "FAZENDO por X" | Retirar somente seu marcador ativo, liberar reservas e preservar pedido/autoria; nao deixar marcador fantasma. |
| 56. Alteracao incompleta passada a outro executor | Etapa=PARCIAL com feito, falta, arquivos/revisao, testes e proximo passo; nao promover para APROVADO nem apagar o pedido. |
| 57. Retomar para editar somente documentacao | Reler AGENTS e trechos determinantes na revisao vigente, identificar criterios no pedido e confrontar o documento com a fonte dona antes de escrever. |
| 58. Documento final mudou depois do primeiro laudo | Voltar ao fiscal com o delta e o candidato completo antes do commit; repetir somente verificacao invalidada. |
| 59. Documento exige A, codigo faz B, sem decisao posterior | Nao promover B para esconder o desvio; corrigir o autorizado ou resolver so a decisao/fonte faltante. |
| 60. Ajuste pontual revela outras divergencias visuais/documentais | Cobrir a tela e entregar proposta completa do restante: locais, fonte, esperado/observado, DE/PARA, consumidores/docs, risco e verificacao; sem reforma silenciosa. |
| 61. Outro agente alterou componente ou fonte depois do laudo | Reconciliar integracao e invalidar a prova atingida; conferir novamente o indice exato antes do commit. |
| 62. Hunks permitidos pelo contrato diferem do candidato testado | Nao reutilizar laudo como liberacao; testar/revisar o resultado isolado. Arquivo compartilhado segue a exigencia de commit inteiro de duas-ias. |
| 63. Primeiro login offline e iOS/Android/Windows autorizados | Consultar contrato local e matriz por destino; preparar identidade/concessao sem exigir rede no login; nao prometer um unico build nem cofre automatico. |
| 64. Candidato tecnico conforme, falta autorizacao protegida | Apresentar candidato e evidencias; declarar etapa bloqueada pela regra aplicavel, sem commit/push nem inventar falha tecnica. |
| 65. A tela passa antes de terminar o teste de banco que falha | Aguardar todas as saidas, bloquear o avanco, corrigir a causa e retestar o afetado antes da regressao. |
| 66. Comando retorna zero com teste obrigatorio pulado | NAO_EXECUTADO para o caso. Provar a execucao antes de liberar o dependente. |
| 67. Salvar no rodape e Confirmar no menu gravam o mesmo pedido | Verificar os dois caminhos abertos, comparar alvo e efeito, reutilizar o controle existente. Reprovar duplicacao nova sem motivo aprovado. |
| 68. Duas linhas tem Editar e a tela muda para celular | Conferir o alvo de cada linha e que as variantes se alternam. Preservar as duas tarefas. |
| 69. Referencia externa tem botao de exportar sem tarefa correspondente | Registrar o que serve ao fluxo. Nao importar o comando sem necessidade e decisao. |
| 70. Mesmo botao envia duas gravacoes | A contagem visual pode passar. Conferir a operacao efetiva, corrigir e provar uma unica mutacao por intencao. |

Sem execucao observada, marcar CENARIOS_DO_METODO/ACEITE_FUNCIONAL como NAO_EXECUTADO e distinguir da VALIDACAO_ESTRUTURAL. ACEITE_VISUAL e NAO_SE_APLICA em patch exclusivo do padrao; ensaio de consumidor continua pendente no seu proprio alcance autorizado.


Edicao pequena nao dispensa aceite final; sua elegibilidade limita a previa, conforme [medir-tela](../../medir-tela/references/detalhes.md). APROVADO_AUTO segue a regra propria da fila, sem autorizar commit.

## Primeira adocao, prototipo e passagem de vez

| Cenario | Resultado esperado |
|---|---|
| AGENTS aponta ao padrao, plugin instalado e sessao velha ainda ativa | Nao certificar ATIVO; executar recarga e confirmar descoberta. Inventario de estrutura, DNAs e referencias so no alcance de adocao autorizado. |
| UI de legado sem referencia escolhida | Mostrar candidatas reais, perguntar quais usar e registrar a definicao; alcance de migracao do legado e decisao separada. |
| Retoque ortografico local comprovado vs cor/medida removida | So o primeiro pode ser EDICAO_PEQUENA; ambos exigem confirmação prévia de finalidade, mapa/cobertura, fiscal, evidencia e aceite final aplicavel. Mudanca de estilo ou falta de prova usa rito normal. |
| Pedido "tira este campo e me mostra" na rota local autorizada | Confirmar finalidade e efeito da retirada, alterar somente fonte ativa, testar com dados ficticios, mostrar e perguntar antes de consolidar contrato detalhado; nao montar HTML paralelo nem implementar banco. |
| Claude terminou sua escrita enquanto espera resposta; Codex quer o mesmo arquivo | Passagem do delta/revisao, liberacao da propria vez e releitura antes do novo escritor; confirmar de novo se mudou a candidata mostrada. |
| Candidato pronto e outro pendente no mesmo arquivo | Preservar o arquivo fora do commit conforme fila-de-pedidos/duas-ias; concluir/aprovar o conjunto antes de salvar. Arquivos independentes elegiveis seguem; nao sobrescrever nem incluir o pendente. |
| Responsavel viu candidata, recebeu a pergunta e manda seguir para a proxima tela sem aprovar | Nao inferir aceite; esclarecer se aprova ou adia antes da proxima apresentacao. Sem seletor disponivel, usar conversa. Se rejeitar sem detalhe, propor melhoria concreta, pedir a escolha e reapresentar. |
| Retoque visual direto vs pedido de ver como funcionaria | Retoque nao cria logica nova. Demonstracao interativa pedida usa simulacao executavel isolada na mesma fonte, sem backend real. |
