#!/usr/bin/env python3
"""Confere preenchimento e revisoes do PR; nao certifica DNA, aceite ou testes."""
import json
import os
from pathlib import Path
import re
import sys

FIELDS = {
    "## Rastreabilidade": (
        "DNA_IDs existentes", "Documentos donos e links", "Base e head conferidos",
        "Diff e cobertura", "Decisoes e aprovacoes",
    ),
    "## Evidências": ("Testes executados e resultados", "Etapa e pendencias"),
}
SHA = r"(?:[0-9a-f]{40}|[0-9a-f]{64})"


def visible_lines(body: str) -> list[str]:
    """Exemplos cercados e comentarios HTML nao preenchem campos do formulario."""
    body = re.sub(r"<!--.*?(?:-->|\Z)", "", body, flags=re.S)
    lines = []
    fence = None
    for line in body.splitlines():
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence):
                if not line[marker.end():].strip():
                    fence = None
            continue
        if marker:
            fence = marker[1]
        else:
            lines.append(line)
    return lines


def missing_value(value: str) -> bool:
    value = value.strip(" `*_\t")
    return (not value or not re.search(r"\w", value) or value.casefold() in {"-", "n/a", "...", "…", "preencher", "todo", "tbd"}
            or bool(re.search(r"<[^>\n]*>", value)))


def validate_pull_request(pr: dict) -> list[str]:
    errors = []
    sections = {}
    current = None
    for line in visible_lines(pr.get("body") or ""):
        if line.startswith("## "):
            current = line.strip()
            if current in sections:
                errors.append(f"Secao duplicada: {current}")
            sections.setdefault(current, [])
        elif current:
            sections[current].append(line)

    for heading in ("## Issues relacionadas", *FIELDS):
        if heading not in sections:
            errors.append(f"Secao ausente: {heading}")
    issues = "\n".join(sections.get("## Issues relacionadas", []))
    if not re.search(r"(?<![\w/#])#[1-9]\d*\b|https://github\.com/[^/\s]+/[^/\s]+/issues/[1-9]\d*\b", issues):
        errors.append("Relacione uma issue na secao Issues relacionadas; existencia exige conferencia.")

    values = {}
    for heading, labels in FIELDS.items():
        for label in labels:
            pattern = re.compile(r"^-[ \t]+" + re.escape(label) + r":[ \t]*(.*)$")
            matches = [match[1] for line in sections.get(heading, []) if (match := pattern.match(line))]
            if len(matches) != 1:
                errors.append(f"Campo ausente ou duplicado em {heading}: {label}")
                continue
            value = matches[0].strip()
            values[label] = value
            if missing_value(value):
                errors.append(f"Campo vazio ou placeholder: {label}")
            plain = re.sub(r"[`*]", "", value)
            status = re.fullmatch(r"_*(NAO_SE_APLICA|NAO_EXECUTADO|PENDENTE|AINDA_NAO_CRIADO)_*\b(.*)", plain, re.I)
            if status and missing_value(status[2].lstrip(" :;-")):
                errors.append(f"Estado sem motivo/alcance: {label}")

    # Estado do DNA tem uma fonte; marcadores reservados nao escapam por enfase/lista.
    if any(re.match(r"^-[ \t]+Estado:", line) for line in sections.get("## Rastreabilidade", [])):
        errors.append("Estado separado nao e aceito: registrar estado/justificativa em DNA_IDs existentes.")
    dna = re.sub(r"[`*]", "", values.get("DNA_IDs existentes", ""))
    for state in re.finditer(r"(?<![a-z0-9])(DNA_PENDENTE|SEM_DNA_FUNCIONAL)(?![a-z0-9])([^;\n]*)", dna, re.I):
        if missing_value(state[2].lstrip(" _:-")):
            errors.append(f"{state[1]} exige justificativa.")
        if state[1].upper() == "DNA_PENDENTE" and pr.get("draft") is not True:
            errors.append("DNA_PENDENTE so em draft; conciliar antes de marcar pronta para revisao.")

    revisions = values.get("Base e head conferidos", "")
    match = re.fullmatch(r"BASE=(" + SHA + r");[ \t]*HEAD=(" + SHA + r")", revisions, re.I)
    if not match:
        errors.append("Base e head conferidos: use BASE=<SHA completo>; HEAD=<SHA completo> reais.")
    else:
        for side, recorded in zip(("base", "head"), match.groups()):
            actual = (pr.get(side) or {}).get("sha", "")
            if not re.fullmatch(SHA, actual, re.I):
                errors.append(f"Revisao {side} indisponivel no evento; nao verificavel.")
            elif actual.casefold() != recorded.casefold():
                errors.append(f"Revisao {side} divergente do evento; reconferir o delta e atualizar a evidencia.")
    return errors


def main() -> int:
    try:
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
        pr = event.get("pull_request")
        if not isinstance(pr, dict):
            raise ValueError("Evento sem pull_request")
        errors = validate_pull_request(pr)
    except (KeyError, OSError, ValueError, TypeError) as error:
        print(f"Evento de PR indisponivel/invalido: {error}", file=sys.stderr)
        return 1
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("Preenchimento e base/head do evento conferidos; existencia dos vinculos, cobertura, aceite e testes exigem fiscal.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
