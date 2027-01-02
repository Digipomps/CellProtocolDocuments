# WP6, runde 2: «Dette kan HAVEN bli» i HAVEN-appen

Dato: 2. januar 2027. Bare prøving. Ingen endring i appen, rendereren eller skjelettet i `skeleton/`.

**Fem av de seks avvikene er rettet i prøven. Nivåknappene er ikke rettet: de vises ikke i det hele tatt.** Én linje i skjelettet får dem fram: `"minHeight": 36` på rutenettet med knappene. Med den linjen har alle fire tekst og sender riktig nivå, på PC og i mobilbredde. Linjen er prøvd i appen, ikke på nett.

## Hva som ble prøvd

| Del | Commit |
|---|---|
| Skjelett, tilstander og kontrakt | `3626592b` |
| Binding `origin/main` | `b1b2c9025ffc00d0971b7f956471835bc257b633` |
| CellProtocol som Binding bygde med | `1734ce3fede0624e1ab6c513bb6d683baa4ec70f` |

Oppsettet er det samme som i runde 1: appens `BindingSkeletonView` på macOS, 1180×820 og 390×844, med en prøvecelle som svarer gjennom `cell:///Porthole`. Prøvecellen følger den nye kontrakten: den venter 400 ms i `send` og `foresla` før teksten leses, og godtar skriving til `state.valgtTema`. Den ekte cellen er ikke kjørt.

## Svar per avvik

| Nr. | Avvik fra runde 1 | Utfall | Bevis |
|---|---|---|---|
| 1 | Nivåknapper uten tekst og virkning | **Ikke rettet.** Ingen knapper vises i noen tilstand. Rettes med én linje, se under | `bilder/app-fylt-*.png`, `nivaa.json` |
| 2 | Det som sendes, vises ikke | Rettet i bli-med, feil-sending og ingen-treff, begge bredder | `bilder/bunn-bli-med-pc.png`, `bilder/app-ingen-treff-*.png` |
| 3 | Siste tekst faller ut | Rettet i prøven, for både «Bli med på dette» og «Send forslaget» | `handlinger.json` |
| 4 | Temavalget viser «Velg» og virker ikke | Rettet. Riktig tema vises, og valg i den ekte menyen kom fram | `bilder/meny.png`, `meny.json` |
| 6 | Ingen samlet rulling | Rettet. Tittelen er øverst i alle åtte tilstander, og bunnen kan nås | `bilder/bunn-*.png` |
| 7 | Flaten er for bred på mobil | Rettet. Innholdet slutter på 367 av 390 i alle åtte tilstander | `bilder/app-*-mobil.png` |

Avvik 5 var ikke med i denne runden. Søket sendes fortsatt bare med Enter.

### 1. Nivåknappene

Listen med nivåknappene får høyde 0 (målt til 1108×0 på PC og 342×0 i mobilbredde). Raden inneholder bare et rutenett, og rutenettet er tomt helt til det har hentet innholdet sitt. En rad uten høyde ser ikke ut til å bli tatt i bruk, og da hentes innholdet aldri. Forklaringen bygger på koden (`CellGridView.swift` fyller listen i `.task`, `CellListView.swift` legger rader i `LazyVStack`) og på at variantene under oppfører seg slik den tilsier. Veggens rutenett virker fordi raden også har en knapp med egen høyde.

Fire varianter av skjelettet ble prøvd. Hver av de fire knappene ble trykket på i begge bredder:

| Variant | Knapper vist | Trykk som sendte riktig nivå |
|---|---|---|
| `minHeight: 36` på rutenettet | 4 av 4 | 8 av 8 |
| Samme, og `placeholder: " "` på temavalget | 4 av 4 | 8 av 8 |
| Liste med `wrap` inni raden, i stedet for rutenett | 4 av 4 | 8 av 8 |
| `minHeight: 36` på listen | 0 | 0 av 8 |

**Anbefalt:** legg dette på rutenettet med `"keypath": "knapper"`:

```json
"modifiers": { "minHeight": 36 }
```

