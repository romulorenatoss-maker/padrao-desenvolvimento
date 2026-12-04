# Detalhes do molde de modulo

Apoio de `molde-de-modulo`. Parte A: PHP com JavaScript no navegador (arvore, cabecalho, tabela por tipo, cadeias, teste, documentacao, perguntas-modelo). Parte B: script de tela, offline, Dart/Flutter, casca Android, React.

# Parte A - Molde de modulo em PHP com JavaScript no navegador

Formato que o projeto preenche no padrao tecnico (secao "Molde de modulo"). Os caminhos marcados "Exemplo (Mixupa)" mostram a forma; cada projeto declara os seus. Framework com raiz e roteamento proprios mantem a organizacao dele.

## 1. Arvore obrigatoria

Exemplo (Mixupa):

```
app/modules/<modulo>/
  index.php                  devolve id, rotas, menu, permissoes, contratos e manifesto, so com require
  rotas.php                  mapa '/<modulo>/<tela-em-kebab>' => '<tela_em_snake>'
  menu.php                   arvore do menu: rotulo, rota, icone, permissao, abas
  permissoes.php             lista de codigos '<modulo>.<recurso>.<acao>'
  manifesto_permissoes.php   uma linha por tela/aba/botao: estado, onde, motivo
  contratos.php              carrega as classes de contrato
  actions/<assunto>_<verbo>.php
  controller/<Assunto>Controller.php     so quando a tela tem varias entradas
  service/<Assunto>Service.php
  service/<Assunto>Calculo.php           calculo puro, quando houver
  service/<Assunto>Contrato.php          ponte para outro modulo, quando houver
  repository/<Assunto>Repository.php
  views/<tela>.php                       snake_case
  partials/<peca>.php                    so para trecho reutilizado
  js/<tela>[-<parte>].js                 kebab-case
  css/<tela>.css
  jobs/                                  so quando ha rotina

public/index.php                         entrada: despacho de cada acao
database/schema/NNN_<modulo>_<assunto>.sql
database/rollback/NNN_<modulo>_<assunto>.sql        mesmo nome do schema
tests/modulos/<modulo>/<assunto>.<caso>.php
docs/modulos/<modulo>/SUMARIO.md
docs/modulos/<modulo>/telas/<tela>/TELA.md
docs/modulos/<modulo>/cadeias/<assunto>.<verbo>.md
docs/modulos/<modulo>/dados/tabelas/<tabela>.md
docs/modulos/<modulo>/contratos/{fornecidos,consumidos}/<modulo>.<assunto>.<verbo>.md
docs/modulos/<modulo>/seguranca/{permissoes,controles}/<codigo>.md
```

Regras da arvore:
- Pasta so existe com arquivo real; a falta nao e desvio.
- Nomes sem espaco nem acento; slug minusculo com hifen. Proibido: sufixo `v2`, `novo`, `old`, `backup` ou numerado; copia de arquivo por tela; pasta `utils`/`common`/`shared` como deposito; plural novo (`services/` onde ja existe `service/`).
- O exemplo antigo da ARQUITETURA com `repositories/` e `actions/ListarLancamentos.php` nao vale onde o projeto adota este molde: fica `repository/` e `<assunto>_<verbo>`.
- Projeto sem convencao: primeiro procurar o destino existente em [Destinos e nomes](../../../references/ARQUITETURA.md); so entao adotar esta arvore e registra-la no padrao tecnico.

## 2. Cabecalho e identificacao

Todo arquivo de codigo abre com o bloco de identificacao do projeto. Exemplo (Mixupa):

```php
<?php
/**
 * ARQUIVO_ID: arquivo:<caminho relativo ao repositorio>
 * MODULO_DONO: <modulo>
 * DOCUMENTO_CANONICO: docs/modulos/<modulo>/<cadeias/<assunto>.<verbo>.md | telas/<tela>/TELA.md | SUMARIO.md>
 */
/* DNA_ID: <modulo>.<assunto>.<verbo>::<unidade> - descricao */
declare(strict_types=1);
```

- Em script o bloco fica na linha 1; em estilo usa `/* */`.
- Uma identificacao por unidade (classe.metodo, acao, tela, funcao de script, parcial, teste). Nao criar identificacao por linha, div decorativa ou variavel local.
- Cobertura de toda linha e o verificador: `mapa-de-linhas`.

## 3. Tabela por tipo de arquivo

O projeto preenche a coluna "Referencia real" com um arquivo que existe e foi conferido. Exemplo (Mixupa):

