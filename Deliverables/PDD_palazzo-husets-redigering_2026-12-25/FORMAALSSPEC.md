# Formålsspesifikasjon: huset redigerer sine egne Palazzo-flater

28.12.2026 · iterasjon 3 (iterasjon 1: `evidence/FORMAALSSPEC-iterasjon1.md`) · bestiller Kjetil · skrevet av Claude (prosjekttråden «Gjør Palazzo-flatene redigerbare for huset»)
Bygger på HD-0659 (`PDD_palazzo-communale-skeleton_2026-12-11`, M1–M5). Eget HD-nummer er ikke tatt ennå.

## 0. Bestilling og svar

> Kjetil 25.12.2026 17:15Z: «Er alle flatene i palazzo skeleton slik at [huset] kan gå inn og gjøre endringer med redigering eller modellhjelp?»

Deretter valgte han på kort (gjengitt av koordinatoren): «Mål og legg frem G1».

**Målt svar: Nei.** Ingen Palazzo-flate kan i dag endres av huset slik at endringen når gjestene, verken i redigereren eller med modellhjelp.

### Kjetils svar 28.12.2026 17:58Z på valgene i iterasjon 1

> 1. A så B
> 2. Tenker at de har tilgang til både å gjøre endringer og å godkjenne selv - som meg. Men at vi må feksibelt støtte fler måter å sette det sammen på.
> 3. I utgangs punktet kan alt endres men vi kan sette det opp i Agreements at allergi data må valideres og godkjennes og data som må tas vare på av regnskapsmessige eller logg messige grunner ikke kan slettes.

Dette endret R4 og R7, og la til R8 og R9. Kjetil skrev «G1 godkjent» 17:58:36Z, rett etter svarene og før denne teksten var lagt frem. Standardoppsettet i kapittel 6 er derfor fortsatt et forslag.

### Utvidelse fra Kjetil 28.12.2026 18:19Z

> G1-GUI godkjent. Dette må på plass i andre flater som artist portfolio, medie tjenesten, butterpop method etc.

Løsningen skal derfor være felles, og ikke bygges bare for Palazzo. Se R10 og målingen i kapittel 8.

## 1. Formålstre

| purposeRef | parentRef | scope | tittel | utfall |
|---|---|---|---|---|
| `purpose://eier-redigerer-flate` | `purpose://self-determination.data.exercisability` | commons | Eieren redigerer egen flate | Eieren kan endre, godkjenne og angre sin egen flate uten utvikler |
| `purpose://eier-redigerer-flate.en-tegner` | `purpose://eier-redigerer-flate` | commons | R1 Én tegner | Flaten tegnes av den felles tegneren og ser ut som i dag |
| `purpose://eier-redigerer-flate.eier-flaten` | `purpose://eier-redigerer-flate` | commons | R2 Huset eier flaten | Flaten ligger i en celle huset eier, med versjoner |
| `purpose://eier-redigerer-flate.endring-naar-gjesten` | `purpose://eier-redigerer-flate` | commons | R3 Endring når gjesten | Endring når gjesten uten nytt bygg |
| `purpose://eier-redigerer-flate.fleksibel-godkjenning` | `purpose://eier-redigerer-flate` | commons | R4 Fleksibel godkjenning | Avtalen styrer hvem som endrer og godkjenner |
| `purpose://eier-redigerer-flate.modellhjelp` | `purpose://eier-redigerer-flate` | commons | R5 Modellhjelp | Hjelperen foreslår, personen bestemmer |
| `purpose://eier-redigerer-flate.innhold-samme-sted` | `purpose://eier-redigerer-flate` | commons | R6 Innhold samme sted | Innhold nås fra samme inngang |
| `purpose://eier-redigerer-flate.alt-kan-endres` | `purpose://eier-redigerer-flate` | commons | R7 Alt kan endres | Grensene står i avtaler, ikke i kode |
| `purpose://eier-redigerer-flate.allergidata` | `purpose://eier-redigerer-flate` | commons | R8 Allergidata valideres og godkjennes | Ubekreftede allergidata vises aldri som bekreftet |
| `purpose://eier-redigerer-flate.slettevern` | `purpose://eier-redigerer-flate` | commons | R9 Pliktige data kan ikke slettes | Sletting avvises med grunn og varighet |
| `purpose://eier-redigerer-flate.andre-flater` | `purpose://eier-redigerer-flate` | commons | R10 Samme løsning på andre flater | Portefølje, medier og Butterpop bruker samme løsning |

