# PLAN — Arkivere, omordne og endre jobber i køene (utkast v1, 10.12.2026)

G2 godkjent 2026-12-11 (Kjetil 16:41Z). Forutsetter G1 og G1-GUI. Én arbeidspakke per løvformål, i avhengighetsrekkefølge.
Bygg og tester kjøres som skript-jobb i byggekøen på /Volumes/HavenBygg (eller byggeserveren), aldri GitHub Actions.

| WP | purposeRef | Hva | Utfører | Test |
|---|---|---|---|---|
| WP1 | ks.kontrakt | `QueueControl`-protokoll og samsvarssuite i HavenAgentD (`list/archive/restore/move/edit/stop`, felles `QueueJob`-modell, `QueueEvent`-logg) | Claude (kode), Codex (gjennomgang) | T1 (suite uten adaptere: kompilerer, fixture-adapter grønn) |
| WP2 | ks.plass, ks.arkiv, ks.logg | Byggekø-adapter: sidecar `<id>.meta.json` (rang, ankomst, eier, tittel, purposeRef); `arkiv/<id>/` med `ARKIV.json` (grunn, av, når, gammel rang, slettes); `queue-events.log`. `runner.sh eldste_i` leser rang fra sidecar, faller tilbake til ankomst, aldri mtime. FORAN beholdes som overstyring for Deploy-eier | Claude + Codex (runner.sh), endringen i runner.sh legges som skript-jobb når køen er tom | T2, T3, T6, T11 i testbane `inbox-ks-test` |
| WP3 | ks.arkiv.migrer | `migrer-hold.py`: tørrkjøring som standard; flytter frie `.hold.*`-suffikser og `arkiv-20261110/` til arkivet med suffikset som grunn | Claude | T5 |
| WP4 | ks.arkiv (TTL) | TTL-feiing i runneren: varsel i «Trenger deg» 3 d før, sletting ved 30 d | Claude | T4 med simulert klokke |
| WP5 | ks.kontrakt (hd) | hd-adapter: ny status `ARCHIVED` via hendelse, `rank`-felt, `hd task edit` for tittel/formål; `hd task next` og `dispatch.py` sorterer på rang | Claude, Deploy-eier gjennomgår | T1, T6 for hd |
| WP6 | ks.kontrakt (spool, AgentJobs, WorkItem) | Adaptere for `.agent-spool` (rang i JSON, arkiv/), AgentJobs (nye nøkler archive/move/edit) og WorkItem (bruker eksisterende rank/update, arkiv = egen status) | Claude | T1 |
| WP7 | ks.tilgang, ks.kjorer | Tilgangsregler i QueueControl: eier/Deploy-eier for andres jobber; egen jobb kan endres/arkiveres men ikke flyttes foran andre; kjørende = bare stopp | Claude | T9, T10 |
| WP8 | ks.flate | Adminsiden i menyappen: «Køer» med liste, ↑ ↓/dra, overlay «Endre jobb», arkiver-dialog, felles arkiv, etter godkjente bilder | Claude (SwiftUI), skjermbilde via NSHostingView | T8 mot `images/koer-*-v1.png` |
| WP9 | alle | Full test (HavenAgentD-suiten grønn), installasjon på Macen, ende-til-ende i testbane, ACCEPT.md | Claude, Kjetil G3 | alle |

Risiko: endring av runner.sh påvirker alle tråder. Den rulles ut med tilbakefall (ingen sidecar → dagens oppførsel) og først i en testbane.
