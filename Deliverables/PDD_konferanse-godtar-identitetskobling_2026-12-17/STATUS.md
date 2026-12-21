# STATUS — konferanse godtar identitetskobling

- surfaces: cell, scaffold
- tags: agreement, conference, delegation, identity, link, security

## Porter
- G1: godkjent 2026-12-17        (Kjetil i tråden 11:27Z: «G1 godkjent»; de tre forslagene i §6 gjelder)
- G1-GUI: ikke relevant        (rendret bilde godkjent — bare for GUI-oppgaver)
- G2: godkjent 2026-12-18 (Kjetil 22:10Z: «Utfør fiks og få den inn i deployløpet.»; prod krever fortsatt hans egen setning)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-12-19 20:29Z: Kjetils betingede prod-ja: «Prod når akseptsteg 1–3 er grønne på staging for CP-SHA 480693d og CS-SHA (gatens flettede SHA).» Akseptsteg 1–3 = WP4: (1) bevispar fra fremmed utsteder avslås, (2) kopiert identitet uten privatnøkkel avslås, (3) eier/fast arrangør med nøkkelbevis får tilgang. Gjelder bare CP 480693d og gatens flettede CS-SHA. Stoppregelen for WP0b (telling før staging) gjelder fortsatt.
- 2026-12-19 20:5xZ: Prøvd: CP rød på 62190a81, grønn 11/11 på c1aa7a2e (main-gren) og 480693d (CS-basen 89d91bcb, HD-0584). CS claude/konferanse-arrangor-k1-pin fc5106c6: build --build-tests + konferansetestene 85/85 (r1 84/85, min egen feil i test 2019 rettet). Sju CS-tester skrevet om etter Kjetils faste regel om tester for erstattet modell. Kandidat overlevert Deploy i KOORDINERING; WP0b-tellingen ubesvart. Hele CS-suiten ikke kjørt lokalt (gaten). Funn: applyProofProfiles i CS kalles aldri, så ingen produksjonsvei skriver bevispar. Polling i testhjelper waitForObjectState: HD-0771.
- 2026-12-18 22:3xZ: WP0a/WP1a/WP1b/WP2 kodet på CP claude/konferanse-arrangor-k1 (fra main 8cc006d): rød test 62190a81, retting c1aa7a2e (bevisparet avslår alltid med organizerProofPairClosed; eier og fast arrangør signerer fersk utfordring som i GeneralCell, koder keyProofUnavailable/keyProofInvalid; ingen hurtigbuffer, ingen tidtaker). Endret eksisterende test 153 GrantsCredentialBackedRequester til RejectsProofPairFromOwnerIssuer, som PLAN sa. WP0c: alle fem CS-kallsteder går gjennom ConferenceOrganizerAccessSupport.evaluate; CS main skriver ingen bevispar (forhåndsvisningsbootstrap er allerede ren), så WP3 er bare pinneløft. Rød/grønn-prøve i køen: arrangor-k1-fokus-r1.
- 2026-12-17 13:3xZ: Rettet PLAN.md. Påstanden om nytt ledningsformat var feil: forespørrere over broen har BridgeIdentityVault, så opphavssjekken sender utfordringen til klienten. Del 1/del 2-delingen fjernet; én G2.
- 2026-12-17: PLAN.md, contract/ og dataflow.md skrevet. Uavhengig kontroll av planen fant at ferskt nøkkelbevis fra klienten trolig krever nytt ledningsformat; planen delt i del 1 (WP0a–WP1b, G2 nå) og del 2 (WP2–WP4, G2b etter WP0c). G2 spurt for del 1.
- 2026-12-17: G1 godkjent av Kjetil 11:27Z («G1 godkjent»). Forslagene i §6 gjelder: (1) bevisparet stenges i skive 1, (2) administratoren setter en regel for koblinger og kan overstyre enkeltkoblinger, (3) andre verter avslår straks de får beskjed og når forbindelsen er borte; erstatter ti minutter. Neste: PLAN.md for skive 1, G2.
- 2026-12-17: Kjetil svarte 11:17Z på Astras tre spørsmål (HD-0741). FORMAALSSPEC iterasjon 1: rot, 6 grener, 15 blad, skive 1 = K1/H7. Avhengigheter utenfor main funnet (entitetsutvidelse leveranse 1, scaffold-admin-delegering bare lokalt). Uavhengig motlesning før G1.
- 2026-12-17: opprettet
