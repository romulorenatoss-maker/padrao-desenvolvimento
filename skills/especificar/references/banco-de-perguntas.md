# Banco de perguntas

Escolher perguntas conforme a [entrevista no chat](detalhes.md#entrevista-no-chat). Estes são temas alternativos. Cada escolha consome uma vaga do mesmo pedido. Não enviar o banco inteiro. Substituir marcadores por termos da operação. Oferecer “Outra resposta”. Os rótulos “Recomendado” dos exemplos só permanecem se o pedido ou uma referência verificada der fundamento à opção.

## Possibilidades para qualquer criação

- P1 “O que você precisa resolver em [local]?” Ver [resultado] / Também realizar [ação que leva ao resultado].
- P2 “Como quer ver [informação]?” Resumo na lista atual / Detalhes no modal de [nome] / Tela completa com [diferença útil].
- P3 “Qual caminho prefere para [tarefa]?” Aproveitar [comando atual] / Alterar [comando] para [novo efeito] / Criar [ação distinta] porque [diferença]. Eliminar opções equivalentes.
- P4 “O que [verbo] deve fazer de fato?” Alterar apenas [registro] / Também enviar a [módulo] e mostrar [resultado]. Declarar o que existe e o que precisa ser desenvolvido.
- P5 “Se [falha concreta], como a pessoa continua?” Manter [edição] e mostrar a causa / Registrar pendência em [local autorizado].

## Tipo de tela quando houver dúvida

- T1 "Pedido N: [resumo]. Que tipo de tela e esta?" Opcoes: [tipo da referencia mais parecida], igual a [tela ref] (Recomendado) / [outro tipo do catalogo] / Nao e tela: e regra ou dado / Outra: descreva.

## Onde entra

- O1 "Isto entra onde?" Opcoes: Dentro de [tela que ja existe, achada no preparo] (Recomendado): sem item novo no menu / Tela nova no menu de [modulo] / Outro: diga.

## Tela com lista

- L1 "De onde vem as linhas desta lista?" Opcoes: De [tabela/tela dona que ja existe] (Recomendado): so mostra, nao cria dado novo / Cadastro novo desta tela: cria tabela / Mistura das duas: descreva.
- L2 "Colunas: [A, B, C], como em [ref]. Faco igual?" Opcoes: Igual (Recomendado) / Igual, tirando: diga / Outras: descreva.
- L3 "Filtros: busca e [periodo, situacao], como em [ref]?" Opcoes: Igual (Recomendado) / So a busca / Outros: descreva.
- L4 "O que a pessoa faz em cada linha?" Opcoes: So abrir para ver (Recomendado) / Abrir e editar / Editar e tambem excluir ou cancelar.
- L5 "Excluir aqui e o que?" Opcoes: Nao tem excluir (Recomendado) / Desativar, fica guardado / Apagar de vez, com senha.
- L6 "Quem ve esta tela?" Opcoes: Mesmos perfis de [ref] (Recomendado) / So o gestor / Outro: diga quem.
- L7 "A tela [X] vai mostrar a lista [Y]. Quanto dela precisa aparecer ao abrir?" Opcoes: So a primeira pagina, 50 linhas (Recomendado) / So depois de filtrar / Tudo de uma vez, so se nunca passar de ~200 linhas. Limites: `leveza`.

## Ficha ou modal de cadastro

- M1 "Campos: [lista tirada do documento dono]. Algum sobra ou falta?" Opcoes: Esta certo (Recomendado) / Tirar: diga / Falta: diga.
- M2 "Quais sao obrigatorios para salvar?" Opcoes: [os da ref] (Recomendado) / So o nome / Outros: diga.
- M3 "Ao salvar, o que mais acontece alem de gravar?" Opcoes: Nada, so grava (Recomendado) / Gera [lancamento, movimento de estoque, tarefa] em [modulo] / Avisa alguem: diga quem.
- M4 "Depois de salvo, pode editar?" Opcoes: Pode, com rastro (Recomendado) / So enquanto estiver [situacao] / Nao pode; so cancelar e refazer.
- M5 "Cancelar depois de salvo desfaz o que?" Opcoes: So este registro (Recomendado) / Tambem o que ele gerou em [modulo] / Nao tem cancelar.
- M6 "Abre como?" Opcoes: Modal por cima da lista, como [ref] (Recomendado) / Tela inteira com abas.

## Aba

- A1 "Esta aba mostra o que, da mesma [entidade]?" Opcoes: [entendimento em uma frase] (Recomendado) / Outra coisa: descreva.
- A2 "A aba so mostra ou tambem lanca?" Opcoes: So mostra o que vem de [modulo dono] (Recomendado) / Lanca aqui mesmo.
- A3 "Tem regra propria que precisa de engrenagem?" Opcoes: Nao, sem engrenagem (Recomendado) / Sim: diga qual regra.
- A4 "Quem ve a aba?" Opcoes: Quem ja ve a tela (Recomendado) / Permissao separada.

## Relatorio

- R1 "Que pergunta este relatorio responde?" Opcoes: [entendimento em uma frase] (Recomendado) / Outra: descreva.
- R2 “Como agrupar os resultados?” Por [X] como em [ref] / Por [Y]. Período indefinido é outra decisão.
- R3 "Os numeros vem de onde?" Opcoes: Do que ja esta lancado em [modulo] (Recomendado) / Precisa de dado que ainda nao e lancado: diga qual.
- R4 "Precisa exportar?" Opcoes: So ver na tela (Recomendado) / Exportar o filtrado, como nas listas.
- R5 "Clicar num numero abre os lancamentos dele?" Opcoes: Sim, leva a lista de origem (Recomendado) / Nao precisa.

## Fluxo entre modulos

- F1 "Em que momento [modulo A] avisa [modulo B]?" Opcoes: Ao [confirmar] (Recomendado) / Ao salvar / So quando alguem mandar.
- F2 "O que nasce em [B]?" Opcoes: [registro] com situacao [a conferir], como em [ref] (Recomendado) / Outro: descreva.
- F3 "Se desfizer em [A], o que acontece em [B]?" Opcoes: Desfaz junto, se ainda nao foi [pago/conferido] (Recomendado) / Trava: primeiro desfaz em [B] / Fica e alguem resolve a mao.
- F4 "Quem pode disparar?" Opcoes: Quem ja faz [acao] em [A] (Recomendado) / Permissao nova.
- F5 "Se [B] recusar, o que a pessoa ve?" Opcoes: Aviso dizendo o que falta e onde resolver (Recomendado) / Segue e fica pendente em [B].

## Regra de negocio

- N1 "A regra e esta: SE [gatilho] ENTAO [efeito]. Entendi certo?" Opcoes: Certo (Recomendado) / Ajustar: descreva.
- N2 "Vale para quem?" Opcoes: Todos (Recomendado) / So [tipo de cliente, item ou empresa] / Configuravel na engrenagem.
- N3 "Vale a partir de quando?" Opcoes: So o que for lancado de hoje em diante (Recomendado) / Recalcula o que ja existe.
- N4 "Tem excecao?" Opcoes: Nao tem (Recomendado) / Gestor libera com senha / Outra: descreva.
- N5 "Quando a regra barrar alguem, o que acontece?" Opcoes: Recusa e diz o que falta (Recomendado) / Deixa passar com alerta.

## Configuracao (engrenagem)

- C1 "Isto muda de empresa para empresa, ou e fixo?" Opcoes: Fixo, sem engrenagem (Recomendado) / Configuravel: cria engrenagem na aba.
- C2 "Qual o valor inicial?" Opcoes: [o da referencia ou da regra atual] (Recomendado) / Outro: diga.
- C3 "Mudar a configuracao afeta o que ja foi lancado?" Opcoes: Nao, so o novo (Recomendado) / Sim, recalcula.
- C4 "Quem pode mudar?" Opcoes: So o gestor (Recomendado) / Quem ja acessa a tela.

## Intencao desconhecida (item existente sem explicacao)

- I1 "Qual tarefa [item] precisa resolver?" Opcoes: [o que o codigo indica, dito como deducao] / Nao serve mais: pode sair / Outra: descreva. Sem "(Recomendado)": deducao nao e decisao.

## Offline e app

As perguntas X1 a X5, a arvore de tecnologia e o que o resumo cita sao da skill `offline-app` ("Perguntas do offline e arvore de decisao" no detalhe dela). Usar apenas lacunas aplicáveis dentro do mesmo limite da entrevista.

## Corte e resumo

Texto exato na skill `especificar`, secao "Perguntas ao responsavel".
