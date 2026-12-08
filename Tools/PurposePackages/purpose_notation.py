#!/usr/bin/env python3
"""purpose_notation.py — referanseimplementasjon av én skrivemåte for formål.

Regelen står i Book/haven_purpose_notation_v1.json. Denne fila leser regelen derfra og
hardkoder den ikke. Samsvarsfixtures for andre språk (Swift, Kotlin):
Book/haven_purpose_notation_v1.fixtures.json.

Bruk:
  purpose_notation.py normalize REF [REF ...]      skriv kanonisk ref eller feil
  purpose_notation.py check-registry [PATH]        valider registeret mot skrivemåten
  purpose_notation.py fixtures                     kjør samsvarsfixtures

Ren stdlib.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NOTATION_PATH = ROOT / "Book" / "haven_purpose_notation_v1.json"
FIXTURES_PATH = ROOT / "Book" / "haven_purpose_notation_v1.fixtures.json"


class NotationError(ValueError):
    def __init__(self, code, ref, hint=None):
        self.code, self.ref, self.hint = code, ref, hint
        super().__init__(f"{code}: {ref!r}" + (f" (forslag: {hint})" if hint else ""))


def load_notation(path=NOTATION_PATH):
    return json.loads(Path(path).read_text(encoding="utf-8"))


class Notation:
    def __init__(self, notation=None, nodes=None, commons_map=None):
        self.n = notation or load_notation()
        self.pattern = re.compile(self.n["ref"]["pattern"])
        if self.n["ref"].get("maxLengthUnit", "unicodeScalars") != "unicodeScalars":
            raise ValueError(f"ukjent maxLengthUnit {self.n['ref']['maxLengthUnit']!r}")
        self.reserved = set(self.n["ref"]["reservedFirstSegments"])
        self.scopes = list(self.n["scope"]["values"])
        self.scope_names = self.n["scope"]["names"]
        self.statuses = set(self.n["status"]["values"])
        self.legacy_scope = {k: v for k, v in self.n["scope"]["legacyCodes"].items() if not k.startswith("_")}
        self.nodes = {}
        self.alias = {}
        self.commons = dict(commons_map or {})
        for node in nodes or []:
            self.add_node(node)

    # --- register ---------------------------------------------------------
    def add_node(self, node):
        ref = node["purposeRef"]
        self.nodes[ref] = node
        for old in node.get("formerRefs", []) or []:
            self.alias[old] = ref

    # --- ref-form -----------------------------------------------------------
    def check_syntax(self, ref):
        """Returnerer None når ref-en har kanonisk form, ellers NotationError."""
        if not isinstance(ref, str) or not ref.startswith("purpose://"):
            return NotationError("not-a-purpose-ref", ref)
        # len() på str teller kodepunkter, det samme som Unicode-skalarer (ref.maxLengthUnit).
        if len(ref) > self.n["ref"]["maxLength"]:
            return NotationError("too-long", ref)
        if not self.pattern.fullmatch(ref):  # fullmatch: `$` alene godtar et avsluttende linjeskift
            hint = "purpose://" + re.sub(r"[^a-z0-9.\-]+", "-", ref[10:].lower()).strip("-.")
            return NotationError("bad-syntax", ref, hint)
        first = ref[10:].split(".")[0]
        if first in self.reserved and ref not in self.n["ref"]["specialRefs"]:
            return NotationError("reserved-first-segment", ref)
        return None

    def normalize(self, raw):
        """Én kanonisk ref eller NotationError. Gjetter aldri."""
        if not isinstance(raw, str):
            raise NotationError("not-a-string", raw)
        ref = raw.strip().rstrip(".,;:)")
        if not ref:
            raise NotationError("empty", raw)
        if ref.startswith("purpose.") and "://" not in ref:
            if ref not in self.commons:
                raise NotationError("unmapped-commons-term", ref)
            ref = self.commons[ref]
        elif ref.startswith("candidate."):
            ref = "purpose://" + ref[len("candidate."):]
        elif ref.startswith("purpose://candidate."):
            ref = "purpose://" + ref[len("purpose://candidate."):]
        err = self.check_syntax(ref)
        if err:
            raise err
        seen = set()
        while True:
            if ref in self.alias and ref not in self.nodes:
                ref = self.alias[ref]
            node = self.nodes.get(ref)
            if node is None:
                if self.nodes:
                    raise NotationError("unknown", ref)
                return ref
            if node.get("status") == "retired":
                if ref in seen or not node.get("replacedBy"):
                    raise NotationError("retired-without-successor", ref)
                seen.add(ref)
                ref = node["replacedBy"]
                continue
            return ref

    # --- node --------------------------------------------------------------
    def scope_rank(self, scope):
        return self.scopes.index(scope) if scope in self.scopes else None

    def validate_node(self, node):
        errs = []
        ref = node.get("purposeRef")
        e = self.check_syntax(ref)
        if e:
            errs.append(str(e))
        root = self.n["registry"]["rootRef"]
        parent = node.get("parentRef")
        if ref != root:
            if not parent:
                errs.append(f"{ref}: mangler parentRef")
            elif self.nodes and parent not in self.nodes:
                errs.append(f"{ref}: parentRef {parent} finnes ikke")
        status = node.get("status")
        if status not in self.statuses:
            errs.append(f"{ref}: ugyldig status {status!r}")
        if status == "retired" and not node.get("replacedBy"):
            errs.append(f"{ref}: retired uten replacedBy")
        scope = node.get("scope")
        if scope not in self.scopes:
            errs.append(f"{ref}: ugyldig eller manglende scope {scope!r}")
        else:
            names = self.scope_names.get(scope)
            sname = node.get("scopeName")
            if names is not None and sname not in names:
                errs.append(f"{ref}: scopeName {sname!r} er ikke gyldig for scope {scope}")
            if names is None and sname is not None:
                errs.append(f"{ref}: scope {scope} skal ikke ha scopeName")
            p = self.nodes.get(parent) if parent else None
            if p is not None and p.get("scope") in self.scopes:
                if self.scope_rank(scope) < self.scope_rank(p["scope"]):
                    errs.append(f"{ref}: scope {scope} er bredere enn forelderens {p['scope']}")
        for k in ("title", "summary", "goal"):
            if not node.get(k):
                errs.append(f"{ref}: mangler {k}")
        if status == "active" and not (node.get("matchingHints") or {}).get("aliases"):
            errs.append(f"{ref}: active uten matchingHints.aliases")
        return errs

    def validate_registry(self):
        errs = []
        for node in self.nodes.values():
            errs += self.validate_node(node)
        # sykler i parentRef
        for ref in self.nodes:
            seen, cur = set(), ref
            while cur:
                if cur in seen:
                    errs.append(f"{ref}: sykel i parentRef")
                    break
                seen.add(cur)
                cur = (self.nodes.get(cur) or {}).get("parentRef")
        return errs


def commons_map_from(taxonomy_dirs):
    """term_id -> mappings.purposeRef fra commons-pakker (CellProtocol/commons/taxonomies/*/package.json)."""
    out = {}
    for d in taxonomy_dirs:
        for pkg in Path(d).glob("*/package.json"):
            for t in json.loads(pkg.read_text(encoding="utf-8")).get("terms", []):
                pr = (t.get("mappings") or {}).get("purposeRef")
                if t.get("kind") == "purpose" and pr:
                    out[t["term_id"]] = pr
    return out


def load_registry(path=None):
    path = Path(path) if path else ROOT / load_notation()["registry"]["canonical"]
    return json.loads(path.read_text(encoding="utf-8"))["nodes"]


def run_fixtures(path=FIXTURES_PATH):
    fx = json.loads(Path(path).read_text(encoding="utf-8"))
    n = Notation(nodes=fx["registry"], commons_map=fx["commons"])
    fails = 0
    for case in fx["normalize"]:
        try:
            got = {"ref": n.normalize(case["input"])}
        except NotationError as e:
            got = {"error": e.code}
        exp = {k: case[k] for k in ("ref", "error") if k in case}
        ok = got == exp
        fails += not ok
        print(("ok  " if ok else "FEIL"), json.dumps(case["input"], ensure_ascii=False), "->", got, "" if ok else f"(ventet {exp})")
    for case in fx.get("syntax", []):
        err = n.check_syntax(case["input"])
        got = {"ok": True} if err is None else {"error": err.code}
        exp = {"ok": True} if case.get("ok") else {"error": case["error"]}
        ok = got == exp
        fails += not ok
        print(("ok  " if ok else "FEIL"), "syntax", json.dumps(case["input"], ensure_ascii=False), "->", got, "" if ok else f"(ventet {exp})")
    for case in fx["validateNode"]:
        errs = n.validate_node(case["node"])
        ok = bool(errs) == (not case["valid"])
        fails += not ok
        print(("ok  " if ok else "FEIL"), case["name"], errs)
    print(f"{fails} feil")
    return fails


def main(argv):
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = argv[0]
    if cmd == "fixtures":
        return 1 if run_fixtures() else 0
    if cmd == "normalize":
        n = Notation(nodes=load_registry())
        rc = 0
        for r in argv[1:]:
            try:
                print(n.normalize(r))
            except NotationError as e:
                print(e)
                rc = 1
        return rc
    if cmd == "check-registry":
        n = Notation(nodes=load_registry(argv[1] if len(argv) > 1 else None))
        errs = n.validate_registry()
        for e in errs:
            print(e)
        print(f"{len(n.nodes)} noder, {len(errs)} feil")
        return 1 if errs else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
