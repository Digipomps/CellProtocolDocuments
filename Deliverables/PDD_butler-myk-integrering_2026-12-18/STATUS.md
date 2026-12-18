# STATUS — butler myk integrering

- surfaces: scaffold, web
- tags: butler, gui, security

## Porter
- G1: godkjent 2026-12-18 (Kjetil 12:06Z «G1 godkjent.», med de tre anbefalingene i §6: innloggingsvindu, til fanen lukkes og høyst én time, bare Kjetil godkjenner nettsteder)
- G1-GUI: godkjent 2026-12-18 (Kjetil 12:09Z «G1-G1-GUI godkjent.»)
- G2: venter        (plan godkjent; arbeidspakker 1:1 mot bladformål)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-12-18: opprettet
- 2026-12-18 12:06Z: G1 godkjent. G1-GUI spurt med fem bilder i images/.
- 2026-12-18 12:24Z: Kjetil «Ja - vurder konsekvenser - spesielt med sikkerhet.» til iterasjon 2 (ramme fra HAVEN i div-en, tilgang bare i rammen) og butler.digipomps.org via Deploy.
- G2: godkjent 2026-12-18 (14:32Z, Kjetil: «G2 godkjent. Figurene også.»; dekker de fem ja-ene i PLAN.md: bygg/PR mot CellScaffold, butler.digipomps.org via Deploy, staging, librarian i registeret, prod når AP7 er grønn på staging med én utlogging)

## 2026-12-18 etter G2 (Claude)

- CellScaffold `claude/butler-embed-20261218` 7c939dcde (oppå origin/main 0411307e2), ikke pushet: AP0–AP5 skrevet. Ruter, vertsvakt, `__Host-`-kapsler, ramme, v1.js, samtykke- og tilkoblingsside, polling fjernet i porthole-webo.js og åpen omdirigering i porthole-login.js rettet.
- Nettleserprøve mot en etterligning av de tre opprinnelsene er grønn for hele innloggingen. Den fant en feil i samtykkevinduet: klikket som gir fokus ble spist. Feilen er rettet.
- Kø-jobb `butler-embed-r1`: bygg og fokustester på HavenBygg2, venter i køen etter jobbene foran.
- Bestilling til Deploy: `BESTILLING-DEPLOY.md` (KOORDINERING 18.12).
- AP7: hologramrommet laster v1.js med SRI og faller tilbake til ny fane (cpd-hologramrom 88f4770e, ikke lagt ut).
- Egenkontroll: `KVITTERING-ROTFORMAAL.md`.
