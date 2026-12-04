# Detalhes de banco-de-dados

Apontado por `banco-de-dados`.

## Redacao completa dos passos encurtados no SKILL.md

Exemplo: `database/schema/NNN_<modulo>_<assunto>.sql` + `database/rollback/NNN_<mesmo nome>.sql`.

2. Registrar no documento do dono uma palavra por dado: REUTILIZAR, ESTENDER (atributo da mesma entidade), VINCULAR (papel ou relacao), SEPARAR (regra, historico, permissao ou volume diferentes), PRESERVAR_SNAPSHOT (fato da epoca, com fonte e finalidade) ou CRIAR_COM_JUSTIFICATIVA (com as alternativas examinadas). Cada informacao tem um dono canonico de escrita; origem da captura ou consumidor nao vira dono. Identidade, papel, canal e login sao coisas distintas: telefone ou e-mail iguais nao autorizam unir pessoas. Nome de tela diferente nao justifica tabela nova. Proibido: tabela universal tipo/id/valor, JSON sem contrato, uma tabela por tela, duas fontes de escrita do mesmo dado.

7. Tabela nova: coluna de empresa obrigatoria; RLS e policy na propria migration (`seguranca`); chave estrangeira/unico/check onde a relacao e de identidade. Relacao polimorfica ou ID dentro de JSON exige garantia equivalente (tipo+id ou UUID solto nao prova existencia). Operacao repetivel leva `idempotency_key` com unique; concorrencia leva lock. Modulo real nasce com todos os campos aprovados, inclusive os que outro modulo preenche depois.

8. Filtro, ordenacao ou busca nova cita o indice que usa; sem indice, criar na mesma migration ou justificar no documento. Lista pagina no servidor e nao usa `SELECT *` (`leveza`). Valor oficial (total, saldo, estoque) e calculado no servidor/banco; preco, desconto, saldo e total vindos do navegador nao sao verdade: o servidor revalida. Permissao nova: semente propria; cadastrar o codigo nao concede acesso a ninguem.

Prototipo: antes do aceite visual nao se cria schema; depois do aceite, schema/SQL so no ambiente de ensaio, sem dado de ensaio ou credencial no oficial (`prototipo`).

10. Apagar ou mudar dado existente: perguntar antes (abaixo). Dizer qual das cinco coisas e: remover vinculo, excluir registro, expurgar conteudo, remover estrutura ou retirar modulo; uma ordem nao autoriza as outras. Antes, listar referencias (chaves, views, RPCs, gatilhos, jobs, anexos, integracoes) e o que fica, sai e se desvincula. Retirar modulo inclui desativar workers, tarefas pendentes e retries. Proibido como atalho: TRUNCATE, CASCADE, apagar tudo pelo prefixo, desligar constraint ou gatilho. Dado compartilhado fica enquanto houver referencia; retirar consumidor nao apaga dado compartilhado; a checagem de "ninguem usa" roda na mesma transacao que apaga. Diario de acesso ou contador de referencias nao autoriza apagar; anexo so sai com retencao satisfeita, e storage e SQL nao compoem transacao unica (operacao idempotente com retentativa). Ensaiar no local antes do oficial.

RPC segue a mesma regra: chamada so pela persistencia do dono, com escopo de empresa e permissao dentro da funcao.

Nao perguntar qual tabela usar se da para descobrir.

Aplicar, conferir e registrar sao uma unica operacao do aplicador.

Chat, endereco/GPS e troca de dono tem secao propria no mesmo arquivo.

Projeto sem "Padrao de banco": criar essa parte a partir do que ja existe; nunca inventar instrumento paralelo.
