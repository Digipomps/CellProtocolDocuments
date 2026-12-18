"""AP2: syntetisk cellegraf v2, én fil per rolle, fasit og hendelsesrekke.

Alle tall og de fleste nøkkelstier er SYNTETISKE. Celletypene er navn fra
CellScaffold, CellProtocol, Palazzo og HAVENAgentD. ConversationCell har sine
ekte nøkkelstier (CellProtocol Sources/CellBase/Cells/Conversation/ConversationCell.swift).

Rollefilene inneholder bare det rollen har lov til å se, slik at forbudte
verdier aldri når nettleseren (test.celleflate.roller). Fasiten skrives til
../test/ og publiseres ikke.

Bruk: python3 lag_data.py      (skriver ved siden av seg selv og i ../test/)
"""
import json, random
from pathlib import Path

HER = Path(__file__).resolve().parent
TEST = HER.parent / "test"
TEST.mkdir(exist_ok=True)
random.seed(17)
GENERERT = "2026-12-17T19:00:00Z"   # avrundet til hel time

# tjener -> kontainer -> tjeneste -> celler
TOPO = {
    "Vert (staging)": {
        "cellscaffold-web": {"CellScaffold": [
            "ChatCell", "ConversationCell", "PerspectiveCell", "AIGatewayCell", "EntityAnchorCell",
            "ConfigurationCatalogCell", "EntityCellGraphCell", "ContactInboxCell", "PaymentGateCell",
            "DocumentCell", "ListsCell", "MeetingCell"]},
        "palazzo-app": {"PalazzoScaffold": ["PalazzoHouseCell", "ConciergeCell", "MenuCell", "InvitationCell"]},
        "librarian": {"Kallimachos": ["CommonsLibrarianCell", "BookCatalogCell", "RAGPromptTransformerCell"]},
    },
    "Mac (agent)": {
        "haven-agentd": {"HAVENAgentD": ["CorrespondenceCell", "JobQueueCell", "ScheduledEventCell", "SecretCredentialCell"]},
    },
}
OFFENTLIG = {"CommonsLibrarianCell", "BookCatalogCell", "RAGPromptTransformerCell", "ConciergeCell",
             "MenuCell", "PalazzoHouseCell", "ConfigurationCatalogCell"}
FORMAAL = {
    "ChatCell": ["purpose://communicate"], "ConversationCell": ["purpose://communicate"],
    "PerspectiveCell": ["purpose://learn"], "AIGatewayCell": ["purpose://learn"],
    "CommonsLibrarianCell": ["purpose://learn"], "BookCatalogCell": ["purpose://learn"],
    "RAGPromptTransformerCell": ["purpose://learn"], "ConciergeCell": ["purpose://communicate"],
    "CorrespondenceCell": ["purpose://communicate"], "ContactInboxCell": ["purpose://communicate"],
}
EKTE = {"ConversationCell": ["state", "preview", "messages.since", "messages.send", "read.mark"]}
FLATER = {
    "ConversationCell": ["Samtaler", "Butler"], "ChatCell": ["Samtaler"], "CommonsLibrarianCell": ["Bibliotekarens hus"],
    "ConciergeCell": ["Palazzo /visitt"], "MenuCell": ["Palazzo /visitt"], "AIGatewayCell": ["Butler", "Bibliotekarens hus"],
    "ConfigurationCatalogCell": ["Studio"], "CorrespondenceCell": ["Agentmeny"],
}
TEMA = {
    "Korrespondanse": ["CorrespondenceCell", "ContactInboxCell", "ChatCell", "ConversationCell"],
    "Formål og perspektiv": ["PerspectiveCell", "ConciergeCell", "CommonsLibrarianCell"],
    "Modeller": ["AIGatewayCell", "RAGPromptTransformerCell", "SecretCredentialCell"],
}

def lid(navn):
    return "".join("-" + c.lower() if c.isupper() else c for c in navn).strip("-").replace("-cell", "")[:40]

