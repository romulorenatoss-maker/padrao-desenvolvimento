---
name: verificar
description: "Use quando planejar, construir, corrigir, remover ou entregar uma mudanca. Validar as nove etapas, executar testes automaticos em paralelo, corrigir falhas e comprovar cada resultado antes de avancar."
---

# Verificar

## Quando usar
- Desde a analise, durante a construcao e depois da ultima alteracao de cada entrega. "Testou?", "funciona?", "pode fechar?".
- O [roteiro por pedido](../analisar/references/detalhes.md#roteiro-do-pedido-ao-atendimento) define o alcance. Coordenar as nove etapas no pedido existente. Preservar o fluxo de aprovacao, a previa do `prototipo` e as protecoes locais. Sem nove perguntas nem nove arquivos.

## Consulte antes
- Ficha de `fila-de-pedidos`, escopo e arquivos previstos de `analisar`, regra dona e especificacao aprovada de `especificar`.
- AGENTS e padrao tecnico, secao "Verificacao e fiscal", com comandos, ambientes e recusas do projeto.
- [Execucao, evidencias e retorno](references/detalhes.md#execucao-das-nove-etapas), [aceite por efeito](references/detalhes.md#aceite-por-efeito-tabela-integral) e [cenarios](references/cenarios.md) apenas para ensaiar o metodo.

## Passos
1. **Definir regras e aceite.** Relacionar cada requisito, inclusive retirada, a fonte, entrada, efeito esperado, consumidor e teste. Identificar dependencias e aprovacoes. Toda criação ou alteração de tela ou função exige [entrevista e resumo aprovado](references/detalhes.md#controle-da-entrevista) de `especificar`. Em telas, conferir o mapa automático de `medir-tela` e comparar acoes e referencias pelo [contrato de utilidade](../especificar/references/detalhes.md#utilidade-e-equivalencia-das-acoes). Avancar com escopo, criterios verificaveis e decisoes necessarias confirmados.
2. **Construir codigo e testes.** Com `construir`, implementar a cadeia completa do estagio. Criar ou atualizar teste automatico para cada comportamento novo, alterado ou removido, inclusive defeito, dinheiro, estoque e permissao. Avancar com cadeia conferida, testes na rotina e verificacoes locais de codigo aprovadas.
3. **Preparar e executar no ambiente de teste.** Acionar o preparo do projeto, confirmar revisao ativa, servicos, isolamento e dados sinteticos. Rodar teste de prontidao e unitarios. Avancar com ambiente correto, respostas esperadas e testes aprovados.
4. **Validar API e banco.** Exercitar o contrato real local com dados proprios. Gravar, reler, cancelar e confirmar os reflexos nos consumidores. Validar migration e rollback quando houver. Exigir integridade, persistencia e ausencia de gravacao indevida.
5. **Validar como usuario.** Automatizar o fluxo pela interface no navegador ou dispositivo aplicavel. Clicar cada acao tocada, provocar condicoes, recarregar, reabrir e cancelar. Conferir estados, efeitos e telas dependentes. Exigir o resultado observado em cada cenario. [Testar acoes duplicadas](references/detalhes.md#teste-de-acoes-da-tela) por efeito e alvo.
6. **Validar permissoes e seguranca.** Aplicar `seguranca` e testar acesso permitido e negado no servidor, inclusive isolamento entre empresas quando houver. Exigir efeito correto no permitido e recusa sem exposicao ou alteracao no negado.
7. **Identificar e corrigir erros.** Reunir as saidas e comparar esperado e observado por requisito. Ao falhar em qualquer etapa, interromper o avanco imediatamente, reproduzir, corrigir a causa com `construir` e voltar a primeira etapa afetada. So concluir esta etapa sem falha ou lacuna obrigatoria.
8. **Retestar e verificar regressao.** Confirmar o reteste dos cenarios corrigidos e dependencias atingidas, executar a regressao planejada e todos os controles obrigatorios. Conferir encaixe, desempenho, cobertura e limpeza dos dados proprios. Exigir provas validas do candidato final para todo o alcance.
9. **Fiscalizar e liberar.** Entregar provas ao `fiscal` e exigir laudo sem pendencia obrigatoria antes do aceite. Seguir `fila-de-pedidos`, `documentacao`, fiscal final e `salvar-no-git` conforme autorizacao. Conferir o indice exato e cada marco exigido. Publicacao segue `prototipo-real`. Ensaio local nunca certifica producao. Encerrar somente com o ultimo marco comprovado.

O passo 6 do roteiro usa as provas iniciadas na análise. O passo 7 respeita a etapa técnica 9 e confirma o destino autorizado. Nenhum passo do roteiro substitui a validação técnica.

Validar em ordem. Executar testes automaticos independentes em paralelo dentro da etapa. Depois da etapa 3, iniciar juntos os testes independentes de 4 a 6, com dados e ambientes isolados. Aceitar os resultados em ordem, sem liberar a etapa seguinte por conclusao antecipada. Aguardar todos antes de fechar o bloco. Serializar dependencias. Usar o executor nativo ou o [auxiliar](scripts/validar.py) conforme [instrucoes](references/detalhes.md#execucao-paralela-e-conferencia).

So avancar com PASSOU comprovado em cada item aplicavel. NAO_SE_APLICA exige justificativa por efeito. FALHOU ou NAO_EXECUTADO bloqueia o avanco dependente e a entrega correspondente, inclusive no modo automatico. Continuar o trabalho independente autorizado. Nunca usar simulacao, print ou aviso de sucesso como prova funcional. Mudanca invalida as provas afetadas.

## Perguntas ao responsavel
Nenhuma propria. Respeitar os aceites de `fila-de-pedidos` e as decisoes de negocio ja registradas.

## Onde documentar
- Na ficha, por etapa e criterio, registrar escopo, revisao, ambiente, cenario, comando ou rota e passos, esperado, observado, saida, duracao, evidencia, estado e limites. Reconciliar todas as fichas do alcance antes de encerrar ou repassar.
- Estado no documento dono. Testes e saidas nos destinos do projeto. Sem certificado paralelo. Aplicar `interface`, `backup-recuperacao` e `desempenho-mobile` conforme o efeito.

## O fiscal confere
- Pedido inteiro, sem alteracao extra, com as nove etapas e prova atual por item. [leitura]
- Comandos executados, saidas, casos previstos realmente rodados e recusas respeitadas. [maquina*]
- Gravacao relida, cancelamento, caso negado, regressao e limpeza confirmados onde aplicaveis. [leitura]
- Fiscal, aceite e ultimo marco comprovados no estagio correspondente. [leitura]

## Sem recurso
- [maquina*] depende de verificador do projeto. Sem hook, rodar o comando diretamente e guardar a saida. Se faltar automacao obrigatoria, implementar o minimo autorizado ou marcar NAO_EXECUTADO e explicar o impedimento. Leitura nao substitui execucao.
- Sem subagente, refazer a lista em passada separada e declarar "sem fiscal separado".
- Sem menu, seguir o aceite de `fila-de-pedidos` em texto.
