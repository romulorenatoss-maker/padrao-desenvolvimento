---
name: seguranca
description: Use na triagem das superficies de toda tela criada, alterada ou revisada, inclusive funcoes preservadas; tambem quando a tarefa toca autenticacao, autorizacao, sessao, entrada, banco, upload, segredo, integracao, permissao, escopo, dados sensiveis ou efeitos financeiros/criticos.
---

# Seguranca

Seguranca deve existir no runtime, nao apenas na documentacao.

Conforme o caso, verifique: autenticacao central; autorizacao no servidor; permissao especifica; escopo por objeto/tenant/empresa; negacao por padrao; validacao de entrada; SQL parametrizado; saida contextual; CSRF quando pertinente; segredo fora do codigo; upload restrito; integracao com privilegio minimo; auditoria sem vazamento; transacao, unicidade, idempotencia e concorrencia.

Ocultar interface nao protege endpoint. Identificador vindo do cliente nao comprova propriedade. Cache nao cria autorizacao. Nao desligue RLS, autenticacao, constraints, hooks ou protecoes legitimas para fazer teste passar.

Permissao nova nao implica concessao automatica. Mudanca destrutiva exige identificacao do conjunto, dependencias, recuperacao e autorizacao especifica.

Teste proporcionalmente tanto o caminho permitido quanto a recusa relevante quando a garantia de acesso mudou.

Nunca exponha segredos em resposta, commit, log ou documentacao.

Reutilizar controles centrais por referencia; nao repetir politica generica em cada modulo. Campo do cliente nao comprova permissao, empresa, preco, credito, saldo ou MFA.

Dados compartilhados nao ampliam acesso entre empresas, papeis ou finalidades. Validar escopo na leitura/escrita pelo contrato; avaliar constraints de identidade/empresa e RLS/grants pertinentes. Conta de servico privilegiada nao dispensa verificacao no backend. Retirada/anonimizacao/expurgo exige politica, autorizacao, auditoria e corrida concorrente verificadas; nao registrar telefones, mensagens ou segredos em evidencias publicas. Fonte: [retirada segura](../../references/DADOS.md#retirada-segura-de-dados-e-modulos).

## Triagem de seguranca da tela inteira

Em cada passagem por tela/funcao, aplicar a [cobertura integral por dominio](../analisar/SKILL.md#cobertura-integral-da-tela-por-dominio) a todas as capacidades inventariadas, inclusive preexistentes fora do diff. Identificar entradas/saidas, dados, identidades/empresas, acoes e contratos reais ou previstos; triar os controles pertinentes e os [oito riscos](../../references/SEGURANCA.md#auditoria-dirigida--oito-riscos), agrupando somente condicoes equivalentes e nomeando os locais. Pedido visual nao dispensa essa triagem.

Registrar aplicabilidade/motivo, controle encontrado ou faltante, fonte/revisao e evidencia/limite no dono existente. No prototipo, distinguir protecao local exercitada e obrigacao real pendente: simulacao nao comprova servidor seguro; ausencia de backend/acesso nao torna o requisito nao aplicavel. Reutilizar prova valida; aprofundar e testar conforme efeito, risco ou lacuna, sem executar todas as suites novamente por rotina. Achados e propostas seguem a cobertura central; consulta/triagem nao autoriza teste invasivo, leitura de segredo, alteracao de permissao/dados ou ampliacao da escrita.

## Observabilidade compatível e sem vazamento

Operacoes oficiais precisam de evidencia operacional proporcional ao risco: resultado/erro sanitizado, duracao quando pertinente, correlation_id e identidade autorizada de modulo/entidade/usuario/tenant. Reutilizar logs/auditoria existentes; conectar navegador -> action -> service -> repository/API quando o fluxo justificar, sem gravar automaticamente payload, conversa, token ou dado pessoal. Auditoria de negocio e telemetria de diagnostico tem finalidades e retencoes distintas.

Definir no perfil local como coletar, consultar e alertar falhas relevantes; OpenTelemetry e uma opcao de instrumentacao/exportacao, nao armazena nem visualiza os dados sozinho. Sentry, Datadog e New Relic sao alternativas a avaliar por necessidade, suporte da stack, custo, privacidade e infraestrutura; nao instalar os tres nem duplicar instrumentacao por rotina. Usar apenas SDKs/endpoints e configuracoes autorizados e compativeis, credenciais no backend/gestor seguro. Disponibilidade, erros, latencia e falhas de integracao entram conforme o escopo real; sem alertas que ninguem recebe ou indicadores ficticios.

Configuracao exige alcance/aprovacao pertinentes para conta, gasto, envio/retencao de dados e ambiente; citar ferramenta na skill nao a instala. Preferir a menor instrumentacao que permita reproduzir/localizar a falha. Falha do exportador nao pode derrubar operacao nem levar segredo ao log; verificar sucesso, falha, sanitizacao e custo/limites pertinentes antes de declarar observabilidade ativa. Perfil e estado ficam no documento/processo dono segundo `documentacao`.

## Auditoria solicitada

Invocacao de conversa: `$seguranca Audite o recorte <modulo/cadeia> em <ambiente autorizado>, sem alterar codigo, dados ou permissoes.` E pedido ao agente, nao comando de terminal/scanner nem prova de plugin ativo. Sem recorte claro, localizar entradas/donos e resolver somente a lacuna indispensavel; nao presumir auditoria global ou pentest.

Aplicar [oito riscos e evidencias](../../references/SEGURANCA.md#auditoria-dirigida--oito-riscos): XSS, API exposta, segredos, banco/RLS/grants, SQL injection, rate limit, prompt injection e supply chain/pacote inventado. A referencia e fonte dona; seguir os riscos do efeito real, com controles reutilizados e testes proporcionais. Nenhuma auditoria abre .env/backup/chaves ou autoriza ataque de producao, brute force, SQL mutante ou instalacao.

Entregar achados COMPROVADO/SUSPEITA/NAO_VERIFICADO/NAO_SE_APLICA com local/DNA, efeito, evidencia sanitizada e ajuste minimo proposto. Separar fonte, runtime e aplicacao ativa; codigo ou declaracao nao certifica protecao aplicada. Registrar no dono existente conforme documentacao, preservar escopo PROTOTIPO/REAL e fiscal/guardas de verificar. Correcao fora do alcance continua dependente de autorizacao.
