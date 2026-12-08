"""Testes positivos/negativos da distribuicao, nao avaliacao de modelos ou UI."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from scripts.validate_standard import validate
from scripts.validate_pr_traceability import validate_pull_request

ROOT = Path(__file__).resolve().parents[1]


class DistributionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "package"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))

    def edit(self, relative, before, after):
        path = self.root / relative
        text = path.read_text(encoding="utf-8")
        self.assertIn(before, text)
        path.write_text(text.replace(before, after), encoding="utf-8")

    def assert_mutations_fail(self, cases):
        for relative, before, after in cases:
            with self.subTest(relative=relative, before=before):
                path = self.root / relative
                original = path.read_text(encoding="utf-8")
                self.edit(relative, before, after)
                self.assertTrue(validate(self.root))
                path.write_text(original, encoding="utf-8")

    ACERVO = "design: acervo/MCP invalido"

    def problems(self):
        # Sem o erro do acervo de design, que depende da quebra de linha do checkout.
        return [error for error in validate(self.root) if not error.startswith(self.ACERVO)]

    def assert_reports(self, cases):
        # Mutacao sem diferenciar maiusculas; exige o erro especifico, nao qualquer erro.
        for relative, before, after, expected in cases:
            with self.subTest(relative=relative, before=before):
                path = self.root / relative
                original = path.read_text(encoding="utf-8")
                changed, count = re.subn(re.escape(before), lambda _: after, original, flags=re.I)
                self.assertTrue(count, before)
                try:
                    path.write_text(changed, encoding="utf-8")
                    self.assertTrue(any(expected in error for error in self.problems()), expected)
                finally:
                    path.write_text(original, encoding="utf-8")

    def test_distribution_passes(self):
        self.assertEqual(validate(self.root), [])

    def test_simulated_data_prohibition_must_open_both_agents_files(self):
        for relative in ("AGENTS.md", "templates/AGENTS.md"):
            path = self.root / relative
            original = path.read_text(encoding="utf-8")
            opening = re.split(r"\n\s*\n", original.strip())[1]
            self.assertTrue(opening.startswith("PROIBICAO DE DADOS SIMULADOS:"))
            without = original.replace(opening + "\n\n", "", 1)
            candidates = {
                "ausente": without,
                "somente no fim": without + "\n" + opening + "\n",
                "outro paragrafo antes": original.replace(opening, "Aviso antes da proibicao.\n\n" + opening, 1),
                "duplicada": original + "\n" + opening + "\n",
                "sem bloqueio": original.replace("bloqueia o marco afetado", "apenas avisa", 1),
            }
            try:
                for label, changed in candidates.items():
                    with self.subTest(relative=relative, case=label):
                        path.write_text(changed, encoding="utf-8")
                        self.assertIn(
                            f"{relative}: proibicao de dados simulados deve abrir o arquivo apos o titulo",
                            self.problems(),
                        )
            finally:
                path.write_text(original, encoding="utf-8")
        self.assertEqual(self.problems(), [])

    def test_data_isolation_routes_cannot_be_moved_out_of_the_consuming_stage(self):
        cases = (
            ("skills/banco-de-dados/SKILL.md", "../../references/DADOS.md#isolamento-de-dados-simulados"),
            ("skills/prototipo/SKILL.md", "../../references/DADOS.md#isolamento-de-dados-simulados"),
            ("skills/fiscal/SKILL.md", "references/lista.md#fiscalizacao-de-dados-no-git-e-no-deploy"),
            ("skills/prototipo-real/SKILL.md", "../fiscal/references/lista.md#fiscalizacao-de-dados-no-git-e-no-deploy"),
            ("skills/salvar-no-git/SKILL.md", "../fiscal/references/lista.md#fiscalizacao-de-dados-no-git-e-no-deploy"),
            ("skills/salvar-no-git/references/detalhes.md", "../../fiscal/references/lista.md#fiscalizacao-de-dados-no-git-e-no-deploy"),
            ("templates/PADRAO_TECNICO.md", "../references/DADOS.md#isolamento-de-dados-simulados"),
        )
        for relative, target in cases:
            with self.subTest(relative=relative):
                path = self.root / relative
                original = path.read_text(encoding="utf-8")
                self.assertIn(f"]({target})", original)
                changed = original.replace(f"]({target})", f"]({target.split('#')[0]})")
                # O link continua no arquivo, mas fora do passo que deve usa-lo.
                changed += f"\n\n## Consulta avulsa\n\n[Isolamento]({target})\n"
                try:
                    path.write_text(changed, encoding="utf-8")
                    self.assertTrue(any(
                        error.startswith(f"{relative}: ponte de conferencia ausente em ")
                        and error.endswith(target) for error in self.problems()
                    ))
                finally:
                    path.write_text(original, encoding="utf-8")
        self.assertEqual(self.problems(), [])

    def test_data_classification_and_generator_guards_are_not_optional(self):
        owner = "references/DADOS.md"
        self.assert_reports([
            (owner, "### O que pode ser versionado", "### Conteudo sem classificacao",
             "contrato de dados simulados incompleto em O que pode ser versionado"),
            (owner, "Entradas minimas sinteticas de testes", "Dados de teste",
             "contrato de dados simulados incompleto em O que pode ser versionado"),
            (owner, "desligada por padrao", "ligada por padrao",
             "contrato de dados simulados incompleto em Geradores e seeds"),
            (owner, "recusa antes da mutacao", "avisa depois da mutacao",
             "contrato de dados simulados incompleto em Geradores e seeds"),
            ("skills/iniciar-projeto/SKILL.md", "PROIBICAO DE DADOS SIMULADOS logo apos o titulo",
             "proibicao em documento externo", "contrato de dados simulados incompleto em Passos"),
        ])
        self.assertEqual(self.problems(), [])

    def test_data_fiscal_requires_git_artifact_and_read_only_post_deploy(self):
        owner = "skills/fiscal/references/lista.md"
        self.assert_reports([
            (owner, "indice inteiro e de cada commit novo", "somente o diff final",
             "contrato de dados simulados incompleto em Antes do commit e do push"),
            (owner, "### Antes de promover o deploy", "### Etapa opcional",
             "contrato de dados simulados incompleto em Antes de promover o deploy"),
            (owner, "### Depois do deploy, antes de liberar uso", "### Conferencia futura opcional",
             "contrato de dados simulados incompleto em Depois do deploy, antes de liberar uso"),
            (owner, "SOMENTE LEITURA", "COM ESCRITA",
             "contrato de dados simulados incompleto em Depois do deploy, antes de liberar uso"),
            (owner, "nao apagar registros reais", "apagar registros reais",
             "contrato de dados simulados incompleto em Depois do deploy, antes de liberar uso"),
        ])
        self.assertEqual(self.problems(), [])

    def test_agents_entry_requires_specific_sources_and_actual_execution(self):
        owner = "templates/AGENTS.md"
        first = "| Toda mensagem do responsavel (fila primeiro) | "
        self.assert_reports([
            (owner, "Vale igual para Claude e Codex", "Somente Codex", "regra de entrada ausente: Vale igual"),
            (owner, "abra so a skill", "abra tudo", "regra de entrada ausente: abra so a skill"),
            (owner, "Sem a fonte obrigatoria", "Sem fonte", "regra de entrada ausente: Sem a fonte"),
            (owner, "executar e verificar", "so sugerir", "regra de entrada ausente: executar e verificar"),
            (owner, "impedimento concreto", "resumo parcial", "regra de entrada ausente: impedimento concreto"),
            (owner, "| Vai fazer | Abra a skill | Depois |", "| Tarefa | Skill | Fim |", "tabela indice ausente"),
            (owner, first + "fila-de-pedidos |", first + "analisar |", "a primeira linha do indice deve ser a fila"),
            (owner, "| Conferir antes de avisar e antes do commit; antes/depois do deploy | fiscal |",
             "| Conferir antes de avisar e antes do commit; antes/depois do deploy | fantasma |", "indice cita skill inexistente: fantasma"),
            (owner, "identidade e indice do projeto", "outro titulo", "titulo do modelo divergente"),
        ])
        self.assertEqual(self.problems(), [])

    def test_index_matches_skill_folders_and_size_limit(self):
        path = self.root / "templates/AGENTS.md"
        original = path.read_text(encoding="utf-8")
        row = next(line for line in original.splitlines(True) if line.startswith("| Commit, push, PR"))
        for name, candidate, expected in (
            ("linha retirada", original.replace(row, ""), "indice divergente da pasta skills"),
            ("linha repetida", original.replace(row, row + row), "indice divergente da pasta skills"),
            ("acima do teto", original + "\n" * 15, "passou do teto"),
        ):
            with self.subTest(case=name):
                path.write_text(candidate, encoding="utf-8")
                self.assertTrue(any(expected in error for error in self.problems()), expected)
        path.write_text(original, encoding="utf-8")
        shutil.copytree(self.root / "skills/leveza", self.root / "skills/sem-linha")
        self.edit("skills/sem-linha/SKILL.md", "name: leveza", "name: sem-linha")
        self.assertTrue(any("indice divergente da pasta skills" in error for error in self.problems()))

    def test_startup_cannot_be_moved_out_of_agents_or_routed_to_another_skill(self):
        self.assert_reports([
            ("templates/AGENTS.md", "INICIO E RETOMADA:", "Nota opcional:",
             "bloco direto de inicio e retomada incompleto"),
            ("AGENTS.md", "No inicio de cada lote e retomada", "Quando lembrar",
             "comportamentos diretos de inicio/fechamento ausentes"),
            ("skills/analisar/SKILL.md", "references/detalhes.md#leitura-dirigida)",
             "references/detalhes.md)", "ponte de conferencia ausente em Passos"),
            ("skills/analisar/references/detalhes.md", "## Leitura dirigida", "## Consulta opcional",
             "contrato local ausente: Leitura dirigida"),
        ])
        path = self.root / "templates/AGENTS.md"
        original = path.read_text(encoding="utf-8")
        start = next(line for line in original.splitlines() if line.startswith("| Comecar qualquer tarefa"))
        version = next(line for line in original.splitlines() if line.startswith("| Versao do padrao"))
        # Mantem todas as skills, sem duplicacao, mas desvia a tarefa para a skill errada.
        changed = original.replace(start, start.replace("| analisar |", "| atualizar-versao |"))
        changed = changed.replace(version, version.replace("| atualizar-versao |", "| analisar |"))
        try:
            path.write_text(changed, encoding="utf-8")
            self.assertIn("templates/AGENTS.md: inicio de tarefa deve encaminhar para analisar", self.problems())
            self.assertFalse(any("indice divergente" in error for error in self.problems()))
        finally:
            path.write_text(original, encoding="utf-8")

    def test_final_documentation_must_return_to_fiscal_inside_closure(self):
        path = self.root / "templates/AGENTS.md"
        original = path.read_text(encoding="utf-8")
        final_review = " -> fiscal (reconferir o candidato final, inclusive delta documental; reutilizar so prova valida)"
        self.assertIn(final_review, original)
        without = original.replace(final_review, "")
        # O primeiro fiscal continua presente em todos os casos negativos.
        cases = {
            "sem fiscal final": without,
            "fiscal depois do salvamento": without.replace(" -> salvar-no-git", " -> salvar-no-git" + final_review),
            "ponte fora do fechamento": without + "\n\nNota: -> documentacao" + final_review + " -> salvar-no-git\n",
        }
        try:
            for label, candidate in cases.items():
                with self.subTest(case=label):
                    path.write_text(candidate, encoding="utf-8")
                    self.assertIn("templates/AGENTS.md: fechamento exige documentacao -> fiscal -> salvar-no-git",
                                  self.problems())
        finally:
            path.write_text(original, encoding="utf-8")
        self.assertEqual(self.problems(), [])

    def test_final_review_links_belong_to_the_stage_that_uses_them(self):
        routes = (
            ("skills/fiscal/references/lista.md", "Conferencia obrigatoria do fiscal",
             "../../analisar/references/detalhes.md#leitura-dirigida"),
            ("skills/fiscal/references/lista.md", "Conferencia obrigatoria do fiscal",
             "../../../references/DOCUMENTACAO.md#manutencao-e-limpeza-do-conhecimento-vigente"),
            ("skills/salvar-no-git/references/detalhes.md", "Commit seletivo",
             "../../fiscal/references/lista.md#conferencia-obrigatoria-do-fiscal"),
        )
        for relative, section, target in routes:
            expected = f"{relative}: ponte de conferencia ausente em {section}: {target}"
            self.assert_reports([(relative, target + ")", target.partition("#")[0] + ")", expected)])
            path = self.root / relative
            original = path.read_text(encoding="utf-8")
            line = next(line for line in original.splitlines(True) if f"]({target})" in line)
            try:
                path.write_text(original.replace(line, "") + "\n## Nota fora da etapa\n\n" + line,
                                encoding="utf-8")
                self.assertIn(expected, self.problems())
            finally:
                path.write_text(original, encoding="utf-8")
        self.assert_reports([
            ("references/DOCUMENTACAO.md", "## Manutencao e limpeza do conhecimento vigente",
             "## Outra secao", "contrato local ausente: Manutencao e limpeza do conhecimento vigente"),
            ("skills/salvar-no-git/references/detalhes.md", "## Commit seletivo", "## Outra secao",
             "contrato local ausente: Commit seletivo"),
        ])
        self.assertEqual(self.problems(), [])

    def test_offline_identity_protocol_and_platform_contracts_are_distributed(self):
        owner = "skills/desempenho-mobile/references/offline-atualizacao.md"
        cases = [(owner, "## " + title, "## Secao removida", "contrato mobile ausente: " + title)
                 for title in ("Autenticacao e autorizacao sem internet", "Recibos, conflitos e atribuicao",
                               "Volume e recuperacao da fila", "Perfil por destino")]
        cases.extend([
            ("skills/desempenho-mobile/references/medicao-aceite.md", "### Autenticacao offline",
             "### Secao removida", "contrato mobile ausente: Autenticacao offline"),
            ("templates/PADRAO_TECNICO.md", "### Matriz por destino", "### Secao removida",
             "contrato mobile ausente: Matriz por destino"),
        ])
        self.assert_reports(cases)
        self.assertEqual(self.problems(), [])

    def test_setup_and_visual_routes_must_point_to_exact_sections(self):
        other = "](../skills/interface/references/detalhes.md"
        self.assert_reports([
            ("INSTALL.md", "#setup-verificavel-pos-instalacao", "#antes-de-qualquer-criacao",
             "INSTALL.md: ponte da rota curta ausente"),
            ("README.md", "#setup-verificavel-pos-instalacao", "#outra-secao", "README.md: ponte da rota curta ausente"),
            ("templates/PADRAO_VISUAL.md", "](../skills/medir-tela/references/detalhes.md", other,
             "templates/PADRAO_VISUAL.md: ponte para contrato visual ausente"),
            ("references/DOCUMENTACAO.md", "](../skills/tipos-de-tela/references/detalhes.md", other,
             "references/DOCUMENTACAO.md: ponte para contrato visual ausente"),
        ])

    def test_small_edit_and_shared_file_guards_cannot_be_removed(self):
        self.assert_reports([
            ("skills/medir-tela/SKILL.md", "EDICAO_PEQUENA", "EDICAO", "medir-tela: regra operacional ausente"),
            ("skills/prototipo/SKILL.md", "Nao criar HTML avulso", "Criar HTML avulso",
             "prototipo: regra operacional ausente"),
            ("skills/duas-ias/SKILL.md", "liberar somente a propria reserva", "liberar toda reserva",
             "duas-ias: regra operacional ausente"),
            ("skills/fiscal/SKILL.md", "reprovar copia visual", "aceitar copia visual",
             "fiscal: regra operacional ausente"),
            ("skills/salvar-no-git/SKILL.md", "Separar hunks", "Juntar tudo", "salvar-no-git: regra operacional ausente"),
        ])

    def test_each_new_skill_keeps_its_required_rule(self):
        self.assert_reports([
            ("skills/fila-de-pedidos/SKILL.md", "FEITO_AGUARDA_OK", "FEITO", "fila-de-pedidos: regra operacional ausente"),
            ("skills/atualizar-versao/SKILL.md", "padronizo agora", "sigo em frente",
             "atualizar-versao: regra operacional ausente"),
            ("skills/tipos-de-tela/SKILL.md", "Gravo como padrao", "Fica assim", "tipos-de-tela: regra operacional ausente"),
            ("skills/medir-tela/SKILL.md", "Padronizo a tela inteira", "Deixo como esta",
             "medir-tela: regra operacional ausente"),
            ("skills/prototipo/SKILL.md", "dados ficticios", "dados reais", "prototipo: regra operacional ausente"),
            ("skills/molde-de-modulo/SKILL.md", "`banco-de-dados`", "banco", "roteamento: molde-de-modulo nao referencia"),
            ("skills/banco-de-dados/SKILL.md", "../../references/DADOS.md", "../../references/ARQUITETURA.md",
             "banco-de-dados: ponte para propriedade de dados ausente"),
            ("skills/mapa-de-linhas/SKILL.md", "`fiscal`", "fiscal", "roteamento: mapa-de-linhas nao referencia fiscal"),
            ("skills/leveza/SKILL.md", "select *", "select tudo", "leveza: regra operacional ausente"),
            ("skills/offline-app/SKILL.md", "Mudo em todos agora", "Mudo depois", "offline-app: regra operacional ausente"),
            ("skills/dividir-agentes/SKILL.md", "um escritor por arquivo", "varios escritores",
             "dividir-agentes: regra operacional ausente"),
            ("skills/duas-ias/SKILL.md", "nunca sobrescrever", "sobrescrever", "duas-ias: regra operacional ausente"),
            ("skills/fiscal/SKILL.md", "[leitura]", "[lido]", "fiscal: regra operacional ausente"),
            ("skills/salvar-no-git/SKILL.md", "Pedido N", "Item X", "salvar-no-git: regra operacional ausente"),
        ])

    def test_single_format_is_required_outside_imported_packages(self):
        relative = "skills/fiscal/SKILL.md"
        path = self.root / relative
        original = path.read_text(encoding="utf-8")
        questions = original.partition("## Perguntas ao responsavel\n")[2].partition("\n## ")[0]
        cases = {
            "titulo faltando": (original.replace("## Sem recurso\n", "Sem recurso\n"), "titulos ## fora da lista"),
            "fora de ordem": (original.replace("## Passos\n", "## X\n").replace("## Consulte antes\n", "## Passos\n")
                              .replace("## X\n", "## Consulte antes\n"), "titulos ## fora da lista"),
            "subtitulo": (original + "\n### Extra\n", "subtitulo ### nao permitido"),
            "description": (original.replace("Use quando", "Para quando", 1), 'description deve comecar por "Use quando"'),
            "teto": (original + "linha\n" * 40, "acima do teto"),
            "fiscal sem marca": (original.replace("## O fiscal confere\n", "## O fiscal confere\n- item sem marca\n"),
                                 "item do fiscal sem marca"),
            "perguntas vazias": (original.replace(questions, "\n"), "perguntas ao responsavel vazias"),
            "historico": (original + "\nAutorizado com a palavra em 01/01/2026.\n", "data ou historico"),
            "ancora": (original + "\n[x](../verificar/SKILL.md#passos)\n", f"{relative}: ancora para SKILL.md nao permitida"),
        }
        for name, (candidate, expected) in cases.items():
            with self.subTest(case=name):
                self.assertNotEqual(candidate, original)
                path.write_text(candidate, encoding="utf-8")
                self.assertTrue(any(expected in error for error in self.problems()), expected)
        path.write_text(original, encoding="utf-8")
        # Os pacotes importados ficam fora do formato e podem receber ancora.
        for free in ("motion-principles", "desempenho-mobile", "docker-portabilidade"):
            with self.subTest(free=free):
                free_path = self.root / "skills" / free / "SKILL.md"
                free_path.write_text(free_path.read_text(encoding="utf-8") + "\n### Extra\n", encoding="utf-8")
        path.write_text(original + "\n[x](../desempenho-mobile/SKILL.md#procedimento-obrigatorio)\n", encoding="utf-8")
        self.assertEqual(self.problems(), [])

    def test_model_routing_requires_a_single_ordered_matrix(self):
        self.assert_mutations_fail([
            ("skills/economia-de-tokens/SKILL.md", "#roteamento-de-capacidade-por-situacao", "#codex"),
            ("skills/economia-de-tokens/references/clientes.md", "| R3 CRITICO", "| R1 CRITICO"),
            ("skills/economia-de-tokens/references/clientes.md", "| R2 INVESTIGACAO", "| INVESTIGACAO"),
        ])

    def test_economy_routes_and_client_reference_are_required(self):
        self.assert_reports([
            ("skills/interface/references/design-fontes-mcp.md", "](../../economia-de-tokens/SKILL.md)",
             "](../../verificar/SKILL.md)", "ponte obrigatoria de economia ausente"),
            ("skills/economia-de-tokens/SKILL.md", "](references/clientes.md)", "](references/clientes.md#codex)",
             "ponte obrigatoria de economia ausente"),
        ])
        (self.root / "skills/economia-de-tokens/references/clientes.md").unlink()
        self.assertTrue(any("link local invalido" in error for error in validate(self.root)))

    def test_design_snapshot_tampering_fails(self):
        lock = json.loads((self.root / "skills/interface/references/fontes.lock.json").read_text())
        item = next(f for s in lock["sources"] if s["id"] == "getdesign" for f in s["files"]
                    if f["role"] == "reference")
        path = self.root / "skills/interface/references" / item["path"]
        path.write_bytes(path.read_bytes() + b"\nchanged\n")
        self.assertTrue(any("integridade divergente" in error for error in validate(self.root)))

    def test_design_third_party_licenses_are_required(self):
        for name in ("vercel-guidelines-license", "phosphor-license"):
            with self.subTest(license=name):
                path = self.root / "skills/interface/references/base" / name / "LICENSE"
                original = path.read_bytes()
                path.unlink()
                self.assertTrue(any("design:" in error for error in validate(self.root)))
                path.write_bytes(original)

    def test_design_untracked_executable_is_rejected(self):
        path = self.root / "skills/interface/references/base/unlisted.py"
        path.write_text("raise RuntimeError('must not execute')\n")
        self.assertTrue(any("nao inventariado" in error for error in validate(self.root)))

    def test_design_inventory_path_traversal_fails(self):
        path = self.root / "skills/interface/references/fontes.lock.json"
        lock = json.loads(path.read_text())
        source = lock["sources"][0]
        source["files"][0]["path"] = f"base/{source['id']}/../../../../../../README.md"
        path.write_text(json.dumps(lock))
        self.assertTrue(any("caminho nao portatil" in error for error in validate(self.root)))

    def test_design_mcp_endpoint_mismatch_and_extra_capabilities_fail(self):
        for name in ("mcp.json", ".mcp.json"):
            path = self.root / name
            original = path.read_text()
            for field, value in (("url", "https://example.invalid/mcp"),
                                 ("command", "unexpected-launcher"),
                                 ("headers", {"x-api-key": "test-only-placeholder"})):
                with self.subTest(config=name, mutation=field):
                    config = json.loads(original)
                    config["mcpServers"]["21st"][field] = value
                    path.write_text(json.dumps(config))
                    self.assertTrue(any("paridade, transporte" in error for error in validate(self.root)))
            path.write_text(original)

    def test_design_codex_entrypoint_and_routes_are_required(self):
        path = self.root / ".codex-plugin/plugin.json"
        original = path.read_text()
        config = json.loads(original)
        del config["mcpServers"]
        path.write_text(json.dumps(config))
        self.assertTrue(any("entrada MCP" in error for error in validate(self.root)))
        path.write_text(original)
        self.assert_mutations_fail([
            ("skills/interface/SKILL.md", "](references/design-metodo.md)", "](references/design-base.md)"),
            ("skills/fiscal/references/lista.md", "](../../interface/references/design-metodo.md)",
             "](../../interface/SKILL.md)"),
            ("INSTALL.md", "](skills/interface/references/design-fontes-mcp.md)", "](skills/interface/SKILL.md)"),
        ])

    def test_continuous_queue_preserves_independent_work_and_pending_delivery(self):
        # Distribuicao da regra, nao execucao de um agente ou certificacao de UI.
        queue = (self.root / "skills/fila-de-pedidos/SKILL.md").read_text(encoding="utf-8")
        details = (self.root / "skills/fila-de-pedidos/references/detalhes.md").read_text(encoding="utf-8")
        for invariant in (
            "FILA PRIMEIRO", "Ultimo numero usado", "numero nunca e reaproveitado",
            "ABERTO, FEITO_AGUARDA_OK, APROVADO_FALTA_DOCUMENTAR, A_CONFIRMAR",
            "Mensagem no meio da tarefa nao interrompe", "um pedido por vez",
            "Enquanto espera, seguir os pedidos que nao dependem da resposta",
            "So o ok do responsavel aprova", "Pedido incompleto",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, queue)
        self.assertIn("Trava de encerramento", details)
        self.assert_reports([
            ("skills/fila-de-pedidos/references/detalhes.md", "Trava de encerramento", "Encerramento livre",
             "trava de encerramento ausente"),
        ])
        scenarios = (self.root / "skills/verificar/references/cenarios.md").read_text(encoding="utf-8")
        for rejected_case in (
            "Erro corrigivel autorizado diagnosticado, resposta final so explica a causa",
            'Executor interrompe, mas o pedido continua "FAZENDO por X"',
            "Alteracao incompleta passada a outro executor",
        ):
            with self.subTest(rejected_case=rejected_case):
                self.assertIn(rejected_case, scenarios)

    def test_missing_skill_fails(self):
        shutil.rmtree(self.root / "skills/interface")
        self.assertTrue(validate(self.root))

    def test_invalid_metadata_fails(self):
        self.assert_mutations_fail([
            ("skills/interface/SKILL.md", "name: interface", "name: outro"),
            ("skills/interface/SKILL.md", 'description: "', 'description "'),
        ])

    def test_duplicate_metadata_fails(self):
        self.edit("skills/interface/SKILL.md", "name: interface", "name: interface\nname: interface")
        self.assertTrue(validate(self.root))

    def test_missing_frontmatter_and_body_fail(self):
        path = self.root / "skills/interface/SKILL.md"
        original = path.read_text(encoding="utf-8")
        for text in (original.replace("---\n", "", 1), original.split("---\n", 2)[0] + "---\nname: interface\ndescription: ok\n---\n"):
            with self.subTest(text=text[:40]):
                path.write_text(text, encoding="utf-8")
                self.assertTrue(validate(self.root))

    def test_empty_description_fails(self):
        path = self.root / "skills/interface/SKILL.md"
        lines = path.read_text(encoding="utf-8").splitlines()
        lines[2] = 'description: ""'
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        self.assertTrue(validate(self.root))

    def test_quoted_colon_is_valid(self):
        path = self.root / "skills/interface/SKILL.md"
        lines = path.read_text(encoding="utf-8").splitlines()
        lines[2] = 'description: "Use quando o texto for valido: com dois pontos"'
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        self.assertEqual(validate(self.root), [])

    def test_unquoted_colon_fails(self):
        path = self.root / "skills/interface/SKILL.md"
        lines = path.read_text(encoding="utf-8").splitlines()
        lines[2] = "description: Texto invalido: valor"
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        self.assertTrue(validate(self.root))

    def test_manifests_and_catalogs_fail_on_invalid_configuration(self):
        version = json.loads((self.root / "plugin.json").read_text())["version"]
        self.assert_mutations_fail([
            ("plugin.json", f'"version": "{version}"', '"version": "0.0.0"'),
            ("plugin.json", f'"version": "{version}"', '"version": null'),
            ("plugin.json", '"name": "padrao-desenvolvimento"', '"name": "outro"'),
            ("plugin.json", '"name": "padrao-desenvolvimento"', '"name": "x", "name": "padrao-desenvolvimento"'),
            (".codex-plugin/plugin.json", '"skills": "./skills/"', '"skills": "./ausente/"'),
            (".agents/plugins/marketplace.json", '"path": "./"', '"path": "../"'),
            (".claude-plugin/marketplace.json", '"source": "./"', '"source": "./outro"'),
        ])

    def test_missing_manifest_fails(self):
        (self.root / "plugin.json").unlink()
        self.assertTrue(validate(self.root))

    def test_invalid_json_fails(self):
        for text in ("{", "[]", "null"):
            with self.subTest(text=text):
                (self.root / "plugin.json").write_text(text, encoding="utf-8")
                self.assertTrue(validate(self.root))

    def test_catalog_requires_all_skills_once(self):
        path = self.root / "README.md"
        original = path.read_text(encoding="utf-8")
        row = next(line for line in original.splitlines(True) if line.startswith("| [interface]"))
        for replacement in ("", row + row):
            with self.subTest(replacement=bool(replacement)):
                path.write_text(original.replace(row, replacement), encoding="utf-8")
                self.assertTrue(validate(self.root))

    def test_catalog_wrong_destination_fails(self):
        self.edit("README.md", "[interface](skills/interface/SKILL.md)", "[interface](skills/construir/SKILL.md)")
        self.assertTrue(validate(self.root))

    def test_readme_version_mismatch_fails(self):
        version = json.loads((self.root / "plugin.json").read_text())["version"]
        self.edit("README.md", f"Versao: {version}", "Versao: 0.0.0")
        self.assertTrue(validate(self.root))

    def test_template_must_be_minimal_and_unversioned(self):
        path = self.root / "templates/AGENTS.md"
        original = path.read_text(encoding="utf-8")
        for extra, expected in (("\n11 skills\n", "catalogo/instalacao/versao duplicados"),
                                ("\nVERSAO_MINIMA: 1.5.0\n", "catalogo/instalacao/versao duplicados"),
                                ("\nclaude plugin install x\n", "catalogo/instalacao/versao duplicados"),
                                ("\n[x](skills/analisar/SKILL.md)\n", "passou do teto ou aponta caminho de skill"),
                                ("\n" * 45, "passou do teto ou aponta caminho de skill")):
            with self.subTest(extra=extra[:30]):
                path.write_text(original + extra, encoding="utf-8")
                self.assertTrue(any(expected in error for error in self.problems()), expected)

    def test_template_identity_and_pointer_required(self):
        self.assert_mutations_fail([
            ("templates/AGENTS.md", "PADRAO_ENTRADA: README.md", "PADRAO_ENTRADA: AGENTS.md"),
            ("templates/AGENTS.md", "PROTECOES_LOCAIS:", "OUTRO:"),
            ("templates/AGENTS.md", "SETUP_PADRAO:", "OUTRO_SETUP:"),
            ("templates/AGENTS.md", "FILA_DE_PEDIDOS:", "OUTRA_FILA:"),
            ("templates/AGENTS.md", "VERIFICADORES:", "OUTROS:"),
            ("templates/AGENTS.md", "0393", ""),
        ])

    def test_claude_must_only_import_agents(self):
        path = self.root / "templates/CLAUDE.md"
        for text in ("@README.md\n", "@AGENTS.md\nOutra regra\n", "`@AGENTS.md`\n", "@AGENTS.md"):
            with self.subTest(text=text):
                path.write_text(text, encoding="utf-8")
                self.assertTrue(validate(self.root))

    def test_install_must_reference_central_catalog(self):
        self.assert_mutations_fail([("INSTALL.md", "[README.md](README.md)", "README.md")])
        path = self.root / "INSTALL.md"
        path.write_text(path.read_text(encoding="utf-8") + "\n- interface\n", encoding="utf-8")
        self.assertTrue(validate(self.root))

    def test_unknown_skill_and_broken_links_fail(self):
        relative = "skills/construir/SKILL.md"
        path = self.root / relative
        original = path.read_text(encoding="utf-8")
        try:
            # A dona e citada pelo nome; sem o nome a rota some, e link para pasta inexistente e recusado.
            self.edit(relative, "`interface`", "`fantasma`")
            path.write_text(path.read_text(encoding="utf-8") + "\n[x](../fantasma/SKILL.md)\n", encoding="utf-8")
            errors = validate(self.root)
            self.assertIn("roteamento: construir nao referencia interface", errors)
            self.assertIn(f"{relative}: skill desconhecida: fantasma", errors)
        finally:
            path.write_text(original, encoding="utf-8")
        self.assert_mutations_fail([
            ("README.md", "[INSTALL.md](INSTALL.md)", "[INSTALL.md](nao-existe.md)"),
            ("README.md", "[INSTALL.md](INSTALL.md)", "[INSTALL.md](../../outside.md)"),
        ])

    def test_missing_reference_fails(self):
        (self.root / "references/ARQUITETURA.md").unlink()
        self.assertTrue(validate(self.root))

    def test_unknown_skill_link_fails(self):
        path = self.root / "skills/construir/SKILL.md"
        path.write_text(path.read_text(encoding="utf-8") + "\n[Ausente](../fantasma/SKILL.md)\n", encoding="utf-8")
        self.assertTrue(any("skill desconhecida: fantasma" in error for error in validate(self.root)))

    def test_backup_route_required_at_entry_bootstrap_and_closure(self):
        self.assert_reports([
            (f"skills/{name}/SKILL.md", "`backup-recuperacao`", "referencia retirada",
             f"roteamento: {name} nao referencia backup-recuperacao")
            for name in ("analisar", "iniciar-projeto", "verificar")
        ])

    def test_direct_request_routes_keep_owners_connected(self):
        # Structural routing only: removing the owner of the next step must not pass.
        self.assert_reports([
            ("skills/especificar/SKILL.md", f"`{target}`", "referencia retirada",
             f"roteamento: especificar nao referencia {target}")
            for target in ("tipos-de-tela", "fila-de-pedidos", "construir", "offline-app")
        ])
        self.assertEqual(self.problems(), [])

    def test_parity_and_concurrency_owners_are_required(self):
        self.assert_reports([
            ("skills/prototipo/references/detalhes.md", "## Instancia e fonte ativa verificaveis", "## Secao retirada",
             "contrato local ausente: Instancia e fonte ativa verificaveis"),
            ("skills/duas-ias/references/registro.md", "## Integracao de trabalhos concorrentes", "## Secao retirada",
             "contrato local ausente: Integracao de trabalhos concorrentes"),
        ])

    def test_revision_stage_owner_and_consumer_links_are_required(self):
        self.assert_reports([
            ("skills/prototipo-real/references/detalhes.md", "## Preservacao por estagio e retirada apos aceite",
             "## Secao retirada", "contrato local ausente: Preservacao por estagio e retirada apos aceite"),
            ("skills/prototipo-real/SKILL.md", "`prototipo`", "o anterior", "roteamento: prototipo-real nao referencia prototipo"),
            ("skills/prototipo/SKILL.md", "`prototipo-real`", "o seguinte", "roteamento: prototipo nao referencia prototipo-real"),
        ])

    def test_data_ownership_owner_and_links_required(self):
        self.assert_reports([
            ("references/DADOS.md", "## Reutilizacao e propriedade de dados", "## Secao retirada", "secao dona ausente"),
            ("references/DADOS.md", "## Retirada segura de dados e modulos", "## Secao retirada", "secao dona ausente"),
            ("references/DADOS.md", "## Perfil de comunicacao e chat", "## Secao retirada", "secao dona ausente"),
        ] + [
            (f"skills/{consumer}/SKILL.md", "../../references/DADOS.md", "../../references/ARQUITETURA.md",
             f"{consumer}: ponte para propriedade de dados ausente")
            for consumer in ("banco-de-dados", "auditar-projeto")
        ])

    def test_parity_consumers_keep_owner_links(self):
        # Outra skill e citada pelo nome: ancora para SKILL.md so vale dentro dos pacotes importados.
        for relative, link in (("skills/analisar/SKILL.md", "../verificar/SKILL.md#passos"),
                               ("skills/fiscal/references/lista.md", "../../verificar/SKILL.md#passos"),
                               ("README.md", "skills/verificar/SKILL.md#passos"),
                               ("templates/PADRAO_VISUAL.md", "../skills/interface/SKILL.md#passos"),
                               ("references/DOCUMENTACAO.md", "../skills/analisar/SKILL.md#passos")):
            with self.subTest(consumer=relative):
                path = self.root / relative
                original = path.read_text(encoding="utf-8")
                path.write_text(original + f"\n[x]({link})\n", encoding="utf-8")
                self.assertIn(f"{relative}: ancora para SKILL.md nao permitida", validate(self.root))
                path.write_text(original, encoding="utf-8")
        self.assertFalse([error for error in validate(self.root) if "ancora para SKILL.md" in error])

    def test_motion_package_resources_and_license_required(self):
        paths = ("LICENSE", "workflows/create.md", "workflows/audit.md",
                 "references/motion-cookbook.md", "references/demo-shell.html")
        for relative in paths:
            with self.subTest(relative=relative):
                path = self.root / "skills/motion-principles" / relative
                content = path.read_bytes()
                path.unlink()
                self.assertTrue(validate(self.root))
                path.write_bytes(content)

    def test_nested_skill_reference_link_is_checked(self):
        self.edit("skills/motion-principles/workflows/create.md",
                  "../SKILL.md", "../../outside.md")
        self.assertTrue(validate(self.root))

    def test_artifact_gate_references_required(self):
        self.assert_mutations_fail([
            ("skills/analisar/SKILL.md", "SEM_PREVISAO_NA_SKILL", "OUTRO_ESTADO"),
            ("skills/iniciar-projeto/SKILL.md", "../../templates/CLAUDE.md", "../../README.md"),
        ])

    def test_project_pattern_templates_must_be_distributed(self):
        for name in ("PADRAO_TECNICO.md", "PADRAO_VISUAL.md"):
            with self.subTest(template=name):
                path = self.root / "templates" / name
                original = path.read_bytes()
                path.unlink()
                errors = validate(self.root)
                self.assertTrue(any(f"templates/{name}: ausente" in e for e in errors))
                path.write_bytes(original)
        self.assertEqual(validate(self.root), [])

    def test_project_pattern_owner_sections_required(self):
        self.assert_reports([
            (relative, heading, "## Secao retirada", f"{relative}: contrato local ausente: {heading.lstrip('# ')}")
            for relative, heading in (
                ("references/ARQUITETURA.md", "## Padrao tecnico local"),
                ("references/ARQUITETURA.md", "### Exemplos de modulo financeiro por stack"),
                ("references/DOCUMENTACAO.md", "## Padroes locais preenchiveis"),
                ("templates/PADRAO_TECNICO.md", "## Referencias por linguagem"),
                ("templates/PADRAO_TECNICO.md", "## Molde de modulo"),
                ("templates/PADRAO_TECNICO.md", "## Padrao de banco"),
                ("templates/PADRAO_TECNICO.md", "## Desempenho (regra leve)"),
                ("templates/PADRAO_TECNICO.md", "### Mapa do mobile"),
                ("templates/PADRAO_TECNICO.md", "### Fila e registro entre IAs"),
                ("templates/PADRAO_VISUAL.md", "## Ficha de peca"),
                ("templates/PADRAO_VISUAL.md", "## Tipos de tela"),
                ("templates/PADRAO_VISUAL.md", "## Diferencas e excecoes"),
                ("skills/interface/references/detalhes.md", "## Desktop e mobile no mesmo padrao"),
                ("skills/interface/references/detalhes.md", "## Contrato de listas e carregamento"),
                ("skills/fiscal/references/lista.md", "## Conferencia obrigatoria do fiscal"),
                ("skills/iniciar-projeto/references/detalhes.md", "## Setup verificavel pos-instalacao"),
            )
        ])

    def test_project_pattern_entry_and_owner_routes_required(self):
        for name, owners in (("PADRAO_TECNICO.md", ("skills/molde-de-modulo/SKILL.md", "references/ARQUITETURA.md")),
                             ("PADRAO_VISUAL.md", ("skills/tipos-de-tela/SKILL.md",))):
            for consumer in ("skills/iniciar-projeto/SKILL.md", "references/DOCUMENTACAO.md") + owners:
                with self.subTest(template=name, consumer=consumer):
                    path = self.root / consumer
                    original = path.read_text(encoding="utf-8")
                    self.edit(consumer, f"templates/{name})", f"templates/{name}?retirado)")
                    self.assertTrue(any(f"ponte para {name} ausente" in e for e in validate(self.root)))
                    path.write_text(original, encoding="utf-8")

    def test_project_patterns_required_for_creation_and_correction(self):
        for consumer in ("analisar", "molde-de-modulo", "tipos-de-tela"):
            with self.subTest(consumer=consumer):
                path = self.root / "skills" / consumer / "SKILL.md"
                original = path.read_text(encoding="utf-8")
                self.edit(f"skills/{consumer}/SKILL.md",
                          "../../references/DOCUMENTACAO.md#padroes-locais-preenchiveis)",
                          "../../references/DOCUMENTACAO.md)")
                self.assertTrue(any(f"{consumer}: consulta aos padroes locais ausente" == e for e in validate(self.root)))
                path.write_text(original, encoding="utf-8")

    def test_project_template_links_are_validated(self):
        self.edit("templates/PADRAO_TECNICO.md",
                  "../references/ARQUITETURA.md#", "../references/NAO_EXISTE.md#")
        self.assertTrue(any("templates/PADRAO_TECNICO.md: link local invalido" in e for e in validate(self.root)))

    def test_visual_contract_sections_report_the_missing_owner(self):
        catalog = "skills/tipos-de-tela/references/detalhes.md"
        measure = "skills/medir-tela/references/detalhes.md"
        fiscal = "skills/fiscal/references/lista.md"
        cases = (
            (catalog, "## Consulta unica dos padroes visuais"),
            (catalog, "## Catalogo local e promocao de uma peca"),
            (catalog, "## Ciclo de vida de uma peca"),
            (catalog, "## Proposta estrutural quando falta referencia"),
            (catalog, "## Setup visual por referencia"),
            (catalog, "## Registro progressivo das decisoes visuais"),
            (catalog, "## Consulta e justificativa antes da escrita"),
            (measure, "## Matriz de composicao e medidas verificaveis"),
            (measure, "## Mapa visual documentado da tela"),
            (measure, "## Conferencia integral em cada passagem"),
            ("templates/PADRAO_VISUAL.md", "## Setup e decisoes vigentes"),
            ("templates/PADRAO_VISUAL.md", "## Entrada unica e indice de consulta"),
            ("templates/PADRAO_VISUAL.md", "### Aplicacao em botoes, campos e colunas"),
            ("templates/PADRAO_VISUAL.md", "## Matriz de composicao"),
            ("templates/PADRAO_VISUAL.md", "## Mapa visual da tela"),
            ("templates/PADRAO_VISUAL.md", "## Medidas e evidencia"),
            ("templates/PADRAO_VISUAL.md", "### Densidade de listas e tabelas"),
            (fiscal, "## Conferencia da composicao e das medidas"),
            (fiscal, "## Cobertura do mapa visual e dos estados"),
            (fiscal, "## Cobertura do inventario de desempenho"),
        )
        for relative, heading in cases:
            with self.subTest(owner=relative, heading=heading):
                path = self.root / relative
                original = path.read_text(encoding="utf-8")
                try:
                    path.write_text("\n".join("## Secao retirada" if line == heading else line
                                              for line in original.splitlines()) + "\n", encoding="utf-8")
                    self.assertIn(f"{relative}: contrato local ausente: {heading.lstrip('# ')}",
                                  validate(self.root))
                finally:
                    path.write_text(original, encoding="utf-8")
        self.assertEqual(self.problems(), [])

    def test_visual_contract_routes_cannot_degrade_to_a_generic_skill_link(self):
        owners = ("skills/tipos-de-tela/references/detalhes.md", "skills/medir-tela/references/detalhes.md")
        for relative in ("templates/PADRAO_VISUAL.md", "references/DOCUMENTACAO.md"):
            for owner in owners:
                with self.subTest(consumer=relative, owner=owner):
                    path = self.root / relative
                    original = path.read_text(encoding="utf-8")
                    try:
                        self.edit(relative, f"](../{owner}", "](../skills/interface/SKILL.md")
                        self.assertIn(f"{relative}: ponte para contrato visual ausente: {owner}",
                                      validate(self.root))
                    finally:
                        path.write_text(original, encoding="utf-8")
        self.assertEqual(self.problems(), [])

    def test_visual_groups_are_complete_unique_and_inside_the_index(self):
        path = self.root / "templates/PADRAO_VISUAL.md"
        original = path.read_text(encoding="utf-8")
        row = next(line for line in original.splitlines() if line.startswith("| GV-01 |"))
        mutations = {
            "omitted": original.replace(row + "\n", ""),
            "duplicate_row": original.replace(row, row + "\n" + row),
            "duplicate_replaces_missing": original.replace("| GV-16 |", "| GV-15 |"),
            "unknown_replaces_missing": original.replace("| GV-16 |", "| GV-17 |"),
            "outside_index": original.replace(row + "\n", "") + "\n" + row + "\n",
        }
        for index, field in ((2, "family"), (3, "search_terms"), (4, "contract")):
            cells = row.split("|")
            cells[index] = " "
            mutations[f"empty_{field}"] = original.replace(row, "|".join(cells))
        for name, candidate in mutations.items():
            with self.subTest(case=name):
                try:
                    path.write_text(candidate, encoding="utf-8")
                    self.assertIn("templates/PADRAO_VISUAL.md: grupos GV-01..GV-16 ausentes, duplicados ou incompletos",
                                  validate(self.root))
                finally:
                    path.write_text(original, encoding="utf-8")
        self.assertEqual(validate(self.root), [])

    def test_visual_map_keeps_presence_reference_and_evidence_separate(self):
        path = self.root / "templates/PADRAO_VISUAL.md"
        original = path.read_text(encoding="utf-8")
        for field in ("Grupos e presenca", "Contrato visual", "Selecao", "Fonte efetivamente usada",
                      "Conformidade e evidencia"):
            with self.subTest(field=field):
                row = next(line for line in original.splitlines() if line.startswith(f"| {field} |"))
                try:
                    # Manter o mesmo campo fora do mapa nao deve mascarar a omissao no dono.
                    path.write_text(original.replace(row + "\n", "") + "\n" + row + "\n", encoding="utf-8")
                    self.assertIn(f"templates/PADRAO_VISUAL.md: campo separado do mapa ausente: {field}",
                                  validate(self.root))
                finally:
                    path.write_text(original, encoding="utf-8")
        self.assertEqual(validate(self.root), [])

    def test_symlink_outside_root_fails(self):
        path = self.root / "skills/interface/SKILL.md"
        path.unlink()
        outside = Path(self.temp.name) / "outside.md"
        outside.write_text("NAO LER", encoding="utf-8")
        try:
            path.symlink_to(outside)
        except (OSError, NotImplementedError):
            self.skipTest("ambiente sem symlinks")
        self.assertTrue(validate(self.root))

    def test_symlink_inside_root_also_fails(self):
        path = self.root / "templates/CLAUDE.md"
        path.unlink()
        try:
            path.symlink_to(self.root / "README.md")
        except (OSError, NotImplementedError):
            self.skipTest("ambiente sem symlinks")
        self.assertTrue(validate(self.root))

    def test_missing_root_is_reported(self):
        self.assertTrue(validate(self.root / "does-not-exist"))

    def test_cli_exit_codes(self):
        command = [sys.executable, str(ROOT / "scripts/validate_standard.py"), "--root", str(self.root)]
        good = subprocess.run(command, capture_output=True, text=True, timeout=10)
        self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
        (self.root / "plugin.json").write_text("[]", encoding="utf-8")
        bad = subprocess.run(command, capture_output=True, text=True, timeout=10)
        self.assertEqual(bad.returncode, 1, bad.stdout + bad.stderr)

    def test_mobile_method_requires_owners_and_profile(self):
        self.assert_mutations_fail([
            ("skills/desempenho-mobile/SKILL.md", "## Procedimento obrigatorio", "## Retirado"),
            ("skills/desempenho-mobile/references/construcao.md", "## Sequencia de abertura", "## Retirado"),
            ("skills/desempenho-mobile/references/construcao.md", "## Inventario de desempenho por tela e recurso", "## Retirado"),
            ("skills/desempenho-mobile/references/construcao.md", "### Achados e proposta de ajuste", "### Retirado"),
            ("skills/desempenho-mobile/references/construcao.md", "## Criterios de desempenho", "## Retirado"),
            ("skills/desempenho-mobile/references/offline-atualizacao.md",
             "## Atualizacao automatica desde a primeira versao", "## Retirado"),
            ("skills/desempenho-mobile/references/medicao-aceite.md", "## Cenarios de aceite", "## Retirado"),
            ("skills/desempenho-mobile/references/medicao-aceite.md", "## Conferencia do inventario", "## Retirado"),
            ("templates/PADRAO_TECNICO.md", "### Abertura e resposta", "### Retirado"),
            ("templates/PADRAO_TECNICO.md", "### Inventario de desempenho", "### Retirado"),
            ("templates/PADRAO_TECNICO.md", "### Offline e sincronizacao", "### Retirado"),
            ("templates/PADRAO_TECNICO.md", "### Atualizacao e pacote", "### Retirado"),
            ("skills/desempenho-mobile/assets/perfil-desempenho.exemplo.json",
             '"state": "PROPOSTO"', '"state": "APROVADO"'),
        ])

    def test_mobile_route_cannot_be_replaced_by_generic_link(self):
        self.assert_reports([
            ("references/DADOS.md",
             "../skills/desempenho-mobile/references/offline-atualizacao.md#persistencia-e-sessao-local",
             "../skills/desempenho-mobile/SKILL.md", "references/DADOS.md: ponte para contrato mobile ausente"),
            ("references/ARQUITETURA.md",
             "../skills/desempenho-mobile/references/construcao.md#perfil-e-estrutura",
             "../skills/desempenho-mobile/SKILL.md", "references/ARQUITETURA.md: ponte para contrato mobile ausente"),
        ])

    def test_performance_inventory_criteria_coverage_is_complete_and_unique(self):
        path = self.root / "skills/desempenho-mobile/references/construcao.md"
        original = path.read_text(encoding="utf-8")
        row = next(line for line in original.splitlines() if line.startswith("| PERF-01 |"))
        empty_condition = row.split("|")
        empty_condition[2] = " "
        empty_evidence = row.split("|")
        empty_evidence[3] = " "
        mutations = {
            "omitted": original.replace(row + "\n", ""),
            "duplicate_row": original.replace(row, row + "\n" + row),
            "duplicate_replaces_missing": original.replace("| PERF-31 |", "| PERF-30 |"),
            "unknown_replaces_missing": original.replace("| PERF-31 |", "| PERF-32 |"),
            "empty_condition": original.replace(row, "|".join(empty_condition)),
            "empty_evidence": original.replace(row, "|".join(empty_evidence)),
        }
        for name, candidate in mutations.items():
            with self.subTest(case=name):
                try:
                    path.write_text(candidate, encoding="utf-8")
                    self.assertIn("desempenho-mobile: criterios PERF-01..PERF-31 ausentes, duplicados ou incompletos",
                                  validate(self.root))
                finally:
                    path.write_text(original, encoding="utf-8")
        self.assertEqual(validate(self.root), [])

    def test_performance_inventory_statuses_remain_separate(self):
        for owner in ("skills/desempenho-mobile/references/construcao.md", "templates/PADRAO_TECNICO.md"):
            for field in ("Aplicabilidade", "Implementacao", "Verificacao"):
                with self.subTest(owner=owner, field=field):
                    path = self.root / owner
                    original = path.read_text(encoding="utf-8")
                    try:
                        self.edit(owner, f"| {field} |", "| Status unico |")
                        self.assertIn(f"{owner}: campo separado do inventario ausente: {field}", validate(self.root))
                    finally:
                        path.write_text(original, encoding="utf-8")

    def test_performance_inventory_routes_cannot_degrade_to_generic_links(self):
        inventory = "#inventario-de-desempenho-por-tela-e-recurso"
        review = "#conferencia-do-inventario"
        cases = [
            ("skills/desempenho-mobile/SKILL.md", "references/construcao.md", inventory),
            ("skills/desempenho-mobile/SKILL.md", "references/medicao-aceite.md", review),
            ("skills/desempenho-mobile/references/construcao.md", "../../../templates/PADRAO_TECNICO.md", "#inventario-de-desempenho"),
            ("skills/desempenho-mobile/references/construcao.md", "medicao-aceite.md", review),
            ("skills/desempenho-mobile/references/medicao-aceite.md", "construcao.md", inventory),
            ("skills/desempenho-mobile/references/medicao-aceite.md", "construcao.md", "#achados-e-proposta-de-ajuste"),
            ("templates/PADRAO_TECNICO.md", "../skills/desempenho-mobile/references/construcao.md", inventory),
            ("references/DOCUMENTACAO.md", "../skills/desempenho-mobile/references/construcao.md", inventory),
            ("references/DADOS.md", "../skills/desempenho-mobile/references/construcao.md", inventory),
        ]
        for owner, target, anchor in cases:
            with self.subTest(owner=owner, anchor=anchor):
                path = self.root / owner
                original = path.read_text(encoding="utf-8")
                try:
                    self.edit(owner, f"]({target}{anchor})", f"]({target})")
                    self.assertIn(f"{owner}: ponte para inventario/fiscal de desempenho ausente: {target}{anchor}",
                                  validate(self.root))
                finally:
                    path.write_text(original, encoding="utf-8")
        self.assertEqual(validate(self.root), [])

    def test_screen_coverage_owners_are_required(self):
        self.assert_reports([
            ("references/DOCUMENTACAO.md", "### Cobertura da tela por dominio", "### Contrato removido",
             "references/DOCUMENTACAO.md: contrato de cobertura ausente"),
            ("skills/analisar/references/detalhes.md", "## Cobertura integral da tela por dominio",
             "## Contrato removido", "contrato local ausente: Cobertura integral da tela por dominio"),
            ("skills/analisar/SKILL.md", "cobertura integral da tela por dominio", "outra coisa",
             "analisar: regra operacional ausente"),
            ("references/SEGURANCA.md", "`seguranca`", "seguranca", "ponte para a skill seguranca ausente"),
            ("skills/prototipo/references/detalhes.md", "## Conferencia antes do fechamento do prototipo",
             "## Contrato removido", "contrato local ausente: Conferencia antes do fechamento do prototipo"),
        ])

    def test_screen_coverage_routes_cannot_degrade_to_generic_links(self):
        anchor = "#cobertura-integral-da-tela-por-dominio"
        cases = [
            ("references/DOCUMENTACAO.md", "../skills/analisar/references/detalhes.md", anchor),
            ("templates/PADRAO_TECNICO.md", "../skills/analisar/references/detalhes.md", anchor),
            ("skills/desempenho-mobile/SKILL.md", "../analisar/SKILL.md", anchor),
            ("skills/desempenho-mobile/references/construcao.md", "../../analisar/SKILL.md", anchor),
            ("skills/desempenho-mobile/references/medicao-aceite.md", "../../analisar/SKILL.md", anchor),
        ]
        for owner, target, section in cases:
            with self.subTest(owner=owner, target=target, section=section):
                path = self.root / owner
                original = path.read_text(encoding="utf-8")
                try:
                    self.edit(owner, f"]({target}{section})", f"]({target})")
                    self.assertIn(f"{owner}: ponte para cobertura integral ausente: {target}{section}",
                                  validate(self.root))
                finally:
                    path.write_text(original, encoding="utf-8")
        self.assertEqual(validate(self.root), [])

    def test_screen_coverage_records_keep_discovery_applicability_and_proof_separate(self):
        owner = "references/DOCUMENTACAO.md"
        path = self.root / owner
        original = path.read_text(encoding="utf-8")
        heading = "### Cobertura da tela por dominio\n"
        prefix, _, rest = original.partition(heading)
        section, separator, suffix = rest.partition("\n## ")
        for field in ("Capacidade e locais", "Descoberta e esperado", "Dominio e fonte",
                      "Aplicabilidade", "Implementacao e estagio", "Verificacao e evidencia",
                      "Achado e encaminhamento"):
            with self.subTest(field=field):
                try:
                    row = next(line for line in section.splitlines() if line.startswith(f"| {field} |"))
                    # A linha deslocada para outra secao nao satisfaz o contrato dono.
                    changed = section.replace(row + "\n", "")
                    path.write_text(prefix + heading + changed + separator + suffix + "\n" + row + "\n",
                                    encoding="utf-8")
                    self.assertIn(f"{owner}: campo separado da cobertura ausente: {field}", validate(self.root))
                finally:
                    path.write_text(original, encoding="utf-8")
        self.assertEqual(validate(self.root), [])

    def test_traceability_contracts_cannot_disappear(self):
        cases = [
            ("references/DOCUMENTACAO.md", "## Contrato comum de escrita e rastreabilidade"),
            ("references/DOCUMENTACAO.md", "## Sumario e consulta rapida"),
            ("skills/fiscal/references/lista.md", "## Varredura de rastreabilidade e decisoes"),
            ("skills/fila-de-pedidos/references/detalhes.md", "## Proveniencia das decisoes e retencao"),
            ("skills/salvar-no-git/references/detalhes.md", "## Conferencia por etapa"),
        ]
        self.assert_reports([(path, title, "## Fonte retirada", "contrato local ausente: " + title[3:])
                             for path, title in cases])
        self.assert_reports([("templates/AGENTS.md", "RASTREABILIDADE:", "Nota opcional:",
                              "bloco direto de rastreabilidade incompleto")])

    def test_traceability_review_routes_stay_in_the_owner_step(self):
        cases = [
            ("skills/documentacao/SKILL.md", "../../references/DOCUMENTACAO.md#contrato-comum-de-escrita-e-rastreabilidade"),
            ("skills/fiscal/SKILL.md", "references/lista.md#varredura-de-rastreabilidade-e-decisoes"),
            ("skills/fiscal/references/lista.md", "../../fila-de-pedidos/references/detalhes.md#proveniencia-das-decisoes-e-retencao"),
            ("skills/fiscal/references/lista.md", "../../salvar-no-git/references/detalhes.md#conferencia-por-etapa"),
            ("skills/salvar-no-git/SKILL.md", "references/detalhes.md#conferencia-por-etapa"),
        ]
        for relative, target in cases:
            with self.subTest(relative=relative, target=target):
                path = self.root / relative
                original = path.read_text(encoding="utf-8")
                try:
                    # Deixar o mesmo link em outra secao nao satisfaz o passo obrigatorio.
                    changed = original.replace(f"]({target})", f"]({target.split('#')[0]})")
                    path.write_text(changed + f"\n## Link deslocado\n[fonte]({target})\n", encoding="utf-8")
                    self.assertTrue(any("ponte de conferencia ausente" in error and target in error
                                        for error in validate(self.root)))
                finally:
                    path.write_text(original, encoding="utf-8")

    def test_traceability_common_fields_cannot_be_moved_out_of_contract(self):
        path = self.root / "references/DOCUMENTACAO.md"
        original = path.read_text(encoding="utf-8")
        for field in ("Identidade e dono", "Finalidade e regra", "Localizacao", "Estado e proveniencia", "Alteracao e prova"):
            with self.subTest(field=field):
                try:
                    row = next(line for line in original.splitlines() if line.startswith(f"| {field} |"))
                    path.write_text(original.replace(row + "\n", "") + "\n" + row + "\n", encoding="utf-8")
                    self.assertIn(f"references/DOCUMENTACAO.md: campo comum de rastreabilidade ausente: {field}",
                                  validate(self.root))
                finally:
                    path.write_text(original, encoding="utf-8")

    def test_system_theme_contract_requires_reuse_and_scoped_exception_review(self):
        for path, signals in {
            "skills/interface/references/detalhes.md": (
                "## Tema sistemico como fonte de codigo",
                "do campo simples a tela inteira", "Consumir a mesma implementacao",
                "e na implementacao comum", "papel semantico",
                "validacao oficial e gravacao continuam no contrato do dado", "herdando o restante",
            ),
            "skills/fiscal/references/lista.md": (
                "Aparencia igual obtida por copia", "instrucao original do responsavel",
            ),
            "templates/PADRAO_VISUAL.md": ("Fonte canonica do tema em codigo",),
        }.items():
            content = (self.root / path).read_text(encoding="utf-8")
            for signal in signals:
                with self.subTest(path=path, signal=signal):
                    self.assertIn(signal, content)

    def test_local_functional_acceptance_has_separate_route_and_release_gate(self):
        def section(path, heading):
            source = (self.root / path).read_text(encoding="utf-8")
            self.assertIn(f"## {heading}\n", source)
            return source.split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]

        local = section("skills/prototipo/references/detalhes.md", "Construcao funcional local apos o aceite visual")
        fiscal = section("skills/verificar/references/detalhes.md", "Ensaio funcional local e fiscal")
        release = section("skills/prototipo-real/references/detalhes.md", "Modo manutencao ao mexer no real")
        data = section("references/DADOS.md", "Prototipo x real nos dados")
        for part, signals in (
            (local, ("revisao visual aceita", "ambiente de ensaio isolado",
                     "PROTOTIPO_APROVADO_TESTADO", "aguardando ordem para o real")),
            (fiscal, ("dados sinteticos proprios", "ate tres exemplos", "sem alterar por conta propria")),
            (release, ("ordem explicita para o real", "push com deploy automatico", "APIs recebem 503",
                       "nunca para reabrir automaticamente", "revisao efetivamente servida", "compatibilidade do banco")),
            (data, ("PROTOTIPO VISUAL:", "PROTOTIPO FUNCIONAL:", "REAL: ordem separada")),
        ):
            for signal in signals:
                with self.subTest(signal=signal):
                    self.assertIn(signal, part)

    def test_mobile_missing_resource_or_evaluator_fails(self):
        for relative in ("skills/desempenho-mobile/references/offline-atualizacao.md",
                         "skills/desempenho-mobile/scripts/verificar_desempenho.py",
                         "skills/desempenho-mobile/assets/perfil-desempenho.exemplo.json"):
            with self.subTest(relative=relative):
                path = self.root / relative
                original = path.read_bytes()
                path.unlink()
                self.assertTrue(validate(self.root))
                path.write_bytes(original)

    def test_legacy_installer_is_read_only_and_rejects_write_modes(self):
        bash = shutil.which("bash")
        if sys.platform == "win32" and shutil.which("git"):
            git_bash = Path(shutil.which("git")).parent.parent / "bin/bash.exe"
            if git_bash.is_file():
                bash = str(git_bash)
        if not bash:
            self.skipTest("bash indisponivel")
        script = self.root / "install/install.sh"
        before = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        good = subprocess.run([bash, str(script)], capture_output=True, text=True, timeout=10)
        self.assertEqual(good.returncode, 0, good.stdout + good.stderr)
        bad = subprocess.run([bash, str(script), str(self.root), "all"], capture_output=True, text=True, timeout=10)
        self.assertEqual(bad.returncode, 2, bad.stdout + bad.stderr)
        after = {p.relative_to(self.root): p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(before, after)


class PullRequestTraceabilityTests(unittest.TestCase):
    BASE = "a" * 40
    HEAD = "b" * 40

    def request(self, draft=False):
        # Fixture ficticia; os IDs/SHAs nao alegam existir no repositorio real.
        body = f"""## Objetivo e resultado
