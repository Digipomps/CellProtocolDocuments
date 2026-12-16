# STATUS — felles matching

- surfaces: cell, scaffold
- tags: conference, matching, privacy, signal

## Porter
- G1: godkjent 2026-12-15        (Kjetil i tråden 08:42Z: «1. G1 godkjent.  2. ja 3. ja.», på iterasjon 2, commit 852e61e0)
- G1-GUI: godkjent 2026-12-16        (Kjetil i tråden 09:48Z: «G1-GUI godkjent.», på bildene i commit faa2b6d0)
- G2: godkjent 2026-12-15        (Kjetil i tråden 10:10Z: «1. ja 2. ja 3. ja 4. ja», på PLAN.md i commit 1858b883)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-12-15: opprettet
- 2026-12-15: FORMAALSSPEC iterasjon 1 kontrollert av en uavhengig modell (8 funn), rettet til iterasjon 2; G1 spurt i tråden «Hent sekvens 69 til meg». Grenen er lokal, ikke pushet.
- 2026-12-15 08:42Z: G1 godkjent. Spørsmål 1 (prøve på dagens testside) ja. Spørsmål 2 (Kjetil vurderer 30 forslag) ja.
- 2026-12-15: PLAN.md skrevet etter signalprøve på det åpne staging-programmet (maaling/signalvalg). G2 ikke spurt ennå.
- 2026-12-15: PLAN.md kontrollert av en uavhengig modell (11 funn), rettet. G2 spurt i tråden. Endringene i G1-teksten venter på svaret.
- 2026-12-15 10:10Z: G2 godkjent. Ja til innlogget prøve på staging.haven.digipomps.org med testbrukerne, til PR-er når lokale testene er grønne, og til main og staging på vilkårene i spørsmål 4. Prod er ikke med.
- 2026-12-15 10:22Z: Kjetil: «1. ja - sett gjerne opp flere syntetiske brukere i swarm. Hold oversikten om de skal gjenbrukes og bygg entitetsdataene deres.» Gjelder at «KI» blir stående på testbruker A, fordi Butler ikke kan lagre en tom liste.
- 2026-12-15 10:29Z: Før-prøve tatt (maaling/staging-foer). 12 forslag for «KI», samme liste etter ny innlogging. Filteret «For deg» viser 24 vanlige møter og ingen forslag. Det rettes i AP3b.
- 2026-12-15: AP1, AP2, AP3 og AP3b skrevet, ikke bygget eller testet. G1-GUI spurt 10:27Z.
- 2026-12-15 10:40Z: AP4 klargjort. Profiler, sammenligningsregler og målekode er låst før måling. Ingen måling er kjørt.
- 2026-12-15: tolv svermbrukere på staging opprettet og kontrollert med ny innlogging (interesser og formål 12 av 12). Oversikt: HAVEN-Deploy/_handoff/SVERM/LES.md.
- 2026-12-16 09:48Z: G1-GUI godkjent. CellProtocol 91c609e: 2253 tester, 0 feil (hd0695-cp-test-r1, 2026-12-15 12:17Z).
- 2026-12-16: CellProtocol 5dbaef1 (samme endring, flyttet til main 15130ea) ligger i PR 145 i Digipomps/CellProtocol. CellScaffold 40f2add5b er pushet som gren og bygges i køen (hd0695-cs-test-r1). Grenen for denne mappen er slått sammen til én commit før push. Commit-numrene over finnes bare lokalt, i claude/pdd-felles-matching-20261215-lokal.
