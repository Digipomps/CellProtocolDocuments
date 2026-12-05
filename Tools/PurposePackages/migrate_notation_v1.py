#!/usr/bin/env python3
"""migrate_notation_v1.py — flytter formålsregisteret over til én skrivemåte (Book/haven_purpose_notation_v1.json).

PDD: Deliverables/PDD_formaal-skrivemaate_2026-12-04 (WP3 og WP4). Idempotent: kjøres på nytt rett før PR,
slik at endringer andre har gjort i Book 23 i mellomtiden blir tatt med. Uten --write er det en tørrkjøring.

Hva den gjør, i rekkefølge:
 1. Book 23: `purpose://candidate.` fjernes fra alle refs (gammel ref i formerRefs), scope settes,
    arbeidsbenk-assistenten flyttes til benk.workbench-assistant (Kjetils G1, §6 spm. 3).
 2. Pakkeformålene og runtime-nodene fra CellScaffold PurposeDecomposition.swift blir noder (ett register).
 3. Formålsforslagene fra scope-gjennomgangen 04.12 med uttrykk (erklæringer) blir kandidater;
    duplikater (samme_som) blir retired + replacedBy; felles behov får scope commons.
 4. Formålene i §1 i hver PDD blir kandidater, med scope fra Kjetils godkjente PDD-scope.
 5. Avvik rettes etter faste regler. Hver rettelse står i rapporten.
 6. Hele registeret valideres med purpose_notation.py; skriptet nekter å skrive når det finnes feil.

Bruk:
  python3 Tools/PurposePackages/migrate_notation_v1.py --inputs DIR [--runtime SWIFT] [--write] [--report MD]
  DIR må ha forslag_alle.json, erklaeringer.json, domener.json og pdd-review.json.
"""
import argparse
import collections
import copy
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from purpose_notation import Notation, NotationError, load_notation  # noqa: E402

KB = ROOT / "Book" / "haven_purpose_knowledge_base_v0.json"
PKG = ROOT / "Book" / "haven_purpose_packages_v0.json"
OLD = "purpose://candidate."
REF = re.compile(r"purpose://[A-Za-z0-9.\-_/]+[A-Za-z0-9]")
WB_OLD_ROOT = "purpose://workbench-assistant.root"
WB_NEW = "purpose://benk.workbench-assistant"
# Enkeltvedtak der en regel ikke rekker. Hver står i RETTELSER.md med begrunnelse.
SCOPE_NAME_FOR = {
    "purpose://testflyt-verktoycelle.haven-lenke-begge-veier": ("gui", "lenken mellom verktøycelle og entitet vises i flatene (tjeneste: flater og skjelett)"),
}
PERSONAL_PREFIXES = ("purpose://game-workshop", "purpose://game.", "purpose://tool-library")


def strip(ref):
    return "purpose://" + ref[len(OLD):] if isinstance(ref, str) and ref.startswith(OLD) else ref


def strip_deep(value):
    if isinstance(value, str):
        return strip(value)
    if isinstance(value, list):
        return [strip_deep(v) for v in value]
    if isinstance(value, dict):
        return {k: strip_deep(v) for k, v in value.items()}
    return value


class Log:
    def __init__(self):
        self.rows = []

    def __call__(self, ref, what, before, after, rule):
        self.rows.append((ref, what, before, after, rule))


def goal(ref, outcome, verifier):
    return {"goalRef": "goal." + ref[len("purpose://"):], "outcome": outcome, "successSignals": [], "verifier": verifier}


def first_clause(text, limit=80):
    text = re.sub(r"\s+", " ", (text or "").replace("`", "")).strip()
    clause = re.split(r"(?<=[.;:])\s|\s[—–-]\s", text)[0].rstrip(".;:")
    return clause if len(clause) <= limit else clause[:limit].rsplit(" ", 1)[0] + " …"