Correcao documental.
## Issues relacionadas
- Relaciona #17
## Rastreabilidade
- DNA_IDs existentes: SEM_DNA_FUNCIONAL: manutencao de instrucoes
- Documentos donos e links: references/DOCUMENTACAO.md#sumario-e-consulta-rapida
- Base e head conferidos: BASE={self.BASE}; HEAD={self.HEAD}
- Diff e cobertura: diff da PR entre revisoes declaradas; dois documentos mapeados no registro da entrega
- Decisoes e aprovacoes: PENDENTE: aceite do resultado; fonte protegida no pedido 17
## Evidências
- Testes executados e resultados: NAO_EXECUTADO: execucao ainda pendente no draft
- Etapa e pendencias: revisao documental; integracao pendente
"""
        return {"body": body, "draft": draft, "base": {"sha": self.BASE}, "head": {"sha": self.HEAD}}

    def test_valid_factual_pending_fields_pass_syntax_without_certifying_acceptance(self):
        self.assertEqual(validate_pull_request(self.request(draft=True)), [])

    def test_blank_dna_cannot_consume_next_field(self):
        pr = self.request()
        pr["body"] = pr["body"].replace("SEM_DNA_FUNCIONAL: manutencao de instrucoes", "\n- Estado: CONFIRMADO")
        self.assertIn("Campo vazio ou placeholder: DNA_IDs existentes", validate_pull_request(pr))

    def test_each_required_field_rejects_blank_or_placeholder(self):
        for label in ("DNA_IDs existentes", "Documentos donos e links", "Base e head conferidos",
                      "Diff e cobertura", "Decisoes e aprovacoes", "Testes executados e resultados", "Etapa e pendencias"):
            for value in ("", " ", "N/A", "...", "<preencher>"):
                with self.subTest(label=label, value=value):
                    pr = self.request()
                    pr["body"] = re.sub(r"(?m)^- " + re.escape(label) + r":[^\n]*$",
                                        "- " + label + ": " + value, pr["body"])
                    self.assertIn(f"Campo vazio ou placeholder: {label}", validate_pull_request(pr))

    def test_fields_in_wrong_section_comments_or_examples_do_not_count(self):
        line = "- Documentos donos e links: references/DOCUMENTACAO.md#sumario-e-consulta-rapida"
        for disguise in ("<!-- " + line + " -->", "```text\n" + line + "\n```", "~~~\n" + line + "\n~~~",
                         "> " + line, "## Outra secao\n" + line):
            with self.subTest(disguise=disguise):
                pr = self.request()
                pr["body"] = pr["body"].replace(line, "") + "\n" + disguise
                self.assertTrue(any("Campo ausente ou duplicado" in error and "Documentos donos" in error
                                    for error in validate_pull_request(pr)))

    def test_duplicate_field_or_section_is_rejected(self):
        for text, expected in (("- Diff e cobertura: outra revisao\n", "Campo ausente ou duplicado"),
                               ("## Rastreabilidade\n", "Secao duplicada")):
            with self.subTest(text=text):
                pr = self.request()
                pr["body"] = pr["body"].replace("## Evidências", text + "## Evidências")
                self.assertTrue(any(expected in error for error in validate_pull_request(pr)))

    def test_issue_reference_must_be_in_its_section_and_visible(self):
        for replacement in ("<!-- Relaciona #17 -->", "Relaciona #<numero>", "Relaciona https://github.com/test/repo/pull/17"):
            with self.subTest(replacement=replacement):
                pr = self.request()
                pr["body"] = pr["body"].replace("Relaciona #17", replacement) + "\nIssue citada so aqui: #17\n"
                self.assertTrue(any("Relacione uma issue" in error for error in validate_pull_request(pr)))
        pr = self.request()
        pr["body"] = pr["body"].replace("#17", "https://github.com/test/repo/issues/17")
        self.assertEqual(validate_pull_request(pr), [])

    def test_dna_state_requires_reason_and_pending_requires_draft(self):
        for value in ("SEM_DNA_FUNCIONAL", "SEM_DNA_FUNCIONAL: ...", "DNA_PENDENTE: <motivo>"):
            with self.subTest(value=value):
                pr = self.request(draft=True)
                pr["body"] = pr["body"].replace("SEM_DNA_FUNCIONAL: manutencao de instrucoes", value)
                self.assertTrue(any("exige justificativa" in error for error in validate_pull_request(pr)))
        pr = self.request(draft=True)
        pr["body"] = pr["body"].replace("SEM_DNA_FUNCIONAL: manutencao de instrucoes", "DNA_PENDENTE: dono em conciliacao")
        self.assertEqual(validate_pull_request(pr), [])
        pr["draft"] = False
        self.assertTrue(any("DNA_PENDENTE so em draft" in error for error in validate_pull_request(pr)))

    def test_pending_dna_cannot_hide_in_markup_list_or_parallel_state(self):
        for value in ("**DNA_PENDENTE**: falta identificar", "_DNA_PENDENTE_: falta identificar",
                      "capacidade.real; DNA_PENDENTE: falta outra", "dna_pendente: falta identificar"):
            with self.subTest(value=value):
                pr = self.request()
                pr["body"] = pr["body"].replace("SEM_DNA_FUNCIONAL: manutencao de instrucoes", value)
                self.assertTrue(any("DNA_PENDENTE so em draft" in error for error in validate_pull_request(pr)))
        pr = self.request()
        pr["body"] = pr["body"].replace("## Evidências", "- Estado: DNA_PENDENTE\n## Evidências")
        self.assertTrue(any("Estado separado" in error for error in validate_pull_request(pr)))

    def test_workflow_rechecks_draft_transitions(self):
        workflow = (ROOT / ".github/workflows/pr-rastreabilidade.yml").read_text(encoding="utf-8")
        events = re.search(r"types: \[([^\]]+)\]", workflow)
        self.assertIsNotNone(events)
        declared = {item.strip() for item in events[1].split(",")}
        self.assertTrue({"ready_for_review", "converted_to_draft", "synchronize", "edited"} <= declared)

    def test_unexplained_pending_or_not_applicable_is_rejected(self):
        for state in ("NAO_EXECUTADO", "NAO_EXECUTADO:", "PENDENTE: ...", "NAO_SE_APLICA: <motivo>",
                      "**NAO_EXECUTADO**", "`NAO_EXECUTADO`", "_NAO_EXECUTADO_:", "__PENDENTE__"):
            with self.subTest(state=state):
                pr = self.request(draft=True)
                pr["body"] = pr["body"].replace("NAO_EXECUTADO: execucao ainda pendente no draft", state)
                self.assertTrue(any("Estado sem motivo" in error for error in validate_pull_request(pr)))

        for state in ("**NAO_EXECUTADO**: ambiente indisponivel", "`NAO_EXECUTADO`: ambiente indisponivel",
                      "_NAO_EXECUTADO_: ambiente indisponivel"):
            with self.subTest(explained=state):
                pr = self.request(draft=True)
                pr["body"] = pr["body"].replace("NAO_EXECUTADO: execucao ainda pendente no draft", state)
                self.assertEqual(validate_pull_request(pr), [])

    def test_changed_base_or_head_invalidates_recorded_revision(self):
        for side in ("base", "head"):
            with self.subTest(side=side):
                pr = self.request()
                pr[side]["sha"] = "c" * 40
                self.assertTrue(any(f"Revisao {side} divergente" in error for error in validate_pull_request(pr)))
                pr.pop(side)
                self.assertTrue(any(f"Revisao {side} indisponivel" in error for error in validate_pull_request(pr)))

    def test_template_stays_unfinished_until_populated(self):
        pr = self.request(draft=True)
        pr["body"] = (ROOT / ".github/pull_request_template.md").read_text(encoding="utf-8")
        errors = validate_pull_request(pr)
        self.assertIn("Campo vazio ou placeholder: DNA_IDs existentes", errors)
        self.assertIn("Campo vazio ou placeholder: Decisoes e aprovacoes", errors)
        self.assertTrue(any("Relacione uma issue" in error for error in errors))

    def test_command_line_reads_event_and_exits_nonzero_on_invalid_body(self):
        import os
        with tempfile.TemporaryDirectory() as directory:
            event_path = Path(directory) / "event.json"
            env = {**os.environ, "GITHUB_EVENT_PATH": str(event_path)}
            for valid in (True, False):
                with self.subTest(valid=valid):
                    pr = self.request(draft=True)
                    if not valid:
                        pr["body"] = ""
                    event_path.write_text(json.dumps({"pull_request": pr}), encoding="utf-8")
                    result = subprocess.run([sys.executable, "-B", str(ROOT / "scripts/validate_pr_traceability.py")],
                                            env=env, capture_output=True, text=True, timeout=10)
                    self.assertEqual(result.returncode, 0 if valid else 1, result.stdout + result.stderr)
            event_path.write_text("{}", encoding="utf-8")
            result = subprocess.run([sys.executable, "-B", str(ROOT / "scripts/validate_pr_traceability.py")],
                                    env=env, capture_output=True, text=True, timeout=10)
            self.assertEqual(result.returncode, 1)



if __name__ == "__main__":
    unittest.main()
