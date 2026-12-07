# WP5: T2 på Book-registeret, terskel satt på utviklingssett (kryss: U1->U2, U2->U1).
# Bruk: PYTHONHASHSEED=0 python3 t2e.py [overlegg|bare-book]   (KB=<fil> overstyrer registeret)
import json, sys
import t2d as D
B = D.B
print("KB-noder", len(D.REG), {s: sum(n.get("status")==s for n in D.REG) for s in ("active","draft","candidate","retired")})
rows = B.new_set(); old = B.old_set()
for t in rows + old: t["accept"] = {D.normalize(a) for a in t["accept"]}; t["alt"] = {D.normalize(a) for a in t["alt"]}
out = {}
def score(m, rows, mode):
    r = []
    for t in rows:
        rk = m(t["ctx"], t["tekst"]); b = rk[0] if rk else (B.U, 0)
        r.append({"id": t["id"], "w": t.get("writer"), "neg": t["neg"], "ref": b[0], "s": b[1], "acc": t["accept"], "top3": [x for x, _ in rk[:3]]})
    return r
def ev(r, tau):
    real = [x for x in r if not x["neg"]]; neg = [x for x in r if x["neg"]]
    hit = sum(x["s"] >= tau and x["ref"] in x["acc"] for x in real)
    wrong = sum(x["s"] >= tau and x["ref"] not in x["acc"] for x in real)
    fa = sum(x["s"] >= tau and not x["ref"].startswith("purpose://conversation") for x in neg)
    return {"n": len(real), "top1": round(hit/len(real), 3), "feil": round(wrong/len(real), 3), "ukjent": round(1-(hit+wrong)/len(real), 3),
            "top3": round(sum(x["s"] >= tau and any(a in x["acc"] for a in x["top3"]) for x in real)/len(real), 3),
            "negFA": round(fa/max(1, len(neg)), 3), "n_neg": len(neg), "ci95": B.ci(hit, len(real))}
TAUS = [round(0.10 + 0.01*i, 2) for i in range(41)]
def pick(r, cap):   # høyest top1 med negFA <= cap; ved likhet høyest tau
    ok = [(ev(r, t)["top1"], t) for t in TAUS if ev(r, t)["negFA"] <= cap]
    return max(ok)[1] if ok else TAUS[-1]
import copy
r5 = D.r5
def build_pure(scope_mode):
    """Bare Book 23: ingen oktober-leksikon, ingen oktober-noder. Alt matcheren ser, står i registeret."""
    nodes = {}; lex = {}; desc = {}; frames = {}
    m0 = r5.Matcher(flags=dict(lex=False, desc_no=False, acts=False, dekomp=False, frames=False))
    for n in D.REG:
        r = n["purposeRef"]
        if n.get("status") == "retired": continue
        mh = n.get("matchingHints") or {}
        nodes[r] = {"ref": r, "parent": n.get("parentRef"), "title": n.get("title", ""), "desc": n.get("summary", ""),
                    "aliases": list(mh.get("aliases") or []), "tokens": list(mh.get("tokens") or []), "signals": [],
                    "outcome": (n.get("goal") or {}).get("outcome", ""), "src": "book", "facetOnly": False, "neverSurface": False,
                    "scope": D.node_scope(n)}
        desc[r] = n.get("summary", "")
        if mh.get("normalForm"): lex[r] = [mh["normalForm"]]
        fr = mh.get("frames") or {}
        if fr:
            frames[r] = {"handlinger": {r5.stem(w) for v in fr.get("actions") or [] for w in m0.words(v) if w not in r5.STOP},
                         "objekter": {r5.stem(w) for v in fr.get("objects") or [] for w in m0.words(v) if w not in r5.STOP}}
    for n in nodes.values():
        if n["parent"] not in nodes: n["parent"] = None
    flags = dict(desc_no=True, frames=True, dekomp=False, lex=True, acts=False, hints=True, signals=False, phrase_stem=False, scope=(scope_mode != "none"))
    m = r5.Matcher(flags=flags, lexicon=lex, desc_no=desc, frames=frames, acts={}, nodes=nodes, cov_alpha=B.V["build"]["cov_alpha"])
    def scope(flate, text, sc, m=m):
        if scope_mode == "none": return sc
        if scope_mode == "filter":
            keep = {"commons", "prot", flate}
            return {r: s for r, s in sc.items() if m.nodes.get(r, {}).get("scope", "commons") in keep}
        ntok = len(m.toks(text)); w = 1.0 - min(1.0, ntok / 6.0)
        return {r: (s * (1 + 3.0 * max(w, 0.3)) if m.nodes.get(r, {}).get("scope") == flate else s) for r, s in sc.items()}
    m.scope = scope
    return m
VARIANT = sys.argv[1] if len(sys.argv) > 1 else "overlegg"
BUILD = build_pure if VARIANT == "bare-book" else D.build
for mode in ("none", "rank", "filter"):
    m = BUILD(mode)
    if mode == "none":
        miss = sorted({a for t in rows + old for a in t["accept"] if a not in m.nodes}); print("matcher-noder", len(m.nodes), "fasit-refs mangler:", len(miss), miss)
    r = score(m, rows, mode); ro = score(m, old, mode)
    o = {"tau_gammel_%.3f" % B.TAU: ev(r, B.TAU), "gammelt_39_tau_gammel": ev(ro, B.TAU)}
    for cap in (0.10, 0.05):
        parts = {}
        for dev, test in (("U1", "U2"), ("U2", "U1")):
            tau = pick([x for x in r if x["w"] == dev], cap); parts[f"dev{dev}_test{test}"] = {"tau": tau, **ev([x for x in r if x["w"] == test], tau)}
        n = sum(p["n"] for p in parts.values()); nn = sum(p["n_neg"] for p in parts.values())
        parts["samlet"] = {k: round(sum(p[k]*p["n"] for p in parts.values())/n, 3) for k in ("top1", "feil", "ukjent", "top3")}
        parts["samlet"]["negFA"] = round(sum(p["negFA"]*p["n_neg"] for p in list(parts.values())[:2])/nn, 3)
        tau_all = pick(r, cap); parts["tau_hele_settet"] = tau_all; parts["gammelt_39"] = ev(ro, tau_all)
        o[f"negFA<={cap}"] = parts
    out[mode] = o; 
f = lambda d: " ".join(f"{k}={d[k]}" for k in ("tau", "top1", "feil", "ukjent", "top3", "negFA") if k in d)
for mode, v in out.items():
    print(mode, "tau0.16:", f(v["tau_gammel_%.3f" % B.TAU]), "| gml39:", f(v["gammelt_39_tau_gammel"]))
    for c in ("negFA<=0.1", "negFA<=0.05"): print("  ", c, "samlet:", f(v[c]["samlet"]), "| A:", f(v[c]["devU1_testU2"]), "| B:", f(v[c]["devU2_testU1"]))
json.dump(out, open(D.S + "/t2e_resultat_%s.json" % VARIANT, "w"), ensure_ascii=False, indent=1)
