#!/usr/bin/env python3
"""Executa um grupo independente ou confere as provas de um pedido. Nunca publica."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import tempfile
import time


# Perfis do roteiro de analisar. Estes passos não são os números dos testes técnicos.
CAMINHOS = {
    "analise": "12", "plano": "124", "prototipo": "123456", "tela": "123456",
    "funcao": "12346", "manutencao": "1246", "git": "12467", "implantar": "12467",
    "rascunho": "1245", "postar": "12458", "anunciar": "12458",
    "atender": "1249", "medir": "129",
}


def roteiro(dados):
    """Compõe o plano solicitado. Não lê mensagens, concede permissão ou executa ações."""
    if not isinstance(dados, dict) or set(dados) != {"objetivos"}:
        raise ValueError("informe apenas objetivos")
    objetivos = dados["objetivos"]
    if (not isinstance(objetivos, list) or not objetivos
            or not all(isinstance(o, str) and o in CAMINHOS for o in objetivos)
            or len(objetivos) != len(set(objetivos))):
        raise ValueError("use objetivos conhecidos e distintos")
    passos = sorted({int(n) for o in objetivos for n in CAMINHOS[o]})
    operacoes = ("git", "implantar", "postar", "anunciar", "atender")
    return {
        "modo": "planejamento",
        "passos": passos,
        "entrevista_obrigatoria": 3 in passos,
        "validacoes_tecnicas": list(range(1, 10)) if 6 in passos else [],
        "exigem_autorizacao_propria": [o for o in operacoes if o in objetivos],
    }


def objeto(pares):
    dados = {}
    for chave, valor in pares:
        if chave in dados:
            raise ValueError("campo ou identificador repetido")
        dados[chave] = valor
    return dados


def texto(valor):
    return isinstance(valor, str) and valor.strip() not in {"", "-", "...", "?"}


def identificador(nome):
    return re.fullmatch(r"[1-9]\.[a-z0-9][a-z0-9_-]{0,62}", nome)


class Controles(HTMLParser):
    """Coleta passiva de um recorte do DOM, sem executar código ou copiar valores."""

    PAPEIS = set(("button link menuitem menuitemcheckbox menuitemradio tab switch checkbox "
                  "radio combobox option slider spinbutton textbox searchbox treeitem").split())

    def __init__(self):
        super().__init__()
        self.itens = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        papeis = (a.get("role") or "").lower().split()
        if tag == "input" and (a.get("type") or "").lower() == "hidden":
            return
        if not (tag in {"button", "input", "textarea", "select", "summary"}
                or (tag in {"a", "area"} and "href" in a)
                or self.PAPEIS.intersection(papeis)
                or {"data-controle", "data-action", "onclick", "onchange", "onkeydown",
                    "onsubmit", "aria-haspopup", "aria-keyshortcuts", "contenteditable",
                    "tabindex"}.intersection(a)):
            return
        nome = a.get("data-controle") or a.get("data-testid") or ""
        if not re.fullmatch(r"[A-Za-z0-9_.-]{1,80}", nome):
            nome = f"@{len(self.itens) + 1}"
        self.itens.append({"controle": nome, "tag": tag})


def mapear(dados):
    """Cruza candidatos do DOM com a investigação de uma única situação da tela."""
    if not isinstance(dados, dict) or set(dados) - {"html", "vinculos"} or not texto(dados.get("html")):
        raise ValueError("informe html de um contexto")
    vinculos = dados.get("vinculos", {})
    if not isinstance(vinculos, dict) or not all(isinstance(v, dict) for v in vinculos.values()):
        raise ValueError("vinculos invalidos")
    if any("sem_efeito" in v and type(v["sem_efeito"]) is not bool for v in vinculos.values()):
        raise ValueError("sem_efeito requer booleano")
    dom = Controles()
    dom.feed(dados["html"])
    dom.close()
    nomes = Counter(item["controle"] for item in dom.itens)
    grupos = {}
    for item in dom.itens:
        nome = item["controle"]
        v = vinculos.get(nome, {})
        alertas = item["alertas"] = []
        if nomes[nome] > 1:
            alertas.append("IDENTIFICADOR_REPETIDO")
            continue
        if not v:
            alertas.append("NAO_VERIFICADO")
            continue
        if not texto(v.get("tarefa")):
            alertas.append("SEM_TAREFA_COMPROVADA")
        if not texto(v.get("prova")):
            alertas.append("NAO_VERIFICADO")
        if v.get("sem_efeito") is True and texto(v.get("prova")):
            alertas.append("SEM_EFEITO")
            continue
        if not all(texto(v.get(k)) for k in ("funcao", "destino", "alvo", "efeito")):
            alertas.append("VINCULO_INCOMPLETO")
        if texto(v.get("alvo")) and texto(v.get("efeito")):
            chave = (v["alvo"].strip(), v["efeito"].strip())
            grupos.setdefault(chave, []).append(item)
    for grupo in grupos.values():
        if len(grupo) > 1:
            for item in grupo:
                item["alertas"].append("POSSIVEL_DUPLICATA")
    sem_controle = len(set(vinculos) - set(nomes))
    return {"controles": dom.itens, "vinculos_sem_controle": sem_controle,
            "revisar": not dom.itens or bool(sem_controle) or any(i["alertas"] for i in dom.itens)}


def entrevista(dados, revisao):
    """Confere o registro sem inferir intenção, analisar mensagens ou conceder aprovação."""
    if (not isinstance(dados, dict) or not isinstance(dados.get("perguntas"), list)
            or not isinstance(dados.get("pendencias"), list)):
        raise ValueError("informe perguntas e pendencias do escopo")
    perguntas = dados["perguntas"]
    bloqueios = []
    if not texto(dados.get("finalidade")):
        bloqueios.append("FINALIDADE_AUSENTE")
    if dados["pendencias"]:
        bloqueios.append("DECISAO_PENDENTE")
    if not 1 <= len(perguntas) <= 5:
        bloqueios.append("CONTAGEM_INVALIDA")
    for p in perguntas:
        if not isinstance(p, dict) or p.get("tipo") not in ("decisao", "resumo"):
            raise ValueError("esperada decisao ou resumo")
        if p["tipo"] == "decisao" and p.get("resposta") != "respondida":
            bloqueios.append("RESPOSTA_PENDENTE")
        if p["tipo"] == "resumo" and p.get("resposta") not in ("aprovado", "ajustar"):
            bloqueios.append("RESUMO_NAO_APROVADO")
    ultimo = perguntas[-1] if perguntas else {}
    aprovado = ultimo.get("tipo") == "resumo" and ultimo.get("resposta") == "aprovado"
    if not aprovado or ultimo.get("revisao") != revisao or not texto(ultimo.get("evidencia")):
        bloqueios.append("SEM_OK_VIGENTE")
    return bloqueios


def acoes(dados):
    """Compara controles por alvo e efeito em um contexto já observado."""
    if not isinstance(dados, dict) or set(dados) != {"previstas", "observadas"}:
        raise ValueError("informe previstas e observadas")
    previstas, observadas, controles = {}, Counter(), set()
    for origem in ("previstas", "observadas"):
        if not isinstance(dados[origem], list):
            raise ValueError("esperada uma lista por origem")
        for item in dados[origem]:
            if not isinstance(item, dict) or not all(texto(item.get(k)) for k in ("alvo", "efeito")):
                raise ValueError("acao sem alvo ou efeito comprovado")
            chave = (item["alvo"].strip(), item["efeito"].strip())
            if origem == "previstas":
                n = item.get("quantidade", 1)
                if chave in previstas or type(n) is not int or n < 1:
                    raise ValueError("acao prevista repetida ou quantidade invalida")
                if n > 1 and not texto(item.get("motivo")):
                    raise ValueError("excecao sem motivo")
                previstas[chave] = n
            else:
                nome = item.get("controle")
                if not texto(nome) or nome.strip() in controles:
                    raise ValueError("controle ausente ou repetido")
                controles.add(nome.strip())
                observadas[chave] += 1
    return [{"alvo": k[0], "efeito": k[1], "esperado": previstas.get(k, 0), "observado": observadas[k]}
            for k in sorted(previstas.keys() | observadas.keys()) if observadas[k] != previstas.get(k, 0)]


def conferir(dados, revisao, ate):
    """Verifica completude até o marco solicitado. O fiscal verifica o conteúdo."""
    if not isinstance(dados, dict) or set(dados) != {"plano", "provas", "perfil"}:
        raise ValueError("informe perfil, plano e provas")
    plano, provas = dados["plano"], dados["provas"]
    if dados["perfil"] not in ("funcional", "visual", "documental"):
        raise ValueError("perfil invalido")
    if not isinstance(plano, dict) or not isinstance(provas, dict) or provas.keys() - plano.keys():
        raise ValueError("plano ou provas invalidos")
    for nome, modo in plano.items():
        if not identificador(nome) or modo not in ("auto", "conferencia", "fora"):
            raise ValueError("item ou modo invalido")
        if modo == "fora" and nome[0] not in "456":
            raise ValueError("dispensa indevida")
    bloqueios = []
    for etapa in "123456789":
        itens = {k: v for k, v in plano.items() if k[0] == etapa}
        modos = set(itens.values())
        if not itens:
            raise ValueError(f"etapa {etapa} ausente do plano")
        if etapa in "19" and "conferencia" not in modos:
            raise ValueError(f"etapa {etapa} exige conferencia")
        if dados["perfil"] == "funcional" and etapa in "34568" and modos != {"fora"} and "auto" not in modos:
            raise ValueError(f"etapa {etapa} exige automacao")
        if dados["perfil"] == "visual" and etapa == "5" and modos == {"fora"}:
            raise ValueError("perfil visual exige conferir a interface")
        if int(etapa) > ate:
            continue
        for nome, modo in itens.items():
            prova = provas.get(nome)
            if not isinstance(prova, dict) or prova.get("revisao") != revisao:
                bloqueios.append(f"{nome}: prova ausente ou de outra revisao")
                continue
            if ("erro" in prova or any(type(prova[k]) is not int or prova[k] != 0
                                       for k in ("codigo", "faltam", "falhas") if k in prova)):
                bloqueios.append(f"{nome}: falha ou lacuna de execucao")
                continue
            if modo == "fora":
                if (prova.get("estado") != "NAO_SE_APLICA" or not texto(prova.get("motivo"))
                        or any(k in prova for k in ("codigo", "executados", "saida"))):
                    bloqueios.append(f"{nome}: dispensa ausente ou contraditoria")
                continue
            if prova.get("estado") != "PASSOU" or not texto(prova.get("evidencia")):
                bloqueios.append(f"{nome}: sem aprovacao comprovada")
                continue
            if modo == "auto" and ("codigo" not in prova or type(prova.get("executados")) is not int
                                   or prova["executados"] < 1 or "faltam" not in prova):
                bloqueios.append(f"{nome}: casos obrigatorios sem resultado")
    return bloqueios


def grupos(argumentos):
    """Recebe argv separados por ::: e rejeita o lote inteiro antes de iniciar."""
    if not argumentos or argumentos[0] != "--":
        raise ValueError("use -- antes do primeiro identificador")
    tarefas, atual = {}, []
    for parte in [*argumentos[1:], ":::"]:
        if parte != ":::":
            atual.append(parte)
            continue
        if len(atual) < 2 or not identificador(atual[0]) or atual[0] in tarefas or not texto(atual[1]):
            raise ValueError("informe ID unico e comando por teste")
        tarefas[atual[0]] = atual[1:]
        atual = []
    etapas = {k[0] for k in tarefas}
    if len(etapas) > 1 and not etapas <= set("456"):
        raise ValueError("etapas dependentes em um mesmo grupo")
    return tarefas


def executar(nome, comando, pasta, args):
    inicio = time.monotonic()
    log = pasta / (nome + ".log")
    resultado = {"revisao": args.revisao, "saida": str(log)}
    try:
        with log.open("xb") as saida:
            with subprocess.Popen(comando, stdin=subprocess.DEVNULL, stdout=saida,
                                  stderr=subprocess.STDOUT, start_new_session=(os.name == "posix")) as p:
                try:
                    resultado["codigo"] = p.wait(timeout=args.tempo)
                except subprocess.TimeoutExpired:
                    if os.name == "posix":
                        try:
                            os.killpg(p.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                    else:
                        p.kill()
                    p.wait()
                    resultado["erro"] = "tempo esgotado"
    except OSError as exc:
        resultado["erro"] = type(exc).__name__
    resultado["duracao_ms"] = round((time.monotonic() - inicio) * 1000)
    # Saida zero ainda requer conferir os casos no relatorio do runner.
    return resultado


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="acao", required=True)
    sub.add_parser("roteiro", help="planejar os passos pelos objetivos, sem executar ações")
    sub.add_parser("acoes", help="comparar acoes de um contexto por alvo e efeito")
    sub.add_parser("mapear", help="inventariar candidatos do HTML local sanitizado")
    chat = sub.add_parser("entrevista", help="conferir finalidade e aceite antes de editar")
    chat.add_argument("--revisao", required=True)
    rodar = sub.add_parser("rodar", help="somente comandos locais autorizados")
    checar = sub.add_parser("conferir", help="ler JSON da entrada padrao")
    for comando in (rodar, checar):
        comando.add_argument("--revisao", required=True)
    rodar.add_argument("--limite", type=int, default=2)
    rodar.add_argument("--tempo", type=int, required=True, help="segundos por comando")
    rodar.add_argument("testes", nargs=argparse.REMAINDER)
    checar.add_argument("--ate", type=int, choices=range(1, 10), required=True)
    args = parser.parse_args()
    try:
        dados = json.load(sys.stdin, object_pairs_hook=objeto)
        if args.acao == "roteiro":
            print(json.dumps(roteiro(dados)))
            return 0
        if args.acao == "mapear":
            resultado = mapear(dados)
            print(json.dumps(resultado))
            return int(resultado["revisar"])
        if args.acao == "acoes":
            divergencias = acoes(dados)
            print(json.dumps({"divergencias": divergencias}))
            return int(bool(divergencias))
        if not texto(args.revisao):
            raise ValueError("revisao vazia")
        if args.acao == "entrevista":
            bloqueios = entrevista(dados, args.revisao)
            print(json.dumps({"total": len(dados["perguntas"]), "bloqueios": bloqueios}))
            return int(bool(bloqueios))
        if args.acao == "conferir":
            bloqueios = conferir(dados, args.revisao, args.ate)
            print(json.dumps({"ate": args.ate, "bloqueios": bloqueios}))
            return int(bool(bloqueios))
        tarefas = grupos(args.testes)
        if args.limite < 1 or args.tempo < 1:
            raise ValueError("limite e tempo devem ser positivos")
        anterior = min(int(nome[0]) for nome in tarefas) - 1
        bloqueios = conferir(dados, args.revisao, anterior)
        if any(dados["plano"].get(nome) != "auto" for nome in tarefas):
            raise ValueError("teste automatico fora do plano")
        if bloqueios:
            print(json.dumps({"ate": anterior, "bloqueios": bloqueios}))
            return 1
        pasta = Path(tempfile.mkdtemp(prefix="verificar-"))
        inicio = time.monotonic()
        with ThreadPoolExecutor(max_workers=min(args.limite, len(tarefas))) as pool:
            jobs = {k: pool.submit(executar, k, v, pasta, args) for k, v in tarefas.items()}
            resultados = {k: job.result() for k, job in jobs.items()}
        print(json.dumps({"resultados": resultados, "duracao_ms": round((time.monotonic() - inicio) * 1000)}))
        return int(any(r.get("codigo") != 0 for r in resultados.values()))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    sys.exit(main())
