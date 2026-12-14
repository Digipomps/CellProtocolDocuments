#!/usr/bin/env python3
"""Kandidat-skjelett og eksempeldata for lista «Føniks» i Developer Workbench (G1-GUI, HD-0677).

Lista er en tredje visning under «Vis» i fanen Jobber, ved siden av «Jobber» og «Agenter».
Radene bruker de samme elementene og stilrollene som «Jobber → Agenter» på CellScaffold-gren
`claude/jobbkort-20261202` (0996e83dd, `JobbkortWorkbenchConfiguration.agentRow()` og
`JobAgentView`): fire kolonner, statusprikk, knapp med etikett fra raden, merkelapp under.
Ingen ny stilrolle og ingen ny CSS.

Feltene under `jobGrant.jobGrant.view.foniks*` er formen cellen må levere. Ingenting av
dette finnes i kode ennå. Alle id-er, tider og titler er eksempler og er merket slik.

Kjør: python3 gen_skeleton.py   (skriver ../skeleton/)
"""
import json
import os

OUT = os.environ.get("OUT") or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "skeleton")
os.makedirs(OUT, exist_ok=True)

VIEW = "jobGrant.jobGrant.view"


def style(role):
    return {"styleRole": role}


def text(label, role=None):
    body = {"text": label}
    if role:
        body["modifiers"] = style(role)
    return {"Text": body}


def value(keypath, role=None):
    body = {"keypath": keypath}
    if role:
        body["modifiers"] = style(role)
    return {"Text": body}


def button(fallback, action, payload, label=None, role="job-secondary"):
    body = {"keypath": action, "label": fallback, "payloadKeypath": payload, "modifiers": style(role)}
    if label:
        body["labelKeypath"] = label
    return {"Button": body}


def row(elements, role):
    return {"HStack": {"spacing": 8, "elements": elements, "modifiers": style(role)}}


def vstack(elements, spacing=8):
    return {"VStack": {"spacing": spacing, "elements": elements}}


def rows(keypath, content, role="job-rows"):
    mods = style(role)
    if role != "job-card-list":
        mods["rowDecoration"] = "none"
    return {"List": {"keypath": keypath, "flowElementSkeleton": {"VStack": {"spacing": 8, "elements": content}}, "modifiers": mods}}


def section(title, content, role="job-section"):
    return {"Section": {"header": text(title), "content": content, "modifiers": style(role)}}


def foniks_row():
    # Samme oppbygning som agentRow(): prikk + knapp + merkelapp | kolonne 2 | kolonne 3 | kolonne 4.
    dots = [value(f"statusDots.{kind}", f"job-agent-dot-{kind}") for kind in ("active", "waiting", "ended")]
    return [row([
        row([row(dots, "job-agent-status"), vstack([
            button("Velg tråd", f"{VIEW[:-5]}.foniks.select", "selectPayload", label="threads", role="job-select"),
            value("models", "job-agent-kind")], spacing=4)], "job-agent-role"),
        value("purpose", "job-meta"),
        value("statusText", "job-agent-waiting"),
        value("time", "job-meta"),
    ], "job-agent-row")]


def foniks_panel():
    return [
        row([text("Føniks", "job-title"), value("summary", "job-meta")], "job-agent-heading"),
        rows("notices", [value("label", "job-badge-attention")]),
        row([text("Tråd · modell"), text("Formål"), text("Status"), text("Tid")], "job-agent-columns"),
        rows("active", foniks_row(), "job-agent-active"),
        rows("unknownSections", [section("Kilder uten kjent dekning", [rows("rows", foniks_row(), "job-agent-active")])]),
        rows("endedSections", [section("Avsluttet siste 7 dager", [rows("rows", foniks_row(), "job-agent-ended")])]),
        rows("empty", [value("message", "job-meta")]),
        text("Viser bare metadata: kort id, modell, formål, tid og status. Ingen samtaletekst, nøkler eller hele øktlenker.", "job-meta"),
    ]


