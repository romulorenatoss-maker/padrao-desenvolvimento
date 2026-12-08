---
name: banco-de-dados
description: "Use quando for criar ou mudar tabela, coluna, indice, migration, RPC, policy ou apagar/mover dado: reutilizar o que existe, escrever migration com rollback e aplicar primeiro no banco local."
---

# Banco de dados

## Quando usar
- "Cria a tabela", "novo campo no banco", "precisa guardar isso".
- "Roda a migration", "aplica no banco".
- "Apaga esses dados", "limpa essa tabela", "tira esse modulo".
- "Isso ja existe em outro lugar?".
- SQL, RPC, indice, policy ou permissao nova, mesmo em pedido so de tela.

## Consulte antes
- [references/DADOS.md](../../references/DADOS.md): ler as secoes do efeito (acesso, migration, propriedade/retirada, armazenamento e calculo); reusar os contratos existentes.
- [Isolamento de dados simulados](../../references/DADOS.md#isolamento-de-dados-simulados): obrigatorio para previa, gerador/seed, Git e deploy.
- Padrao tecnico, "Padrao de banco": nomes/pastas de migration/rollback, cabecalho/conferencia, objetos, aplicador/check e banco de ensaio.
- Documento de dados do modulo dono.
- [references/detalhes.md](references/detalhes.md): passos 2, 7, 8, 9 e 10 completos.
- Sem "Padrao de banco": preencher pelo existente antes da primeira migration. Sem banco: NAO_SE_APLICA.

## Passos
1. Achar antes de criar: localizar no schema, contratos e documentacao fonte, significado, identidade, cardinalidade, dono, consumidores e ciclo de vida. Sem acesso ao banco ativo, separar "esta no repositorio" de "confirmado no banco". Campo ou dado novo: conferir o Mapa do mobile (`offline-app`).
2. Registrar no documento do dono uma palavra por dado: REUTILIZAR, ESTENDER, VINCULAR, SEPARAR, PRESERVAR_SNAPSHOT ou CRIAR_COM_JUSTIFICATIVA. Cada informacao tem um dono canonico de escrita. Proibido: tabela universal tipo/id/valor, JSON sem contrato, uma tabela por tela, duas fontes de escrita do mesmo dado.
3. Acesso so pela persistencia do modulo dono: SQL, RPC e cliente do banco ficam no repositorio do modulo; tela, acao, servico, job e frontend nunca tocam o banco. Outro modulo usa o contrato publico do dono. Um metodo por pergunta de negocio, com filtro de empresa e permissao dentro dele. Campo que grava: o plano cita a camada de acao (acao -> servico), com permissao e entrada validadas no servidor (`molde-de-modulo`, `seguranca`).
4. Trava proporcional: checar so os arquivos novos ou alterados do lote; legado nao tocado nao bloqueia. Arquivo antigo que voce tocou: mover o acesso tocado preservando filtros, ordem, transacao e erro.
5. Migration so quando a mudanca persistente exige; reusar schema existente nao cria migration artificial. Numero sequencial unico (repetido ou reservado por outro executor: parar); cabecalho de identificacao do projeto; ao menos uma linha de conferencia verdadeiro/falso que prova o efeito; sem transacao propria se o aplicador ja abre. Migration publicada nao e reescrita: correcao e migration nova.
6. Rollback obrigatorio, mesmo nome, na pasta de rollback. Se apaga estrutura que pode ter dado, guarda que recusa antes de apagar. Sem volta possivel: declarar `IRREVERSIVEL` com motivo, copia exigida antes e caminho de recuperacao.
7. Tabela nova: coluna de empresa obrigatoria; RLS e policy na propria migration (`seguranca`); chave estrangeira/unico/check onde a relacao e de identidade; operacao repetivel leva `idempotency_key` com unique; concorrencia leva lock. Modulo real nasce com todos os campos aprovados.
8. Filtro, ordenacao ou busca nova cita o indice que usa; sem indice, criar na mesma migration ou justificar. Lista pagina no servidor e nao usa `SELECT *` (`leveza`). Valor oficial (total, saldo, estoque) e calculado no servidor/banco, que revalida o que vem do navegador. Permissao nova: semente propria; cadastrar o codigo nao concede acesso.
9. Aplicar: rodar o check de formato; aplicar no BANCO LOCAL pelo aplicador do projeto; conferir as linhas verdadeiras; ensaiar o rollback no local; so entao mostrar. Divergencia do modelo previsto volta ao dono antes de aplicar. Banco oficial: so com a ordem de construir no real e antes do push que publica (`prototipo-real`), sempre pelo aplicador, nunca SQL manual. Conferencia falsa: parar e reverter. Prototipo: schema so depois do aceite visual e so no ambiente de ensaio (`prototipo`). Exemplos/geradores seguem o isolamento local; seed tecnico separado de demonstracao.
10. Apagar ou mudar dado existente: perguntar antes (abaixo). Dizer qual das cinco coisas e: remover vinculo, excluir registro, expurgar conteudo, remover estrutura ou retirar modulo; uma ordem nao autoriza as outras. Antes, listar referencias e o que fica, sai e se desvincula. Proibido como atalho: TRUNCATE, CASCADE, apagar tudo pelo prefixo, desligar constraint ou gatilho. Dado compartilhado fica enquanto houver referencia. Ensaiar no local antes do oficial.
11. Documentar no lote (`documentacao`) e na ficha (`fila-de-pedidos`).

## Perguntas ao responsavel
- "Isto apaga ou muda dado que ja existe em [tabela] ([quantos/quais]). Faco?" Opcoes: Nao apagar, so desativar (Recomendado) / Apagar de vez / Outra: descreva.
- "[Dado] ja existe em [dono]. Uso o mesmo ou e outra coisa?" Opcoes: Usar o mesmo (Recomendado) / E outro papel: crio separado / Outra: descreva. So perguntar quando o passo 1 nao resolve.

## Onde documentar
| O que | Destino |
|---|---|
| Tabela, coluna, indice, funcao, policy, RLS/grants | Documento de dados do modulo dono: nome real, objetos lidos/escritos, migration fonte, rollback |
| RPC | Documento de dados do modulo dono, em `dados/rpcs` |
| Decisao do passo 2 | Mesmo documento, junto do dado |
| Estado de aplicacao (local / oficial) | Mesmo documento, so com a saida do aplicador copiada |
| Nome ou formato que o projeto ainda nao tinha | Padrao tecnico do projeto, "Padrao de banco" |
| Rotina SQL nova (SQL_ID) | Mapa do projeto (`mapa-de-linhas`) |

## O fiscal confere
Lista completa: `fiscal`.
- [maquina] Formato da migration (numero unico, cabecalho, conferencia, sem transacao propria) e rollback presente.
- [maquina] Pendentes = 0 no banco oficial antes do push que publica.
- [maquina] Acesso ao banco fora da persistencia nos arquivos do lote.
- [leitura] Rollback desfaz tudo que a migration cria e foi ensaiado no local.
- [leitura] "Aplicado" escrito so com a saida do aplicador.
- [leitura] SQL novo sem escopo de empresa; tabela nova sem RLS/policy.
- [leitura] Dado duplicado sem decisao registrada; apagou ou mudou dado sem a pergunta respondida.
- [leitura] Isolamento/guardas; exemplos fora do Git/build/producao.
(Itens [maquina] dependem de verificador declarado pelo projeto; sem ele, viram [leitura].)

## Sem recurso
- Sem aplicador ou sem acesso ao banco: nao aplicar por SQL manual; registrar NAO_EXECUTADO, nunca PASSOU, e dizer o que falta.
- Sem check de formato: conferir os passos 5 e 6 item a item, lendo o arquivo.
- Sem menu: numerar. Sem subagente: reler o fiscal. Sem hook: rodar a mao os comandos do padrao tecnico antes do commit e do push.
