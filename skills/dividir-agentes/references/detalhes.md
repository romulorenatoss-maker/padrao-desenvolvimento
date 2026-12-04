# Bilhete de trabalho

Detalhe da skill `dividir-agentes`. Um bilhete por agente; pedido de um arquivo e uma camada so nao tem bilhete; com duas ou mais camadas ha bilhete mesmo em modo reduzido.

## Modelo

```
Papel: <arquiteto | construtor | fiscal | leitor>
Escreve: <lista exata de arquivos; vazio para quem nao escreve>
Consulta: <skill, documento do projeto, arquivo de referencia>
Contrato: <ponto de entrada> | recebe: <campos> | devolve: <campos> | recusa: <casos> | fornece: <parte> | consome: <parte>
Devolve: <comando rodado ou rota e clique> = <resultado>; o que nao fez.
```

Ordem que acompanha o bilhete (uma linha): construir so o que esta em Escreve; nao alterar a fonte consultada; campo que faltar volta como pergunta ao coordenador.

## Exemplo preenchido

Pedido 12: "lista de devolucoes com filtro por cliente". Tres partes; os caminhos sao do projeto.

```
P1 | modelo forte
Papel: construtor
Escreve: modulo/vendas/servico/Devolucoes.php; modulo/vendas/repositorio/DevolucoesRepositorio.php
Consulta: `molde-de-modulo`; `banco-de-dados`; documento dono de Vendas, secao Devolucoes
Contrato: acao listar_devolucoes | recebe: cliente_id, pagina | devolve: itens[], total | recusa: sem permissao, cliente inexistente | fornece: P1 | consome: P2
Devolve: teste do servico = 6 passaram, 0 falharam; nao fez: exportar.

P2 | modelo forte | depende de: P1 testada
Papel: construtor
Escreve: modulo/vendas/telas/devolucoes.php; modulo/vendas/js/devolucoes.js
Consulta: `tipos-de-tela` (molde Lista); tela de referencia declarada pelo projeto
Contrato: o de P1, lado que consome
Devolve: abrir Vendas > Devolucoes, filtrar por cliente = lista com 3 linhas depois de recarregar.

P3 | modelo forte | ultima parte | depende de: P1 e P2
Papel: construtor
Escreve: modulo/vendas/menu.php; modulo/vendas/rotas.php; modulo/vendas/manifesto_permissoes.php
Consulta: `molde-de-modulo`; `seguranca`
Contrato: rota e permissao da acao listar_devolucoes
Devolve: usuario sem a permissao = recusa; com a permissao = tela abre.

Integrador | coordenador | depois de P3
Teste do encaixe: filtrar por cliente na tela chama listar_devolucoes, le do banco e a lista continua depois de recarregar.

Fiscal | modelo barato | depois da integracao
Papel: fiscal
Escreve:
Consulta: `fiscal`; ficha do pedido 12
Contrato: nenhum
Devolve: lista do fiscal item a item = passou/falhou; nao escreve.
```

## Bloco na ficha para duas IAs

O coordenador (quem recebeu o pedido) grava na ficha, antes de distribuir:

```
Resultado: <o que o responsavel vera na tela, uma frase>
Partes:
  P1 | quem: <nome da IA ou subagente> | depende de: <nenhuma | Pn> | <bilhete de 5 campos>
  P2 | ...
Teste do encaixe: <comando ou passo que prova as partes juntas>
```

- A outra IA acha a sua parte sozinha: ao iniciar o turno le a fila e pega a ficha com o seu nome. O responsavel nao leva recado.
- So pega parte com o seu nome; nunca edita a parte alheia.
- Precisa de mudanca no Contrato: registra na ficha "preciso que Pn devolva <campo>" e segue no que nao depende disso.
- So o coordenador escreve o bloco, integra e fala com o responsavel; ele rele a ficha a cada inicio de turno.
- Gravar na ficha relendo-a imediatamente antes e trocando so o proprio trecho. Registro por arquivo e arquivo ocupado: `duas-ias`.

## Plano curto e contexto do executor

- Uma tarefa coerente por sessao do executor; ajustes do mesmo pedido continuam nela.
- Antes de construir, o arquiteto define: objetivo e aceite, donos e identificacoes afetadas, caminhos e consumidores, riscos e checagens. Fica na ficha do pedido, nunca em arquivo de plano.
- Reusar o plano enquanto a revisao e o alcance forem validos; nao refazer o levantamento a cada ajuste.
- O executor recebe o bilhete, os identificadores, os links e a revisao aprovada; nao recebe a conversa inteira nem copia dos manuais.
- Faltou detalhe: abrir o documento dono pela identificacao. O identificador sozinho nao e conteudo, e a memoria nao e fonte.
- Trocar de modelo nao garante economia nem autoriza quebrar protecao do projeto (`economia-de-tokens`).

## Papeis de delegacao (detalhe)

- arquiteto: entende o pedido, analisa fontes e consumidores, planeja, responde ao responsavel e passa o pedido fechado ao construtor; nao escreve codigo.
- construtor: escreve o codigo em segundo plano, um escritor por arquivo, gravando cada parte assim que funciona para o responsavel acompanhar na tela; ajuste pedido pelo responsavel chega pelo arquiteto.
- fiscal independente: depois do construtor, confere o resultado contra o pedido e a revisao aprovada, aponta o que esta errado; nao escreve.
- leitor: le, busca e mede; devolve achado com arquivo e trecho; nao escreve.
- coordenador: define papel e arquivos de cada agente, confere antes do commit e e quem faz commit e publicacao (`salvar-no-git`).

O projeto declara os papeis liberados no AGENTS (linha de delegacao). Projeto que ainda nao declara adota a linha pela regra de alteracao do proprio AGENTS (`iniciar-projeto`).

## Passo a passo do integrador

1. Toda parte devolvida com prova, e nenhum arquivo do pedido alterado depois dela. Alterado depois: a prova venceu, a parte testa de novo (`duas-ias`).
2. Cada campo de recebe e devolve existe nos dois lados, com o mesmo nome; cada recusa foi testada.
3. Reler o diff de todos os arquivos do pedido, inteiro.
4. Rodar de novo os testes das partes e o teste do encaixe; registrar comando e resultado no registro de arquivos (`duas-ias`).
5. Abrir a tela e executar o fluxo ate o resultado aparecer depois de recarregar.
6. Chamar o `fiscal` em modelo barato; o que falhar volta ao construtor da parte, pelo coordenador.
7. Uma entrega: um aviso e um aceite pela `fila-de-pedidos`, dizendo se ha trabalho de outra IA na tela.
8. Com o aceite: o Contrato que ficou vai ao documento dono; os bilhetes e o bloco saem junto com a ficha. Nenhum arquivo por parte.
