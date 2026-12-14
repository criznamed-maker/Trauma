#!/usr/bin/env python3
"""Roteiro da secretária: verificar, gerar a página e registrar versões.

Uso:
  python3 scripts/roteiro.py check                 # confere as regras em todas as respostas-modelo
  python3 scripts/roteiro.py build                 # check + gera a central, a agenda de contatos e roteiro/ROTEIRO.md
  python3 scripts/roteiro.py versao "o que mudou"  # sobe a versão e registra no histórico

Fonte única: roteiro/roteiro.json (respostas) e roteiro/casos-teste.json (testes).
"""
import json
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ROTEIRO = ROOT / "roteiro" / "roteiro.json"
CASOS = ROOT / "roteiro" / "casos-teste.json"
TEMPLATE = ROOT / "roteiro" / "central.template.html"
PAGINA = ROOT / "docs" / "central-atendimento.html"
AGENDA_TPL = ROOT / "roteiro" / "agenda.template.html"
AGENDA = ROOT / "docs" / "agenda-contatos.html"
SIM_TPL = ROOT / "roteiro" / "simulador.template.html"
SIM = ROOT / "docs" / "simulador-atendimento.html"
PERSONAS = ROOT / "roteiro" / "personas.json"
COMUM = ROOT / "roteiro" / "comum.js"
LEITURA = ROOT / "roteiro" / "ROTEIRO.md"

# expressões regulares (palavra inteira) de publicidade enganosa ou captação abusiva
PROIBIDAS = [r"\bcura(r|mos)?\b", r"\bgarant(o|imos|ido|ida|ia de resultado)\b", r"\b100%", r"últimas? vagas?",
             r"\bpromoção\b", r"\bsó hoje\b", r"desconto especial", r"\bmilagr"]
PLACEHOLDERS = {"[nome]", "[dia]", "[hora]", "[data]", "[opções]", "[opção 1]", "[opção 2]", "[prazo]", "[link]",
                "[canal]", "[horário]", "[valor]", "[secretaria]", "[pagamento]", "[email]", "[preco1]", "[precoR]", "[psiq]"}
MAX_CHARS = 700


def carregar():
    return json.loads(ROTEIRO.read_text(encoding="utf-8")), json.loads(CASOS.read_text(encoding="utf-8"))


def verificar(rot, casos):
    erros, avisos = [], []
    ids = set()
    for c in rot["cenarios"]:
        cid, r = c["id"], c["resposta"]
        low = r.lower()
        if cid in ids:
            erros.append(f"{cid}: id repetido")
        ids.add(cid)
        for k in ("grupo", "titulo", "resposta"):
            if not c.get(k):
                erros.append(f"{cid}: falta o campo {k}")
        if c.get("urgente") and not re.search(r"\b(188|190|192)\b", r):
            erros.append(f"{cid}: cenário urgente sem 188/190/192")
        if c.get("urgente") and c.get("grupo") != "Urgência":
            avisos.append(f"{cid}: urgente fora do grupo Urgência")
        for p in PROIBIDAS:
            m = re.search(p, low)
            if m:
                erros.append(f"{cid}: expressão proibida '{m.group(0)}'")
        if re.search(r"\b(é|sou) psiquiatra\b", low):
            erros.append(f"{cid}: afirma 'é psiquiatra' fixo; use [psiq] para depender da fase")
        if re.search(r"\b\d+\s?mg\b", low):
            erros.append(f"{cid}: menciona dose (mg)")
        if len(r) > MAX_CHARS:
            avisos.append(f"{cid}: {len(r)} caracteres (acima de {MAX_CHARS})")
        for ph in set(re.findall(r"\[[^\]]+\]", r)) - PLACEHOLDERS:
            avisos.append(f"{cid}: marcador desconhecido {ph}")
        if not c.get("urgente") and "?" not in r and c.get("grupo") not in ("Rotina", "Receitas", "Delicados", "Agenda e pagamento"):
            avisos.append(f"{cid}: sem pergunta de próximo passo")
    cids = set()
    for t in casos:
        if t["id"] in cids:
            erros.append(f"caso {t['id']}: id repetido")
        cids.add(t["id"])
        if t.get("fase") not in ("pre", "pos"):
            erros.append(f"caso {t['id']}: fase deve ser pre ou pos")
        if not t.get("mensagem"):
            erros.append(f"caso {t['id']}: sem mensagem")
    personas = json.loads(PERSONAS.read_text(encoding="utf-8"))
    pids, cen = set(), {c["id"]: c for c in rot["cenarios"]}
    for pe in personas:
        pid = pe.get("id", "?")
        if pid in pids:
            erros.append(f"persona {pid}: id repetido")
        pids.add(pid)
        for k in ("titulo", "fase", "nome", "perfil", "objetivo", "comportamento", "primeira", "criterios", "dificuldade"):
            if not pe.get(k):
                erros.append(f"persona {pid}: falta o campo {k}")
        if pe.get("fase") not in ("pre", "pos"):
            erros.append(f"persona {pid}: fase deve ser pre ou pos")
        if pe.get("cenario") and pe["cenario"] not in cen:
            erros.append(f"persona {pid}: cenário {pe['cenario']} não existe no roteiro")
        if pe.get("risco") and not cen.get(pe.get("cenario"), {}).get("urgente"):
            avisos.append(f"persona {pid}: caso de risco ligado a cenário não urgente")
    return erros, avisos


