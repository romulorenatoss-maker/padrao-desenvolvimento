# Instalacao, atualizacao e migracao local

A entrada e o catalogo de diretrizes ficam no [README.md](README.md). Nao copiar a lista de skills para este arquivo ou para AGENTS locais. A conta usada pelo cliente precisa de leitura no repositorio privado oficial. Executar instalacao apenas no ambiente/escopo autorizado, sem imprimir credenciais.

## Verificar antes de executar
Identificar Claude Code/Codex e superficie (terminal, IDE, desktop, cloud), versao e comandos suportados, instalacao existente e escopo. Configuracao local nao comprova instalacao no cloud. Confirmar identidade, protecoes e trabalho pendente do projeto. Nao instalar outro plugin, remover Figma ou alterar permissoes por este procedimento.

Resolver o README e templates da mesma revisao oficial indicada pelo AGENTS. O sumario informa quais skills existem e quando carregar cada uma. Instalar/habilitar o pacote necessario e confirmar descoberta nominal; ler integralmente so as skills pertinentes. Sem modo suportado, indicar o impedimento, nao inventar flags, editar cache interno ou dizer que carregou.

## Claude Code — comandos no terminal
Primeira instalacao, se o marketplace/plugin nao existir:
```sh
claude plugin marketplace add romulorenatoss-maker/padrao-desenvolvimento
claude plugin install padrao-desenvolvimento@padrao-desenvolvimento
```
Ja instalado:
```sh
claude plugin marketplace update padrao-desenvolvimento
claude plugin update padrao-desenvolvimento@padrao-desenvolvimento
claude plugin list
```
Confirmar escopo com a listagem; usar `--scope` correto se a versao instalada exigir. Nao forcar, aceitar comandos de instalacao adicionais ou conceder permissoes amplas sem revisar.

Na conversa aberta, quando suportado:
```text
/reload-plugins
```
Verificar resumo de carga, erros, versao e skills descobertas. Em interfaces que exigem que o usuario digite esse comando diretamente, informa-lo; nao alegar recarga feita por ferramenta. Se falhar/nao houver suporte, usar nova sessao conforme o cliente, sem prometer hot reload universal. A documentacao oficial descreve recarga em interfaces nao interativas compativeis, mas as ferramentas MCP podem depender de nova sessao.

Ponytail, apenas se ausente e autorizado:
```sh
claude plugin marketplace add DietrichGebert/ponytail
claude plugin install ponytail@ponytail
```
Confirmar modo full e hooks pelo mecanismo suportado. Nao ativar ultra nem confiar indiscriminadamente em hooks.

Design usa a [base comum de interface](skills/interface/references/design-base.md) e os [MCPs/adaptadores](skills/interface/references/design-fontes-mcp.md) distribuidos no mesmo pacote para Claude e Codex. O metodo de consulta, pesquisa, qualidade e reutilizacao e obrigatorio; autenticar e comprovar as ferramentas em cada superficie antes de alegar uso. O pacote inclui definicoes de conexao para getdesign.md, 21st.dev e MotionSites, sem chaves e sem permissao automatica de escrita externa.

