#!/usr/bin/env python3
"""purpose_spec.py — en hel PDD som `haven.purpose-spec.v0`, til fanen «Formålsspesifikasjoner» i Developer Workbench.

Ren stdlib. Brukes av `purpose_dev.py spec`. Bygger på purpose_tree.py for §1, så treet er det samme som
`purpose_dev.py tree` gir (og PurposeReviewCell tar imot).

Legger til:
  - filas sha256, endringstid og størrelse
  - portene fra STATUS.md, og hvilken port som er klar (den første som venter, bare når dokumentet finnes)
  - §0, §2, §3, §5, §6 og §7 som tabeller (kolonner + rader) og ren tekst
  - interesser: egne (kolonnen «Interesser» i §1 eller `interests` i formålsbasen for refen) og arvede langs
    ankerkjeden i Book/haven_purpose_knowledge_base_v0.json
  - merknader: alt som ikke kunne leses. En fil som ikke kan leses gir `tree: null` og merknaden, aldri en tom spes.

`sha256` dekker FORMAALSSPEC.md og dokumentet den klare porten gjelder (PLAN.md, ACCEPT.md eller bildene), så en
beslutning i Workbench gjelder nøyaktig det som ble vist. `specSha256` er bare FORMAALSSPEC.md.

Skrivevei A (Kjetil 2026-12-13: «A så B»):
  - `bundle()` lager `haven.purpose-spec-bundle.v0`, som eieren limer inn i fanen (`purpose_dev.py publish --bundle`).
  - `apply_decisions()` fører beslutningene eieren kopierte ut (`haven.purpose-spec-decisions.v0`) inn i
    `beslutninger.jsonl` og STATUS.md (`purpose_dev.py decisions --from-file`). En port settes bare når sha-en er lik.

`build`, `bundle` og `measure` endrer ingen filer. Ingen modell, ingen nettverk.
"""
from __future__ import annotations

import datetime
import glob
import hashlib
import json
import os
import re

import purpose_tree as pt

SCHEMA = "haven.purpose-spec.v0"
BUNDLE_SCHEMA = "haven.purpose-spec-bundle.v0"
DECISIONS_SCHEMA = "haven.purpose-spec-decisions.v0"
DECISION_SCHEMA = "haven.purpose-spec-decision.v0"
DECISIONS_FILE = "beslutninger.jsonl"
MAX_BUNDLE_SPECS = 150
GATES = pt.GATES
GATE_DOC = {"G1": "FORMAALSSPEC.md", "G1-GUI": "images/", "G2": "PLAN.md", "G3": "ACCEPT.md"}
SECTIONS = (0, 2, 3, 5, 6, 7)
TEXT_LIMIT = 4000
KB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                       "Book", "haven_purpose_knowledge_base_v0.json")


def _clean(text):
    return re.sub(r"[`*]|~~", "", text or "").strip()


def section(text, number):
    m = re.search(rf"^## {number}\..*?$(.*?)(?=^## \d|\Z)", text, re.S | re.M)
    return m.group(1) if m else None


def _cells(line):
    return [_clean(c.replace("\x00", "|")) for c in line.replace(r"\|", "\x00").strip().strip("|").split("|")]


def first_table(body):
    block = []
    for line in (body or "").split("\n"):
        if line.startswith("|"):
            block.append(line)
        elif block:
            break
    if len(block) < 2:
        return {"columns": [], "rows": []}
    head = _cells(block[0])
    rows = []
    for line in block[2:]:
        cells = _cells(line)
        rows.append({head[i] if i < len(head) else f"c{i}": cells[i] if i < len(cells) else "" for i in range(len(head))})
    return {"columns": head, "rows": rows}


def prose(body):
    lines = [_clean(l) for l in (body or "").split("\n") if l.strip() and not l.startswith("|")]
    text = "\n".join(lines)
    return text[:TEXT_LIMIT] + ("…" if len(text) > TEXT_LIMIT else "")


def gate_status(taskdir):
    path = os.path.join(taskdir, "STATUS.md")
    text = ""
    if os.path.exists(path):
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    out = {}
    for gate in GATES:
        m = re.search(rf"^- {re.escape(gate)}:\s*(.*)$", text, re.M)
        out[gate] = re.split(r"\s{2,}\(", m.group(1))[0].strip() if m else "mangler i STATUS.md"
    return out


