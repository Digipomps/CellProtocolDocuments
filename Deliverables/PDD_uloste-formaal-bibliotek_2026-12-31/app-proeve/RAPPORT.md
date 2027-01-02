# WP6: «Dette kan HAVEN bli» prøvd i HAVEN-appen

Dato: 2. januar 2027. Bare prøving. Ingen endring i appen, rendereren eller skjelettet.

**Flaten er ikke klar for appen.** Innholdet tegnes i alle åtte tilstander, og det meste av knappene virker. Men nivåknappene er tomme og døde, brukeren får ikke se hva som sendes, siste tekst kan falle ut ved rask sending, lange tilstander er kuttet på PC, og på mobil er flaten bredere enn skjermen.

## Hva som ble prøvd

| Del | Commit |
|---|---|
| Skjelett og tilstander, `claude/uloste-formaal-bibliotek-20261231` | `cfd2b83f5d225c78b72bfe9d72b634576f0b8f3d` |
| Binding `origin/main` | `b1b2c9025ffc00d0971b7f956471835bc257b633` |
| CellProtocol som Binding bygde med | `1734ce3fede0624e1ab6c513bb6d683baa4ec70f` |
| CellScaffold PR 675 (lest, ikke kjørt) | `354bb59d0f7419244a1fe2929c09a5e7d6809e2e` |

Skjelettet ble tegnet på macOS med appens `BindingSkeletonView`, i et vindu utenfor skjermen. En prøvecelle svarte med de åtte frosne tilstandene gjennom `cell:///Porthole`, slik produktflaten leser data. Størrelser: 1180×820 (PC) og 390×844 (mobilbredde, fortsatt på macOS). Bildene er sammenlignet med nettbildene i `images/` (v3 der den finnes, ellers v2).

## Hva som vises i hver tilstand

Tallet er tittelens plass i vinduet på PC. Minus betyr over kanten, altså ikke synlig.

| Tilstand | Tittel, PC | Innhold på PC | Mobilbredde |
|---|---|---|---|
| fylt | −56 | Vegg og «Alle formålene (130)» tegnes. Topp og bunn kuttet | Kuttet til høyre, listen under skjermen |
| apen | −328 | Detaljer i tredje nivå tegnes. Topp og bunn kuttet | Samme |
| bli-med | −445 | Bidragsvalg og tekstfelt tegnes. Det som sendes, vises ikke | Samme |
| kvittering | −265 | Kvitteringen tegnes. Topp og bunn kuttet | Samme |
| ingen-treff | 56 | Får plass. Det som sendes, vises ikke | Samme |
| forslag-sendt | 56 | Får plass. Kvitteringen MF-0002 vises | Samme |
| feil-lasting | 193 | Får plass. Feilboks og «Prøv igjen» vises | Kuttet til høyre |
| feil-sending | −477 | Feilboksen tegnes. Det som sendes, vises ikke | Kuttet til høyre, listen under skjermen |

Nivåknappene er tomme i alle tilstander der de finnes. Temavalget viser «Velg» i alle åtte.

## Avvik

Skjelettlinjer gjelder `skeleton/dette-kan-haven-bli.cellconfiguration.json`. `CA/` er CellProtocol `Sources/CellApple/Cells/Porthole/Utility Views/`, `SV` er `CA/Skeleton/Suggestion/SkeletonView.swift`.

### Mangler i appens renderer

1. **Nivåknappene har verken tekst eller virkning.** Fire fargede flater uten tekst og uten navn for skjermleser. Et trykk på knapp nummer to sendte ingenting. Skjelettet er gyldig (linje 124–132). Binding forbereder et rutenett på roten uten radens data og bytter ut etikett og payload: `Binding/SkeletonPresentationOverlayView.swift:308–313`, `594–651` og `653`. Rutenett inne i lister er ikke rammet.
2. **«Dette sendes til dem som driver HAVEN» viser «Innholdet er ikke tilgjengelig akkurat nå.»** Gjelder bli-med, feil-sending og ingen-treff. Sendeknappen virker likevel. Skjelettet peker på `uloste.state.sendes` inne i en rad (linje 675 og 1172). Nettet leter i roten når raden mangler verdien, appen gjør det ikke (`SV:1764–1799`). Kan trolig også unngås ved at cellen legger teksten i raden.
3. **Siste tekst kan falle ut.** Skriv og trykk «Bli med på dette» straks: `send` kom fram med tom tekst, og `settTekst` kom etterpå. Flaten viste kvittering. Med ett sekunds pause kom teksten med. Appen venter 180 ms før den lagrer (`SV:4217–4241`), og knappen venter ikke på det (`SV:1995–2008`). Nettet lagrer først.
4. **Temavalget viser alltid «Velg».** Appen godtar bare et objekt som valgt verdi (`CA/CellPickerView.swift:275–295`), cellen gir en streng. Ved valg skriver appen først til `uloste.state.valgtTema` (`CA/CellPickerView.swift:166–218`). Den skrivingen ga `notFound`, og i koden stopper feilen før `velgTema`. `velgTema` alene ble godtatt. De to skrivingene ble gjort direkte, ikke gjennom den ekte menyen. Mulig omvei i skjelettet: fjern `selectionStateKeypath` (linje 106). Ikke prøvd.
5. **Søket sendes bare med Enter.** Nettet søker mens man skriver. `SV:3724–3794`.