Mål og prøver står i kapittel 3.

## 1b. Måling 25.12.2026

Prod: PalazzoScaffold `b30faece`, HAVEN (CellScaffold) `20585d4a5`. Kvittering: `evidence/flatekvittering-20261225.jsonl`. Byggkvitteringen er utelatt i den offentlige utgaven. Resten er lest i koden på de to revisjonene. Ingen innlogget prøve er gjort.

| Flate | Hva tegner den | Kan huset endre den i redigereren? | Med modellhjelp? |
|---|---|---|---|
| Palazzo-siden, `/palazzo` | Håndskrevet HTML og `palazzo-communale.js` (kvittering: `html`) | Nei. Det finnes ikke noe skjelett. | Nei |
| Gjestens side, `/visitt` (Min Palazzo, bord, Chambre, artikler, samtale) | Skjelett fra Palazzo, tegnet av Palazzos egen `palazzo-visitt.js` (kvittering på kildesiden: `egen-tegner`) | Nei. Skjelettet lages i Swift-kode, og siden har ingen redigerer. | Nei |
| De samme gjesteflatene åpnet i HAVEN | HAVENs felles tegner (lest i kode, ikke kvittert) | Bare i egen visning. Palazzo har ikke lagringskontrakten, så endringen lagres i brukerens egen Porthole og når ikke gjestene. | Samme grense. Hjelperen finnes i prod-koden, men er ikke prøvd på en Palazzo-flate. |
| Husets flate for menytagger, artikler og publisering | Skjelett fra Palazzo. Produktinngang for huset er ikke funnet i prod. | Nei for utseendet. Innholdshandlinger finnes, men krever husets egen identitet. | Nei |
| Introduksjonen (onboarding) | Innebygde sider: `html`. I HAVEN: skjelett. | En teksteditor finnes i koden (`PalazzoOnboardingContentCell`), men bare husets identitet slipper inn. | Nei |
| Kelnerens gjestebrief | Skjelett fra Palazzo | Nei. Laget i Swift-kode. | Nei |
| Demoen, `/demo` | Skjelett, tegnet av `palazzo-flater.js` (kvittering: `egen-tegner`) | Nei | Nei |
| Eldre kopi, `haven.digipomps.org/palazzo` | Egen side med `palazzo-communale.js`. Kvitteringen sier `egen-tegner` bare fordi Butler-widgeten ligger på siden. | Nei | Nei |

Det som finnes å bygge på:
- Redigereren og Hjelper-fanen (CellScaffold PR 579) ligger i HAVEN-prod.
- HAVEN har en ferdig lagringskontrakt for flater eid av en celle, med revisjonsnummer, tilgangssjekk og tilbakestilling (`applyEditableCellConfiguration`). Et søk i PalazzoScaffold `b30faece` gir null treff på den.
- HD-0679 har en paritetsmatrise på 60 rader for `/visitt`, med urealiserte rettinger i et lokalt arbeidstre fra 13.12.

Ikke målt: om personene i huset har egne HAVEN-kontoer i prod, hvilken modell de i så fall kan bruke, og innlogget redigering av en Palazzo-flate.

## 2. Forhold til tidligere G1

HD-0659 gjelder at `/palazzo` skal finnes som Palazzo-eid skjelett og se lik ut i Binding (M1–M5). `SVAR-KJETIL-20261216.md` i den mappen fører «G1 godkjent» 16.12, og kildemeldingen lot seg ikke lese fra denne tråden. HD-0659 sier ingenting om at huset kan redigere, og holder `/visitt` og husflatene utenfor. Denne spesifikasjonen spør bare om det som mangler.

## 3. Formål og mål

Formål lest i Book 23 og kunnskapsbasen på CellProtocolDocuments `c9622769`: `purpose://root`, `purpose://human-agency`, `purpose://self-determination.data` og `purpose://self-determination.data.exercisability`.