def foniks_detail():
    return rows(f"{VIEW}.selectedFoniksRows", [
        row([value("title", "job-title"), value("statusLabel", "job-agent-kind")], "job-agent-heading"),
        value("metadata", "job-meta"),
        section("Akkurat nå", [
            rows("waiting", [value("title"), value("source", "job-agent-source")], "job-agent-waits"),
            rows("facts", [value("title"), value("source", "job-agent-source")])]),
        section("Overlevering", [rows("handover", [
            value("title"),
            button("Åpne overleveringen", "jobGrant.jobGrant.foniks.handover.open", "openPayload", label="openLabel")])]),
        button("Vis kilde", "jobGrant.jobGrant.foniks.source", "sourcePayload"),
        rows("sourceRows", [value("source", "job-agent-source")]),
    ], "job-agent-detail")


def butler_button():
    # Lik DeveloperWorkbenchConfiguration.butlerButton(): dagens inngang i høyre kolonne.
    return {"Button": {"keypath": "addConfiguration", "label": "🛎️ Butler", "payload": {
        "configurationLookup": {"name": "Butler", "sourceCellEndpoint": "cell:///Butler"}}}}


def surface():
    jobs = {"List": {"keypath": f"{VIEW}.jobs", "flowElementSkeleton": {"VStack": {"spacing": 6, "elements": [
        button("Velg jobb", "jobGrant.jobGrant.select", "selectPayload", label="title", role="job-select"),
        value("owner", "job-meta"), value("summary", "job-meta")]}}, "modifiers": style("job-list")}}
    sidebar = {"Section": {
        "header": row([text("Jobber"), {"Spacer": {}}, value(f"{VIEW}.jobCount")], "job-list-heading"),
        "content": [
            jobs,
            section("Vis", [rows(f"{VIEW}.modeOptions", [
                button("Velg visning", "jobGrant.jobGrant.mode.set", "payload", label="label")], "job-mode-options")]),
        ],
        "modifiers": style("job-sidebar")}}
    layout = {"Grid": {"columns": [{"type": "fixed", "value": 300}, {"type": "flexible", "min": 340}], "spacing": 16,
                       "elements": [sidebar, vstack([rows(f"{VIEW}.foniksRows", foniks_panel(), "job-agent-panel")], spacing=10)],
                       "modifiers": style("job-layout")}}
    helper = {"Section": {"header": value(f"{VIEW}.rightHeading"),
                          "content": [foniks_detail(), butler_button()], "modifiers": style("job-helper")}}
    return {"Grid": {"columns": [{"type": "flexible", "min": 680}, {"type": "fixed", "value": 300}], "spacing": 16,
                     "elements": [vstack([layout], spacing=12), helper], "modifiers": style("job-with-helper")}}


def configuration():
    tabs = ["oppgaver", "jobber", "ny", "prosjekter", "formål", "formålsbok", "hjelper"]
    return {
        "name": "Developer Workbench — kandidat for Føniks (HD-0677)",
        "description": "Kandidat til G1-GUI. Bare fanen Jobber har innhold; de andre fanene er tomme her.",
        "skeleton": {"VStack": {"spacing": 12, "elements": [
            {"Section": {"header": text("Developer Workbench"),
                         "content": [text("Prosjektene dine. Arbeidet ditt. Ett sted å fortsette.")]}},
            {"Tabs": {"activeTabStateKeypath": "workItems.state.navigation.activeTab",
                      "panels": [{"id": t, "content": [surface()] if t == "jobber" else []} for t in tabs]}},
        ]}},
    }


# ---------------------------------------------------------------- eksempeldata

def dots(kind):
    return {k: ("●" if k == kind else "") for k in ("active", "waiting", "ended")}


def frow(rid, threads, models, purpose, status_text, time, dot, selected=False):
    return {"id": rid, "threads": threads, "models": models, "purpose": purpose, "statusText": status_text,
            "time": time, "statusDots": dots(dot), "isSelected": selected, "selectPayload": {"foniksId": rid}}


TAKEN = frow("eksempel-a", "eks-a001 → eks-a002", "Claude Fable 5.2 → Codex Astra 6.3",
             "Eksempel: prøvetråd A", "Overtatt etter kontroll", "05:00", "active", selected=True)
