---
name: verificar
description: "Use quando terminar qualquer tarefa tecnica, antes de avisar que acabou: testar o pedido, guardar a evidencia, corrigir o que falhar e classificar o que nao foi executado."
---

# Verificar

Estados: PASSOU, FALHOU, NAO_EXECUTADO, NAO_SE_APLICA. Item sem evidencia e NAO_EXECUTADO, nunca PASSOU. Verificar pelo efeito, nao pela quantidade de arquivos. Marca `[maquina*]` = verificador declarado pelo projeto; sem ele, leitura. Detalhe de cada passo: [detalhes](references/detalhes.md).

## Quando usar
- Fim de toda construcao, correcao ou remocao.
- "Testou?", "funciona?", "pode fechar?".

## Consulte antes
- Ficha do pedido (`fila-de-pedidos`) e a Especificacao aprovada (`especificar`).
- Padrao tecnico do projeto, secao "Verificacao e fiscal": o projeto declara no AGENTS os comandos reais (Mixupa: `docs/architecture/componentes/sistema.padrao_tecnico.md`).
- Escopo e arquivos previstos de `analisar`.
- [references/detalhes.md](references/detalhes.md); [references/cenarios.md](references/cenarios.md) so para ensaiar o metodo.

## Passos
1. Checklist por edicao: o pedido inteiro foi atendido, nada alem dele, so arquivos previstos. Saida: tabela esperado / observado / evidencia / estado por item do pedido (inclusive o que ele mandou retirar).
2. Testar o cenario do pedido no ambiente local: executar a acao, ver o efeito, recarregar e ver que ficou; cancelar e ver que nao gravou; onde ha "se X entao Y", provocar X; permissao: um caso permitido e um negado. Sempre depois da ultima alteracao (inclusive a feita ao pegar arquivo antes ocupado por outra IA) e antes de mostrar a tela. Saida: passos feitos.
3. Teste automatico obrigatorio em correcao de defeito e em acao que grava dinheiro, estoque ou permissao. Saida: o teste e o comando que o roda. [maquina*] o projeto declara o runner.
4. Evidencia = comando rodado ou rota e clique, com o resultado, sobre o conteudo atual. Aviso na tela, print ou simulacao nao vale. Mudou depois, a evidencia vence. [maquina*] Mixupa: `node scripts/documentacao/lote.js painel <arquivos>`.
5. Falhou e e corrigivel no alcance: voltar a `construir`, corrigir e retestar so o que foi atingido, sem repeticao sem motivo. Bloqueio externo: registrar o impedimento concreto e o que falta. Antes de resposta final de encerramento ou passagem, reconferir as fichas do alcance: item pronto e autorizado abandonado por entrega parcial reprova e volta a `construir` para corrigir e verificar.
6. Aceite por efeito (tabela em detalhes): visual `interface`, funcional `especificar`, dados e backup `backup-recuperacao`, seguranca por risco (`seguranca`), desempenho `desempenho-mobile`, documentacao `documentacao`.
7. Limpar somente registros temporarios proprios do ensaio, por IDs/rollback; preservar exemplos confirmados da previa no banco Docker local (`banco-de-dados`). Sem limpeza segura, registrar e bloquear o fechamento afetado.
8. Gravar a evidencia na ficha, seguir para `fiscal` e depois para `fila-de-pedidos`: abrir a tela no ambiente local, mostrar e fazer a pergunta de aceite dela antes do aviso final e do commit (aprovacao automatica LIGADA: passo 14 dela, sem pergunta). Ensaio local nunca certifica producao.

## Perguntas ao responsavel
Nenhuma (o aceite e da fila de pedidos).

## Onde documentar
- Evidencia (escopo/SHA, ambiente, cenario, comando ou passos, resultado, limites): na ficha do pedido.
- Estado de implementacao: no documento dono da tela ou regra (`documentacao`).
- Teste novo e saida: nos destinos previstos do projeto; nunca certificado ou plano paralelo.

## O fiscal confere
- Toda linha do pedido tem evidencia sobre o conteudo atual. [leitura]
- Ensaio nao vencido. [maquina*]
- Gravacao relida depois de recarregar. [leitura]
- Caso negado exercitado. [leitura]
- Nenhum PASSOU sem saida de comando. [leitura]

## Sem recurso
- Sem hook ou verificador: rodar o comando a mao e colar a saida na ficha.
- Sem subagente: a mesma IA refaz a lista em passada separada e declara "sem fiscal separado".
- Sem menu de opcoes: nao se aplica (nao ha pergunta).