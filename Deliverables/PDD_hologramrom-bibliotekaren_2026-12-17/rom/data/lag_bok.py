"""AP8: Book 23-utvalg med mål, og figurene Bibliotekaren kan forklare.
Kilder: Book/haven_purpose_knowledge_base_v0.json og Website/ (forklaringen er bildets egen alt-tekst).
Bruk (fra CPD-roten): python3 <denne> ."""
import json, shutil, sys, re
from pathlib import Path
cpd = Path(sys.argv[1]); her = Path(__file__).resolve().parent
kb = json.loads((cpd / "Book/haven_purpose_knowledge_base_v0.json").read_text())
ns = kb["nodes"]; kids = {}
for n in ns: kids.setdefault(n.get("parentRef"), []).append(n)
def rad(n, d):
    return {"ref": n["purposeRef"], "title": n["title"], "parent": n.get("parentRef"), "depth": d,
            "goal": (n.get("goal") or {}).get("outcome"), "summary": n.get("summary")}
root = next(n for n in ns if n["purposeRef"] == "purpose://root")
sel = [rad(root, 0)]
for c in kids.get("purpose://root", []):
    sel.append(rad(c, 1))
    for g in kids.get(c["purposeRef"], []):
        sel.append(rad(g, 2))
(her / "book23.json").write_text(json.dumps({"kilde": "Book/haven_purpose_knowledge_base_v0.json", "noderTotalt": len(ns), "valgt": sel}, ensure_ascii=False, indent=1))
html = "\n".join(p.read_text() for p in sorted((cpd / "Website").rglob("*.html")))
figurer = []
for fil, tittel in [("contextual-trust.svg", "Tillit i sammenheng"), ("value-flow.svg", "Verdistrømmen"),
                    ("haven-control-loop-20260803.webp", "Kontrollsløyfen"), ("haven-human-agency-20260803.webp", "Menneskelig handlekraft")]:
    m = re.search(r'<img[^>]*' + re.escape(fil.split("-2026")[0]) + r'[^>]*alt="([^"]+)"', html)
    shutil.copy(cpd / "Website/assets" / fil, her / "figurer" / fil)
    figurer.append({"id": fil.split(".")[0], "tittel": tittel, "fil": "data/figurer/" + fil, "forklaring": m.group(1) if m else "",
                    "kilde": f"Website/assets/{fil} (forklaring: bildets alt-tekst på nettstedet)"})
(her / "figurer.json").write_text(json.dumps({"figurer": figurer}, ensure_ascii=False, indent=1))
print(len(sel), "formål av", len(ns), ";", len(figurer), "figurer", [bool(f["forklaring"]) for f in figurer])
