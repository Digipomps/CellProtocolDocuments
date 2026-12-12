#!/usr/bin/env python3
"""Kandidat-skjeletter og eksempeldata for PDD_palazzo-innlegg-etter-arrangement, skive 1 (G1-GUI).

Fire flater: vertens innlegg (utkast/publisert), arrangementskanalen med festet kort, det åpne innlegget hos gjesten,
og ja/nei til omtale hos den som nevnes. Hjelpere, Palazzo-farger og kanalflaten gjenbrukes fra
PDD_palazzo-arrangementschat_2026-12-08/images/gen_skeleton.py (G1-GUI godkjent 08.12). Den mappen ligger ikke på
CellProtocolDocuments main; sett PDD_ARRCHAT til mappen hvis den ikke står ved siden av denne.
Alle navn, retter og viner er oppdiktet (eksempel).
"""
import json, os, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get("PDD_ARRCHAT") or os.path.join(HERE, "..", "..", "PDD_palazzo-arrangementschat_2026-12-08")
spec = importlib.util.spec_from_file_location("a", os.path.join(SRC, "images", "gen_skeleton.py"))
a = importlib.util.module_from_spec(spec); spec.loader.exec_module(a)
s, h = a.s, a.h
text, when, button, vstack, hstack, rows, note_rows, surface = h.text, h.when, h.button, h.vstack, h.hstack, h.rows, h.note_rows, h.surface
SECONDARY, ACCENT, GREEN, RED_TEXT, CARD = h.SECONDARY, h.ACCENT, h.GREEN, h.RED_TEXT, h.CARD
SP, NARROW, PAD = s.SP, s.NARROW, s.PAD
header, notice, config, msg, base = s.header, s.notice, s.config, s.msg, a.base
OUT = os.path.join(HERE, "..", "skeleton")
EP, CELL = "cell:///PalazzoEventRecap", "PalazzoEventRecapCell (ny celle, ett innlegg per arrangement, eid av huset)"
DIV = {"Divider": {}}


def card(children, **kw):
    return vstack(children, spacing=10, background=CARD, cornerRadius=12, padding=16, styleRole="pz-card", **kw)


def served_row(p, editable):
    left = vstack([text(keypath="name", fontStyle="body", fontWeight="semibold"),
                   text(keypath="detail", fontStyle="callout", foregroundColor=SECONDARY)], spacing=2)
    kids = [left, SP]
    if editable:
        kids.append(button(p + "served.remove", "Fjern", "removePayload", controlStyle="plain", foregroundColor=SECONDARY, fontStyle="callout"))
    return vstack([hstack(kids, paddingInsets=PAD), DIV], spacing=0)


def add_field(p, kind, placeholder):
    return {"TextField": {"targetKeypath": p + "served.add." + kind, "placeholder": placeholder, "modifiers": {"maxWidthInfinity": True}}}


