#!/usr/bin/env python3
"""Lager importfil for arbeidsbenkens Formål-fane (haven.purpose-review.v0) og tabellen forslag -> node, fra Book 23."""
import json, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent; REPO = HERE.parents[2]
kb = json.loads((REPO / "Book/haven_purpose_knowledge_base_v0.json").read_text())
nodes = {n["purposeRef"]: n for n in kb["nodes"]}
cand = {r for r, n in nodes.items() if n["status"] == "candidate"}
keep = set(cand)
for r in list(cand):
    p = nodes[r].get("parentRef")
    while p and p not in keep:
        keep.add(p); p = nodes.get(p, {}).get("parentRef")
label = lambda n: n["scope"] + (f"/{n['scopeName']}" if n.get("scopeName") else "")
out = []
for r in sorted(keep, key=lambda r: (r != "purpose://root", r)):
    n = nodes[r]
    out.append({"ref": r, "parentRef": n.get("parentRef"), "title": n.get("title", ""), "outcome": n.get("goal", {}).get("outcome", ""),
                "signals": n.get("goal", {}).get("successSignals", []), "verifier": n.get("goal", {}).get("verifier", ""),
                "status": n["status"], "phase": label(n)})
src = collections.Counter((nodes[r].get("provenance") or {}).get("source", "Book 23")[:40] for r in cand)
tree = {"id": "formaal-kandidater-2026-12-05", "title": "Formålskandidater i én skrivemåte", "pdd": "PDD_formaal-skrivemaate_2026-12-04",
        "gate": "G1", "anchorRef": "purpose://root", "anchorLabel": "Book 23: purpose://root",
        "anchorNote": "Alle kandidater i Book 23 etter migreringen 05.12, med forfedrene som kontekst. Fase = scope.",
        "lede": f"{len(cand)} kandidater til godkjenning. Godkjenning flytter en node fra candidate til draft; den gir ingen rettighet.",
        "rootRef": "purpose://root", "approverName": "Kjetil", "next": 2, "nodes": out,
        "analysis": {"sections": [{"title": "Hvor kandidatene kommer fra", "table": {"head": ["Kilde", "Antall"], "rows": [[k, str(v)] for k, v in src.most_common()]}}]}}
(HERE.parent / "formaalsside" / "kandidater.purpose-review.json").write_text(json.dumps(tree, ensure_ascii=False, indent=1))
# tabell forslag -> node
props = json.loads((HERE / "inndata/forslag_alle.json").read_text())
rows = ["| forslag | node | status | scope | forelder | uttrykk |", "|---|---|---|---|---|---|"]
missing = 0
for p in props:
    ref = p["ref"].replace("purpose://candidate.", "purpose://")
    n = nodes.get(ref) or next((m for m in nodes.values() if p["ref"] in m.get("formerRefs", [])), None)
    if not n: missing += 1; rows.append(f"| {p['ref']} | MANGLER | | | | |"); continue
    st = n["status"] + (f" → {n['replacedBy']}" if n.get("replacedBy") else "")
    rows.append(f"| {p['ref']} | {n['purposeRef']} | {st} | {label(n)} | {n.get('parentRef')} | {len((n.get('matchingHints') or {}).get('aliases', []))} |")
(HERE.parent / "forslag-til-noder.md").write_text(f"# Forslag → node\n\n{len(props)} forslag, {missing} uten node.\n\n" + "\n".join(rows) + "\n")
print(len(cand), "kandidater,", len(out), "noder i siden;", len(props), "forslag,", missing, "uten node")
