# STATUS — daglig omstart traadtilstand

- surfaces: bridge, codex, gui, python, skeleton
- tags: agent, arbeidsbenk, handoff, kontekst

## Porter
- G1: godkjent 2026-12-14 (Kjetil, beslutningskort ca. 09:15Z: «G1 godkjent». Valg i §6: «Etter kontroll», «05:00 Oslo», «Ukjent dekning». Spørsmål 4 om rekkefølge ble ikke stilt på kortet; forslaget i §6 brukes til han sier noe annet)
- G1-GUI: godkjent 2026-12-14 (Kjetil, beslutningskort ca. 13:05Z: «G1-GUI godkjent» for alle fem bildene i `images/` v1. Plassering: «Under Jobber». Spørsmål 4 i §6: «Vent på begge»)
- G2: godkjent 2026-12-15 (Kjetil, beslutningskort stilt 14:00Z: «G2 godkjent, J1–J6». Gjelder PLAN.md v1, SHA-256 cbe783e7edf4971a6cee9e771b3b25c4e4c643125fe1fa620b7417d394168f0b, og bare første skive AP1–AP12. Kode venter fortsatt på HD-0663 og jobbkort. Ikke med: prod, ekte tråder, fast jobb, kroker og flytting av automatiseringer)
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
- 2026-12-15 14:00:25Z · Felles G2 HD-0677/0698 stilt i Claude, kort toolu_01CPEyj7hayKXsXbEpdJHeRg, plan v1 SHA-256 cbe783e7edf4971a6cee9e771b3b25c4e4c643125fe1fa620b7417d394168f0b. J1–J6 gjelder første skive. Push ble hoppet over, prosjektkoordinator i HAVEN-Deploy varslet i melding 177. Codex har satt opp to betingede påminnelser. Ingen godkjenning ført.
- 2026-12-15 · Avhengigheter kontrollert av Codex. Jobbkort 0996e83dd er ikke forfar til staging ee40a2ca. Bygg r21 for HD-0663 stoppet på tidsgrensen, ingen bekreftelse på at hele oppdraget er stanset. Begge står åpne. Se [førmålinger](evidence/forhaandsmaaling-2026-12-15.md).
- 2026-12-15: Kjetil svarte på G2-kortet: «G2 godkjent, J1–J6». Neste: kode starter når HD-0663 og jobbkort er på staging eller stoppet med grunn. R1 (broen) eies av HD-0520.
