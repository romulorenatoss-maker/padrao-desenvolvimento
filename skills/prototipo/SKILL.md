---
name: prototipo
description: "Use quando for montar, ajustar ou revisar uma tela no prototipo local antes do real: front-end primeiro, na fonte unica ativa, com dados ficticios e sem publicar."
---

# Prototipo

Prototipo especifica a mudanca; nao comprova backend, seguranca nem publicacao. Detalhe extenso: [references/detalhes.md](references/detalhes.md).

## Quando usar

- "mostra como ficaria", "faz no prototipo", "cria antes", "ajusta essa tela"
- revisao visual iterativa de tela, aba ou modal
- pedido de interface sem ambiente dito (padrao: prototipo; nao perguntar "prototipo ou real?")

## Consulte antes

1. AGENTS do projeto, campo AMBIENTE_LOCAL (endereco, pasta e branch). Exemplo Mixupa: porta 8080.
2. Documento da tela no projeto (so o reutilizavel; leitura proporcional ao pedido).
3. `tipos-de-tela` (molde da tela) e `interface` (tema e pecas).
4. `fila-de-pedidos` (ficha do pedido) e `documentacao` (destino).
5. [references/detalhes.md](references/detalhes.md) para ensaio de persistencia, DE/PARA e paridade.
6. `banco-de-dados`: [isolamento de dados simulados](../../references/DADOS.md#isolamento-de-dados-simulados); codigo da tela e registros de exemplo tem destinos distintos.

## Passos

1. Confirmar a instancia e a fonte ativa: qual arquivo (view, JS, CSS) o endereco local realmente carrega. Todas as IAs usam a mesma fonte; pasta compartilhada nao basta se cada acesso carrega copia diferente. Fonte indisponivel: informar o impedimento, nunca servir copia antiga.
2. Front-end primeiro na fonte ativa: tela dentro da casca do sistema, com o menu. Nao criar HTML avulso, segunda tela, overlay nem trocar a porta. Dados ficticios poucos e rotulados persistem somente no banco Docker local com volume isolado, nunca no Git ou no real. Conferir conexao efetiva; porta 8080 nao prova isolamento.
3. Leitura proporcional: abrir so o documento e o DNA da tela; nao criar banco, API nem regra final para poder mostrar. Sem banco local seguro, apresentar estrutura/estado vazio e registrar a dependencia; nao embutir base ficticia em codigo, JSON ou localStorage.
4. Revisao rapida: construir o delta, mostrar a tela renderizada na mesma aba, ajustar; documentar em paralelo no documento dono. Aceite so pelo ok do responsavel (`fila-de-pedidos`); silencio ou outro assunto nao aprovam.
5. Depois do aceite visual: construcao funcional LOCAL do escopo combinado (regra, banco local, ensaio na mesma fonte). Estados: `EM_CONSTRUCAO_LOCAL` -> `EM_ENSAIO_LOCAL` -> `PROTOTIPO_APROVADO_TESTADO`. Ainda nao e o real.
6. Antes de fechar o prototipo: conferir a tela inteira (estados, permissoes, campos) e deixar visiveis as pendencias por tela e aba (lacuna do real vira pendencia com criterio de aceite, nao NAO_SE_APLICA).
7. PROTOTIPO NUNCA PUBLICA: nao editar arquivo que o real usa, nao commitar nem dar push em branch ou servico que dispare deploy sem a ordem "construir no real" (`prototipo-real`). Guardar somente as fontes sem registros de exemplo como o projeto declara (exemplo Mixupa: `docs/prototipo/<modulo>/fontes/`, titulo com `[skip render]`). Marcador anti-deploy nao libera dados no Git.
8. Preservar a tela anterior aprovada enquanto a candidata aguarda aceite; correcao reabre so o aceite afetado. Mudou o aprovado: reabrir a decisao.
9. Dados do prototipo ao real: nunca. Edicoes nao salvas do usuario: preservar, nao recarregar a aba.

## Perguntas ao responsavel

Nenhuma. (Aceite e a pergunta "Pedido N: voce pediu X. Esta boa a tela?" seguem `fila-de-pedidos`.)

## Onde documentar

- Regras, estados e contratos previstos: documento dono da tela, marcados PROTOTIPO/PENDENTE (`documentacao`).
- Rota, view, JS e CSS ativos e a revisao aprovada x candidata: mesmo documento dono.
- "Falta publicar" por tela e aba: mapa de construcao que o projeto declara (exemplo Mixupa: `docs/architecture/processos/prototipo.mapa_construcao.md`).

## O fiscal confere

- A tela mostrada vem da fonte ativa unica (hash/revisao servida = fonte salva) [leitura]
- Nenhum registro ficticio no Git/build/caminho do real; classificacao de `banco-de-dados` respeitada [leitura]
- Nada de prototipo em commit que publica [maquina*]
- Pendencias do prototipo atualizadas por tela e aba [leitura]
- Salvar, recarregar, reiniciar/recriar o container com o mesmo volume e reabrir mantem a fonte e os exemplos confirmados; sem reset automatico [leitura]

[maquina*] = verificador que o projeto declara; sem ele, leitura.

## Sem recurso

- Sem hook: rodar o verificador do projeto na mao antes do commit e conferir o titulo (`[skip render]` ou equivalente).
- Sem subagente: o mesmo executor separa as etapas (construir, depois conferir).
- Sem menu de opcoes: perguntas numeradas (1, 2, 3 e "Outra: descreva"). Sem acesso visual: declarar o limite e manter a pendencia.