# 1 ── Vertens innlegg: utkast og publisert ──
def host():
    p = "recap."
    edit = card([
        text("Dette ble servert", fontStyle="headline"),
        text("Mat", fontStyle="caption", foregroundColor=SECONDARY),
        rows("food", served_row(p, True)), note_rows("foodEmpty"),
        add_field(p, "food", "Legg til en rett (Enter)"),
        text("Drikke", fontStyle="caption", foregroundColor=SECONDARY),
        rows("drink", served_row(p, True)), note_rows("drinkEmpty"),
        add_field(p, "drink", "Legg til drikke (Enter)"),
        hstack([button(p + "served.fromMenu", "Hent fra kveldens meny", "menuPayload", controlStyle="plain", foregroundColor=ACCENT, fontStyle="callout"), SP]),
        DIV,
        text("Det faglige", fontStyle="headline"),
        {"TextArea": {"sourceKeypath": "summary", "targetKeypath": p + "summary.set",
                      "placeholder": "Hva handlet kvelden om? Skriv det gjestene skal sitte igjen med.", "modifiers": {"maxWidthInfinity": True}}},
        DIV,
        text("Personer som nevnes", fontStyle="headline"),
        text("En person står bare med navn i innlegget når vedkommende har sagt ja til teksten.", fontStyle="callout", foregroundColor=SECONDARY),
        rows("mentions", vstack([hstack([
            vstack([text(keypath="name", fontStyle="body", fontWeight="semibold"),
                    text(keypath="statusText", fontStyle="callout", foregroundColorKeypath="statusColor")], spacing=2), SP,
            button(p + "mention.ask", "Spør", "askPayload", fontStyle="callout", **when("canAsk", True)),
            button(p + "mention.remove", "Fjern", "removePayload", controlStyle="plain", foregroundColor=SECONDARY, fontStyle="callout"),
        ], paddingInsets=PAD), DIV], spacing=0)),
        note_rows("mentionsEmpty"),
        {"TextField": {"targetKeypath": p + "mention.add", "placeholder": "Legg til person (Enter)", "modifiers": {"maxWidthInfinity": True}}},
        DIV,
        text(keypath="publishHint", fontStyle="callout", foregroundColorKeypath="publishHintColor"),
        hstack([button(p + "publish", "Publiser til gjestene", "publishPayload", **when("canPublish", True)),
                button(p + "preview", "Se som gjest", "previewPayload", controlStyle="plain", foregroundColor=ACCENT), SP], spacing=16, layoutVariants=NARROW),
    ])
    done = card([
        text(keypath="publishedText", fontStyle="callout", foregroundColor=GREEN),
        text(keypath="reachText", fontStyle="callout", foregroundColor=SECONDARY),
        hstack([button(p + "open", "Åpne innlegget", "openPayload"),
                button(p + "edit", "Rett innlegget", "editPayload", controlStyle="plain", foregroundColor=ACCENT),
                button(p + "withdraw", "Trekk tilbake", "withdrawPayload", controlStyle="plain", foregroundColor=SECONDARY), SP], spacing=16, layoutVariants=NARROW),
    ])
    return config("Innlegg etter arrangementet", "Fortelle gjestene hva som ble servert og hva kvelden handlet om.", EP, CELL, surface([
        header(p, "Etter Torsdagsklubben"), notice(p),
        text(keypath=p + "state.eventText", fontStyle="callout", foregroundColor=SECONDARY),
        rows(p + "state.draftRows", edit, spacing=12),
        rows(p + "state.publishedRows", done, spacing=12)]))


# 2 ── Arrangementskanalen hos gjesten, med festet kort ──
def channel():
    p = "event."
    pin = card([
        text(keypath="fromText", fontStyle="caption", foregroundColor=SECONDARY),
        text(keypath="title", fontStyle="title3", fontWeight="bold"),
        text(keypath="teaser", fontStyle="callout"),
        hstack([button("recap.open", "Les innlegget", "openPayload"), SP]),
    ])
    return config("Torsdagsklubben", "Snakke med alle gjestene på arrangementet i én kanal.", "cell:///PersonalChatHub", a.CELL, surface([
        header(p, "Torsdagsklubben"), notice(p), a.event_bar(p),
        rows(p + "state.pinnedRows", pin, spacing=12),
        s.bubble_rows(p + "state.messages"),
        s.composer(p, "Skriv til alle på Torsdagsklubben …")]))


# 3 ── Det åpne innlegget hos gjesten ──
def guest():
    p = "recap."
    return config("Fra huset: etter Torsdagsklubben", "Lese hva som ble servert og hva kvelden handlet om.", EP, CELL, surface([
        header(p, "Etter Torsdagsklubben"), notice(p),
        text(keypath=p + "state.byline", fontStyle="callout", foregroundColor=SECONDARY),
        rows(p + "state.bodyRows", card([
            text("Dette ble servert", fontStyle="headline"),
            text("Mat", fontStyle="caption", foregroundColor=SECONDARY),
            rows("food", served_row(p, False)),
            text("Drikke", fontStyle="caption", foregroundColor=SECONDARY),
            rows("drink", served_row(p, False)),
            text("Det faglige", fontStyle="headline"),
            rows("paragraphs", text(keypath="text", fontStyle="body"), spacing=10),
            DIV,
            text(keypath="footer", fontStyle="caption", foregroundColor=SECONDARY),
        ]), spacing=12),
        hstack([button(p + "backToChannel", "Tilbake til kanalen", p + "state.backPayload", controlStyle="plain", foregroundColor=ACCENT), SP])]))


