---
name: molde-de-modulo
description: "Use quando for criar modulo, arquivo, acao, servico, repositorio, teste ou codigo em outra linguagem: seguir a arvore, os nomes e a cadeia com as travas do molde do projeto."
---

# Molde de modulo

Um modulo tem uma forma so no projeto. Arquivo novo copia a forma do arquivo de referencia do mesmo tipo e muda so o conteudo.

## Quando usar
- "Cria o modulo X", "onde ponho esse arquivo?", "qual o nome?".
- "Faz em Flutter / em JS offline."
- Qualquer arquivo novo: acao, servico, repositorio, tela, script, estilo, migration, teste.

## Consulte antes
- Campo `PADRAO_TECNICO` do AGENTS do projeto (feito pelo [modelo tecnico](../../templates/PADRAO_TECNICO.md)): Stack por escopo, Estrutura e nomes, Molde de modulo, Referencias por linguagem.
- [Padroes locais](../../references/DOCUMENTACAO.md#padroes-locais-preenchiveis): onde o projeto guarda essas escolhas.
- [ARQUITETURA](../../references/ARQUITETURA.md): limites entre modulos e destino quando o projeto ainda nao tem convencao.
- `references/detalhes.md`: Parte A (PHP: arvore, cabecalho, tabela por tipo de arquivo, cadeias, teste e documentacao por mudanca, 6 perguntas-modelo) e Parte B (script de tela, offline, Dart/Flutter, casca Android, React).
- O arquivo de referencia real do mesmo tipo no projeto, aberto na revisao atual.

## Passos
1. Linguagem: usar so as liberadas em "Stack por escopo". Trocar ou incluir linguagem, biblioteca ou raiz modular: parar a parte dependente, levantar o impacto e pedir decisao expressa do responsavel, registrada no mesmo dono. Dependencia encontrada no projeto nao e tecnologia aprovada. Excecao tecnica nomeia escopo, arquivos, o que difere, motivo, origem e limite; o restante herda o contrato; diferenca sem origem e divergencia a investigar.
2. Arvore: usar a arvore obrigatoria do projeto; examinar os arquivos previstos antes de rodar qualquer gerador. Pasta so existe com arquivo real. Nomes sem espaco nem acento, slug minusculo com hifen. Proibido: sufixo `v2`/`novo`/`old`/`backup`/numerado, copia de arquivo por tela, pasta `utils`/`common`/`shared` como deposito, plural novo de pasta.
3. Nomes: o padrao de cada tipo declarado pelo projeto. Exemplo: `<assunto>_<verbo>` para acao, `<Assunto>Service`, `<Assunto>Repository`, tela em snake, script e estilo em kebab. O nome diz o que o arquivo faz.
4. Copiar a forma: abrir a linha do tipo na tabela do projeto (Tipo | Pode conter | Nao pode conter | Referencia real), abrir a referencia real e mudar so o conteudo. Sem referencia real: usar o exemplo de `references/detalhes.md`, construir a primeira capacidade e so apontar como referencia depois de conferida.
5. Cadeia de gravacao, cada elo com sua trava: tela (botao so com permissao; token anti-CSRF) -> script de tela (envia; so esconde, nunca autoriza) -> entrada (sessao, limite de escrita, despacho) -> acao (metodo, CSRF, sessao, erro de dominio 422, erro inesperado 500 com log sem dado sensivel) -> servico (autoriza no servidor, valida e normaliza, rele o dono/empresa do registro, transacao, auditoria) -> repositorio (SQL parametrizado, sempre com o escopo de empresa) -> banco (escopo obrigatorio, RLS/policy).
   Cadeia de consulta: sessao -> autorizacao de aba -> filtro por escopo -> projecao so dos campos autorizados -> escape na saida.
   Criar so os elos que a capacidade usa; nenhum elo que so repassa a chamada. Funcao local de UI nao exige backend; efeito oficial nao fica apenas no navegador.
6. Outro modulo: dado de outro modulo so pelo contrato do dono, nunca lendo a tabela dele.
7. Modulo novo: so com responsabilidade aprovada e que nao pertence a modulo existente. Modulo e capacidade coesa de negocio, nao cada tabela, pagina ou botao; declarar dono da regra/dado, entradas publicas e consumidores. Criar so os arquivos da primeira capacidade: pasta, modulo, migration, componente e documento nao nascem para uso futuro. Nao copiar um modulo para criar outro.
8. Registro do modulo: menu, rotas e manifesto de permissoes atualizados no mesmo lote do arquivo novo.
9. Outra linguagem (app/offline): mesmo padrao de pastas e nomes, pelo exemplo da linguagem na Parte B de `references/detalhes.md`. A regra oficial e a do servidor; copia de regra em outra linguagem so com linha no Mapa do mobile (`offline-app`).
10. Fora do molde: o que ja existe fora do molde arruma-se quando a tela for tocada, sem lote de reescrita.
11. Depois: `banco-de-dados` (tabela, migration, rollback), `seguranca` (permissao e entrada), `mapa-de-linhas` (identificacao de toda linha) e o teste minimo por tipo de mudanca (tabela na Parte A; fechamento em `verificar`).

Saida: arquivos no lugar e com o nome do molde, cada elo com a trava, registro do modulo e documento dono atualizados.

## Perguntas ao responsavel
Uma por vez, so quando o molde do projeto nao decide:

> "Os modulos divergem em [ponto] e o molde do projeto nao decide. Qual vale para o novo?"
> 1. [forma do modulo de referencia] (Recomendado): o novo nasce igual a ele.
> 2. [outra forma existente]: o novo segue essa e ela vira a regra.
> 3. Outra: descreva.

Cada resposta e gravada no padrao tecnico do projeto e nao se pergunta de novo. As 6 perguntas-modelo (com opcoes) estao na Parte A de `references/detalhes.md`. Criar arquivo fora da arvore: pedir `0393` pelo gate de `analisar`.

## Onde documentar
- Arvore, nomes, resposta de divergencia, excecao tecnica e referencia real por tipo: padrao tecnico do projeto (Molde de modulo e Referencias por linguagem).
- Acao, servico, repositorio: documento da cadeia. Tabela, coluna, policy, funcao: documento de dados.
- Tela, script, estilo: documento da tela. Contrato entre modulos: contratos (fornecido e consumido).
- Permissao: seguranca e manifesto de permissoes.
- Proibidos: `PLANO.md`, `IMPACTO.md`, `SETUP.md`, `FINAL.md`, `V2.md`. Formato de cada destino: `documentacao`.

## O fiscal confere
`[maquina*]` = verificador declarado pelo projeto no padrao tecnico; sem ele, vale como leitura.
- Cabecalho e identificacao em todo arquivo novo [maquina*].
- SQL so no repositorio, nas linhas novas [maquina*].
- Migration com cabecalho [maquina*].
- Nome e pasta pelo molde; nenhum item proibido do passo 2 [leitura].
- Cada elo da cadeia com sua trava, provado com um caso permitido e um caso negado [leitura].
- Menu, rotas e manifesto atualizados no mesmo lote [leitura].
- Copia de regra em outra linguagem tem linha no Mapa do mobile e arquivo de exemplos [leitura].
- Lista completa e ordem: `fiscal`. [leitura]

## Sem recurso
- Sem hook ou verificador: abrir cada arquivo novo ao lado da referencia real e conferir cabecalho, nome, pasta e travas linha a linha; buscar SQL fora do repositorio com a busca de texto do cliente.
- Sem subagente: a mesma IA faz a conferencia em passada separada, depois de escrever, e avisa "sem fiscal separado".
- Sem menu de opcoes: escrever a pergunta com as opcoes numeradas (1, 2, 3 e "Outra: descreva") e esperar o numero.
