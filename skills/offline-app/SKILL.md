---
name: offline-app
description: "Use quando o responsavel pedir offline, sem internet, app, APK, instalar no celular ou no computador, ou mudar como o app atualiza: perguntar, decidir a tecnologia pela arvore e manter o mapa do mobile."
---

# Offline, app instalavel e atualizacao

## Quando usar
- "Quero offline", "tem de funcionar sem internet".
- "Quero app", "quero APK", "instalar no celular", "icone no computador".
- "Muda como o app atualiza", "o app ficou na versao velha".
- Vou mexer em campo ou regra que existe tambem no aparelho (esta no Mapa do mobile).

## Consulte antes
- `especificar`: forma das perguntas e do resumo.
- `desempenho-mobile`: receita tecnica (fila duravel, sessao local, sincronizacao, canais, medicao). Esta skill decide ANTES dela.
- Padrao tecnico do projeto: "Stack por escopo", "Offline e sincronizacao", "Atualizacao e pacote" e o caminho do documento dono de offline (que guarda o Mapa do mobile).
- `seguranca`: dados, sessao, bridge e update no aparelho.
- [references/detalhes.md](references/detalhes.md): perguntas, arvore, Mapa do mobile e atualizacao.

## Passos
1. Pedido de offline, app ou atualizacao -> nada e construido sem as perguntas e o ok do resumo; tela nova nasce so com internet (`so_online`).
2. Antes de perguntar -> abrir references/detalhes.md e ler o documento da tela, a linha dela no mapa e o padrao tecnico (sem dono de offline: criar a secao no padrao tecnico); pergunta ja respondida em documento ou no proprio pedido nao e feita.
3. Fazer as 4 perguntas (mais 1 se o destino incluir celular), uma por vez, e fechar com o resumo "vou construir / nao vou construir" de `especificar`, que traz sempre: tecnologia por destino com o nivel da arvore e o motivo (nunca "por exemplo"), Mapa do mobile (ausente = item a criar, nao motivo para pular) e atualizacao ao entrar. Destino dito no pedido (Android): a 1a resposta ja traz a tecnologia decidida. Resposta parcial vale so no dito: perguntar o resto.
4. TECNOLOGIA -> decide a IA pela arvore, por destino: nivel 1 = o proprio sistema instalado pelo navegador; nivel 2 = casca que aproveita as telas (som com app fechado, localizacao com tela apagada, impressora/leitor, loja, varios dias sem rede ou abrir do zero sem rede); nivel 3 = app em outra linguagem, so por decisao do responsavel no padrao tecnico; a fila nao libera. Sobe de nivel so por resposta do responsavel ou motivo medido.
5. CONTRATO UNICO -> a regra oficial e a do servidor, que revalida tudo que o aparelho envia; copia de regra em outra linguagem so com linha no mapa e arquivo de exemplos (entrada -> resultado) que roda em todas as linguagens; tela chama regra, regra pede ao adaptador; condicao de plataforma so em adaptador; app fala so com a API do sistema (pastas e nomes: `molde-de-modulo`).
6. MAPA DO MOBILE -> uma linha por campo/regra que vive em mais de um lugar; mudou campo do mapa: ler so a linha e perguntar "Isto tambem existe em [arquivos da linha]. Mudo em todos agora?"; copia nova = linha nova no mesmo lote; chave local nova entra com escopo (usuario e empresa) e "quando apaga".
7. ATUALIZACAO AO ENTRAR SEM LIXO -> conferir a versao ao entrar; com rede, abaixo da minima bloqueia com a tela "Atualizando"; sem rede nada que grava offline e bloqueado; a rota que recebe a fila nunca recusa por versao; migracao local: contar -> copiar -> conferir contagem -> so entao apagar o velho; fila pendente e rascunho NUNCA sao lixo; trocar de versao so em ponto seguro.
8. Construir -> seguir a receita de `desempenho-mobile` desde a primeira capacidade (shell e primeira pagina utilizavel antes de sincronizacao/atualizacao; atualizacao no canal escolhido; artefato medido); nao encerrar prometendo otimizar depois.
9. Entregar parte a outra IA -> bilhete (`dividir-agentes`) com a pasta da plataforma, o arquivo de exemplos e a linha do mapa; quem recebe nao altera os exemplos.
10. Peca visual sem referencia (tela "Atualizando", aviso de pendente, faixa sem rede) -> construir, mostrar e perguntar se grava como padrao (`tipos-de-tela`).