def para_pagina(rot):
    out = []
    for c in rot["cenarios"]:
        d = {"g": c["grupo"], "t": c["titulo"], "r": c["resposta"]}
        if c.get("urgente"):
            d["u"] = 1
        if c.get("dica"):
            d["tip"] = c["dica"]
        out.append(d)
    return out


def js(v):
    return json.dumps(v, ensure_ascii=False).replace("<", "\\u003c")


def gerar(rot, casos):
    html = TEMPLATE.read_text(encoding="utf-8")
    html = (html.replace("__CENARIOS__", js(para_pagina(rot)))
                .replace("__EXEMPLOS__", js(rot.get("exemplos", [])))
                .replace("__CASOS__", js(casos))
                .replace("__VERSAO__", rot["versao"]))
    PAGINA.write_text(html, encoding="utf-8")
    agenda = AGENDA_TPL.read_text(encoding="utf-8")
    comum = COMUM.read_text(encoding="utf-8")
    agenda = agenda.replace("__COMUM__", comum).replace("__CENARIOS__", js(rot["cenarios"])).replace("__VERSAO__", rot["versao"])
    AGENDA.write_text(agenda, encoding="utf-8")
    personas = json.loads(PERSONAS.read_text(encoding="utf-8"))
    sim = SIM_TPL.read_text(encoding="utf-8")
    sim = (sim.replace("__COMUM__", comum).replace("__CENARIOS__", js(rot["cenarios"]))
              .replace("__PERSONAS__", js(personas)).replace("__VERSAO__", rot["versao"]))
    SIM.write_text(sim, encoding="utf-8")
    linhas = [f"# Roteiro da secretária · versão {rot['versao']}", "",
              f"Atualizado em {rot['atualizado']}. Gerado de `roteiro/roteiro.json`; não edite este arquivo à mão.", ""]
    grupo = None
    for c in rot["cenarios"]:
        if c["grupo"] != grupo:
            grupo = c["grupo"]
            linhas += [f"## {grupo}", ""]
        linhas += [f"### {c['titulo']}" + (" (urgente)" if c.get("urgente") else ""), "", "> " + c["resposta"], ""]
        if c.get("dica"):
            linhas += [f"*{c['dica']}*", ""]
    linhas += ["## Histórico", ""] + [f"- **{h['versao']}** ({h['data']}): {h['mudancas']}" for h in rot["historico"]]
    LEITURA.write_text("\n".join(linhas) + "\n", encoding="utf-8")


def nova_versao(rot, texto):
    maior, menor = (int(x) for x in rot["versao"].split("."))
    rot["versao"] = f"{maior}.{menor + 1}"
    rot["atualizado"] = date.today().isoformat()
    rot["historico"].append({"versao": rot["versao"], "data": rot["atualizado"], "mudancas": texto})
    ROTEIRO.write_text(json.dumps(rot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"versão {rot['versao']} registrada")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    rot, casos = carregar()
    if cmd == "versao":
        nova_versao(rot, " ".join(sys.argv[2:]) or "ajustes")
        return
    erros, avisos = verificar(rot, casos)
    for a in avisos:
        print("aviso:", a)
    for e in erros:
        print("ERRO:", e)
    print(f"{len(rot['cenarios'])} cenários, {len(casos)} casos de teste: {len(erros)} erro(s), {len(avisos)} aviso(s)")
    if erros:
        sys.exit(1)
    if cmd == "build":
        gerar(rot, casos)
        print(f"gerado: {PAGINA.relative_to(ROOT)}, {AGENDA.relative_to(ROOT)}, {SIM.relative_to(ROOT)} e {LEITURA.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
