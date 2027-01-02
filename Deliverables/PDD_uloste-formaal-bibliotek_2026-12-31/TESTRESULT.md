# TESTRESULT: «Dette kan HAVEN bli»

Koden er CellScaffold PR #675, commit `e4923d49`, grønn i CI. Den inneholder PR #674 (`a61d30e3`, også grønn) og rettelsene etter prøven i HAVEN-appen. Ingenting er slått sammen eller satt i drift.
Utdrag av loggen: [maaling/ci/675-e4923d49.txt](maaling/ci/675-e4923d49.txt). Kjøringen før rettelsene: [675-354bb59d.txt](maaling/ci/675-354bb59d.txt).

## build
Grønn. CI bygger alle mål i CellScaffold på Linux (run 53259801807). Binding er bygget på Macen for app-prøven, uten endringer i Binding.

## regression
Grønn. Alle 53 bolker med Swift-tester er grønne: 4720 tester bestått, 27 hoppet over, 0 feilet. En av de 27 er ny her: bildedumpen `testDumpStatesForRendering`, som bare kjøres når noen ber om bilder. De 26 andre er ikke undersøkt. Nettleserprøvene er også grønne (9, 14, 79, 85 og 1).

Den første kjøringen av #675 hadde to feil, og begge er rettet:
- Flaten kunne deles gjennom eierens publiserte katalog. Det skal den ikke, for den er personens egen. Rettet i koden (`a61d30e3`).
- Testen av Butler-knappen brukte fire meldinger der Butler alt har et annet svar. Rettet i testen (`354bb59d`).

## honest
Grønn for koden: `testEveryPurposeSaysItIsNotMadeAndOffersNoSurface`. Fem lesere er ikke spurt. Det hører til prøvegruppen.

## solved
Grønn: `testASolvedPurposeLeavesAndMustNameARealSurface`, `testApprovedSurfaceIsPublishedAndSolvedPurposesPointAtRealSurfaces`, `testASolvedPurposeIsNeverOffered`.

## browse
Ikke kjørt. Trenger fem brukere i prøvegruppen.

## butler
Grønn: `testOffersOnlyReplaceAnswersWhereButlerHadNothing` og `testTheButtonOpensTheLibraryOnThePurpose`.

| 200 meldinger | Gjenkjenneren alene | I Butler |
|---|---|---|
| Gjelder ikke biblioteket, men fikk tilbud | 3 av 115 | 0 av 115 |
| Gjelder biblioteket, riktig formål | 25 av 85 | 9 av 85 |
| Gjelder biblioteket, feil formål | 6 av 85 | 1 av 85 |

Gjenkjenneren finner et formål i 31 av de 85. I 21 av dem beholder Butler svaret sitt fra før: 10 `unknown/low_confidence`, 8 `unknown/needs_clarification`, 2 `resource_match/suggested`, 1 `create_poll/needs_invite`. Det følger regelen i planen om at svar Butler alt har, ikke røres. Meldingene er syntetiske.

## join
Grønn: `testJoinSendsExactlyWhatWasShownWithThePurpose`, `testRevokedInboxKeepsChoicesAndRetrySendsOnce`, `testMessageWithLostReceiptIsSentOnlyOnceAfterARestart`, `testTextThatArrivesJustAfterTheButtonIsSent`. Den siste er rød når ventetiden i cellen tas bort.

## own
Grønn: `testOwnProposalIsSentWithoutARef`. Forslaget sendes uten ref. Det legges ikke automatisk i `purpose://open.`, for Kjetil avgjør om det løftes inn (PLAN.md, WP4).

## profile
Grønn: `testBrowsingIsNeverStoredAndSignsNothing`.

## auth
Grønn: `testAStrangerCanNeitherReadNorAct`.

## load-time
Målt på staging 2027-01-02: 6,9 s fra Biblioteket. Direkte 8,4 s første gang og 2,9 s de tre neste.

## reachability
`testNoLocalSurfaceHidesItsOwnWaysIn` er grønn i Binding, men dekker ikke denne flaten, for den ligger ikke lokalt i appen. Samme sjekk brukt på skjelettet vårt ga 0 funn i runde 1. Den fanget ikke nivåknappene som var tomme, så trykkene under `app` er det sterkere beviset.

## contract
Ikke kjørt: `checks/validate_contract.py` finnes ikke i denne mappen. Kontrakten er skrevet, og cellens ekte tilstand er sammenlignet felt for felt med den bildene er laget av, i seks tilstander.

## app
Prøvd i Bindings egen visning på Macen med en prøvecelle, i 1180×820 og 390×844. Runde 1 fant sju avvik ([rapport](app-proeve/RAPPORT.md)). Runde 2 prøvde rettelsene ([rapport](app-proeve/runde-2/RAPPORT.md)).

| Avvik | Status |
|---|---|
| Nivåknappene var tomme og døde | Rettet. `minHeight` på rutenettet ble prøvd i appen i runde 2 |
| Det som sendes, ble ikke vist | Rettet |
| Siste tekst falt ut når man trykket straks | Rettet med 400 ms ventetid i cellen. I appen kom teksten inntil 228 ms etter knappen. Ikke målt over nett |
| Temavalget viste «Velg» | Rettet |
| Søket starter først med Enter | Ikke rettet. Krever endring i appen |
| Flaten rullet ikke | Rettet |
| Flaten var for bred på mobil | Rettet. 367 av 390 punkter |

Ikke prøvd: den ekte cellen i appen, veien fra staging, ekte iPhone og simulator.

## staging
Prøvd i nettflaten på staging 2027-01-02 med en testkonto, med #674 og #675 (main `a5f09bed`). Drift er ikke rørt.

Virket: flaten finnes i Biblioteket med 130 formål og 13 temaer, og hele teksten, også siste ord, nådde cellen når man trykket straks.

| Funn | Status |
|---|---|
| Flaten ble tom etter første handling. Cellen svarte bare «ok», og nettverten bruker svaret som ny tilstand | Rettet i #676. Ikke prøvd på staging ennå |
| Søket endret lista først etter Enter | Rettet i #676 med samme endring. Ikke prøvd på staging ennå |
| Butler spurte «Hva prøver du å få gjort?» på «Kan du finne noen å kjøre sammen med til treningen?» | Rettet i #676. Endrer regelen over: tilbudet går nå foran dette spørsmålet. Venter på CI |
| Et prøvebidrag ble avvist, og ingenting ble sendt. Innboksen er ikke opprettet på staging | Driftssteg som venter på Kjetils ja |

#676 har en ny nettlesertest med den ekte flaten i den ekte nettverten: 3 av 3 grønne. To av dem er røde med det gamle svaret.

Ikke prøvd på staging: HAVEN-appen, mobil bredde, tilbudet fra Butler og å lese et bidrag under «Mine meldinger».