## Perguntas ao responsavel
Uma por vez; a primeira opcao e a que o documento da tela indicar; sempre com "Outra: descreva".

1. "Onde isso vai ser usado?" (pode marcar mais de um) - Tablet ou computador pelo navegador / Celular Android / Computador Windows com icone proprio / iPhone.
2. "Quanto tempo essa pessoa fica sem internet de uma vez?" - Alguns minutos / O dia inteiro / Varios dias.
3. "Quais destas a pessoa tem de conseguir fazer sem internet?" - Nenhuma, tudo so com internet (Recomendado) / So [acao principal] / [principal + segunda] / Outra: diga quais.
4. "A pessoa fechou [o registro] na rua sem internet e o escritorio mudou o mesmo [registro] antes de chegar. O que vale?" - Vale a rua, recalculado pelo servidor, com alerta ao gestor / Vale o escritorio e o da rua vira pendencia / Um gestor decide caso a caso.
5. Extra, so celular: "O app precisa de alguma destas coisas?" - Nada disso (Recomendado) / Som com app fechado / Localizacao com tela apagada / Impressora ou leitor.
6. Mapa: "Isto tambem existe em [arquivos da linha]. Mudo em todos agora?" - Mudar em todos agora (Recomendado) / So aqui e abrir pedido para o resto.

## Onde documentar
- Documento dono de offline do projeto (caminho declarado no padrao tecnico), secoes: perguntas respondidas; qual tecnologia e a decisao com data; onde mora cada linguagem; capacidades por tela (`so_online`, `offline_le`, `offline_grava`, com a mensagem sem rede); Mapa do mobile; atualizacao.
- Padrao tecnico do projeto: linha em "Stack por escopo" so depois da decisao do responsavel; campos de "Offline e sincronizacao" e "Atualizacao e pacote" conforme `desempenho-mobile`.
- Documento da tela: o que a tela faz sem rede.
- Item aberto ou nao conferido -> ficha em `fila-de-pedidos`, nunca pergunta aberta no documento.

## O fiscal confere
Entregue ao `fiscal`:

- [maquina*] Arquivo de uma linha do mapa alterado sem os outros e sem pedido de continuacao citado.
- [leitura] Copia nova de regra com linha no mapa e arquivo de exemplos; chave local nova com escopo e "quando apaga".
- [leitura] Offline exercitado: sem rede grava e mostra pendente, UMA entrada na fila; com rede UMA gravacao no banco e fila vazia; repetir o envio nao duplica; tela `so_online` mostra indisponivel.
- [leitura] Atualizacao: fila com a mesma contagem antes e depois; nada recarrega com formulario aberto; so caches e chaves da versao atual e do mapa.
- [leitura] Sem aparelho fisico o item fica NAO_EXECUTADO, nunca "funciona no celular".

[maquina*] = verificador declarado pelo projeto; sem ele, e leitura.

## Sem recurso
- Sem menu de opcoes: perguntas numeradas, uma por vez.
- Sem subagente: a mesma IA constroi uma plataforma por vez, rodando o arquivo de exemplos em cada linguagem antes da proxima.
- Sem verificador do mapa: antes do commit, comparar a mao o mapa com os arquivos alterados.
- Sem aparelho ou sem como desligar a rede: registrar NAO_EXECUTADO e o que falta.
