# T2b: som T2, men de foreslåtte formålene har erklæringer (uttrykk, handlinger, objekter). Måler gammelt og nytt sett.
import json, re, glob, sys, copy, random
import os
S = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # .../maaling
REPO = os.path.abspath(os.path.join(S, "..", "..", ".."))
K = REPO + "/Deliverables/PDD_formaalsregister-som-graf_2026-09-11/maaling/natt-2026-10-07/kode_og_data"
sys.path.insert(0, K)
import r5, register_v1 as R, fablelex
V = json.load(open(K + "/VALGT.json")); TAU = V["tau"]; U = r5.U
SC = ["palazzo", "konf", "publ", "pers", "benk", "korr", "data", "copilot", "gui", "prot"]
PREFIX = [("event.", "konf"), ("arendalsuka", "konf"), ("palazzo", "palazzo"), ("publication", "publ"), ("music", "publ"),
          ("candidate.game", "pers"), ("game", "pers"), ("benk", "benk"), ("admin", "benk"), ("copilot", "copilot"),
          ("personal.chat", "copilot"), ("gui", "gui"), ("skeleton", "gui"), ("correspondence", "korr")]
def scope_of_ref(r):
    k = r.replace("purpose://", "")
    for p, s in PREFIX:
        if k.startswith(p): return s
    return "commons"
REF = re.compile(r"(purpose://[A-Za-z0-9_.\-/]+|candidate\.[A-Za-z0-9_.\-]+)")
norm = lambda r: (r if r.startswith("purpose://") else "purpose://" + r).rstrip(".,;)")

props = {p["ref"]: p for p in json.load(open(S + "/t2b/forslag_alle.json"))}
decl = {}
for f in sorted([S + "/t2b/erklaeringer.json"]):
    for r in json.load(open(f)): decl[r["ref"]] = r
# duplikater: samme_som -> kanonisk ref (følg kjeden)
def canon(r, seen=()):
    d = decl.get(r)
    if d and d.get("samme_som") and d["samme_som"] != r and d["samme_som"] not in seen:
        return canon(d["samme_som"], seen + (r,))
    return r

BASE = R.load_register(())
D0, L0, F0, _ = fablelex.load(d=V["build"]["d"])

def build(with_decl, merge_dups, scope_mode):
    nodes = copy.deepcopy(BASE)
    for r, n in nodes.items(): n["scope"] = scope_of_ref(r)
    for r, p in props.items():
        if merge_dups and canon(r) != r: continue
        sc = (p.get("scope") or "").split("|")[0].strip()
        nodes[r] = {"ref": r, "parent": p.get("parentRef") if p.get("parentRef") in nodes else None, "title": p.get("tittel", ""),
                    "desc": p.get("utfall", ""), "aliases": [], "tokens": [], "signals": [], "outcome": "", "src": "forslag",
                    "facetOnly": False, "neverSurface": False, "scope": sc if sc in SC else scope_of_ref(r)}
    desc = dict(D0); lex = {r: list(v) for r, v in L0.items() if not r.startswith("purpose://conversation")}
    acts = {r: v for r, v in L0.items() if r.startswith("purpose://conversation")}
    frames = dict(F0)
    if with_decl:
        m0 = r5.Matcher(flags=dict(lex=False, desc_no=False, acts=False, dekomp=False, frames=False))
        for r, d in decl.items():
            t = canon(r) if merge_dups else r
            if t not in nodes: continue
            desc[t] = (desc.get(t, "") + " " + d.get("beskrivelse_no", "")).strip()
            lex.setdefault(t, []).extend(list(d.get("uttrykk") or []) + ([d["normalform"]] if d.get("normalform") else []))
            hv = {r5.stem(w) for v in d.get("handlinger") or [] for w in m0.words(v) if w not in r5.STOP}
            ob = {r5.stem(w) for v in d.get("objekter") or [] for w in m0.words(v) if w not in r5.STOP}
            fr = frames.setdefault(t, {"handlinger": set(), "objekter": set()})
            fr["handlinger"] |= hv; fr["objekter"] |= ob
    flags = dict(desc_no=True, frames=True, dekomp=False, lex=True, acts=True, hints=False, phrase_stem=False, scope=(scope_mode != "none"))
    m = r5.Matcher(flags=flags, lexicon=lex, desc_no=desc, frames=frames, acts=acts, nodes=nodes, cov_alpha=V["build"]["cov_alpha"])
    def scope(flate, text, sc, m=m):
        if scope_mode == "none": return sc
        if scope_mode in ("filter", "wrong"):
            keep = {"commons", "prot", flate}
            return {r: s for r, s in sc.items() if m.nodes.get(r, {}).get("scope", "commons") in keep or r.startswith("purpose://conversation")}
        ntok = len(m.toks(text)); w = 1.0 - min(1.0, ntok / 6.0)
        return {r: (s * (1 + 3.0 * max(w, 0.3)) if m.nodes.get(r, {}).get("scope") == flate else s) for r, s in sc.items()}
    m.scope = scope
    return m