| Tipo | Documento dono | Pode conter | Nao pode conter | Referencia real |
|---|---|---|---|---|
| `index.php` do modulo | Sumario | `return [...]` com `require` | Logica | `app/modules/financeiro/index.php` |
| `rotas.php` | Sumario | Mapa caminho -> tela | Rota de gravacao (vai na entrada) | `app/modules/financeiro/rotas.php` |
| `menu.php` | Sumario | Arvore com as abas e permissoes | Segunda lista de abas | `app/modules/financeiro/menu.php` |
| Manifesto de permissoes | Sumario | Codigo, estado, onde, motivo | Codigo marcado como aplicado sem recusa no servidor | `app/modules/financeiro/manifesto_permissoes.php` |
| `contratos.php` | Sumario | Carga das classes de contrato | Regra | `app/modules/financeiro/contratos.php` |
| Acao | Cadeia | Metodo -> CSRF -> sessao -> servico -> resposta `{sucesso, mensagem, dados}`; erro de dominio 422; erro inesperado 500 com log sem dado sensivel | SQL, regra, permissao decidida no cliente | `app/modules/financeiro/actions/saldo_ajustar.php` |
| Controller | Cadeia ou sumario | Classe final; metodos que respondem e encerram | SQL | `app/modules/financeiro/controller/ConfiguracaoEncargosController.php` |
| Servico | Cadeia | Classe final; autoriza no servidor, valida a entrada, abre transacao so se nao houver externa, audita por contrato | SQL; HTML | `app/modules/financeiro/service/SaldoAjusteService.php` |
| Repositorio | Cadeia | Classe final; SQL parametrizado, sempre com o escopo de empresa | Concatenar dado no SQL; ler tabela de outro modulo; HTML | `app/modules/financeiro/repository/SociosRepository.php` |
| Tela (view) | Documento da tela | Preparo minimo, escape em toda saida, dados para o script em bloco JSON | SQL, regra oficial, barra de abas escrita a mao | `app/modules/financeiro/views/socios.php` |
| Parcial | Documento da tela | Trecho reutilizado | O mesmo da tela | `app/modules/financeiro/partials/folha_lote_modal.php` |
| Script de tela | Documento da tela | Escopo fechado, modo estrito; expor nome global so se outro arquivo consome; pecas comuns do sistema | Framework ou build novo; decisao de permissao | `app/modules/financeiro/js/situacao.js` |
| Estilo de tela | Documento da tela | So posicao: grade, largura, ordem | Cor solta; redefinir botao, tabela, modal, selo ou aba; token fora do tema | o tema comum do projeto (`public/assets/css/base.css`) |
| Migration | Documentos de dados | Cabecalho, conferencia, rollback de mesmo nome (formato: `banco-de-dados`) | Aplicar no banco sem ordem | `database/schema/867_tarefas_repetir_dias.sql` |
| Ensaio PHP | Cadeia | So linha de comando, banco isolado, bootstrap comum, assercoes, rollback | Duble proprio das classes do sistema | `tests/modulos/financeiro/acesso.recorte_e_proprios.php` |
| Teste de script | Documento da tela | Assercao estrita, fonte carregada isolada, sem rede | Banco, navegador | `tests/transversais/campos_monetarios.cjs` |

Ordem interna, quando o projeto ainda nao tem referencia real:

| Tipo | Ordem e limites |
|---|---|
| Classe PHP | Abertura, declaracoes/namespace conforme o autoload adotado, imports, classe com o nome do arquivo; contrato publico claro e metodos coesos. |
| Tela PHP | Preparo minimo dos dados recebidos, depois a composicao com as pecas comuns; saidas escapadas. |
| Estilo | Tokens e variantes no dono comum; seletores locais so de composicao (`interface`, `tipos-de-tela`). |
| Teste | Preparo controlado, acao e verificacao de comportamento; nao reproduzir a implementacao so para gerar cobertura. |
| Markdown | Titulo e responsabilidade, regra vigente, vinculos de codigo/contratos/consumidores; sem pergunta aberta nem historico como regra. |

## 4. Cadeias

**Gravacao**

