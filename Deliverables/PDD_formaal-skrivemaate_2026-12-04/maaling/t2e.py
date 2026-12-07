# WP5: T2 på Book-registeret (main), terskel satt på utviklingssett (kryss: U1->U2, U2->U1).
import json, sys
import t2d as D
B = D.B
kb = json.load(open(D.S + "/kb.json")); print("KB-noder", len(D.REG), {s: sum(n.get("status")==s for n in D.REG) for s in ("active","draft","candidate","retired")})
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
for mode in ("none", "rank", "filter"):
    m = D.build(mode)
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
    out[mode] = o; print(mode, json.dumps(o, ensure_ascii=False, indent=1), flush=True)
json.dump(out, open(D.S + "/t2e_resultat.json", "w"), ensure_ascii=False, indent=1)
