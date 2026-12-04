#!/usr/bin/env python3
"""Tørrkjøring: forslagene (og uttrykkene) -> noder i den nye skrivemåten.
Skriver bare til denne mappen. Endrer ikke Book. Kjøres: python3 forslag_til_noder.py FORSLAG.json ERKLAERINGER.json [DOMENER.json]"""
import json, sys, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "Tools" / "PurposePackages"))
from purpose_notation import Notation, NotationError, load_registry

notation = json.loads((REPO / "Book/haven_purpose_notation_v1.json").read_text())
legacy = {k: v for k, v in notation["scope"]["legacyCodes"].items() if not k.startswith("_")}
book = load_registry()

def strip(ref):
    return "purpose://" + ref[len("purpose://candidate."):] if ref.startswith("purpose://candidate.") else ref

# 1. scope på eksisterende noder (forslag til G1: commons, spillverkstedet personal)
existing = {}
for n in book:
    m = dict(n); old = m["purposeRef"]; m["purposeRef"] = strip(old)
    if m.get("parentRef"): m["parentRef"] = strip(m["parentRef"])
    if old != m["purposeRef"]: m["formerRefs"] = [old]
    if "game-workshop" in old or "tool-library" in old or "workbench-assistant" in old or old.startswith("purpose://candidate.game."):
        m["scope"], m["scopeName"] = "personal", "family-learning"
    else:
        m["scope"] = "commons"
    existing[m["purposeRef"]] = m

# 1b. pakkeformål og runtime-noder som ikke står i Book 23 (ett register)
import re
for p in json.load(open(REPO / "Book/haven_purpose_packages_v0.json"))["packages"]:
    for q in p.get("purposes", []):
        if q["purposeRef"] not in existing:
            existing[q["purposeRef"]] = {"purposeRef": q["purposeRef"], "parentRef": q.get("parentRef") or "purpose://quality",
                "status": "draft", "scope": "scaffold", "scopeName": "digipomps-workbench", "title": q.get("title") or q["purposeRef"],
                "summary": q["goal"]["outcome"], "goal": q["goal"], "provenance": {"source": "purpose_packages", "package": p.get("packageRef")}}
RUNTIME = Path(sys.argv[3]) if len(sys.argv) > 3 else None
if RUNTIME and RUNTIME.exists():
    src = RUNTIME.read_text()
    for ref, parent, title, summary, goal in re.findall(r'node\("(purpose://[^"]+)", "?([^",]+)"?, "([^"]*)", "([^"]*)", "([^"]*)"', src):
        parent = "purpose://root" if parent == "rootRef" else parent
        if ref not in existing:
            existing[ref] = {"purposeRef": ref, "parentRef": parent, "status": "active", "scope": "commons", "title": title,
                "summary": summary, "goal": {"goalRef": goal, "outcome": summary, "successSignals": [], "verifier": "PurposeDecomposition.swift"},
                "provenance": {"source": "CellScaffold PurposeDecomposition.swift"}}

props = json.load(open(sys.argv[1])); decl = {d["ref"]: d for d in json.load(open(sys.argv[2]))}
rows, nodes = [], {}
for p in props:
    ref = strip(p["ref"]); d = decl.get(p["ref"], {})
    if ref in existing:  # forslaget gjelder en node som finnes: legg bare til uttrykk
        mh = existing[ref].setdefault("matchingHints", {"aliases": [], "tokens": []})
        mh["aliases"] = list(dict.fromkeys(mh.get("aliases", []) + d.get("uttrykk", [])))
        mh["frames"] = {"actions": d.get("handlinger", []), "objects": d.get("objekter", [])}
        continue
    sc = legacy.get(p.get("scope") or "", {"scope": "commons"})
    node = {"purposeRef": ref, "parentRef": strip(p.get("parentRef") or ""), "status": "candidate",
            **sc, "title": p["tittel"], "summary": d.get("beskrivelse_no") or p["utfall"],
            "goal": {"goalRef": "goal." + ref[10:], "outcome": p["utfall"], "successSignals": [],
                     "verifier": "Kjetils godkjenning i PurposeReview; måling i T2"},
            "matchingHints": {"aliases": d.get("uttrykk", []), "tokens": [],
                              "frames": {"actions": d.get("handlinger", []), "objects": d.get("objekter", [])},
                              "questionWords": d.get("sporsmaalsord", []), "normalForm": d.get("normalform", "")},
            "provenance": {"track": p.get("spor"), "unit": p.get("enhet"), "scopeCode": p.get("scope")}}
    if ref != p["ref"]: node["formerRefs"] = [p["ref"]]
    if d.get("samme_som"): node["_sameAs"] = d["samme_som"]
    if d.get("usikker"): node["_uncertain"] = d["usikker"]
    nodes[ref] = node

# 2. duplikater: samme_som -> retired + replacedBy (bare når målet finnes)
for ref, n in nodes.items():
    t = n.pop("_sameAs", None)
    if isinstance(t, list): t = t[0] if t else None
    if t:
        t = strip(t)
        if t in nodes or t in existing:
            n["status"], n["replacedBy"] = "retired", t
        else:
            n["_sameAsUnresolved"] = t

# 3. felles behov (domener.json kryssdomene.felles_behov) er én node med bredt scope og domeneblader under
FELLES = Path(sys.argv[4]) if len(sys.argv) > 4 else None
if FELLES and FELLES.exists():
    for f in json.loads(FELLES.read_text())["kryssdomene"]["felles_behov"]:
        r = strip(f["ref"]); tgt = nodes.get(r) or existing.get(r)
        if tgt and tgt.get("status") != "retired" and tgt.get("scope") not in ("commons",):
            tgt["scope"] = "commons"; tgt.pop("scopeName", None)
            tgt.setdefault("provenance", {})["commonNeed"] = f.get("behov")

reg = Notation(nodes=list(existing.values()) + list(nodes.values()))
problems = collections.Counter(); out_rows = []
for ref, n in nodes.items():
    errs = [e for e in reg.validate_node(n)]
    for e in errs: problems[e.split(": ", 1)[-1].split(" ")[0] if ": " in e else e] += 1
    out_rows.append((ref, n.get("status"), n.get("scope"), n.get("scopeName") or "", n["parentRef"], n.get("replacedBy", ""), len(n["matchingHints"]["aliases"]), "; ".join(errs)))

(HERE / "kandidater.nodes.json").write_text(json.dumps(list(nodes.values()), ensure_ascii=False, indent=1))
(HERE / "eksisterende_med_scope.nodes.json").write_text(json.dumps(list(existing.values()), ensure_ascii=False, indent=1))
md = ["| ref | status | scope | scopeName | forelder | erstattet av | uttrykk | avvik |", "|---|---|---|---|---|---|---|---|"]
md += ["| " + " | ".join(str(c) for c in r) + " |" for r in sorted(out_rows)]
(HERE / "forslag-til-noder.md").write_text("\n".join(md) + "\n")
print(len(nodes), "forslag ->", collections.Counter(n["status"] for n in nodes.values()))
print("uten uttrykk:", sum(1 for n in nodes.values() if not n["matchingHints"]["aliases"]))
print("noder med avvik:", sum(1 for r in out_rows if r[-1]))
print(problems.most_common(10))
for r in out_rows:
    if r[-1]: print(" ", r[0], "|", r[-1][:160])
