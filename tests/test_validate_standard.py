"""Testes positivos/negativos da distribuicao, nao avaliacao de modelos ou UI."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from scripts.validate_standard import validate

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

    def test_distribution_passes(self):
        self.assertEqual(validate(self.root), [])

    def test_agents_entry_requires_specific_sources_and_actual_execution(self):
        owner = "templates/AGENTS.md"
        self.assert_mutations_fail([
            (owner, "skill vigente pertinente", "alguma orientacao"),
            (owner, "dono da regra", "generico"),
            (owner, "indice de `analisar`", "indice qualquer"),
            (owner, "usar `verificar`", "ver no final"),
            (owner, "executar e verificar", "so sugerir"),
            (owner, "impedimento concreto", "resumo parcial"),
            (owner, "## Antes de editar", "## Antes de publicar"),
            (owner, "Vale para qualquer IA", "Somente Codex"),
            (owner, "no mesmo turno", "no proximo turno"),
            (owner, "siga o proximo autorizado", "aguarde e encerre"),
            (owner, "conferencia do fiscal", "resposta no chat"),
        ])

    def test_setup_and_visual_routes_must_point_to_exact_sections(self):
        self.assert_mutations_fail([
            ("INSTALL.md", "#setup-verificavel-pos-instalacao", "#antes-de-qualquer-criacao"),
            ("skills/analisar/SKILL.md", "#rota-visual-curta", "#consulta-unica-dos-padroes-visuais"),
            ("skills/prototipo-real/SKILL.md", "#checklist-de-fechamento-por-edicao", "#aceite-por-efeito"),
        ])

    def test_small_edit_and_shared_file_guards_cannot_be_removed(self):
        self.assert_mutations_fail([
            ("skills/interface/SKILL.md", "somente a pergunta final e dispensada", "dispensar conferencia"),
            ("skills/interface/SKILL.md", "Aprovar esta revisao", "Presumir aceite pela continuidade"),
            ("skills/prototipo-real/SKILL.md", "Nao criar HTML avulso", "Criar HTML avulso"),
            ("skills/construir/SKILL.md", "liberar somente a propria reserva", "liberar toda reserva"),
            ("skills/verificar/SKILL.md", "Reprovar copia visual", "Aceitar copia visual"),
        ])

    def test_model_routing_requires_a_single_ordered_matrix(self):
        self.assert_mutations_fail([
            ("skills/economia-de-tokens/SKILL.md", "#roteamento-de-capacidade-por-situacao", "#codex"),
            ("skills/economia-de-tokens/references/clientes.md", "| R3 CRITICO", "| R1 CRITICO"),
            ("skills/economia-de-tokens/references/clientes.md", "| R2 INVESTIGACAO", "| INVESTIGACAO"),
        ])

    def test_economy_routes_and_client_reference_are_required(self):
        self.assert_mutations_fail([
            ("skills/analisar/SKILL.md", "](../economia-de-tokens/SKILL.md)", "](../iniciar-projeto/SKILL.md)"),
            ("skills/interface/references/design-fontes-mcp.md", "](../../economia-de-tokens/SKILL.md)",
             "](../../verificar/SKILL.md)"),
            ("skills/verificar/SKILL.md", "](../economia-de-tokens/SKILL.md#conferencia-de-economia-e-continuidade)",
             "](../economia-de-tokens/SKILL.md)"),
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
            ("skills/verificar/SKILL.md", "](../interface/references/design-metodo.md)", "](../interface/SKILL.md)"),
            ("INSTALL.md", "](skills/interface/references/design-fontes-mcp.md)", "](skills/interface/SKILL.md)"),
        ])

    def test_continuous_queue_preserves_independent_work_and_pending_delivery(self):
        # Distribuicao da regra, nao execucao de um agente ou certificacao de UI.
        build = (self.root / "skills/construir/SKILL.md").read_text(encoding="utf-8")
        ui = (self.root / "skills/interface/SKILL.md").read_text(encoding="utf-8")
        verify = (self.root / "skills/verificar/SKILL.md").read_text(encoding="utf-8")
        queue = build.split("### Conducao continua da fila de pedidos", 1)[1].split("### Pasta temp", 1)[0]
        for invariant in (
            "ID estavel", "origem do pedido", "executor", "dependencias",
            "mesmo lote pedidos relacionados", "seus IDs", "aceites identificaveis",
            "todos os pedidos executaveis e autorizados", "somente os dependentes",
            "duvida apenas informativa nao vira tarefa", "qual pedido/item retoma",
            "execute o proximo passo no mesmo turno",
            "aceite visual sozinho nao fecha trabalho funcional pendente",
            "uma pergunta de aceite por vez", "Preservar a revisao mostrada",
            "um escritor por arquivo", "libera reservas/vez de Git",
            "SHA remoto confirmado", "bloqueado, pausado ou de outro executor",
            "nao instala um servico de fila em segundo plano",
        ):
            with self.subTest(invariant=invariant):
                self.assertIn(invariant, queue)
        link = "../construir/SKILL.md#conducao-continua-da-fila-de-pedidos"
        self.assertIn(link, ui)
        self.assertIn(link, verify)
        self.assertIn("Somente quando nao houver outro item independente executavel", ui)
        self.assertIn("nenhum item pronto autorizado abandonado por entrega parcial", verify)
        self.assertNotIn("limpar e excluir a `temp/` inteira", build)
        # Contratos negativos de encerramento/passagem; nao ensaio de modelo.
        for invariant in (
            'marcador ativo "FAZENDO por [executor]"',
            "retirar somente o proprio marcador ativo", "preservando o pedido, a autoria e o trabalho",
            "Nao deixar dono ativo fantasma", "Etapa=PARCIAL",
            "o que foi feito, o que falta, arquivos/revisao, testes",
            "PARCIAL nao e APROVADO", "diagnostico sem acao nao encerra",
            "IDs/DNA_ID existentes", "nao criar DNA para cada fragmento",
            "comportamento efetivamente implementado", "estado de implementacao PARCIAL",
            "nao criar fila aberta em TELA.md", "hash ou candidata identificavel",
            "liberar a propria reserva de escrita e vez do Git",
            "registrando nova reserva", "nao precisa pedir liberacao ao executor anterior ausente",
            "Leitura da tela/prototipo nao depende de reserva de edicao",
            "nunca apagados ou substituidos para contornar a guarda",
        ):
            with self.subTest(handoff_invariant=invariant):
                self.assertIn(invariant, queue)
        scenarios = (self.root / "skills/verificar/references/cenarios.md").read_text(encoding="utf-8")
        for rejected_case in (
            "Erro corrigivel autorizado diagnosticado, resposta final so explica a causa",
            'Executor interrompe, mas o pedido continua "FAZENDO por X"',
            "Alteracao incompleta passada a outro executor",
        ):
            with self.subTest(rejected_case=rejected_case):
                self.assertIn(rejected_case, scenarios)
        self.assertIn("Antes de uma resposta final de encerramento ou passagem", verify)
        self.assertIn("devolver a construcao para corrigir e verificar", verify)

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
        lines[2] = 'description: "Texto valido: com dois pontos"'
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
        for extra in ("\n- interface\n", "\n11 skills\n", "\nVERSAO_MINIMA: 1.5.0\n", "\n" * 45):
            with self.subTest(extra=extra[:30]):
                path.write_text(original + extra, encoding="utf-8")
                self.assertTrue(validate(self.root))

    def test_template_identity_and_pointer_required(self):
        self.assert_mutations_fail([
            ("templates/AGENTS.md", "PADRAO_ENTRADA: README.md", "PADRAO_ENTRADA: AGENTS.md"),
            ("templates/AGENTS.md", "PROTECOES_LOCAIS:", "OUTRO:"),
            ("templates/AGENTS.md", "SETUP_PADRAO:", "OUTRO_SETUP:"),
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
            # Remove both valid ways to reach the owner; another live link keeps the route valid.
            self.edit(relative, "`interface`", "`fantasma`")
            self.edit(relative, "../interface/SKILL.md", "../fantasma/SKILL.md")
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
        for name in ("analisar", "iniciar-projeto", "verificar"):
            with self.subTest(owner=name):
                path = self.root / "skills" / name / "SKILL.md"
                original = path.read_text(encoding="utf-8")
                self.assertIn("../backup-recuperacao/SKILL.md", original)
                path.write_text(original.replace("../backup-recuperacao/SKILL.md", "../../README.md"), encoding="utf-8")
                self.assertTrue(any(f"roteamento: {name}" in error for error in validate(self.root)))
                path.write_text(original, encoding="utf-8")

    def test_direct_request_routes_keep_owners_connected(self):
        # Structural routing only: removing the environment owner must not pass.
        path = self.root / "skills/especificar/SKILL.md"
        text = path.read_text(encoding="utf-8")
        for target in ("analisar", "interface", "prototipo-real", "verificar"):
            with self.subTest(target=target):
                changed = text.replace(f"`{target}`", "referencia retirada").replace(
                    f"../{target}/SKILL.md", "../../README.md")
                path.write_text(changed, encoding="utf-8")
                errors = validate(self.root)
                self.assertTrue(any(f"roteamento: especificar nao referencia {target}" == e for e in errors))
                path.write_text(text, encoding="utf-8")
        self.assertEqual(validate(self.root), [])

    def test_parity_and_concurrency_owners_are_required(self):
        self.assert_mutations_fail([
            ("skills/prototipo-real/SKILL.md", "## Instancia e fonte ativa verificaveis", "## Secao retirada"),
            ("skills/construir/SKILL.md", "## Integracao de trabalhos concorrentes", "## Secao retirada"),
        ])

    def test_revision_stage_owner_and_consumer_links_are_required(self):
        self.assert_mutations_fail([
            ("skills/prototipo-real/SKILL.md", "### Preservacao por estagio e retirada apos aceite", "### Secao retirada"),
        ])
        for consumer in ("construir", "verificar"):
            with self.subTest(consumer=consumer):
                path = self.root / "skills" / consumer / "SKILL.md"
                original = path.read_text(encoding="utf-8")
                path.write_text(original.replace(
                    "../prototipo-real/SKILL.md#preservacao-por-estagio-e-retirada-apos-aceite",
                    "../prototipo-real/SKILL.md#fonte-unica-ativa-da-tela-local"), encoding="utf-8")
                self.assertTrue(any("ponte para preservacao por estagio ausente" in e for e in validate(self.root)))
                path.write_text(original, encoding="utf-8")

    def test_data_ownership_owner_and_links_required(self):
        self.assert_mutations_fail([
            ("references/DADOS.md", "## Reutilizacao e propriedade de dados", "## Secao retirada"),
            ("references/DADOS.md", "## Retirada segura de dados e modulos", "## Secao retirada"),
            ("references/DADOS.md", "## Perfil de comunicacao e chat", "## Secao retirada"),
        ])
        for consumer in ("analisar", "construir", "verificar", "auditar-projeto"):
            with self.subTest(consumer=consumer):
                p = self.root / "skills" / consumer / "SKILL.md"
                original = p.read_text(encoding="utf-8")
                p.write_text(original.replace("../../references/DADOS.md#re", "../../references/DADOS.md?re"), encoding="utf-8")
                self.assertTrue(any("ponte para propriedade de dados ausente" in e for e in validate(self.root)))
                p.write_text(original, encoding="utf-8")

    def test_parity_consumers_keep_owner_links(self):
        for consumer in ("analisar", "interface", "verificar", "documentacao"):
            with self.subTest(consumer=consumer):
                p = self.root / "skills" / consumer / "SKILL.md"
                original = p.read_text(encoding="utf-8")
                p.write_text(original.replace("../prototipo-real/SKILL.md#", "../prototipo-real/SKILL.md?"), encoding="utf-8")
                self.assertTrue(any("ponte para paridade ausente" in e for e in validate(self.root)))
                p.write_text(original, encoding="utf-8")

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
        self.assert_mutations_fail([
            ("references/ARQUITETURA.md", "## Padrao tecnico local", "## Secao retirada"),
            ("references/ARQUITETURA.md", "### Exemplos de modulo financeiro por stack", "### Secao retirada"),
            ("references/DOCUMENTACAO.md", "## Padroes locais preenchiveis", "## Secao retirada"),
            ("templates/PADRAO_TECNICO.md", "## Referencias por linguagem", "## Secao retirada"),
            ("templates/PADRAO_VISUAL.md", "## Ficha de peca", "## Secao retirada"),
            ("templates/PADRAO_VISUAL.md", "## Diferencas e excecoes", "## Secao retirada"),
            ("skills/interface/SKILL.md", "### Desktop e mobile no mesmo padrao", "### Secao retirada"),
            ("skills/interface/SKILL.md", "### Contrato de listas e carregamento", "### Secao retirada"),
            ("skills/verificar/SKILL.md", "## Conferencia obrigatoria do fiscal", "## Secao retirada"),
        ])

    def test_project_pattern_entry_and_owner_routes_required(self):
        for name, owner in (("PADRAO_TECNICO.md", "references/ARQUITETURA.md"),
                            ("PADRAO_VISUAL.md", "skills/interface/SKILL.md")):
            for consumer in ("skills/iniciar-projeto/SKILL.md", "references/DOCUMENTACAO.md", owner):
                with self.subTest(template=name, consumer=consumer):
                    path = self.root / consumer
                    original = path.read_text(encoding="utf-8")
                    self.edit(consumer, f"templates/{name})", f"templates/{name}?retirado)")
                    self.assertTrue(any(f"ponte para {name} ausente" in e for e in validate(self.root)))
                    path.write_text(original, encoding="utf-8")

    def test_project_patterns_required_for_creation_and_correction(self):
        for consumer in ("analisar", "iniciar-projeto", "construir", "verificar"):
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
        cases = (
            ("skills/interface/SKILL.md", "### Consulta unica dos padroes visuais"),
            ("skills/interface/SKILL.md", "### Conferencia integral em cada passagem"),
            ("skills/interface/SKILL.md", "### Proposta estrutural quando falta referencia"),
            ("skills/interface/SKILL.md", "### Setup visual por referencia"),
            ("skills/interface/SKILL.md", "### Registro progressivo das decisoes visuais"),
            ("skills/interface/SKILL.md", "### Matriz de composicao e medidas verificaveis"),
            ("skills/interface/SKILL.md", "### Trava de encerramento da revisao visual"),
            ("skills/interface/SKILL.md", "### Mapa visual documentado da tela"),
            ("skills/interface/SKILL.md", "### Consulta e justificativa antes da escrita"),
            ("templates/PADRAO_VISUAL.md", "## Setup e decisoes vigentes"),
            ("templates/PADRAO_VISUAL.md", "## Entrada unica e indice de consulta"),
            ("templates/PADRAO_VISUAL.md", "### Aplicacao em botoes, campos e colunas"),
            ("templates/PADRAO_VISUAL.md", "## Matriz de composicao"),
            ("templates/PADRAO_VISUAL.md", "## Mapa visual da tela"),
            ("templates/PADRAO_VISUAL.md", "## Medidas e evidencia"),
            ("templates/PADRAO_VISUAL.md", "### Densidade de listas e tabelas"),
            ("skills/verificar/SKILL.md", "### Conferencia da composicao e das medidas"),
            ("skills/verificar/SKILL.md", "### Cobertura do mapa visual e dos estados"),
            ("skills/verificar/SKILL.md", "### Cobertura do inventario de desempenho"),
        )
        for relative, heading in cases:
            with self.subTest(owner=relative, heading=heading):
                path = self.root / relative
                original = path.read_text(encoding="utf-8")
                try:
                    self.edit(relative, heading, "## Secao retirada")
                    self.assertIn(f"{relative}: contrato local ausente: {heading.lstrip('# ')}",
                                  validate(self.root))
                finally:
                    path.write_text(original, encoding="utf-8")
        self.assertEqual(validate(self.root), [])

    def test_visual_contract_routes_cannot_degrade_to_a_generic_skill_link(self):
        cases = (
            ("skills/interface/SKILL.md", "../../templates/PADRAO_VISUAL.md", "entrada-unica-e-indice-de-consulta"),
            ("skills/interface/SKILL.md", "../../templates/PADRAO_VISUAL.md", "matriz-de-cobertura"),
            ("skills/interface/SKILL.md", "../../templates/PADRAO_VISUAL.md", "aplicacao-em-botoes-campos-e-colunas"),
            ("skills/interface/SKILL.md", "../../templates/PADRAO_VISUAL.md", "mapa-visual-da-tela"),
            ("skills/analisar/SKILL.md", "../interface/SKILL.md", "consulta-unica-dos-padroes-visuais"),
            ("skills/analisar/SKILL.md", "../interface/SKILL.md", "conferencia-integral-em-cada-passagem"),
            ("skills/analisar/SKILL.md", "../interface/SKILL.md", "proposta-estrutural-quando-falta-referencia"),
            ("skills/iniciar-projeto/SKILL.md", "../interface/SKILL.md", "setup-visual-por-referencia"),
            ("skills/construir/SKILL.md", "../interface/SKILL.md", "registro-progressivo-das-decisoes-visuais"),
            ("skills/construir/SKILL.md", "../interface/SKILL.md", "mapa-visual-documentado-da-tela"),
            ("skills/construir/SKILL.md", "../interface/SKILL.md", "consulta-e-justificativa-antes-da-escrita"),
            ("skills/construir/SKILL.md", "../interface/SKILL.md", "consulta-unica-dos-padroes-visuais"),
            ("skills/construir/SKILL.md", "../interface/SKILL.md", "conferencia-integral-em-cada-passagem"),
            ("skills/construir/SKILL.md", "../interface/SKILL.md", "proposta-estrutural-quando-falta-referencia"),
            ("skills/documentacao/SKILL.md", "../interface/SKILL.md", "registro-progressivo-das-decisoes-visuais"),
            ("skills/verificar/SKILL.md", "../interface/SKILL.md", "matriz-de-composicao-e-medidas-verificaveis"),
            ("skills/verificar/SKILL.md", "../interface/SKILL.md", "registro-progressivo-das-decisoes-visuais"),
            ("skills/verificar/SKILL.md", "../interface/SKILL.md", "trava-de-encerramento-da-revisao-visual"),
            ("skills/verificar/SKILL.md", "../interface/SKILL.md", "mapa-visual-documentado-da-tela"),
            ("skills/verificar/SKILL.md", "../interface/SKILL.md", "consulta-e-justificativa-antes-da-escrita"),
            ("skills/verificar/SKILL.md", "../interface/SKILL.md", "consulta-unica-dos-padroes-visuais"),
            ("skills/verificar/SKILL.md", "../interface/SKILL.md", "conferencia-integral-em-cada-passagem"),
            ("skills/verificar/SKILL.md", "../interface/SKILL.md", "proposta-estrutural-quando-falta-referencia"),
            ("references/DOCUMENTACAO.md", "../skills/interface/SKILL.md", "registro-progressivo-das-decisoes-visuais"),
            ("references/DOCUMENTACAO.md", "../skills/interface/SKILL.md", "matriz-de-composicao-e-medidas-verificaveis"),
            ("references/DOCUMENTACAO.md", "../skills/interface/SKILL.md", "mapa-visual-documentado-da-tela"),
            ("references/DOCUMENTACAO.md", "../skills/interface/SKILL.md", "consulta-unica-dos-padroes-visuais"),
            ("references/DOCUMENTACAO.md", "../skills/interface/SKILL.md", "conferencia-integral-em-cada-passagem"),
            ("templates/PADRAO_VISUAL.md", "../skills/interface/SKILL.md", "setup-visual-por-referencia"),
            ("templates/PADRAO_VISUAL.md", "../skills/interface/SKILL.md", "registro-progressivo-das-decisoes-visuais"),
            ("templates/PADRAO_VISUAL.md", "../skills/interface/SKILL.md", "mapa-visual-documentado-da-tela"),
            ("templates/PADRAO_VISUAL.md", "../skills/interface/SKILL.md", "consulta-e-justificativa-antes-da-escrita"),
            ("templates/PADRAO_VISUAL.md", "../skills/interface/SKILL.md", "consulta-unica-dos-padroes-visuais"),
            ("templates/PADRAO_VISUAL.md", "../skills/interface/SKILL.md", "conferencia-integral-em-cada-passagem"),
        )
        for relative, owner, anchor in cases:
            with self.subTest(consumer=relative, contract=anchor):
                path = self.root / relative
                original = path.read_text(encoding="utf-8")
                try:
                    self.edit(relative, f"]({owner}#{anchor})", f"]({owner})")
                    self.assertIn(f"{relative}: ponte para contrato visual ausente: {anchor}",
                                  validate(self.root))
                finally:
                    path.write_text(original, encoding="utf-8")
        self.assertEqual(validate(self.root), [])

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
        self.assert_mutations_fail([
            ("skills/verificar/SKILL.md",
             "../desempenho-mobile/references/medicao-aceite.md#cenarios-de-aceite",
             "../desempenho-mobile/SKILL.md"),
            ("references/DADOS.md",
             "../skills/desempenho-mobile/references/offline-atualizacao.md#persistencia-e-sessao-local",
             "../skills/desempenho-mobile/SKILL.md"),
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
            ("skills/analisar/SKILL.md", "../desempenho-mobile/references/construcao.md", inventory),
            ("skills/construir/SKILL.md", "../desempenho-mobile/references/construcao.md", inventory),
            ("skills/interface/SKILL.md", "../desempenho-mobile/references/construcao.md", inventory),
            ("skills/verificar/SKILL.md", "../desempenho-mobile/references/medicao-aceite.md", review),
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
        cases = [
            ("skills/analisar/SKILL.md", "## Cobertura integral da tela por dominio"),
            ("references/DOCUMENTACAO.md", "### Cobertura da tela por dominio"),
            ("skills/seguranca/SKILL.md", "## Triagem de seguranca da tela inteira"),
            ("skills/verificar/SKILL.md", "### Cobertura integral da tela por dominio"),
            ("skills/prototipo-real/SKILL.md", "## Conferencia antes do fechamento do prototipo"),
        ]
        for owner, heading in cases:
            with self.subTest(owner=owner):
                path = self.root / owner
                original = path.read_text(encoding="utf-8")
                try:
                    self.edit(owner, heading, "## Contrato removido")
                    self.assertIn(f"{owner}: contrato de cobertura ausente: {heading.lstrip('# ')}",
                                  validate(self.root))
                finally:
                    path.write_text(original, encoding="utf-8")

    def test_screen_coverage_routes_cannot_degrade_to_generic_links(self):
        anchor = "#cobertura-integral-da-tela-por-dominio"
        record = "#cobertura-da-tela-por-dominio"
        cases = [
            ("README.md", "skills/analisar/SKILL.md", anchor),
            ("README.md", "skills/verificar/SKILL.md", anchor),
            ("README.md", "skills/prototipo-real/SKILL.md", "#conferencia-antes-do-fechamento-do-prototipo"),
            ("skills/analisar/SKILL.md", "../../references/DOCUMENTACAO.md", record),
            ("skills/analisar/SKILL.md", "../verificar/SKILL.md", anchor),
            ("references/DOCUMENTACAO.md", "../skills/analisar/SKILL.md", anchor),
            ("references/DOCUMENTACAO.md", "../skills/verificar/SKILL.md", anchor),
            ("templates/PADRAO_TECNICO.md", "../skills/analisar/SKILL.md", anchor),
            ("skills/construir/SKILL.md", "../analisar/SKILL.md", anchor),
            ("skills/interface/SKILL.md", "../analisar/SKILL.md", anchor),
            ("skills/seguranca/SKILL.md", "../analisar/SKILL.md", anchor),
            ("skills/desempenho-mobile/SKILL.md", "../analisar/SKILL.md", anchor),
            ("skills/desempenho-mobile/references/construcao.md", "../../analisar/SKILL.md", anchor),
            ("skills/desempenho-mobile/references/medicao-aceite.md", "../../analisar/SKILL.md", anchor),
            ("references/SEGURANCA.md", "../skills/seguranca/SKILL.md", "#triagem-de-seguranca-da-tela-inteira"),
            ("skills/verificar/SKILL.md", "../analisar/SKILL.md", anchor),
            ("skills/verificar/SKILL.md", "../../references/DOCUMENTACAO.md", record),
            ("skills/verificar/SKILL.md", "../seguranca/SKILL.md", "#triagem-de-seguranca-da-tela-inteira"),
            ("skills/prototipo-real/SKILL.md", "../analisar/SKILL.md", anchor),
            ("skills/prototipo-real/SKILL.md", "../verificar/SKILL.md", anchor),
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

    def test_system_theme_contract_requires_reuse_and_scoped_exception_review(self):
        for path, signals in {
            "skills/interface/SKILL.md": (
                "do campo simples a tela inteira", "Consumir a mesma implementacao",
                "e na implementacao comum", "papel semantico",
                "validacao oficial e gravacao continuam no contrato do dado", "herdando o restante",
            ),
            "skills/verificar/SKILL.md": (
                "#tema-sistemico-como-fonte-de-codigo", "Aparencia igual obtida por copia",
                "instrucao original do responsavel", "desvio legado fora do alcance",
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

        local = section("skills/prototipo-real/SKILL.md", "Construcao funcional local apos o aceite visual")
        fiscal = section("skills/verificar/SKILL.md", "Ensaio funcional local e fiscal")
        release = section("skills/construir/SKILL.md", "Modo manutencao ao mexer no real")
        data = section("references/DADOS.md", "Prototipo x real nos dados")
        for part, signals in (
            (local, ("revisao visual aceita", "ambiente de ensaio isolado",
                     "PROTOTIPO_APROVADO_TESTADO", "aguardando ordem para o real", "#ensaio-funcional-local-e-fiscal")),
            (fiscal, ("provoque X e prove Y", "releia depois de reabrir", "dados sinteticos proprios",
                      "ate tres exemplos", "sem alterar por conta propria", "Teste local nunca certifica producao")),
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


if __name__ == "__main__":
    unittest.main()
