# STATUS — daglig omstart traadtilstand

- surfaces: bridge, codex, gui, python, skeleton
- tags: agent, arbeidsbenk, handoff, kontekst

## Porter
- G1: godkjent 2026-12-14 (Kjetil, beslutningskort ca. 09:15Z: «G1 godkjent». Valg i §6: «Etter kontroll», «05:00 Oslo», «Ukjent dekning». Spørsmål 4 om rekkefølge ble ikke stilt på kortet; forslaget i §6 brukes til han sier noe annet)
- G1-GUI: godkjent 2026-12-14 (Kjetil, beslutningskort ca. 13:05Z: «G1-GUI godkjent» for alle fem bildene i `images/` v1. Plassering: «Under Jobber». Spørsmål 4 i §6: «Vent på begge»)
- G2: venter        (plan godkjent; arbeidspakker 1:1 mot bladformål)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-12-14: opprettet

## Logg
- 2026-12-14: opprettet (HD-0677). FORMAALSSPEC iterasjon 1 skrevet etter Kjetils ord 12.12 og 13.12 og Astras motlesning (`HAVEN-Deploy/_handoff/HD-0677/ASTRA-MOTLESNING.md`). G1 spurt 14.12.
- 2026-12-14 ca. 09:15Z: Kjetil «G1 godkjent» med tre valg (se Porter). Neste: bilder til G1-GUI, og måling av bro og ny tråd fra skript før G2.
- 2026-12-14: bilder til G1-GUI laget (`images/README.md`): utviklerbenken rendret med web-rendereren alene (tom, fylt, ukjent dekning), adminvinduet som mockup (fylt, ikke koblet). G1-GUI spurt med beslutningskort; spørsmål 4 i §6 stilt samtidig.
- 2026-12-14 ca. 13:05Z: Kjetil «G1-GUI godkjent», «Under Jobber», «Vent på begge». Neste: måling av bro og ny tråd fra skript, så plan til G2. Kode starter først når HD-0663 og jobbkort-grenen er på staging eller stoppet med grunn.
