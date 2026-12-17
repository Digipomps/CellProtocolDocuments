# PLAN — konferanse godtar identitetskobling, skive 1

Skive 1 lukker K1 og H7: arrangørveien med løse bevispar stenges, og hver arrangørhandling krever ferskt nøkkelbevis fra klienten.
Skive 2 (rolleavtaler, delegering, krypterte bevis) og skive 3 (kobling, tilbakekalling, polling) får egne planer etter at skive 1 er på staging (regel C).

**Rettet 17.12 13:3xZ.** Første utgave sa at ferskt nøkkelbevis «trolig» krevde nytt format på ledningen. Det var feil og skrevet uten lesing. Utfordring og signatur går allerede til klienten: når en forespørsel kommer over broen, får forespørreren `BridgeIdentityVault` (CellProtocol main `Sources/CellBase/Cells/Bridging/BridgeBase.swift:1661–1669`, kommentar: «Origin proofs for remote requesters must travel back to the peer»; tilsvarende `BridgeChannelSession.swift:445–449`). `requester.sign(...)` i `GeneralCell.checkIdentityOrigin` (`GeneralCell.swift`, offentlig som `verifyRequesterIdentityControl`) og i CellScaffolds `requesterProvesControl` sender derfor utfordringen ut til klienten og verifiserer svaret. Hullet H7 er bare at arrangørbeslutningen ikke kaller denne sjekken. Planen er derfor én plan igjen, uten G2b.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå (G2) | Svar på beslutningspakken nederst | Så skive 1 kan gå til staging uten flere spørsmål |

## Arbeidspakker

| WP | purposeRef | Utfører | Hva | Test | Leverer |
|---|---|---|---|---|---|
| WP0a | (måling for …organizer-trusted-issuer) | Claude, kø på Mac | Ny XCTest i CellBase: to konsistente arrangørbevis fra en utsteder uten mandat. Kjøres på main 026c8e75 og skal være **rød**. Ingen endring i `Sources/`. **Blir den grønn** (hullet finnes ikke som antatt): stopp og si fra til deg | test.kobling.organizer-foreign-issuer (rød) | TESTRESULT.md#k1 |
| WP0b | (måling for …organizer-trusted-issuer) | Deploy, lesejobb på staging og prod | Tell, uten å lese innhold: (1) hvor mange identiteter har nøkkelstiene `identity.proofs.conference.organizer.sameEntity` eller `identity.proofs.conference.roles.*.organizer.admin`; (2) hvor mange konferanser mangler lagret nøkkel for eier eller for stabil arrangør. **Er (1) eller (2) over 0, eller får ikke Deploy telt:** WP1 bygges og testes på gren, men ingenting går mot staging før du har sett tallet | TESTRESULT.md#bruk | TESTRESULT.md#bruk |
| WP0c | (måling for …organizer-fresh-key-proof) | Claude, lesing | Bekreft for hvert av de fem kallstedene i CellScaffold og kopiene i ConferenceScaffold at forespørreren kommer over broen med `BridgeIdentityVault`, og finn kallsteder der forespørreren kan være en lokal identitet med eget hvelv (da beviser signaturen bare vertens hvelv) | handoff/WP0c.md | handoff/WP0c.md |
| WP1a | …organizer-trusted-issuer | Claude, kø på Mac | CellBase: bevisparet gir alltid avslag (`organizerProofPairClosed`). Eier og stabil arrangør krever lagret nøkkel og sammenlignes på nøkkel. Den eksisterende testen `testOrganizerAccessVerifierGrantsCredentialBackedRequester` (`ConferenceOrganizerAccessModelsTests.swift:153`) endres i samme commit til å forvente avslag (beslutning 1) | se casetabellen | TESTRESULT.md#k1 |
| WP1b | …organizer-proof-purpose | Claude, kø på Mac | Egen avslagskode for hvert avslag i A1 (ikke samlekoden `invalidRoleGrantCredential`). Kodene for nøkkelbevis kommer i WP2 | test.kobling.organizer-codes (A1-delen) | TESTRESULT.md#h7 |

Bygg: bare gjennom køen på /Volumes/HavenBygg med START/FRIGITT i KOORDINERING; `swift build --build-tests` og `swift test --filter ConferenceOrganizerAccessModelsTests` pluss full CellBase-suite uten nye feil.
Git: CellProtocol-gren `claude/konferanse-arrangor-k1` pushes til GitHub (beslutning 2). Det starter ingen Actions: CellProtocols arbeidsflyter kjører bare på pull request og push til main (målt i `.github/workflows/` på main 17.12). Ingen PR og ingen landing før G3.

