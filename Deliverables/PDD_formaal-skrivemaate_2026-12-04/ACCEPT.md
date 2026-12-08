# ACCEPT — én skrivemåte for formål

Skrevet 07.12.2026. Forventningen er FORMAALSSPEC §3, slik den ble godkjent i G1 (04.12) og G2 (05.12). Tallene står i TESTRESULT.md. Rapporten er lest av en uavhengig kontroll 07.12; den fant ni avvik, som er rettet eller ført opp under. G3 godkjent av Kjetil 07.12 kl. 16:49.

## Forventning mot faktisk

| Leveranse | Forventet | Faktisk | Vurdering |
|---|---|---|---|
| Regelen | `Book/haven_purpose_notation_v1.json` | På main siden 06.12 (PR #74), `documentStatus: v1` | oppfylt |
| Samsvarsfixtures og Python-referanse | 29 tilfeller, 0 feil | 54 tilfeller, 0 feil, kjørt 07.12 (`syntax`-seksjonen kom til i #76) | oppfylt |
| Migrert register | `check-registry` 0 feil (før: 154) | 753 noder, 0 feil, kjørt 07.12 | oppfylt |
| Forslag → node-tabell | 170 rader | 154 rader, alle med node: 148 kandidater og 6 sammenslått. 170 var et anslag i G1 | oppfylt, med avvik i tallet |
| Kandidatene klare til godkjenning | importfil for Formål-fanen | `formaalsside/kandidater.purpose-review.json`: 705 noder, 674 kandidater, én rot. Fila er ikke lastet i arbeidsbenken | delvis: ikke prøvd i flaten |
| Swift-port med samme fixtures | `PurposeRefNotationTests` grønn på Macen | 4 av 4, hele suiten 2 167 og 0 feil (HD-0553, ikke kontrollert på nytt i dag). På CellProtocol main `43efa05` siden 07.12 | oppfylt, med ett forbehold (punkt 1 under) |
| T2 på nytt | tall før og etter, målt på registeret uten overlegg | 66,0 % riktig formål og 10 % falske forslag på bare Book-registeret med scope (før: 20,5 % og 27,4 %) | oppfylt som måling; terskelen er ikke klar (punkt 2) |

## regel

Blad A krever at ingen validator har egen ref-regex. Det er sant i CellProtocol og, etter rettelsen 07.12, i CellProtocolDocuments. Det er ikke sant i CellScaffold: to kopier av `validatePurposeRef` og ett JSON-skjema har egne og videre mønstre. I tillegg sjekker rundt seksten steder bare prefikset `purpose://` (TESTRESULT.md#regex). Bladet er ikke oppfylt før tråden «Gjøre purposeRef påkrevd overalt» har levert sin WP3.

## forslag

`forslag-til-noder.md` har 154 rader og 0 uten utfall. PDD-formålene: 423 nye noder er inne som kandidater, og de 48 avvikene er rettet i `migrering/RETTELSER.md`. 34 av 552 refs i §1 i PDD-ene normaliseres ikke (avkuttede fragmenter og refs nevnt bare i prosa). Blad G sitt mål «0 avvik» gjelder derfor nodene, ikke hver ref i teksten, og det gjelder de 67 PDD-ene som fantes 04.12. Disse tre tallene er ikke kontrollert på nytt i dag.

## docs

- Book 23 §2.1 beskriver skrivemåten (PR #74).
- Book 35 §2.1 og eksempelet er rettet til ny form 07.12.
- `Tools/PurposePackages/README.md` og `SKILL_haven-purpose-driven-dev.md` er rettet 07.12. Skillen som er installert hos agentene er en egen kopi og er ikke oppdatert herfra.
- Book 04 §3.1 (formålsbetingelsen) eies av Agreement-tråden.

## status

STATUS.md er ført à jour 07.12: G2, tre planbytter og loggen for 05.–07.12.

## stubs

Ikke relevant: ingen celle og ingen handler er laget.

## Det som ikke er oppfylt eller ikke bekreftet

1. **Sammensatt main er testet av en annen tråd, ikke av denne.** `43efa05` (#126) og `ff67a6f` (#125) gikk inn med `[skip ci]`. Mac-testen gjaldt `5bcae7d`, som har samme kode som `43efa05` (forskjellen er en README). `ff67a6f` endrer 17 filer. Tråden «Gjøre purposeRef påkrevd overalt» melder 07.12 at kildetreet er likt `4ea1a1a6`, som ble kjørt på Macen med 2 177 tester og 0 feil (kvittering `HAVEN-Deploy/_handoff/PURPOSEREF-20261204/wp0v2-suite-r2.svar.md`). Jeg har ikke lest kvitteringen selv.
2. **Terskelen for kjøretid er ikke satt.** Den lar seg ikke overføre mellom de to skriverne, og 30 meldinger uten formål er for få. Den trenger et større sett uten formål.
3. **CellScaffold har egne ref-mønstre og prefiks-sjekker** (se #regel).
4. **Importfila er ikke lastet i Formål-fanen.**
5. **To kontrakter har fortsatt gammel form** (`agent_trust_package_contract_v0.json`, `conference_entity_template_v0.json`), fordi CellScaffold bruker strengene ordrett. Utenfor denne PDD-en, men gjenstår.
6. **PDD-er opprettet etter 04.12** har ikke fått nodene sine inn i registeret (bortsett fra denne).
7. **Formålsbetingelsen i Agreement** bruker `PurposeRefNotation`, men er ikke landet. Det hører til den tråden.

## Lærdommer

- En regel som sier «ingen egen regex» må ha en test som leter etter dem. Kopien i `check_commons_mapping.mjs` kom inn samme uke som regelen.
- Gammel form overlever i fritekst (`successSignals`) og i veiledninger (skill, README, Book 35). Skanningen må dekke tekst, ikke bare ref-felt.
- Et verktøy som hopper over sin egen PDD etterlater den som eneste PDD utenfor registeret.
- En måling som skal vise hva registeret gir, må kjøres uten det gamle leksikonet over. Først da viste det seg at registeret alene gir færre feil.
- En terskel kan ikke settes med 15 negative eksempler per halvdel.