def migrate_book(kb, log):
    nodes = {}
    for raw in kb["nodes"]:
        n = strip_deep(copy.deepcopy(raw))
        old = raw["purposeRef"]
        if old != n["purposeRef"]:
            n["formerRefs"] = sorted(set(n.get("formerRefs", []) + [old]))
            log(n["purposeRef"], "ref", old, n["purposeRef"], "candidate er status, ikke navn")
        if "hints" in n and "matchingHints" not in n:
            n["matchingHints"] = n.pop("hints")
        if n.get("scope") and not n.get("scopeName") and n["purposeRef"] in SCOPE_NAME_FOR:
            name, why = SCOPE_NAME_FOR[n["purposeRef"]]
            n["scopeName"] = name
            log(n["purposeRef"], "scopeName", "", name, why)
        if "scope" not in n:
            if n["purposeRef"].startswith(PERSONAL_PREFIXES) or n["purposeRef"].startswith("purpose://workbench-assistant"):
                n["scope"], n["scopeName"] = "personal", "family-learning"
            else:
                n["scope"] = "commons"
        nodes[n["purposeRef"]] = n
    for key in ("rootPurposeRef", "facets", "matchingIndexPlan", "compatibility"):
        if key in kb:
            kb[key] = strip_deep(kb[key])
    return nodes


def add_packages(nodes, log):
    for p in json.loads(PKG.read_text(encoding="utf-8"))["packages"]:
        for q in p.get("purposes", []):
            ref = strip(q["purposeRef"])
            if ref in nodes:
                continue
            nodes[ref] = {"purposeRef": ref, "parentRef": strip(q.get("parentRef")) or "purpose://quality", "status": "draft",
                          "scope": "scaffold", "scopeName": "digipomps-workbench", "title": q.get("title") or q["goal"]["outcome"][:80],
                          "summary": q["goal"]["outcome"], "goal": q["goal"],
                          "provenance": {"source": "Book/haven_purpose_packages_v0.json", "package": p.get("packageRef")}}
            log(ref, "ny node", "", "draft, scaffold/digipomps-workbench", "pakkeformål inn i registeret (G1 §6 spm. 2)")


def add_runtime(nodes, swift_path, log):
    if not swift_path:
        return
    src = Path(swift_path).read_text(encoding="utf-8")
    call = re.compile(r'node\("(purpose://[^"]+)", ("purpose://[^"]+"|rootRef), "([^"]*)", "([^"]*)", "([^"]*)"(.*?)\)\s*,?\s*$', re.M)
    for ref, parent, title, summary, goal_ref, rest in call.findall(src):
        parent = "purpose://root" if parent == "rootRef" else parent.strip('"')
        aliases = re.findall(r'"(purpose://[^"]+)"', rest.split("aliases:", 1)[1]) if "aliases:" in rest else []
        if ref in nodes:
            n = nodes[ref]
            extra = [a for a in aliases if a not in n.get("formerRefs", []) and a not in nodes]
            if extra:
                n["formerRefs"] = sorted(set(n.get("formerRefs", []) + extra))
                log(ref, "formerRefs", "", ", ".join(extra), "runtime-alias er en gammel ref")
            continue
        nodes[ref] = {"purposeRef": ref, "parentRef": parent, "status": "active", "scope": "commons", "title": title, "summary": summary,
                      "goal": {"goalRef": goal_ref, "outcome": summary, "successSignals": [], "verifier": "CellScaffold PurposeDecomposition.swift"},
                      "matchingHints": {"aliases": [title], "tokens": []},
                      "provenance": {"source": "CellScaffold Sources/App/Support/PurposeDecomposition.swift"}}
        if aliases:
            nodes[ref]["formerRefs"] = aliases
        log(ref, "ny node", "", "active, commons; alias = tittel", "runtime-node inn i registeret (G1 §6 spm. 2)")


