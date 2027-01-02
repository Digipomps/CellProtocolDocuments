#!/usr/bin/env python3
"""Lager kandidaten til flaten «Dette kan HAVEN bli» og eksempeltilstandene.

Tekst og tall kommer fra ../bibliotek/uloste_formaal_v0.json. Cellen finnes ikke ennå:
tilstandene her er kontrakten den skal levere på uloste.state. Cellen avgjør hvilke
rader som finnes, derfor har flaten ingen synlighetsregler.
"""
import collections, json, pathlib
HER = pathlib.Path(__file__).parent
BIB = json.loads((HER.parent / "bibliotek/uloste_formaal_v0.json").read_text())
INK, RUST, SAND, PAPIR, HVIT, GRAA, LINJE = "#1A1A17", "#B94E37", "#EBDCAA", "#F4F3EE", "#FFFFFF", "#55534B", "#CFCDC2"
NIVAA = {"bygg": (INK, HVIT), "kobling": (RUST, HVIT), "forskning": (SAND, INK)}
S = "uloste.state."

# ---- skjelett ----
def el(t, mods=None, **kw):
    if mods: kw["modifiers"] = mods
    return {t: kw}
def tekst(k=None, text=None, size=15, color=INK, **m):
    m = {"fontSize": size, "foregroundColor": color, **m}
    return el("Text", m, **({"keypath": k} if k else {"text": text}))
def v(elements, sp=8, **m): return el("VStack", m, spacing=sp, elements=elements)
def h(elements, sp=8, **m): return el("HStack", m, spacing=sp, elements=elements)
def rader(k, elements, sp=6, rad=0, **m):
    row = {"spacing": sp, "elements": elements}
    return el("List", {"itemSpacing": rad, "rowInsets": dict(top=0, leading=0, bottom=0, trailing=0), **m},
              keypath=k, elements=[], flowElementSkeleton={"VStack": row})
FULL = {"frame": {"maxWidth": "infinity", "alignment": "leading"}}
def knapp(key, label=None, labelKey=None, payload=None, payloadKey=None, **m):
    kw = {"keypath": "uloste." + key, "label": label or ""}
    if labelKey: kw["labelKeypath"] = labelKey
    if payloadKey: kw["payloadKeypath"] = payloadKey
    else: kw["payload"] = True if payload is None else payload
    return el("Button", {"cornerRadius": 6, "padding": 10, "controlStyle": "plain", **m}, **kw)
HOVED = dict(background=RUST, foregroundColor=HVIT, fontWeight="semibold")
FELT = dict(background=HVIT, foregroundColor=INK, borderColor="#8C897D", borderWidth=1, cornerRadius=6)
def ledd(tittel, k): return v([tekst(text=tittel, size=14, fontWeight="semibold"), tekst(k)], 2)
BOKS = dict(background=PAPIR, cornerRadius=6, padding=12)
def sendt(): # Det som sendes, vist før det sendes. «tekst» ligger på toppen av tilstanden: endres en rad mens noen skriver, bygges raden på nytt og feltet mister fokus. «sendes» ligger i raden, fordi appen ikke leter på roten derfra, og gjentar derfor ikke teksten.
    return v([tekst(text="Dette sendes til dem som driver HAVEN", size=14, fontWeight="semibold"), tekst("sendes", size=14)], 4, **BOKS)
def fritekst(ph): return el("TextArea", {**FELT, "minHeight": 72, "accessibilityLabel": ph}, sourceKeypath=S + "tekst", targetKeypath="uloste.settTekst")

detalj = rader("detalj", [v([
    tekst("sammendrag"),
    ledd("Når det er løst", "utfall"), ledd("Slik vet vi at det virker", "signal"),
    ledd("Første steg", "forsteSteg"), ledd("Vi har deler å starte fra", "deler"),
    rader("varsom", [ledd("Vær varsom", "tekst")]),
    rader("sporsmaal", [tekst("tekst", size=16, fontWeight="semibold")]),
    rader("bidrag", [knapp("bidrag", labelKey="label", payloadKey="payload", foregroundColorKeypath="fg", backgroundKeypath="bg",
          background=HVIT, borderColor="#8C897D", borderWidth=1, hAlignment="leading", multilineTextAlignment="leading", fontSize=15, maxWidthInfinity=True)], rad=6),
    rader("klar", [v([tekst(text="Vil du legge til noe?", size=14, fontWeight="semibold"), fritekst("Vil du legge til noe?"), sendt(), h([knapp("send", "Bli med på dette", payloadKey="payload", **HOVED)], 8)], 10)]),
    rader("feil", [v([tekst("tittel", fontWeight="semibold"), tekst("tekst", size=14)], 4, background="#FBE9E4", borderColor=RUST, borderWidth=1, cornerRadius=6, padding=12)]),
    rader("kvittering", [v([tekst("tittel", size=16, fontWeight="semibold"), tekst("tekst")], 4, background="#E4EFE6", borderColor="#2F6B3F", borderWidth=1, cornerRadius=6, padding=12)]),
], 12, paddingInsets=dict(top=4, leading=16, bottom=18, trailing=8))])

