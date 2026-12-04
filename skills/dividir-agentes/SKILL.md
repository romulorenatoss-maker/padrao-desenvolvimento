---
name: dividir-agentes
description: "Use quando um pedido puder ser dividido entre agentes ou for preciso escolher o modelo: escrever um bilhete por agente, um escritor por arquivo, integrar e entregar uma vez so."
---

# Dividir agentes

## Quando usar

- O pedido mexe em mais de um arquivo independente ou em mais de uma camada (tela, regra, banco, relatorio).
- "Usa agentes", "faz em paralelo", "divide isso", "manda outro conferir".
- "Qual modelo usa nisso?"
- Outra IA vai fazer uma parte do mesmo pedido.

Um arquivo e uma camada so: nao ha bilhete; seguir o fluxo normal. Duas ou mais camadas: aplicar esta skill ANTES de construir; os bilhetes aparecem no plano mesmo em modo reduzido.

## Consulte antes

- Ficha do pedido, na fila (`fila-de-pedidos`).
- `economia-de-tokens`: matriz de capacidade por situacao.
- `duas-ias`: registro por arquivo e arquivo ocupado.
- `references/detalhes.md`: modelo do bilhete, exemplo preenchido, plano curto e passo a passo do integrador.
- AGENTS do projeto: papeis liberados, teto de agentes (se declarar um menor) e arquivos de registro do modulo.

## Passos

1. **Autorizacao.** Delegar so com os papeis liberados no AGENTS do projeto; sem liberacao, modo reduzido (passo 11).
2. **Papeis.** O coordenador e quem recebeu o pedido: define papeis e arquivos, integra e e o unico que fala com o responsavel. O plano mostrado antes de construir traz a divisao por camada (tela, regra, banco, relatorio), o bilhete de cada agente (passo 5), o integrador com o teste de encaixe entre as camadas (qual acao atravessa tela, regra e banco e o que aparece depois de recarregar; passo 9) e a entrega unica (passo 10).
   - arquiteto: entende, planeja e responde ao responsavel; nao escreve codigo.
   - construtor: escreve; um escritor por arquivo.
   - fiscal independente: confere o resultado contra o pedido; e outro agente, nunca quem escreveu; nao escreve.
   - leitor: le, busca e mede; nao escreve.
3. **Quantos.** O maximo de agentes que couber, um por arquivo; nunca dois no mesmo arquivo. Teto menor so se o AGENTS do projeto declarar.
4. **Modelo.** Barato para ler, buscar, medir e conferir, inclusive o `fiscal` final. Forte para regra de negocio, dinheiro, estoque, permissao, integracao e redacao de pergunta ao responsavel. Fiscal de calculo de dinheiro confere caso permitido e negado, arredondamento e permissao por empresa. Sem impor marca; a matriz esta em `economia-de-tokens`.
5. **Bilhete por agente**, 5 campos (modelo em `references/detalhes.md`):
   - Papel: arquiteto | construtor | fiscal | leitor.
   - Escreve: lista exata de arquivos; vazia para quem nao escreve.
   - Consulta: fontes exatas (skill, documento, arquivo de referencia).
   - Contrato: ponto de entrada, recebe, devolve, recusa; quem fornece e quem consome.
   - Devolve: comando rodado ou rota e clique = resultado; o que nao fez.

   Para subagente, o bilhete e o texto da ordem. Entre duas IAs, e um bloco na ficha do pedido; a outra IA acha a sua parte lendo a fila.
6. **Ultima parte.** Arquivos de registro do modulo (menu, rotas, manifesto) e arquivo comum sao UMA parte so, a ultima. Fatiar pelas camadas que o modulo ja tem; nao criar pasta para caber na divisao.
7. **Dependencia.** Parte dependente so comeca quando a anterior aparece testada (Devolve com resultado, registrado conforme `duas-ias`).
8. **Limites do subagente.** Recebe o bilhete e os links, nao a conversa inteira. Nunca libera registro alheio, nunca fala com o responsavel, nunca escreve fora de Escreve. Faltou campo ou detalhe: devolve como pergunta ao coordenador. Terminou: avisa o coordenador, que entrega o proximo item pronto sem esperar novo "continue" do responsavel.
9. **Integrador (o coordenador): testa o encaixe entre as camadas, mesmo com cada parte ja testada.** Conferir que cada campo trocado existe nos dois lados; reler o diff inteiro; rodar de novo os testes das partes; executar o fluxo ate o resultado aparecer depois de recarregar; registrar o comando e o resultado do encaixe no registro de arquivos (`duas-ias`). Mexeu depois disso: integrar de novo.
10. **Entrega unica.** Chamar o `fiscal`, depois UM aviso e UMA pergunta de aceite ao responsavel (`fila-de-pedidos`). Os bilhetes saem junto com a ficha; nenhum arquivo por parte.
11. **Modo reduzido** (sem subagentes ou sem liberacao): a mesma IA cumpre os papeis em sequencia, em passadas separadas, com os mesmos bilhetes e um escritor por arquivo, e o aviso final diz "sem fiscal separado".

## Perguntas ao responsavel

Nenhuma. Quantidade e modelo saem da regra; o projeto pode declarar teto menor no AGENTS.

## Onde documentar

| O que | Onde |
|---|---|
| Bilhetes | Ficha do pedido; somem com ela no aceite |
| Contrato que ficou valendo | Documento dono da tela ou do modulo (`documentacao`) |
| Plano, desenho da divisao | Na ficha; nenhum arquivo de plano |
| Papeis e teto do projeto | AGENTS do projeto, linha de delegacao |

## O fiscal confere

- Nenhum arquivo com dois escritores. [leitura]
- Cada bilhete tem os 5 campos e o Devolve traz prova (comando ou clique = resultado). [leitura]
- Integracao reexecutada depois da ultima mexida em qualquer arquivo do pedido. [leitura]
- Uma entrega so: um aviso, um aceite, nenhum arquivo por parte. [leitura]
- O fiscal final e outro agente, nao quem escreveu. [leitura]

## Sem recurso

- Sem subagente ou sem papeis liberados: modo reduzido (passo 11).
- Sem troca de modelo: seguir no modelo disponivel e dizer no aviso final.
- Sem hook ou registro automatico: "um escritor por arquivo" e garantido pela lista Escreve de cada bilhete; conferir a mao que nenhum arquivo aparece em dois.
- Sem menu de opcoes: esta skill nao pergunta.
- Sem canal entre as IAs: o bloco na ficha e o unico recado; nao alegar que a outra IA leu ou foi avisada sem evidencia.
