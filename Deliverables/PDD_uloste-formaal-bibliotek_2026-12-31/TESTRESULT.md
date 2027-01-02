# TESTRESULT: «Dette kan HAVEN bli»

Koden er CellScaffold PR #675, commit `354bb59d`. Den inneholder PR #674 (`a61d30e3`). Begge er grønne i CI. Ingenting er slått sammen eller satt i drift.
Utdrag av loggen: [maaling/ci/675-354bb59d.txt](maaling/ci/675-354bb59d.txt).

## build
Grønn. CI bygger alle mål i CellScaffold på Linux (run 53220767998). Binding på Macen er ikke bygget med dette ennå.

## regression
Grønn. Alle 53 bolker med Swift-tester er grønne: 4718 tester bestått, 27 hoppet over, 0 feilet. En av de 27 er ny her: bildedumpen `testDumpStatesForRendering`, som bare kjøres når noen ber om bilder. De 26 andre er ikke undersøkt. Nettleserprøvene er også grønne (9, 14, 79, 85 og 1).

Første kjøring hadde to feil, og begge er rettet:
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
Grønn: `testJoinSendsExactlyWhatWasShownWithThePurpose`, `testRevokedInboxKeepsChoicesAndRetrySendsOnce`, `testMessageWithLostReceiptIsSentOnlyOnceAfterARestart`.

## own
Grønn: `testOwnProposalIsSentWithoutARef`. Forslaget sendes uten ref. Det legges ikke automatisk i `purpose://open.`, for Kjetil avgjør om det løftes inn (PLAN.md, WP4).

## profile
Grønn: `testBrowsingIsNeverStoredAndSignsNothing`.

## auth
Grønn: `testAStrangerCanNeitherReadNorAct`.

## load-time
Ikke målt.

## reachability
Ikke kjørt. Testen ligger i Binding og må kjøres på Macen.

## contract
Ikke kjørt: `checks/validate_contract.py` finnes ikke i denne mappen. Kontrakten er skrevet, og cellens ekte tilstand er sammenlignet felt for felt med den bildene er laget av, i seks tilstander.