| Elo | Trava obrigatoria | Exemplo (Mixupa) |
|---|---|---|
| Tela | Botao so aparece com a permissao; token anti-CSRF no formulario | `csrf_token` |
| Script de tela | Envia a gravacao com o token; so esconde, nunca autoriza | POST com `csrf_token` |
| Entrada | Sessao iniciada e 401 sem usuario; limite de escrita; troca de senha/segundo fator; funcao ligada; despacho da acao | `public/index.php` |
| Acao | Metodo certo senao 405; CSRF; sessao; erro de dominio 422; erro inesperado 500 com log sem dado sensivel | `Csrf::validar`, `DomainException`, `Throwable` |
| Servico | Autorizar no servidor pelo codigo da permissao | `Autorizacao::exigir('<modulo>.<tela>.<acao>', $empresaId)` |
| Servico | Validar e normalizar a entrada (identificador, texto, documento) | |
| Servico | Em edicao, reler a empresa do registro no banco e ignorar a enviada | |
| Servico | Transacao propria so se nao houver externa; senao ponto de salvamento | `SAVEPOINT` |
| Servico | Auditoria pelo contrato do dono | `Contratos::chamar('configuracoes.auditoria.registrar', ...)` |
| Servico | Operacao sensivel: confirmar a senha | `configuracoes.autorizacao.confirmar_senha` |
| Repositorio | SQL parametrizado com o escopo de empresa; conferir linhas afetadas no update | `where empresa_id = :e`, `rowCount()` |
| Banco | Escopo obrigatorio na tabela; RLS com policy que bloqueia acesso direto | `empresa_id not null`, policy `<tabela>_bloqueada` |

Onde ha concorrencia: chave de idempotencia unica por empresa e trava de transacao no banco (formato em `banco-de-dados`).

**Consulta**

| Elo | Trava obrigatoria | Exemplo (Mixupa) |
|---|---|---|
| Entrada | Sessao, redirecionamento para o login, empresa atual validada contra os escopos do usuario | `public/index.php` |
| Controller | Abas liberadas por permissao; aba sem permissao recusa com 403 | `Autorizacao::abas`, `Autorizacao::exigirAba` |
| Servico | Filtra a listagem pelas empresas liberadas; ver nao implica editar | `empresasLiberadas(codigo, empresaPedida)` |
| Repositorio | Filtro por escopo; projecao so dos campos autorizados | |
| Tela | Escape em toda saida; totais nao revelam dado excluido | `e()` |

Funcao local de UI nao exige backend; efeito oficial nao fica apenas no navegador.

Dado de outro modulo: sempre pelo contrato do dono (Exemplo (Mixupa): `Contratos::chamar('<dono>.<assunto>.<verbo>')`), nunca lendo a tabela. Detalhe de cada trava: `seguranca`.

## 5. Teste minimo por tipo de mudanca

O projeto declara o comando de cada linha no padrao tecnico (secao "Verificacao e fiscal").

| Mudanca | Minimo exigido | Exemplo (Mixupa) |
|---|---|---|
| Acao, servico, repositorio | Checagem de sintaxe e ensaio do modulo em banco isolado, com rollback | `php -l`; `tests/modulos/<modulo>/<assunto>.<caso>.php` |
| Gravacao nova | O ensaio prova um caso aceito e um recusado | |
| Permissao, aba ou botao | Exercitar permitido e negado: endereco direto, troca de identificador, troca de empresa | |
| Script | Checagem de sintaxe e o teste pertinente | `node --check`; `.cjs` |
| Migration | Conferencia de formato e as linhas de conferencia verdadeiras depois de aplicar | `php scripts/aplicar_migration.php --conferir-pasta` |
| Tela | Abrir no ambiente local em desktop e em 390 px; o aceite visual e do responsavel | porta 8080 |
| Estilo de modulo | Sem cor solta e sem redefinir peca comum | |
| Qualquer lote | O conferidor de lote do projeto | `node scripts/documentacao/lote.js conferir` |

Item sem evidencia fica NAO_EXECUTADO, nunca PASSOU. Fechamento: `verificar` e `fiscal`.

## 6. Documentacao por tipo de mudanca