def documents(taskdir):
    return {
        "G1": os.path.exists(os.path.join(taskdir, "FORMAALSSPEC.md")),
        "G1-GUI": bool(glob.glob(os.path.join(taskdir, "images", "*.png"))),
        "G2": os.path.exists(os.path.join(taskdir, "PLAN.md")),
        "G3": os.path.exists(os.path.join(taskdir, "ACCEPT.md")),
    }


def content_sha(taskdir, gate):
    """sha256 over FORMAALSSPEC.md og dokumentet porten gjelder. Uten port: bare FORMAALSSPEC.md."""
    h = hashlib.sha256()
    with open(os.path.join(taskdir, "FORMAALSSPEC.md"), "rb") as fh:
        spec = fh.read()
    if gate in (None, "G1"):
        return hashlib.sha256(spec).hexdigest()
    h.update(b"FORMAALSSPEC.md\0" + spec)
    if gate == "G1-GUI":
        files = sorted(glob.glob(os.path.join(taskdir, "images", "*.png")))
    else:
        files = [os.path.join(taskdir, GATE_DOC[gate])]
    for path in files:
        if os.path.isfile(path):
            with open(path, "rb") as fh:
                h.update(b"\0" + os.path.relpath(path, taskdir).encode() + b"\0" + hashlib.sha256(fh.read()).digest())
    return h.hexdigest()


def ready_gate(gates, docs):
    """Den første porten som venter; klar bare når dokumentet den gjelder finnes (presisering av C1)."""
    gate = next((g for g in GATES if gates[g].lower().startswith("venter")), None)
    if gate is None:
        return None, "Ingen port venter."
    if docs[gate]:
        return gate, f"{gate} er klar for deg. Den gjelder {GATE_DOC[gate]}."
    return None, f"{gate} venter, men {GATE_DOC[gate]} finnes ikke ennå. Ingenting å avgjøre nå."


def load_kb(path=None):
    with open(path or KB_PATH, encoding="utf-8") as fh:
        return {n["purposeRef"]: n for n in json.load(fh)["nodes"]}


def anchor_chain(ref, kb):
    chain, seen = [], set()
    while ref and ref in kb and ref not in seen:
        seen.add(ref)
        chain.append({"purposeRef": ref, "interests": list(kb[ref].get("interests") or [])})
        ref = kb[ref].get("parentRef")
    return chain


def own_interest_column(text):
    """Kolonnen «Interesser» i §1, hvis den finnes: {ref eller kode: [interesser]}."""
    out = {}
    body = section(text, 1) or ""
    table = first_table(body)
    col = next((c for c in table["columns"] if "interess" in c.lower() or c.lower() == "interests"), None)
    if not col:
        return out
    refcol = next((c for c in table["columns"] if "purposeref" in c.lower()), None)
    codecol = next((c for c in table["columns"] if c.lower() in ("kode", "code")), None)
    for row in table["rows"]:
        values = [v.strip() for v in row.get(col, "").split(",") if v.strip() and v.strip() != "—"]
        for key in (row.get(refcol or "", ""), row.get(codecol or "", "")):
            key = pt.REF_RE.search(key).group(0) if pt.REF_RE.search(key or "") else (key or "").strip()
            if key and values:
                out[key] = values
    return out


def interests(tree, text, kb):
    anchor = tree.get("anchorRef") if tree else None
    chain = anchor_chain(anchor, kb) if anchor else []
    inherited = []
    for link in chain:
        for name in link["interests"]:
            if name not in [i["interest"] for i in inherited]:
                inherited.append({"interest": name, "from": link["purposeRef"]})
    if not anchor:
        note = "Ingen interesser: §1 oppgir ikke hvilket formål i formålsbasen roten henger under."
    elif not chain:
        note = f"Ingen interesser: ankeret {anchor} finnes ikke i formålsbasen."
    elif not inherited:
        note = f"Ingen interesser langs ankeret {anchor} i formålsbasen."
    else:
        note = "Interesser arvet fra formålsbasen: " + " · ".join(
            f"{l['purposeRef'].split('//', 1)[1]}: {', '.join(l['interests'])}" for l in chain if l["interests"])
    own = {}
    column = own_interest_column(text)
    for node in (tree or {}).get("nodes", []):
        mine = column.get(node["ref"]) or column.get(node.get("code") or "") or list(kb.get(node["ref"], {}).get("interests") or [])
        if mine:
            own[node["ref"]] = mine
    return {"anchorRef": anchor, "chain": chain, "inherited": inherited, "own": own, "note": note}