def add_proposals(nodes, inputs, legacy, log):
    props = json.loads((inputs / "forslag_alle.json").read_text(encoding="utf-8"))
    decl = {d["ref"]: d for d in json.loads((inputs / "erklaeringer.json").read_text(encoding="utf-8"))}
    same_as = {}
    for p in props:
        ref, d = strip(p["ref"]), decl.get(p["ref"], {})
        hints = {"aliases": d.get("uttrykk", []), "tokens": [],
                 "frames": {"actions": d.get("handlinger", []), "objects": d.get("objekter", [])},
                 "questionWords": d.get("sporsmaalsord", []), "normalForm": d.get("normalform", "")}
        if ref in nodes:
            mh = nodes[ref].setdefault("matchingHints", {"aliases": [], "tokens": []})
            mh["aliases"] = list(dict.fromkeys(mh.get("aliases", []) + hints["aliases"]))
            for k in ("frames", "questionWords", "normalForm"):
                if hints[k] and not mh.get(k):
                    mh[k] = hints[k]
            log(ref, "uttrykk", "", f"{len(hints['aliases'])} uttrykk lagt til", "forslaget gjelder en node som finnes")
            continue
        sc = legacy.get(p.get("scope") or "", {"scope": "commons"})
        n = {"purposeRef": ref, "parentRef": strip(p.get("parentRef") or "") or None, "status": "candidate", **sc,
             "title": p["tittel"], "summary": d.get("beskrivelse_no") or p["utfall"],
             "goal": goal(ref, p["utfall"], "Kjetils godkjenning i PurposeReview; måling i T2"), "matchingHints": hints,
             "provenance": {"source": "scope-gjennomgang 2026-12-04", "track": p.get("spor"), "unit": p.get("enhet"), "scopeCode": p.get("scope")}}
        if ref != p["ref"]:
            n["formerRefs"] = [p["ref"]]
        if d.get("samme_som"):
            t = d["samme_som"][0] if isinstance(d["samme_som"], list) else d["samme_som"]
            same_as[ref] = strip(t)
        nodes[ref] = n
    for ref, target in same_as.items():
        if target in nodes:
            nodes[ref]["status"], nodes[ref]["replacedBy"] = "retired", target
            nodes[target]["formerRefs"] = sorted(set(nodes[target].get("formerRefs", []) + [ref]))
            log(ref, "sammenslått", "candidate", f"retired → {target}", "duplikat (samme_som)")
        else:
            log(ref, "samme_som uløst", target, "står som candidate", "målet finnes ikke i noe register")
    for f in json.loads((inputs / "domener.json").read_text(encoding="utf-8"))["kryssdomene"]["felles_behov"]:
        ref = strip(f["ref"])
        n = nodes.get(ref)
        if n and n.get("status") != "retired" and n.get("scope") != "commons":
            log(ref, "scope", f"{n.get('scope')}/{n.get('scopeName', '')}", "commons", f"felles behov «{f.get('behov')}» er én node med domeneblader")
            n["scope"] = "commons"
            n.pop("scopeName", None)
    # arbeidsbenk-assistenten ut av spillverkstedet (G1 §6 spm. 3)
    if WB_NEW in nodes and WB_OLD_ROOT in nodes:
        old_root = nodes[WB_OLD_ROOT]
        old_root["status"], old_root["replacedBy"] = "retired", WB_NEW
        nodes[WB_NEW]["formerRefs"] = sorted(set(nodes[WB_NEW].get("formerRefs", []) + [WB_OLD_ROOT]))
        log(WB_OLD_ROOT, "sammenslått", "candidate", f"retired → {WB_NEW}", "arbeidsbenk-assistenten er et generelt mønster (G1 §6 spm. 3)")
        for n in nodes.values():
            if n.get("parentRef") == WB_OLD_ROOT and n["purposeRef"] != WB_NEW:
                log(n["purposeRef"], "forelder", WB_OLD_ROOT, WB_NEW, "flyttet med arbeidsbenk-assistenten")
                n["parentRef"] = WB_NEW
                n["scope"], n["scopeName"] = nodes[WB_NEW]["scope"], nodes[WB_NEW].get("scopeName")


