# Egenkontroll mot rotformålet (regel 18.12.2026)

Utfører: Claude, tråd «Lag hologramrom for studentene». Skrevet 2026-12-18 etter G2 og første kodeomgang.

**Kilde:** CellProtocolDocuments `origin/main` 31c14a20. Lest: Book 23 §1 og §5, og nodene `purpose://root`, `human-agency`, `self-determination.data` med barna `duration`, `exercisability`, `entity-anchor`, `locality`, `manner` og `recipients` i `haven_purpose_knowledge_base_v0.json`. Kildehull: jeg har ikke lest barna under `recipients` og `locality` linje for linje.

## Hvem skal kunne gjøre hva

- **Eieren** (en student med HAVEN-konto) kan bruke sin egen Butler på et annet nettsted uten å gi nettstedet innloggingen, samtalen eller utkastene. Hun ser hvilke nettsteder som har tilgang under Min Butler › Tilkoblinger. Hun kan trekke én eller alle tilbake, og dette virker straks. Hennes egen HAVEN-tilgang endres ikke. Tilgangen varer høyst én time og forsvinner når fanen lukkes.
- **Nettstedet** kan bare åpne og lukke panelet, sette lyst eller mørkt tema og *tilby* tekst. Teksten havner i utkastet bare når eieren trykker «Legg i utkastet».
- **Panelets tilgang** kan bare brukes til fire Butler-kall (state, submit, action og logout). Den avvises av resten av HAVEN, er bundet til en nøkkel som ikke kan kopieres ut av rammen, og stopper når nettstedet tas av listen.
- **Deploy** bestemmer hvilke nettsteder som er godkjent (`HAVEN_BUTLER_EMBED_SITES`).

## Beslutningen det endrer

Formålene `exercisability` og `recipients` avgjorde valget mellom å laste Butler direkte inn i nettstedets side (iterasjon 1) og en ramme fra egen opprinnelse med egen, smal tilgang (iterasjon 2, godkjent). Med iterasjon 1 ville nettstedet kunne lese alt eieren skrev, og eieren ville ikke kunne se eller trekke tilbake tilgangen. `duration` ga høyst én time og ingen lagret tilgang i nettleseren.

## Prøver som kan vise at jeg tar feil

| Påstand | Prøve | Status |
|---|---|---|
| Nettstedet kan ikke lese rammen | Nettleserprøve: `contentWindow.HavenButlerEmbed` fra nettstedet gir SecurityError | grønn (etterligning, 18.12) |
| Rett eier kommer inn via samtykke | Nettleserprøve: 401 før, samtykke, 200 etter. DPoP-signatur kontrollert med Node crypto | grønn (etterligning) |
| Panel-tilgangen gir ikke HAVEN-tilgang | `testPanelTokenIsRefusedByTheRestOfHAVEN` (401 på /butler/api/state) | skrevet, kø-jobb butler-embed-r1 |
| En annen kan ikke trekke tilbake min tilkobling, og eierens tilbaketrekking virker straks | `testRevocationIsPerOwnerAndImmediate` | skrevet, kø |
| Stjålet kode eller tilgang er verdiløs uten nøkkelen | `testNonceTransactionRedeemAndKeyBinding`, `testTokenWorksOnlyWithItsKeyAndStopsWhenRevokedOrSiteRemoved` | skrevet, kø |
| Tilgangen stopper når nettstedet tas av listen | samme test | skrevet, kø |
| Rammen kan ikke brukes som falsk samtykkeside | `testFrameOriginServesOnlyEmbedPathsAndFrameRefusesTopLevel` og nettleserprøve | nettleser grønn, Swift i kø |
| Eieren ser og trekker tilbake på staging | Testparet på staging (AP7) | ikke prøvd (venter på Deploy) |

## Ikke prøvd

Ekte Safari på Mac og iPhone. Chrome med tredjepartskapsler blokkert. Ekte passkey-innlogging. Tilkoblingssiden i nettleser. At «Legg i utkastet» faktisk legger tekst i Butler-utkastet (`insertDraft`). Testtallet for hele CellScaffold-gaten.
