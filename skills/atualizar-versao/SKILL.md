---
name: atualizar-versao
description: "Use quando a versao instalada do padrao for diferente da oficial ou logo depois de atualizar: comparar o que mudou e perguntar se padroniza agora."
---

# Atualizar versao

## Quando usar
- Inicio de toda execucao tecnica: comparar a versao instalada com a oficial.
- "Achei uma versao diferente", "atualiza o padrao", primeira tarefa depois de atualizar o plugin.
- Vale para qualquer IA (Claude, Codex ou outra).

## Consulte antes
- AGENTS do projeto: campos `PADRAO_REPOSITORIO`, `PADRAO_REF`, `PADRAO_ENTRADA` e `PADRAO_VERSAO_CONFERIDA`.
- `README.md` (linha Versao) na ref oficial; fixar a mesma revisao em toda a execucao, sem misturar arquivos de versoes diferentes.
- `INSTALL.md`: comandos de instalacao, atualizacao e recarga por cliente e superficie.
- `docs/historico-distribuicao.md`: o que cada versao mudou.

## Passos
1. So no inicio da execucao. No meio de um lote, terminar o lote antes de atualizar; nunca trocar a politica silenciosamente no meio dele.
2. Comparar versao instalada x `Versao` do README na ref oficial remota (nao so no clone local). Toda alteracao distribuida muda o numero (ultimo = correcao de texto; meio = regra nova; `evoluir-padrao`). `PADRAO_VERSAO_CONFERIDA` menor que a oficial nao e pin: e AGENTS desatualizado. Pin explicito no AGENTS prevalece e exige migracao autorizada; ref `main` acompanha as atualizacoes entre execucoes.
3. Diferente: dizer "achei uma versao diferente do padrao (instalada X, oficial Y)". A propria IA atualiza, sem pedir autorizacao: marketplace e plugin em todos os escopos instalados (usuario e projeto), e confere com a listagem. Comando fora do PATH: procurar o cliente embutido da superficie (ex.: o `claude` do app desktop). Recarregar conforme `INSTALL.md` (ex.: `/reload-plugins`). Atualizar o plugin e etapa propria, sem pergunta; padronizar o projeto so depois da pergunta do passo 7.
4. Nenhuma tarefa comeca, nem analise que leve a escrita, com versao diferente da oficial. Atualizacao que so vale em sessao nova, ou comando ausente mesmo no cliente embutido: avisar e parar, sem trabalhar na versao velha.
5. Comparar ANTIGA x NOVA antes de qualquer pergunta, abrindo `docs/historico-distribuicao.md` e o diff das duas revisoes (sem a comparacao feita, nao perguntar): skills novas ou divididas, linhas novas do indice do AGENTS, campos novos do modelo de AGENTS, secoes novas dos modelos tecnico e visual, itens novos da lista do `fiscal`.
6. Cruzar com o projeto: para cada novidade, onde o projeto esta fora (AGENTS sem a linha ou campo, padrao tecnico ou visual sem a secao, fila fora do formato, modulos fora do molde). Nada do projeto e alterado ou apagado antes da resposta.
7. Perguntar uma vez, so depois dos passos 5 e 6, com a lista curta de itens reais, nunca marcador (ver abaixo).
8. SIM: aplicar por `iniciar-projeto` (AGENTS pelo modelo, com previa e senha se o arquivo for protegido; ate a senha vale o AGENTS gravado e a proposta e so leitura; nada e apagado ou substituido sem a previa mostrada) e `auditar-projeto` (varredura dos modulos).
9. SO O AGENTS ou NAO: cada item nao aplicado vira ficha por MODULO na fila (`fila-de-pedidos`) com "O que falta: padronizar <item> da versao Y"; ao passar por aquele local em outra tarefa, oferecer de novo.
10. Gravar `PADRAO_VERSAO_CONFERIDA` no AGENTS so com a versao e o commit efetivamente lidos pela IA na ref remota; AGENTS protegido sem a senha: registrar a pendencia na fila (atualizar o plugin nao exige senha). Ler arquivo nao comprova plugin ou hook ativo.

## Perguntas ao responsavel
"A versao nova (Y) determina: [X1; X2; ...]. O projeto esta fora em [N] pontos. Padronizo agora?"
1. Padronizar agora (Recomendado): mostro a previa e aplico.
2. So o AGENTS agora, o resto vira ficha por modulo.
3. Nao agora: tudo vira ficha por modulo na fila.
4. Outra: descreva.

## Onde documentar
- Versao e commit no AGENTS (`PADRAO_VERSAO_CONFERIDA`).
- Pendencias na fila (`fila-de-pedidos`).
- Nenhuma nota paralela.

- Na migracao para outra origem central, distinguir endereco futuro de origem ativa: antes da publicacao e validacao do destino, nao substituir a ref funcional nem afirmar que o novo repositorio esta instalado. Atualizar `PADRAO_REPOSITORIO`, `PADRAO_REF` e a versao somente apos comparar conteudo, integridade e disponibilidade da nova fonte; preservar rollback.

## O fiscal confere
- Versao do AGENTS igual a do plugin ativo [leitura].
- Cada novidade da versao nova tem aplicacao ou ficha [leitura].
- Nada do projeto alterado ou apagado antes da resposta do responsavel [leitura].
- Pacote integro no repositorio central: `python scripts/validate_standard.py` [maquina].

## Sem recurso
- Sem comando de plugin no cliente: ler README e skills direto da ref oficial, declarar "plugin nao ativo" e seguir a versao lida.
- Sem acesso a ref oficial: declarar NAO_DISPONIVEL e bloquear a escrita dependente; cache local so com origem e revisao verificadas, registrando que a atualidade remota nao foi confirmada.
- Sem menu de opcoes: apresentar as 4 opcoes numeradas e aceitar o numero.
- Sem subagente: o proprio executor confere a lista do fiscal e declara que nao houve fiscal separado.
