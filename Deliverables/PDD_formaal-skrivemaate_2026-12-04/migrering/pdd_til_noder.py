#!/usr/bin/env python3
"""Tørrkjøring: formålene i §1 i hver PDD -> noder i den nye skrivemåten.
Scope kommer fra Kjetils godkjente scope for PDD-en (pdd-review.json prop_scope), arvet av alle noder i PDD-en.
Bruk: python3 pdd_til_noder.py PDD_REVIEW.json  (skriver pdd.nodes.json og pdd-avvik.md her)"""
import json, re, sys, glob, collections
from pathlib import Path
HERE = Path(__file__).resolve().parent; REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "Tools/PurposePackages"))
from purpose_notation import Notation
legacy = {k: v for k, v in json.loads((REPO / "Book/haven_purpose_notation_v1.json").read_text())["scope"]["legacyCodes"].items() if not k.startswith("_")}
strip = lambda r: "purpose://" + r[len("purpose://candidate."):] if r.startswith("purpose://candidate.") else r
REF = re.compile(r"purpose://[A-Za-z0-9.\-_/]+[A-Za-z0-9]")
review = {i["dir"].split("/")[-1]: i for i in json.load(open(sys.argv[1]))["items"]}
nodes, src = {}, {}
for f in sorted(glob.glob(str(REPO / "Deliverables/PDD_*/FORMAALSSPEC.md"))):
    pdd = Path(f).parent.name
    if pdd == HERE.parent.name: continue
    s = Path(f).read_text()
    try: sec = s[s.index("## 1."):s.index("## 2.")]
    except ValueError: continue
    rows = [l for l in sec.splitlines() if l.startswith("|")]
    hdr = next((r for r in rows if "purposeRef" in r), None)
    if not hdr: continue
    cols = [c.strip().lower() for c in hdr.strip("|").split("|")]
    ci = lambda *keys: next((i for i, c in enumerate(cols) if any(c.startswith(k) for k in keys)), None)
    iref, it, ip, ig, iv, ist = ci("purposeref", "blad"), ci("tittel"), ci("forelder"), ci("goal", "mål"), ci("verifier"), ci("status")
    sc = legacy.get((review.get(pdd) or {}).get("prop_scope") or "", None)
    for r in rows[rows.index(hdr) + 2:]:
        c = [x.strip().strip("`") for x in r.strip().strip("|").split("|")]
        if iref is None or iref >= len(c): continue
        m = REF.search(c[iref])
        if not m: continue
        old = m.group(0); ref = strip(old)
        par = REF.search(c[ip]) if ip is not None and ip < len(c) else None
        node = {"purposeRef": ref, "parentRef": strip(par.group(0)) if par else None, "status": "candidate",
                "title": c[it] if it is not None and it < len(c) else "", "summary": c[ig] if ig is not None and ig < len(c) else "",
                "goal": {"goalRef": "goal." + ref[10:], "outcome": c[ig] if ig is not None and ig < len(c) else "", "successSignals": [],
                         "verifier": c[iv] if iv is not None and iv < len(c) else ""},
                "provenance": {"pdd": pdd, "pddStatus": c[ist] if ist is not None and ist < len(c) else ""}}
        if sc: node.update(sc)
        if old != ref: node["formerRefs"] = [old]
        if ref in nodes: src[ref].append(pdd); continue
        nodes[ref] = node; src[ref] = [pdd]
reg_nodes = json.load(open(HERE / "register_toerrkjoering.json"))["nodes"]
known = {n["purposeRef"] for n in reg_nodes}
new = {r: n for r, n in nodes.items() if r not in known}
# forelder som er ukjent kandidat i gammel form, eller tom: roten i PDD-en arver PDD-ens godkjente forelder
for r, n in new.items():
    rv = review.get(n["provenance"]["pdd"]) or {}
    if not n["parentRef"] and rv.get("prop_parent"): n["parentRef"] = strip(rv["prop_parent"]); n["provenance"]["parentFrom"] = "pdd-review"
    if not n.get("scope"): n["scope"] = "commons"; n["provenance"]["scopeFrom"] = "standard (PDD uten godkjent scope)"
reg = Notation(nodes=reg_nodes + list(new.values()))
errs = {r: reg.validate_node(n) for r, n in new.items()}
bad = {r: e for r, e in errs.items() if e}
(HERE / "pdd.nodes.json").write_text(json.dumps(list(new.values()), ensure_ascii=False, indent=1))
md = ["| ref | PDD | avvik |", "|---|---|---|"] + [f"| {r} | {new[r]['provenance']['pdd']} | {'; '.join(e)} |" for r, e in sorted(bad.items())]
(HERE / "pdd-avvik.md").write_text("\n".join(md) + "\n")
print(len(nodes), "refs i §1;", len(new), "nye;", sum(1 for v in src.values() if len(v) > 1), "brukt i flere PDD-er;", len(bad), "med avvik")
print(collections.Counter(e.split(": ", 1)[-1][:30] for v in bad.values() for e in v).most_common(6))
print("scope:", collections.Counter((n.get("scope"), n.get("scopeName")) for n in new.values()).most_common(12))
