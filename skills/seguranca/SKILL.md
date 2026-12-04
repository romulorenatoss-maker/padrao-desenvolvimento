---
name: seguranca
description: "Use quando a tarefa tocar permissao, login, sessao, entrada de dados, upload, segredo, integracao, log ou qualquer tela trabalhada: conferir que o servidor autoriza e que nada vaza."
---

# Seguranca

## Quando usar
- "Quem pode ver isto?", "da acesso a fulano", "so o financeiro entra".
- Botao, aba, engrenagem, tela ou API nova; campo enviado pelo cliente; upload; chave ou token; integracao externa; log ou telemetria.
- Toda passagem por tela, inclusive pedido so visual e funcoes preservadas fora do diff.
- "Audite a seguranca de X".

## Consulte antes
- `../../references/SEGURANCA.md`: os oito riscos, evidencia e fontes OWASP.
- Manifesto de permissoes do modulo (o projeto declara o caminho) e PROTECOES_LOCAIS do AGENTS.
- `molde-de-modulo` (cadeia com travas) e `banco-de-dados` (dados, RLS; frontend nao decide autoridade).
- Cobertura por dominio da tela: secao "Cobertura integral da tela por dominio" de `analisar`.

## Passos
1. Passou por tela (mesmo pedido so visual: ele nao dispensa a triagem): listar as superficies da TELA INTEIRA por capacidade (entradas, saidas, dados, identidades/empresas, acoes, contratos), inclusive as preexistentes fora do diff. Agrupar so condicoes equivalentes e nomear os locais. Gravar no documento da tela: aplicabilidade/motivo, controle achado ou faltante, fonte e limite. No prototipo, separar protecao local exercitada de obrigacao real pendente: ausencia de backend nao torna o requisito nao aplicavel e simulacao nao prova servidor seguro. A triagem nao autoriza teste invasivo, leitura de segredo, mudanca de permissao/dados nem ampliar a escrita.
2. Tela, aba, engrenagem ou botao novo: permissao propria. API e efeitos oficiais exigem autenticacao/autorizacao no servidor; esconder botao nao protege. Entrada offline segue o [contrato local](../desempenho-mobile/references/offline-atualizacao.md#autenticacao-e-autorizacao-sem-internet), sem depender de token remoto valido. Sem permissao explicita, negar a capacidade.
3. Entrada de dados: validar no servidor; reler a empresa do registro no banco e ignorar a do POST; preco, credito, saldo, MFA e propriedade vindos do cliente nao valem. SQL parametrizado (identificador dinamico so por allowlist); saida codificada conforme o contexto; CSRF onde houver sessao; transacao, unicidade e idempotencia onde houver concorrencia. Cache e conta de servico privilegiada nao dispensam a verificacao no backend. Dado compartilhado nao amplia acesso entre empresas, papeis ou finalidades.
4. Segredo, chave ou token: nunca em codigo, log, prompt, resposta, documento ou Git; nunca abrir `.env` nem backup privado. Suspeita: registrar so local e tipo.
5. Upload: tipo, tamanho e destino restritos. Integracao: privilegio minimo, credencial no backend ou gestor seguro. Nao desligar RLS, autenticacao, constraints ou hooks para o teste passar.
6. Permissao nova ou pedido de acesso: nao conceder sozinho; fazer a pergunta abaixo. Mudanca destrutiva exige conjunto afetado, dependencias, recuperacao e autorizacao especifica; retirada, anonimizacao ou expurgo exige politica, auditoria e teste de concorrencia (`../../references/DADOS.md`, "Retirada segura de dados e modulos").
7. Operacao oficial: log com resultado/erro sanitizado, `correlation_id` e identidade de modulo/entidade/usuario/empresa, sem payload, conversa, token ou dado pessoal; ligar navegador, action, service e repository/API quando o fluxo justificar; reutilizar a auditoria existente (auditoria de negocio e telemetria de diagnostico tem finalidade e retencao distintas). Telemetria nova (OpenTelemetry, Sentry etc.) so com alcance, conta, gasto, envio/retencao de dados e ambiente aprovados, a menor que localize a falha; citar a ferramenta nao a instala, e nao instalar varias. Sem alerta que ninguem recebe nem indicador ficticio; falha do exportador nao derruba a operacao nem leva segredo ao log. So declarar observabilidade ativa depois de provar sucesso, falha, sanitizacao e custo/limites.
8. Fechamento: provar um caso permitido e um negado (URL direta, troca de ID, troca de empresa), sempre; reutilizar prova valida em vez de rodar todas as suites; fechar por `verificar`.
9. Auditoria pedida (ex.: "Audite o recorte X em Y, sem alterar codigo, dados ou permissoes"): e pedido ao agente, nao comando de scanner nem prova de plugin ativo; nao presumir auditoria global nem pentest; preservar escopo PROTOTIPO/REAL e os fiscais de `verificar`. So leitura, ambiente local ou fixture; aplicar os oito riscos de `../../references/SEGURANCA.md`. Sem recorte claro, resolver so a lacuna indispensavel. Nunca atacar producao, forcar senha, usar token achado, rodar SQL mutante nem instalar ferramenta. Saida: achados COMPROVADO, SUSPEITA, NAO_VERIFICADO ou NAO_SE_APLICA com local, efeito, evidencia sanitizada e ajuste minimo; separar fonte, runtime e aplicacao ativa. Corrigir fora do alcance pede autorizacao.

## Perguntas ao responsavel
"[Pessoa/perfil] passa a poder [acao] em [tela]. Confirmo?"
1. Nao conceder agora (Recomendado): a permissao fica criada e ninguem a recebe.
2. Conceder a [perfil]: o perfil passa a ter o acesso, com registro.
3. Outra: descreva.

## Onde documentar
- Permissao: manifesto de permissoes do modulo e documento da tela.
- Triagem, achados e controles: documento de seguranca do modulo, no dono existente (`documentacao`).
- Perfil de observabilidade: documento ou processo dono do modulo.

## O fiscal confere
- Botao, aba ou engrenagem novo tem codigo proprio e a action recusa no servidor. [leitura]
- Contrato novo consta no manifesto de permissoes. (guarda do projeto; sem ela, leitura) [maquina*]
- Caso permitido e caso negado exercitados. [leitura]
- Entrada validada no servidor, SQL parametrizado, empresa relida do banco. [leitura]
- Nenhum segredo no diff, no log ou no documento. [leitura]
- Triagem da tela inteira registrada. [leitura]
- Observabilidade so declarada ativa com prova. [leitura]

## Sem recurso
- Sem hook ou verificador: o fiscal le o diff contra a lista acima e registra o resultado.
- Sem subagente: o fiscal independente fica NAO_EXECUTADO no laudo; nao contar a releitura da mesma sessao como fiscal.
- Sem menu de opcoes: apresentar a pergunta numerada (1, 2, "Outra: descreva") e esperar a resposta.
