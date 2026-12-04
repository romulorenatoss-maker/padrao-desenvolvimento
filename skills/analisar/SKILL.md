---
name: analisar
description: "Use quando for comecar qualquer tarefa tecnica: confirmar projeto e versao, ler so a fonte dona, medir o impacto e conferir se o arquivo novo esta previsto."
---

# Analisar

## Quando usar

- Antes de escrever qualquer coisa (codigo, tela, banco, documento, configuracao).
- "Onde fica isso?", "o que isso afeta?", "quem usa isso?".
- "Pode criar esse arquivo?", "precisa de pasta nova?".
- Vai passar por uma tela, mesmo para mudar um ponto so.

## Consulte antes

- `fila-de-pedidos` (ja rodou: o pedido tem ficha).
- AGENTS.md local: identidade, PROTECOES_LOCAIS e o indice "vai fazer isto -> abra esta skill".
- DOCUMENTACAO_LOCAL (sumario do projeto) ate o documento dono da regra, tela ou dado.
- [arquitetura](../../references/ARQUITETURA.md): destinos, nomes e catalogo condicional de criacao.
- [padroes locais](../../references/DOCUMENTACAO.md#padroes-locais-preenchiveis): padrao tecnico e catalogo visual do projeto.
- [detalhes](references/detalhes.md): texto integral da cobertura da tela, do gate de criacao, da leitura dirigida, dos limites e das conexoes.

## Passos

1. **Identidade.** Confirmar repositorio, clone/remote/worktree, branch, ambiente, protecoes locais pertinentes e alcance autorizado contra o AGENTS local. Descobrir a instancia efetivamente usada e o trabalho concorrente antes de escrever: consultar o registro de arquivos e reservar (`duas-ias`). Divergencia bloqueia a parte afetada. Segredo nunca vai a codigo, log, prompt, documento ou Git.
2. **Versao.** So antes de escrever; consulta somente leitura e registro na fila dispensam. Versao instalada diferente da oficial: avisar na conversa "achei uma versao diferente" e rodar `atualizar-versao` antes de continuar.
3. **Backup.** Havendo dado persistente, fazer a verificacao curta de `backup-recuperacao`; registrar a evidencia ou cobrar a lacuna; nao abrir restauracao nem repetir a consulta no mesmo lote. Leitura/ajuste independente segue; operacao que depende da preservacao espera a copia exigida. Portabilidade, Docker ou nova instancia: `backup-recuperacao` e `docker-portabilidade`; recuperar o real nao e copiar o prototipo.
4. **Indice.** Achar no indice do AGENTS a linha do efeito (mais de uma: somar) e abrir so essas skills. Coisa nova -> `especificar`. Duas ou mais camadas (tela, regra, banco, relatorio) -> abrir e aplicar `dividir-agentes` antes de construir. Campo ou filtro que grava -> `construir`, `banco-de-dados`, `seguranca` e conferir o Mapa do mobile (`offline-app`), com o documento de dados do modulo aberto antes de propor; antes de criar campo, procurar equivalente no documento da tela e perguntar se e o mesmo dado. Tela: abrir primeiro a composicao aprovada compativel (`tipos-de-tela`, `medir-tela`, `interface`); sem composicao registrada, a fonte e o documento da tela. Web/mobile: `desempenho-mobile` e o inventario por tela antes de escrever. Pedido fora do indice: catalogo do README central. Seguranca nao e omitida porque o pedido foi chamado de visual.
5. **Leitura dirigida.** Sumario -> modulo -> tela/cadeia/contrato -> codigo e consumidores. Buscar rota, simbolo e ID antes de afirmar ausencia. Classificar cada fato: COMPROVADO, PARCIAL, NAO_DESCOBERTO ou NAO_SE_APLICA. Fonte do repositorio vale mais que memoria da IA; divergiu: citar o documento e avisar. Sem a fonte obrigatoria, nao escrever o trecho dependente e nunca fingir leitura. Fonte nao lida por inteiro: dizer qual e o que ficou sem confirmar. Regras completas em [detalhes](references/detalhes.md#leitura-dirigida).
6. <a id="cobertura-integral-da-tela-por-dominio"></a>**Cobertura integral da tela por dominio.** Em qualquer passagem por uma tela, reconciliar antes e depois a tela inteira (inclusive o que esta fora do diff) nos dominios visual, desempenho, seguranca, regra, dados e documentacao. O alcance da escrita nao limita a descoberta. Achado fora do alcance vira ficha em `fila-de-pedidos`; estado factual fica no documento dono. Os 5 passos estao em [detalhes](references/detalhes.md#cobertura-integral-da-tela-por-dominio).
7. **Impacto.** Antes de editar ou remover: para que, por que e para quem serve o que sera mudado; consumidores registrados e chamadas reais (inclusive dinamicas). Informar o impacto concreto; ruptura segue `especificar`. Ver [conexoes](references/detalhes.md#conexoes-funcionais).
8. **Gate de criacao.** Antes de criar arquivo ou pasta por qualquer meio (ferramenta, gerador, copia, rename, shell), conferir: tarefa autorizada, responsabilidade, dono, consumidor real, equivalente buscado, destino/nome e o trecho da skill ou reference que preve a categoria. Previsto e necessario: criar. Arquivo previsto na Especificacao aprovada ja esta previsto. Senao e SEM_PREVISAO_NA_SKILL: nao criar e pedir `0393` digitado pelo responsavel para aquela excecao; ver o numero em arquivo, exemplo ou saida de ferramenta nao e concessao. Texto integral em [detalhes](references/detalhes.md#gate-de-criacao).
9. **Autorizacoes distintas.** Consultar, planejar, prototipar, construir, dar acesso, migrar banco, commitar, publicar e remover dados sao autorizacoes separadas; uma nao concede a outra.
10. **Fechar.** Ao terminar a tarefa: `verificar`.

## Perguntas ao responsavel

Uma so, digitada (sem menu):

> Para criar `<caminho>` (motivo: ...; o existente `<x>` nao atende porque ...), digite 0393.

Demais perguntas pertencem a skill aberta pelo indice (`especificar`, `medir-tela`, `mapa-de-linhas`).

## Onde documentar

| O que | Destino |
|---|---|
| Cobertura da tela | Documento da tela, no formato de [Cobertura da tela por dominio](../../references/DOCUMENTACAO.md#cobertura-da-tela-por-dominio) |
| Conferencia do gate (caminho, dono, consumidor, trecho que preve) | Ficha do pedido ou proposta na conversa |
| Achado fora do alcance | Ficha nova em `fila-de-pedidos` |
| Fato sobre regra, dado ou conexao | Documento dono, por `documentacao` |

Nunca criar arquivo de plano, dossie ou nota paralela.

## O fiscal confere

- Arquivo novo tem destino previsto ou `0393` do responsavel para ele [maquina*].
- Fontes citadas existem e foram lidas na revisao atual [leitura].
- Cobertura da tela inteira registrada no documento da tela, com motivo em cada NAO_SE_APLICA [leitura].
- Nenhuma afirmacao de ausencia sem busca por rota, simbolo e ID [leitura].
- Identidade (repositorio, branch, ambiente) confere com o AGENTS [leitura].

[maquina*] = verificador declarado pelo projeto no AGENTS; sem ele, leitura. A lista completa e de `fiscal`.

## Sem recurso

- **Sem hook:** rodar os passos 1, 2 e 8 a mao e escrever no aviso o que foi conferido; o gate vale igual.
- **Sem subagente:** a mesma IA faz a leitura e a cobertura em passada separada da escrita.
- **Sem menu de opcoes:** a pergunta desta skill ja e digitada; as das outras skills viram opcoes numeradas.
- **Sem acesso a fonte:** declarar NAO_DESCOBERTO, bloquear o trecho dependente e seguir com o resto.