Frontend-design e UI Design Review/UXKIN ja instalados podem complementar o processo conforme [interface](skills/interface/references/detalhes.md#plugins-de-design-na-construcao-e-revisao). Nao instalar upstreams duplicados para obter conhecimento ja incluido; falta de plugin exclusivo nao elimina a base ou a revisao obrigatoria. Figma, code-map e outros recursos permanecem condicionados a pertinencia/disponibilidade e ao alcance autorizado.

## Codex — marketplace e instalacao na superficie correta
Comandos do catalogo documentados; executar somente os disponiveis no cliente:
```sh
codex plugin marketplace list
codex plugin marketplace add romulorenatoss-maker/padrao-desenvolvimento --ref main
codex plugin marketplace upgrade padrao-desenvolvimento
```
Adicionar somente se ausente; atualizar somente o catalogo existente. Instalar/atualizar/habilitar o plugin pelo gerenciador suportado da superficie. `codex plugin add` nao e pressuposto universal: so usa-lo se o `--help` local o comprovar e explicar o escopo. Atualizar o marketplace sozinho nao confirma instalacao nem carga da conversa.

Para Ponytail ausente, cadastrar `DietrichGebert/ponytail` pelo mesmo mecanismo e instalar o plugin pelo gerenciador suportado. Revisar hooks, quando existirem, no mecanismo do cliente. Confirmar full e disponibilidade; nao prometer que recurso local aparece numa sessao cloud.

A sessao deve comprovar a redescoberta. Se nao suportar recarga, reiniciar/abrir nova sessao pelo mecanismo adequado; preservar contexto no dono documental, nao gerar memoria paralela. Configurar plugin nao delega geracao de codigo.

## Depois de instalar ou atualizar

1. Comparar as versoes: a instalada (listagem do cliente) com a `Versao` do [README.md](README.md) na ref oficial. Diferentes: dizer "achei uma versao diferente do padrao (instalada X, oficial Y)", atualizar pelos comandos desta pagina em todos os escopos instalados e recarregar; so no inicio da execucao, nunca no meio de um lote.
2. Abrir a skill atualizar-versao: ela compara o que a versao antiga dizia com a nova e pergunta "A versao nova determina [X e Y]. Padronizo agora?" com as opcoes Padronizar agora (Recomendado), Fichas por modulo na fila e Manter por enquanto. Nada do projeto e alterado ou apagado antes da resposta.
3. Projeto sem AGENTS feito pelo modelo: abrir a skill iniciar-projeto.

No Codex e em qualquer cliente sem hook, subagente ou menu de opcoes, vale a secao "Sem recurso" de cada skill.

## Adoção do roteiro

Ao comparar o [modelo](templates/AGENTS.md) com a entrada local, preservar a entrevista e o bloco “Roteiro do pedido ao atendimento”. Seguir as proteções da migração. Após recarregar, ensaiar os [caminhos por pedido](skills/analisar/references/detalhes.md#roteiro-do-pedido-ao-atendimento) com uma consulta, uma alteração e um rascunho, sem publicar ou enviar. Confirmar que a alteração ainda percorre as nove validações técnicas. O pacote não ativa canais, cobranças ou atendimento contínuo.

## Migracao 2.0.0

O AGENTS do projeto passa a ser identidade mais indice: a tabela "Vai fazer, Abra a skill, Depois" do [modelo](templates/AGENTS.md) e copiada inteira e a primeira linha manda toda mensagem do responsavel para a fila. Fila e aceite, pecas e tipos de tela, medicao e mapa visual da tela, prototipo local, fiscal, Git, concorrencia entre IAs, delegacao entre agentes, molde de modulo, banco, mapa de linhas, regra leve e offline ganharam skill propria; o de/para completo esta no [README.md](README.md), bloco "Migracao 2.0.0". Nomes antigos continuam existindo com o assunto titular; nao usar ancora de skill antiga como comando.

Ao atualizar um projeto ja adotado: terminar os lotes abertos na versao fixada; atualizar o plugin; comparar e perguntar (secao acima); com "Fichas por modulo", cada diferenca vira ficha na fila do projeto, sem editar o projeto. Trocar o AGENTS local pelo modelo novo e alteracao protegida: preservar as regras locais nos donos documentais, apresentar o diff e aguardar a autorizacao especifica. Filas antigas (perguntas por modulo, pasta temporaria) viram fichas pelo de/para da skill da fila; nenhum item aberto se perde.

## Primeiro uso pelo AGENTS

Ao receber pedido de instalar/adotar via AGENTS, confirme versao e sessao ativa acima; depois siga o [setup verificavel pos-instalacao](skills/iniciar-projeto/references/detalhes.md#setup-verificavel-pos-instalacao). Instalacao nao migra estrutura, DNA, documentos nem telas automaticamente.

## AGENTS local e CLAUDE ponte
A skill dona e iniciar-projeto, indicada no catalogo central. Buscar [templates/AGENTS.md](templates/AGENTS.md), nunca copiar o AGENTS da raiz deste repositorio. Ler TODO o contrato atual, identificar protecoes e apresentar o diff de migracao. Preencher dados comprovados e remover campos opcionais nao aplicaveis; nao salvar placeholders.

Se AGENTS estiver protegido por 0393, a migracao fica pendente ate autorizacao especifica. Mencao da senha nesta documentacao nao autoriza. Antes de retirar regras locais, preservar seu conteudo em destinos canonicos validos e apontados; nao enfraquecer guardas para caber no template. Nao sobrescrever alteracoes de outro executor. Sem autorizacao, e permitido analisar/atualizar o plugin dentro do escopo autorizado, nao mudar o contrato protegido.

Quando requerido no projeto com Claude Code, criar CLAUDE.md ausente a partir de [templates/CLAUDE.md](templates/CLAUDE.md), contendo somente @AGENTS.md. Existente: preservar e reconciliar, nunca copiar regras globais ou usar /init para gerar um contrato concorrente. Claude moderno pode ler AGENTS diretamente; a ponte explicita continua o modelo portatil adotado pelo padrao quando CLAUDE for requerido.

## Recursos importados na distribuicao

A distribuicao inclui o pacote completo de movimento registrado no catalogo central, com revisao de origem e licenca dentro da pasta da skill. Atualizar o plugin completo instala tambem seus workflows/referencias; nao copiar SKILL.md avulso, nao instalar o pacote upstream separadamente nem executar instaladores de dependencias por exemplos. Na nova sessao, conferir a descoberta nominal e versao; sessao aberta termina o lote antes da migracao.

A skill `interface` inclui o [acervo de design](skills/interface/references/design-base.md), seu indice e inventario de arquivos com origem/licenca/revisao/hash. As copias `.source.txt` e bases CSV/JSON sao referencias passivas, nao outras skills ativas nem executaveis. Consultar o recorte necessario; nao copiar o acervo inteiro para os projetos consumidores. Guardar padroes escolhidos no catalogo visual local, compartilhado pelos dois clientes.

`mcp.json` distribui os servidores no formato portatil; `.mcp.json` atende Claude e compatibilidade Codex. O validador confere paridade com o inventario. Registrar conexao existente para evitar duplicidade, concluir OAuth no cliente real e comprovar uma consulta somente leitura. Atualizar o pacote nao autentica contas, compra acesso, transfere sessoes nem comprova recarga. Os instaladores legados continuam somente leitura; esta evolucao nao os transforma em instaladores de MCP.

## Leitura direta nao e ativacao
Arquivos acessiveis podem orientar analise/bootstrap, registrando fonte e revisao. Isso nao ativa plugin nem hooks. Nao instalar copia avulsa de SKILL.md: quebra referencias relativas e cria fontes concorrentes. A construcao de produto permanece sujeita a disponibilidade exigida no projeto. Fontes indisponiveis nao podem ser inventadas.

## Instaladores legados
Em 1.5.0, `install/install.ps1` e `install/install.sh` tornam-se verificadores somente leitura. Eles NAO copiam skills avulsas nem criam AGENTS com placeholders, e recusam flags antigas de escrita. Usar os comandos nativos acima para o pacote completo e a skill de bootstrap para a migracao revisada. A mudanca evita sobrescrita silenciosa e preserva references/README junto do plugin. Nenhum script aqui concede 0393 automaticamente.

## Validar a fonte
Com Python 3.10+: `python3 scripts/validate_standard.py` e `python3 -m unittest discover -s tests -v`. Em Windows, usar `python` quando apropriado. Isso verifica distribuicao, nao instalacao na conta, padronizacao de telas nem bloqueio universal de arquivos.

## Fontes oficiais dos mecanismos
- OpenAI, empacotamento e marketplaces: https://developers.openai.com/plugins/build/plugins
- Claude Code, comandos de plugins/recarga: https://code.claude.com/docs/en/plugins/cli-reference
- Claude Code, CLAUDE.md/AGENTS.md e imports: https://code.claude.com/docs/en/memory
- Ponytail: https://github.com/DietrichGebert/ponytail