grupper, celler = [], []
for tj, konts in TOPO.items():
    tid = "tj-" + lid(tj.split()[0]); grupper.append({"id": tid, "niva": "tjener", "navn": tj, "forelder": None})
    for k, tjen in konts.items():
        kid = "k-" + k; grupper.append({"id": kid, "niva": "kontainer", "navn": k, "forelder": tid})
        for s, navn in tjen.items():
            sid = "s-" + s.lower(); grupper.append({"id": sid, "niva": "tjeneste", "navn": s, "forelder": kid})
            for nm in navn:
                tilst = random.choice(["instansiert"] * 3 + ["persistert"])
                inn = round(random.uniform(0.2, 40), 1) if tilst == "instansiert" else 0.0
                celler.append({
                    "id": lid(nm), "art": "cell", "type": nm, "tilstand": tilst, "gruppe": sid,
                    "offentlig": nm in OFFENTLIG,
                    "formaal": FORMAAL.get(nm, ["purpose://learn"]),
                    "grensesnitt": EKTE.get(nm, ["state", f"{lid(nm)}.list", f"{lid(nm)}.get", f"{lid(nm)}.set"]),
                    "grensesnittKilde": "ekte" if nm in EKTE else "syntetisk",
                    "kontraktmal": ["r--- state"] + (["-w-- messages.send", "-w-- read.mark"] if nm in EKTE else [f"-w-- {lid(nm)}.set"]),
                    "flater": FLATER.get(nm, []),
                    "rate": {"flytInn": inn, "flytUt": round(inn * random.uniform(0.3, 1.2), 1),
                             "get": random.randint(0, 120) if inn else 0, "set": random.randint(0, 30) if inn else 0},
                    "tema": [t for t, m in TEMA.items() if nm in m],
                })
for t in TEMA:
    grupper.append({"id": "tema-" + lid(t.replace(" ", "")), "niva": "tema", "navn": t, "forelder": None})

ved = {c["type"]: c["id"] for c in celler}
kanter = []
def kant(a, b, art):
    kanter.append({"fra": ved[a], "til": ved[b], "art": art, "rate": round(random.uniform(0.5, 6), 1)})
for a, b in [("ChatCell", "ConversationCell"), ("ConversationCell", "PerspectiveCell"), ("PerspectiveCell", "AIGatewayCell"),
             ("CommonsLibrarianCell", "RAGPromptTransformerCell"), ("RAGPromptTransformerCell", "AIGatewayCell"),
             ("ConciergeCell", "MenuCell"), ("PalazzoHouseCell", "ConciergeCell"), ("CorrespondenceCell", "ContactInboxCell"),
             ("JobQueueCell", "ScheduledEventCell"), ("BookCatalogCell", "CommonsLibrarianCell"), ("DocumentCell", "ListsCell"),
             ("ConciergeCell", "PerspectiveCell")]:
    kant(a, b, "absorb")
for a, b in [("EntityCellGraphCell", "EntityAnchorCell"), ("ConfigurationCatalogCell", "EntityCellGraphCell"),
             ("PaymentGateCell", "AIGatewayCell"), ("MeetingCell", "ConversationCell"), ("InvitationCell", "PalazzoHouseCell"),
             ("SecretCredentialCell", "CorrespondenceCell"), ("CorrespondenceCell", "ConversationCell")]:
    kant(a, b, "attach")

identiteter = [
    {"id": "id-a", "art": "identity", "persona": None, "samtykke": False},
    {"id": "id-b", "art": "identity", "persona": None, "samtykke": False},
    {"id": "id-losen", "art": "identity", "persona": "Losen", "samtykke": True},   # samtykke er SYNTETISK
    {"id": "id-c", "art": "identity", "persona": "Lille Robot", "samtykke": False},
]
for i, c in [("id-a", "ChatCell"), ("id-a", "DocumentCell"), ("id-b", "PalazzoHouseCell"),
             ("id-losen", "CorrespondenceCell"), ("id-losen", "JobQueueCell"), ("id-c", "CommonsLibrarianCell")]:
    kanter.append({"fra": i, "til": ved[c], "art": "ownsCell", "rate": 0})

# ---- tilgang per rolle (fasit) ----
ALLE = ["type", "tilstand", "gruppe", "formaal", "grensesnitt", "kontraktmal", "flater", "rate", "tema"]
OFFENTLIGE_FELT = ["type", "gruppe", "formaal", "grensesnitt"]     # det cellen annonserer åpent
def felt_for(rolle, c):
    if rolle == "student":
        return ALLE
    if rolle == "gjest":
        return OFFENTLIGE_FELT + ["rate", "tema"] if c["offentlig"] else []
    return OFFENTLIGE_FELT if c["offentlig"] else []            # uvedkommende, tilbakekalt
