# PLAN — konferanse godtar identitetskobling, skive 1

Skive 1 lukker K1 og H7: arrangørveien med løse bevispar stenges, og hver arrangørhandling krever ferskt nøkkelbevis fra klienten.
Skive 2 (rolleavtaler, delegering, krypterte bevis) og skive 3 (kobling, tilbakekalling, polling) får egne planer etter at skive 1 er på staging (regel C).

**G2 nå gjelder bare del 1 (WP0a–WP1b).** Del 2 (WP2–WP4) legges fram for deg som G2b når WP0c er ferdig, fordi ferskt nøkkelbevis fra klienten nesten sikkert krever at en utfordring sendes ut til klienten og en signatur kommer tilbake. Det er nytt format på ledningen, og kanskje nytt API i CellBase som ConferenceScaffold også bruker.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå (G2) | Svar på beslutningspakken for del 1 nederst | Så del 1 kan gå uten flere spørsmål |
| Etter WP0c (G2b) | Godkjenn del 2: utfordring til klienten, utsetting, prod-betingelse | Formatet på ledningen er ditt valg |

## Del 1 — arbeidspakker (G2 nå)

| WP | purposeRef | Utfører | Hva | Test | Leverer |
|---|---|---|---|---|---|
| WP0a | (måling for …organizer-trusted-issuer) | Claude, kø på Mac | Ny XCTest i CellBase: to konsistente arrangørbevis fra en utsteder uten mandat. Kjøres på main 026c8e75 og skal være **rød**. Ingen endring i `Sources/`. **Blir den grønn** (hullet finnes ikke som antatt): stopp og si fra til deg | test.kobling.organizer-foreign-issuer (rød) | TESTRESULT.md#k1 |
| WP0b | (måling for …organizer-trusted-issuer) | Deploy, lesejobb på staging og prod | Tell, uten å lese innhold: (1) hvor mange identiteter har nøkkelstiene `identity.proofs.conference.organizer.sameEntity` eller `identity.proofs.conference.roles.*.organizer.admin`; (2) hvor mange konferanser mangler lagret nøkkel for eier eller for stabil arrangør. **Er (1) eller (2) over 0, eller får ikke Deploy telt:** WP1 bygges og testes på gren, men ingenting går mot staging før du har sett tallet | TESTRESULT.md#bruk | TESTRESULT.md#bruk |
| WP0c | (måling for …organizer-fresh-key-proof) | Claude, lesing | Hvor bevises forespørrerens nøkkel i dag, før de fem kallstedene i CellScaffold og i ConferenceScaffold? Hjelperen `requesterProvesControl` i `ConferenceOrganizerAccessSupport.swift:139–179` signerer med vertens hvelv og beviser derfor ikke at klienten har nøkkelen; den teller ikke. Resultat: forslag til utfordring og signatur fra klienten, med fil:linje, og hvilke API-er og repoer det berører | handoff/WP0c.md | handoff/WP0c.md, grunnlag for G2b |
| WP1a | …organizer-trusted-issuer | Claude, kø på Mac | CellBase: bevisparet gir alltid avslag (`organizerProofPairClosed`). Eier og stabil arrangør krever lagret nøkkel og sammenlignes på nøkkel. Den eksisterende testen `testOrganizerAccessVerifierGrantsCredentialBackedRequester` (`ConferenceOrganizerAccessModelsTests.swift:153`) endres i samme commit til å forvente avslag (beslutning 1) | se casetabellen | TESTRESULT.md#k1 |
| WP1b | …organizer-proof-purpose | Claude, kø på Mac | Egen avslagskode for hvert avslag i A1 (ikke samlekoden `invalidRoleGrantCredential`). Kodene for nøkkelbevis kommer i del 2 | test.kobling.organizer-codes (A1-delen) | TESTRESULT.md#h7 |

