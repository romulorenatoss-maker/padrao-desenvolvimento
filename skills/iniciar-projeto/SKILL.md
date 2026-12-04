---
name: iniciar-projeto
description: "Use quando for instalar ou adotar o padrao num projeto novo ou existente, ou gerar de novo o AGENTS pelo modelo: preencher so o comprovado, mostrar a previa e perguntar antes de trocar."
---

# Iniciar Projeto

## Quando usar

- "Adota o padrao", "instala no projeto", "padroniza este projeto".
- "Cria o AGENTS", "refaz o AGENTS pelo modelo".
- AGENTS ausente, vazio ou fora do modelo da versao instalada.
- Projeto novo, antes da primeira tela.

## Consulte antes

- [modelo de AGENTS](../../templates/AGENTS.md), [ponte CLAUDE](../../templates/CLAUDE.md), [padrao tecnico](../../templates/PADRAO_TECNICO.md), [padrao visual](../../templates/PADRAO_VISUAL.md). Nunca o AGENTS da raiz do padrao central.
- [INSTALL](../../INSTALL.md): comandos de instalacao e recarga por cliente.
- AGENTS.md e CLAUDE.md atuais do projeto, inteiros, e o README dele.
- [detalhes](references/detalhes.md): alcance, estados do setup, migracao de contrato existente.

## Passos

1. Confirmar o cliente (Claude ou Codex), a versao ativa do plugin (`atualizar-versao`) e a identidade do projeto: repositorio, branch, pasta, ambiente (entrada por `analisar`); conferir SETUP_PADRAO e sua referencia, se existirem. Tirar dos arquivos e do Git antes de perguntar; nao inventar campo. Dado obrigatorio nao descoberto: perguntar so ele; sem resposta, nao gravar o AGENTS.
2. Ler TODO o contrato atual (AGENTS, CLAUDE, README) e listar as protecoes e regras locais, uma por linha.
3. Gerar o AGENTS pelo modelo:
   - indice "Vai fazer | Abra a skill | Depois" igual ao modelo, fila primeiro; preservar diretamente no AGENTS os blocos INICIO E RETOMADA, O PLANO OU RESUMO, RASTREABILIDADE e FECHAMENTO;
   - identidade so com o comprovado; campo opcional que nao se aplica sai;
   - FILA_DE_PEDIDOS, PADRAO_TECNICO, PADRAO_VISUAL e VERIFICADORES apontam para o que existe, ou `AUSENTE`;
   - regra local que nao cabe no indice vai para o documento de governanca do projeto, e o AGENTS aponta para ela;
   - nao duplicar o manual das skills, contagem ou instalacao; os comportamentos essenciais do modelo permanecem na entrada, com detalhes nos donos.
4. Mostrar a previa: o que sai, o que entra e para onde foi cada regra local. Perguntar (pergunta 1). AGENTS protegido: pedir `0393` digitado para esta troca. Nenhuma regra local e perdida nem enfraquecida; regra sem destino validado fica onde esta. Sem o ok, o contrato atual permanece.
5. CLAUDE.md na raiz, nome exato, so com `@AGENTS.md` e quebra de linha. Ponte correta: nao tocar. CLAUDE com regras proprias: tratar como regra local do passo 3.
6. Padroes locais: criar o padrao tecnico e o visual pelos modelos SO se ausentes, reutilizando TRD, briefing e catalogo existentes; na ausencia comprovada do dono, usar os destinos da tabela de `documentacao`. Preencher o que foi observado no codigo e marcar o resto como "a decidir". Skill local do projeto leva `Versao: X.Y.Z (data)` e sobe a cada alteracao (`evoluir-padrao`, passo 6). Perguntas de `especificar` e de `interface` so para o que faltar.
7. Fila: criar o arquivo no caminho declarado em FILA_DE_PEDIDOS, com a primeira linha `Ultimo numero usado: 0` (formato em `fila-de-pedidos`). Fila existente: nao recriar.
8. Varrer o projeto com `auditar-projeto` (fora do padrao e lixo), com previa (pergunta 2). Nada e apagado sem o responsavel ver.
9. Setup verificavel: registrar FONTE_CONSULTADA, INSTALADO e ATIVO, cada um com a evidencia (com `DNA_ID` quando o projeto usa), e gravar SETUP_PADRAO com o estado factual. Ler arquivo nao comprova plugin ativo. Havendo dado persistente, conferir o backup (`backup-recuperacao`).
10. Biblioteca central externa: as skills universais pertencem somente ao repositorio central versionado, nunca sao copiadas para `skills/` ou `.claude/skills/` do projeto consumidor. O AGENTS local guarda identidade, fontes e rotas de consulta para a revisao central instalada, nao replica o conteudo das skills. Antes de remover uma skill local legada, classificar cada regra em universal (migrar ao dono central) ou especifica (documento dono do projeto), conferir links/consumidores, apresentar DE/PARA e preservar a origem ate haver validacao e aceite. Acesso ao repositorio nao comprova instalacao nem carregamento; cliente sem mecanismo de skills segue leitura dirigida por caminhos validos, registrando a limitacao.
11. Instalar nao mexe no produto. Reforma de modulo (`construir`), banco (`banco-de-dados`), permissao (`seguranca`), desempenho (`desempenho-mobile`) e deploy (`prototipo-real`) sao pedidos proprios, cada um com ficha na fila.

