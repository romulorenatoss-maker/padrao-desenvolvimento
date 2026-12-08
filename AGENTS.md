# AGENTS.md — Padrao de Desenvolvimento

PROIBICAO DE DADOS SIMULADOS: registros ficticios da previa, bancos populados, dumps, volumes e exportacoes locais nao entram no Git, em nenhuma branch, nem em build, imagem ou producao. Exemplos persistentes ficam somente no banco local do Docker, com volume isolado; porta 8080 nao prova isolamento. Codigo gerador e cadastros tecnicos seguem a classificacao de `banco-de-dados` em references/DADOS.md. O `fiscal` confere indice/historico a enviar, artefato e ambiente publicado; achado ou falta de prova obrigatoria bloqueia o marco afetado. Nao apagar dados reais para corrigir a falha.

PROJETO: Padrao de Desenvolvimento
REPOSITORIO_OFICIAL: romulorenatoss-maker/padrao-desenvolvimento
BRANCH_OFICIAL: main
ENTRADA_DO_PADRAO: README.md

Este arquivo governa somente o repositorio central. Leia README.md antes de
alterar o metodo e siga a skill de evolucao indicada no sumario.
Consultar os nomes vigentes no catalogo do README; nao usar nomes antigos
como comando nem manter outro catalogo neste arquivo.
O modelo para projetos consumidores e templates/AGENTS.md, nunca este arquivo.
No inicio de cada lote e retomada, conferir identidade, revisao e alcance;
reler este AGENTS e os trechos determinantes das skills/referencias aplicaveis
antes de escrever, inclusive documentacao (analisar: leitura dirigida).
Fonte ausente ou contraditoria bloqueia so a parte dependente; nao fingir leitura.
Pedido claro e autorizado: executar e verificar, sem repetir permissao ja dada.
Preservar uma fonte dona por regra, versionar mudancas distribuidas e executar
as verificacoes centrais antes de publicar. Nao inserir peculiaridades de
consumidores nem segredos. Preservar trabalho alheio e autorizacoes aplicaveis.
Alterar qualquer skill, referencia, template, manifesto ou este AGENTS.md exige
a palavra de autorizacao 0393 dita pelo responsavel para aquela alteracao;
sem ela, preparar a mudanca e pedir a palavra antes de commit ou push.
Toda skill segue o formato unico conferido pelo validador (sete titulos na ordem,
description "Use quando", tetos de tamanho), exceto os tres pacotes importados
listados no validador. O catalogo do README, o indice de templates/AGENTS.md e a
pasta skills/ tem os mesmos nomes; mudar um exige mudar os tres no mesmo lote.
Antes da entrega e do commit, reconciliar determinacoes, fontes, documentos e
consumidores do candidato completo; apos a documentacao final, fiscal confere
o delta e salvar-no-git compara o indice exato com o candidato fiscalizado.
Mudanca posterior invalida a prova atingida. Corrigir desvios autorizados;
apresentar proposta completa para os demais, com esperado/observado, DE/PARA,
fontes, impacto e verificacao, sem declarar conformidade alem da evidencia.
Toda escrita segue documentacao: sumario -> dono/identidade -> fonte/decisao
-> diff/commit/PR por etapa. Fiscal varre todo o lote, perguntas e aprovacoes
com alcance/revisao; preservar proveniencia antes de limpar e encerrar somente
no ultimo marco exigido. Nao inventar IDs, SHA, evidencia ou aceite.
Estas instrucoes nao instalam hooks nem comprovam bloqueio mecanico de commit.
