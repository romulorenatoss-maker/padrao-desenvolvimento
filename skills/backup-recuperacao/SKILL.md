---
name: backup-recuperacao
description: Use quando for conferir se ha backup ativo, montar copia independente, restaurar o sistema ou subir nova instancia, inclusive depois de queda, corrupcao ou invasao.
---

# Backup e recuperacao

Metodo dono de copia independente, restauracao e virada de instancia. Nao prometer portabilidade universal, ausencia de virus ou perda zero sem evidencia. Detalhe completo: [procedimento](references/procedimento.md) (cada passo aponta a secao de mesmo nome).

## Quando usar

- "Tem backup?" / "O backup esta rodando?"
- "Quero uma copia fora do Render/Supabase."
- "Restaura o sistema." / "Sobe tudo em outro servidor ou outro Supabase."
- "O sistema caiu / foi invadido / os dados foram alterados."

## Consulte antes

- `analisar` (entrada, identidade, ambiente e autorizacao).
- `seguranca` (segredos, acesso minimo, incidente).
- `docker-portabilidade` (so se o pedido for pacote Docker transportavel; esta skill segue dona de copia, corte e virada).
- Documentos locais de deployment, backup e reconstrucao, e `.env.example` do projeto (o projeto declara os donos no AGENTS.md ou no sumario; ex.: Mixupa em docs/SUMARIO.md).
- `references/procedimento.md`.

## Passos

1. Na entrada de tarefa em projeto com dados persistentes: conferir so em leitura se ha copia independente ativa e recente (ultima execucao concluida e recebida no destino); registrar ATIVO_COMPROVADO, INATIVO ou NAO_VERIFICADO com horario e motivo; sem comprovacao, avisar uma vez "Backup nao esta ativo/comprovado: <motivo>" e seguir sem abrir restauracao. Ver `## Verificacao curta na entrada`.
2. Setup progressivo: ler perfis existentes, separar tres destinos (aplicacao, banco/identidade/arquivos, copia independente), perguntar uma decisao por vez, plano com custos antes de recurso pago. Ver `## 1. Setup progressivo e destinos`.
3. Usar o mesmo motor `BACKUP -> RESTAURADOR -> BACKUP` ja existente; falha mantem recuperacao pendente sem apagar o ultimo ponto confiavel. Ver `## 2. Mesmo motor: BACKUP e RESTAURADOR`.
4. Instancia nova: destino isolado, bloquear escritores, drenar, copia final, restaurar, conferir e so entao cortar (DNS/callbacks) e voltar a BACKUP na nova origem; origem fora do ar usa o ultimo ponto confiavel, informando idade e intervalo perdido. Ver `## 3. Instancia nova, pausa e corte final`.
5. Corrupcao ou invasao: isolar, preservar evidencias, escolher ponto anterior com fonte e horario, tratar o recuperado como dado nao confiavel, corrigir a causa com `construir`, classificar APROVADO_NOS_CONTROLES_EXECUTADOS, QUARENTENA ou INCONCLUSIVO. Ver `## 4. Corrupcao ou invasao`.
6. Fechar com `verificar`: ensaio em instancia isolada, confronto por entidade e arquivo, relatorio sanitizado, aceite do administrador maximo antes de liberar; estados PREVISTO, PREPARADO, BACKUP_VERIFICADO, RESTAURACAO_TESTADA, INSTANCIA_LIBERADA. Ver `## 5. Verificacao, relatorio e liberacao`.

## Perguntas ao responsavel

Uma por vez, so quando a resposta nao estiver documentada.

1. "Onde fica a copia independente?"
   - Armazenamento externo cifrado em outro provedor (Recomendado): sobrevive a perda do Render e do Supabase.
   - Pasta Docker em servidor proprio: copia fiel, depende do seu servidor.
   - Outra: descreva.
2. "Onde restaurar a aplicacao e onde restaurar os dados?" (so se ausente)
   - Mesmos provedores atuais, em projeto novo (Recomendado): menor mudanca.
   - Servidor Docker com banco proprio: mais controle, exige ensaio.
   - Outra: descreva.
3. "Quando fazer o corte final?"
   - Em janela combinada, com o sistema em manutencao (Recomendado): nenhuma gravacao se perde.
   - Agora, com a origem pausada: mais rapido, o sistema fica parado.
   - Outra: descreva.
4. "O ensaio passou. Libero a nova instancia?"
   - Sim, mudar DNS e retomar envios (Recomendado): a nova origem passa a ser a oficial.
   - Nao, manter em teste: nada muda para os usuarios.
   - Outra: descreva.

## Onde documentar

- Perfil, comandos e destinos vigentes: documentos locais de deployment/backup/reconstrucao ja existentes (ver `documentacao`); nao criar manual por execucao.
- Evidencias e relatorio sanitizado: issue, PR ou commit da tarefa.
- Lacuna de backup: pendencia local existente, sem duplicar nota.
- Segredos: nunca no Git; so nomes de variaveis no `.env.example`.

## O fiscal confere

- [leitura] Ha evidencia de copia recente, independente e recebida no destino (agendador ou container rodando nao bastam).
- [leitura] A restauracao foi ensaiada em instancia isolada, com dados, arquivos, permissoes, login e integracoes usados.
- [leitura] Nenhum segredo, dump ou copia no Git nem no relatorio.
- [leitura] O corte so ocorreu com escritores parados e autorizacao; a origem antiga foi preservada.

## Sem recurso

- Sem hook: executar o passo 1 manualmente na entrada e registrar o estado na resposta.
- Sem subagente: fazer os passos em sequencia; o fiscal vira releitura do relatorio contra os itens acima.
- Sem menu de opcoes: usar opcoes numeradas (1, 2, 3 e "Outra: descreva") e esperar o numero.