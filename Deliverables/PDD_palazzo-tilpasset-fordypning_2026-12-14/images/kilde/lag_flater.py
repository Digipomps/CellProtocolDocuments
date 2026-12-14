#!/usr/bin/env python3
"""Lager kandidat-skjeletter og eksempeltilstander for G1-GUI (PDD_palazzo-tilpasset-fordypning).
Tilstandene regnes fra husets ekte artikkelfrø (artikler_v1.json, PZ origin/main) og eksempelgjestens
innstillinger, slik at rekkefølge og antall skjulte artikler i bildene kommer fra samme regel som skal bygges.
Skjelettene bruker bare elementer palazzo-visitt.js tegner i dag: Section, VStack, HStack, Text, Divider,
Button (med actionID), List (keypath + flowElementSkeleton, «Åpne» ved selectionValueKeypath), Text+TextField-par.
Stdlib alene."""
import json, os
HER = os.path.dirname(os.path.abspath(__file__))
UT_SKJ = os.path.join(HER, "..", "..", "skeleton")
UT_FLATER = os.path.join(HER, "flater")
os.makedirs(UT_SKJ, exist_ok=True); os.makedirs(UT_FLATER, exist_ok=True)
ART = json.load(open(os.path.join(HER, "artikler_v1.json")))["articles"]

NIVAA = {"nytt": "Nytt for meg", "grunnleggende": "Kan det grunnleggende", "detaljer": "Vil ha detaljer"}
EMNER = [("sicilia", "Sicilia"), ("mat", "Maten"), ("vin", "Vinen"), ("kultur", "Kulturen")]

def emne_for(a):
    return "vin" if "vin" in a["proposedTags"] else "mat"

def lead(a):
    return a["body"].split(". ")[0].rstrip(".") + "."

def T(text=None, keypath=None):
    b = {}
    if text is not None: b["text"] = text
    if keypath is not None: b["keypath"] = keypath
    return {"Text": b}

def B(label, action):
    return {"Button": {"label": label, "keypath": action, "actionID": "a:" + action}}

def section(title, content):
    return {"Section": {"header": {"Text": {"text": title}}, "content": content}}

# ---------- Dine innstillinger ----------
def innstillinger_skjelett():
    interesse_rad = {"HStack": {"elements": [T(keypath="label"),
        B("Flytt til «unngå»", "entity.settings.interest.toAvoid"), B("Fjern", "entity.settings.interest.remove")]}}
    unngaa_rad = {"HStack": {"elements": [T(keypath="label"), B("Fjern", "entity.settings.avoid.remove")]}}
    nivaa_rad = {"VStack": {"elements": [T(keypath="line"), {"HStack": {"elements": [
        B("Nytt for meg", "entity.settings.level.nytt"),
        B("Kan det grunnleggende", "entity.settings.level.grunnleggende"),
        B("Vil ha detaljer", "entity.settings.level.detaljer")]}}]}}
    return section("Dine innstillinger", [
        T("Dette har du selv sagt til Palazzo. Det ligger i din egen entitet, og bare du kan endre det. «Fra Sicilia» følger det."),
        T("Du liker"),
        {"List": {"keypath": "entity.settings.interests", "flowElementSkeleton": interesse_rad}},
        T("Legg til noe du liker"),
        {"TextField": {"placeholder": "For eksempel en drue, en by eller en rett", "submitLabel": "Legg til",
                        "targetKeypath": "entity.settings.interest.add", "actionID": "a:entity.settings.interest.add"}},
        T("Du vil unngå"),
        {"List": {"keypath": "entity.settings.avoid", "flowElementSkeleton": unngaa_rad}},
        T("Hvor mye du kan"),
        {"List": {"keypath": "entity.settings.levels", "flowElementSkeleton": nivaa_rad,
                  "rowSkeletons": "__NIVAA_RADER__"}},
    ])

def nivaa_rader(nivaa):
    rader = []
    for key, _ in EMNER:
        valgt = nivaa.get(key)
        knapper = [B(("Sett: " if valgt else "") + navn, f"entity.settings.level.{k}") for k, navn in NIVAA.items() if k != valgt]
        rader.append({"VStack": {"elements": [T(keypath="line"), {"HStack": {"elements": knapper}}]}})
    return rader