| Mudanca | Onde | Conteudo |
|---|---|---|
| Acao, controller, servico, repositorio | Documento da cadeia | Entrada, finalidade, chamada seguinte, regra, autorizacao/escopo, persistencia, erros, consumidores |
| Tabela, restricao, gatilho, policy, funcao | Documento de dados | Nome real, identificacao, objetos lidos/escritos, RLS/concessoes, migration fonte, estado de aplicacao, rollback |
| Tela, script, estilo, botao, modal, aba | Documento da tela | Rota, elemento, gatilho, estados, validacao visual, servidor chamado |
| Contrato entre modulos | Contratos | Fornecedor, consumidores nominais, interface, efeitos |
| Permissao | Seguranca e manifesto | Funcao, grupos de campos, escopo, contexto |
| Peca visual nova | Catalogo visual | So apos aprovacao do responsavel (`tipos-de-tela`) |
| Campo comum novo | Padrao tecnico e dados do dono | Nome, significado, contrato, validacao |
| Arquivo ou identificacao nova | Inventario do projeto | Conferido pelo conferidor de lote |
| Linha de codigo nova | Mapa de linhas | Nenhuma linha sem dono (`mapa-de-linhas`) |
| Remocao ou transferencia | Mesmo documento dono | De-para e consumidores reconciliados |

Exemplo (Mixupa) dos destinos: `docs/modulos/<modulo>/cadeias/`, `dados/`, `telas/<tela>/TELA.md`, `contratos/`, `seguranca/`, `docs/architecture/INVENTARIO.jsonl`.

Proibidos: `PLANO.md`, `IMPACTO.md`, `SETUP.md`, `FINAL.md`, `V2.md`. Regras de destino: `documentacao`.

## 7. Perguntas-modelo que o projeto responde no padrao tecnico

Fazer so as que o projeto ainda nao respondeu, uma por vez, quando o primeiro arquivo depender da resposta. A resposta e gravada em "Molde de modulo".

1. **Entrada de gravacao: uma acao por operacao ou uma so com codigo de operacao?**
   - Uma acao por operacao (Recomendado): cada botao tem arquivo, permissao e rastro proprios.
   - Uma acao por tela com codigo de operacao: menos arquivos; a permissao depende de uma selecao grande.
   - Manter cada modulo como esta: nada e reescrito; o molde fica com excecao por modulo.
2. **Tela: um arquivo de tela por tela ou casca unica desenhada pelo script?**
   - Um arquivo por tela, com parciais (Recomendado).
   - Casca unica com dados em JSON: vira segundo molde aceito.
3. **SQL dentro de servico: o que fazer com o que ja existe?**
   - Regra vale para codigo novo e para o que for tocado (Recomendado): migra tela a tela.
   - Lote de migracao por modulo: resolve de uma vez, com risco e custo altos.
   - Aceitar SQL de leitura no servico: so gravacao e obrigada a ir ao repositorio.
4. **Colunas de data e autor: qual nome vale para tabela nova?**
   - `criado_em`, `atualizado_em`, `criado_por` (Recomendado): tudo no idioma do projeto.
   - `created_at`, `updated_at`: iguais ao legado; evita dois nomes no mesmo banco.
5. **Controller: um por modulo ou um por assunto?**
   - Um por assunto ou tela (Recomendado).
   - Um por modulo: arquivo unico e grande.
6. **Chave do manifesto de permissoes: qual formato unico?**
   - Por rota da acao (Recomendado): liga a acao ao codigo; depende da resposta 1.
   - Por codigo de contrato `<modulo>.<assunto>.<verbo>`.
   - Rota com codigo de operacao: so serve se a resposta 1 for a acao unica.

# Parte B - Molde em outras linguagens: script de tela, offline, Dart/Flutter, casca Android, React

Vale so para linguagem liberada em "Stack por escopo" do padrao tecnico. A decisao de ter offline ou app, o nivel e o Mapa do mobile sao de `offline-app`; a medicao e a receita tecnica sao de `desempenho-mobile`. Aqui fica so a forma: pastas, nomes, camadas e um exemplo minimo por linguagem. Os caminhos sao exemplos; o projeto declara os seus em "Referencias por linguagem" (pastas de app novo: no resumo do primeiro app aprovado).

## Pastas, nomes e camadas