Resten av skjelettet og kontrakten kan stå. Haken flyttet seg til valgt nivå etter trykk. I feil-lasting er det ingen nivåknapper i dataene, så der skal det ikke vises noen.

### 3. Tekst som er på vei

| Steg | `settTekst` kom etter `send`/`foresla` | Cellen leste teksten etter | Teksten med |
|---|---|---|---|
| Skriv og trykk «Bli med på dette» straks | 206 ms | 469 ms | Ja |
| Skriv og trykk «Send forslaget» straks | 228 ms | 442 ms | Ja |
| Skriv tegn for tegn og trykk straks | 0 ms | 514 ms | Ja |

Det er omtrent 170–190 ms å gå på når cellen er lokal. Over nett til staging kan de to meldingene få ulik forsinkelse, og det er ikke målt. Den sikre løsningen er at appen lagrer teksten før knappen sender, slik nettet gjør.

### 4. Temavalget

Bli-med viser «Penger, rettigheter og papirmølla», og menyen har haken på samme tema. Jeg åpnet den ekte menyen og valgte «Familie og hverdag». Både `state.valgtTema` og `velgTema` kom fram med `"selected": "hverdag"`, uten feilmelding. Cellen får altså valget to ganger og må tåle det.

Ordet «Velg» står fortsatt foran det valgte temaet. Det er appens standardtekst for plassholder. `"placeholder": " "` på temavalget fjerner den. Det er ikke prøvd på nett.

### 6 og 7. Rulling og bredde

- PC: tittelen står på 36 i alle åtte tilstander. Veggen vises med 13 rader og ti ruter i hver, unntatt i feil-lasting, som ikke har noen vegg.
- Mobilbredde: tittelen står på 24, høyre kant er 367, og veggen er skjult.
- Jeg rullet til bunnen i alle tilstander på begge bredder. Siste element kom fram.
- Andre bredder i fylt: 320, 430, 560 og 600 viser listen uten vegg. 700, 768, 900 og 1024 viser veggen med ti ruter per rad. Ingen gikk utenfor vinduet.
- Et åpent vindu som endres fra 1180 til 390 og tilbake, tilpasser seg begge veier.

## Andre trykk

Tema i veggen, rute i veggen, rad i listen, «Vis flere», bidragsvalg, «Bli med på dette» uten tekst og «Prøv igjen» sendte fortsatt riktig verdi. Søk med Enter virket.

## Tester

| Test | Utfall |
|---|---|
| Inngangssjekken på det nye skjelettet | Grønn, 0 funn. Den fanget ikke at nivåknappene mangler |
| Åtte tilstander | Grønn i begge kjøringer |
| Trykk | Grønn, men den noterer bare. De fire nivåknappene står som `MISSING` i loggen |
| Bredder og endret vindu | Grønn |
| Ekte meny | Grønn |
| Nivåvarianter | Grønn, men den noterer bare. Én av fire varianter virket ikke |

Testene over krever lite av innholdet. Konklusjonene bygger på bildene, målene og loggene. `testNoLocalSurfaceHidesItsOwnWaysIn` ble ikke kjørt på nytt, fordi Binding er uendret og testen ikke dekker denne flaten.

## Ikke prøvd

- Den ekte cellen, og veien fra staging til appen.
- Ekte iPhone eller iOS-simulator.
- Forsinkelsen mellom `settTekst` og `send` over nett.
- `minHeight` og `placeholder` på nett.
- Om flaten oppdateres når cellen endrer seg uten trykk.

## Formålskvittering

Formålene og revisjonen er de samme som i runde 1: Book 23 og formålstreet på `main` `9faa3e76`. Det som er endret: en person ser nå hva som sendes, og teksten kommer med. Det gjenstår at personen også kan velge nivå. Derfor bør flaten ikke vises i appen før linjen for nivåknappene er inne. Prøven som kan vise at vurderingen er feil: kjør den ekte cellen fra staging i appen, skriv og trykk straks, og sammenlign med meldingen som kom fram. Ingen ekte persondata er brukt.