# testsett
def old_set():
    T = [t for t in json.load(open(S + "/analyse/alle_testoppgaver.json")) if t["type"] == "ytring"]
    out = []
    for t in T:
        segs = re.split(r"\s\|\s|\|| vs |; i |; på |på Arendalsuka|i konferanse", t["fasit_ref"])
        acc = set([norm(x) for x in REF.findall(segs[0])][:1])
        mm = re.search(r"i dag[:\s]+([^)]*)", segs[0])
        if mm: acc |= {norm(x) for x in REF.findall(mm.group(1))}
        alt = {norm(x) for s in segs[1:] for x in REF.findall(s)} - acc
        ctx = re.split(r"[|\s(]", t.get("scope") or "")[0] or "commons"
        out.append({"id": t["id"], "tekst": t["tekst"], "accept": acc, "alt": alt, "ctx": ctx, "neg": False, "ks": t["krever_scope"]})
    return out
def new_set():
    out = []
    for f in sorted(glob.glob(S + "/t2b/ytr/U*.json")):
        for x in json.load(open(f))["meldinger"]:
            neg = x["gold"] == "NEG"
            out.append({"id": x["id"], "tekst": x["tekst"], "accept": set() if neg else {x["gold"]}, "alt": set(),
                        "ctx": x.get("kontekst") or "commons", "neg": neg, "ks": False, "writer": x["id"][:2]})
    return out

def run(m, rows, mode, merge):
    res = []
    for t in rows:
        ctx = t["ctx"]
        if mode == "wrong": ctx = SC[(SC.index(ctx) + 3) % len(SC)] if ctx in SC else "palazzo"
        rk = m(ctx, t["tekst"]); b = rk[0] if rk else (U, 0)
        p = b[0] if b[1] >= TAU else U
        acc = {canon(a) for a in t["accept"]} | t["accept"] if merge else t["accept"]
        top3 = [x for x, s in rk[:3]] if b[1] >= TAU else []
        res.append({"id": t["id"], "neg": t["neg"], "pred": p, "hit": (p in acc), "top3": any(x in acc for x in top3),
                    "alt": p in t["alt"], "unknown": p == U, "ks": t["ks"], "tekst": t["tekst"], "gold": sorted(t["accept"]), "score": round(b[1], 3)})
    return res
def ci(k, n, B=2000, rnd=random.Random(1)):
    if not n: return None
    xs = [1] * k + [0] * (n - k); s = sorted(sum(rnd.choice(xs) for _ in range(n)) / n for _ in range(B))
    return [round(s[int(B * .025)], 3), round(s[int(B * .975)], 3)]
def summ(res):
    real = [x for x in res if not x["neg"]]; neg = [x for x in res if x["neg"]]
    k = sum(x["hit"] for x in real)
    o = {"n": len(real), "top1": round(k / max(1, len(real)), 3), "ci95": ci(k, len(real)), "top3": round(sum(x["top3"] for x in real) / max(1, len(real)), 3),
         "feil_domene": sum(x["alt"] for x in real), "ukjent": sum(x["unknown"] for x in real)}
    if neg: o["negFA"] = round(sum(not x["unknown"] and not x["pred"].startswith("purpose://conversation") for x in neg) / len(neg), 3); o["n_neg"] = len(neg)
    return o

if __name__ == "__main__":
    sets = {"gammelt_39": old_set(), "nytt_uavhengig": new_set()}
    out = {"tau": TAU, "n_erklaeringer": len(decl), "duplikater": {r: canon(r) for r in decl if canon(r) != r}, "resultat": {}}
    print("erklæringer", len(decl), "duplikater", len(out["duplikater"]))
    for name, (wd, mg) in {"uten_erklaeringer": (False, False), "med_erklaeringer": (True, False), "med_erklaeringer_og_sammenslaatte_duplikater": (True, True)}.items():
        for mode in ("none", "rank", "filter", "wrong"):
            m = build(wd, mg, mode)
            for sn, rows in sets.items():
                res = run(m, rows, mode, mg); key = f"{sn}/{name}/{mode}"
                out["resultat"][key] = {"alle": summ(res), "rader": res}
                if sn == "gammelt_39": out["resultat"][key]["krever_scope"] = summ([r for r in res if r["ks"]])
                print(key, out["resultat"][key]["alle"], flush=True)
    json.dump(out, open(S + "/t2b/t2b_resultat.json", "w"), ensure_ascii=False, indent=1, default=list)
