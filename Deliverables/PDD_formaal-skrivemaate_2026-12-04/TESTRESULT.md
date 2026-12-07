# TESTRESULT — én skrivemåte for formål

Grunnlag: CellProtocolDocuments-branchen `claude/project-thread-qs586y` og CellProtocol-branchen `claude/project-thread-qs586y` (`5bcae7d`). Python er kjørt i skyøkten 05.12, etter at main med PR #70 (commons) er flettet inn og migreringen er kjørt på nytt. Swift er kjørt på Macen i køen 05.12 (HD-0553). Tallene under er hentet fra kjøringene. 07.12 er Python-testene kjørt på nytt på main (`3716028`) og T2 målt (se #t2).

| testRef | Resultat | Evidens |
|---|---|---|
| test.notation.fixtures-py | grønn: 54 tilfeller, 0 feil (22 syntax, 21 normalize, 11 validateNode; 29 før `syntax`-seksjonen kom i #76) | `python3 Tools/PurposePackages/purpose_notation.py fixtures` |
| test.notation.fixtures-swift | grønn: 4 av 4 tester (se #swift). På CellProtocol main siden 07.12 (`43efa05`, PR #126) | HD-0553, `HAVEN-Deploy/_handoff/FORMAAL-SKRIVEMAATE-20261205/wp2-test-r2.svar.md` |
| test.notation.no-own-regex | delvis: ett avvik gjenstår i CellScaffold (se #regex) | grep 07.12 i CellProtocol `ff67a6f`, CellScaffold `90f44165`, CellProtocolDocuments `3716028` |
| test.registry.check | grønn: 753 noder, 0 feil (745 + denne PDD-ens åtte noder, lagt inn 07.12; før: 140 noder på main etter #70; 106 noder og 154 feil før #70) | `purpose_notation.py check-registry` |
| test.registry.no-candidate-prefix | grønn med unntak, etter tre rettelser 07.12 (se #prefiks) | skanning 07.12 |
| test.registry.former-refs-resolve | grønn for Book 23: 106 av 106 gamle refs gir en node. §1 i PDD-ene: 518 av 552 refs normaliseres (se #refs) | skript i commit-meldingen |
| test.purpose-dev.validate | grønn: OK, 0 feil, både for hele repoet og for PDD-mappen (se #validate) | `purpose_dev.py validate` |
| test.proposals.table | grønn: 154 av 154 forslag har node (148 kandidater, 6 sammenslått) | `forslag-til-noder.md` |
| test.commons.mapping | grønn: 38 commons-formål peker til 36 Book 23-noder, én rot; alle 38 `purpose.<navn>` normaliseres | `check_commons_mapping.mjs` mot CellProtocol main `ff67a6f` (07.12), `normalize()` |
| test.proposals.purpose-review | delvis: strukturen stemmer (705 noder, 674 kandidater, én rot, 0 foreldre utenfor treet; laget på nytt 07.12). Fila er ikke lastet i Formål-fanen | `formaalsside/kandidater.purpose-review.json` |
| test.t2.rerun | målt 07.12 på bare Book-registeret: 66,0 % riktig og 10 % falske forslag med gammel terskel; 59,0 % og 6,7 % med terskel fra utviklingssett (se #t2) | `maaling/t2b/t2e.py`, `maaling/t2e_resultat_bare-book.json` |
| test.regression (Python) | grønn: 84 av 84 på main 07.12 (05.12: 47 av 47; før: 2 røde, se #regression) | `pytest Tools/PurposePackages/tests` |
| test.build | grønn for CellProtocol på Macen 05.12 (se #swift). Ikke kjørt for `ff67a6f` | HD-0553 |
| test.cell.contract-fixtures | grønn: samme som fixtures over (positive og negative tilfeller) | `contract/README.md` |
| test.cell.auth-negative, test.cell.stub-scan, test.cells.capability-audit | ikke relevant: ingen celle, ingen handler og ingen tilgangssjekk er laget her | — |
| test.cells.dataflow-matches-contracts | grønn ved lesning: hver kant i `dataflow.md` har en kontrakt | `dataflow.md` |
| test.docs-updated, test.status-current | se ACCEPT.md#docs og #status | — |

## swift

- Første kandidat, `54125d7`, kompilerte ikke med Swift 6.4.2: `operator can throw but expression is not marked with 'try'` på `PurposeRefNotation.swift:107`.
- Retting på én linje: `5bcae7d`.
- `swift test --filter PurposeRefNotationTests`: 4 tester, 4 grønne.
- Hele `swift test`:
  - Kandidaten: 2 167 tester, 0 feil. Det er CellBaseTests 2 137 (6 hoppet over), HavenCommonsTests 27 og CellNearbyTests 3.
  - main `3de4279`: 2 163 tester, 0 feil.
  - Differansen er +4, altså de nye testene.
- `f09b0b1` endrer bare kopien av regelfila (`documentStatus`, `implementations`). Testene leser ikke de feltene, og den er ikke kjørt for seg.

## t2

Målt 07.12 i skyøkten med matcheren fra 07.10 (frosset). Alt som trengs for å kjøre på nytt ligger i `maaling/`: `PYTHONHASHSEED=0 python3 maaling/t2b/t2e.py bare-book`.

- Registeret er `Book/haven_purpose_knowledge_base_v0.json` på main `3716028`: 745 noder (42 active, 30 draft, 666 candidate, 7 retired). De åtte nodene som kom til 07.12 er ikke med i målingen.
- Testsettet er det uavhengige settet fra to skrivere (U1 og U2): 212 meldinger med fasit og 30 uten formål.
- «Bare Book» betyr at matcheren ser de 738 nodene som ikke er retired, og bare det som står på dem: tittel, sammendrag, utfall og `matchingHints`. Ingenting fra oktober-leksikonet og ingen noder utenfor Book 23.
- «Med overlegg» er metoden fra T2b–T2d: oktober-leksikonet ligger fortsatt over, og 28 oktober-noder som ikke står i Book 23 (samtalehandlinger med flere) er med, i alt 766. Der regnes et svar som er en samtalehandling ikke som falskt forslag.

Før (rapporten 04.12): på det gamle settet med 39 ytringer 20,5 % med bare tittel og utfall. På det uavhengige settet 27,4 % uten uttrykk og uten scope.

| Register | Scope brukt | Terskel | Riktig formål | Feil formål | Ukjent | Riktig blant tre | Falske forslag (30 uten formål) |
|---|---|---|---|---|---|---|---|
| bare Book | nei | 0,160 (gammel) | 53,8 % | 30,2 % | 16,0 % | 72,2 % | 16,7 % |
| bare Book | ja, som rangering | 0,160 (gammel) | 66,0 % (95 %: 59,9–72,2) | 17,0 % | 17,0 % | 76,4 % | 10,0 % |
| bare Book | ja, som filter | 0,160 (gammel) | 59,4 % | 21,2 % | 19,3 % | 75,9 % | 13,3 % |
| bare Book | ja, som rangering | fra utviklingssett, krav ≤ 10 % falske | 59,0 % | 15,1 % | 26,0 % | 68,4 % | 6,7 % |
| med overlegg | ja, som rangering | 0,160 (gammel) | 65,1–65,6 % | 23,6–24,1 % | 10,8 % | 79,7–80,2 % | 20,0 % |
| med overlegg | ja, som rangering | fra utviklingssett, krav ≤ 10 % falske | 54,2 % | 20,8 % | 25,0 % | 67,5 % | 10,0 % |

Slik er terskelen satt: den velges på den ene skriverens meldinger og måles på den andres, begge veier, og tallene er vektet sammen. Testsettet er aldri brukt til å velge terskelen det måles med.

Funn:
- Registeret alene er nok. Uten oktober-leksikonet treffer matcheren like ofte (66,0 % mot 65,1–65,6 %) og foreslår sjeldnere feil (17 % mot 24 % feil formål, 10 % mot 20 % falske forslag). Blad F krever måling uten overlegg, og det er den første raden med scope.
- Terskelen lar seg fortsatt ikke overføre mellom skriverne. På bare Book: valgt på U1 blir den 0,28 og gir 0 % falske og 50,0 % riktige på U2; valgt på U2 blir den 0,16 og gir 13,3 % falske og 67,3 % riktige på U1. Hver halvdel har 15 meldinger uten formål, så én melding er 6,7 prosentpoeng. Det er for lite til å sette en terskel for kjøretid.
- Det gamle settet (39 ytringer): 20,5 % før, 48,7 % nå (bare Book, scope som rangering, terskel 0,160).
- Kjøringen er ikke helt deterministisk: ett likt-poeng-tilfelle avgjøres av Pythons hash-frø. Det flytter «riktig blant tre» med 0,5 prosentpoeng på bare Book, og «riktig formål» med 0,5 på overlegg. Tallene over er intervallet fra frø 0, 1 og 2 der de avviker.
- Én fasit-ref finnes ikke i registeret: `purpose://candidate.film-og-medie-scaffold.lagring.betales`. Den teller som feil.
- Scope-vektene (rangeringen) er de samme som i T2b 04.12. Det er ikke avklart om de ble justert på dette settet. Er de det, er tallene med scope ikke målt på helt usett data.

Ikke målt: de 5 nye formålene, de engelske erklæringene og de 3 mellomnodene fra T4. De er ikke godkjent og står ikke i Book 23.

## regex

Skanning 07.12 etter egne ref-mønstre i validatorer:
- CellProtocol main (`ff67a6f`): ingen. `PurposeRefNotation` er eneste sted.
- CellProtocolDocuments: `Tools/PurposeKnowledge/check_commons_mapping.mjs` hadde en egen kopi av mønsteret. Rettet 07.12: den leser nå `ref.pattern` og `ref.maxLength` fra regelfila. Kjørt etterpå: 38 commons-formål, 36 noder, OK.
- CellScaffold main (`90f44165`): `validatePurposeRef` i `DevelopmentStatusSnapshotProducerCore.swift:848` og `App/Services/DevelopmentStatusSnapshot.swift:659` har eget mønster, `^purpose://[a-z0-9][a-z0-9._/-]{0,112}$`. Det tillater skråstrek og understrek, som regelen avviser. Ikke rettet her: målet `DevelopmentStatusSnapshotProducerCore` har ingen avhengigheter, og endringen må bygges på Macen. Tråden «Gjøre purposeRef påkrevd overalt» har tatt det inn i sin WP3 (gren `claude/purposeref-wp3`).
- CellScaffold: `Sources/App/Resources/GameWorkshop/workbench-assistant-profile.v0.schema.json:34` har `"pattern": "^purpose://"`. Det er et skjema med eget, videre mønster. Meldt til samme tråd.
- Sjekker som bare ser etter prefikset `purpose://` uten regex er ikke rettet og hører til samme tråd: tre steder i CellProtocol (`PurposeBoundExternalAction.swift:922`, `SkeletonEditing.swift:397`, `DatabaseServiceGrant.swift:50`) og rundt tretten i CellScaffold (blant dem `PurposeCell.swift:1052`, `PurposeReviewCell.swift:691`, `ScaffoldMandate.swift:115`, `PortholeSurfaceAllowlist.swift:212`). De godtar refs som regelen avviser.
- Mønstre som bare finner refs i tekst før de normaliseres (`purpose_tree.py`, `migrate_notation_v1.py`, `extract_haven_graphs.py`) er ikke validatorer og er beholdt.

## prefiks

Rettet 07.12, funnet i kontrollen før ACCEPT:
- 14 `successSignals` i Book 23 (spillformålene) nevnte `purpose://candidate.game.…` i teksten. De peker nå på `purpose://game.…`, som finnes.
- `SKILL_haven-purpose-driven-dev.md` lærte fortsatt bort `purpose://candidate.<slug>.<name>` for nye noder.
- `Tools/PurposePackages/README.md` sa at malen beholder `purpose://candidate.<slug>.root`. Malen skriver `purpose://<slug>.root`.
- `Book/35_Purpose_Driven_Development_Workflow.md` §2.1 lærte bort samme gamle form, og eksempelet i linje 74 brukte den. Funnet av den uavhengige lesningen.
- `formaalsside/kandidater.purpose-review.json` er laget på nytt, så de 14 signalene er rettet der også.

Telt 07.12 utenfor `formerRefs`: 10 forekomster i `Book/*.json` (regelfila 2, fixtures 6, de to kontraktene 1 hver) og 18 i `Tools/` (verktøyene 5, testene 13). Alle beskriver eller tester den gamle formen, bortsett fra de to kontraktene. Verifikatoren i blad C sier 0; det riktige er 0 utenom disse.

Beskrivende omtale av den gamle formen står i `Book/23_Purpose_Knowledge_Base.md` (4) og `Book/04_Agreements_Contracts.md` (1).

`purpose://candidate.` finnes ikke lenger i noen ref i Book 23, bortsett fra i `formerRefs`. Unntakene er:
- Regelfila, fixtures og verktøyene, der den gamle formen er beskrevet og testet.
- To kontrakter: `agent_trust_package_contract_v0.json` og `conference_entity_template_v0.json`. Kode og tester i CellScaffold bruker samme streng ordrett, så kontraktene endres samtidig med koden. Den endringen er ikke en del av denne PDD-en.

## refs

34 refs i §1 i PDD-ene normaliseres ikke. Det er to slags:
- Avkuttede fragmenter i prosa, for eksempel `purpose://candidate.lister` fra «`purpose://candidate.lister.…`».
- Refs som bare er nevnt i teksten over tabellen, ikke i den, for eksempel `butterpop-method-v1`, som Kjetil ikke har vurdert.

## regression

- `test_validate_repository_warning_count_and_preserved_canonical_nodes` og `test_gates_cli_all_states_and_validate_false_green` (green) var røde før endringen.
  - Årsak: `purpose_dev.py validate` ga exit 1 fordi fem lærdommer pekte på en node som ikke fantes. PR #70 la inn noden, og etter flettingen er begge grønne.
  - Noden fra #70 hadde `scope: service` uten `scopeName`. Den fikk `gui`, med begrunnelsen i RETTELSER.md.
  - Ekstra retting: testen hadde tallet 18 hardkodet, mens registeret i dag gir 20. Testen regner nå tallet ut fra registeret.
- Endret i testene: `test_purpose_tree.py` forventer nå ny form (`purpose://eksempel.root`). Inndata i §1 står fortsatt i gammel form, så testen viser også normaliseringen.

## validate

`purpose_dev.py validate Deliverables/PDD_formaal-skrivemaate_2026-12-04` ga 3 feil 07.12, funnet av den uavhengige lesningen. Alle tre kom av at validatoren ble strengere i #75, etter G2:
- `contract/` manglet. Lagt til som en peker til regelen og fixtures i Book.
- `dataflow.md` manglet. Lagt til: hvem som leser regelen og registeret.
- §1-roten manglet scope. §1 har fått kolonnen Scope (protocol).

Etterpå: OK, 0 feil.

Samtidig viste det seg at denne PDD-ens egne åtte noder ikke sto i Book 23, fordi migreringen hopper over sin egen PDD. De er lagt inn som kandidater med `migrering/legg_til_egne_noder.py`. PDD-er som er opprettet etter 04.12 er ikke gått gjennom på samme måte.