liste = v([
    tekst(S + "listetittel", size=20, fontWeight="bold"),
    rader(S + "rader", [
        el("Button", {"controlStyle": "plain", "padding": 10, "cornerRadius": 0, "background": HVIT, "backgroundKeypath": "bg",
            "foregroundColor": INK, "hAlignment": "leading", "multilineTextAlignment": "leading", "fontSize": 16, "maxWidthInfinity": True},
           keypath="uloste.velg", label="", labelKeypath="tittel", payloadKeypath="payload"),
        h([el("Text", {"fontSize": 12, "foregroundColorKeypath": "merkeFg", "backgroundKeypath": "merkeBg", "cornerRadius": 4,
                       "paddingInsets": dict(top=2, leading=6, bottom=2, trailing=6)}, keypath="nivaa")],
          paddingInsets=dict(top=0, leading=10, bottom=10, trailing=10)),
        detalj, el("Divider")], sp=0),
    rader(S + "melding", [v([rader("feil", [v([tekst("tittel", fontWeight="semibold"), tekst("tekst", size=14)], 4, background="#FBE9E4", borderColor=RUST, borderWidth=1, cornerRadius=6, padding=12)]),
        rader("ok", [v([tekst("tittel", fontWeight="semibold"), tekst("tekst", size=14)], 4, background="#E4EFE6", borderColor="#2F6B3F", borderWidth=1, cornerRadius=6, padding=12)]),
        rader("knapp", [h([knapp("provIgjen", "Prøv igjen", **HOVED)])])], 4)]),
    rader(S + "flere", [h([knapp("visFlere", labelKey="label", background=HVIT, foregroundColor=INK, borderColor="#8C897D", borderWidth=1)])]),
    rader(S + "ingenTreff", [v([tekst("tekst"), tekst(text="Hva skulle HAVEN hjulpet deg med?", size=14, fontWeight="semibold"), fritekst("Hva skulle HAVEN hjulpet deg med?"), sendt(),
        h([knapp("foresla", "Send forslaget", payloadKey="payload", **HOVED)])], 12)]),
], 10, background=HVIT, cornerRadius=8, padding=16, flexGrow=1, minWidth=0)
vegg = v([rader(S + "vegg", [h([
        knapp("velgTema", labelKey="navn", payloadKey="payload", padding=4, background=PAPIR, foregroundColor=INK, backgroundKeypath="bg",
              fontSize=13, width=176, hAlignment="leading", multilineTextAlignment="leading"),
        el("Grid", {"flexGrow": 1, "minWidth": 0, "layoutVariants": [{"minAvailableWidth": 500, "columns": [{"type": "fixed", "value": 28}] * 10}]}, columns=[{"type": "adaptive", "min": 28, "max": 28}], spacing=4, keypath="ruter", elements=[],
           itemSkeleton=el("Button", {"controlStyle": "plain", "padding": 0, "width": 28, "height": 28, "cornerRadius": 4, "fontSize": 1, "lineLimit": 1, "contentClip": True,
               "foregroundColorKeypath": "bg", "backgroundKeypath": "bg", "borderWidth": 0},
               keypath="uloste.velg", label="", labelKeypath="tittel", payloadKeypath="payload")),
    ], 8)], rad=4)], 8, layoutVariants=[{"maxAvailableWidth": 539, "hidden": True}, {"minAvailableWidth": 540, "width": 520}])
