---
name: construir
description: "Use quando for implementar, corrigir defeito, ligar tela a regra e banco ou remover codigo, depois de analisar e antes de verificar."
---

# Construir

Implementar, corrigir defeito e remover codigo de ponta a ponta, no menor lote.

## Quando usar
- "faz", "implementa", "liga essa tela"
- "corrige", "nao esta salvando", "deu erro"
- "remove isso", "tira esse botao", "troca por"
- "reconstroi o modulo"
Nao e aqui: guardar ou encerrar pedido -> `fila-de-pedidos`; commit, push, PR -> `salvar-no-git`; outra IA na mesma pasta ou arquivo -> `duas-ias`; repartir entre agentes -> `dividir-agentes`; publicar no real e manutencao -> `prototipo-real`; app e offline -> `offline-app`; reinicio de sessao -> `economia-de-tokens`.

## Consulte antes
1. `analisar` — identidade, leitura minima, impacto na tela inteira e gate de arquivo novo.
2. `especificar` — coisa nova so se constroi com a Especificacao aprovada.
3. `molde-de-modulo` — forma, nomes e a cadeia tela -> acao -> servico -> repositorio -> banco com as travas.
4. `interface` e as skills de tela (`tipos-de-tela`, `medir-tela`, `prototipo`) — quando ha efeito visual.
5. `leveza` — em todo codigo novo ou alterado.
6. `desempenho-mobile` — em pagina web/mobile; app ou offline passa antes por `offline-app`.
7. `banco-de-dados` e `seguranca` — quando o lote toca dado, permissao ou entrada.
8. Padrao tecnico do projeto e documento dono da regra, da tela e da cadeia (campo PADRAO_TECNICO do AGENTS.md).
9. [references/detalhes.md](references/detalhes.md) — redacao completa: limpeza, rastreio, reconstrucao fiel, ciclo de correcao e conexoes.

## Passos
1. **Lote.** Definir o menor lote coerente que cumpre o pedido inteiro. Nao misturar refatoracao conveniente; nao abrir auditoria global para defeito local; nao reverter trabalho alheio.
2. **Reutilizar antes de criar.** Procurar componente, validacao, contrato e controle de acesso ja existentes e usar o do dono. Nada de CRUD completo, dashboard, configuracao, exportar ou abstracao "para o futuro". Arquivo novo so com responsabilidade nova, consumidor real e o gate de `analisar`.
3. **Capacidade vertical completa.** Entrada/navegacao -> tela/acao -> contrato -> regra/autorizacao -> persistencia -> resposta -> estado e consumidores -> teste e documentacao. Sao responsabilidades, nao camadas: nao criar arquivo vazio para cada seta. Elo obrigatorio faltando = entrega PARCIAL com a pendencia nomeada, nunca "concluido".
4. **Classificar cada acao:** LOCAL (fechar modal, trocar aba: sem API), NAVEGACAO, CONSULTA ou MUTACAO. Frontend apresenta, servidor decide, banco protege: nunca confiar em campo do cliente para empresa, permissao, preco, saldo, estoque ou propriedade. Sucesso so apos a confirmacao oficial; falha de rede com resultado incerto: reconciliar antes de repetir mutacao critica.
5. **Defeito.** Reproduzir -> achar a menor cadeia responsavel -> corrigir a causa -> repetir o mesmo cenario -> conferir a dependencia direta. Regra escrita diferente do codigo: parar esse trecho e fazer a pergunta 1 antes de corrigir.
6. **Ciclo ate o aceite.** Construir -> executar -> observar -> corrigir -> repetir. Erro corrigivel no alcance nao vira pendencia nem pedido de "continue". Parar so a parte dependente e so por decisao de negocio ausente, autorizacao especifica, aceite aguardado ou recurso externo indisponivel, dizendo o impedimento concreto (detalhes.md, "Ciclo de correcao ate o aceite").
7. **Remover e apagar de verdade.** Nunca esconder por estilo, flag, condicao ou comentario; nunca criar copia `old`, `backup` ou `v2`. Antes, mapear os consumidores (rotas, menu, chamadas, contratos, permissao, dados, documentos, inventario, testes); consumidor atingido: pergunta 2. Trocar algo tira o codigo antigo no mesmo lote. Dado persistente, migration publicada e auditoria nunca saem por limpeza de codigo (`banco-de-dados`). Detalhes: "Limpeza e classificacao de orfaos".
8. **Sem ligacao.** Botao, campo ou link que nao faz nada: conecta ou sai, avisando o responsavel. Remover um botao necessario nao corrige a implementacao dele.
9. **Reconstrucao fiel de modulo.** Confirmar origem/revisao, destino e alcance; seguir o guia de reconstrucao do projeto e a ordem das dependencias (detalhes.md, "Reconstrucao fiel de modulo").
10. **Depois.** `mapa-de-linhas` nos arquivos tocados, `documentacao` no documento dono, e fechar por `verificar`.