def med_nivaa(skj, nivaa):
    c = skj["Section"]["content"]
    c[-1]["List"]["rowSkeletons"] = nivaa_rader(nivaa)
    return skj

def innstillinger_state(interesser, unngaa, nivaa):
    tom = [{"label": "Du har ikke lagt til noe ennå."}]
    def rader(xs): return [{"label": x} for x in xs] if xs else None
    levels = []
    for key, navn in EMNER:
        v = nivaa.get(key)
        levels.append({"line": f"{navn}: " + (NIVAA[v] if v else "ikke satt") + ""})
    return {"entity": {"settings": {
        "interests": rader(interesser) or tom,
        "avoid": rader(unngaa) or [{"label": "Ingenting."}],
        "levels": levels}}}

# Tom-tilstanden: cellen gir én rad med en kort linje, ingen knapper (rad-mal uten knapper).
def innstillinger_tom_skjelett():
    s = innstillinger_skjelett()
    c = s["Section"]["content"]
    c[2]["List"]["flowElementSkeleton"] = T(keypath="label")
    c[6]["List"]["flowElementSkeleton"] = T(keypath="label")
    return s

# ---------- Fra Sicilia ----------
def sicilia_skjelett(med_tilpasning):
    rad = {"VStack": {"elements": [T(keypath="title"), T(keypath="lead"), T(keypath="region")]
                      + ([T(keypath="why")] if med_tilpasning else [])}}
    content = [T(keypath="guest.sicilia.intro")]
    if med_tilpasning:
        content.append({"List": {"keypath": "guest.sicilia.hidden", "flowElementSkeleton": {"VStack": {"elements": [
            T(keypath="line"), B("Vis dem likevel", "guest.sicilia.showHidden")]}}}})
    content.append({"List": {"keypath": "guest.sicilia.articles", "flowElementSkeleton": rad,
                              "selectionValueKeypath": "id", "actionID": "a:guest.article.open"}})
    return section("Fra Sicilia", content)

def sicilia_state(interesser, unngaa):
    vis, skjult = [], []
    for a in ART:
        tags = set(a["proposedTags"])
        if tags & set(unngaa): skjult.append(a); continue
        treff = [t for t in a["proposedTags"] if t in interesser]
        vis.append((-len(treff), ART.index(a), a, treff))
    vis.sort(key=lambda x: (x[0], x[1]))
    rows = []
    for _, _, a, treff in vis:
        r = {"id": a["id"], "title": a["title"], "lead": lead(a), "region": a["region"]}
        if interesser:
            r["why"] = ("Passer fordi du liker " + ", ".join(treff) + ".") if treff else "Ny for deg."
        rows.append(r)
    st = {"guest": {"sicilia": {"articles": rows}}}
    if interesser or unngaa:
        st["guest"]["sicilia"]["intro"] = "Små tekster om øya og maten, sortert etter det du liker."
        if skjult:
            hvorfor = sorted({t for a in skjult for t in a["proposedTags"] if t in unngaa})
            st["guest"]["sicilia"]["hidden"] = [{"line": f"{len(skjult)} artikler er skjult fordi du vil unngå " + ", ".join(hvorfor) + "."}]
        else:
            st["guest"]["sicilia"]["hidden"] = []
    else:
        st["guest"]["sicilia"]["intro"] = "Små tekster om øya og maten. Det du gjør med dem — lagrer, vil smake, ikke for meg — blir liggende hos deg."
    return st, [a["id"] for a in skjult]