def kjent_felt(rolle, c):
    """Felt rollen får vite finnes, men ikke verdien av ('ikke tilgang')."""
    synlig = felt_for(rolle, c)
    return [f for f in ALLE if f not in synlig] if c["offentlig"] else []

ROLLER = ["student", "gjest", "uvedkommende", "tilbakekalt"]
fasit = {"generert": GENERERT, "roller": {}}
for rolle in ROLLER:
    noder, synlige = [], set()
    for c in celler:
        f = felt_for(rolle, c)
        if not f:
            continue
        n = {"id": c["id"], "art": "cell"}
        for k in f:
            n[k] = c[k]
        n["ikkeTilgang"] = kjent_felt(rolle, c)
        noder.append(n); synlige.add(c["id"])
    k_ut = [k for k in kanter if k["fra"] in synlige and k["til"] in synlige]
    if rolle == "student":
        for i in identiteter:
            vis = {"id": i["id"], "art": "identity", "persona": i["persona"] if i["samtykke"] else None,
                   "samtykke": i["samtykke"]}
            noder.append(vis)
        k_ut = [k for k in kanter if (k["fra"] in synlige or k["fra"].startswith("id-")) and k["til"] in synlige]
    else:
        k_ut = [dict(k, rate=None) if rolle != "gjest" else k for k in k_ut]
        for k in k_ut:
            if k["rate"] is None:
                del k["rate"]
    bruktegrupper = {n.get("gruppe") for n in noder} | {n2 for n in noder for n2 in []}
    g_ut = [g for g in grupper if g["niva"] in ("tjener", "kontainer") or g["id"] in bruktegrupper
            or (g["niva"] == "tema" and rolle in ("student", "gjest"))]
    data = {"schema": "haven.hologramrom.graf.v2", "generert": GENERERT, "kilde": "syntetisk",
            "rolle": rolle, "skjulte": len(celler) - len([n for n in noder if n["art"] == "cell"]),
            "grupper": g_ut, "noder": noder, "kanter": k_ut}
    (HER / f"graf.{rolle}.json").write_text(json.dumps(data, ensure_ascii=False, indent=1))
    fasit["roller"][rolle] = {
        "synligeCeller": sorted(synlige),
        "forbudt": {c["id"]: [k for k in ALLE if k not in felt_for(rolle, c)] for c in celler},
        "forbudteVerdier": sorted({c["type"] for c in celler if c["id"] not in synlige}),
    }
# Variant: Losen trekker samtykket
v = json.loads((HER / "graf.student.json").read_text())
for n in v["noder"]:
    if n["id"] == "id-losen":
        n["persona"], n["samtykke"] = None, False
v["rolle"] = "student-uten-samtykke"
(HER / "graf.student-uten-samtykke.json").write_text(json.dumps(v, ensure_ascii=False, indent=1))
fasit["roller"]["student-uten-samtykke"] = dict(fasit["roller"]["student"], forbudteVerdier=["Losen", "Lille Robot"])
fasit["roller"]["student"]["forbudteVerdier"] = ["Lille Robot"]
(TEST / "fasit-roller.json").write_text(json.dumps(fasit, ensure_ascii=False, indent=1))

# ---- hendelsesrekke (60 s, går i ring) ----
h = []
t = 0.5
par = [(k["fra"], k["til"], k["art"]) for k in kanter if k["art"] in ("absorb", "attach")]
random.shuffle(par)
for (a, b, art) in par[:8]:
    h += [{"t": round(t, 2), "art": "kobleTil", "fra": a, "til": b, "kant": art},
          {"t": round(t + 0.9, 2), "art": "flytStart", "fra": a, "til": b},
          {"t": round(t + 9, 2), "art": "rate", "node": a, "verdi": round(random.uniform(5, 40), 1)}]
    t += 3.2
for (a, b, art) in par[:3]:
    h += [{"t": round(t, 2), "art": "flytStopp", "fra": a, "til": b},
          {"t": round(t + 0.6, 2), "art": "kobleFra", "fra": a, "til": b, "kant": art}]
    t += 4
h.sort(key=lambda e: e["t"])
(HER / "hendelser.json").write_text(json.dumps({"schema": "haven.hologramrom.hendelser.v1", "lengde": 60, "hendelser": h},
                                               ensure_ascii=False, indent=1))
print(len(celler), "celler,", len(kanter), "kanter,", len(h), "hendelser;", {r: len(fasit["roller"][r]["synligeCeller"]) for r in ROLLER})
