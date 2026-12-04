# Rettinger etter gjennomgangen 04.12 (review-fix-1204)

Ti funn fra gjennomgangen. Alle er rettet eller tatt hånd om. Ingen rader merket «trenger ditt ja» er rørt. Ingenting er flettet, tagget eller lagt ut, og ingen PR er åpnet.

## Hoder etter rettingene (lokalt = origin, lest med `git ls-remote origin`)

| Repo | Gren | Før | Etter |
|---|---|---|---|
| CellProtocol | `claude/cellbase-group-entity` | `b49f32f` | `7090ad4` (4 commits) |
| PyCellProtocol | `claude/group-entity-parity-a` | `b599dca` | `47d167f` (1 commit) |
| GoCellProtocol | `claude/group-entity-parity-a` | `93dddae` | `a4025fb` (1 commit) |
| CellScaffold | `claude/gruppeentitet-vertskobling` | `b40958ed` | `63fdc731` (1 commit, pinner fortsatt CP `4b8d851`) |

Commits siden merge-basen med `origin/main`: CP 190, PY 14, GO 13, CS 33. Ingen har `Signed-off-by`.

## Funn for funn

| # | Funn | Hva er gjort | Hvor |
|---|---|---|---|
| 1 | `testARoleCheckMakesNoCallToTheGroup` beviste ingenting | Utsteder-DID leses én gang før løkkene. Etter første refresh tas gruppecellen og hvelvcellen av nodens resolver (premiss sjekket: `liveGroup` og `liveVault` gir nil), og prosessens resolver byttes til en `MockCellResolver` uten celler. Så: 50 sjekker `valid`, klokka forbi vinduet, 50 sjekker `unknown`, hentetelleren står på 1. Dokumentet sier nå bare det testen viser | CP `caa1faf`; `Tests/CellBaseTests/GroupEntity/GroupStatusMirrorTests.swift`, `Docs/GroupEntity_Consumer_Role_Check.md` |
| 2 | Steg 2 i I6-8-sjekklista kunne ikke skille feilene | Lest i koden: ruten `/browserhead/cells/:cellId/:keypath` kaster `CellBaseError.noTargetMeddleCell` eller `CellAuthorizationError.denied`; ingen av dem er `AbortError` eller `DebuggableError`, CS har ingen egen `ErrorMiddleware`, og bildene starter med `--env production`. Da gir Vapor `{"error":true,"reason":"Something went wrong."}` (HTTP 500) for begge (`ErrorMiddleware.swift:36-39`). Et svar som går gjennom, tegnes med `orchestrator.leaf`, som bare leser `uuid` og har tom `<body>`, så verdien vises ikke. Ny tabell: generisk feil sender Kjetil til steg 4 (serverloggen, der Vapor logger den egentlige feilen, `ErrorMiddleware.swift:43`). Ikke prøvd mot staging | PDD `I6-8-sjekkliste.md`, steg 2 og 4 |
| 3 | Bare `ready` ble lest som genesis | Ny tabell: ingen rader, eller bare `awaiting_genesis` (listes i raden), lar gaten bestå. Alle andre statuser (`ready`, `stopped`, `refused:<kode>`, ukjent) og alle rader vi er usikre på stopper gaten | PDD `I6-8-sjekkliste.md`, steg 2 og 4 |
| 4 | PR-utkastene var utdaterte | Hoder, commit-tall, testtall og fixturkilde oppdatert fra loggene under | PDD `pr-utkast/CellProtocol.md`, `PyCellProtocol.md`, `GoCellProtocol.md` |
| 5 | STATUS-tabellen og Book §10 viste gamle hoder | Tabellen har nå både nye hoder og hodene før testcommitene 04.12. Book viser nye hoder og sier at CS pinner `4b8d851` | PDD `STATUS.md`; `Book/07_Scaffold_Runtime.md:405-411` |
| 6 | CS-utkastet sa at evidensen gjaldt CP som flettes | Utkastet sier nå at all CS-evidens gjelder pinnen `4b8d851`, at `git diff --stat 4b8d851 7090ad4 -- Sources` er tom, og at pinnen må flyttes til CP-commiten som flettes og riggen kjøres på nytt før fletting | PDD `pr-utkast/CellScaffold.md` |
| 7 | `testNoGroupSurfaceIsAWayIntoTheMembershipCell` var nesten tautologisk | Testen krever nå for hver flate og hver renderer-kontekst (ingen, root, rad) at ingen nåbar handling starter med `membership.` og at alle starter med `group.` | CP `b3c1b3d`; `GroupSurfaceReachabilityTests.swift` |
| 8 | `invitationAccepted` slo opp mottakeren på nytt | Resolveren husker mottakeren `resolve` fant, per spørrer og referanse, i 60 sekunder (høyst 1024 oppføringer). `invitationAccepted` rett etter spør kilden som fant den, om den mottakeren, uten nytt oppslag. Fant to oppslag ulike mottakere, sies ingenting (nil). Uten en `resolve` først virker det som før. To nye tester. En CP-protokollendring (sende mottakeren inn) er ikke gjort; den hører til når en ekte invitasjonskilde kommer | CS `63fdc731`; `GroupRecipientDirectoryResolver.swift`, `GroupRecipientInvitationTests.swift` (`testTheAcceptanceIsAboutTheRecipientResolveFound`, `testTwoLookupsThatFoundDifferentRecipientsSayNothing`) |
| 9 | Dokumentene sa som fakta at kvotetjenesten svarer `role_status_unknown` | Begge sier nå «er spesifisert til å svare», viser til `FORMAALSSPEC.md`, testen `test.ge.status-offline`, og Mistral-kvote-PDD-en, og sier at tjenesten ikke er bygget | CP `caa1faf` (engelsk), `0cf44ea` (norsk) |
| 10 | `stranger` var carol, som er moderator i andre tester | PY og GO bruker mallory. Fixturbeskrivelsen sier «party mallory», endret i CP og kopiert byte-likt | CP `7090ad4`; PY `47d167f`; GO `a4025fb` |