Bygg: bare gjennom køen på /Volumes/HavenBygg med START/FRIGITT i KOORDINERING; `swift build --build-tests` og `swift test --filter ConferenceOrganizerAccessModelsTests` pluss full CellBase-suite uten nye feil.
Git: CellProtocol-gren `claude/konferanse-arrangor-k1` pushes til GitHub (beslutning 2). Det starter ingen Actions: CellProtocols arbeidsflyter kjører bare på pull request og push til main (målt i `.github/workflows/` på main 17.12). Ingen PR og ingen landing i del 1.

### Casetabell (contract → test), del 1

| Case i contract | Test | Forventet |
|---|---|---|
| owner-with-key-proof (uten nøkkelbevis i del 1: lagret nøkkel matcher) | testOrganizerAccessVerifierGrantsDirectOwner (finnes, uendret) | tilgang |
| owner-without-stored-key | test.kobling.organizer-no-admin-key | avslag, `ownerIdentityProofRequired` |
| owner-uuid-other-key | testOrganizerAccessVerifierRejectsDirectOwnerWithWrongKey (finnes, uendret) | avslag, `requesterBindingMismatch` |
| stable-organizer-with-key-proof (lagret nøkkel matcher) | test.kobling.organizer-stable-ok (ny) | tilgang |
| stable-organizer-without-stored-key | test.kobling.organizer-stable-no-key (ny) | avslag, `stableIdentityProofRequired` |
| proof-pair-foreign-issuer | test.kobling.organizer-foreign-issuer | avslag, `organizerProofPairClosed` |
| proof-pair-owner-issuer | test.kobling.organizer-pair-closed (endret fra testOrganizerAccessVerifierGrantsCredentialBackedRequester) | avslag, `organizerProofPairClosed` |
| no-key-proof, key-proof-* (fem caser) | del 2 | — |

## Del 2 — skisse (G2b etter WP0c, ikke godkjent nå)

| WP | purposeRef | Hva |
|---|---|---|
| WP2 | …organizer-fresh-key-proof | Utfordring til klienten og signatur tilbake, engangslager som ryddes ved oppslag (ingen tidtaker). Tester: organizer-copied-identity, organizer-challenge-replay, key-proof-wrong-conference/-action/-audience |
| WP3 | …organizer-own-authority (forelder: samler A1–A2 i scaffoldene) | CellScaffold peker på ny CP. Forhåndsvisningens persona-oppsett skriver ikke lenger bevispar. Utfordringshjelperen som signerer hos verten, fjernes. Klienten for arrangørflatene signerer utfordringen. ConferenceScaffold: pinløft og samme klientendring |
| WP4 | …organizer-own-authority | Staging med syntetisk testpar; prod-betingelse |

G2b vil spørre om: format på ledningen, API-endring og PR i ConferenceScaffold, push og PR i CellScaffold (og hvor mange Actions-kjøringer det gir), utsetting på staging, hvem sjekker staging, prod-betingelse.

## Lanebilde

```
Kjetil   : [G2 del 1]──────────────────────[G2b del 2]───────────────[G3]
Claude   : [WP0a rød]─[WP0c]─[WP1a]─[WP1b]─┘  [WP2]─[WP3]──┐
Kø (Mac) :     bygg           bygg   bygg        bygg  bygg  │
Deploy   : [WP0b telling]                           [gate+image]─[WP4]
```

## Beslutningspakke for del 1

1. **Endre én eksisterende test**, `testOrganizerAccessVerifierGrantsCredentialBackedRequester`, slik at et bevispar gir avslag. Følger av G1-valg 1. Forslag: ja.
2. **Push av CellProtocol-grenen** `claude/konferanse-arrangor-k1` til GitHub, uten PR. Starter ingen Actions. Forslag: ja.
3. **Lesejobb hos Deploy på staging og prod** som bare teller (WP0b), uten å lese innhold. Forslag: ja.
4. **Stoppreglene** i WP0a (grønn på main → stopp) og WP0b (over 0 eller ikke telt → ingenting mot staging før du har sett tallet). Forslag: ja.

Sier du «G2 godkjent», gjelder 1–4, og bare for del 1. Ingenting går til staging eller prod før G2b.