### Feil i skjelettet

6. **Ingen samlet rulling.** Roten er en `VStack` (linje 32). Bindings lerret ruller ikke for den. Høyt innhold blir midtstilt og kuttet i begge ender. Med hele skjelettet i en `ScrollView` kom tittelen på plass 36 i både fylt og bli-med. Ikke prøvd på nett.

### Skjelett og renderer sammen

7. **Flaten er 565 punkter bred på en skjerm på 390.** Veggen har fast bredde 520 (linje 289) og skal skjules ved høyst 450 (linje 292). Det skjer ikke i appen. Uten veggen går innholdet til 367 og får plass. Lesing av `Binding/SkeletonPresentationOverlayView.swift:18–90` tyder på at bredden måles på innholdet, som veggen selv har gjort bredt. Selve målingen er ikke logget. `ScrollView` alene hjelper ikke. Skjult vegg og `ScrollView` sammen ga riktig bredde og tittel, se `bilder/variant-rull-uten-vegg-*-mobil.png`.

### Små forskjeller i utseende

Bidragsknappene fyller hele bredden, nivåknappene er like brede, skillelinjene er lysere, trekanten foran formålene er mindre, temavalget er smalere og grått, og rød- og kremfargen er litt annerledes.

## Trykk som virket

Tema i veggen, rute i veggen, rad i listen, «Vis flere», bidragsvalg, «Bli med på dette», «Send forslaget» og «Prøv igjen» sendte riktig verdi. Prøvecellen byttet tilstand der den skulle. Søk med Enter sendte «medisin». Alle steg ligger i `handlinger.json`.

## Tester

| Test | Utfall |
|---|---|
| `CellConfigurationVerifierXCTest/testNoLocalSurfaceHidesItsOwnWaysIn` | 1 test, grønn. 20 flater med skjelett, 0 med skjulte innganger. Den dekker **ikke** denne flaten, som ikke ligger lokalt i Binding |
| Samme sjekk brukt på vårt skjelett | Grønn, 0 funn. Den fanget ikke de døde nivåknappene |
| `SkeletonSnapshotRenderXCTest/testRenderCorpusToPNG` | 1 test, grønn. Den tegner ikke celledata, så den beviser ikke at flaten virker |
| Bilder av åtte tilstander | Rød i runde 1, krasj i runde 2, grønn i runde 3 og 4. Begge feilene var i prøvekoden |
| Varianter | Krasj i runde 2 (samme feil), grønn i runde 3 og 4 |
| Trykk | Grønn i runde 1 (14 steg) og 2 (17 steg). Den noterer utfall og stiller ingen krav |
| Skjelett med ferdige rotdata | Grønn i runde 1 og 2. Ikke brukt som bevis, for appen får ikke data slik |

Om inngangstesten var rød fra før: den var grønn på Binding `main` med prøvens ene testfil lagt til. Den er ikke kjørt på helt ren `main`.

Bildene her er fra runde 4. I runde 3 viste alle tilstander tittelen «Alle formålene (130)», fordi testen brukte samme visningsmodell for alle. Med ny modell per tilstand var titler, ingress og søkefelt riktige. Appen mellomlagrer tekst til det skjer en lokal endring (`SV:1813–1850`), så det er verdt å prøve om teksten oppdateres når cellen endrer seg av seg selv.

## Ikke prøvd

- Ekte iPhone eller iOS-simulator.
- Den ekte cellen fra PR 675, og veien fra staging til appen. Binding har ingen lokal inngang til flaten.
- Å velge i den ekte temamenyen.
- Å fylle forslagsfeltet i ingen-treff.
- Oppdatering når cellen endrer seg uten trykk.
- Om endringene i punkt 4, 6 og 7 er trygge på nett.

## Forslag til rekkefølge

1. Rett punkt 1, 2 og 3 før flaten vises i appen. Punkt 2 og 3 avgjør om brukeren vet og styrer hva som sendes.
2. Rett rulling og mobilbredde, og prøv de samme åtte tilstandene på nett etterpå.
3. Legg flaten inn i inngangstesten, med krav om at hver knapp har tekst og sender noe.

## Formålskvittering

Lest: Book 23 §1 og §5 og formålstreet på `main` `9faa3e76cb5f5caf18a8e52b5f866b374e6e6a06`. Relevante formål: `purpose://root`, `purpose://human-agency`, `purpose://self-determination.data` og `purpose://self-determination.data.exercisability`.

En person som vil bidra, skal kunne finne et formål, se nøyaktig hva som sendes, og få med alt hen skrev, også uten å se farger eller bruke stor skjerm. Derfor teller punkt 1, 2, 3 og 7 som hindre, selv om flaten tegnes. Prøven som kan vise at vurderingen er feil: kjør den ekte cellen i appen, skriv og trykk straks, og sammenlign teksten på skjermen med meldingen som kom fram. Ingen ekte persondata er brukt. Tilgang, avslag og tilbaketrekking er ikke prøvd her.