## Perguntas ao responsavel

1. "Gerei o AGENTS pelo modelo. Sai: [...]. Entra: [...]. Regras locais foram para [documento]. Troco?"
   - Trocar (Recomendado): grava o AGENTS novo e as regras locais no documento de governanca.
   - Ajustar um ponto: diga: corrijo e mostro a previa de novo.
   - Nao trocar agora: o AGENTS atual fica; a proposta vira ficha na fila.
   - Outra: descreva.
   AGENTS protegido: "Para trocar o AGENTS, digite 0393."
2. "Posso diagnosticar o projeto por modulo antes de propor?"
   - Sim (Recomendado): varro por modulo e mostro o que esta fora do padrao e o que e lixo, sem corrigir.
   - So o AGENTS: fico na entrada; o diagnostico vira ficha na fila.
   - Outra: descreva.

## Onde documentar

| O que | Onde |
|---|---|
| Estado da adocao | AGENTS, campo SETUP_PADRAO (estado factual + onde esta o registro) |
| Regra local tirada do AGENTS; FONTE_CONSULTADA, INSTALADO, ATIVO e evidencias | Documento de governanca do projeto |
| Linguagens, pastas, nomes observados | Padrao tecnico do projeto |
| Pecas e telas de referencia observadas | Padrao visual do projeto |
| O que ficou para depois | Fichas na fila (`fila-de-pedidos`) |

## O fiscal confere

[maquina*] = verificador declarado pelo projeto; sem ele, e leitura.

- Indice e blocos obrigatorios de inicio, plano, rastreabilidade e fechamento preservados no AGENTS, conforme o modelo. [leitura]
- Nenhum placeholder (`<...>`) nem exemplo salvo como fato. [leitura]
- CLAUDE.md contem so `@AGENTS.md`. [leitura]
- Cada regra local antiga tem destino, e o AGENTS aponta para ele. [leitura]
- Cada caminho citado no AGENTS existe no disco. [maquina*]
- Fila criada com `Ultimo numero usado:`. [leitura]
- SETUP_PADRAO diz so o que ocorreu, com evidencia de FONTE_CONSULTADA, INSTALADO e ATIVO. [leitura]

## Sem recurso

- Sem menu de opcoes: escrever as opcoes numeradas (1, 2, 3 e "Outra: descreva"); `0393` e sempre digitado.
- Sem hook: a protecao do AGENTS e manual; nao gravar AGENTS, CLAUDE nem skill antes do `0393` desta troca.
- Sem subagente: a mesma IA faz a varredura do passo 8 modulo por modulo e avisa "sem fiscal separado".
- Sem comando de plugin ou sem recarga: seguir o INSTALL ate onde o cliente permite; nao inventar flag, nao editar cache interno, nao dizer que carregou nem alegar recarga feita por ferramenta. Registrar INSTALADO ou ATIVO como NAO_VERIFICADO e dizer o que o responsavel precisa digitar.