## Porter

| Kjøring | Revisjon | Resultat | Kilde |
|---|---|---|---|
| CP Swift 6.1, `ge-filter-full.txt` | CP `7090ad4` (arbeidstre) | 624 tester, 2 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test61-full-fix.log:1477` |
| CP Swift 6.4, `ge-filter-full.txt` | samme | 624 / 2 / 0 | `/home/user/cpwt/ge-gate/test64-full-fix.log:1476` |
| CP Swift 6.1, hele (filter `.`), første løp | samme | krasj, signal 11, i `FeedAuthorizationRegistryTests.testBurstKeepsOrderAndPropagatesNormalCompletion` (ikke i filteret, kjent ustabil, se `cp-tests.md:11`) | `/home/user/cpwt/ge-gate/test61-whole-fix.log:677-681` |
| CP Swift 6.4, hele, første løp | samme | krasj, signal 11, i samme test | `/home/user/cpwt/ge-gate/test64-whole-fix.log:676-680` |
| CP Swift 6.1, hele, andre løp uten endring | samme | 1002 / 2 / 0 | `/home/user/cpwt/ge-gate/test61-whole-fix-rerun.log:2585` |
| CP Swift 6.4, hele, andre løp uten endring | samme | 1002 / 2 / 0 | `/home/user/cpwt/ge-gate/test64-whole-fix-rerun.log:2584` |
| PY `pytest`, ren venv med `.[scaffold,dev]` | PY `47d167f` | 574 bestått | `/home/user/orgrig/revfix-py-test.log:9` |
| GO `go test -count=1 -v ./...` og `go vet ./...` | GO `a4025fb` | 121 PASS, 1 SKIP, 0 FAIL (toppnivå); vet rent | `/home/user/orgrig/revfix-go-test.log` |
| CS-riggen sk919, Swift 6.1 | CS `63fdc731`, CP-pin `4b8d851` | 92 testtilfeller bestått, 0 feil, 0 hoppet over (før: 90) | `/home/user/orgrig/revfix-t61.log` |
| CS-riggen sk919, Swift 6.4 (`--scratch-path .build64`) | samme | 92 / 0 / 0 | `/home/user/orgrig/revfix-t64.log` |
| `diff -r` fixturer CP mot PY og mot GO | over | ingen forskjell, 225 filer | `/home/user/orgrig/revfix-diff.log` (tom) |

De nye og endrede testene er bestått i begge filterløpene: `GroupStatusMirrorTests.testARoleCheckMakesNoCallToTheGroup`, `GroupSurfaceReachabilityTests.testNoGroupSurfaceIsAWayIntoTheMembershipCell`, `OrganizationVaultTests.testAccessMatrixMatchesSharedTable` (`grep "passed"` i `test61-full-fix.log` og `test64-full-fix.log`).

## Merknad om LOCK for CP-porten

`/home/user/cpwt/ge-gate.sh` sletter alt i `ge-gate/` utenom `.build*`, `*.log` og `status*` ved start, også `LOCK`. En agent som lager `LOCK` før skriptet, mister den straks. Denne runden holdt `LOCK` på plass med en løkke som la den inn igjen hvert tredje sekund mens porten gikk. Skriptet bør spare `LOCK` (`! -name LOCK` i `find`), men det er ikke endret her.

## Ikke gjort

- Steg 2 i I6-8-sjekklista er lest i koden, ikke prøvd mot staging.
- CS-pinnen står fortsatt på CP `4b8d851`. Den flyttes før fletting (står i `pr-utkast/CellScaffold.md`).
- TESTRESULT.md og ACCEPT.md er ikke endret; tallene over er til orkestratoren.
