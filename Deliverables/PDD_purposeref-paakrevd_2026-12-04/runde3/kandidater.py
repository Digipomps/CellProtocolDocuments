#!/usr/bin/env python3
"""Runde 3 (T7b, HD-0638): kandidatnoder i Book 23 for refs CellScaffold-koden bruker.

Bruk: kandidater.py <cpd-rot> <cs-rot> <migrerte.txt> <ut.json> <uten-forelder.md>
- Én node per ref, status candidate, scope og parentRef fra REGLER (eksisterende noder, aldri nye foreldre).
- Tittelen er ref-en selv. Nabotekst i koden ga feil titler (f.eks. «Helse og velferd» på arendalsuka.youth.education). Oppsummering og
  mål sier bare hvor ref-en brukes. Meningen avgjør eieren når noden går fra candidate til draft.
- Refs uten tydelig forelder registreres ikke; de listes i <uten-forelder.md>.
"""
import json, re, subprocess, sys
from pathlib import Path

# (prefiks, parentRef, scope, scopeName). Første treff vinner, så de mest spesifikke står først.
REGLER = [
    ("personal.chat.assist.meeting.", "purpose://contact.communication", "service", "copilot"),
    ("personal.chat.assist.invite", "purpose://contact.communication", "service", "copilot"),
    ("personal.chat.assist.poll", "purpose://digital-work.collect-structured-input", "service", "copilot"),
    ("personal.chat.assist.idea.", "purpose://digital-work.coordinate", "service", "copilot"),
    ("personal.chat.assist.work-item.", "purpose://digital-work.coordinate", "service", "copilot"),
    ("personal.chat.assist.todo", "purpose://digital-work.coordinate", "service", "copilot"),
    ("personal.chat.assist.reminder", "purpose://digital-work.coordinate", "service", "copilot"),
    ("personal.chat.assist.project", "purpose://digital-work.coordinate", "service", "copilot"),
    ("personal.chat.assist.guided-onboarding", "purpose://copilot.guided-onboarding", "service", "copilot"),
    ("personal.chat.assist.guided-questionnaire", "purpose://digital-work.collect-structured-input", "service", "copilot"),
    ("personal.chat.assist.local-agent-action", "purpose://copilot.local-agent-action", "service", "copilot"),
    ("personal.chat.assist.local-automation", "purpose://copilot.local-agent-action", "service", "copilot"),
    ("personal.chat.assist.docs-rag", "purpose://knowledge.docs-lookup", "service", "copilot"),
    ("personal.chat.assist.rag-query", "purpose://knowledge", "service", "copilot"),
    ("personal.chat.assist.spatial-query", "purpose://knowledge.map.visualize", "service", "copilot"),
    ("personal.chat.assist.resource-router", "purpose://copilot.find-surface", "service", "copilot"),
    ("personal.chat.assist.", "purpose://copilot.chat", "service", "copilot"),
    ("personal.chat.conversations", "purpose://copilot.chat", "service", "copilot"),
    ("personal.ai.", "purpose://preference.owner-controlled", "service", "copilot"),
    ("ai.gateway.", "purpose://preference.owner-controlled", "service", "copilot"),
    ("personal.agent.", "purpose://copilot.local-agent-action", "service", "copilot"),
    ("personal.public-presence.", "purpose://publication.publish-own-work", "service", "gui"),
    ("personal.profile.", "purpose://publication.publish-own-work", "service", "gui"),
    ("personal.art.", "purpose://publication.publish-own-work", "service", "gui"),
    ("personal.music.", "purpose://publication.publish-own-work", "service", "gui"),
    ("organization.presence.", "purpose://publication.publish-own-work", "service", "gui"),
    ("project.log.", "purpose://publication.publish-own-work", "service", "gui"),
    ("media.collection.", "purpose://publication.publish-own-work", "service", "gui"),
    ("arendalsuka.", "purpose://event.participation", "domain", "conference"),
    ("conference.", "purpose://event.participation", "domain", "conference"),
    ("event.", "purpose://event.participation", "domain", "conference"),
    ("admin.identity.", "purpose://access.audit.privacy", "service", "data"),
    ("admin.", "purpose://scaffold.operations", "service", "data"),
    ("haven.work.", "purpose://digital-work.coordinate", "service", "gui"),
    ("cellprotocol.docs.", "purpose://knowledge.docs-lookup", "service", "copilot"),
    ("cellprotocol.book.", "purpose://knowledge.docs-lookup", "service", "copilot"),
    ("knowledge.map.", "purpose://knowledge.map.visualize", "service", "gui"),
    ("spatial.map.", "purpose://knowledge.map.visualize", "service", "gui"),
    ("knowledge.", "purpose://knowledge", "service", "data"),
    ("research.", "purpose://research", "service", "data"),
    ("personal.diagram.", "purpose://knowledge", "service", "gui"),
]


