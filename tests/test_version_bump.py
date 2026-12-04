"""Mudanca no que e distribuido exige numero de versao maior que o da base."""
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
WATCHED = ("skills", "references", "templates", "scripts", ":(exclude)**/__pycache__/**")


def git(root, *args):
    return subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True,
                          encoding="utf-8").stdout


def number(manifest):
    return tuple(map(int, json.loads(manifest)["version"].split(".")))


def missing_bump(root, base):
    """True se skills/references/templates/scripts mudaram desde a base sem subir a versao."""
    since = git(root, "merge-base", base, "HEAD").strip()
    changed = (git(root, "diff", "--name-only", since, "--", *WATCHED)
               + git(root, "ls-files", "--others", "--exclude-standard", "--", *WATCHED))
    if not changed.strip():
        return False
    return number((root / "plugin.json").read_text(encoding="utf-8")) <= number(git(root, "show", f"{base}:plugin.json"))


class VersionBumpTests(unittest.TestCase):
    def test_distributed_change_raises_the_version(self):
        base = f"origin/{os.environ.get('GITHUB_BASE_REF') or 'main'}"
        try:
            git(ROOT, "merge-base", base, "HEAD")
        except (OSError, subprocess.CalledProcessError):
            self.skipTest(f"AVISO: sem git ou sem a base {base}; versao nao conferida")
        self.assertFalse(missing_bump(ROOT, base),
                         f"skills/, references/, templates/ ou scripts/ mudaram: suba a versao acima de {base}")

    def test_check_fails_without_bump_and_passes_with_it(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)

            def write(relative, text):
                (root / relative).parent.mkdir(exist_ok=True)
                (root / relative).write_text(text, encoding="utf-8")

            try:
                git(root, "init", "-q")
            except OSError:
                self.skipTest("AVISO: sem git")
            write("plugin.json", '{"version": "1.0.0"}')
            git(root, "add", ".")
            git(root, "-c", "user.name=t", "-c", "user.email=t@t.invalid", "-c", "commit.gpgsign=false",
                "commit", "-qm", "base")
            git(root, "branch", "base")
            write("README.md", "fora do alcance")
            (root / "scripts/__pycache__").mkdir(parents=True)
            (root / "scripts/__pycache__/x.pyc").write_bytes(b"x")
            self.assertFalse(missing_bump(root, "base"))
            write("skills/nova.md", "regra")
            self.assertTrue(missing_bump(root, "base"))
            write("plugin.json", '{"version": "1.1.0"}')
            self.assertFalse(missing_bump(root, "base"))


if __name__ == "__main__":
    unittest.main()
