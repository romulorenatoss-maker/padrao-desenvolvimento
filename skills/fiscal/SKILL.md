---
name: fiscal
description: "Use quando o trabalho estiver testado, antes de avisar ou commitar e antes/depois do deploy: o fiscal confere a lista padrao, dados simulados no Git/artefato/producao e devolve um laudo curto."
---

# Fiscal

## Quando usar
- Depois de `verificar`, antes do aviso final/commit e nos marcos de PR, integracao ou publicacao do alcance (`salvar-no-git`).
- "Confere", "passa o fiscal", "ta tudo certo pra commitar?".
- Toda criacao, alteracao, correcao, remocao ou reorganizacao, inclusive pequena.

## Consulte antes
- `references/lista.md`: a lista unica (8 blocos, tabelas do fiscal, formato do laudo).
- Padrao tecnico do projeto, secao "Verificacao e fiscal": comandos e codigos de recusa locais (o projeto declara; Mixupa: `docs/architecture/componentes/sistema.padrao_tecnico.md`).
- A secao "O fiscal confere" de cada skill usada no pedido.
- A ficha do pedido (`fila-de-pedidos`) e o diff completo, com os arquivos novos nao rastreados.

## Passos
1. Gatilho: trabalho testado por `verificar`. O coordenador chama OUTRO agente, em modelo barato (`dividir-agentes`), e entrega pedido, diff e lista. O fiscal NAO escreve codigo nem documento. Sem subagente: passada separada, declarada "sem fiscal separado".
2. Rodar primeiro o que e [maquina]: os verificadores que o projeto declara. Anotar o comando e o codigo de recusa. Nunca contornar: sem pular guardas, sem refazer manifesto ou registro para acomodar arquivo alheio, sem afrouxar teste.
3. Depois o que e [leitura], item por item dos 8 blocos de `references/lista.md`:
   1. Escopo e autoria.
   2. Duas IAs (`duas-ias`).
   3. Codigo: molde (`molde-de-modulo`), nomes, identificacao por `mapa-de-linhas`, remocao sem resto, permissao (`seguranca`), sintaxe, `leveza`.
   4. Banco (`banco-de-dados`).
   5. Teste.
   6. Documentacao: toda escrita rastreavel, sumario/donos/diff/commit/PR (`documentacao`).
   7. Visual: pecas pelo catalogo (`tipos-de-tela`), tela inteira medida (`medir-tela`), padrao novo gravado; reprovar copia visual que nao use a peca do tema.
   8. Pedido: perguntas/ordens, respostas, alcance/revisao, estados e proveniencia.
4. Reler por conta propria as determinacoes aplicaveis e somar "O fiscal confere" das skills usadas. Confrontar fontes, candidato, documentos finais e consumidores; o registro do construtor nao substitui consulta. Executar a [fiscalizacao de dados no Git e no deploy](references/lista.md#fiscalizacao-de-dados-no-git-e-no-deploy): indice e historico a enviar, arvore completa e artefato antes de promover, ambiente publicado antes de liberar uso. Achado ou prova obrigatoria ausente bloqueia o marco afetado.
5. Pedido que toca tela: abrir no ambiente local e clicar cada acao tocada (clicar, ver o efeito, recarregar, cancelar).
6. Cada item recebe PASSOU, FALHOU, NAO_EXECUTADO ou NAO_SE_APLICA, com evidencia. Declaracao (alguem escreveu "passou") nao e prova; sem evidencia nao e PASSOU. A lista do construtor nao limita a conferencia: derivar o alcance do pedido, do diff e das fontes.
7. FALHOU: volta ao construtor com o criterio violado, o local e a correcao ANTES do aviso ao responsavel; depois o fiscal confere de novo so o que a correcao invalidou.
8. Devolver laudo de ate 10 linhas (`references/lista.md`), com etapa e cobertura real. Aplicar a [varredura de rastreabilidade e decisoes](references/lista.md#varredura-de-rastreabilidade-e-decisoes); distinguir pronto para aceite, commit e marcos posteriores. Apos documentacao final, reconferir o delta e o candidato completo; mudanca posterior invalida a prova atingida. "Conforme" vale so na revisao/alcance conferidos.

## Perguntas ao responsavel
Nenhuma. O fiscal nao fala com o responsavel; devolve ao coordenador. Elemento aprovado que parece inutil, duplicado ou mal localizado vai no laudo como opcao (manter, mover, remover), nunca e alterado pelo fiscal.

## Onde documentar
- Laudo: no aviso final e no campo Evidencia da ficha (`fila-de-pedidos`).
- Achado fora do alcance do pedido: ficha nova na fila, com local e evidencia.
- Sem certificado, checklist ou memoria paralela.

## O fiscal confere
- Laudo presente com os 8 blocos [leitura].
- Nenhum item de maquina ignorado ou contornado [leitura].
- O fiscal nao escreveu codigo [leitura].
- Git, artefato e pos-deploy conferidos nas etapas aplicaveis, com SHA/digest e evidencias; futuro nao marcado PASSOU [leitura].

## Sem recurso
- Sem subagente: a mesma IA roda a lista em passada separada, depois de terminar, e escreve "sem fiscal separado" no aviso final; nunca alega revisao independente.
- Sem verificadores no projeto: todos os itens viram leitura e isso e dito no laudo.
- Sem hook: rodar a mao os comandos do padrao tecnico do projeto e colar o codigo de saida no laudo.
- Sem navegador ou aparelho: item de tela fica NAO_EXECUTADO e a conclusao e limitada a isso.
