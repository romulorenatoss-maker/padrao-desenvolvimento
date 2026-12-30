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
FORMATO_LIVRE = ("desempenho-mobile", "docker-portabilidade", "motion-principles")
TITULOS = ("Quando usar", "Consulte antes", "Passos", "Perguntas ao responsavel", "Onde documentar",
           "O fiscal confere", "Sem recurso")
ROUTES = {
    "fila-de-pedidos": ("analisar", "especificar", "verificar", "fiscal", "documentacao", "salvar-no-git"),
    "analisar": ("fila-de-pedidos", "especificar", "atualizar-versao", "backup-recuperacao", "verificar"),
    "atualizar-versao": ("fila-de-pedidos", "auditar-projeto", "iniciar-projeto"),
    "especificar": ("tipos-de-tela", "fila-de-pedidos", "construir", "offline-app"),
    "tipos-de-tela": ("interface", "medir-tela", "especificar", "fiscal"),
    "medir-tela": ("tipos-de-tela", "interface", "fila-de-pedidos", "especificar"),
    "interface": ("tipos-de-tela", "medir-tela", "motion-principles", "desempenho-mobile"),
    "prototipo": ("prototipo-real", "tipos-de-tela", "fila-de-pedidos", "medir-tela", "especificar"),
    "prototipo-real": ("prototipo", "banco-de-dados", "seguranca", "salvar-no-git", "verificar"),
    "construir": ("analisar", "especificar", "molde-de-modulo", "mapa-de-linhas", "verificar", "leveza",
                  "interface", "desempenho-mobile"),
    "molde-de-modulo": ("banco-de-dados", "seguranca", "mapa-de-linhas", "offline-app"),
    "banco-de-dados": ("seguranca", "documentacao", "prototipo-real"),
    "mapa-de-linhas": ("documentacao", "fiscal"),
    "seguranca": ("molde-de-modulo", "banco-de-dados", "verificar"),
    "leveza": ("desempenho-mobile", "fiscal", "banco-de-dados"),
    "offline-app": ("especificar", "desempenho-mobile", "molde-de-modulo", "fiscal"),
    "documentacao": ("mapa-de-linhas", "fila-de-pedidos", "analisar", "especificar", "interface"),
    "dividir-agentes": ("duas-ias", "fiscal", "economia-de-tokens"),
    "duas-ias": ("salvar-no-git", "dividir-agentes", "fila-de-pedidos"),
    "verificar": ("fiscal", "construir", "fila-de-pedidos", "analisar", "especificar", "interface",
                  "backup-recuperacao", "desempenho-mobile"),
    "fiscal": ("verificar", "salvar-no-git", "duas-ias", "mapa-de-linhas", "leveza"),
    "salvar-no-git": ("fiscal", "fila-de-pedidos", "duas-ias", "prototipo-real"),
    "iniciar-projeto": ("auditar-projeto", "atualizar-versao", "analisar", "backup-recuperacao"),
    "auditar-projeto": ("iniciar-projeto", "fila-de-pedidos", "documentacao"),
    "evoluir-padrao": ("atualizar-versao", "iniciar-projeto"),
    "desempenho-mobile": ("analisar", "construir", "documentacao", "seguranca", "verificar", "interface"),
}
# Texto que cada skill dona precisa manter no SKILL.md (comparacao sem diferenciar maiusculas).
FRAGMENTS = {
    "fila-de-pedidos": ("Ultimo numero usado", "ABERTO", "FEITO_AGUARDA_OK", "APROVADO_FALTA_DOCUMENTAR",
                        "A_CONFIRMAR", "APROVADO_AUTO", "voce pediu", "Fila:", "references/detalhes.md"),
    "especificar": ("precisa existir agora", "Vou construir", "NAO vou construir",
                    "references/banco-de-perguntas.md", "No máximo 5 perguntas por pedido",
                    "Confirmar sempre a finalidade", "inclusive no protótipo"),
    "tipos-de-tela": ("Gravo como padrao", "references/detalhes.md"),
    "medir-tela": ("Padronizo a tela inteira", "EDICAO_PEQUENA"),
    "molde-de-modulo": ("references/detalhes.md",),
    "offline-app": ("references/detalhes.md", "Mudo em todos agora"),
    "dividir-agentes": ("Papel", "Escreve", "Consulta", "Contrato", "Devolve", "um escritor por arquivo",
                        "sem fiscal separado"),
    "duas-ias": ("VENCIDO", "nunca sobrescrever", "references/registro.md",
                 "liberar somente a propria reserva"),
    "fiscal": ("[maquina]", "[leitura]", "references/lista.md", "sem fiscal separado",
               "reprovar copia visual"),
    "verificar": ("NAO_EXECUTADO", "nove etapas", "em paralelo", "scripts/validar.py",
                  "references/detalhes.md#execucao-das-nove-etapas", "NAO_SE_APLICA"),
    "salvar-no-git": ("Pedido N", "Separar hunks"),
    "atualizar-versao": ("padronizo agora",),
    "leveza": ("select *",),
    "iniciar-projeto": ("FONTE_CONSULTADA", "INSTALADO", "ATIVO", "DNA_ID"),
    "prototipo": ("Nao criar HTML avulso", "dados ficticios"),
    "analisar": ("cobertura integral da tela por dominio", "references/detalhes.md#roteiro-do-pedido-ao-atendimento"),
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


def document_section(text: str, heading: str) -> str:
    """Recorta uma secao do formato Markdown usado no pacote, sem interpretar regras."""
    level = len(heading) - len(heading.lstrip("#"))
    body = text.partition(heading + "\n")[2]
    return re.split(r"\n#{1," + str(level) + r"} ", body, maxsplit=1)[0]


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
    descriptions: dict[str, str] = {}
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
            descriptions[folder.name] = fields["description"].strip()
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
                       "FILA_DE_PEDIDOS:", "PADRAO_TECNICO:", "PADRAO_VISUAL:", "VERIFICADORES:",
                       "PROTECOES_LOCAIS:", f"PADRAO_REPOSITORIO: https://github.com/romulorenatoss-maker/{NAME}",
                       "PADRAO_REF: main", "PADRAO_ENTRADA: README.md", "SETUP_PADRAO:")
    if any(field not in template for field in required_fields):
        errors.append("templates/AGENTS.md: identidade/ponte/protecao incompleta")
    if template.splitlines()[:1] != ["# AGENTS.md \u2014 identidade e indice do projeto"]:
        errors.append("templates/AGENTS.md: titulo do modelo divergente")
    for rule in ("Vale igual para Claude e Codex", "abra so a skill", "Sem a fonte obrigatoria", "Sem recurso",
                 "executar e verificar", "impedimento concreto", "sem marcar como concluido"):
        if rule not in template:
            errors.append(f"templates/AGENTS.md: regra de entrada ausente: {rule}")
    # Indice "Vai fazer | Abra a skill | Depois": mesma lista de nomes da pasta skills e do catalogo.
    index_header = "| Vai fazer | Abra a skill | Depois |\n"
    index_rows = re.findall(r"^\| ([^|\n]+) \| ([^|\n]+) \| ([^|\n]+) \|$",
                            template.partition(index_header)[2], re.M)
    index_names = [row[1].strip() for row in index_rows]
    if index_header not in template:
        errors.append("templates/AGENTS.md: tabela indice ausente")
    elif (not index_rows or not index_rows[0][0].startswith("Toda mensagem do responsavel")
          or index_names[0] != "fila-de-pedidos"):
        errors.append("templates/AGENTS.md: a primeira linha do indice deve ser a fila de pedidos")
    for name in sorted(set(index_names) - set(skills)):
        errors.append(f"templates/AGENTS.md: indice cita skill inexistente: {name}")
    if set(skills) - set(index_names) or len(index_names) != len(set(index_names)):
        errors.append("templates/AGENTS.md: indice divergente da pasta skills ou duplicado")
    # Estas guardas distribuem o procedimento; nao provam leitura nem instalam hook.
    entry_rows = [row for row in index_rows if row[0].startswith("Comecar qualquer tarefa")]
    if len(entry_rows) != 1 or entry_rows[0][1].strip() != "analisar":
        errors.append("templates/AGENTS.md: inicio de tarefa deve encaminhar para analisar")
    startup = re.search(r"^INICIO E RETOMADA: ([^\n]+)", template, re.M)
    if not startup or not all(part in startup.group(1) for part in
                              ("reler este AGENTS", "antes de escrever", "analisar")):
        errors.append("templates/AGENTS.md: bloco direto de inicio e retomada incompleto")
    trace_entry = re.search(r"^RASTREABILIDADE: ([^\n]+)", template, re.M)
    if not trace_entry or not all(part in trace_entry.group(1).casefold() for part in
                                  ("documentacao", "sumario", "fiscal", "perguntas/aprovacoes", "etapa")):
        errors.append("templates/AGENTS.md: bloco direto de rastreabilidade incompleto")
    closure = re.search(r"^FECHAMENTO[^\n]+", template, re.M)
    if not closure or not re.search(r"->\s*documentacao\b.*?->\s*fiscal\b.*?->\s*salvar-no-git\b",
                                    closure.group(0)):
        errors.append("templates/AGENTS.md: fechamento exige documentacao -> fiscal -> salvar-no-git")
    skill_list = re.compile(r"^\s*-\s+(?:" + "|".join(re.escape(name) for name in skills) + r")\s*$", re.M)
    if len(template.splitlines()) > 70 or SKILL_REF.search(template):
        errors.append("templates/AGENTS.md: passou do teto ou aponta caminho de skill")
    if re.search(r"\b\d+ skills\b|VERSAO_MINIMA|plugin (?:install|add|update|marketplace)", template):
        errors.append("templates/AGENTS.md: catalogo/instalacao/versao duplicados")
    if "0393" not in template or "protecoes locais" not in template.lower():
        errors.append("templates/AGENTS.md: protecao ausente")
    if docs.get("templates/CLAUDE.md", "") != "@AGENTS.md\n":
        errors.append("templates/CLAUDE.md: ponte deve ser @AGENTS.md e quebra de linha")
    if "README.md" not in docs.get("AGENTS.md", "") or "templates/AGENTS.md" not in docs.get("AGENTS.md", ""):
        errors.append("AGENTS.md: dono central/template nao distinguidos")
    central_entry = docs.get("AGENTS.md", "").casefold()
    if not all(part in central_entry for part in
               ("no inicio de cada lote e retomada", "antes da entrega e do commit")):
        errors.append("AGENTS.md: comportamentos diretos de inicio/fechamento ausentes")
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
    for name, fragments in FRAGMENTS.items():
        for fragment in fragments:
            if fragment.casefold() not in skills.get(name, "").casefold():
                errors.append(f"{name}: regra operacional ausente: {fragment}")
    # O roteiro escolhe o trabalho. As nove etapas técnicas são validadas separadamente.
    titulos = ("Entender", "Mapear e pesquisar", "Entrevistar", "Planejar e confirmar",
               "Desenhar e editar", "Construir e provar", "Publicar e conferir",
               "Postar ou anunciar", "Atender e melhorar")
    nomes = [f"{i}. {titulo}" for i, titulo in enumerate(titulos, 1)]
    rota = document_section(texts.get("skills/analisar/references/detalhes.md", ""),
                            "## Roteiro do pedido ao atendimento")
    tabela = document_section(rota, "### Como executar e validar cada passo")
    if re.findall(r"^\| (\d+\. [^|\n]+) \| [^|\n]+ \| [^|\n]+ \|$", tabela, re.M) != nomes:
        errors.append("analisar: roteiro sem nove passos em ordem com execucao e prova")
    for trecho in ("### Escolha do caminho", "### Pesquisa e entrevista", "### Operações externas e retorno",
                   "### Relação com as nove etapas técnicas", "### Auxiliar de planejamento"):
        if not document_section(rota, trecho).strip():
            errors.append(f"analisar: roteiro incompleto em {trecho}")
    for path in ("AGENTS.md", "templates/AGENTS.md"):
        linha = next((ln for ln in texts.get(path, "").splitlines()
                      if ln.startswith("**Roteiro do pedido ao atendimento.**")), "")
        if (". ".join(nomes) not in linha or "nove etapas de validação" not in linha
                or "último marco autorizado" not in linha or "`analisar`" not in linha):
            errors.append(f"{path}: entrada do roteiro incompleta")
    for path in ("templates/AGENTS.md", "skills/iniciar-projeto/SKILL.md",
                 "skills/iniciar-projeto/references/detalhes.md"):
        if "O PLANO OU RESUMO, Roteiro do pedido ao atendimento, RASTREABILIDADE" not in texts.get(path, ""):
            errors.append(f"{path}: preservar roteiro na instalacao")
    ciclo = document_section(texts.get("skills/fila-de-pedidos/references/detalhes.md", ""),
                             "### Da entrada ao encerramento")
    if not all(t in ciclo for t in ("antes da investigação", "Aprovado o resumo antes de editar | ABERTO",
                                    "FEITO_AGUARDA_OK", "APROVADO_FALTA_DOCUMENTAR",
                                    "Último marco solicitado comprovado", "Encerrados")):
        errors.append("fila-de-pedidos: ciclo da entrada ao encerramento incompleto")
    # Impedir que uma entrada antiga dispense a entrevista ou reabra o limite anterior.
    for path in ("AGENTS.md", "templates/AGENTS.md"):
        bloco = next((ln for ln in texts.get(path, "").splitlines()
                      if ln.startswith("**Antes de criar algo ou alterar qualquer tela,")), "")
        if not all(s in bloco for s in ("perguntar a finalidade no chat", "correção", "remoção",
                                        "No máximo 5 perguntas por pedido", "confirmação do resumo",
                                        "Sem aprovação explícita do resumo vigente, não implementar")):
            errors.append(f"{path}: entrevista de finalidade incompleta")
    for path in ("templates/AGENTS.md", "skills/iniciar-projeto/SKILL.md",
                 "skills/iniciar-projeto/references/detalhes.md"):
        if "INICIO E RETOMADA, pergunta de finalidade no chat, O PLANO OU RESUMO" not in texts.get(path, ""):
            errors.append(f"{path}: preservar entrevista na instalacao")
    for path, body in texts.items():
        if path == "README.md" or path.startswith(("skills/especificar/", "skills/offline-app/")):
            if re.search(r"\b(?:10 perguntas|teto de 10|contagem de 10|escolha das 10)\b", body, re.I):
                errors.append(f"{path}: limite antigo de perguntas")
    # O contrato escrito e os exemplos devem acompanhar o executor da distribuicao.
    passos = document_section(skills.get("verificar", ""), "## Passos")
    guia = texts.get("skills/verificar/references/detalhes.md", "")
    etapas = document_section(guia, "## Execucao das nove etapas")
    numeros = [str(n) for n in range(1, 10)]
    if (re.findall(r"^(\d+)\. \*\*", passos, re.M) != numeros
            or re.findall(r"^\| (\d+)\. [^|]+ \| [^|]+ \| [^|]+ \|$", etapas, re.M) != numeros):
        errors.append("verificar: nove etapas em ordem com execucao e criterio de passagem")
    if not document_section(guia, "## Execucao paralela e conferencia").strip():
        errors.append("verificar: orientacao do executor ausente")
    for owner, fragment in (("analisar", "nove etapas"), ("construir", "testes automaticos"),
                            ("fiscal", "nove etapas"), ("salvar-no-git", "etapa 9"),
                            ("prototipo-real", "etapa 9"), ("iniciar-projeto", "nove etapas")):
        if fragment not in skills.get(owner, ""):
            errors.append(f"{owner}: encaminhamento para as nove etapas ausente")
    # Formato unico das skills proprias; os pacotes importados ficam isentos por lista explicita.
    for name, text in skills.items():
        if name in FORMATO_LIVRE:
            continue
        body = text.split("---\n", 2)[2]

        def section(title: str) -> str:
            return body.partition(f"## {title}\n")[2].partition("\n## ")[0]

        problems = []
        if not descriptions.get(name, "").startswith("Use quando"):
            problems.append('description deve comecar por "Use quando"')
        if tuple(re.findall(r"^## (.+)$", body, re.M)) != TITULOS:
            problems.append("titulos ## fora da lista ou da ordem")
        if re.search(r"^### ", body, re.M):
            problems.append("subtitulo ### nao permitido")
        if len(text.splitlines()) > 80 or len(text) > 7000:
            problems.append("acima do teto de 80 linhas ou 7000 caracteres")
        if not section("Perguntas ao responsavel").strip():
            problems.append("perguntas ao responsavel vazias")
        if any(re.match(r"\s*(?:-|\d+\.) ", line) and not re.search(r"\[(?:maquina\*?|leitura)\]", line)
               for line in section("O fiscal confere").splitlines()):
            problems.append("item do fiscal sem marca [maquina] ou [leitura]")
        if re.search(r"\b\d{2}/\d{2}/\d{4}\b|Autorizado com", text):
            problems.append("data ou historico no texto")
        for problem in problems:
            errors.append(f"skills/{name}/SKILL.md: formato unico: {problem}")
    # Outra skill e citada pelo nome; ancora para SKILL.md so dentro dos pacotes importados.
    skill_anchor = re.compile(r"(?:(" + SKILL_NAME + r")/)?SKILL\.md#")
    for relative, text in texts.items():
        parts = relative.split("/")
        if parts[0] == "skills" and parts[1] in FORMATO_LIVRE:
            continue
        if any(match.group(1) not in FORMATO_LIVRE for match in skill_anchor.finditer(text)):
            errors.append(f"{relative}: ancora para SKILL.md nao permitida")
    # Fonte dona de propriedade/retirada de dados e seus encaminhamentos.
    dados = docs.get("references/DADOS.md", "")
    for heading in ("## Reutilizacao e propriedade de dados", "## Retirada segura de dados e modulos",
                    "## Perfil de comunicacao e chat"):
        if heading not in dados:
            errors.append(f"references/DADOS.md: secao dona ausente: {heading[3:]}")
    for consumer in ("banco-de-dados", "auditar-projeto"):
        if "../../references/DADOS.md" not in skills.get(consumer, ""):
            errors.append(f"{consumer}: ponte para propriedade de dados ausente")
    # Contratos de preenchimento e suas fontes donas devem viajar no pacote.
    # Presenca/roteamento textual nao valida valores locais ou obediencia do fiscal.
    visual_owner = "skills/tipos-de-tela/references/detalhes.md"
    measure_owner = "skills/medir-tela/references/detalhes.md"
    local_contracts = {
        "references/ARQUITETURA.md": ("## Padrao tecnico local",
                                    "### Exemplos de modulo financeiro por stack"),
        "references/DOCUMENTACAO.md": ("## Padroes locais preenchiveis",
                                      "## Manutencao e limpeza do conhecimento vigente",
                                      "## Contrato comum de escrita e rastreabilidade",
                                      "## Sumario e consulta rapida",
                                      "## Rastreabilidade DNA, issue, PR e commit"),
        "templates/PADRAO_TECNICO.md": ("## Stack por escopo", "## Estrutura e nomes",
                                      "## Referencias por linguagem", "## Molde de modulo",
                                      "## Escrita, indice e rastreabilidade",
                                      "## Padrao de banco", "## Desempenho (regra leve)",
                                      "### Mapa do mobile", "## Verificacao e fiscal",
                                      "### Fila e registro entre IAs"),
        "templates/PADRAO_VISUAL.md": ("## Entrada unica e indice de consulta",
                                     "## Setup e decisoes vigentes", "## Matriz de cobertura",
                                     "## Tipos de tela",
                                     "## Ficha de peca", "## Matriz de composicao", "## Mapa visual da tela",
                                     "### Aplicacao em botoes, campos e colunas",
                                     "## Medidas e evidencia", "### Densidade de listas e tabelas",
                                     "## Diferencas e excecoes", "## Cobertura e conferencia"),
        visual_owner: ("## Consulta unica dos padroes visuais",
                       "## Catalogo local e promocao de uma peca",
                       "## Ciclo de vida de uma peca",
                       "## Consulta e justificativa antes da escrita",
                       "## Setup visual por referencia",
                       "## Proposta estrutural quando falta referencia",
                       "## Registro progressivo das decisoes visuais"),
        measure_owner: ("## Mapa visual documentado da tela",
                        "## Conferencia integral em cada passagem",
                        "## Matriz de composicao e medidas verificaveis"),
        "skills/interface/references/detalhes.md": ("## Desktop e mobile no mesmo padrao",
                                                   "## Contrato de listas e carregamento"),
        "skills/fiscal/references/lista.md": ("## Conferencia obrigatoria do fiscal",
                                             "## Varredura de rastreabilidade e decisoes",
                                             "## Cobertura do inventario de desempenho",
                                             "## Cobertura do mapa visual e dos estados",
                                             "## Conferencia da composicao e das medidas"),
        "skills/prototipo/references/detalhes.md": ("## Instancia e fonte ativa verificaveis",
                                                   "## Conferencia antes do fechamento do prototipo",
                                                   "## Construcao funcional local apos o aceite visual"),
        "skills/prototipo-real/references/detalhes.md": ("## Preservacao por estagio e retirada apos aceite",),
        "skills/duas-ias/references/registro.md": ("## Integracao de trabalhos concorrentes",),
        "skills/analisar/references/detalhes.md": ("## Cobertura integral da tela por dominio",
                                                   "## Leitura dirigida"),
        "skills/salvar-no-git/references/detalhes.md": ("## Commit seletivo",
                                                     "## Diff, commit e PR: finalidade",
                                                     "## Conferencia por etapa"),
        "skills/fila-de-pedidos/references/detalhes.md": ("## Proveniencia das decisoes e retencao",),
        "skills/iniciar-projeto/references/detalhes.md": ("## Setup verificavel pos-instalacao",),
    }
    for relative, headings in local_contracts.items():
        for heading in headings:
            if heading not in texts.get(relative, "").splitlines():
                errors.append(f"{relative}: contrato local ausente: {heading.lstrip('# ')}")
    # A ponte precisa estar na etapa dona; um link solto em outra secao nao a substitui.
    review_routes = (
        ("skills/analisar/SKILL.md", "## Passos", "references/detalhes.md#leitura-dirigida"),
        ("skills/fiscal/references/lista.md", "## Conferencia obrigatoria do fiscal",
         "../../analisar/references/detalhes.md#leitura-dirigida"),
        ("skills/fiscal/references/lista.md", "## Conferencia obrigatoria do fiscal",
         "../../../references/DOCUMENTACAO.md#manutencao-e-limpeza-do-conhecimento-vigente"),
        ("skills/salvar-no-git/references/detalhes.md", "## Commit seletivo",
         "../../fiscal/references/lista.md#conferencia-obrigatoria-do-fiscal"),
    )
    review_routes += (
        ("skills/documentacao/SKILL.md", "## Passos",
         "../../references/DOCUMENTACAO.md#contrato-comum-de-escrita-e-rastreabilidade"),
        ("skills/fiscal/SKILL.md", "## Passos",
         "references/lista.md#varredura-de-rastreabilidade-e-decisoes"),
        ("skills/fiscal/references/lista.md", "## Varredura de rastreabilidade e decisoes",
         "../../../references/DOCUMENTACAO.md#contrato-comum-de-escrita-e-rastreabilidade"),
        ("skills/fiscal/references/lista.md", "## Varredura de rastreabilidade e decisoes",
         "../../fila-de-pedidos/references/detalhes.md#proveniencia-das-decisoes-e-retencao"),
        ("skills/fiscal/references/lista.md", "## Varredura de rastreabilidade e decisoes",
         "../../salvar-no-git/references/detalhes.md#conferencia-por-etapa"),
        ("skills/salvar-no-git/SKILL.md", "## Passos", "references/detalhes.md#conferencia-por-etapa"),
        ("templates/PADRAO_TECNICO.md", "## Escrita, indice e rastreabilidade",
         "../references/DOCUMENTACAO.md#contrato-comum-de-escrita-e-rastreabilidade"),
    )
    for consumer, heading, target in review_routes:
        if f"]({target})" not in document_section(texts.get(consumer, ""), heading):
            errors.append(f"{consumer}: ponte de conferencia ausente em {heading.lstrip('# ')}: {target}")
    common_trace = document_section(texts.get("references/DOCUMENTACAO.md", ""),
                                    "## Contrato comum de escrita e rastreabilidade")
    for field in ("Identidade e dono", "Finalidade e regra", "Localizacao", "Estado e proveniencia",
                  "Alteracao e prova"):
        if not any(line.startswith(f"| {field} |") for line in common_trace.splitlines()):
            errors.append(f"references/DOCUMENTACAO.md: campo comum de rastreabilidade ausente: {field}")
    if "Trava de encerramento" not in texts.get("skills/fila-de-pedidos/references/detalhes.md", ""):
        errors.append("skills/fila-de-pedidos/references/detalhes.md: trava de encerramento ausente")
    for template_name, owner in (("PADRAO_TECNICO.md", "skills/molde-de-modulo/SKILL.md"),
                                  ("PADRAO_VISUAL.md", "skills/tipos-de-tela/SKILL.md")):
        consumers = ["skills/iniciar-projeto/SKILL.md", "references/DOCUMENTACAO.md", owner]
        if template_name == "PADRAO_TECNICO.md":
            consumers.append("references/ARQUITETURA.md")
        for consumer in consumers:
            if f"templates/{template_name})" not in texts.get(consumer, ""):
                errors.append(f"{consumer}: ponte para {template_name} ausente")
    for consumer in ("analisar", "molde-de-modulo", "tipos-de-tela"):
        if "../../references/DOCUMENTACAO.md#padroes-locais-preenchiveis)" not in skills.get(consumer, ""):
            errors.append(f"{consumer}: consulta aos padroes locais ausente")
    # Os modelos e a referencia documental apontam para as donas do catalogo e da medicao.
    # Esta guarda detecta perda de distribuicao; nao mede pixels nem avalia decisoes de um agente.
    for consumer in ("templates/PADRAO_VISUAL.md", "references/DOCUMENTACAO.md"):
        for target in (visual_owner, measure_owner):
            if f"](../{target}" not in texts.get(consumer, ""):
                errors.append(f"{consumer}: ponte para contrato visual ausente: {target}")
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
    if "### Cobertura da tela por dominio" not in texts.get("references/DOCUMENTACAO.md", "").splitlines():
        errors.append("references/DOCUMENTACAO.md: contrato de cobertura ausente: Cobertura da tela por dominio")
    if "`seguranca`" not in texts.get("references/SEGURANCA.md", ""):
        errors.append("references/SEGURANCA.md: ponte para a skill seguranca ausente")
    coverage_anchor = "#cobertura-integral-da-tela-por-dominio"
    coverage_owner = "../skills/analisar/references/detalhes.md" + coverage_anchor
    coverage_routes = {
        "references/DOCUMENTACAO.md": (coverage_owner,),
        "templates/PADRAO_TECNICO.md": (coverage_owner,),
        "skills/desempenho-mobile/SKILL.md": ("../analisar/SKILL.md" + coverage_anchor,),
        "skills/desempenho-mobile/references/construcao.md": ("../../analisar/SKILL.md" + coverage_anchor,),
        "skills/desempenho-mobile/references/medicao-aceite.md": ("../../analisar/SKILL.md" + coverage_anchor,),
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
                                                            "## Autenticacao e autorizacao sem internet",
                                                            "## Operacao e sincronizacao",
                                                            "## Recibos, conflitos e atribuicao",
                                                            "## Volume e recuperacao da fila",
                                                            "## Perfil por destino",
                                                            "## Atualizacao automatica desde a primeira versao",
                                                            "## Canais de distribuicao"),
        f"{mobile_root}/references/medicao-aceite.md": ("## Contrato de medicao", "## Orcamentos iniciais",
                                                       "## Conferencia do inventario",
                                                       "### Autenticacao offline",
                                                       "## Cenarios de aceite", "## Avaliador de evidencias"),
        "templates/PADRAO_TECNICO.md": ("## Execucao web mobile e desempenho", "### Abertura e resposta",
                                      "### Inventario de desempenho",
                                      "### Matriz por destino",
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
        "skills/fiscal/references/lista.md": ("../../interface/references/design-metodo.md",),
        "templates/PADRAO_VISUAL.md": ("../skills/interface/references/design-metodo.md",),
        "INSTALL.md": ("skills/interface/references/design-fontes-mcp.md",),
    }
    for consumer, targets in design_routes.items():
        for target in targets:
            if f"]({target})" not in texts.get(consumer, ""):
                errors.append(f"{consumer}: ponte obrigatoria de design ausente: {target}")
    setup_owner = "skills/iniciar-projeto/references/detalhes.md#setup-verificavel-pos-instalacao"
    entry_routes = {
        "README.md": ("docs/historico-distribuicao.md", setup_owner),
        "INSTALL.md": (setup_owner,),
        "skills/verificar/SKILL.md": ("references/cenarios.md",),
    }
    for owner, targets in entry_routes.items():
        for target in targets:
            if f"]({target})" not in texts.get(owner, ""):
                errors.append(f"{owner}: ponte da rota curta ausente: {target}")
    economy_routes = {
        "skills/interface/references/design-fontes-mcp.md": "../../economia-de-tokens/SKILL.md",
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
    print("PASSOU — manifests, catalogo, indice do modelo, formato unico das skills, links, roteamento, acervo e paridade MCP.")
    print("Nao certifica ativacao no host, comportamento do agente, telas ou bloqueio universal de escrita.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
