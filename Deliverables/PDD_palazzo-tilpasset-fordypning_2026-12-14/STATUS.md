# STATUS — palazzo tilpasset fordypning

- surfaces: cell, gui, scaffold, web
- tags: gui, interesse, kunnskap, lisens, palazzo, personalisering, rag

## Porter
- G1: godkjent 2026-12-14 15:14:25Z (iterasjon 1, «G1, alle A») og 2026-12-14 22:43:09Z (iterasjon 2, «G1, G1-GUI og G2 - og ja til staging»)
- G1-GUI: godkjent 2026-12-14 22:00:53Z (7 flater) og 22:43:09Z (samtykke-foerste-gang, delt-med-palazzo-innstillinger)
- G2: godkjent 2026-12-14 22:43:09Z (Kjetil: «G1, G1-GUI og G2 - og ja til staging»); staging-ja gitt samme melding; prod-setning 22:35:43Z gjelder når SHA-ene er bekreftet
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-12-14 22:43Z: Kjetil «G1, G1-GUI og G2 - og ja til staging» (i prosjektchatten). Spørsmål 6 og 7 ikke nevnt uttrykkelig; PLAN sa at dette svaret godtar A og A, og koordinatoren sa til ham at A og A legges til grunn med mindre han sier noe annet. AP0 og AP4 starter; PZ-kode venter på regel C.
- 2026-12-14 22:35:43Z: Kjetil skrev prod-setningen (regel D): «rod når akseptsteg 1–4 i AP7 er grønne på staging for SHA-ene X og Y». SHA-ene er ikke navngitt ennå; tillatelsen gjelder først når han bekrefter de faktiske SHA-ene. G1 (iterasjon 2), G1-GUI (2 bilder), G2, spm 6–7 og staging-ja er ikke besvart.
- 2026-12-14 ~22:30Z: Kjetils svar 22:11Z (huset spør ved første tilknytning, vilkår om tilstedeværelse, oppslag etter telefon/e-post) → FORMAALSSPEC iterasjon 2, to nye bilder, PLAN AP1b. G1 (endringen), G1-GUI (to bilder) og G2 spurt samlet.
- 2026-12-14 22:00Z: Kjetil «G1-GUI godkjent». PLAN.md skrives til G2.
- 2026-12-14 ~22:10Z: PLAN.md, dataflow.md, contract/innstillinger_contract_v1.json og handoff/README.md skrevet; G2 med beslutningspakke spurt. validate med G2 satt i kopi: ingen feil.
- 2026-12-14 15:14Z: Kjetil «G1, alle A». G1-GUI-bilder lages.
- 2026-12-14 ~16:25Z: G1-GUI v1 (7 flater × 2 bredder) rendret med Palazzos /visitt-tegner; spurt i prosjekttråden.
- 2026-12-14 15:4xZ: iterasjon 1 av FORMAALSSPEC skrevet fra Kjetils melding 15:03Z; G1 spurt med beslutningskort i prosjekttråden. Ingen kode. Bygging venter også på regel C (én Palazzo-skive i flyt).
- 2026-12-14: opprettet

## 15.12.2026 natt: første skive i prod

- Kjetil 15.12 00:00Z (via koordinatoren): «Ja - men få det ut i prod i løpet av natten - jeg legger meg».
- PZ `b30faece80bfef25cae0b5a35ac37be50d887635` (gren `deploy/palazzo-tilpasset-fordypning`, PR DiMy-io/PalazzoScaffold#5 mot main). Innhold: AP1 «Dine innstillinger», AP2 «Fra Sicilia» i gjestens rekkefølge, AP3 «Mer om dette» med nivå. AP6 viser «Palazzo har ikke mer om dette ennå» til kildebiblioteket er ute.
- CI på haven-bygg: run 49428257537 grønn (alle tester; de 6 nye i `PalazzoTilpassetFordypningTests`). Første runde 49426533772 hadde én rød gammel test (`PalazzoSiciliaGUITests.testSkeletonSiciliaList` tok første List), rettet.
- Staging 8087 b30faece 00:45Z. Akseptprøve med testpar A 00:48Z grønn: `HAVEN-Deploy/_handoff/RELEASE/FORDYP/aksept-staging.log`, bilder `/Volumes/HavenBygg/fordyp-aksept/20261215T004750Z/`.
  **Avvik steg 2:** staging har én publisert artikkel uten emneord, så rekkefølgen kunne ikke ses der (enhetstesten `testFeedFollowsSettings` dekker den). **Avvik steg 3:** «med kilde» er ikke med (AP4–AP6 ikke bygget).
- Prod 8086 b30faece 00:5xZ (`HAVEN-Deploy/_handoff/RELEASE/FORDYP/prod-pz-fordyp.log`). Rollback: `PILOT_SHA=77dc44668ac15e35c7f03924258cd1dd892909ee bash HAVEN-Deploy/_handoff/PILOT-PROD-20261119/sett-ut-palazzo.sh`.
- Ikke gjort: AP1b (samtykke ved første tilknytning), AP4–AP6 (kildeutdrag, CS-bibliotekar 330639c04 ubygget), ACCEPT.md, G3.
