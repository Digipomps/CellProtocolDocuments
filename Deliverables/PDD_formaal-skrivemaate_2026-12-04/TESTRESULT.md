# TESTRESULT — én skrivemåte for formål

Grunnlag: CellProtocolDocuments-branchen `claude/project-thread-qs586y` og CellProtocol-branchen `claude/project-thread-qs586y` (`5bcae7d`). Python er kjørt i skyøkten 05.12, etter at main med PR #70 (commons) er flettet inn og migreringen er kjørt på nytt. Swift er kjørt på Macen i køen 05.12 (HD-0553). Tallene under er hentet fra kjøringene. Rapporten er ikke kontrollert av en uavhengig lesning ennå.

| testRef | Resultat | Evidens |
|---|---|---|
| test.notation.fixtures-py | grønn: 29 tilfeller, 0 feil | `python3 Tools/PurposePackages/purpose_notation.py fixtures` |
| test.notation.fixtures-swift | grønn: 4 av 4 tester (se #swift) | HD-0553, `HAVEN-Deploy/_handoff/FORMAAL-SKRIVEMAATE-20261205/wp2-test-r2.svar.md` |
| test.notation.no-own-regex | delvis: Agreement-tråden bytter `PurposeRefSyntax` mot `PurposeRefNotation` når denne er landet | `PurposeCondition.swift` på `claude/project-thread-qmsbcd` |
| test.registry.check | grønn: 745 noder, 0 feil (før: 140 noder på main etter #70; 106 noder og 154 feil før #70) | `purpose_notation.py check-registry` |
| test.registry.no-candidate-prefix | grønn med unntak (se #prefiks) | skanning 05.12 |
| test.registry.former-refs-resolve | grønn for Book 23: 106 av 106 gamle refs gir en node. §1 i PDD-ene: 518 av 552 refs normaliseres (se #refs) | skript i commit-meldingen |
| test.purpose-dev.validate | grønn: OK, 0 feil (før #70: 5 feil på samme manglende ref) | `purpose_dev.py validate` |
| test.proposals.table | grønn: 154 av 154 forslag har node |
| test.commons.mapping | grønn: 38 commons-formål peker til 36 Book 23-noder, én rot; alle 38 `purpose.<navn>` normaliseres | `check_commons_mapping.mjs` mot CellProtocol main `3de4279`, `normalize()` | `forslag-til-noder.md` |
| test.proposals.purpose-review | grønn: 697 noder (666 kandidater), én rot, 0 foreldre utenfor treet | `formaalsside/kandidater.purpose-review.json` |
| test.t2.rerun | venter: kartleggingstråden kjører T2 på Book-registeret med ny terskel | — |
| test.regression (Python) | grønn: 47 av 47 (før: 2 røde, se #regression) | `pytest Tools/PurposePackages/tests` |

## swift

- Første kandidat, `54125d7`, kompilerte ikke med Swift 6.4.2: `operator can throw but expression is not marked with 'try'` på `PurposeRefNotation.swift:107`.
- Retting på én linje: `5bcae7d`.
- `swift test --filter PurposeRefNotationTests`: 4 tester, 4 grønne.
- Hele `swift test`:
  - Kandidaten: 2 167 tester, 0 feil. Det er CellBaseTests 2 137 (6 hoppet over), HavenCommonsTests 27 og CellNearbyTests 3.
  - main `3de4279`: 2 163 tester, 0 feil.
  - Differansen er +4, altså de nye testene.
- `f09b0b1` endrer bare kopien av regelfila (`documentStatus`, `implementations`). Testene leser ikke de feltene, og den er ikke kjørt for seg.

## prefiks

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
