---
name: prototipo-real
description: 'Use quando o responsavel mandar construir no real ou publicar o que foi aprovado no prototipo: trocar simulacao por contrato real, entrar em manutencao, aplicar banco e conferir o que foi ao ar.'
---

# Prototipo para real

## Quando usar

- "Construir no real", "faz no real", "leva para o real".
- "Publica", "pode subir", "coloca no ar".
- "Compara o real com o prototipo", "o real esta igual ao que aprovei?".

Nao e esta ordem: "ficou bom", "aprovado", "vamos para a proxima" (aceite visual: sozinho so libera construir no ambiente local; segue `prototipo`). "Construir no real"/"faz no real" e a ordem de construir E publicar o aprovado; publicar nao vira pergunta separada.

## Consulte antes

- [PROTOTIPO_REAL](../../references/PROTOTIPO_REAL.md): regras da integracao.
- AGENTS do projeto: `AMBIENTE_ALVO`, `DEPLOY`, `PROTECOES_LOCAIS`.
- Documento da tela aprovada (revisao aprovada, simulacoes e contrato real previsto).
- `banco-de-dados`: migration, rollback e aplicacao no oficial.
- `seguranca`: permissao, entrada e segredo da cadeia real. Escrita de codigo e tela: `construir` e as skills de tela.
- [detalhes](references/detalhes.md): passos completos.
- App, offline ou APK: `offline-app`.

## Passos

1. Ordem: so comecar com ordem expressa do responsavel para o real. Sem ela, parar e registrar na fila (`fila-de-pedidos`) "aguarda ordem para o real". Tela citada pelo nome: resolver pela tela aprovada no prototipo; perguntar so se houver mais de uma aprovada e nao publicada. Aprovacao citada no pedido com a tela nomeada vale como aceite visual, mesmo com a Evidencia da ficha vazia: gravar a fala literal como Evidencia e nao perguntar de novo.
2. Carga do deploy: a branch publicada leva todo o seu conteudo. Listar e MOSTRAR commits/pedidos ainda nao publicados, migrations (aplicar antes do push, passo 5) e trabalho alheio/sem ok na pasta, antes de escrever no real. A ordem ja manda publicar o aprovado: seguir sem perguntar "publico?". Item sem ok do responsavel (inclui APROVADO_AUTO) fica fora, ou e confirmado pela pergunta abaixo, so quando existir. "Esperar" = construir/salvar sem deploy, conforme `DEPLOY`. Trabalho alheio fica fora do commit ate ter alcance e aceite, por caminhos exatos (`salvar-no-git`). O `fiscal` aplica [dados no Git e no deploy](../fiscal/references/lista.md#fiscalizacao-de-dados-no-git-e-no-deploy) antes do push e da promocao do artefato; conferir a arvore completa, nao so o diff. Build remoto exige bloqueio antes de publicar; sem caminho seguro, nao disparar deploy.
3. Conversao: preservar cada decisao/layout aprovado e trocar simulacao por contrato real. Nao copiar dados ficticios; copia do real exige autorizacao propria. Sem cadastro: estado vazio, nunca fallback ficticio. Nao criar tela, botao ou regra nova; fora do tema/lote fica a pergunta de padronizacao, sem mudar antes da resposta. Detalhes: "Complementos", "Especificacao e visual na conversao" e "Conexoes funcionais".
4. Modo manutencao: antes da primeira operacao que altera o real (inclusive push com deploy automatico), ligar e conferir o bloqueio (navegador ve a pagina de manutencao, API responde 503), com copia/recuperacao pronta e janela definida. Sem bloqueio e recuperacao testados, nao publicar. A trava dura ate a verificacao final do passo 7; prazo so alerta, nunca reabre sozinho. Detalhe: "Modo manutencao ao mexer no real".
5. Banco: aplicar a migration no oficial e conferir o resultado antes do push que publica o codigo que depende dela (`banco-de-dados`). Sem migration no lote: registrar "migrations: nenhuma" e conferir pendentes = 0 mesmo assim.
6. Preservacao por estagio: a tela anterior do real so sai depois do aceite da revisao exata no real; preencher o DE/PARA no documento da tela e retirar no mesmo lote os arquivos e vinculos substituidos, conferindo que nao sobrou residuo. Detalhe: "Preservacao por estagio e retirada apos aceite".
7. Fechamento: conferir a revisao/digest efetivamente servidos, rodar testes essenciais e ler de volta o que foi gravado; comparar prototipo x real item por item; item nao construido vira ficha "diferenca prototipo x real a decidir". O fiscal retorna no pos-deploy: conferir banco/rotas/artefato por leitura e proveniencia, sem exemplos nem fallback. Achado ou prova obrigatoria ausente bloqueia liberar uso; nao limpar dados reais. Relatar construido, testado e publicado separadamente, com pendencias. So entao desligar a manutencao e conferir o acesso; falhou: manter a janela e corrigir/recuperar. Detalhes: "Fiscalizacao na publicacao" e "Fechamento da conversao: prototipo x real".
8. Depois: `salvar-no-git`, `verificar` e atualizar a copia do `prototipo` que o projeto mantiver. Mostrar a tela real e pedir o ok pelo `fila-de-pedidos`.

## Perguntas ao responsavel

So quando a lista do passo 2 traz item sem ok (publicar o aprovado nao se pergunta): "O deploy levaria tambem [itens sem seu ok]. O que faco com eles?"

1. Deixar fora (Recomendado): publico so o aprovado.
2. Publicar junto: voce confirma esses itens agora.
3. Esperar: construo e salvo, sem deploy.
4. Outra: descreva.

## Onde documentar

| O que | Destino |
|---|---|
| Como o real ficou, DE/PARA e diferencas decididas | Documento da tela do modulo real |
| O que foi publicado e o resultado da comparacao prototipo x real | Historico de alteracoes que o projeto declara |
| Item do prototipo ainda nao construido | Ficha na fila (`fila-de-pedidos`) e estado PENDENTE no documento da tela |
| Marca "falta publicar" | So sai depois de publicado e conferido |

Formato e destinos: `documentacao`.

## O fiscal confere

- Real igual ao aprovado, item por item, sem dado ficticio nem fallback [leitura].
- Migration pendente = 0 antes do push que publica [maquina*].
- Versao ativa conferida no endereco de saude; push nao e deploy [leitura].
- Manutencao ligada antes da primeira alteracao e desligada so apos a verificacao [leitura].
- Lista do que o deploy leva mostrada antes de escrever no real; item sem ok fora ou confirmado [leitura].
- Tela anterior retirada so apos o aceite; DE/PARA sem residuo [leitura].
- Construido, testado e publicado separados; pendencia visivel [leitura].
- Git/artefato pre-promocao e ambiente/banco pos-deploy sem registros simulados; sem prova, uso bloqueado [leitura].

[maquina*] = verificador que o projeto declara (exemplo: `scripts/aplicar_migration.ps1 -Arquivo pendentes`, saida 0 = nenhuma pendente); sem ele, leitura. Lista completa: `fiscal`.

## Sem recurso

- Sem menu de opcoes: escrever a pergunta com as opcoes numeradas e esperar o numero.
- Sem hook: rodar a mao o verificador de migration pendente antes do push e anotar a saida; conferir a mao a pagina de manutencao e o 503 antes e depois.
- Sem subagente: o mesmo executor faz a conferencia do fiscal como etapa separada, depois de construir, relendo a tela real e o endereco de saude.
- Sem acesso ao real: NAO_VERIFICADO, com motivo; nao dizer "publicado".