def build(taskdir, kb=None):
    taskdir = os.path.normpath(taskdir)
    path = os.path.join(taskdir, "FORMAALSSPEC.md")
    with open(path, "rb") as fh:
        raw = fh.read()
    text = raw.decode("utf-8", errors="replace")
    notes = []
    try:
        tree, tree_notes = pt.parse_spec_with_notes(taskdir)
        notes.extend(tree_notes)
    except (ValueError, KeyError) as exc:
        tree = None
        notes.append(f"§1 kunne ikke leses: {exc}")
    for n in SECTIONS:
        if section(text, n) is None:
            notes.append(f"§{n} mangler")
    gates = gate_status(taskdir)
    docs = documents(taskdir)
    gate, ready_text = ready_gate(gates, docs)
    title_line = next((l for l in text.splitlines() if l.startswith("# ")), "")
    stat = os.stat(path)
    return {
        "schema": SCHEMA,
        "id": os.path.basename(taskdir),
        "pdd": os.path.basename(taskdir),
        "path": f"CellProtocolDocuments/Deliverables/{os.path.basename(taskdir)}/FORMAALSSPEC.md",
        "title": re.sub(r"^#\s*", "", title_line).strip() or os.path.basename(taskdir),
        "sha256": content_sha(taskdir, gate),
        "specSha256": hashlib.sha256(raw).hexdigest(),
        "modifiedAt": datetime.datetime.fromtimestamp(stat.st_mtime, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "size": stat.st_size,
        "gates": gates,
        "documents": docs,
        "readyGate": gate,
        "readyText": ready_text,
        "tree": tree,
        "interests": interests(tree, text, kb if kb is not None else load_kb()),
        "sections": {f"s{n}": {"text": prose(section(text, n)), **first_table(section(text, n))} for n in SECTIONS},
        "notes": notes,
    }


def measure(root, kb=None):
    """Hvor mange FORMAALSSPEC som leses: {total, parsed, withNotes, failed, failures: [(pdd, merknad)]}."""
    kb = kb if kb is not None else load_kb()
    out = {"total": 0, "parsed": 0, "withNotes": 0, "failed": 0, "failures": []}
    for spec_path in sorted(glob.glob(os.path.join(root, "PDD_*", "FORMAALSSPEC.md"))):
        out["total"] += 1
        spec = build(os.path.dirname(spec_path), kb)
        if spec["tree"] is None:
            out["failed"] += 1
            out["failures"].append((spec["pdd"], spec["notes"][0]))
        else:
            out["parsed"] += 1
            if spec["notes"]:
                out["withNotes"] += 1
    return out


# ---------------------------------------------------------------- skrivevei A

def publishable(root):
    """PDD-mapper med FORMAALSSPEC.md og en port som er klar nå."""
    out = []
    for spec_path in sorted(glob.glob(os.path.join(root, "PDD_*", "FORMAALSSPEC.md"))):
        taskdir = os.path.dirname(spec_path)
        if ready_gate(gate_status(taskdir), documents(taskdir))[0]:
            out.append(taskdir)
    return out


def bundle(taskdirs, kb=None, now=None):
    """`haven.purpose-spec-bundle.v0` for mappene. Mapper uten FORMAALSSPEC.md hoppes over med grunn."""
    kb = kb if kb is not None else load_kb()
    specs, skipped = [], []
    for taskdir in taskdirs:
        name = os.path.basename(os.path.normpath(taskdir))
        if not re.fullmatch(r"PDD_[\w.\-]+", name):
            skipped.append([name, "ikke en PDD-mappe"]); continue
        if not os.path.isfile(os.path.join(taskdir, "FORMAALSSPEC.md")):
            skipped.append([name, "mangler FORMAALSSPEC.md"]); continue
        specs.append(build(taskdir, kb))
    if len(specs) > MAX_BUNDLE_SPECS:
        raise ValueError(f"{len(specs)} spesifikasjoner; cellen tar høyst {MAX_BUNDLE_SPECS} om gangen")
    return {
        "schema": BUNDLE_SCHEMA,
        "createdAt": now or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "purpose_dev.py publish --bundle",
        "specs": specs,
        "skipped": skipped,
    }


def _read_decisions(taskdir):
    path = os.path.join(taskdir, DECISIONS_FILE)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def last_decision(taskdir):
    rows = _read_decisions(taskdir)
    return rows[-1] if rows else None


def _set_gate_line(status_text, gate, value):
    """Bytter statusdelen av «- <gate>: …» og beholder beskrivelsen i parentes etter to mellomrom."""
    pattern = re.compile(rf"^(- {re.escape(gate)}:\s*)(.*)$", re.M)
    m = pattern.search(status_text)
    if not m:
        return None
    parts = re.split(r"(\s{2,}\(.*)$", m.group(2), maxsplit=1)
    tail = parts[1] if len(parts) > 1 else ""
    return status_text[:m.start()] + m.group(1) + value + tail + status_text[m.end():]


def apply_decisions(export, root, dry_run=False):
    """Fører beslutninger fra fanen inn i PDD-mappene. Gir [(pdd eller '-', linje)].

    - Bare `haven.purpose-spec-decisions.v0`. Hver beslutning må ha kjent port, utfall og en PDD-mappe under root.
    - Samme beslutnings-id føres bare én gang (`beslutninger.jsonl`).
    - Godkjent: porten settes i STATUS.md bare når den fortsatt venter og sha-en er lik det fila gir nå.
      Ellers føres beslutningen inn med `applied: false` og en advarsel.
    - Avvist: porten blir stående som venter; beslutningen og kommentaren føres i loggen.
    """
    if not isinstance(export, dict) or export.get("schema") != DECISIONS_SCHEMA:
        raise ValueError(f"forventet {DECISIONS_SCHEMA} (kopiert fra «Beslutninger til Mac-en»)")
    report = []
    for d in export.get("decisions") or []:
        pdd = d.get("pdd") or d.get("specID") or ""
        gate, outcome, did = d.get("gate"), d.get("decision"), d.get("id")
        if not re.fullmatch(r"PDD_[\w.\-]+", str(pdd)) or gate not in GATES or outcome not in ("godkjent", "avvist") or not did:
            report.append(("-", f"hoppet over: ugyldig beslutning {json.dumps(d, ensure_ascii=False)[:120]}")); continue
        taskdir = os.path.join(root, pdd)
        if not os.path.isfile(os.path.join(taskdir, "FORMAALSSPEC.md")):
            report.append((pdd, "hoppet over: mappa finnes ikke her")); continue
        if any(r.get("id") == did for r in _read_decisions(taskdir)):
            report.append((pdd, f"{gate} {outcome}: allerede ført inn")); continue
        status_path = os.path.join(taskdir, "STATUS.md")
        with open(status_path, encoding="utf-8") as fh:
            status = fh.read()
        current = gate_status(taskdir).get(gate, "")
        sha_now = content_sha(taskdir, gate)
        date, clock = (d.get("at") or "")[:10], (d.get("at") or "")[11:16]
        comment = (d.get("comment") or "").strip()
        quote = f": «{comment}»" if comment else " uten kommentar"
        who = f"eier i Workbench {clock}Z"
        ref = f"revisjon {d.get('revision')}, sha {str(d.get('sha256'))[:12]}, beslutning {str(did)[:8]}"
        applied, line = False, ""
        if d.get("sha256") != sha_now:
            line = f"{gate} {outcome} i Workbench gjaldt en annen versjon (sha {str(d.get('sha256'))[:12]}, nå {sha_now[:12]}); porten er ikke endret"
        elif outcome == "godkjent" and not current.lower().startswith("venter"):
            line = f"{gate} godkjent i Workbench, men STATUS.md sier allerede «{current}»; porten er ikke endret"
        elif outcome == "godkjent":
            changed = _set_gate_line(status, gate, f"godkjent {date} ({who}{quote}; {ref})")
            if changed is None:
                line = f"{gate}: fant ikke portlinja i STATUS.md"
            else:
                status, applied = changed, True
                line = f"{gate} satt til godkjent {date} fra Workbench{quote}"
        else:
            applied = True
            line = f"{gate} avvist i Workbench{quote}; porten venter fortsatt"
        report.append((pdd, line))
        if dry_run:
            continue
        if applied:
            log = f"- {date} {clock}Z: {gate} {outcome} i Workbench{quote} ({ref}). Ført inn med purpose_dev.py decisions."
            status = status.rstrip("\n") + "\n" + log + "\n"
            with open(status_path, "w", encoding="utf-8") as fh:
                fh.write(status)
        row = dict(d)
        row["applied"] = applied
        row["note"] = line
        with open(os.path.join(taskdir, DECISIONS_FILE), "a", encoding="utf-8") as fh:
            fh.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    return report
