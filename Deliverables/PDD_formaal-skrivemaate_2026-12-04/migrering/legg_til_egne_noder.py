#!/usr/bin/env python3
"""Legger denne PDD-ens egne §1-noder i Book 23 som kandidater (migreringen hopper over sin egen PDD). Idempotent."""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent; REPO = HERE.parents[2]
KB = REPO / "Book/haven_purpose_knowledge_base_v0.json"
kb = json.loads(KB.read_text()); have = {n["purposeRef"] for n in kb["nodes"]}
spec = (HERE.parent / "FORMAALSSPEC.md").read_text()
sec = re.search(r"^## 1\. Formålstre\n(.*?)(?=^Feltene i en node)", spec, re.M | re.S).group(1)
added = 0
for line in sec.splitlines():
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    if len(c) != 7 or "purpose://" not in c[0]: continue
    ref = re.search(r"purpose://\S+", c[0]).group(0)
    if ref in have: continue
    slug = ref.replace("purpose://", "")
    kb["nodes"].append({"purposeRef": ref, "parentRef": c[2], "status": "candidate", "title": c[1], "summary": c[3],
                        "goal": {"goalRef": "goal." + slug, "outcome": c[3], "successSignals": [], "verifier": c[4]},
                        "provenance": {"source": "Deliverables/PDD_formaal-skrivemaate_2026-12-04/FORMAALSSPEC.md §1"},
                        "scope": c[6]})
    added += 1
if added: KB.write_text(json.dumps(kb, ensure_ascii=False, indent=2) + "\n")
print("lagt til", added)