## Perguntas ao responsavel
1. "O documento diz [A] e o codigo faz [B] em [local]. Qual vale?"
   - O documento (Recomendado): corrijo o codigo.
   - O codigo: atualizo o documento.
   - Outra: descreva.
2. "Remover [item] atinge [consumidores]. O que faco com eles?"
   - Remover junto (Recomendado): saem no mesmo lote.
   - Transferir para [local]: passam a usar o destino indicado.
   - Manter: ficam como estao e so [item] sai.
   - Outra: descreva.
Uma pergunta por vez; o resto do lote que nao depende da resposta continua.

## Onde documentar
| O que mudou | Destino |
|---|---|
| Cadeia (acao, servico, repositorio) | documento dono da cadeia no modulo |
| Tela, campo, acao de tela | documento dono da tela |
| Dado, tabela, contrato | documento dono dos dados (`banco-de-dados`) |
| Regra de negocio | documento dono da regra, no mesmo turno; a regra substituida sai do documento |
| Codigo removido | retirar as entradas do item nos documentos, inventario e mapas no mesmo lote |
Nada em arquivo de plano, nota paralela ou memoria. Caminhos sao do projeto; a forma e de `documentacao`.

## O fiscal confere
- Cenario do pedido exercitado no ambiente local e gravacao relida depois de reabrir, com reflexo nos consumidores; toast, print ou mock nao valem [leitura]
- Cancelar, recusa e permissao negada provocados onde o contrato exigir [leitura]
- Correcao de defeito tem ensaio que reproduz o defeito, rodado, com o resultado no aviso final [leitura]
- Nenhuma referencia a arquivo, rota ou identificacao removida [maquina*]
- Nenhuma sobra do codigo substituido no arquivo [leitura]
- Nenhum botao, campo ou link sem efeito [leitura]
- Nada criado alem do pedido [leitura]
- Codigo igual a regra escrita no documento dono [leitura]
- Sintaxe dos arquivos tocados [maquina*]
[maquina*] = verificador declarado pelo projeto (ex.: `node scripts/documentacao/lote.js conferir`); sem ele, e leitura. Lista completa em `fiscal`.

## Sem recurso
- **Sem hook ou verificador:** rodar a mao o comando que o projeto declara; nao havendo, buscar por nome, caminho, rota e identificacao do item removido em todo o repositorio e dizer no aviso final "conferido por leitura".
- **Sem subagente:** a mesma IA faz a conferencia em passada separada, depois de terminar a escrita, e o aviso final diz "sem fiscal separado".
- **Sem menu de opcoes:** escrever a pergunta com as opcoes numeradas (1, 2, 3 e "Outra: descreva") e aguardar o numero.
- **Sem ambiente para executar:** nao afirmar que funciona; entregar como PARCIAL dizendo o que nao foi exercitado.
