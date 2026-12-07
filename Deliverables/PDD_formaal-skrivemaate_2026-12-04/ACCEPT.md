# ACCEPT — én skrivemåte for formål

Skrevet 07.12.2026. Forventningen er FORMAALSSPEC §3, slik den ble godkjent i G1 (04.12) og G2 (05.12). Tallene står i TESTRESULT.md. G3 er Kjetils.

## Forventning mot faktisk

| Leveranse | Forventet | Faktisk | Vurdering |
|---|---|---|---|
| Regelen | `Book/haven_purpose_notation_v1.json` | På main siden 06.12 (PR #74), `documentStatus: v1` | oppfylt |
| Samsvarsfixtures og Python-referanse | 29 tilfeller, 0 feil | 29 tilfeller, 0 feil, kjørt på main 07.12 | oppfylt |
| Migrert register | `check-registry` 0 feil (før: 154) | 745 noder, 0 feil, kjørt på main 07.12 | oppfylt |
| Forslag → node-tabell | 170 rader | 154 rader, alle med node. 170 var et anslag i G1; opptellingen ga 154 forslag, der 6 er slått sammen med en annen node | oppfylt, med avvik i tallet |
| Kandidatene klare til godkjenning | importfil for Formål-fanen | `formaalsside/kandidater.purpose-review.json`: 697 noder, 666 kandidater, én rot. Fila følger formatet. Den er ikke lastet i arbeidsbenken av meg | delvis: ikke prøvd i flaten |
| Swift-port med samme fixtures | `PurposeRefNotationTests` grønn på Macen | 4 av 4, hele suiten 2 167 og 0 feil (HD-0553). På CellProtocol main `43efa05` siden 07.12 | oppfylt, med ett forbehold (se under) |
| T2 på nytt | tall før og etter i TESTRESULT.md#t2, gulv 20,5 % | 65,1 % med scope og gammel terskel; 54,2 % med terskel fra utviklingssett og 10 % falske forslag | oppfylt som måling; terskelen er ikke klar |

## regel

Blad A krever at ingen validator har egen ref-regex. Det er sant i CellProtocol og, etter rettelsen 07.12, i CellProtocolDocuments. Det er ikke sant i CellScaffold: to kopier av `validatePurposeRef` har et eget og videre mønster (TESTRESULT.md#regex). Bladet er derfor ikke helt oppfylt.

## forslag

`forslag-til-noder.md` har 154 rader og 0 uten utfall. PDD-formålene: 423 nye noder er inne som kandidater, og de 48 avvikene er rettet i `migrering/RETTELSER.md`. 34 av 552 refs i §1 i PDD-ene normaliseres ikke (avkuttede fragmenter og refs nevnt bare i prosa), så blad G sitt mål «0 avvik» gjelder nodene, ikke hver ref i teksten.

## Det som ikke er oppfylt eller ikke bekreftet

1. **Sammensatt main er ikke testet.** `43efa05` (#126) og `ff67a6f` (#125) gikk inn med `[skip ci]`. Mac-testen gjaldt `5bcae7d`, som har samme kode som `43efa05`. `ff67a6f` er ikke kjørt.
2. **Terskelen for kjøretid er ikke satt.** Den lar seg ikke overføre mellom de to skriverne, og 30 meldinger uten formål er for få. Registeret med 745 noder bør ikke brukes i kjøretid med terskel 0,160: da er 20 % av forslagene falske.
3. **CellScaffold har eget ref-mønster** to steder. Meldt til tråden «Gjøre purposeRef påkrevd overalt».
4. **Importfila er ikke lastet i Formål-fanen.**
5. **To kontrakter har fortsatt gammel form** (`agent_trust_package_contract_v0.json`, `conference_entity_template_v0.json`), fordi CellScaffold bruker strengene ordrett. Utenfor denne PDD-en, men gjenstår.
6. **Formålsbetingelsen i Agreement** bruker `PurposeRefNotation`, men er ikke landet. Det hører til den tråden.

## Lærdommer

- En regel som sier «ingen egen regex» må ha en test som leter etter dem. Kopien i `check_commons_mapping.mjs` kom inn samme uke som regelen.
- Gammel form overlever i fritekst (`successSignals`) og i veiledninger (skill, README). Skanningen må dekke tekstfelt, ikke bare ref-felt.
- En terskel kan ikke settes med 15 negative eksempler per halvdel.
