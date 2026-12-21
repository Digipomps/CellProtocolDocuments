#!/usr/bin/env python3
"""Lager kandidatskjelett og eksempeltilstand for G1-GUI.

Samtaleflaten er IKKE tegnet på nytt: elementene er hentet fra det staging (CellScaffold 6fd91a86)
sendte til en teststudent 2026-12-20 (fila gis som argument), og bare omtale-delene er lagt til.
Posten («Personer og grupper») er et nytt kandidatskjelett; den flaten finnes ikke i dag.
Kjør: python3 gen_skeleton.py <fanget bootstrap-json fra staging>
"""
import copy, json, os, sys
HER = os.path.dirname(os.path.abspath(__file__)); UT = os.path.join(HER, "..", "..", "skeleton")
fanget = json.load(open(sys.argv[1]))
rute = fanget["configuration"]["skeleton"]["VStack"]["elements"][2]["HStack"]["elements"][1]["VStack"]["elements"][0]["VStack"]["elements"]
tittel, folk, tidslinje, felt, sendrad, tilkoblet = (copy.deepcopy(rute[i]) for i in (0, 1, 5, 6, 7, 8))

SEK = {"foregroundColor": "#475569", "fontSize": 14, "styleRole": "secondary-text"}
HVIT = {"background": "#FFFFFF", "borderColor": "#CBD5E1", "foregroundColor": "#334155", "borderWidth": 1, "cornerRadius": 6}
BLAA = {"background": "#1D4ED8", "cornerRadius": 6, "foregroundColor": "#FFFFFF"}
KORT = {"background": "#FFFFFF", "borderColor": "#D7DCE2", "borderWidth": 1, "foregroundColor": "#172033", "padding": 14, "cornerRadius": 8}
def tekst(k=None, t=None, m=SEK): return {"Text": dict({"modifiers": m}, **({"keypath": k} if k else {"text": t}))}
def knapp(handling, m=HVIT, label=None): return {"Button": dict({"keypath": handling, "modifiers": m, "payloadKeypath": "payload"}, **({"label": label} if label else {"label": "Velg", "labelKeypath": "cellLabel"}))}

# Nytt 1: forslag under skrivefeltet når brukeren har skrevet @. Tom liste = ingenting vises.
forslag = {"List": {"keypath": "chatHub.state.composer.mentionChoices", "elements": [], "flowElementSkeleton": {"VStack": {"spacing": 6, "modifiers": KORT, "elements": [
    tekst("heading", m={"foregroundColor": "#172033", "fontWeight": "semibold", "fontSize": 15}), tekst("hint"),
    {"List": {"keypath": "options", "elements": [], "flowElementSkeleton": {"VStack": {"elements": [knapp("chatHub.conversation.mention.choose")]}}}}]}}}}
TYPER = (("Person", {"kind": "person"}), ("Gruppe", {"kind": "group"}), ("Organisasjon", {"kind": "group", "subkind": "organization"}), ("Selskap", {"kind": "group", "subkind": "company"}))
def typerad(handling):  # to og to, så raden får plass på en telefon (fire i bredden ble klippet ved 390 px)
    return {"VStack": {"spacing": 8, "elements": [{"HStack": {"spacing": 8, "elements": [{"Button": {"keypath": handling, "label": n, "payload": p, "modifiers": HVIT}} for n, p in par]}} for par in (TYPER[:2], TYPER[2:])]}}
typevalg = {"List": {"keypath": "chatHub.state.composer.mentionKindChoice", "elements": [], "flowElementSkeleton": {"VStack": {"spacing": 6, "modifiers": KORT, "elements": [
    tekst("heading", m={"foregroundColor": "#172033", "fontWeight": "semibold", "fontSize": 15}), tekst("hint"), typerad("chatHub.conversation.mention.setKind")]}}}}
# Nytt 2: under en melding. «Lagret hos deg» for den som nevnte, spørsmål for den som ser omtalen.
lagret = {"List": {"keypath": "mentionSaved", "elements": [], "flowElementSkeleton": {"VStack": {"spacing": 4, "elements": [
    tekst("text"), knapp("chatHub.conversation.mention.open", label="Åpne posten")]}}}}
