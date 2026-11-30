#!/usr/bin/env python3
"""test.utvidelse.vocabulary (purpose://candidate.entitetsutvidelse.one-vocabulary)

Lists every scope a surface or client can ask for or offer when a link is
made, and compares with the list CellBase enforces (IdentityLinkScope.enforced).
Expected: none outside. Reads files only.

usage: vocabulary.py --cellprotocol DIR [--binding DIR] [--cellscaffold DIR] [--havenagentd DIR] [--python DIR] [--go DIR]
"""
import argparse, pathlib, re, sys

def read(path):
    return path.read_text(encoding="utf-8", errors="replace") if path.is_file() else None

def enforced(cellprotocol):
    text = read(cellprotocol / "Sources/CellBase/Identity/IdentityLinkRegistry.swift") or ""
    constants = dict(re.findall(r'public static let (\w+) = "([^"]+)"', text))
    listed = re.search(r"public static let enforced = \[([^\]]*)\]", text)
    if not listed:
        sys.exit("IdentityLinkScope.enforced not found in CellBase")
    names = [name.strip() for name in listed.group(1).split(",") if name.strip()]
    return [constants[name] for name in names], constants

def literals(expression, constants):
    found = re.findall(r'"([^"]+)"', expression)
    found += [constants[name] for name in re.findall(r"IdentityLinkScope\.(\w+)", expression) if name in constants]
    return found

def offered(root, relative, pattern, constants, flags=re.S):
    text = read(root / relative)
    if text is None:
        return None
    scopes = []
    for match in re.finditer(pattern, text, flags):
        scopes += literals(match.group(1), constants)
    return sorted(set(scopes))

SOURCES = [
    # (repo, file, what it is, pattern whose group 1 holds the scopes)
    ("cellprotocol", "Sources/CellBase/Flow/IdentityLinkClient.swift", "CellBase client default", r"static let defaultScopes = \[([^\]]*)\]"),
    ("binding", "Cells/EntityScaffoldExtensionCell.swift", "Binding «Utvid entiteten»", r"static let defaultScopes: \[ScopeOption\] = \[(.*?)\n    \]"),
    ("cellscaffold", "Sources/InteropPeer/Binding/EntityScaffoldExtensionCell.swift", "CellScaffold interop copy of the Binding cell", r"static let defaultScopes: \[ScopeOption\] = \[(.*?)\n    \]"),
    ("cellscaffold", "Sources/App/Controllers/VaporIdentityLink.swift", "web /link approval", r"approvedScopes: (\[[^\]]*\])"),
    ("cellscaffold", "Sources/ScaffoldKit/FlowPlacementHomeVenue.swift", "FlowPlacement home", r"(?:requested|approved)Scopes: (\[[^\]]*\])"),
    ("cellscaffold", "Sources/App/Cells/Admin/ScaffoldSetupCell.swift", "scaffold setup", r"requestedScopes: (\[[^\]]*\])"),
    ("havenagentd", "Sources/HavenAgentCellRuntime/IdentityLinkClient.swift", "HavenAgentD client default", r"static let defaultScopes = \[([^\]]*)\]"),
]

def main():
    parser = argparse.ArgumentParser()
    for name in ("cellprotocol", "binding", "cellscaffold", "havenagentd"):
        parser.add_argument("--" + name, type=pathlib.Path, required=(name == "cellprotocol"))
    args = parser.parse_args()
    allowed, constants = enforced(args.cellprotocol)
    print("CellBase enforces:", ", ".join(allowed))
    outside = 0
    for repo, relative, what, pattern in SOURCES:
        root = getattr(args, repo)
        if root is None:
            print(f"NOT READ  {what} ({repo} not given)")
            continue
        if repo == "binding":
            # ScopeOption rows: only the id is a scope.
            text = read(root / relative)
            scopes = None if text is None else sorted(set(re.findall(r'ScopeOption\(\s*id: "([^"]+)"', text)))
        elif "ScopeOption" in pattern:
            text = read(root / relative)
            scopes = None if text is None else sorted(set(re.findall(r'ScopeOption\(\s*id: "([^"]+)"', text)))
        else:
            scopes = offered(root, relative, pattern, constants)
        if scopes is None:
            print(f"NOT READ  {what} ({relative} missing)")
            continue
        extra = [scope for scope in scopes if scope not in allowed]
        outside += len(extra)
        verdict = "OK      " if not extra else "OUTSIDE "
        print(f"{verdict}  {what}: {', '.join(scopes) or '(none)'}" + (f"   outside the list: {', '.join(extra)}" if extra else ""))
    print(f"scopes outside the list: {outside}")
    return 1 if outside else 0

if __name__ == "__main__":
    sys.exit(main())