| O que | Linguagem | Onde (exemplo) | Nome | Pode conter | Nao pode conter |
|---|---|---|---|---|---|
| Regra oficial e API | a do servidor (Parte A) | `app/modules/<modulo>/service/`, `actions/` | `<Assunto>Service`, `<assunto>_<verbo>` | Revalida tudo que o aparelho envia | Aceitar resultado porque "o app ja validou" |
| Script de tela | JavaScript puro | `app/modules/<modulo>/js/<tela>.js` | kebab; funcao verbo + objeto (`carregarLancamentos`) | Iniciar a tela, eventos, estados | Regra oficial, decisao de permissao, framework ou build novo |
| Parte extraida da tela | JavaScript puro | `app/modules/<modulo>/js/<tela>-<responsabilidade>.js` | pela responsabilidade (`-filtros`, `-modais`) | Uma tarefa coesa com consumidor real | `parte1`, `novo`, `utils` |
| Regra no aparelho, base local e fila (offline no navegador) | JavaScript puro | `app/modules/<modulo>/js/`; a fila e uma so no projeto, reaproveitada | pela regra (`fechamento-calculo.js`) | Copia de regra com linha no Mapa do mobile; chamada ao adaptador | Armazenamento, rede ou fila chamados direto pela tela |
| Casca Android | configuracao; Kotlin so em adaptador | pasta do app | `<Recurso>Adaptador.kt` | Ponte para recurso do aparelho | Regra de negocio |
| App separado | Dart/Flutter | `lib/modulos/<modulo>/{tela,regra,adaptador}/` | arquivo em snake (`total_pedido.dart`), classe em PascalCase | Tela chama regra; regra pede ao adaptador | Leitura de tabela ou chave administrativa |
| Exemplos de regra | sem linguagem (JSON) | junto do teste do modulo | `<regra>.exemplos.json` | Lista entrada -> resultado esperado | Codigo |

## Regras

1. A regra oficial e a do servidor. O servidor nunca aceita um resultado porque "o app ja validou".
2. Copia de regra em outro arquivo ou linguagem so existe com linha no Mapa do mobile (`offline-app`).
3. Cada regra copiada tem um arquivo de exemplos, e os mesmos exemplos rodam em cada linguagem. E isso que prova que as copias dizem a mesma coisa.
4. A tela chama a regra; a regra pede ao adaptador. Tela nao chama armazenamento, rede nem fila direto.
5. Condicao por plataforma (`if android`, `if windows`) so dentro de adaptador. Regra de negocio nunca dentro de casca ou adaptador.
6. App nao le tabela, banco nem chave administrativa: so a API do servidor.
7. Arquivo gerado por maquina nao e editado a mao.
8. Chave de assinatura do app: fora do repositorio, com duas copias; onde, o responsavel decide no resumo do primeiro app. Perder a chave impede atualizar quem ja instalou.

## Exemplo minimo consultavel

**Arquivo de exemplos** (um por regra, vale para todas as linguagens) - `total-pedido.exemplos.json`:

```json
[
  {"caso": "dois itens", "entrada": {"itens": [{"quantidade": 2, "preco_centavos": 150}, {"quantidade": 1, "preco_centavos": 300}]}, "esperado": {"total_centavos": 600}},
  {"caso": "sem itens", "entrada": {"itens": []}, "esperado": {"total_centavos": 0}}
]
```

**JavaScript - regra** (`app/modules/pedidos/js/total-pedido.js`), exposta pelo mecanismo de carregamento que o projeto ja usa:

```js
/* Copia da regra oficial do servidor; linha no Mapa do mobile: pedidos.total. */
function calcularTotalPedido(entrada) {
  return { total_centavos: entrada.itens.reduce((soma, item) => soma + item.quantidade * item.preco_centavos, 0) };
}
```

**JavaScript - contrato do adaptador** (`app/modules/pedidos/js/pedido-armazenamento.js`):

```js
/* Contrato ilustrativo: o adaptador confirma dados + outbox na mesma transacao. */
function guardarPedidoLocal(armazenamento, comando) {
  return armazenamento.registrarComPendencia(comando);
}
```

