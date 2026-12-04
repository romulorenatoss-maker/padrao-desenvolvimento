---
name: auditar-projeto
description: "Use quando o responsavel pedir para organizar, auditar ou padronizar um projeto existente: varrer o que esta fora do padrao e o que e lixo, mostrar a previa e perguntar antes de mudar ou apagar."
---

# Auditar Projeto

## Quando usar
- Depois de `iniciar-projeto` ou de atualizar a versao do padrao.
- "Organiza o projeto", "limpa o lixo", "o que esta fora do padrao", "padroniza o sistema inteiro".
- "Organizar tudo" autoriza levantar todo o escopo (somente leitura); nao autoriza apagar, recriar ou migrar tudo em silencio.

## Consulte antes
- [Destinos e nomes](../../references/ARQUITETURA.md), [documentacao minima](../../references/DOCUMENTACAO.md) (secao "Auditoria seletiva de capacidades orfas": catalogo das classes, nao copiar), [propriedade de dados](../../references/DADOS.md#reutilizacao-e-propriedade-de-dados).
- Padroes tecnico e visual do projeto.

## Passos
1. Confirmar identidade, branch/worktree, ambiente, alcance e fontes com `analisar`. Sem sumario, criar so a entrada minima do recorte; sem AGENTS/CLAUDE, seguir `iniciar-projeto`; em projeto existente preservar peculiaridades e exigir as autorizacoes locais. Descobrir antes de inicializar.
2. Descobrir a estrutura real, somente leitura: entradas, stack, rotas/jobs, telas, regras/servicos/contratos, persistencia, autenticacao, testes, scripts, CI/deploy e documentacao. Ler so o necessario; nunca abrir dados ou segredos por curiosidade. Modulo nao e sinonimo de tabela ou pagina; nenhum modulo e separado so para casar com nome de pasta.
3. Classificar cada capacidade: CONFORME, PARCIAL, AUSENTE (necessidade comprovada), NAO_DESCOBERTO ou NAO_SE_APLICA. Separar funcional, estrutura, documentos, seguranca, visual e operacao. Para organizar o existente, investigar coesao, dependencias ocultas e excesso pela [investigacao estrutural](../../references/ARQUITETURA.md#investigacao-estrutural-do-existente); agrupar causas antes de propor arquivos.
4. Fora do padrao, por modulo: molde (`molde-de-modulo`: arvore, nomes, cadeia), telas fora do catalogo (`tipos-de-tela`), codigo sem identificacao (`mapa-de-linhas`), documentos fora do destino (`documentacao`), fila fora do formato (`fila-de-pedidos`), AGENTS fora do modelo. O que ja esta fora do molde nao exige reescrita em lote: arruma-se quando a tela for tocada; costume e divergencia, nao violacao.
5. Lixo: temporarios, arquivos sem consumidor, anotacoes velhas de IA, ponteiros para arquivo inexistente, regra duplicada. Classificar cada um: ATIVO, COMPARTILHADO, HISTORICO, CANDIDATO_A_REMOCAO, FINALIDADE_NAO_COMPROVADA (esta nunca autoriza apagar). Dependencia desconhecida bloqueia a retirada daquele item. Exemplo: `.agents/skills/referencia-visual` parece lixo mas e atalho, fica ATIVO ate prova em contrario; `backup/temp` so se apaga depois de listar.
6. Dados: inventario nominal; classificar semantica, dono, ciclo e consumidores antes de sugerir fusao. Numeros de tabelas e linhas sao observacoes, nao metas. Vazio ou ausencia de FK nao autoriza remover; explicar por que cada candidato e reutilizado, estendido, vinculado, separado ou mantido como historico. Dado persistente nunca entra em limpeza. Nao apagar manifestos usados por guardas nem registros obrigatorios por tamanho.
7. Padronizacao do sistema inteiro, quando pedida: cobrir todos os modulos, rotas/telas, modais, componentes compartilhados, hooks, estilos/tokens, documentos e perfis. Manter matriz de cobertura no dono de inventario existente, com inacessiveis e dinamicos nao comprovados. Inventario parcial nao e varredura completa. Diferencas de UI seguem o catalogo de `interface`; a autorizacao global cobre equivalentes compativeis no alcance indicado, sem pedir inicio por modulo, mas nao cobre mudanca de negocio, stack ou excecao protegida.
8. Previa DE/PARA em tabela: modulo | achado | proposta (manter, reorganizar, criar, aposentar) | motivo, dono, consumidores, arquivos/docs/IDs | risco e verificacao. Mudanca material de estrutura, regra ou visual pede proposta e aprovacao com `especificar` e `interface`. Fazer a pergunta abaixo.
9. Aprovado: executar por modulo pelas skills donas (`construir`, `documentacao`, `seguranca`); o gate de `analisar` vale para cada novo destino. Mover nao e duplicar nem perder historico/IDs. Nao aprovado: uma ficha por modulo (`fila-de-pedidos`), oferecida de novo ao passar pelo local. Registrar no destino canonico existente, nao em PLANO.md.
10. Apos cada lote: verificar imports, autoload, rotas, referencias, testes e documentacao (`verificar`). Reaplicar nao recria arquivos nem duplica modulos. Nao copiar arquitetura de outro sistema nem criar arvore vazia: criar so falta comprovada.
11. Auditoria nao autoriza commit, push, deploy, acesso ao banco, mudanca destrutiva nem desativar guardas.

## Perguntas ao responsavel
"Achei [N] pontos fora do padrao em [M] modulos e [K] arquivos de lixo. Como sigo?"
1. Mostro a lista e arrumo o que voce aprovar (Recomendado)
2. So registrar como fichas por modulo
3. Apagar so o lixo listado
4. Outra: descreva

## Onde documentar
- Achado nao resolvido: fila (`fila-de-pedidos`).
- Decisao de organizacao: padrao tecnico do projeto.
- Sem relatorio em arquivo.

- Auditar skills locais (`skills/`, `.claude/skills/`) como candidatas a externalizacao: mapear regras universais ao repositorio central e regras de negocio aos documentos locais, conferir referencias, consumidores e mecanismos de carga. Nao remover arquivos enquanto o destino externo e a ponte AGENTS nao forem testados.

## O fiscal confere
- Nenhum arquivo apagado fora da lista aprovada [leitura].
- Nenhuma referencia a arquivo removido [maquina*].
- Cada achado tem acao ou ficha [leitura].
- Matriz de cobertura presente quando o pedido foi o sistema inteiro [leitura].
- [maquina*] = verificador declarado pelo projeto; sem ele, vira leitura.

## Sem recurso
- Sem hook: rodar a mao a busca de referencias a arquivos removidos e registrar o resultado.
- Sem subagente: passada separada da mesma IA, dizendo "sem fiscal separado".
- Sem menu de opcoes: listar as 4 respostas numeradas (1, 2, 3 e "Outra: descreva") e esperar o numero.