def parse_pdds(review, legacy):
    """Returnerer {pdd: [rows]} der første rad er PDD-ens rot i §1."""
    out = {}
    for f in sorted(glob.glob(str(ROOT / "Deliverables/PDD_*/FORMAALSSPEC.md"))):
        pdd = Path(f).parent.name
        if pdd.startswith("PDD_formaal-skrivemaate_"):
            continue
        s = Path(f).read_text(encoding="utf-8")
        try:
            sec = s[s.index("## 1."):s.index("## 2.")]
        except ValueError:
            continue
        lines = [ln for ln in sec.splitlines() if ln.startswith("|")]
        hdr = next((ln for ln in lines if "purposeRef" in ln), None)
        if not hdr:
            continue
        cols = [c.strip().lower() for c in hdr.strip().strip("|").split("|")]

        def ci(*keys):
            return next((i for i, c in enumerate(cols) if any(c.startswith(k) for k in keys)), None)
        idx = {"ref": ci("purposeref", "blad"), "title": ci("tittel"), "parent": ci("forelder"), "goal": ci("goal", "mål", "observerbart", "outcome"), "verifier": ci("verifier")}
        rows = []
        for ln in lines[lines.index(hdr) + 2:]:
            c = [x.strip() for x in ln.strip().strip("|").split("|")]
            cell = lambda k: c[idx[k]].replace("`", "").strip() if idx[k] is not None and idx[k] < len(c) else ""
            m = REF.search(cell("ref"))
            if not m:
                continue
            p = REF.search(cell("parent"))
            bare = cell("parent").lstrip("….").strip()
            short = re.match(r"[a-z0-9\-]+(?:\.[a-z0-9\-]+)*", bare)
            parent = strip(p.group(0)) if p else None
            rows.append({"old": m.group(0), "ref": strip(m.group(0)), "parent": parent, "short": short.group(0) if (short and not p) else None,
                         "title": cell("title"), "outcome": cell("goal"), "verifier": cell("verifier")})
        if rows:
            out[pdd] = rows
    return out


def add_pdds(nodes, review_items, legacy, log):
    review = {i["dir"].split("/")[-1]: i for i in review_items}
    pdds = parse_pdds(review, legacy)
    added = 0
    for pdd, rows in pdds.items():
        rv = review.get(pdd) or {}
        sc = legacy.get(rv.get("prop_scope") or "")
        root = rows[0]["ref"]
        refs_here = {r["ref"] for r in rows}
        for r in rows:
            if r["parent"] or not r["short"]:
                continue
            ns = r["ref"].rsplit(".", 1)[0]
            short = r["short"][len("candidate."):] if r["short"].startswith("candidate.") else r["short"]
            r["short"] = short
            for cand in (f"{ns}.{r['short']}", f"{root.rsplit('.', 1)[0]}.{r['short']}", "purpose://" + r["short"]):
                if cand in refs_here or cand in nodes:
                    r["parent"] = cand
                    break
        for i, r in enumerate(rows):
            ref = r["ref"]
            if ref in nodes:
                continue
            n = {"purposeRef": ref, "parentRef": r["parent"], "status": "candidate", "title": r["title"], "summary": r["outcome"],
                 "goal": goal(ref, r["outcome"], r["verifier"] or "PDD-ens tester"),
                 "provenance": {"source": f"Deliverables/{pdd}/FORMAALSSPEC.md §1"}}
            if r["old"] != ref:
                n["formerRefs"] = [r["old"]]
            if sc:
                n.update(sc)
            else:
                n["scope"] = "commons"
                log(ref, "scope", "", "commons", "PDD uten godkjent scope")
            if i == 0 and rv.get("prop_parent") and strip(rv["prop_parent"]) != n["parentRef"]:
                log(ref, "forelder", n["parentRef"] or "", strip(rv["prop_parent"]), "PDD-rotens forelder godkjent av Kjetil 03.–04.12")
                n["parentRef"] = strip(rv["prop_parent"])
            if not n["parentRef"] and ref != root:
                n["parentRef"] = root
                log(ref, "forelder", "", root, "blad uten forelder i §1 henger under PDD-ens rot")
            if not n["title"]:
                n["title"] = first_clause(rv.get("title", "").split(":", 1)[-1]) if i == 0 and rv.get("title") else first_clause(r["outcome"])
                log(ref, "tittel", "", n["title"], "tom i §1; fra PDD-tittel (rot) eller første ledd av utfallet")
            if not n["summary"]:
                n["summary"] = n["title"]
                n["goal"]["outcome"] = n["goal"]["outcome"] or n["title"]
                log(ref, "sammendrag", "", n["title"], "tomt i §1; tittelen brukes")
            nodes[ref] = n
            added += 1
    return added


