"""test.data.skjema + datadelen av test.celleflate.roller og test.hologram.ingen-uuid.
Bruk: python3 sjekk_data.py  -> skriver resultat; avslutter 1 ved feil."""
import json, re, sys
from pathlib import Path
import jsonschema
R = Path(__file__).resolve().parent.parent
K = R.parent / "contract"
g = json.loads((K / "graf.v2.schema.json").read_text()); h = json.loads((K / "hendelser.v1.schema.json").read_text())
fasit = json.loads((R / "test/fasit-roller.json").read_text())
feil = []
UUID = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.I)
for f in sorted(x for x in (R / "data").glob("*.json") if x.name.startswith(("graf.", "hendelser"))):
    d = json.loads(f.read_text()); tekst = f.read_text()
    try:
        jsonschema.validate(d, h if f.name == "hendelser.json" else g)
    except jsonschema.ValidationError as e:
        feil.append(f"{f.name}: skjema: {e.message}")
    if UUID.search(tekst): feil.append(f"{f.name}: UUID funnet")
    if f.name.startswith("graf."):
        rolle = d["rolle"]; fa = fasit["roller"][rolle]
        ids = {n["id"] for n in d["noder"] if n["art"] == "cell"}
        if ids != set(fa["synligeCeller"]): feil.append(f"{f.name}: synlige celler avviker fra fasit")
        for n in d["noder"]:
            if n["art"] != "cell": continue
            for k in fa["forbudt"][n["id"]]:
                if k in n: feil.append(f"{f.name}: {n['id']}.{k} er forbudt for {rolle}")
        for v in fa["forbudteVerdier"]:
            if v in tekst: feil.append(f"{f.name}: forbudt verdi «{v}» finnes")
        print(f"{f.name}: {len(ids)} celler, skjulte={d['skjulte']}")
print("FEIL:" if feil else "OK: 0 feil", *feil, sep="\n  ")
sys.exit(1 if feil else 0)