# ---------- Artikkel med fordypning ----------
def artikkel_skjelett(modus):
    el = [T(keypath="article.region"), T(keypath="article.title"), T(keypath="article.body"),
          T(keypath="article.originLabel"), {"Divider": {}}, T("Mer om dette")]
    if modus == "fordypning":
        el += [T(keypath="article.levelLine"),
               {"List": {"keypath": "article.deeper", "flowElementSkeleton": {"VStack": {"elements": [
                   T(keypath="excerpt"), T(keypath="credit")]}}}}]
    elif modus == "knapp":
        el += [T(keypath="article.levelLine"), B("Jeg kan dette, vis mer", "entity.settings.level.grunnleggendeFraArtikkel")]
    elif modus == "ingen-treff":
        el += [T(keypath="article.levelLine"), T(keypath="article.noHit")]
    el += [{"Divider": {}}, T("Hva gjør du med dette?"),
           {"HStack": {"elements": [B("Vil smake", "entity.article.react.wantToTaste"),
                                    B("Lagre", "entity.article.react.save"),
                                    B("Ikke for meg", "entity.article.react.notForMe")]}}]
    return {"VStack": {"elements": el}}

def artikkel_state(aid, modus, nivaa_tekst):
    a = next(x for x in ART if x["id"] == aid)
    st = {"article": {"region": a["region"], "title": a["title"], "body": a["body"],
                      "originLabel": "Husets tekst. Grunnlag: " + a["origin"],
                      "levelLine": nivaa_tekst}}
    if modus == "fordypning":
        st["article"]["deeper"] = [
            {"excerpt": "[Eksempeltekst, ikke hentet] Et kort ordrett utdrag om Etna DOC: når appellasjonen ble opprettet, hvilke kommuner den dekker, og kravene til druer og høyde.",
             "credit": "Kilde: «Etna (vino)», Wikipedia-bidragsytere · CC BY-SA 4.0 · it.wikipedia.org/wiki/Etna_(vino) · hentet <dato>"},
            {"excerpt": "[Eksempeltekst, ikke hentet] Et kort ordrett utdrag om nerello mascalese: opphav, hvordan druen oppfører seg i vulkansk jord, og hva den gir i glasset.",
             "credit": "Kilde: «Nerello Mascalese», Wikipedia-bidragsytere · CC BY-SA 4.0 · en.wikipedia.org/wiki/Nerello_Mascalese · hentet <dato>"}]
    if modus == "ingen-treff":
        st["article"]["noHit"] = "Palazzo har ikke mer om dette ennå. Vi viser ikke tekst vi ikke har en kilde for."
    return st

def skriv(navn, tittel, skjelett, state, aksjoner_forventet):
    conf = {"generation": "g-eksempel", "configuration": {"name": tittel, "skeleton": skjelett}, "state": state}
    json.dump(conf, open(os.path.join(UT_FLATER, navn + ".json"), "w"), ensure_ascii=False, indent=1)
    json.dump({"name": tittel, "skeleton": skjelett}, open(os.path.join(UT_SKJ, navn + ".json"), "w"), ensure_ascii=False, indent=1)
    return {"flate": navn, "forventede_handlinger": aksjoner_forventet}

GJEST_INTERESSER = ["vin", "etna", "pistasj"]
GJEST_UNNGAA = ["fritert"]
GJEST_NIVAA = {"vin": "grunnleggende", "mat": "nytt"}

manifest = []
manifest.append(skriv("innstillinger-tom", "Mitt besøk",
    {"VStack": {"elements": [med_nivaa(innstillinger_tom_skjelett(), {})]}}, innstillinger_state([], [], {}), []))
manifest.append(skriv("innstillinger-fylt", "Mitt besøk",
    {"VStack": {"elements": [med_nivaa(innstillinger_skjelett(), GJEST_NIVAA)]}}, innstillinger_state(GJEST_INTERESSER, GJEST_UNNGAA, GJEST_NIVAA), []))
s0, _ = sicilia_state([], [])
manifest.append(skriv("sicilia-standard", "Mitt besøk", {"VStack": {"elements": [sicilia_skjelett(False)]}}, s0, []))
s1, skjult = sicilia_state(GJEST_INTERESSER, GJEST_UNNGAA)
manifest.append(skriv("sicilia-tilpasset", "Mitt besøk", {"VStack": {"elements": [sicilia_skjelett(True)]}}, s1, []))
manifest.append(skriv("artikkel-fordypning", "Etna-vin", artikkel_skjelett("fordypning"),
    artikkel_state("art-etna-vin", "fordypning", "Du har sagt at du kan det grunnleggende om vin. Her er mer, med kilde:"), []))