Med egne ord: Huset skal selv kunne endre husets flater, se hva de endrer, angre, og miste eller få tilgang uten at noen bygger kode. Gjestens egne data og samtykker skal aldri kunne endres derfra. Det endrer én beslutning: flaten må lagres i en celle huset eier, ikke bare tegnes med skjelett. Prøven som kan vise at vi tar feil, er R3: En i huset publiserer en endring og en gjest på en annen konto ser den ikke.

| Mål | Hva som skal være sant | Prøve |
|---|---|---|
| R1 Én tegner | `/palazzo` og `/visitt` tegnes av HAVENs felles skeleton-tegner fra Palazzo-eide skjelett. Utseendet er som i dag. | Flatekvittering `skeleton-runtime`, og bildepar mot dagens sider |
| R2 Huset eier flaten | Skjelettet lagres i en Palazzo-celle med versjoner. Husets identitet er fortsatt eier. | Omstart og ny lesing gir samme versjon. Gamle versjoner finnes. |
| R3 Endring når gjesten | Personene i huset redigerer med egne kontoer og publiserer uten nytt bygg. | Gjest på annen konto ser endringen etter ny lasting |
| R4 Fleksibel godkjenning | To personer i huset kan hver for seg både endre og godkjenne. Hvem som kan endre, hvem som kan godkjenne og hvor mange som må til, står i en avtale og kan settes sammen på andre måter uten ny kode. Rett kan gis og trekkes. | Samme flate prøvd med tre oppsett: én alene, en annen må godkjenne, begge må godkjenne. Gjest og tilbaketrukket rett får avslag. |
| R5 Modellhjelp | Hjelperen foreslår et utkast på samme flate. Bare personen kan ta det i bruk og publisere. | Forslag, forkast, ta i bruk. Uten modell sier flaten det tydelig. |
| R6 Innhold samme sted | Meny, artikler og introduksjonstekst nås fra samme inngang. | En i huset endrer en tekst og en artikkel fra den vanlige inngangen |
| R7 Alt kan endres i utgangspunktet | Ingen del av flatene er låst i kode. Begrensninger står i avtaler huset kan lese og endre. Å endre en flate gir ikke tilgang til gjestens data, og uten gjestens samtykke deles ingenting, selv om samtykkefeltet er tatt bort. | Fjern og flytt deler, også skjemaer, og angre. Gjestedata er like før og etter. |
| R8 Allergidata valideres og godkjennes | Avtalen krever at endrede allergidata er validert og godkjent før gjestene får dem som bekreftet. Til da sier flaten at personalet må spørres. | Endre et allergen uten godkjenning: gjesten ser det ikke som bekreftet. Godkjenn: gjesten ser det, med hvem og når i loggen. |
| R9 Pliktige data kan ikke slettes | Avtalen peker ut regnskaps- og loggdata som må tas vare på. Sletting avvises med grunn og varighet, også for huset og Kjetil. Andre data kan slettes. | Forsøk på sletting avvises før fristen. Posten er uendret etter omstart. |
| R10 Samme løsning på andre flater | Kunstnerporteføljen, medietjenesten og Butterpop bruker samme utkast, publisering, versjoner, avtale og modellhjelp. Hver flate beholder sin eier og sitt tema. | R2–R5 kjørt på hver flate med dens egen eier. Eieren av én flate får avslag på en annen. |

## 4. Rekkefølge

1. **Palazzo-siden (`/palazzo`)** med R1–R5, R7 og R8 der flaten viser allergener. Tar med M1–M5 fra HD-0659.
2. **Gjestens side (`/visitt`)** med R1–R5 og R7–R9. Bruker matrisen fra HD-0679.
3. **Kunstnerporteføljen, medietjenesten og Butterpop** (R10). Disse kan gå parallelt med 2 når fellesdelen er prøvd på `/palazzo`.
4. **Husets innhold og introduksjonen** (R6), deretter kelnerens flate.

Utenfor: ny utforming, ny matchingmodell, prod-utsetting, og demoen og den eldre kopien. De to siste foreslås ryddet i en egen sak.

## 5. Det du kommer til å se

| Leveranse | Når |
|---|---|
| Bilder av `/palazzo` i vanlig visning og redigering, med Hjelper, publiser og angre | G1-GUI, før kode |
| Plan med arbeidspakker, hvem som gjør hva, og kontrakt for lagring | G2 |
| En endring gjort av testkonto for huset, sett av en testgjest på staging | Etter G2 |

