# T2d: samme måling som T2b, men på Book-registeret (KB=... overstyrer), fasit normalisert.
import json, sys, copy
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import t2b as B
S = B.S
r5, R = B.r5, B.R
REG = json.load(open(os.environ.get("KB") or B.REPO + "/Book/haven_purpose_knowledge_base_v0.json"))["nodes"]
FORMER = {f: n["purposeRef"] for n in REG for f in n.get("formerRefs", [])}
REPL = {n["purposeRef"]: n["replacedBy"] for n in REG if n.get("status") == "retired" and n.get("replacedBy")}
def normalize(r):
    r = FORMER.get(r, r.replace("purpose://candidate.", "purpose://") if r.replace("purpose://candidate.", "purpose://") in {n["purposeRef"] for n in REG} else r)
    seen = set()
    while r in REPL and r not in seen: seen.add(r); r = REPL[r]
    return r
SCMAP = {"palazzo": "palazzo", "conference": "konf", "publishing": "publ", "family-learning": "pers", "digipomps-workbench": "benk",
         "correspondence": "korr", "data": "data", "copilot": "copilot", "gui": "gui"}
def node_scope(n):
    if n.get("scope") == "commons": return "commons"
    if n.get("scope") == "protocol": return "prot"
    return SCMAP.get(n.get("scopeName") or n.get("scopeDomain"), "commons")

def build(scope_mode):
    base = R.load_register(())
    nodes = {}
    for r, n in base.items():      # R5-noder som ikke er i ny fil (samtalehandlinger, librarian m.m.) beholdes som de er
        n = copy.deepcopy(n); n["scope"] = "commons"; nodes[r] = n
    lex = {r: list(v) for r, v in B.L0.items() if not r.startswith("purpose://conversation")}
    acts = {r: v for r, v in B.L0.items() if r.startswith("purpose://conversation")}
    desc = dict(B.D0); frames = dict(B.F0)
    m0 = r5.Matcher(flags=dict(lex=False, desc_no=False, acts=False, dekomp=False, frames=False))
    for n in REG:
        r = n["purposeRef"]
        if n.get("status") == "retired": nodes.pop(r, None); continue
        mh = n.get("matchingHints") or {}
        old = nodes.get(r)
        nodes[r] = {"ref": r, "parent": n.get("parentRef"), "title": n.get("title", ""), "desc": (old or {}).get("desc") or n.get("summary", ""),
                    "aliases": (old or {}).get("aliases", []), "tokens": (old or {}).get("tokens", []), "signals": (old or {}).get("signals", []),
                    "outcome": (old or {}).get("outcome", ""), "src": "ny", "facetOnly": (old or {}).get("facetOnly", False),
                    "neverSurface": False, "scope": node_scope(n)}
        fr = mh.get("frames")
        if fr:   # forslag med erklæring i ny skrivemåte
            desc[r] = (desc.get(r, "") + " " + n.get("summary", "")).strip()
            lex.setdefault(r, []).extend(list(mh.get("aliases") or []) + ([mh["normalForm"]] if mh.get("normalForm") else []))
            hv = {r5.stem(w) for v in fr.get("actions") or [] for w in m0.words(v) if w not in r5.STOP}
            ob = {r5.stem(w) for v in fr.get("objects") or [] for w in m0.words(v) if w not in r5.STOP}
            f = frames.setdefault(r, {"handlinger": set(), "objekter": set()}); f["handlinger"] |= hv; f["objekter"] |= ob
    for n in nodes.values():
        if n["parent"] not in nodes: n["parent"] = None if n["ref"] == "purpose://root" else (n["parent"] if n["parent"] in nodes else None)
    flags = dict(desc_no=True, frames=True, dekomp=False, lex=True, acts=True, hints=False, phrase_stem=False, scope=(scope_mode != "none"))
    m = r5.Matcher(flags=flags, lexicon=lex, desc_no=desc, frames=frames, acts=acts, nodes=nodes, cov_alpha=B.V["build"]["cov_alpha"])
    def scope(flate, text, sc, m=m):
        if scope_mode == "none": return sc
        if scope_mode in ("filter", "wrong"):
            keep = {"commons", "prot", flate}
            return {r: s for r, s in sc.items() if m.nodes.get(r, {}).get("scope", "commons") in keep or r.startswith("purpose://conversation")}
        ntok = len(m.toks(text)); w = 1.0 - min(1.0, ntok / 6.0)
        return {r: (s * (1 + 3.0 * max(w, 0.3)) if m.nodes.get(r, {}).get("scope") == flate else s) for r, s in sc.items()}
    m.scope = scope
    return m

if __name__ == "__main__":
    sets = {"gammelt_39": B.old_set(), "nytt_uavhengig": B.new_set()}
    for rows in sets.values():
        for t in rows: t["accept"] = {normalize(a) for a in t["accept"]}; t["alt"] = {normalize(a) for a in t["alt"]}
    out = {}
    for mode in ("none", "rank", "filter", "wrong"):
        m = build(mode)
        if mode == "none":
            miss = sorted({a for rows in sets.values() for t in rows for a in t["accept"] if a not in m.nodes})
            print("noder", len(m.nodes), "fasit-refs som mangler i registeret:", len(miss), miss[:12])
        for sn, rows in sets.items():
            res = B.run(m, rows, mode, False); out[f"{sn}/{mode}"] = {"alle": B.summ(res), "rader": res}
            print(sn, mode, out[f"{sn}/{mode}"]["alle"], flush=True)
    json.dump(out, open(S + "/t2b/t2d_resultat.json", "w"), ensure_ascii=False, indent=1, default=list)
