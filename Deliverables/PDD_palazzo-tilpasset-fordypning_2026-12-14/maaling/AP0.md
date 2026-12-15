# AP0 — måling før kode (2026-12-14, Claude, lest i PalazzoScaffold origin/main 7ddebdb)

Hva som er **lest i kode** og hva som er **målt på kjørende tjeneste** holdes adskilt.

| Spørsmål | Funn | Grunnlag | Status |
|---|---|---|---|
| (a) Hva gir `insight.interests` for testgjest A på staging før og etter en reaksjon? | Ikke målt. Krever innlogget testpar på staging (Deploy holder paret, regel E). | — | **ikke målt**; tas i AP7-forberedelsen sammen med Deploy |
| (b) Kan PalazzoScaffold lese en celle i CellScaffold? | Ja i kode: `configure.swift` registrerer `resolver.registerRemoteCellHost(<PALAZZO_HAVEN_HOST>)` slik at PZ kan adressere `cell://<haven-host>/…` (kommentaren nevner `EntityAnchor`). Det er altså en utgående vei fra PZ til HAVEN-verten. At bibliotekarcellen kan nås den veien, med hvilken identitet og om svaret kommer, er ikke prøvd. | PZ `Sources/App/configure.swift:83–87`, `Support/PalazzoScaffoldContract.swift:277` | **lest, ikke kjørt**. Planens punkt 3 (ny utgående bro) trengs trolig ikke; AP6 bruker den registrerte verten. Prøves med én lesing i AP5/AP6 før noe annet bygges på den |
| (c) Finnes «gjesten er her i huset»? | Delvis: huset fører besøksfakta med `attendance: expected / arrived / noShow / finished` (`PalazzoPilotJourney`), satt manuelt av huset. Typen sier selv: «No guest name, notes, contact data». Om et besøk kan knyttes til gjestens identitet, slik et vilkår må, er ikke funnet. | PZ `Models/PalazzoPilotJourney.swift:125–145`, `Cells/PalazzoHouseCell+PilotRatings.swift:27` | **lest**. Etter svar 6A: vilkåret bruker aktiv /visitt-økt nå; «ankommet» kobles på når et besøk kan bindes til gjesten uten at huset lagrer mer om henne. Føres som åpent punkt i AP1b |