`comando` leva ID estavel, pedido/alteracao, identidade/tenant, versao-base e tipo
da operacao conforme o contrato do modulo. `registrarComPendencia` e a unidade
transacional de [persistencia local](../../desempenho-mobile/references/construcao.md#persistencia-e-contratos),
nao duas gravacoes independentes: o adaptador IndexedDB/SQLite implementa uma
transacao de dados + outbox, aborta ambas em falha e resolve o recibo so apos
commit. Este exemplo declara a interface, nao fornece um banco implementado;
o teste deve interromper entre as escritas e comprovar tudo-ou-nada. Uma cadeia
`gravar(...).then(incluirNaFila)` sem transacao compartilhada nao atende.

**JavaScript - teste dos exemplos** (`tests/modulos/pedidos/total-pedido.cjs`): carrega o JSON, chama `calcularTotalPedido(caso.entrada)` e compara com `caso.esperado` por assercao estrita.

**Dart - regra** (`lib/modulos/pedidos/regra/total_pedido.dart`):

```dart
// Copia da regra oficial do servidor; linha no Mapa do mobile: pedidos.total.
int totalPedidoCentavos(List<Map<String, dynamic>> itens) =>
    itens.fold(0, (soma, item) => soma + (item['quantidade'] as int) * (item['preco_centavos'] as int));
```

**Dart - adaptador** (`lib/modulos/pedidos/adaptador/pedido_armazenamento.dart`):

```dart
abstract class PedidoArmazenamento {
  Future<void> guardar(Map<String, dynamic> pedido); // base local + fila, na mesma transacao
}
```

**Dart - teste dos exemplos** (`test/modulos/pedidos/total_pedido_test.dart`): le o mesmo `total-pedido.exemplos.json` e compara cada caso.

**Casca Android - adaptador** (`<pasta do app>/adaptador/CameraAdaptador.kt`):

```kotlin
// Ponte para recurso do aparelho. Nenhuma regra de pedido aqui.
class CameraAdaptador(private val atividade: Activity) {
    fun tirarFoto(aoTerminar: (caminho: String?) -> Unit) { /* chama a camera e devolve o caminho */ }
}
```

## Script de tela: tamanho e divisao

- Alvo: ate 300 linhas de codigo por arquivo escrito a mao; acima de 500, revisar e separar responsabilidades antes de fechar a entrega. Linha vazia e de comentario nao contam; gerado, minificado e terceiro ficam fora.
- Separar por tarefa coesa e consumidor, nunca em partes numeradas nem por corte de linhas. Nao minificar nem juntar instrucoes para caber no numero.
- Arquivo acima do limite que continua coeso: registrar no documento dono a responsabilidade, o motivo de nao extrair, os consumidores e as verificacoes.
- Antes de extrair: preservar IDs, validacoes, tratamento de erro e comportamento aprovado; conferir estado, entradas publicas, eventos, ordem de carregamento, rotas, testes e documentos. Interface publica minima; sem nome global espalhado, dependencia circular, framework ou build novo.
- Ordem interna do modulo JS: imports/dependencias, constantes, funcoes coesas, exportacoes nomeadas (fallback); preservar o carregador que o projeto ja usa.
- No prototipo usa-se a mesma divisao prevista para o real, com a simulacao isolada do codigo reaproveitavel; regra critica nao migra para o script.
- Legado grande entra em lotes por modulo, quando a tela for tocada. Limites de peso e tempo: `leveza`.

## React (so quando aprovado para a aplicacao ou para um escopo delimitado)

React nao escolhe por si servidor, rotas, biblioteca de estado ou build. Com TypeScript so se a linguagem estiver liberada; em JavaScript usar `.jsx`/`.js`. Codigo existente em outra stack nao migra por causa deste exemplo. Criar so as linhas que tem consumidor real.

| Caminho de referencia | Responsabilidade e formato |
|---|---|
| `src/modules/financeiro/pages/LancamentosPage.tsx` | Compor a pagina e ligar a entrada do roteador aprovado; componente nomeado em PascalCase. |
| `src/modules/financeiro/components/ListaLancamentos.tsx` | Configurar colunas, dados e acoes usando a lista compartilhada; props explicitas, sem copiar a marcacao dela. |
| `src/modules/financeiro/hooks/useListaLancamentos.ts` | Prefixo `use`; estado e efeitos de uma responsabilidade, retorno explicito; nao esconder a pagina inteira em hook gigante. Funcao comum que nao chama Hooks nao ganha `use`. |
| `src/modules/financeiro/services/lancamentos-api.ts` | Adaptar o contrato HTTP existente; nao acessar banco nem decidir regra no navegador. |
| `src/modules/financeiro/types/lancamento.ts` | Tipo compartilhado do modulo quando ha consumidor; exportar so o que tem consumidor; nao misturar efeitos de rede; nao repetir o mesmo tipo por componente. |
| `src/modules/financeiro/index.ts` | Entrada publica minima, so se houver consumidor externo; sem exportar todos os internos. |
| `src/ui/ListaDados.tsx`, `src/ui/Botao.tsx`, `src/ui/tokens.css` | Pecas comuns realmente usadas; sem nome de dominio nem regra dentro delas. |
| `tests/financeiro/lista-lancamentos.test.tsx` | Comportamento relevante no executor de testes ja adotado. |

Ordem interna: imports, contrato de props, componente nomeado, composicao, exportacao (padrao so quando o framework pedir); sem estado duplicado para valor derivado. Hook especifico fica no modulo; so vai para o comum com consumidores reais.
