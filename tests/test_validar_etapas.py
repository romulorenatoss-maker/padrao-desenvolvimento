"""Ensaios do auxiliar no terminal, sem depender da infraestrutura de um produto."""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/verificar/scripts/validar.py"
GUIDE = ROOT / "skills/verificar/references/detalhes.md"


def exemplo(indice):
    return json.loads(re.findall(r"```json\n(.*?)\n```", GUIDE.read_text(encoding="utf-8"), re.S)[indice])


def candidato():
    plano = {f"{n}.caso": "auto" if n in (3, 4, 5, 6, 8) else "conferencia" for n in range(1, 10)}
    provas = {}
    for k, modo in plano.items():
        provas[k] = {"revisao": "r1", "estado": "PASSOU", "evidencia": f"saida de {k}"}
        if modo == "auto":
            provas[k].update(codigo=0, executados=3, faltam=0)
    return {"perfil": "funcional", "plano": plano, "provas": provas}


class TestValidarEtapas(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.cwd = Path(pasta.name)

    def cli(self, esperado, dados, *args):
        entrada = dados if isinstance(dados, str) else json.dumps(dados)
        r = subprocess.run([sys.executable, "-B", str(SCRIPT), *args], input=entrada,
                           text=True, capture_output=True, cwd=self.cwd, timeout=20,
                           env={**os.environ, "TMPDIR": str(self.cwd), "TEMP": str(self.cwd),
                                "TMP": str(self.cwd)})
        self.assertEqual(r.returncode, esperado, (r.stdout, r.stderr))
        return json.loads(r.stdout) if esperado != 2 else r.stderr

    def conferir(self, esperado, dados, ate=9, rev="r1"):
        return self.cli(esperado, dados, "conferir", "--revisao", rev, "--ate", str(ate))

    def rodar(self, esperado, dados, *cmds, tempo=8):
        return self.cli(esperado, dados, "rodar", "--revisao", "r1", "--tempo", str(tempo),
                        "--limite", "2", "--", *cmds)

    def planejar(self, *objetivos):
        return self.cli(0, {"objetivos": objetivos}, "roteiro")

    def test_roteiro_sincronizado_com_todos_os_caminhos_documentados(self):
        guia = (ROOT / "skills/analisar/references/detalhes.md").read_text(encoding="utf-8")
        linhas = re.findall(r"^\| `([a-z]+)` \| ([1-9,]+) \| (1–9|—) \|", guia, re.M)
        self.assertEqual(len(linhas), 13)
        self.assertEqual(len({nome for nome, _, _ in linhas}), len(linhas))
        for nome, passos, tecnica in linhas:
            with self.subTest(nome=nome):
                r = self.planejar(nome)
                self.assertEqual(r["modo"], "planejamento")
                self.assertEqual(r["passos"], [int(n) for n in passos.split(",")])
                self.assertEqual(r["validacoes_tecnicas"], list(range(1, 10)) if tecnica == "1–9" else [])

    def test_analise_plano_e_rascunho_terminam_sem_acao_externa(self):
        for objetivo, passos in (("analise", [1, 2]), ("plano", [1, 2, 4]), ("rascunho", [1, 2, 4, 5])):
            r = self.planejar(objetivo)
            self.assertEqual(r["passos"], passos)
            self.assertFalse(r["entrevista_obrigatoria"])
            self.assertFalse(r["exigem_autorizacao_propria"])
            self.assertFalse(r["validacoes_tecnicas"])

    def test_tela_funcao_e_prototipo_exigem_entrevista_e_nove_validacoes(self):
        for nome in ("tela", "funcao", "prototipo"):
            r = self.planejar(nome)
            self.assertTrue(r["entrevista_obrigatoria"])
            self.assertEqual(r["validacoes_tecnicas"], list(range(1, 10)))
            self.assertNotIn(7, r["passos"])
            self.assertNotIn(8, r["passos"])

    def test_roteiro_git_nao_implica_implantar_ou_anunciar(self):
        r = self.planejar("git", "manutencao")
        self.assertEqual(r["passos"], [1, 2, 4, 6, 7])
        self.assertEqual(r["exigem_autorizacao_propria"], ["git"])
        self.assertEqual(r["validacoes_tecnicas"], list(range(1, 10)))
        self.assertEqual(self.planejar("implantar")["exigem_autorizacao_propria"], ["implantar"])

    def test_misto_une_passos_sem_reiniciar_entrevista_ou_conceder_autorizacao(self):
        r = self.planejar("tela", "implantar", "postar", "atender")
        self.assertEqual(r, self.planejar("atender", "postar", "implantar", "tela"))
        self.assertEqual(r["passos"], list(range(1, 10)))
        self.assertEqual(r["validacoes_tecnicas"], list(range(1, 10)))
        self.assertTrue(r["entrevista_obrigatoria"])
        self.assertEqual(r["exigem_autorizacao_propria"], ["implantar", "postar", "atender"])
        self.assertEqual(list(self.cwd.iterdir()), [])

    def test_medir_nao_contata_e_postar_nao_gasta(self):
        for nome in ("postar", "anunciar", "atender", "medir"):
            r = self.planejar(nome)
            self.assertEqual(r["exigem_autorizacao_propria"], [] if nome == "medir" else [nome])
            self.assertEqual(r["validacoes_tecnicas"], [])

    def test_roteiro_rejeita_pedido_malformado_e_comando(self):
        for valor in (None, [], ["tela", "tela"], ["indefinido"], ["postar", {}], "git"):
            self.cli(2, {"objetivos": valor}, "roteiro")
        self.cli(2, {"objetivos": ["anunciar"], "executar": True}, "roteiro")
        self.assertEqual(list(self.cwd.iterdir()), [])

    def test_nove_etapas_e_revisao(self):
        dados = candidato()
        self.assertFalse(self.conferir(0, dados)["bloqueios"])
        self.assertEqual(len(self.conferir(1, dados, rev="r2")["bloqueios"]), 9)
        for etapa in range(1, 10):
            with self.subTest(etapa=etapa):
                parcial = candidato()
                del parcial["provas"][f"{etapa}.caso"]
                self.assertTrue(self.conferir(1, parcial, etapa)["bloqueios"])
                self.conferir(1, parcial, 9)

    def test_exemplo_do_guia_nao_antecipa_etapa_seguinte(self):
        self.conferir(0, exemplo(0), 2, "exemplo")
        self.conferir(1, exemplo(0), 3, "exemplo")

    def test_execucao_sem_prova_nao_libera(self):
        for mudanca in ({"estado": "FALHOU"}, {"estado": "NAO_EXECUTADO"}, {"estado": "NAO_SE_APLICA"},
                        {"estado": "APROVADO_AUTO"}, {"codigo": 1}, {"codigo": False}, {"faltam": 1},
                        {"executados": 0}, {"executados": True}, {"erro": "tempo esgotado"},
                        {"evidencia": " "}, {"revisao": "r0"}):
            with self.subTest(mudanca=mudanca):
                dados = candidato()
                dados["provas"]["5.caso"].update(mudanca)
                self.conferir(1, dados)

    def test_plano_obrigatorio_e_sem_duplicidade(self):
        for chave, modo in (("3.caso", "conferencia"), ("9.caso", "fora"), ("6.caso", "manual")):
            dados = candidato()
            dados["plano"][chave] = modo
            self.conferir(2, dados)
        dados = candidato()
        del dados["plano"]["4.caso"], dados["provas"]["4.caso"]
        self.conferir(2, dados)
        self.assertIn("repetido", self.conferir(2, '{"plano":{}, "plano":{}}'))

    def test_inaplicavel_exige_motivo(self):
        dados = candidato()
        dados["plano"]["4.caso"] = "fora"
        dados["provas"]["4.caso"] = {"estado": "NAO_SE_APLICA", "revisao": "r1"}
        self.conferir(1, dados)
        dados["provas"]["4.caso"]["motivo"] = "operacao sem persistencia e sem API"
        self.conferir(0, dados)

    def test_dispensa_e_conferencia_nao_encobrem_falha(self):
        for nome, modo in (("4.caso", "fora"), ("7.caso", "conferencia")):
            for erro in ({"erro": "tempo esgotado"}, {"codigo": 1}, {"faltam": 1}, {"falhas": 1}):
                with self.subTest(nome=nome, erro=erro):
                    dados = candidato()
                    if modo == "fora":
                        dados["plano"][nome] = modo
                        dados["provas"][nome] = {"estado": "NAO_SE_APLICA", "revisao": "r1",
                                                  "motivo": "tela local"}
                    dados["provas"][nome].update(erro)
                    self.conferir(1, dados)

    def test_visual_exige_validacao_da_interface(self):
        dados = candidato()
        dados["perfil"] = "visual"
        dados["plano"]["5.caso"] = "fora"
        dados["provas"]["5.caso"] = {"estado": "NAO_SE_APLICA", "revisao": "r1", "motivo": "sem teste"}
        self.conferir(2, dados, 5)

    def test_bloqueio_antes_de_executar_e_retomada(self):
        dados = candidato()
        cmd = ["4.caso", sys.executable, "-c", "from pathlib import Path; Path('rodou').touch()"]
        dados["provas"]["3.caso"]["estado"] = "FALHOU"
        self.rodar(1, dados, *cmd)
        self.assertFalse((self.cwd / "rodou").exists())
        dados["provas"]["3.caso"]["estado"] = "PASSOU"
        self.rodar(0, dados, *cmd)
        self.assertTrue((self.cwd / "rodou").exists())

    def test_grupo_realmente_paralelo_e_saida_isolada(self):
        # Se o executor serializar os dois comandos, o primeiro nunca encontra o segundo.
        codigo = """
from pathlib import Path
import time, sys
Path(sys.argv[1]).touch()
while not Path(sys.argv[2]).exists():
    time.sleep(.02)
print(sys.argv[1])
"""
        r = self.rodar(0, candidato(), "4.caso", sys.executable, "-c", codigo, "a", "b",
                       ":::", "6.caso", sys.executable, "-c", codigo, "b", "a")
        for nome, esperado in (("4.caso", "a"), ("6.caso", "b")):
            saida = r["resultados"][nome]
            self.assertEqual(Path(saida["saida"]).read_text().strip(), esperado)
            self.assertEqual(saida["codigo"], 0)
            self.assertGreaterEqual(r["duracao_ms"], saida["duracao_ms"])
            self.assertNotIn("estado", saida)

    def test_falha_nao_se_perde_no_grupo(self):
        r = self.rodar(1, candidato(), "4.caso", sys.executable, "-c", "raise SystemExit(7)",
                       ":::", "5.caso", sys.executable, "-c", "print(1)", ":::", "6.caso", "inexistente-teste-92")
        self.assertEqual(r["resultados"]["4.caso"]["codigo"], 7)
        self.assertEqual(r["resultados"]["5.caso"]["codigo"], 0)
        self.assertIn("erro", r["resultados"]["6.caso"])

    def test_timeout_nao_libera(self):
        r = self.rodar(1, candidato(), "5.caso", sys.executable, "-c", "import time;time.sleep(8)", tempo=1)
        self.assertIn("tempo esgotado", r["resultados"]["5.caso"]["erro"])

    def test_grupo_invalido_nao_inicia(self):
        for outro in ("3.caso", "7.caso", "4.caso", "4.fora"):
            self.rodar(2, candidato(), "4.caso", sys.executable, "-c",
                       "from pathlib import Path; Path('rodou').touch()", ":::", outro, sys.executable, "-V")
            self.assertFalse((self.cwd / "rodou").exists())

    def test_mapear_exemplo_acha_equivalencia_e_candidato_sem_prova(self):
        resultado = self.cli(1, exemplo(2), "mapear")
        self.assertEqual([c["alertas"] for c in resultado["controles"]],
                         [["POSSIVEL_DUPLICATA"], ["POSSIVEL_DUPLICATA"], ["NAO_VERIFICADO"]])

    def test_mapear_alvos_distintos_e_fechar_modal_local(self):
        d = exemplo(2)
        d["vinculos"]["confirmar"]["alvo"] = "B"
        d["vinculos"]["@3"] = dict(tarefa="sair", funcao="fechar", destino="lista",
                                    alvo="modal", efeito="fechar", prova="teste-3")
        self.assertFalse(self.cli(0, d, "mapear")["revisar"])

    def test_mapear_controles_sem_copiar_valores_ou_executar_codigo(self):
        html = """<input type=hidden value=privado><button>privado</button>
          <select></select><input type=submit><i onclick='privado()'></i>
          <summary></summary><a href='/privado'>texto</a><div role=menuitem></div>
          <span data-controle='acao'></span><div onkeydown='privado()'></div>
          <script>privado('<button>')</script>"""
        r = self.cli(1, {"html": html}, "mapear")
        self.assertNotIn("privado", str(r))
        self.assertEqual([c["tag"] for c in r["controles"]],
                         ["button", "select", "input", "i", "summary", "a", "div", "span", "div"])

    def test_mapear_nao_funde_ids_iguais_nem_ignora_vinculo_orfao(self):
        d = exemplo(2)
        d["html"] = "<button data-testid='salvar'></button>" * 2
        r = self.cli(1, d, "mapear")
        self.assertEqual(r["vinculos_sem_controle"], 1)
        self.assertEqual(len(r["controles"]), 2)
        self.assertTrue(all("IDENTIFICADOR_REPETIDO" in c["alertas"] for c in r["controles"]))

    def test_mapear_separa_tarefa_efeito_vinculo_e_prova(self):
        for campo, alerta in [("tarefa", "SEM_TAREFA_COMPROVADA"), ("funcao", "VINCULO_INCOMPLETO"),
                              ("destino", "VINCULO_INCOMPLETO"), ("prova", "NAO_VERIFICADO"),
                              ("sem_efeito", "SEM_EFEITO")]:
            with self.subTest(campo=campo):
                d = exemplo(2)
                d["vinculos"]["salvar"][campo] = True if campo == "sem_efeito" else ""
                self.assertIn(alerta, self.cli(1, d, "mapear")["controles"][0]["alertas"])

    def test_mapear_rejeita_marcador_de_efeito_ambiguo(self):
        for valor in ("true", 1, None):
            d = exemplo(2)
            d["vinculos"]["salvar"]["sem_efeito"] = valor
            self.cli(2, d, "mapear")

    def test_mapear_vazio_exige_revisao_e_entrada_invalida_falha(self):
        self.assertTrue(self.cli(1, {"html": "<main></main>"}, "mapear")["revisar"])
        for d in ({}, {"html": 42}, {"html": "<button>", "vinculos": []}):
            self.cli(2, d, "mapear")

    def test_entrevista_de_uma_a_cinco_contando_resumo(self):
        d = exemplo(3)
        decisao, resumo = d["perguntas"]
        for n in range(1, 6):
            d["perguntas"] = [decisao] * (n - 1) + [resumo]
            self.assertEqual(self.cli(0, d, "entrevista", "--revisao", "r1"),
                             {"total": n, "bloqueios": []})

    def test_entrevista_nao_pula_confirmacao_e_nao_aceita_sexta(self):
        d = exemplo(3)
        decisao, resumo = d["perguntas"]
        for perguntas in ([], [decisao], [decisao] * 5 + [resumo]):
            d["perguntas"] = perguntas
            self.assertTrue(self.cli(1, d, "entrevista", "--revisao", "r1")["bloqueios"])

    def test_entrevista_sem_ok_ou_ajuste_na_quinta_nao_libera(self):
        d = exemplo(3)
        decisao, resumo = d["perguntas"]
        for resposta in ("ajustar", "cancelar", "AUTO", "", None):
            d["perguntas"] = [decisao] * 4 + [dict(resumo, resposta=resposta)]
            self.assertIn("SEM_OK_VIGENTE", self.cli(1, d, "entrevista", "--revisao", "r1")["bloqueios"])

    def test_entrevista_bloqueia_lacuna_revisao_errada_e_falta_de_prova(self):
        d = exemplo(3)
        decisao, resumo = d["perguntas"]
        for campos in ({"finalidade": ""}, {"pendencias": ["estoque"]},
                       {"perguntas": [dict(decisao, resposta=""), resumo]},
                       {"perguntas": [dict(resumo, revisao="r0")]},
                       {"perguntas": [dict(resumo, evidencia="")]}):
            self.assertTrue(self.cli(1, {**d, **campos}, "entrevista", "--revisao", "r1")["bloqueios"])
        self.cli(2, {"perguntas": [None], "pendencias": []}, "entrevista", "--revisao", "r1")

    def test_exemplo_botoes_mesmo_efeito_e_alvo(self):
        d = exemplo(1)
        r = self.cli(1, d, "acoes")
        self.assertEqual(r["divergencias"][0]["observado"], 2)
        d["observadas"].pop()
        self.cli(0, d, "acoes")
        d["observadas"].clear()
        self.cli(1, d, "acoes")

    def test_linhas_distintas_e_efeitos_distintos(self):
        d = exemplo(1)
        d["observadas"][1]["alvo"] = "pedido-B"
        d["previstas"].append({"alvo": "pedido-B", "efeito": "gravar"})
        self.cli(0, d, "acoes")
        d["observadas"][1].update(alvo="pedido-A", efeito="enviar")
        d["previstas"][1].update(alvo="pedido-A", efeito="enviar")
        self.cli(0, d, "acoes")
        del d["observadas"][0]["efeito"]
        self.cli(2, d, "acoes")

    def test_atalho_so_com_motivo(self):
        d = exemplo(1)
        d["previstas"][0]["quantidade"] = 2
        self.cli(2, d, "acoes")
        d["previstas"][0]["motivo"] = "acesso secundario aprovado para formulario longo"
        self.cli(0, d, "acoes")
