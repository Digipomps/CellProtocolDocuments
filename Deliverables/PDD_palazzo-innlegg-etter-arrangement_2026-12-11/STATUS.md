# STATUS — palazzo innlegg etter arrangement

- surfaces: cell, gui, skeleton, web
- tags: audio, chat, consent, event, palazzo

## Porter
- G1: godkjent 2026-12-12 (Kjetil 12:06Z: «G1 og G1-GUI godkjent»; treet i FORMAALSSPEC iterasjon 3 med svarene i §6)
- G1-GUI: godkjent 2026-12-12 (samme melding; gjelder images/*-v1.png for skive 1)
- G2: godkjent 2026-12-12 (Kjetil 12:11Z: «G2 godkjent»; etter forespørselen betyr det ja til ja-listen punkt 1–5 og 7. Punkt 6, betinget prod, er ikke skrevet: prod krever eget ja)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-12-11: opprettet
- 2026-12-11 13:2xZ: FORMAALSSPEC iterasjon 1 skrevet fra Kjetils melding 12:46Z (prosjekttråd PalazzoComunaleScaffold). Funn: møteopptakeren (CP #98) krever HAVEN-identitet for alle som tas opp; arrangementschatten er i CS-butikken, ikke celle. Ideen og de to nevnte personene er lagt i fangstinnboksen (30d3ec37e85e). G1 spurt. hd-oppgave registreres når PDD-en er på CPD main.
- 2026-12-11 13:03Z: Kjetil svarte på §6: «1. ja 2. ja 3. den ble ikke tatt opp 4. God ide 5. Riktig». Ført inn som iterasjon 2. Ordet «G1 godkjent» er ikke gitt; spurt på nytt i tråden.
- 2026-12-11: G1-GUI-bilder v1 for skive 1 rendret (images/, skeleton/, theme/) og sendt Kjetil. G1 og G1-GUI spurt samlet.
- 2026-12-12 12:06Z: G1 og G1-GUI godkjent av Kjetil («G1 og G1-GUI godkjent»). Neste: måle de to avhengighetene i §2 (festet kort i kanalen, meny som data), så PLAN.md til G2.
- 2026-12-12: Målt før G2 (CS dbbd9611, PZ 7ddebdb): arrangementsblokken ligger i Samtaler-skjelettet i CellScaffold og får data fra `eventSurfaceObject`; festet kort krever én ny liste der. Palazzos meny finnes bare i concierge-korpuset i PalazzoScaffold, ikke per arrangement. PLAN.md, dataflow.md, contract/, handoff/ skrevet. G2 spurt med ja-liste (7 punkter).
- 2026-12-12 12:11Z: G2 godkjent av Kjetil («G2 godkjent»). Ja til: plan, meny-knappen ut av skive 1, EventRecapCell i CellScaffold, staging med syntetisk testpar, PR for PDD-en, avgrensning i omtale. Ikke gitt: prod. Neste: PR, base-SHA fra Deploy (regel C), AP1.
