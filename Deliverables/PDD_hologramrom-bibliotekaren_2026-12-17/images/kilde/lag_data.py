"""Lager de syntetiske dataene bildene rendres fra.

syntetisk-graf.json: cellegraf i samme form som CellAccessGraphContract
(CellProtocol Sources/CellBase/Cells/CellResolver/CellAccessGraphContracts.swift),
pluss feltene som mangler der i dag: server, container, service, runtimeState,
kanttypene absorb/attach/identity, og statistikk. Alle tall er SYNTETISKE.

book23-utvalg.json: et utsnitt av det EKTE formålstreet (Book/haven_purpose_knowledge_base_v0.json),
rot + to nivåer, for kontrollpanelbildet.

Bruk: python3 lag_data.py <CPD-rot> <utmappe>
"""
import json, sys, random
from pathlib import Path

cpd, out = Path(sys.argv[1]), Path(sys.argv[2])
random.seed(17)

# server -> container -> service -> celler (celletypene finnes i CellScaffold/CellProtocol/Palazzo; tallene gjør ikke)
topo = {
    "Vert (staging)": {
        "cellscaffold-web": {"CellScaffold": [
            "ChatCell", "ConversationCell", "PerspectiveCell", "AIGatewayCell", "EntityAnchorCell",
            "ConfigurationCatalogCell", "EntityCellGraphCell", "ContactInboxCell", "PaymentGateCell",
            "DocumentCell", "ListsCell", "MeetingCell"]},
        "palazzo-app": {"PalazzoScaffold": [
            "PalazzoHouseCell", "ConciergeCell", "MenuCell", "InvitationCell"]},
        "librarian": {"Kallimachos": [
            "CommonsLibrarianCell", "BookCatalogCell", "RAGPromptTransformerCell"]},
    },
    "Mac (agent)": {
        "haven-agentd": {"HAVENAgentD": [
            "CorrespondenceCell", "JobQueueCell", "ScheduledEventCell", "SecretCredentialCell"]},
    },
}
nodes, edges = [], []
cells = []
for server, conts in topo.items():
    for cont, svcs in conts.items():
        for svc, names in svcs.items():
            for nm in names:
                state = random.choice(["active", "active", "active", "registeredPersistent"])
                nid = f"cell:{svc}:{nm}"
                rate_in = round(random.uniform(0.2, 40), 1) if state == "active" else 0.0
                rate_out = round(rate_in * random.uniform(0.3, 1.2), 1)
                n = {"id": nid, "kind": "cell", "label": nm, "visibility": "private",
                     "domain": svc, "sourceRef": "syntetisk",
                     "x": {"server": server, "container": cont, "service": svc, "runtimeState": state,
                           "stats": {"flowInPerSec": rate_in, "flowOutPerSec": rate_out,
                                     "getPerMin": random.randint(0, 120) if state == "active" else 0,
                                     "setPerMin": random.randint(0, 30) if state == "active" else 0},
                           "themes": []}}
                nodes.append(n)
                cells.append(n)

themes = {
    "Korrespondanse": ["CorrespondenceCell", "ContactInboxCell", "ChatCell", "ConversationCell"],
    "Formål og perspektiv": ["PerspectiveCell", "ConciergeCell", "CommonsLibrarianCell"],
    "Modeller": ["AIGatewayCell", "RAGPromptTransformerCell", "SecretCredentialCell"],
}
for n in cells:
    for t, members in themes.items():
        if n["label"] in members:
            n["x"]["themes"].append(t)

byname = {n["label"]: n["id"] for n in cells}
def e(a, b, kind):
    edges.append({"id": f"edge:{len(edges)}", "fromNodeID": byname[a], "toNodeID": byname[b],
                  "kind": kind, "scope": "syntetisk", "confidence": 1.0,
                  "x": {"packetsPerSec": round(random.uniform(0.5, 6), 1)}})
for a, b in [("ChatCell", "ConversationCell"), ("ConversationCell", "PerspectiveCell"),
             ("PerspectiveCell", "AIGatewayCell"), ("CommonsLibrarianCell", "RAGPromptTransformerCell"),
             ("RAGPromptTransformerCell", "AIGatewayCell"), ("ConciergeCell", "MenuCell"),
             ("PalazzoHouseCell", "ConciergeCell"), ("CorrespondenceCell", "ContactInboxCell"),
             ("JobQueueCell", "ScheduledEventCell"), ("BookCatalogCell", "CommonsLibrarianCell"),
             ("DocumentCell", "ListsCell"), ("ConciergeCell", "PerspectiveCell")]:
    e(a, b, "absorb")
for a, b in [("EntityCellGraphCell", "EntityAnchorCell"), ("ConfigurationCatalogCell", "EntityCellGraphCell"),
             ("PaymentGateCell", "AIGatewayCell"), ("MeetingCell", "ConversationCell"),
             ("InvitationCell", "PalazzoHouseCell"), ("SecretCredentialCell", "CorrespondenceCell"),
             ("CorrespondenceCell", "ConversationCell")]:
    e(a, b, "attach")

# To anonyme identiteter og to robotpersonaer (navn bare med samtykke; her: Losen sier ja, Lille Robot ikke spurt)
idents = [
    {"id": "identity:anon-1", "label": None, "persona": None},
    {"id": "identity:anon-2", "label": None, "persona": None},
    {"id": "identity:persona-losen", "label": "Losen", "persona": {"consent": True}},
    {"id": "identity:persona-2", "label": None, "persona": {"consent": False}},
]
for i in idents:
    nodes.append({"id": i["id"], "kind": "identity", "label": i["label"], "visibility": "hidden",
                  "sourceRef": "syntetisk", "x": {"persona": i["persona"]}})
for iid, cell in [("identity:anon-1", "ChatCell"), ("identity:anon-1", "DocumentCell"),
                  ("identity:anon-2", "PalazzoHouseCell"), ("identity:persona-losen", "CorrespondenceCell"),
                  ("identity:persona-losen", "JobQueueCell"), ("identity:persona-2", "CommonsLibrarianCell")]:
    edges.append({"id": f"edge:{len(edges)}", "fromNodeID": iid, "toNodeID": byname[cell],
                  "kind": "ownsCell", "scope": "syntetisk", "confidence": 1.0, "x": {"display": "identity"}})

(out / "syntetisk-graf.json").write_text(json.dumps({"schemaNote": "CellAccessGraphContract + x-felt (forslag)", "synthetic": True, "nodes": nodes, "edges": edges}, ensure_ascii=False, indent=1))

kb = json.loads((cpd / "Book/haven_purpose_knowledge_base_v0.json").read_text())
ns = kb["nodes"]
kids = {}
for n in ns:
    kids.setdefault(n.get("parentRef"), []).append(n)
sel = []
root = [n for n in ns if n["purposeRef"] == "purpose://root"][0]
sel.append({"ref": root["purposeRef"], "title": root["title"], "parent": None, "depth": 0})
for c in kids.get("purpose://root", []):
    sel.append({"ref": c["purposeRef"], "title": c["title"], "parent": root["purposeRef"], "depth": 1})
    for g in kids.get(c["purposeRef"], [])[:6]:
        sel.append({"ref": g["purposeRef"], "title": g["title"], "parent": c["purposeRef"], "depth": 2})
(out / "book23-utvalg.json").write_text(json.dumps({"source": "Book/haven_purpose_knowledge_base_v0.json", "nodesTotal": len(ns), "selected": sel}, ensure_ascii=False, indent=1))
print(len(nodes), "noder", len(edges), "kanter;", len(sel), "formål av", len(ns))