def repair(nodes, notation_rule, log):
    """Faste regler for det som gjenstår. Gjentas til ingenting endres."""
    order = notation_rule["scope"]["values"]
    for _ in range(10):
        changed = False
        reg = Notation(nodes=list(nodes.values()))
        for n in nodes.values():
            p = n.get("parentRef")
            if p and p not in nodes:
                try:
                    fixed = reg.normalize(p)
                except NotationError:
                    fixed = None
                if fixed and fixed in nodes:
                    log(n["purposeRef"], "forelder", p, fixed, "forelderen normalisert (formerRefs/replacedBy)")
                else:
                    src = n.get("provenance", {}).get("source", "")
                    pdd_root = next((m["purposeRef"] for m in nodes.values() if m.get("provenance", {}).get("source") == src and m is not n
                                     and m["purposeRef"].endswith(".root")), None)
                    fixed = pdd_root or "purpose://root"
                    log(n["purposeRef"], "forelder", p, fixed, "forelderen finnes ikke; PDD-ens rot, ellers purpose://root")
                n["parentRef"] = fixed
                changed = True
            parent = nodes.get(n.get("parentRef") or "")
            if parent and n.get("scope") in order and parent.get("scope") in order and order.index(n["scope"]) < order.index(parent["scope"]):
                before = f"{n['scope']}/{n.get('scopeName', '')}"
                n["scope"] = parent["scope"]
                if parent.get("scopeName"):
                    n["scopeName"] = parent["scopeName"]
                else:
                    n.pop("scopeName", None)
                log(n["purposeRef"], "scope", before, f"{n['scope']}/{n.get('scopeName', '')}", "ikke bredere enn forelderen; arver forelderens scope")
                changed = True
        if not changed:
            return


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--inputs", required=True, type=Path)
    ap.add_argument("--runtime", type=Path)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--report", type=Path)
    a = ap.parse_args(argv)
    rule = load_notation()
    legacy = {k: v for k, v in rule["scope"]["legacyCodes"].items() if not k.startswith("_")}
    kb = json.loads(KB.read_text(encoding="utf-8"))
    before = len(kb["nodes"])
    log = Log()
    nodes = migrate_book(kb, log)
    add_packages(nodes, log)
    add_runtime(nodes, a.runtime, log)
    add_proposals(nodes, a.inputs, legacy, log)
    pdd_added = add_pdds(nodes, json.loads((a.inputs / "pdd-review.json").read_text(encoding="utf-8"))["items"], legacy, log)
    repair(nodes, rule, log)
    reg = Notation(nodes=list(nodes.values()))
    errors = reg.validate_registry()
    status = collections.Counter(n["status"] for n in nodes.values())
    print(f"noder: {before} -> {len(nodes)} (PDD: {pdd_added}); status {dict(status)}; rettelser {len(log.rows)}; feil {len(errors)}")
    for e in errors[:40]:
        print("  FEIL", e)
    if a.report:
        kinds = collections.Counter(r[1] for r in log.rows)
        md = ["# Migrering til én skrivemåte — rettelser", "",
              f"Kjørt av `Tools/PurposePackages/migrate_notation_v1.py`. Noder: {before} → {len(nodes)}. Status: {dict(status)}. Feil etter migrering: {len(errors)}.", "",
              "| Type | Antall |", "|---|---|"] + [f"| {k} | {v} |" for k, v in kinds.most_common()] + ["",
              "| ref | hva | før | etter | regel |", "|---|---|---|---|---|"]
        md += [f"| {r} | {w} | {b} | {t} | {why} |" for r, w, b, t, why in log.rows]
        a.report.write_text("\n".join(md) + "\n", encoding="utf-8")
    if errors:
        print("Skriver ikke: registeret har feil.")
        return 1
    if a.write:
        kb["nodes"] = sorted(nodes.values(), key=lambda n: (n["purposeRef"] != "purpose://root", n["purposeRef"]))
        kb["notationRef"] = "Book/haven_purpose_notation_v1.json"
        KB.write_text(json.dumps(kb, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"skrevet {KB.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