# Veggen har ingen fast bredde før bredden er kjent. Appen måler flaten på innholdet, så en fast bredde her gjorde mobilflaten for bred.
skjelett = el("ScrollView", elements=[v([
    tekst(text="Dette kan HAVEN bli", size=30, fontWeight="bold"),
    tekst(S + "ingress", size=16, color=GRAA),
    v([tekst(text="Hva skulle du ønske at HAVEN kunne?", size=14, fontWeight="semibold"),
       el("TextField", {**FELT, "accessibilityLabel": "Hva skulle du ønske at HAVEN kunne?"}, sourceKeypath=S + "sok", targetKeypath="uloste.sok")], 4),
    v([tekst(text="Tema", size=14, fontWeight="semibold"), el("Picker", {**FELT, "accessibilityLabel": "Tema"}, keypath=S + "temaer", elements=[], optionLabelKeypath="navn", selectionValueKeypath="id",
       selectionStateKeypath=S + "valgtTema", selectionActionKeypath="uloste.velgTema", selectionPayloadMode="item_id", allowsEmptySelection=False, placeholder=" ")], 4),
    # Rutenettet ligger i en liste med én rad: appen gir ikke radens data til knapper i et rutenett på roten. Uten minHeight får raden høyde 0 i appen.
    rader(S + "nivaaer", [el("Grid", {"minHeight": 36}, columns=[{"type": "adaptive", "min": 150}], spacing=8, keypath="knapper", elements=[],
       itemSkeleton=knapp("velgNivaa", labelKey="label", payloadKey="payload", background=HVIT, backgroundKeypath="bg", foregroundColorKeypath="fg", borderWidth=1, borderColor="#8C897D", fontSize=14, maxWidthInfinity=True))]),
    h([vegg, liste], 20, vAlignment="top", layoutVariants=[{"maxAvailableWidth": 820, "axis": "vertical"}]),
], 14, background=PAPIR, padding=20)])
konf = {"name": "Dette kan HAVEN bli", "uuid": "7c1f5b1e-5d0a-4f0e-9b5e-2f6a1d3c9e40",
    "description": "Formål HAVEN ikke kan løse ennå. Finn et du bryr deg om, og bli med på å lage det.",
    "discovery": {"sourceCellEndpoint": "cell:///UnsolvedPurposes", "sourceCellName": "UnsolvedPurposesCell", "purpose": "purpose://unsolved-purposes.browse",
        "purposeDescription": "Se hva HAVEN kan bli, og bli med", "interests": ["formål", "bidra", "ønske"], "menuSlots": ["lowerMid"]},
    "cellReferences": [{"endpoint": "cell:///UnsolvedPurposes", "label": "uloste", "subscribeFeed": True, "subscriptions": [], "setKeysAndValues": [{"key": "state"}]}],
    "skeleton": skjelett}

# ---- tilstander ----
NODER, TEMA = BIB["nodes"], BIB["themes"]
antall = collections.Counter(n["realization"]["level"] for n in NODER)
ref = {n["title"]: n["purposeRef"] for n in NODER}
TILLEGG = "Tillegg: det du eventuelt skriver over"
def sendes(r, roller): return "\n".join(["Ønske om mer", "Fra: deg, med navnet ditt", "Formål: " + r["title"], "Jeg vil: " + ", ".join(BIB["roles"][x].lower() for x in roller)] + [TILLEGG])
def rad(n, apen=None):
    z, a = n["realization"], n["purposeRef"]
    bg, fg = NIVAA[z["level"]]
    r = dict(id=a, tittel="▸ " + n["title"], nivaa="Ikke laget. " + BIB["levels"][z["level"]]["label"], merkeBg=bg, merkeFg=fg, bg=HVIT, payload={"purposeRef": a}, detalj=[])
    if apen is not None:
        valgt, kvitt = apen.get("roller", []), apen.get("kvittering")
        d = dict(sammendrag=n["summary"], utfall=n["goal"]["outcome"], signal=n["goal"]["successSignals"][0], forsteSteg=z["firstStep"],
            deler=", ".join(BIB["buildingBlocks"][b]["label"] for b in z["buildingBlocks"]) or "Ingen ennå",
            varsom=[{"tekst": " ".join(BIB["safeguards"][s] for s in z["safeguards"])}] if z["safeguards"] else [],
            sporsmaal=[] if kvitt else [{"tekst": "Hva vil du bidra med?"}],
            bidrag=[] if kvitt else [dict(label=("☑ " if x in valgt else "☐ ") + BIB["roles"][x], bg="#FBE9E4" if x in valgt else HVIT, fg=INK, payload={"purposeRef": a, "role": x}) for x in z["rolesWanted"]],
            klar=[dict(payload={"purposeRef": a}, sendes=sendes(n, valgt))] if valgt and not kvitt else [],
            feil=[dict(tittel="Meldingen ble ikke sendt", tekst="Valgene dine er tatt vare på. Kontroller nettet og trykk en gang til.")] if apen.get("feil") else [],
            kvittering=[dict(tittel="Du er med. Kvittering " + kvitt, tekst="Du finner meldingen og svaret under «Mine meldinger».")] if kvitt else [])
        r["detalj"] = [d]; r["tittel"] = "▾ " + n["title"]
    return r
