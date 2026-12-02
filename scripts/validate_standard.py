#!/usr/bin/env python3
"""Valida distribuicao/roteamento textual; nao certifica host, IA ou bloqueio de escrita."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

NAME = "padrao-desenvolvimento"
MANIFESTS = ("plugin.json", ".claude-plugin/plugin.json", ".codex-plugin/plugin.json")
SKILL_NAME = r"[a-z0-9]+(?:-[a-z0-9]+)*"
SKILL_REF = re.compile(r"(?:skills/|\.\./)(" + SKILL_NAME + r")/SKILL\.md")
ROUTES = {
    "especificar": ("analisar", "interface", "prototipo-real", "verificar"),
    "analisar": ("especificar", "interface", "verificar", "backup-recuperacao", "desempenho-mobile"),
    "construir": ("analisar", "especificar", "interface", "verificar", "desempenho-mobile"),
    "verificar": ("analisar", "especificar", "interface", "construir", "backup-recuperacao", "desempenho-mobile"),
    "iniciar-projeto": ("analisar", "especificar", "interface", "construir", "backup-recuperacao", "desempenho-mobile"),
    "prototipo-real": ("especificar", "interface", "verificar", "desempenho-mobile"),
    "desempenho-mobile": ("analisar", "construir", "documentacao", "seguranca", "verificar", "interface"),
    "documentacao": ("analisar", "especificar", "interface"),
    "auditar-projeto": ("analisar", "especificar", "interface"),
}
DOCS = ("README.md", "INSTALL.md", "AGENTS.md", "templates/AGENTS.md", "templates/CLAUDE.md",
        "references/ARQUITETURA.md", "references/DOCUMENTACAO.md", "references/DADOS.md",
        "references/SEGURANCA.md", "references/PROTOTIPO_REAL.md",
        "templates/PADRAO_TECNICO.md", "templates/PADRAO_VISUAL.md")


def unique_object(pairs: list[tuple[str, object]]) -> dict:
    result: dict = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("chave JSON duplicada")
        result[key] = value
    return result


def scalar(value: str) -> str:
    """Subset usado pelo pacote: escalares de uma linha, nao YAML geral."""
    if value.startswith('"'):
        parsed = json.loads(value)
        if not isinstance(parsed, str):
            raise ValueError("metadado nao textual")
        return parsed
    if value.startswith("'"):
        if len(value) < 2 or not value.endswith("'"):
            raise ValueError("aspas incompletas")
        return value[1:-1].replace("''", "'")
    if not value or ": " in value or " #" in value or value in ("|", ">", "null", "true", "false"):
        raise ValueError("escalar ambiguo")
    return value


def validate_design_bundle(root: Path) -> list[str]:
    """Confere acervo passivo, atribuicao e adaptadores; nao usa rede nem escreve."""
    root = root.resolve()
    prefix = "skills/interface/references"
    errors: list[str] = []

    def safe(relative: str) -> Path:
        if not isinstance(relative, str) or not relative or "\\" in relative:
            raise ValueError("caminho invalido")
        parts = relative.split("/")
        if any(part in ("", ".", "..") for part in parts) or Path(relative).is_absolute():
            raise ValueError("caminho nao portatil")
        path = root
        for part in parts:
            path = path / part
            if path.is_symlink():
                raise ValueError("symlink no acervo")
        if not path.resolve().is_relative_to(root):
            raise ValueError("caminho fora do pacote")
        return path

    def load(relative: str) -> dict:
        value = json.loads(safe(relative).read_text(encoding="utf-8"), object_pairs_hook=unique_object)
        if not isinstance(value, dict):
            raise ValueError("objeto esperado")
        return value

    try:
        lock = load(f"{prefix}/fontes.lock.json")
        if lock.get("schema_version") != 1 or lock.get("mode") != "passive-reference":
            raise ValueError("versao/modo do inventario invalido")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", lock.get("verified_on", "")):
            raise ValueError("data de verificacao ausente")
        sources = lock["sources"]
        expected_ids = {"anthropic", "vercel", "getdesign", "21st", "motionsites", "impeccable",
                        "ui-ux-pro-max", "vercel-guidelines-license", "phosphor-license"}
        if (not isinstance(sources, list) or len(sources) != len(expected_ids)
                or {source["id"] for source in sources} != expected_ids):
            raise ValueError("fontes/licencas obrigatorias ausentes ou duplicadas")
        declared: set[str] = set()
        licenses: set[str] = set()
        required_licenses: set[str] = set()
        for source in sources:
            if (not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", source["repository"])
                    or not re.fullmatch(r"[0-9a-f]{40}", source["commit"])
                    or not isinstance(source.get("license"), str) or not source["license"].strip()
                    or not source.get("files") or not source.get("license_paths")):
                raise ValueError("origem/revisao/licenca incompleta")
            own_licenses: set[str] = set()
            for item in source["files"]:
                relative = item["path"]
                if (not relative.startswith(f"base/{source['id']}/") or relative in declared
                        or item.get("role") not in ("license", "reference")):
                    raise ValueError("caminho duplicado ou propriedade invalida")
                upstream_parts = item["upstream_path"].split("/")
                if (any(part in ("", ".", "..") for part in upstream_parts)
                        or "\\" in item["upstream_path"]):
                    raise ValueError("caminho upstream invalido")
                if source["id"] == "motionsites" and {"examples", "media"}.intersection(upstream_parts):
                    raise ValueError("material MotionSites excluido pela licenca")
                path = safe(f"{prefix}/{relative}")
                if not (path.name.endswith(".source.txt") or path.suffix in (".txt", ".csv", ".json")
                        or path.name == "LICENSE"):
                    raise ValueError("acervo deve conter somente referencias passivas")
                data = path.read_bytes()
                data.decode("utf-8")
                if (not isinstance(item["bytes"], int) or isinstance(item["bytes"], bool)
                        or len(data) != item["bytes"]
                        or hashlib.sha256(data).hexdigest() != item["sha256"]
                        or hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() != item["blob_sha"]):
                    raise ValueError(f"integridade divergente: {relative}")
                declared.add(relative)
                if item["role"] == "license":
                    own_licenses.add(relative)
            if set(source["license_paths"]) != own_licenses:
                raise ValueError("avisos de licenca nao correspondem aos arquivos")
            licenses.update(own_licenses)
            required_licenses.update(source.get("additional_license_paths", []))
        if not {"base/vercel-guidelines-license/LICENSE", "base/phosphor-license/LICENSE"}.issubset(required_licenses):
            raise ValueError("vinculo de atribuicao de terceiros ausente")
        if not required_licenses.issubset(licenses):
            raise ValueError("licenca adicional ausente")
        actual: set[str] = set()
        for path in safe(f"{prefix}/base").rglob("*"):
            if path.is_symlink():
                raise ValueError("symlink no acervo")
            if path.is_file():
                actual.add(path.relative_to(root / prefix).as_posix())
        if actual != declared:
            raise ValueError("arquivo ausente ou nao inventariado no acervo")
        servers = lock["mcp_servers"]
        if set(servers) != {"getdesign", "21st", "motionsites"}:
            raise ValueError("conjunto de MCPs divergente")
        for spec in servers.values():
            url = urlsplit(spec["url"])
            if (url.scheme != "https" or not url.hostname or url.username or url.password
                    or url.query or url.fragment or spec.get("authentication") != "oauth"):
                raise ValueError("endpoint/autenticacao MCP invalido")
        for filename, transport in (("mcp.json", "streamable-http"), (".mcp.json", "http")):
            config = load(filename)
            expected = {"mcpServers": {name: {"type": transport, "url": spec["url"]}
                                        for name, spec in servers.items()}}
            if filename == "mcp.json":
                expected["$schema"] = "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json"
            if config != expected:
                raise ValueError(f"{filename}: paridade, transporte ou campos nao autorizados")
        if load(".codex-plugin/plugin.json").get("mcpServers") != "./.mcp.json":
            raise ValueError("entrada MCP de compatibilidade Codex ausente")
    except (OSError, UnicodeError, ValueError, KeyError, TypeError, AttributeError) as error:
        errors.append(f"design: acervo/MCP invalido ({error})")
    return errors


def validate(root: Path) -> list[str]:
    """Valida apenas arquivos do pacote, sem rede ou escrita."""
    root = root.resolve()
    errors: list[str] = []

    def safe_path(relative: str) -> Path:
        path = root / relative
        if not path.resolve().is_relative_to(root):
            raise ValueError("caminho fora da raiz")
        current = path
        while current != root:
            if current.is_symlink():
                raise ValueError("link simbolico nao aceito na distribuicao")
            if current.parent == current:
                raise ValueError("caminho invalido")
            current = current.parent
        return path

    def read(relative: str) -> str:
        return safe_path(relative).read_text(encoding="utf-8")

    def load(relative: str) -> dict:
        obj = json.loads(read(relative), object_pairs_hook=unique_object)
        if not isinstance(obj, dict):
            raise ValueError("objeto esperado")
        return obj

    manifests: dict[str, dict] = {}
    for relative in MANIFESTS:
        try:
            manifest = load(relative)
            if manifest.get("name") != NAME:
                errors.append(f"{relative}: nome divergente")
            version = manifest.get("version")
            if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
                errors.append(f"{relative}: versao invalida")
            if not isinstance(manifest.get("description"), str) or not manifest["description"].strip():
                errors.append(f"{relative}: descricao ausente")
            manifests[relative] = manifest
        except (OSError, UnicodeError, ValueError):
            errors.append(f"{relative}: ausente, ilegivel ou JSON invalido")
    versions = [m.get("version") for m in manifests.values()]
    if versions and any(v != versions[0] for v in versions):
        errors.append("manifests: versoes divergentes")
    version = manifests.get("plugin.json", {}).get("version")
    if manifests.get(".codex-plugin/plugin.json", {}).get("skills") != "./skills/":
        errors.append(".codex-plugin/plugin.json: diretorio de skills divergente")

    for relative, expected in ((".agents/plugins/marketplace.json", {"source": "local", "path": "./"}),
                               (".claude-plugin/marketplace.json", "./")):
        try:
            catalog = load(relative)
            entries = catalog.get("plugins")
            if catalog.get("name") != NAME or not isinstance(entries, list) or len(entries) != 1:
                raise ValueError("catalogo invalido")
            if not isinstance(entries[0], dict) or entries[0].get("name") != NAME or entries[0].get("source") != expected:
                raise ValueError("plugin/raiz divergentes")
        except (OSError, UnicodeError, ValueError, TypeError):
            errors.append(f"{relative}: marketplace invalido")

    skills: dict[str, str] = {}
    try:
        directory = safe_path("skills")
        folders = sorted(directory.iterdir())
    except (OSError, ValueError):
        folders = []
        errors.append("skills: diretorio ausente/ilegivel")
    for folder in folders:
        if not folder.is_dir() or folder.is_symlink():
            errors.append(f"skills/{folder.name}: pasta de skill esperada")
            continue
        relative = f"skills/{folder.name}/SKILL.md"
        try:
            text = read(relative)
            parts = text.split("---\n", 2)
            if len(parts) != 3 or parts[0] or not parts[2].strip():
                raise ValueError("frontmatter/corpo ausente")
            fields: dict[str, str] = {}
            for line in parts[1].strip().splitlines():
                key, separator, value = line.partition(": ")
                if not separator or key in fields:
                    raise ValueError("metadado invalido/duplicado")
                fields[key] = scalar(value.strip())
            if fields.get("name") != folder.name or len(folder.name) > 64 or not re.fullmatch(SKILL_NAME, folder.name):
                raise ValueError("nome divergente")
            if not 1 <= len(fields.get("description", "").strip()) <= 1024:
                raise ValueError("descricao invalida")
            skills[folder.name] = text
        except (OSError, UnicodeError, ValueError):
            errors.append(f"{relative}: corpo/metadados invalidos ou ausentes")
    if not skills:
        errors.append("skills: nenhuma skill valida")

    docs: dict[str, str] = {}
    for relative in DOCS:
        try:
            docs[relative] = read(relative)
        except (OSError, UnicodeError, ValueError):
            errors.append(f"{relative}: ausente/ilegivel")
    readme = docs.get("README.md", "")
    rows = re.findall(r"^\| \[(" + SKILL_NAME + r")\]\((skills/[^)]+)\) \| ([^|]+) \| ([^|]+) \|$", readme, re.M)
    names = [row[0] for row in rows]
    if set(names) != set(skills) or len(names) != len(set(names)):
        errors.append("README.md: catalogo nominal divergente/duplicado")
    for name, path, trigger, responsibility in rows:
        if path != f"skills/{name}/SKILL.md" or not trigger.strip() or not responsibility.strip():
            errors.append(f"README.md: destino/gatilho/responsabilidade invalidos para {name}")
    if not isinstance(version, str) or f"Versao: {version}" not in readme:
        errors.append("README.md: versao divergente")

    template = docs.get("templates/AGENTS.md", "")
    required_fields = ("PROJETO:", "REPOSITORIO_OFICIAL:", "BRANCH_OFICIAL:", "DOCUMENTACAO_LOCAL:",
                       "PROTECOES_LOCAIS:", f"PADRAO_REPOSITORIO: https://github.com/romulorenatoss-maker/{NAME}",
                       "PADRAO_REF: main", "PADRAO_ENTRADA: README.md", "SETUP_PADRAO:")
    if any(field not in template for field in required_fields):
        errors.append("templates/AGENTS.md: identidade/ponte/protecao incompleta")
    start = template.partition("PROJETO:")[0]
    if start.splitlines()[2:3] != ["## Responder e continuar"]:
        errors.append("templates/AGENTS.md: continuidade deve abrir o modelo")
    for rule in ("Vale para qualquer IA", "fila de Perguntas por modulo", "no mesmo turno",
                 "siga o proximo autorizado", "conferencia do fiscal", "## Antes de editar", "versao ativa no cliente", "skill vigente pertinente",
                 "indice de `analisar`", "abrir DOCUMENTACAO_LOCAL", "dono da regra",
                 "usar `verificar`", "## Pedido de execucao", "executar e verificar",
                 "Nao encerrar sugerindo", "impedimento concreto", "sem marcar como concluido"):
        if rule not in start:
            errors.append(f"templates/AGENTS.md: regra de entrada ausente: {rule}")
    skill_list = re.compile(r"^\s*-\s+(?:" + "|".join(re.escape(name) for name in skills) + r")\s*$", re.M)
    if len(template.splitlines()) > 40 or SKILL_REF.search(template) or skill_list.search(template):
        errors.append("templates/AGENTS.md: deixou de ser minimo ou duplicou skills")
    if re.search(r"\b\d+ skills\b|VERSAO_MINIMA|plugin (?:install|add|update|marketplace)", template):
        errors.append("templates/AGENTS.md: catalogo/instalacao/versao duplicados")
    if "0393" not in template or "protecoes locais" not in template.lower():
        errors.append("templates/AGENTS.md: protecao ausente")
    if docs.get("templates/CLAUDE.md", "") != "@AGENTS.md\n":
        errors.append("templates/CLAUDE.md: ponte deve ser @AGENTS.md e quebra de linha")
    if "README.md" not in docs.get("AGENTS.md", "") or "templates/AGENTS.md" not in docs.get("AGENTS.md", ""):
        errors.append("AGENTS.md: dono central/template nao distinguidos")
    if not re.search(r"\[README.md\]\(README.md\)", docs.get("INSTALL.md", "")):
        errors.append("INSTALL.md: nao aponta para catalogo central")
    if skill_list.search(docs.get("INSTALL.md", "")):
        errors.append("INSTALL.md: catalogo duplicado")

    texts = {**docs, **{f"skills/{n}/SKILL.md": t for n, t in skills.items()}}
    for name in skills:
        for resource in (root / "skills" / name).rglob("*.md"):
            relative = resource.relative_to(root).as_posix()
            if relative in texts:
                continue
            try:
                texts[relative] = read(relative)
            except (OSError, UnicodeError, ValueError):
                errors.append(f"{relative}: recurso ausente/ilegivel ou inseguro")
    for relative, text in texts.items():
        unknown = set(SKILL_REF.findall(text)) - set(skills) - {NAME}
        if unknown:
            errors.append(f"{relative}: skill desconhecida: {', '.join(sorted(unknown))}")
        for count in re.findall(r"\b(\d+) skills\b", text):
            if int(count) != len(skills):
                errors.append(f"{relative}: contagem desatualizada")
        for link in re.findall(r"\[[^\]]*\]\(([^ )]+)\)", text):
            if "://" in link or link.startswith("#"):
                continue
            target = (Path(relative).parent / link.split("#", 1)[0]).as_posix()
            try:
                if not safe_path(target).is_file():
                    raise ValueError("alvo nao e arquivo")
            except (OSError, ValueError):
                errors.append(f"{relative}: link local invalido: {link}")
    for owner, targets in ROUTES.items():
        for target in targets:
            owner_text = skills.get(owner, "")
            if target not in skills or not (f"`{target}`" in owner_text or f"../{target}/SKILL.md" in owner_text):
                errors.append(f"roteamento: {owner} nao referencia {target}")
    for name, fragments in {
        "analisar": ("SEM_PREVISAO_NA_SKILL", "0393", "../../references/ARQUITETURA.md"),
        "iniciar-projeto": ("../../templates/AGENTS.md", "../../templates/CLAUDE.md", "0393"),
        "auditar-projeto": ("../../references/ARQUITETURA.md", "../../references/DOCUMENTACAO.md"),
        "documentacao": ("../../references/DOCUMENTACAO.md",),
    }.items():
        if any(fragment not in skills.get(name, "") for fragment in fragments):
            errors.append(f"{name}: referencia/gate obrigatorio ausente")
    # Distribuicao das responsabilidades, nao certificacao de runtime ou obediencia da IA.
    if "## Instancia e fonte ativa verificaveis" not in skills.get("prototipo-real", ""):
        errors.append("prototipo-real: fonte dona da paridade ausente")
    if "### Preservacao por estagio e retirada apos aceite" not in skills.get("prototipo-real", ""):
        errors.append("prototipo-real: fonte dona da preservacao por estagio ausente")
    for consumer in ("construir", "verificar"):
        if "../prototipo-real/SKILL.md#preservacao-por-estagio-e-retirada-apos-aceite" not in skills.get(consumer, ""):
            errors.append(f"{consumer}: ponte para preservacao por estagio ausente")
    if "## Integracao de trabalhos concorrentes" not in skills.get("construir", ""):
        errors.append("construir: integracao concorrente ausente")
    for consumer in ("analisar", "interface", "verificar", "documentacao"):
        if "../prototipo-real/SKILL.md#" not in skills.get(consumer, ""):
            errors.append(f"{consumer}: ponte para paridade ausente")
    # Fonte dona de propriedade/retirada de dados e seus encaminhamentos.
    dados = docs.get("references/DADOS.md", "")
    for heading in ("## Reutilizacao e propriedade de dados", "## Retirada segura de dados e modulos",
                    "## Perfil de comunicacao e chat"):
        if heading not in dados:
            errors.append(f"references/DADOS.md: secao dona ausente: {heading[3:]}")
    for consumer in ("analisar", "construir", "verificar", "auditar-projeto"):
        if "../../references/DADOS.md#re" not in skills.get(consumer, ""):
            errors.append(f"{consumer}: ponte para propriedade de dados ausente")
    # Contratos de preenchimento e suas fontes donas devem viajar no pacote.
    # Presenca/roteamento textual nao valida valores locais ou obediencia do fiscal.
    local_contracts = {
        "references/ARQUITETURA.md": ("## Padrao tecnico local",
                                    "### Exemplos de modulo financeiro por stack"),
        "references/DOCUMENTACAO.md": ("## Padroes locais preenchiveis",),
        "templates/PADRAO_TECNICO.md": ("## Stack por escopo", "## Estrutura e nomes",
                                      "## Referencias por linguagem", "## Verificacao e fiscal"),
        "templates/PADRAO_VISUAL.md": ("## Entrada unica e indice de consulta",
                                     "## Setup e decisoes vigentes", "## Matriz de cobertura",
                                     "## Ficha de peca", "## Matriz de composicao", "## Mapa visual da tela",
                                     "### Aplicacao em botoes, campos e colunas",
                                     "## Medidas e evidencia", "### Densidade de listas e tabelas",
                                     "## Diferencas e excecoes", "## Cobertura e conferencia"),
        "skills/interface/SKILL.md": ("### Consulta unica dos padroes visuais",
                                     "### Catalogo local e promocao de uma peca",
                                     "### Ciclo de vida de uma peca",
                                     "### Mapa visual documentado da tela",
                                     "### Conferencia integral em cada passagem",
                                     "### Consulta e justificativa antes da escrita",
                                     "### Setup visual por referencia",
                                     "### Proposta estrutural quando falta referencia",
                                     "### Registro progressivo das decisoes visuais",
                                     "### Matriz de composicao e medidas verificaveis",
                                     "### Desktop e mobile no mesmo padrao",
                                     "### Contrato de listas e carregamento",
                                     "### Trava de encerramento da revisao visual"),
        "skills/verificar/SKILL.md": ("## Conferencia obrigatoria do fiscal",
                                     "### Cobertura do inventario de desempenho",
                                     "### Cobertura do mapa visual e dos estados",
                                     "### Conferencia da composicao e das medidas"),
    }
    for relative, headings in local_contracts.items():
        for heading in headings:
            if heading not in texts.get(relative, "").splitlines():
                errors.append(f"{relative}: contrato local ausente: {heading.lstrip('# ')}")
    for template_name, owner in (("PADRAO_TECNICO.md", "references/ARQUITETURA.md"),
                                  ("PADRAO_VISUAL.md", "skills/interface/SKILL.md")):
        for consumer in ("skills/iniciar-projeto/SKILL.md", "references/DOCUMENTACAO.md", owner):
            if f"templates/{template_name})" not in texts.get(consumer, ""):
                errors.append(f"{consumer}: ponte para {template_name} ausente")
    for consumer in ("analisar", "iniciar-projeto", "construir", "verificar"):
        if "../../references/DOCUMENTACAO.md#padroes-locais-preenchiveis)" not in skills.get(consumer, ""):
            errors.append(f"{consumer}: consulta aos padroes locais ausente")
    # As entradas apontam para os contratos donos, sem duplicar regras no bootstrap/fiscal.
    # Esta guarda detecta perda de distribuicao; nao mede pixels nem avalia decisoes de um agente.
    visual_routes = {
        "skills/interface/SKILL.md": ("../../templates/PADRAO_VISUAL.md#entrada-unica-e-indice-de-consulta",
                                     "../../templates/PADRAO_VISUAL.md#matriz-de-cobertura",
                                     "../../templates/PADRAO_VISUAL.md#aplicacao-em-botoes-campos-e-colunas",
                                     "../../templates/PADRAO_VISUAL.md#mapa-visual-da-tela"),
        "skills/analisar/SKILL.md": ("../interface/SKILL.md#consulta-unica-dos-padroes-visuais",
                                    "../interface/SKILL.md#conferencia-integral-em-cada-passagem",
                                    "../interface/SKILL.md#proposta-estrutural-quando-falta-referencia"),
        "skills/iniciar-projeto/SKILL.md": ("../interface/SKILL.md#setup-visual-por-referencia",),
        "skills/construir/SKILL.md": ("../interface/SKILL.md#registro-progressivo-das-decisoes-visuais",
                                     "../interface/SKILL.md#mapa-visual-documentado-da-tela",
                                     "../interface/SKILL.md#consulta-unica-dos-padroes-visuais",
                                     "../interface/SKILL.md#conferencia-integral-em-cada-passagem",
                                     "../interface/SKILL.md#proposta-estrutural-quando-falta-referencia",
                                     "../interface/SKILL.md#consulta-e-justificativa-antes-da-escrita"),
        "skills/documentacao/SKILL.md": ("../interface/SKILL.md#registro-progressivo-das-decisoes-visuais",),
        "skills/verificar/SKILL.md": ("../interface/SKILL.md#matriz-de-composicao-e-medidas-verificaveis",
                                     "../interface/SKILL.md#registro-progressivo-das-decisoes-visuais",
                                     "../interface/SKILL.md#mapa-visual-documentado-da-tela",
                                     "../interface/SKILL.md#consulta-unica-dos-padroes-visuais",
                                     "../interface/SKILL.md#conferencia-integral-em-cada-passagem",
                                     "../interface/SKILL.md#proposta-estrutural-quando-falta-referencia",
                                     "../interface/SKILL.md#consulta-e-justificativa-antes-da-escrita",
                                     "../interface/SKILL.md#trava-de-encerramento-da-revisao-visual"),
        "references/DOCUMENTACAO.md": ("../skills/interface/SKILL.md#registro-progressivo-das-decisoes-visuais",
                                       "../skills/interface/SKILL.md#mapa-visual-documentado-da-tela",
                                       "../skills/interface/SKILL.md#consulta-unica-dos-padroes-visuais",
                                       "../skills/interface/SKILL.md#conferencia-integral-em-cada-passagem",
                                       "../skills/interface/SKILL.md#matriz-de-composicao-e-medidas-verificaveis"),
        "templates/PADRAO_VISUAL.md": ("../skills/interface/SKILL.md#setup-visual-por-referencia",
                                      "../skills/interface/SKILL.md#consulta-unica-dos-padroes-visuais",
                                      "../skills/interface/SKILL.md#conferencia-integral-em-cada-passagem",
                                      "../skills/interface/SKILL.md#mapa-visual-documentado-da-tela",
                                      "../skills/interface/SKILL.md#consulta-e-justificativa-antes-da-escrita",
                                      "../skills/interface/SKILL.md#registro-progressivo-das-decisoes-visuais"),
    }
    for consumer, targets in visual_routes.items():
        for target in targets:
            if f"]({target})" not in texts.get(consumer, ""):
                errors.append(f"{consumer}: ponte para contrato visual ausente: {target.split('#', 1)[1]}")
    # Protege o indice unico e o mapa distribuidos, nao a descoberta/medicao de uma tela.
    visual_template = docs.get("templates/PADRAO_VISUAL.md", "")
    visual_index = visual_template.partition("## Matriz de cobertura\n")[2].partition("\n## ")[0]
    visual_groups = re.findall(r"^\| (GV-\d{2}) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|$",
                               visual_index, re.M)
    expected_groups = {f"GV-{number:02d}" for number in range(1, 17)}
    if (len(visual_groups) != len(expected_groups)
            or {row[0] for row in visual_groups} != expected_groups
            or any(not cell.strip() for row in visual_groups for cell in row[1:])):
        errors.append("templates/PADRAO_VISUAL.md: grupos GV-01..GV-16 ausentes, duplicados ou incompletos")
    visual_map = visual_template.partition("## Mapa visual da tela\n")[2].partition("\n## ")[0]
    for field in ("Grupos e presenca", "Contrato visual", "Selecao", "Fonte efetivamente usada",
                  "Conformidade e evidencia"):
        if f"| {field} |" not in visual_map:
            errors.append(f"templates/PADRAO_VISUAL.md: campo separado do mapa ausente: {field}")
    # Preserva o contrato de cobertura e seus encaminhamentos, nao a execucao
    # da descoberta, fiscalizacao ou testes em uma tela consumidora.
    coverage_contracts = {
        "skills/analisar/SKILL.md": "## Cobertura integral da tela por dominio",
        "references/DOCUMENTACAO.md": "### Cobertura da tela por dominio",
        "skills/seguranca/SKILL.md": "## Triagem de seguranca da tela inteira",
        "skills/verificar/SKILL.md": "### Cobertura integral da tela por dominio",
        "skills/prototipo-real/SKILL.md": "## Conferencia antes do fechamento do prototipo",
    }
    for owner, heading in coverage_contracts.items():
        if heading not in texts.get(owner, "").splitlines():
            errors.append(f"{owner}: contrato de cobertura ausente: {heading.lstrip('# ')}")
    coverage_anchor = "#cobertura-integral-da-tela-por-dominio"
    coverage_record = "#cobertura-da-tela-por-dominio"
    coverage_routes = {
        "README.md": ("skills/analisar/SKILL.md" + coverage_anchor,
                      "skills/verificar/SKILL.md" + coverage_anchor,
                      "skills/prototipo-real/SKILL.md#conferencia-antes-do-fechamento-do-prototipo"),
        "skills/analisar/SKILL.md": ("../../references/DOCUMENTACAO.md" + coverage_record,
                                    "../verificar/SKILL.md" + coverage_anchor),
        "references/DOCUMENTACAO.md": ("../skills/analisar/SKILL.md" + coverage_anchor,
                                       "../skills/verificar/SKILL.md" + coverage_anchor),
        "templates/PADRAO_TECNICO.md": ("../skills/analisar/SKILL.md" + coverage_anchor,),
        "skills/construir/SKILL.md": ("../analisar/SKILL.md" + coverage_anchor,),
        "skills/interface/SKILL.md": ("../analisar/SKILL.md" + coverage_anchor,),
        "skills/seguranca/SKILL.md": ("../analisar/SKILL.md" + coverage_anchor,),
        "skills/desempenho-mobile/SKILL.md": ("../analisar/SKILL.md" + coverage_anchor,),
        "skills/desempenho-mobile/references/construcao.md": ("../../analisar/SKILL.md" + coverage_anchor,),
        "skills/desempenho-mobile/references/medicao-aceite.md": ("../../analisar/SKILL.md" + coverage_anchor,),
        "references/SEGURANCA.md": ("../skills/seguranca/SKILL.md#triagem-de-seguranca-da-tela-inteira",),
        "skills/verificar/SKILL.md": ("../analisar/SKILL.md" + coverage_anchor,
                                     "../../references/DOCUMENTACAO.md" + coverage_record,
                                     "../seguranca/SKILL.md#triagem-de-seguranca-da-tela-inteira"),
        "skills/prototipo-real/SKILL.md": ("../analisar/SKILL.md" + coverage_anchor,
                                         "../verificar/SKILL.md" + coverage_anchor),
    }
    for consumer, targets in coverage_routes.items():
        for target in targets:
            if f"]({target})" not in texts.get(consumer, ""):
                errors.append(f"{consumer}: ponte para cobertura integral ausente: {target}")
    coverage_document = texts.get("references/DOCUMENTACAO.md", "")
    coverage_section = coverage_document.partition("### Cobertura da tela por dominio\n")[2].partition("\n## ")[0]
    for field in ("Capacidade e locais", "Descoberta e esperado", "Dominio e fonte",
                  "Aplicabilidade", "Implementacao e estagio", "Verificacao e evidencia",
                  "Achado e encaminhamento"):
        if f"| {field} |" not in coverage_section:
            errors.append(f"references/DOCUMENTACAO.md: campo separado da cobertura ausente: {field}")
    # O pacote deve distribuir a receita e os instrumentos, sem certificar apps.
    mobile_root = "skills/desempenho-mobile"
    mobile_contracts = {
        f"{mobile_root}/SKILL.md": ("## Procedimento obrigatorio", "## Perfis de tecnologia",
                                  "## Documentos e arquivos desde a primeira capacidade",
                                  "## Conferencia e estados de entrega"),
        f"{mobile_root}/references/construcao.md": ("## Inventario de desempenho por tela e recurso",
                                                   "### Achados e proposta de ajuste",
                                                   "## Criterios de desempenho",
                                                   "## Perfil e estrutura", "## Sequencia de abertura",
                                                   "## Preparacao do APK"),
        f"{mobile_root}/references/offline-atualizacao.md": ("## Persistencia e sessao local",
                                                            "## Operacao e sincronizacao",
                                                            "## Atualizacao automatica desde a primeira versao",
                                                            "## Canais de distribuicao"),
        f"{mobile_root}/references/medicao-aceite.md": ("## Contrato de medicao", "## Orcamentos iniciais",
                                                       "## Conferencia do inventario",
                                                       "## Cenarios de aceite", "## Avaliador de evidencias"),
        "templates/PADRAO_TECNICO.md": ("## Execucao web mobile e desempenho", "### Abertura e resposta",
                                      "### Inventario de desempenho",
                                      "### Offline e sincronizacao", "### Atualizacao e pacote"),
    }
    for relative, headings in mobile_contracts.items():
        for heading in headings:
            if heading not in texts.get(relative, "").splitlines():
                errors.append(f"{relative}: contrato mobile ausente: {heading.lstrip('# ')}")
    mobile_routes = {
        "references/ARQUITETURA.md": "../skills/desempenho-mobile/references/construcao.md#perfil-e-estrutura",
        "references/DADOS.md": "../skills/desempenho-mobile/references/offline-atualizacao.md#persistencia-e-sessao-local",
        "references/DOCUMENTACAO.md": "../skills/desempenho-mobile/SKILL.md#documentos-e-arquivos-desde-a-primeira-capacidade",
        "templates/PADRAO_TECNICO.md": "../skills/desempenho-mobile/SKILL.md",
        "skills/construir/SKILL.md": "../desempenho-mobile/references/offline-atualizacao.md#operacao-e-sincronizacao",
        "skills/verificar/SKILL.md": "../desempenho-mobile/references/medicao-aceite.md#cenarios-de-aceite",
    }
    for consumer, target in mobile_routes.items():
        if f"]({target})" not in texts.get(consumer, ""):
            errors.append(f"{consumer}: ponte para contrato mobile ausente")
    # Protege a cobertura distribuida; nao valida inventarios ou desempenho de consumidores.
    inventory_anchor = "#inventario-de-desempenho-por-tela-e-recurso"
    review_anchor = "#conferencia-do-inventario"
    performance_routes = {
        f"{mobile_root}/SKILL.md": ("references/construcao.md" + inventory_anchor,
                                   "references/medicao-aceite.md" + review_anchor),
        f"{mobile_root}/references/construcao.md": ("../../../templates/PADRAO_TECNICO.md#inventario-de-desempenho",
                                                   "medicao-aceite.md" + review_anchor),
        f"{mobile_root}/references/medicao-aceite.md": ("construcao.md" + inventory_anchor,
                                                       "construcao.md#achados-e-proposta-de-ajuste"),
        "templates/PADRAO_TECNICO.md": ("../skills/desempenho-mobile/references/construcao.md" + inventory_anchor,),
        "references/DOCUMENTACAO.md": ("../skills/desempenho-mobile/references/construcao.md" + inventory_anchor,),
        "references/DADOS.md": ("../skills/desempenho-mobile/references/construcao.md" + inventory_anchor,),
        "skills/analisar/SKILL.md": ("../desempenho-mobile/references/construcao.md" + inventory_anchor,),
        "skills/construir/SKILL.md": ("../desempenho-mobile/references/construcao.md" + inventory_anchor,),
        "skills/interface/SKILL.md": ("../desempenho-mobile/references/construcao.md" + inventory_anchor,),
        "skills/verificar/SKILL.md": ("../desempenho-mobile/references/medicao-aceite.md" + review_anchor,),
    }
    for consumer, targets in performance_routes.items():
        for target in targets:
            if f"]({target})" not in texts.get(consumer, ""):
                errors.append(f"{consumer}: ponte para inventario/fiscal de desempenho ausente: {target}")
    criteria_text = texts.get(f"{mobile_root}/references/construcao.md", "")
    criteria_rows = re.findall(r"^\| (PERF-[^|\s]+) \| ([^|\n]*) \| ([^|\n]*) \|$", criteria_text, re.M)
    expected_criteria = {f"PERF-{number:02d}" for number in range(1, 32)}
    if (len(criteria_rows) != len(expected_criteria)
            or {row[0] for row in criteria_rows} != expected_criteria
            or any(not condition.strip() or not evidence.strip() for _, condition, evidence in criteria_rows)):
        errors.append("desempenho-mobile: criterios PERF-01..PERF-31 ausentes, duplicados ou incompletos")
    for owner in (f"{mobile_root}/references/construcao.md", "templates/PADRAO_TECNICO.md"):
        for field in ("Aplicabilidade", "Implementacao", "Verificacao"):
            if f"| {field} |" not in texts.get(owner, ""):
                errors.append(f"{owner}: campo separado do inventario ausente: {field}")
    try:
        if not read(f"{mobile_root}/scripts/verificar_desempenho.py").strip():
            raise ValueError("avaliador vazio")
        profile = load(f"{mobile_root}/assets/perfil-desempenho.exemplo.json")
        if profile.get("state") != "PROPOSTO" or not profile.get("budgets") or not profile.get("required_checks"):
            raise ValueError("exemplo nao pode simular perfil aprovado")
    except (OSError, UnicodeError, ValueError):
        errors.append("desempenho-mobile: avaliador/perfil de exemplo ausente ou invalido")
    errors.extend(validate_design_bundle(root))
    design_routes = {
        "skills/interface/SKILL.md": ("references/design-metodo.md", "references/design-perfis.md",
                                      "references/design-base.md", "references/design-catalogo.md",
                                      "references/design-fontes-mcp.md", "references/fontes.lock.json"),
        "skills/verificar/SKILL.md": ("../interface/references/design-metodo.md",),
        "templates/PADRAO_VISUAL.md": ("../skills/interface/references/design-metodo.md",),
        "INSTALL.md": ("skills/interface/references/design-fontes-mcp.md",),
    }
    for consumer, targets in design_routes.items():
        for target in targets:
            if f"]({target})" not in texts.get(consumer, ""):
                errors.append(f"{consumer}: ponte obrigatoria de design ausente: {target}")
    entry_routes = {
        "README.md": ("docs/historico-distribuicao.md", "skills/iniciar-projeto/SKILL.md#setup-verificavel-pos-instalacao",
                      "skills/interface/SKILL.md#rota-visual-curta", "skills/prototipo-real/SKILL.md#front-end-primeiro-na-fonte-ativa"),
        "INSTALL.md": ("skills/iniciar-projeto/SKILL.md#setup-verificavel-pos-instalacao",),
        "skills/analisar/SKILL.md": ("../interface/SKILL.md#rota-visual-curta",
                                     "../../references/ARQUITETURA.md#catalogo-condicional-de-criacao"),
        "skills/prototipo-real/SKILL.md": ("../verificar/SKILL.md#checklist-de-fechamento-por-edicao",
                                           "../interface/SKILL.md#edicao-pontual-e-previa-quando-necessaria"),
        "skills/verificar/SKILL.md": ("references/cenarios.md", "../interface/SKILL.md#edicao-pontual-e-previa-quando-necessaria"),
    }
    for owner, targets in entry_routes.items():
        for target in targets:
            if f"]({target})" not in texts.get(owner, ""):
                errors.append(f"{owner}: ponte da rota curta ausente: {target}")
    for name, fragments in {
        "iniciar-projeto": ("## Setup verificavel pos-instalacao", "FONTE_CONSULTADA", "INSTALADO", "ATIVO", "DNA_ID"),
        "interface": ("## Rota visual curta", "EDICAO_PEQUENA", "somente a pergunta final e dispensada", "Silencio passivo, novo pedido", "**Aprovar esta revisao**", "**Adiar sem aprovar**", "seletor/modal nativo"),
        "prototipo-real": ("## Front-end primeiro na fonte ativa", "Nao criar HTML avulso", "dados ficticios"),
        "construir": ("### Passagem de vez e commit seletivo", "liberar somente a propria reserva", "Separar hunks"),
        "verificar": ("## Checklist de fechamento por edicao", "reprovar copia visual", "outro agente quando permitido"),
    }.items():
        if any(fragment.casefold() not in skills.get(name, "").casefold() for fragment in fragments):
            errors.append(f"{name}: regra operacional da rota curta ausente")
    economy_routes = {
        "skills/analisar/SKILL.md": "../economia-de-tokens/SKILL.md",
        "skills/construir/SKILL.md": "../economia-de-tokens/SKILL.md",
        "skills/iniciar-projeto/SKILL.md": "../economia-de-tokens/SKILL.md",
        "skills/interface/references/design-fontes-mcp.md": "../../economia-de-tokens/SKILL.md",
        "skills/verificar/SKILL.md": "../economia-de-tokens/SKILL.md#conferencia-de-economia-e-continuidade",
        "skills/economia-de-tokens/SKILL.md": "references/clientes.md",
    }
    for consumer, target in economy_routes.items():
        if f"]({target})" not in texts.get(consumer, ""):
            errors.append(f"{consumer}: ponte obrigatoria de economia ausente: {target}")
    economy_client = texts.get("skills/economia-de-tokens/references/clientes.md", "")
    if re.findall(r"^\| (R[0-3]) ", economy_client, re.M) != ["R3", "R2", "R0", "R1"]:
        errors.append("economia-de-tokens: niveis ou precedencia da matriz divergentes")
    if "](references/clientes.md#roteamento-de-capacidade-por-situacao)" not in skills.get("economia-de-tokens", ""):
        errors.append("economia-de-tokens: rota da matriz por situacao ausente")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    errors = validate(args.root)
    if errors:
        print("FALHOU — validacao estrutural")
        for error in errors:
            print(f"- {error}")
        return 1
    print("PASSOU — manifests, catalogo central, skills, templates, links, roteamento, acervo e paridade MCP.")
    print("Nao certifica ativacao no host, comportamento do agente, telas ou bloqueio universal de escrita.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