# 4 ── Ja/nei til omtale hos den som nevnes ──
def mention():
    p = "recap.mention."
    c = card([
        text(keypath="fromText", fontStyle="caption", foregroundColor=SECONDARY),
        text("Kan huset nevne deg i innlegget?", fontStyle="title2", fontWeight="bold"),
        text(keypath="whoSees", fontStyle="callout"),
        DIV,
        text("Dette står om deg", fontStyle="headline"),
        rows("quotes", text(keypath="text", fontStyle="body"), spacing=8),
        text(keypath="notText", fontStyle="callout", foregroundColor=SECONDARY),
        hstack([button(p + "yes", "Ja, dette er greit", "yesPayload", **when("canAnswer", True)),
                button(p + "no", "Nei, ikke nevn meg", "noPayload", controlStyle="plain", foregroundColor=SECONDARY, **when("canAnswer", True)),
                button(p + "change", "Endre svaret", "changePayload", controlStyle="plain", foregroundColor=ACCENT, **when("canChange", True))],
               spacing=16, layoutVariants=NARROW),
        text(keypath="answerText", fontStyle="callout", foregroundColorKeypath="answerColor"),
    ])
    return config("Omtale i husets innlegg", "Lese det som står om deg, og si ja eller nei før det publiseres.", EP, CELL,
                  surface([header(p, "Omtale"), notice(p), rows(p + "state.cards", c, spacing=12)]))


EVT = "Torsdag 10. desember · 6 gjester i kanalen"
FOOD = [("Vitello tonnato", "Kalv, tunfiskkrem, kapers"), ("Risotto ai funghi", "Steinsopp, parmesan"), ("Panna cotta", "Med syltede kirsebær")]
DRINK = [("Langhe Nebbiolo 2022", "Eksempelprodusent, Piemonte"), ("Soave Classico 2024", "Eksempelprodusent, Veneto")]
PARAS = ["Kvelden handlet om hvordan vin og mat fra samme område løfter hverandre. Vi smakte to viner mot tre retter og snakket om hvorfor syre og fett hører sammen.",
         "Ingrid Solheim, som skriver om vin, fortalte om nebbiolo-druen og hva et kjølig år gjør med den. Rådet hennes var å smake vinen før og etter første bit av retten.",
         "Neste Torsdagsklubb handler om olivenolje."]
def srow(n, d): return {"name": n, "detail": d, "removePayload": {}}
def empty(t): return [{"title": t, "titleColor": SECONDARY, "text": ""}]


def host_states():
    def draft(**kw):
        d = {"food": [], "drink": [], "foodEmpty": [], "drinkEmpty": [], "summary": "", "mentions": [], "mentionsEmpty": [],
             "menuPayload": {}, "publishPayload": {}, "previewPayload": {}, "canPublish": False, "publishHint": "", "publishHintColor": SECONDARY}
        d.update(kw); return d
    tom = draft(foodEmpty=empty("Ingen retter lagt inn ennå"), drinkEmpty=empty("Ingen drikke lagt inn ennå"),
                mentionsEmpty=empty("Ingen personer nevnes"), publishHint="Legg inn det som ble servert eller en oppsummering før du publiserer.")
    fylt = draft(food=[srow(*x) for x in FOOD], drink=[srow(*x) for x in DRINK], summary="\n\n".join(PARAS),
                 mentions=[{"name": "Ingrid Solheim", "statusText": "Spurt i dag kl. 10:12 · har ikke svart", "statusColor": SECONDARY, "canAsk": False, "askPayload": {}, "removePayload": {}}],
                 publishHint="Ingrid Solheim har ikke svart. Du kan publisere når hun har sagt ja, eller når hun er tatt ut av teksten.", publishHintColor=RED_TEXT)
    klar = dict(fylt, mentions=[{"name": "Ingrid Solheim", "statusText": "Sa ja i dag kl. 11:05", "statusColor": GREEN, "canAsk": False, "askPayload": {}, "removePayload": {}}],
                canPublish=True, publishHint="Klar. Innlegget vises øverst i arrangementskanalen for 6 gjester.", publishHintColor=GREEN)
    pub = {"publishedText": "Publisert fredag 11. desember kl. 11:40", "reachText": "Vises øverst i arrangementskanalen for 6 gjester. 2 gjester har valgt å ikke være med i kanalen og får det ikke.",
           "openPayload": {}, "editPayload": {}, "withdrawPayload": {}}
    b = lambda **kw: base("recap.", "Innlegg fra huset · Palazzo Comunale", eventText=EVT, **kw)
    return {"vert-innlegg-tom": b(draftRows=[tom], publishedRows=[]),
            "vert-innlegg-fylt": b(draftRows=[fylt], publishedRows=[]),
            "vert-innlegg-klar": b(draftRows=[klar], publishedRows=[]),
            "vert-innlegg-publisert": b(draftRows=[], publishedRows=[pub])}


