# Formålsspesifikasjon: huset redigerer sine egne Palazzo-flater

25.12.2026 · iterasjon 1 · bestiller Kjetil · skrevet av Claude (prosjekttråden «Gjør Palazzo-flatene redigerbare for huset»)
Bygger på HD-0659 (`PDD_palazzo-communale-skeleton_2026-12-11`, M1–M5). Eget HD-nummer er ikke tatt ennå.

## 0. Bestilling og svar

> Kjetil 25.12.2026 17:15Z: «Er alle flatene i palazzo skeleton slik at [huset] kan gå inn og gjøre endringer med redigering eller modellhjelp?»

Deretter valgte han på kort (gjengitt av koordinatoren): «Mål og legg frem G1».

**Målt svar: Nei.** Ingen Palazzo-flate kan i dag endres av huset slik at endringen når gjestene, verken i redigereren eller med modellhjelp.

## 1. Måling 25.12.2026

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
| R4 Tilgang kan gis og trekkes | Huset gir hver av dem en avgrenset rett. Andre får avslag. | Rett bruker slipper inn. Gjest, og bruker med tilbaketrukket rett, får avslag. |
| R5 Modellhjelp | Hjelperen foreslår et utkast på samme flate. Bare personen kan ta det i bruk og publisere. | Forslag, forkast, ta i bruk. Uten modell sier flaten det tydelig. |
| R6 Innhold samme sted | Meny, artikler og introduksjonstekst nås fra samme inngang. | En i huset endrer en tekst og en artikkel fra den vanlige inngangen |
| R7 Trygge grenser | Allergenhenvisning, samtykke, sending av bord- og Chambre-forespørsler kan flyttes og få ny stil, men ikke fjernes eller kobles om. | Forsøk på å fjerne dem avvises. Gjestedata er like før og etter. |

## 4. Rekkefølge

1. **Palazzo-siden (`/palazzo`)** med R1–R5 og R7. Tar med M1–M5 fra HD-0659.
2. **Gjestens side (`/visitt`)** med R1–R5 og R7. Bruker matrisen fra HD-0679.
3. **Husets innhold og introduksjonen** (R6), deretter kelnerens flate.

Utenfor: ny utforming, ny matchingmodell, prod-utsetting, og demoen og den eldre kopien. De to siste foreslås ryddet i en egen sak.

## 5. Det du kommer til å se

| Leveranse | Når |
|---|---|
| Bilder av `/palazzo` i vanlig visning og redigering, med Hjelper, publiser og angre | G1-GUI, før kode |
| Plan med arbeidspakker, hvem som gjør hva, og kontrakt for lagring | G2 |
| En endring gjort av testkonto for huset, sett av en testgjest på staging | Etter G2 |

## 6. Valg i denne G1-en

1. **Hva kommer først?** A: Palazzo-siden (anbefalt, den er synligst og alt bestilt). B: gjestens side.
2. **Hvem kan publisere?** A: to personer i huset hver for seg, med angre (anbefalt). B: den ene må godkjenne den andres endring.
3. **Hva er låst?** A: punktene i R7 (anbefalt). B: alt kan endres.

## 7. Risiko og samkjøring

- Lagring av flater er ny persistens. Den skal ikke slette eller skrive over gjestedata, og må ha en test som viser det før utsetting.
- `/visitt` røres av umergede grener: `claude/visitt-markdown-20261219`, `claude/hd0606-formaalstilgang-pz-20261216`, `hd0616-modellutkast` og arbeidstreet `pz-paritet-20261213`. De må inn i main eller avklares før skive 2.
- Manglende dato-, tids- og antallsfelt i den felles tegneren ble funnet 13.12. Må måles på nytt i G2.
