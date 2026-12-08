# Prototipo para real

Prototipo e especificacao visual/funcional aprovada, nao evidencia de backend.

Na integracao real:
- preservar decisao aprovada;
- substituir simulacao por contratos reais;
- nao copiar dados ficticios;
- manter pendencias visiveis ate construcao, teste e publicacao comprovados;
- nao usar fallback ficticio no real;
- distinguir construido, testado e publicado.

Dados seguem o [isolamento de dados simulados](DADOS.md#isolamento-de-dados-simulados): exemplos persistem no banco Docker local e nao viajam no Git/build. O [fiscal de dados](../skills/fiscal/references/lista.md#fiscalizacao-de-dados-no-git-e-no-deploy) examina a arvore/artefato antes de promover e o ambiente efetivo depois do deploy, antes de liberar uso; falta de prova ou contaminacao bloqueia a etapa, sem limpeza automatica de dados reais.