def tilstand(tema="alle", apen=None, sok="", nivaa="alle", maks=8, **over):
    treff = [n for n in NODER if tema in ("alle", n["realization"]["theme"]) and sok.lower() in n["title"].lower()]
    if apen: treff.sort(key=lambda n: n["title"] != apen["tittel"])
    navn = {t["id"]: t["navn"] for t in TEMA}
    st = dict(ingress=f"Her er {len(NODER)} ting HAVEN ikke kan i dag. Finn en du bryr deg om, og bli med på å få den laget. Vi lover ikke at alt blir noe av.",
        sok=sok, valgtTema={"selected": tema}, temaer=[dict(id="alle", navn="Alle temaer")] + [dict(id=t["id"], navn=t["navn"]) for t in TEMA],
        nivaaer=[dict(knapper=[dict(label=("✓ " if nivaa == "alle" else "") + f"Alle ({len(NODER)})", bg=HVIT, fg=INK, payload={"level": "alle"})] +
            [dict(label=("✓ " if nivaa == k else "") + f"{w['label']} ({antall[k]})", bg=NIVAA[k][0], fg=NIVAA[k][1], payload={"level": k}) for k, w in BIB["levels"].items()])],
        vegg=[dict(id=t["id"], navn=t["navn"], bg="#E2DFD2" if tema == t["id"] else PAPIR, payload={"selected": t["id"]}, ruter=[dict(tittel=n["title"], bg=NIVAA[n["realization"]["level"]][0], payload={"purposeRef": n["purposeRef"]})
            for n in NODER if n["realization"]["theme"] == t["id"]]) for t in TEMA],
        listetittel=f"{navn.get(tema, 'Alle formålene')} ({len(treff)})", rader=[rad(n, apen if apen and n["title"] == apen["tittel"] else None) for n in treff[:maks]],
        flere=[dict(label=f"Vis flere ({len(treff) - maks} igjen)")] if len(treff) > maks else [], ingenTreff=[], melding=[])
    st["tekst"] = (apen or {}).get("tekst", "")
    st.update(over); return {"uloste": {"state": st}}
B = "Forstå brevet fra det offentlige"
ut = {"fylt": tilstand(),
  "apen": tilstand("penger", dict(tittel=B)),
  "bli-med": tilstand("penger", dict(tittel=B, roller=["t"])),
  "kvittering": tilstand("penger", dict(tittel=B, kvittering="MF-0001")),
  "feil-sending": tilstand("penger", dict(tittel=B, roller=["t"], feil=True)),
  "ingen-treff": tilstand(sok="hundelufting", listetittel="Ingen treff", ingenTreff=[dict(tekst="Vi fant ingen formål med «hundelufting». Foreslå det, så kan det bli det neste vi samler folk om.",
      payload={"query": "hundelufting"}, sendes="Ønske om mer\nFra: deg, med navnet ditt\nNytt formål: hundelufting\n" + TILLEGG)]),
  "forslag-sendt": tilstand(sok="hundelufting", listetittel="Takk for forslaget", melding=[dict(feil=[], knapp=[], ok=[dict(tittel="Sendt. Kvittering MF-0002", tekst="Du finner meldingen og svaret under «Mine meldinger».")])]),
  "feil-lasting": tilstand(ingress="Her er ting HAVEN ikke kan i dag. Finn en du bryr deg om, og bli med på å få den laget.", rader=[], flere=[], vegg=[], nivaaer=[], temaer=[dict(id="alle", navn="Alle temaer")], listetittel="Formålene",
      melding=[dict(ok=[], knapp=[{"id": "igjen"}], feil=[dict(tittel="Kunne ikke hente formålene", tekst="Det kan være nettet eller tjeneren. Ingenting av det du har sendt før, er borte.")])])}
(HER / "dette-kan-haven-bli.cellconfiguration.json").write_text(json.dumps(konf, ensure_ascii=False, indent=1))
for k, w in ut.items(): (HER / f"state-{k}.json").write_text(json.dumps(w, ensure_ascii=False, indent=1))
print("ok", len(NODER), dict(antall))