spoer = {"List": {"keypath": "mentionOffers", "elements": [], "flowElementSkeleton": {"VStack": {"spacing": 6, "modifiers": dict(KORT, padding=10), "elements": [
    tekst("question", m={"foregroundColor": "#172033", "fontSize": 15}), tekst("hint"),
    {"HStack": {"spacing": 8, "elements": [dict(knapp("chatHub.conversation.mention.save", BLAA, "Ja, lagre hos meg")), knapp("chatHub.conversation.mention.dismiss", label="Nei")]}}]}}}}
boble = next(e for e in tidslinje["List"]["flowElementSkeleton"]["VStack"]["elements"] if e.get("VStack", {}).get("modifiers", {}).get("styleRole") == "conversation-bubble")
boble["VStack"]["elements"] += [lagret, spoer]
samtale = {"VStack": {"spacing": 10, "modifiers": {"padding": 16, "background": "#FFFFFF", "cornerRadius": 12}, "elements": [tittel, folk, tidslinje, felt, forslag, typevalg, sendrad, tilkoblet]}}

# Nytt 3: posten. Liste over det som er lagret, og én åpen post med rett og slett.
post = {"VStack": {"spacing": 12, "modifiers": {"padding": 16, "background": "#FFFFFF", "cornerRadius": 12}, "elements": [
    tekst(t="Personer og grupper", m={"foregroundColor": "#172033", "fontWeight": "semibold", "fontSize": 22}),
    tekst(t="Dette er dine egne notater om hvem som er nevnt. Bare du ser dem. De som står her, får ikke beskjed."),
    tekst("entities.emptyText"),
    {"List": {"keypath": "entities.rows", "elements": [], "flowElementSkeleton": {"VStack": {"spacing": 2, "elements": [
        knapp("entities.open"), tekst("summary")]}}}},
    {"List": {"keypath": "entities.selected", "elements": [], "flowElementSkeleton": {"VStack": {"spacing": 8, "modifiers": KORT, "elements": [
        tekst("title", m={"foregroundColor": "#172033", "fontWeight": "semibold", "fontSize": 18}),
        tekst(t="Navn"),
        {"TextField": {"sourceKeypath": "name", "targetKeypath": "entities.draft.name", "placeholder": "Navn", "modifiers": {"borderWidth": 1, "borderColor": "#D7DCE2", "cornerRadius": 6, "padding": 8, "background": "#FFFFFF", "foregroundColor": "#172033"}}},
        tekst("kindNow", m={"foregroundColor": "#172033", "fontSize": 15}), tekst(t="Bytt type"), typerad("entities.draft.kind"),
        tekst(t="Nevnt her"),
        {"List": {"keypath": "sources", "elements": [], "flowElementSkeleton": {"VStack": {"spacing": 2, "elements": [tekst("where", m={"foregroundColor": "#172033", "fontSize": 15}), tekst("when")]}}}},
        {"HStack": {"spacing": 8, "elements": [dict(knapp("entities.save", BLAA, "Lagre endring")), knapp("entities.delete", dict(HVIT, foregroundColor="#B91C1C", borderColor="#F87171"), "Slett posten")]}},
        tekst(t="En slettet post kommer ikke tilbake av gamle meldinger. Den lages på nytt bare hvis noen nevnes igjen.")]}}}}]}}

def bare_vstack(e):
    """Rendereren krever at radmalen i en List er en VStack; pakk inn HStack-maler."""
    if isinstance(e, dict):
        for k, v in list(e.items()):
            if k == "flowElementSkeleton" and "VStack" not in v: e[k] = {"VStack": {"elements": [v]}}
            bare_vstack(e[k])
    elif isinstance(e, list):
        for v in e: bare_vstack(v)
bare_vstack(samtale); bare_vstack(post)

def lagre(navn, innhold): json.dump(innhold, open(os.path.join(UT, navn), "w"), ensure_ascii=False, indent=1, sort_keys=True); open(os.path.join(UT, navn), "a").write("\n")
lagre("samtale-omtale.cellconfiguration.json", {"name": "Samtaler (kandidat: omtale)", "skeleton": samtale})
lagre("entitet-post.cellconfiguration.json", {"name": "Personer og grupper (kandidat)", "skeleton": post})

