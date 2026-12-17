# STATUS — korrespondanse oppe under deploy

- surfaces: bridge, cell, gui, scaffold
- tags: agent, bridge, correspondence, deploy

## Porter
- G1: godkjent 2026-12-17  (Kjetil 10:40:22Z, cmsg_01QwBi8VWkRzWdKngLwNJgN9BbosffBopjqenpUoe12Mem: «G1 ja G1-GUI ja. 1. den siste - få alt inn i main. 2.   15s eller høyst 300s 3. ja 4. logge det grundig og gi meg en notis i arbeidsbenken.»)
- G1-GUI: godkjent 2026-12-17  (samme melding; gjelder images/meny-*-v1.png)
- G2: godkjent 2026-12-17  (Kjetil 13:23:10Z, cmsg_01QwBi8VWkRzWdKngLwNJgN95XSSWmfxmLo3BQuVKcNTxe: «1. Hvis det er action minutter igjen kan du bruke dem. 2. topp 3. ja 4. ja» — svar på PLAN.md «Ja-er denne leveransen trenger» 1–4; lest som G2 ja. Punkt 1 gjelder bare så lenge det er Actions-minutter igjen.)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
- 2026-12-17: punkt 4 (én start ved utsetting) er tatt ut av PDD-en og bestilt hos Deploy: HAVEN-Deploy/_handoff/KORR-DEPLOY-EN-START-20261217/BESTILLING.md (Kjetils valg 10:27:49Z).

## Venter på Kjetil
- (ingenting før G3)

## Oppfølging
- HD-0740: fornyelsen hvert 5. minutt (Kjetils svar 3, 17.12)
- Avhengighet: HD-0669 (installert korrespondanselinje inn i HavenAgentD main) og polling-samlet 4cbcaa1

## Logg
- 2026-12-17: opprettet
- 2026-12-17: iterasjon 1 skrevet fra rotårsaksmålingen (Claude på Mac-en), tre menybilder rendret (images/kilde/render.js)
- 2026-12-17 10:40Z: G1 og G1-GUI godkjent; svar på §6 ført inn i FORMAALSSPEC §6 og §1
- 2026-12-17: PLAN.md, dataflow.md og contract/ skrevet; G2 spurt
- 2026-12-17 13:23Z: G2 godkjent (svar 1–4); implementering starter
- 2026-12-17 13:58Z: AP1 CellProtocol `claude/bro-lukkegrunn-20261217` 1e2bba7a (BridgePeerClose, lukkekode/grunn til leseren); AP2 CellScaffold `claude/bro-omstartvarsel-20261217` 5d300d64 (lukker med 1012 + grunn ved nedstenging). Begge i køen (`inbox-korroppe`), ikke bygget ennå.
- 2026-12-17 14:35Z: AP7 måling 1 i evidence/relay-hendelser.md: relayene lever like lenge som vertsprosessen; ingen hendelse ved lukket tråd i en levende vert.
