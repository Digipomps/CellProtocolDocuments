#!/usr/bin/env python3
"""WP6 #katalog: sammenlign Co-Pilot-katalogkontraktenes purposeRefs før og etter WP3.

Leser WP6KATALOG-linjene fra to testlogger (WP6CatalogContractDumpTests) og skriver markdown.
Bruk: katalog_sammenlign.py <før.log> <etter.log> <før-commit> <etter-commit>
"""
import json
import re
import sys

LINE = re.compile(r"WP6KATALOG (\{.*\})\s*$")
COUNT = re.compile(r"WP6KATALOG-ANTALL (\d+)")
CPD = "/Users/kjetil/Build/Digipomps/HAVEN/_worktrees/cpd-purposeref-wp6"
sys.path.insert(0, CPD + "/Tools/PurposePackages")
import purpose_notation as pn  # noqa: E402
_N = pn.Notation(nodes=pn.load_registry())


class _Ref:
    @staticmethod
    def match(r):
        return _N.check_syntax(r) is None and _N.pattern.fullmatch(r) is not None


REF = _Ref


REPARERT = 0


def les(path):
    rows, antall = {}, None
    if path == "-":
        return rows, None
    with open(path, encoding="utf-8", errors="replace") as f:
        lines = f.read().splitlines()
    # Testens stdout kan bli flettet inn i XCTest-linjer: «WP6KATALOG {"displayName":"Kon» + «Test Case …»,
    # og resten («feransedemo …"]}») kommer på en egen linje senere. Sett slike par sammen igjen, og tell dem.
    broken = [i for i, l in enumerate(lines) if l.startswith("WP6KATALOG {") and not LINE.search(l)]
    orphans = [i for i, l in enumerate(lines) if '"unregisteredPurposeRefs":' in l and not l.startswith("WP6KATALOG")]
    for b, o in zip(broken, orphans):
        head = lines[b].split("Test Case")[0].split("Test Suite")[0]
        lines[b] = head + lines[o]
        lines[o] = ""
    global REPARERT
    REPARERT = REPARERT + min(len(broken), len(orphans))
    for line in lines:
        if True:
            m = LINE.search(line)
            if m:
                d = json.loads(m.group(1))
                # Samme visningsnavn kan forekomme flere ganger; nummerer duplikatene så ingen forsvinner.
                key, n = d["displayName"], 2
                while key in rows:
                    key, n = f'{d["displayName"]} #{n}', n + 1
                rows[key] = d
            c = COUNT.search(line)
            if c:
                antall = int(c.group(1))
    return rows, antall


def stats(rows):
    total = len(rows)
    refs = [r for d in rows.values() for r in d.get("purposeRefs", [])]
    gyldige = [r for r in refs if REF.match(r)]
    ugyldige = [r for r in refs if not REF.match(r)]
    uten = sum(1 for d in rows.values() if not d.get("purposeRefs"))
    bare_gyldige = sum(1 for d in rows.values() if d.get("purposeRefs") and all(REF.match(r) for r in d["purposeRefs"]))
    uregistrert = sum(len(d.get("unregisteredPurposeRefs", [])) for d in rows.values())
    return dict(kontrakter=total, refs=len(refs), gyldige=len(gyldige), ugyldige=len(ugyldige),
                uten_refs=uten, bare_gyldige=bare_gyldige, uregistrerte=uregistrert)


def main():
    foer_log, etter_log, foer_c, etter_c = sys.argv[1:5]
    foer, fa = les(foer_log)
    etter, ea = les(etter_log)
    sf, se = stats(foer), stats(etter)
    print(f"# WP6 #katalog: Co-Pilot-katalogkontrakter før ({foer_c}) og etter ({etter_c})\n")
    print(f"Kilder: `{foer_log}` og `{etter_log}` (linjer `WP6KATALOG`, testen WP6CatalogContractDumpTests).")
    print(f"WP6KATALOG-ANTALL: før {fa}, etter {ea}. Lest: før {len(foer)}, etter {len(etter)}. "
          f"Linjer satt sammen igjen etter flettet utskrift: {REPARERT}.\n")
    print("Gyldig ref = `Notation.check_syntax` + fullmatch, samme sjekk som T7-skanneren (`purposeref_scan.py`), CPD main dc6940a0.\n")
    print("| Mål | Før | Etter |\n|---|---|---|")
    for k in sf:
        print(f"| {k} | {sf[k]} | {se[k]} |")
    print("\n## Eksempler (første 12 i alfabetisk rekkefølge, begge sider)\n")
    print("| Konfigurasjon | purposeRefs før | purposeRefs etter |\n|---|---|---|")
    for name in sorted(set(foer) | set(etter))[:12]:
        a = ", ".join(foer.get(name, {}).get("purposeRefs", [])) or "–"
        b = ", ".join(etter.get(name, {}).get("purposeRefs", [])) or "–"
        print(f"| {name} | {a} | {b} |")
    bare_foer = sorted(set(foer) - set(etter))
    bare_etter = sorted(set(etter) - set(foer))
    print(f"\nBare før: {len(bare_foer)} {bare_foer[:10]}. Bare etter: {len(bare_etter)} {bare_etter[:10]}.")
    ugyldige_etter = sorted({(n, r) for n, d in etter.items() for r in d.get("purposeRefs", []) if not REF.match(r)})
    print(f"\n## Ugyldige refs etter: {len(ugyldige_etter)}\n")
    for n, r in ugyldige_etter[:40]:
        print(f"- {n}: `{r}`")
    uregistrerte_etter = sorted({(n, r) for n, d in etter.items() for r in d.get("unregisteredPurposeRefs", [])})
    print(f"\n## Uregistrerte refs etter (gyldig form, ikke i Book 23-registeret): {len(uregistrerte_etter)}\n")
    for n, r in uregistrerte_etter[:40]:
        print(f"- {n}: `{r}`")


if __name__ == "__main__":
    main()