## 6. Avklart, og det Agreements støtter i dag

Lest i kode 28.12.2026: CellProtocol main `735f716`, CellScaffold main `14907bf78`, PalazzoScaffold main `6e91376`. Ingenting er kjørt.

| Behov | Finnes | Mangler |
|---|---|---|
| Avgrenset rett til å endre (R4) | Avtaler med rettigheter og vilkår. `PalazzoAccessContractCell` utsteder tidsavgrensede avtaler mellom huset og andre. | En avtalemal for «endre flate» og «godkjenne flate» |
| Én, flere eller alle må godkjenne (R4) | `OwnershipAgreement` og `OwnerQuorum` i CellProtocol: én, alle eller minst N eiere. Avtalen er data og kan endres uten kode. | Den gjelder bare roller, medlemskap og endring av selve avtalen, ikke publisering av flater. Søket fant den ikke i bruk i CellScaffold eller PalazzoScaffold. |
| Allergidata godkjennes (R8) | Conciergen leser et felt for menneskelig kontroll og henviser til personalet når det mangler. | Søket fant ingen handling som setter feltet, og ikke noe avtalevilkår for det |
| Pliktige data vernes (R9) | Huset har en logg som poster legges til i. | Søket fant ikke noe generelt avtalevilkår som avviser sletting |

Forslag til standardoppsett, som kan endres i avtalen:
- To personer i huset: endre og godkjenne alene, med angre.
- Allergidata: godkjenning er et eget, loggført steg. Samme person kan gjøre begge deler, til huset velger at en annen må godkjenne.
- Regnskaps- og loggdata: bare navngitte posttyper vernes. Listen og varigheten avklares før G2 og er ikke bestemt her.

## 7. Risiko og samkjøring

- Lagring av flater er ny persistens. Den skal ikke slette eller skrive over gjestedata, og må ha en test som viser det før utsetting.
- `/visitt` røres av umergede grener: `claude/visitt-markdown-20261219`, `claude/hd0606-formaalstilgang-pz-20261216`, `hd0616-modellutkast` og arbeidstreet `pz-paritet-20261213`. De må inn i main eller avklares før skive 2.
- Manglende dato-, tids- og antallsfelt i den felles tegneren ble funnet 13.12. Må måles på nytt i G2.
- Nye avtalevilkår kan kreve endring i CellProtocol-kjernen. G2 må vise om det trengs, eller om vilkårene kan ligge i Palazzo. Kjerneendring legges frem særskilt.
- Vern mot sletting kan komme i konflikt med gjestens rett til å få slettet egne data. Derfor vernes bare det en konkret plikt krever, og regelverket må slås opp før listen settes.

## 8. Måling av de andre flatene 28.12.2026

Lest i CellScaffold main `14907bf78` og Butterpop_method lokalt. Ingen innlogget prøve er gjort.

| Flate | I dag | Mangler |
|---|---|---|
| Kunstnerportefølje (`/pub`) | Skjelett. Eieren kan redigere, og det som lagres vises straks på `/pub`. | Eget utkast av utseendet, eldre versjoner og valgfri godkjenning av flere |
| Medietjenesten (lagring og mediesamling) | Skjelett laget i Swift-kode | Hele lagringskontrakten. Eieren kan ikke endre siden. |
| Butterpop, åpen og innlogget lytteside | Skjelett fra faste malfiler i utgaven | Hele lagringskontrakten |
| Butterpop Method (musikkverktøyet) | Egen HTML og JavaScript i eget repo | Skjelett og lagringskontrakt. Selve sporredigeringen er et spesialverktøy. |

Funn i dagens fellesdel i CellScaffold, lest i kode og ikke prøvd:
- Den lagrer bare siste versjon. Ny lagring skriver over den forrige, og tilbakestilling sletter filen.
- Er en lagret flate ugyldig, vises standardflaten. Neste lagring kan da skrive over eierens versjon. En variant nullstiller også eierens valg av flate.
Dette strider mot regelen om at brukerdata ikke skal skrives over eller skjules, og rettes i AP1.