GR, BL = "#F1F5F9", "#DBEAFE"
def melding(hvem, kl, tekst_, mine=False, **mer): return dict({"kind": "message", "author": hvem, "time": kl, "body": tekst_, "mine": mine, "statusText": "Levert" if mine else "", "align": "trailing" if mine else "leading", "bubble": BL if mine else GR, "tableOffers": [], "mentionSaved": [], "mentionOffers": []}, **mer)
DAG = {"kind": "day", "label": "I dag"}
def samtaletilstand(tidslinje_, utkast="", valg=(), type_=()):
    return {"chatHub": {"state": {"conversation": {"title": "Samtale med Mastergruppa", "people": "Med Stud A, Stud C, deg", "timeline": tidslinje_, "hasFailed": False,
        "canCreateJoinLink": False, "connection": {"visible": True, "label": "Tilkoblet", "color": "#16A34A"}}, "composer": {"body": utkast, "mentionChoices": list(valg), "mentionKindChoice": list(type_)}}}}
def valg(tekst_, **p): return {"cellLabel": tekst_, "payload": p}
forste = melding("Stud A", "10:38", "Hvem spør vi om veiledning?")
tilstander = {
 "omtale-velg": samtaletilstand([DAG, forste], "Jeg foreslår @", [{"heading": "Hvem vil du nevne?", "hint": "Velg en deltaker, eller skriv et navn etter @.", "options": [
     valg("Stud A · deltaker", ref="deltaker", name="Stud A"), valg("Stud C · deltaker", ref="deltaker", name="Stud C")]}]),
 "omtale-ny": samtaletilstand([DAG, forste], "Jeg foreslår @Kari Nordmann, og @Sintef", type_=[{"heading": "«Sintef» er ikke en deltaker. Hva er det?", "hint": "Du velger selv. HAVEN gjetter ikke på navn i teksten. Organisasjon og selskap lagres som gruppe."}]),
 "omtale-sendt": samtaletilstand([DAG, forste, melding("Deg", "10:41", "Jeg foreslår @Kari Nordmann, og @Sintef gir oss data.", True, mentionSaved=[
     {"text": "Lagret hos deg: Kari Nordmann (person)", "payload": {"entity": "kari"}}, {"text": "Lagret hos deg: Sintef (gruppe: organisasjon)", "payload": {"entity": "sintef"}}])]),
 "lagre": samtaletilstand([DAG, melding("Stud B", "10:41", "Jeg foreslår @Kari Nordmann, og @Sintef gir oss data.", mentionOffers=[
     {"question": "Stud B nevnte Kari Nordmann (person). Vil du lagre posten hos deg?", "hint": "Lagres bare hos deg. Stud B og Kari Nordmann får ikke vite hva du svarer.", "payload": {"entity": "kari"}},
     {"question": "Stud B nevnte Sintef (gruppe: organisasjon). Vil du lagre posten hos deg?", "hint": "Lagres bare hos deg.", "payload": {"entity": "sintef"}}])]),
}
tilstander["entitet-post"] = {"entities": {"emptyText": "", "rows": [
    {"cellLabel": "Kari Nordmann", "payload": {"entity": "kari"}, "summary": "Person. Nevnt 1 gang, sist i dag 10:41."},
    {"cellLabel": "Sintef", "payload": {"entity": "sintef"}, "summary": "Gruppe: organisasjon. Nevnt 2 ganger, sist i dag 11:05."}],
  "selected": [{"title": "Sintef", "name": "Sintef", "kindNow": "Type: gruppe, organisasjon", "payload": {"entity": "sintef"},
    "sources": [{"where": "Samtale med Mastergruppa, nevnt av deg", "when": "20.12.2026 kl. 10:41"}, {"where": "Samtale med Mastergruppa, nevnt av Stud A", "when": "20.12.2026 kl. 11:05"}]}]}}
tilstander["entitet-tom"] = {"entities": {"emptyText": "Ingen er lagret ennå. Skriv @ og et navn i en samtale for å nevne noen.", "rows": [], "selected": []}}
for n, t in tilstander.items(): lagre(f"state-{n}.json", t)
lagre("manifest.json", [["samtale-omtale", n] for n in ("omtale-velg", "omtale-ny", "omtale-sendt", "lagre")] + [["entitet-post", "entitet-post"], ["entitet-post", "entitet-tom"]])
print("skrev", len(tilstander), "tilstander")