manifest.append(skriv("artikkel-vis-mer", "Granita", artikkel_skjelett("knapp"),
    artikkel_state("art-granita", "knapp", "Du har sagt at maten er ny for deg. Kan du det grunnleggende, får du mer her."), []))
manifest.append(skriv("artikkel-ingen-treff", "Pasta con le sarde", artikkel_skjelett("ingen-treff"),
    artikkel_state("art-pasta-con-le-sarde", "ingen-treff", "Du har sagt at du vil ha detaljer om maten."), []))
json.dump({"skjulte_i_tilpasset": skjult, "rekkefolge_tilpasset": [r["id"] for r in s1["guest"]["sicilia"]["articles"]],
           "flater": manifest}, open(os.path.join(UT_FLATER, "manifest.json"), "w"), ensure_ascii=False, indent=1)
print("skjult:", skjult)
print("rekkefølge:", [r["id"] for r in s1["guest"]["sicilia"]["articles"]])

# ---------- Iterasjon 2 (Kjetil 14.12 22:11Z): huset spør ved første tilknytning ----------
def samtykke_skjelett():
    return {"VStack": {"elements": [
        T("Palazzo Communale ber om innsyn"),
        T(keypath="request.purpose"),
        {"VStack": {"elements": [T("• Interessene du har delt"), T("• Det du vil unngå"),
                                 T("• Hvor mye du kan om Sicilia, maten, vinen og kulturen")]}},
        T(keypath="request.condition"),
        T(keypath="request.validity"),
        {"HStack": {"elements": [B("Godkjenn denne gangen", "entity.consent.decide.once"),
                                 B("Godkjenn alltid", "entity.consent.decide.always"),
                                 B("Avslå", "entity.consent.decide.decline")]}}]}}

def delt_skjelett():
    rad = {"VStack": {"elements": [T(keypath="signalTitle"), T(keypath="explanation"), T(keypath="grantsLabel"),
                                   T(keypath="issuedAtLabel"), B("Trekk tilbake", "entity.match.revoke")]}}
    return {"VStack": {"elements": [section("Delt med Palazzo", [
        T("Dette er alt Palazzo har fått fra deg gjennom treff. Hver linje er signert av deg og kan trekkes tilbake."),
        {"List": {"keypath": "entity.shared", "flowElementSkeleton": rad}}])]}}

manifest2 = []
manifest2.append(skriv("samtykke-foerste-gang", "Palazzo samtykke", samtykke_skjelett(), {"request": {
    "purpose": "Når du kobler deg til Palazzo første gang: får huset lese det du selv har sagt om smak og hvor mye du kan, så kelneren og samtalen kan møte deg der du er?",
    "condition": "Bare mens du er innlogget hos Palazzo eller er her i huset.",
    "validity": "Gyldig i 1 dag(er) om du godkjenner denne gangen. Du kan trekke tilbake når som helst."}}, []))
manifest2.append(skriv("delt-med-palazzo-innstillinger", "Mitt besøk", delt_skjelett(), {"entity": {"shared": [
    {"signalTitle": "Dine innstillinger for Palazzo",
     "explanation": "Liker: vin, etna, pistasj · Unngår: fritert · Vinen: kan det grunnleggende · Maten: nytt for meg",
     "grantsLabel": "Huset kan lese dette bare mens du er innlogget hos Palazzo eller er her i huset.",
     "issuedAtLabel": "Godkjent alltid · [eksempeldato]"}]}}, []))
m = json.load(open(os.path.join(UT_FLATER, "manifest.json")))
m["flater"] = [f for f in m["flater"] if f["flate"] not in {"samtykke-foerste-gang", "delt-med-palazzo-innstillinger"}] + manifest2
json.dump(m, open(os.path.join(UT_FLATER, "manifest.json"), "w"), ensure_ascii=False, indent=1)