def regel(ref):
    for pre, parent, scope, sname in REGLER:
        if ref == pre.rstrip(".") or ref.startswith(pre):
            return parent, scope, sname
    return None


def tittel(cs, bare):
    pat = re.compile(r'(?:title|subtitle|name)\s*:\s*"([^"\\]{3,90})"')
    out = subprocess.run(["git", "-C", cs, "grep", "-n", "-F", f"purpose://{bare}\"", "--", "Sources", ":!Sources/App/Support/PurposeRegistry.swift"], capture_output=True, text=True).stdout
    first = None
    for line in out.splitlines():
        f, n, _ = line.split(":", 2)
        first = first or f"{f}:{n}"
        lines = Path(cs, f).read_text(encoding="utf-8", errors="ignore").splitlines()
        i = int(n) - 1
        for j in range(max(0, i - 3), min(len(lines), i + 4)):
            m = pat.search(lines[j])
            if m and bare not in m.group(1) and "." not in m.group(1).split()[0]:
                return m.group(1), f"{f}:{n}"
    return None, first


def main(cpd, cs, migrert, ut, uten):
    reg = json.loads(Path(cpd, "Book/haven_purpose_knowledge_base_v0.json").read_text())
    have = {n["purposeRef"]: n for n in reg["nodes"]}
    nye, mangler = [], []
    for bare in [l.strip() for l in open(migrert) if l.strip()]:
        ref = "purpose://" + bare
        if ref in have:
            continue
        r = regel(bare)
        t, sted = tittel(cs, bare)
        if r is None:
            mangler.append((ref, sted))
            continue
        parent, scope, sname = r
        if parent not in have:
            mangler.append((ref, f"{sted} (forelder {parent} finnes ikke)"))
            continue
        brukt = f"Brukt som purposeRef i CellScaffold {sted}" if sted else "Brukt som purposeRef i CellScaffold"
        node = {
            "purposeRef": ref, "parentRef": parent, "status": "candidate", "scope": scope,
            "title": bare,  # tittel fra naboteksten i koden traff feil (målt); eieren gir tittelen ved candidate->draft
            "summary": f"Kandidat fra T7b: {brukt}. Ref-en sto uten purpose:// i koden. Meningen er ikke vurdert av eieren.",
            "goal": {"goalRef": "goal." + bare, "outcome": f"{brukt}, med registrert ref.", "successSignals": [],
                     "verifier": "CellScaffold PurposeRefFormRatchetTests (form); meningen er ikke verifisert"},
            "provenance": {"source": f"PDD_purposeref-paakrevd_2026-12-04 runde 3 (T7b, HD-0638); CellScaffold {sted or ''}".strip()},
            "formerRefs": [],
        }
        if sname:
            node["scopeName"] = sname
        del node["formerRefs"]
        nye.append(node)
    Path(ut).write_text(json.dumps(nye, ensure_ascii=False, indent=2) + "\n")
    with open(uten, "w") as f:
        f.write("# Refs uten tydelig forelder (ikke registrert)\n\n| Ref | Brukt i |\n|---|---|\n")
        for ref, sted in mangler:
            f.write(f"| `{ref}` | {sted or '–'} |\n")
    print(f"nye {len(nye)}, uten forelder {len(mangler)}")


if __name__ == "__main__":
    main(*sys.argv[1:6])