POSTPONED = frow("eksempel-b", "eks-b001 → ingen ny", "Claude Fable 5.2 → ikke startet",
                 "Eksempel: prøvetråd B", "Utsatt · mangler siste endring", "05:00", "waiting")
UNKNOWN = frow("eksempel-sky", "Skyøkter og Cowork", "kan ikke leses fra Mac-en",
               "ikke kjent", "Ukjent dekning", "–", "waiting")

MODES = [
    {"label": "Jobber", "isSelected": False, "payload": {"mode": "jobber"}},
    {"label": "Agenter", "isSelected": False, "payload": {"mode": "agenter"}},
    {"label": "Føniks", "isSelected": True, "payload": {"mode": "foniks"}},
]

EXAMPLE_JOBS = [
    {"title": "Eksempel: prøvetråd A", "owner": "Eier: eksempel", "summary": "Eksempeljobb", "isSelected": False,
     "selectPayload": {"jobId": "eksempel-a"}},
    {"title": "Eksempel: prøvetråd B", "owner": "Eier: eksempel", "summary": "Eksempeljobb", "isSelected": False,
     "selectPayload": {"jobId": "eksempel-b"}},
]

DETAIL_TAKEN = {
    "title": "Eksempel: prøvetråd A", "statusLabel": "Overtatt",
    "metadata": "eks-a001 → eks-a002 · Claude Fable 5.2 → Codex Astra 6.3 · eksempel 05:00",
    "waiting": [],
    "facts": [
        {"title": "Den nye tråden har ansvaret.", "source": "Den gamle er arkivert med loggen og kan åpnes, uten rett til nye handlinger."},
        {"title": "Kontroll: etterfølgerens svar stemte med fasit.", "source": "Kvittering: eksempel"},
        {"title": "Formål", "source": "purpose://eksempel.proevetraad-a"},
    ],
    "handover": [{"title": "Overlevering, revisjon eksempel", "openLabel": "Åpne overleveringen",
                  "openPayload": {"foniksId": "eksempel-a"}}],
    "sourcePayload": {"foniksId": "eksempel-a"}, "sourceRows": [],
}


def state(panel, jobs, heading="Valgt tråd", detail=None):
    return {"workItems": {"state": {"navigation": {"activeTab": "jobber"}}},
            "jobGrant": {"jobGrant": {"view": {
                "mode": "foniks", "modeOptions": MODES, "jobs": jobs, "jobCount": str(len(jobs)),
                "rightHeading": heading, "foniksRows": [panel],
                "selectedFoniksRows": [detail] if detail else []}}}}


EXAMPLE = [{"label": "Eksempeldata: ingen tråder er fønikset ennå"}]

STATES = {
    "utviklerbenk-fylt": state({
        "summary": "2 registrert · 1 overtatt · 1 utsatt · revisjon eksempel",
        "notices": EXAMPLE, "active": [TAKEN, POSTPONED], "unknownSections": [], "endedSections": [], "empty": []},
        EXAMPLE_JOBS, detail=DETAIL_TAKEN),
    "utviklerbenk-ukjent": state({
        "summary": "2 registrert · 1 overtatt · 1 utsatt · 1 kilde uten kjent dekning · revisjon eksempel",
        "notices": EXAMPLE, "active": [TAKEN, POSTPONED],
        "unknownSections": [{"rows": [UNKNOWN]}], "endedSections": [], "empty": []},
        EXAMPLE_JOBS, detail=DETAIL_TAKEN),
    "utviklerbenk-tom": state({
        "summary": "0 registrert", "notices": [], "active": [], "unknownSections": [], "endedSections": [],
        "empty": [{"message": "Ingen tråder er registrert for i dag."}]},
        [], heading="Valgt tråd"),
}

with open(os.path.join(OUT, "foniks-utviklerbenk.cellconfiguration.json"), "w") as f:
    json.dump(configuration(), f, ensure_ascii=False, indent=2)
    f.write("\n")
for name, data in STATES.items():
    with open(os.path.join(OUT, f"state-{name}.json"), "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
print("skrev", OUT)