### Casetabell (contract → test)

| Case i contract | Test | Forventet |
|---|---|---|
| owner-with-key-proof (lagret nøkkel matcher; nøkkelbevis legges til i WP2) | testOrganizerAccessVerifierGrantsDirectOwner (finnes, uendret) | tilgang |
| owner-without-stored-key | test.kobling.organizer-no-admin-key | avslag, `ownerIdentityProofRequired` |
| owner-uuid-other-key | testOrganizerAccessVerifierRejectsDirectOwnerWithWrongKey (finnes, uendret) | avslag, `requesterBindingMismatch` |
| stable-organizer-with-key-proof (lagret nøkkel matcher) | test.kobling.organizer-stable-ok (ny) | tilgang |
| stable-organizer-without-stored-key | test.kobling.organizer-stable-no-key (ny) | avslag, `stableIdentityProofRequired` |
| proof-pair-foreign-issuer | test.kobling.organizer-foreign-issuer | avslag, `organizerProofPairClosed` |
| proof-pair-owner-issuer | test.kobling.organizer-pair-closed (endret fra testOrganizerAccessVerifierGrantsCredentialBackedRequester) | avslag, `organizerProofPairClosed` |
| no-key-proof, key-proof-* (fem caser) | WP2-testene | avslag med egen kode |

| WP2 | …organizer-fresh-key-proof | Claude, kø på Mac | Arrangørbeslutningen kaller den eksisterende opphavssjekken (utfordring til klienten over broen) for eier og stabil arrangør før tilgang, med konferanse, handling og mottaker i utfordringen. Ingen nytt format på ledningen. Brukte engangsverdier avvises; lageret ryddes ved oppslag, ingen tidtaker | organizer-copied-identity, organizer-challenge-replay, key-proof-wrong-conference/-action/-audience; diff-sjekk for polling | TESTRESULT.md#h7 |
| WP3 | …organizer-own-authority | Claude, kø på Mac | CellScaffold peker på ny CP. Forhåndsvisningens persona-oppsett skriver ikke lenger bevispar og bruker eier eller stabil arrangør. `requesterProvesControl` i CellScaffold erstattes av CellBase-sjekken. ConferenceScaffold: pinløft som egen PR | CS-tester for de fem kallstedene; full CS-gate på haven-bygg | TESTRESULT.md#cs |
| WP4 | …organizer-own-authority | Deploy + syntetisk testpar | Staging: bevispar fra fremmed utsteder avslås, kopiert identitet avslås, eier med nøkkelbevis får tilgang | ACCEPT.md#skive1 | ACCEPT.md#skive1 |

## Lanebilde

```
Kjetil   : [G2]──────────────────────────────────────────────────[G3]
Claude   : [WP0a rød]─[WP0c]─[WP1a]─[WP1b]─[WP2]─[WP3]──┐
Kø (Mac) :     bygg           bygg   bygg        bygg  bygg  │
Deploy   : [WP0b telling]                           [gate+image]─[WP4]
```

## Beslutningspakke (alt jeg trenger av ja helt til prod)

1. **Endre én eksisterende test**, `testOrganizerAccessVerifierGrantsCredentialBackedRequester`, slik at et bevispar gir avslag. Følger av G1-valg 1. Forslag: ja.
2. **Push av grener uten PR:** CellProtocol `claude/konferanse-arrangor-k1` (starter ingen Actions) og CellScaffold-grenen for pinløftet. Forslag: ja.
3. **Lesejobb hos Deploy på staging og prod** som bare teller (WP0b). Forslag: ja.
4. **Stoppregler:** WP0a grønn på main → stopp. WP0b over 0 eller ikke telt → ingenting mot staging før du har sett tallet. WP0c finner et kallsted med lokal identitet → jeg sier fra før WP2. Forslag: ja.
5. **Staging:** Deploy kjører gate og image på haven-bygg (0 GitHub-minutter) og setter CellScaffold på staging når gaten er grønn; Deploys syntetiske testpar sjekker. Forslag: ja.
6. **ConferenceScaffold (DiMy-io):** pinløft som egen PR, ingen utsetting. Sjekker arbeidsflytene der før PR og sier fra hvis den starter Actions. Forslag: ja.
7. **Prod med betingelse:** setningen du kan skrive selv: «Prod når akseptsteg 1–3 er grønne på staging for CP-SHA X og CS-SHA Y.»

Sier du «G2 godkjent», gjelder 1–6. Punkt 7 krever at du skriver setningen.
