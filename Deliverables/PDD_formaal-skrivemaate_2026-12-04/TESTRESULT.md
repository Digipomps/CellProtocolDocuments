# TESTRESULT — én skrivemåte for formål

Grunnlag: CellProtocolDocuments-branchen `claude/project-thread-qs586y` og CellProtocol-branchen `claude/project-thread-qs586y` (`5bcae7d`). Python er kjørt i skyøkten 05.12, etter at main med PR #70 (commons) er flettet inn og migreringen er kjørt på nytt. Swift er kjørt på Macen i køen 05.12 (HD-0553). Tallene under er hentet fra kjøringene. 07.12 er Python-testene kjørt på nytt på main (`3716028`) og T2 målt (se #t2).

| testRef | Resultat | Evidens |
|---|---|---|
| test.notation.fixtures-py | grønn: 29 tilfeller, 0 feil | `python3 Tools/PurposePackages/purpose_notation.py fixtures` |
| test.notation.fixtures-swift | grønn: 4 av 4 tester (se #swift). På CellProtocol main siden 07.12 (`43efa05`, PR #126) | HD-0553, `HAVEN-Deploy/_handoff/FORMAAL-SKRIVEMAATE-20261205/wp2-test-r2.svar.md` |
| test.notation.no-own-regex | delvis: ett avvik gjenstår i CellScaffold (se #regex) | grep 07.12 i CellProtocol `ff67a6f`, CellScaffold `90f44165`, CellProtocolDocuments `3716028` |
| test.registry.check | grønn: 745 noder, 0 feil (før: 140 noder på main etter #70; 106 noder og 154 feil før #70) | `purpose_notation.py check-registry` |
| test.registry.no-candidate-prefix | grønn med unntak, etter tre rettelser 07.12 (se #prefiks) | skanning 07.12 |
| test.registry.former-refs-resolve | grønn for Book 23: 106 av 106 gamle refs gir en node. §1 i PDD-ene: 518 av 552 refs normaliseres (se #refs) | skript i commit-meldingen |
| test.purpose-dev.validate | grønn: OK, 0 feil (før #70: 5 feil på samme manglende ref) | `purpose_dev.py validate` |
| test.proposals.table | grønn: 154 av 154 forslag har node |
| test.commons.mapping | grønn: 38 commons-formål peker til 36 Book 23-noder, én rot; alle 38 `purpose.<navn>` normaliseres | `check_commons_mapping.mjs` mot CellProtocol main `3de4279`, `normalize()` | `forslag-til-noder.md` |
| test.proposals.purpose-review | grønn: 697 noder (666 kandidater), én rot, 0 foreldre utenfor treet | `formaalsside/kandidater.purpose-review.json` |
| test.t2.rerun | målt 07.12: 65,1 % med gammel terskel, 54,2 % med terskel fra utviklingssett (se #t2) | `maaling/t2e.py`, `maaling/t2e_resultat.json` |
| test.regression (Python) | grønn: 84 av 84 på main 07.12 (05.12: 47 av 47; før: 2 røde, se #regression) | `pytest Tools/PurposePackages/tests` |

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

Målt 07.12 i skyøkten med matcheren fra 07.10 (frosset) og `maaling/t2e.py`. Registeret er `Book/haven_purpose_knowledge_base_v0.json` på main (`3716028`): 745 noder, derav 42 active, 30 draft, 666 candidate og 7 retired. Matcheren leser 766 noder, fordi 28 noder fra oktober (samtalehandlinger med flere) ikke står i Book 23 og er beholdt. Testsettet er det uavhengige settet fra to skrivere (U1 og U2): 212 meldinger med fasit og 30 uten formål.

Før (rapporten 04.12): på det gamle settet med 39 ytringer 20,5 % med bare tittel og utfall. På det uavhengige settet 27,4 % uten uttrykk og uten scope, og 53,3 % med uttrykk som overlegg utenfor registeret.

| Scope brukt | Terskel | Riktig formål | Feil formål | Ukjent | Riktig blant tre | Falske forslag (30 uten formål) |
|---|---|---|---|---|---|---|
| nei | 0,160 (gammel) | 51,9 % | 40,6 % | 7,5 % | 74,5 % | 23,3 % |
| ja, som rangering | 0,160 (gammel) | 65,1 % (95 %: 58,5–71,2) | 24,1 % | 10,8 % | 79,7 % | 20,0 % |
| ja, som filter | 0,160 (gammel) | 55,7 % | 34,4 % | 9,9 % | 75,0 % | 16,7 % |
| ja, som rangering | fra utviklingssett, krav ≤ 10 % falske | 54,2 % | 20,7 % | 25,0 % | 67,5 % | 10,0 % |
| ja, som rangering | fra utviklingssett, krav ≤ 5 % falske | 52,8 % | 19,8 % | 27,4 % | 65,1 % | 10,0 % |

Slik er terskelen satt: den velges på den ene skriverens meldinger og måles på den andres, begge veier, og tallene er vektet sammen. Testsettet er altså aldri brukt til å velge terskelen det måles med.

Funn:
- Tallene på Book-registeret er de samme som på tørrkjøringen 04.12 (65,6 % og 20 %). Migreringen har ikke endret det matcheren ser.
- Terskelen lar seg ikke overføre mellom skriverne. Valgt på U1 blir den 0,30 og gir 0 % falske og 45,1 % riktige på U2. Valgt på U2 blir den 0,21 og gir 20 % falske og 62,7 % riktige på U1. Hver halvdel har bare 15 meldinger uten formål, så én melding er 6,7 prosentpoeng. Det er for lite til å sette en terskel for kjøretid.
- Det gamle settet (39 ytringer): 20,5 % før, 48,7 % nå med scope og gammel terskel, 38,5 % med terskel 0,21.
- Én fasit-ref finnes ikke i registeret: `purpose://candidate.film-og-medie-scaffold.lagring.betales`. Den teller som feil.

Ikke målt: de 5 nye formålene, de engelske erklæringene og de 3 mellomnodene fra T4. De er ikke godkjent og står ikke i Book 23.

## regex

Skanning 07.12 etter egne ref-mønstre i validatorer:
- CellProtocol main (`ff67a6f`): ingen. `PurposeRefNotation` er eneste sted.
- CellProtocolDocuments: `Tools/PurposeKnowledge/check_commons_mapping.mjs` hadde en egen kopi av mønsteret. Rettet 07.12: den leser nå `ref.pattern` og `ref.maxLength` fra regelfila. Kjørt etterpå: 38 commons-formål, 36 noder, OK.
- CellScaffold main (`90f44165`): `validatePurposeRef` i `DevelopmentStatusSnapshotProducerCore.swift:848` og `App/Services/DevelopmentStatusSnapshot.swift:659` har eget mønster, `^purpose://[a-z0-9][a-z0-9._/-]{0,112}$`. Det tillater skråstrek og understrek, som regelen avviser. Ikke rettet her: målet `DevelopmentStatusSnapshotProducerCore` har ingen avhengigheter, og endringen må bygges på Macen. Meldt til tråden «Gjøre purposeRef påkrevd overalt».
- Mønstre som bare finner refs i tekst før de normaliseres (`purpose_tree.py`, `migrate_notation_v1.py`, `extract_haven_graphs.py`) er ikke validatorer og er beholdt.

## prefiks

Rettet 07.12, funnet i kontrollen før ACCEPT:
- 14 `successSignals` i Book 23 (spillformålene) nevnte `purpose://candidate.game.…` i teksten. De peker nå på `purpose://game.…`, som finnes.
- `SKILL_haven-purpose-driven-dev.md` lærte fortsatt bort `purpose://candidate.<slug>.<name>` for nye noder.
- `Tools/PurposePackages/README.md` sa at malen beholder `purpose://candidate.<slug>.root`. Malen skriver `purpose://<slug>.root`.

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
