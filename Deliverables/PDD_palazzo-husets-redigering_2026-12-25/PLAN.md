# Plan: eieren redigerer sin egen flate

28.12.2026 · G2 godkjent 30.12.2026 med A på V1–V5 · gjelder FORMAALSSPEC iterasjon 3 og bildene i `images/` (v1)

Én fellesdel bygges og prøves på Palazzo-siden. Deretter tas den i bruk på kunstnerporteføljen, medietjenesten og Butterpop.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå (G2) | Svare på valgene V1–V5 under | Kode kan ikke starte før det |
| Når en gren er grønn | Si ja til fletting til main | Staging bygges bare fra main |
| Når `/palazzo` virker på staging | Se en endring gå fra utkast til gjest og tilbake | Akseptprøve før flere flater kobles på |
| Før prod | Si ja til navngitt versjon | G2 gir ikke lov til prod |

## Valg i G2

- **V1 Hvor fellesdelen ligger.** A (anbefalt): et nytt tillegg i CellProtocol. Palazzo og Butterpop Method ligger i egne repoer og bruker CellProtocol, men ikke CellScaffold. Eksisterende oppførsel i kjernen endres ikke. B: kopier i hvert repo, som kan utvikle seg ulikt.
- **V2 Regnskapsdata.** A (anbefalt): primærdokumentasjon kan ikke slettes før fem år etter regnskapsårets slutt. Kilde: Skatteetatens håndbok, bokføringsloven § 13. Regnskapsfører bekrefter hvilke poster det gjelder, før vernet slås på. B: du oppgir en annen liste eller varighet.
- **V3 Loggdata.** A (anbefalt): hvem som publiserte, godkjente allergidata og endret avtalen, bevares i fem år. Fem år er mitt forslag, ikke et lovkrav jeg har funnet. Andre logger vernes ikke. B: en annen varighet.
- **V4 Butterpop Method.** A (anbefalt): tekst, hjelp og oppsett rundt verktøyet blir redigerbart. Selve sporredigeringen blir som den er. B: også sporredigeringen skal bygges som skjelett, som er et eget større oppdrag.
- **V5 Dokumentmappen.** Den ligger bare på Mac-en. CellProtocolDocuments er et offentlig repo, og den opprinnelige teksten navngir personer i huset. A (anbefalt): PR der navnene er byttet med «huset». B: PR som den er.

## Arbeidspakker

| Pakke | Mål | Arbeid | Utfører (foreslått) | Prøve |
|---|---|---|---|---|
| AP0 Samordning og måling | alle | Avklar AP4 med Codex HD-0659 og flatene med eierne. Mål innlogget: kontoer, modellvalg, og om redigereren kan åpne en Palazzo-flate over broen. | Claude | Skriftlig svar og kvittering per punkt |
| AP1 Felles flatelager | R2, R3 | Utkast adskilt fra publisert. Nye versjoner legges til, ingen skrives over. Eksisterende lagret flate leses inn som versjon 1, og gammel fil beholdes. Ugyldig versjon vises som feil, og blir liggende. | Claude | Omstart, samtidige lagringer, ødelagt fil og gammel fil: ingen versjon tapt |
| AP2 Avtale og vilkår | R4, R8, R9 | Hvem kan endre og godkjenne. Én, en annen, alle eller minst N, med samme regel som `OwnerQuorum`. Vilkår for allergidata og for data som ikke kan slettes. | Claude | Tre oppsett, tilbaketrukket rett, uautorisert, og sletting før og etter frist |
| AP3 Redigereren | R3, R5, R7 | Publiser, versjoner, til godkjenning og avtale inn i HAVENs felles redigerer. Temaet kommer fra flaten. Hjelperen kan bare lage utkast. | Claude | Bildepar mot `images/`, tastatur, mobil, uten modell og avslag |
| AP4 Palazzo-siden som skjelett | R1 | `/palazzo` tegnes av felles tegner. M1–M5 fra HD-0659. | Codex HD-0659 | Flatekvittering `skeleton-runtime` og bildepar mot 01 og 02 |
| AP5 Palazzo-huset | R2–R4, R7, R8 | Cellen for siden får kontrakten fra AP1–AP2. Gjesten får publisert versjon. Allergidata får godkjenningssteg. | Claude | Testkonto for huset publiserer, gjest på annen konto ser det, gjestedata er uendret |
| AP6 Kunstnerportefølje | R10 | Bytt lagring til AP1. Dagens sider blir versjon 1. | Claude, med eierne av portefølje-PDD-ene | R2–R5 med kunstnerens testkonto, og andre får avslag |
| AP7 Medietjenesten | R10, R9 | Kontrakten på sidene for lagring og mediesamling. Fakturagrunnlag vernes. | Claude, med medietjenestens eier | R2–R5, og avslag på sletting av fakturagrunnlag |
| AP8 Butterpop og Butterpop Method | R10 | Lyttesidene får kontrakten. Method etter V4. | Codex, som har Butterpop-arbeidet | R2–R5. Avspilling, prosjekter og eksport er uendret. |
| AP9 Gjestens side og husets innhold | R1–R9, R6 | `/visitt` etter at de fire åpne grenene er avklart, så innhold og introduksjon | Codex og Claude | HD-0679-matrisen og R6 |

Rekkefølge: AP0, så AP1 og AP2. AP3 og AP4 kan gå samtidig. AP5 samler dem på staging. AP6–AP8 starter når AP5 er prøvd der. AP9 kommer etter det. «Etc.» i bestillingen betyr at øvrige flater som bruker dagens lagring, får historikk når de flyttes til AP1. De listes i AP0.

## Regler for utføring

- Ingen eier byttes, og ingen data slettes eller skrives over. En migrering som ikke kan lese gammel fil, stopper og melder fra.
- Endringer når åpne sider ved Flow eller ny lasting. Ingen polling.
- Bygg går lokalt i Deploy-vindu på byggedisken. Full gate på eksakt versjon før fletting. Ett felles bygg der det passer.
- Hver ny flate vises med bilde i eget tema før den går ut.
- Prod, kontoer og rettigheter til personer i huset, og innhold i deres navn krever eget ja.

## Risiko

- Skjelettet kan mangle det `/palazzo` trenger. Prototypen 11.12 hadde synlige avvik. Trengs en ny egenskap i tegneren, legges den frem særskilt.
- Kan ikke redigereren vises på Palazzos adresse, åpner «Rediger siden» den på HAVENs adresse. Måles i AP0 og meldes før AP3.
- Porteføljen har i dag ingen egen mellomtilstand for utseendet. Kunstnere må få vite at «Lagre» blir utkast og «Publiser» viser det.
- Slettevern kan møte gjestens rett til sletting. Bare postene i V2 og V3 vernes.

## Ikke med

Prod, ny utforming av flatene, betaling, demoen `/demo` og den eldre kopien på haven.digipomps.org.
