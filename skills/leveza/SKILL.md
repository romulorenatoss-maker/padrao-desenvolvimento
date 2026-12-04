---
name: leveza
description: "Use quando criar ou alterar lista, consulta, aba, modal, script, estilo ou imagem: aplicar as dez regras leves de peso e tempo so no que e novo ou alterado."
---

# Leveza

## Quando usar
- Lista nova, filtro novo, consulta nova, arquivo de tela novo, imagem nova, "esta lento" em algo recem-feito.
- Medicao, PWA e orcamentos de dispositivo: `desempenho-mobile` (nao muda).

## Consulte antes
- Padrao tecnico do projeto, secao "Desempenho (regra leve)": o projeto declara os limites; os abaixo sao o ponto de partida ate alguem medir. Uma fonte so: nao copiar a tabela para outro lugar.
- `references/DADOS.md` (Onde calcular; Prioridade de abertura, badges e alertas; Verificacao por pagina): continuam la.
- `interface` para a regra visual da lista; `banco-de-dados` para indices.

## Passos
Valem so para linha nova ou alterada. Arquivo ja acima do teto nao pode crescer e nao precisa ser reescrito.
1. Lista pagina no servidor: 50 linhas por pagina (maximo 150) e devolve o total.
2. Proibido leitura de banco dentro de laco.
3. Consulta traz so as colunas usadas (sem select *).
4. Teto de consultas por abertura: nucleo <= 4, tela <= 12.
5. Aba e modal so carregam o dado ao abrir.
6. Filtro e ordenacao usam indice; filtro novo cita o indice (`banco-de-dados`).
7. Contagem por linha (badge) sai da lista e carrega depois.
8. Script ou estilo novo <= 60 KB; tela <= 300 KB alem do global.
9. Imagem <= 200 KB; icone <= 50 KB.
10. Abertura: servidor <= 0,6 s; conteudo principal <= 2,5 s; resposta ao toque <= 200 ms, medido no ambiente local com o navegador limitado (CPU 4x mais lenta, rede 3G rapida). Nao medido: registrar "nao medido".
Legado so melhora quando a tela e tocada ou por pedido proprio. Cache nunca cria permissao.

## Perguntas ao responsavel
(Banco de perguntas L7.) "A tela X vai mostrar a lista Y. Quanto dela precisa aparecer ao abrir?"
1. So a primeira pagina, 50 linhas (Recomendado): abre rapido, o resto por pagina.
2. So depois de filtrar: abre vazia ate escolher o filtro.
3. Tudo de uma vez, so se nunca passar de ~200 linhas.
4. Outra: descreva.

## Onde documentar
- Limites: padrao tecnico do projeto, secao "Desempenho (regra leve)".
- Indice usado por filtro novo: documento de dados do projeto.

## O fiscal confere
Entregue ao `fiscal`:
- [maquina*] arquivo novo acima do peso, ou antigo que cresceu acima do teto.
- [maquina*] select * em linha nova.
- [leitura] lista nova paginada no servidor com total.
- [leitura] sem leitura de banco em laco.
- [leitura] aba nova nao busca dado ao abrir a tela.
- [leitura] filtro novo cita o indice.
([maquina*] = verificador declarado pelo projeto; sem ele, leitura.)

## Sem recurso
- Sem hook: rodar o verificador do projeto a mao, ou `grep` por "select *" e por consulta dentro de laco nas linhas do diff; somar o peso dos arquivos novos.
- Sem subagente: reler a lista acima item por item no diff antes de avisar.
- Sem menu de opcoes: apresentar as opcoes 1 a 4 numeradas e esperar o numero.