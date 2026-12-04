---
name: evoluir-padrao
description: "Use quando for mudar uma regra comum, skill, referencia, modelo, manifesto ou o validador do padrao no repositorio central."
---

# Evoluir Padrao

## Quando usar
- Mudar diretriz global: arquitetura, seguranca, documentacao, bootstrap, estrutura, criacao de arquivos ou verificacao.
- Criar, renomear, remover ou reescrever skill, referencia, template, catalogo, manifesto ou validador.
- Nao usar para valor de um projeto: isso fica no projeto, nunca vira regra central.

## Consulte antes
- README central (entrada e catalogo) e a ultima versao publicada na ref oficial; a versao instalada ou um numero copiado no projeto nao substituem essa consulta.
- `analisar`: gate de criacao de arquivos e autorizacao.
- `iniciar-projeto`: dono do modelo de AGENTS/CLAUDE dos projetos (o AGENTS da raiz governa so este repo; o modelo e templates/AGENTS.md).
- `documentacao`: destinos e referencias de documentos. `atualizar-versao`: le o historico de distribuicao.

## Passos
1. Provar que a regra e global; peculiaridade, stack ou decisao local de projeto nao vira regra universal sem evolucao autorizada.
2. Achar a skill dona: uma regra, uma dona; as outras apontam, sem copiar. Skill nova so se for linha nova do indice, com nome, destino e consumidor declarados antes; fora da previsao exige 0393 especifico. Nao editar politica para legitimar arquivo que outra operacao queria criar.
3. Pedir a palavra 0393 (ver Perguntas) antes de alterar skill, referencia, template, manifesto ou AGENTS; sem ela, preparar e parar antes de commit/push.
4. Alterar a menor fonte necessaria, no FORMATO UNICO: 7 titulos na ordem, description "Use quando...", skill ate ~80 linhas, detalhe em `references/`.
5. Reconciliar juntos: catalogo do README, indice do templates/AGENTS.md, ROUTES e fragmentos do validador, testes, links, templates. Nao copiar lista, contagem ou roteamento para AGENTS locais. Mudanca do modelo minimo atualiza o validador sem retirar verificacao legitima.
6. Versao unica: README e todos os manifestos (`.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `plugin.json`) com o mesmo numero no mesmo lote. Toda alteracao distribuida incrementa, mesmo pequena; nunca dois conteudos com o mesmo numero; ajuste de candidato nao publicado fica na mesma versao candidata. Sem contador de versao por skill nos consumidores.
7. Validar: `python scripts/validate_standard.py` e `python -m unittest discover -s tests`. Separar VALIDACAO_ESTRUTURAL, CENARIOS_DO_METODO, ACEITE_FUNCIONAL, ACEITE_VISUAL e ATIVACAO_NA_SESSAO, cada um com estado e escopo. Teste de parser, links ou exemplo em prosa nao e teste de modelo; gate escrito em Markdown nao e hook: bloqueio mecanico exige implementacao e ensaio no ambiente.
8. Registrar em `docs/historico-distribuicao.md` o que a versao nova determina. Mudanca de compatibilidade traz instrucao de migracao explicita: consumidor nunca e reescrito em silencio; guardas, dados, infraestrutura e regras locais ficam la; migrar AGENTS protegido exige a autorizacao especifica dele e preservar o texto antes de remover. Segredo nunca entra em skill, template ou Git.
9. Publicar so com autorizacao. Publicado na branch, integrado, instalado no cliente e recarregado na sessao sao estados separados: conferir commit e SHA remoto e declarar pendente o que nao foi comprovado.

## Perguntas ao responsavel
Texto exato, digitado (nao e menu): "Alterar [skill/referencia/modelo/manifesto/AGENTS] do padrao central exige a palavra de autorizacao. Digite 0393."

## Onde documentar
- A propria skill dona da regra e, se extensa, o `references/` dela.
- `docs/historico-distribuicao.md`: o que a versao nova determina.
- Sem nota paralela, certificado ou memoria como fonte.

## O fiscal confere
- Validador e testes sem falha nova [maquina].
- README e os tres manifestos com a mesma versao [maquina].
- Catalogo, indice do templates/AGENTS.md e pasta `skills` com os mesmos nomes [maquina].
- Skill no formato unico: 7 titulos, description "Use quando", tamanho [maquina].
- Nenhum valor de projeto virou regra central; cada regra tem uma dona [leitura].
- Estados publicado/instalado/recarregado declarados sem alegar o que nao foi comprovado [leitura].
- Historico de distribuicao atualizado; migracao descrita se houve quebra [leitura].

## Sem recurso
- Sem hook: rodar a mao os comandos de validacao e colar a saida.
- Sem subagente: reler a lista acima em passada separada e escrever "sem fiscal separado" (`fiscal`).
- Sem menu de opcoes: pedir o 0393 em texto e esperar o responsavel digita-lo.
- Sem permissao de publicar: preparar o candidato local e dizer o que falta; nunca marcar como entregue.