def channel_states():
    msgs = [msg("Anna", "Takk for i går! Den risottoen glemmer jeg ikke.", "09:14"),
            msg("Bjørn", "Enig. Hva het den røde vinen igjen?", "09:20"),
            msg("Du", "Det står i innlegget fra huset øverst her.", "11:52 · sendt", mine=True, color=GREEN)]
    pin = {"fromText": "Fra huset · festet · fredag 11. desember", "title": "Etter Torsdagsklubben",
           "teaser": "Dette ble servert, og dette snakket vi om: tre retter, to viner og hvorfor syre og fett hører sammen.", "openPayload": {}}
    return {"gjest-kort": base("event.", "Arrangement · Palazzo Comunale", eventText="Torsdag 10. desember · 6 synlige gjester", pinnedRows=[pin], messages=msgs,
                               composerRows=[{"draft": "", "sendPayload": {}}], peoplePayload={}, newGroupPayload={})}


def guest_states():
    body = {"food": [srow(*x) for x in FOOD], "drink": [srow(*x) for x in DRINK], "paragraphs": [{"text": t} for t in PARAS],
            "footer": "Skrevet av huset. Personer som er nevnt har sagt ja til teksten."}
    return {"gjest-innlegg": base("recap.", "Fra huset · Palazzo Comunale", byline="Publisert fredag 11. desember · Torsdagsklubben 10. desember", bodyRows=[body], backPayload={})}


def mention_states():
    c = {"fromText": "Palazzo Comunale spør deg", "whoSees": "Innlegget «Etter Torsdagsklubben» vises for gjestene som var med i arrangementskanalen 10. desember. Det legges ikke ut på nett.",
         "quotes": [{"text": "«" + PARAS[1] + "»"}], "notText": "Sier du nei, tas navnet ditt og dette avsnittet ut før innlegget publiseres. Du kan ombestemme deg senere; da rettes innlegget.",
         "canAnswer": True, "canChange": False, "answerText": "", "answerColor": SECONDARY, "yesPayload": {}, "noPayload": {}, "changePayload": {}}
    ja = dict(c, canAnswer=False, canChange=True, answerText="Du sa ja. Huset kan publisere denne teksten.", answerColor=GREEN)
    nei = dict(c, canAnswer=False, canChange=True, answerText="Du sa nei. Navnet ditt og avsnittet tas ut.", answerColor=SECONDARY)
    b = lambda x: base("recap.mention.", "Palazzo Comunale", cards=[x])
    return {"omtale-spoersmaal": b(c), "omtale-ja": b(ja), "omtale-nei": b(nei)}


CONFIGS = {"vert-innlegg": host(), "arrangement-kanal-med-kort": channel(), "gjest-innlegg": guest(), "omtale": mention()}
STATES = {"vert-innlegg": host_states(), "arrangement-kanal-med-kort": channel_states(), "gjest-innlegg": guest_states(), "omtale": mention_states()}

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); manifest = []
    for name, c in CONFIGS.items():
        json.dump(s.palazzo(c), open(os.path.join(OUT, name + ".cellconfiguration.json"), "w"), ensure_ascii=False, indent=2)
        for st, data in STATES[name].items():
            json.dump(s.palazzo(data), open(os.path.join(OUT, "state-" + st + ".json"), "w"), ensure_ascii=False, indent=2)
            manifest.append([name, st])
    json.dump(manifest, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(CONFIGS), "skjeletter,", len(manifest), "tilstander")
