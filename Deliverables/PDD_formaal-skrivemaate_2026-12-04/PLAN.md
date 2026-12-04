# PLAN — én skrivemåte for formål

G1 godkjent 2026-12-04 kl. 22:08 (Kjetil). Han svarte ikke enkeltvis på spørsmålene i FORMAALSSPEC §6, så anbefalingene der gjelder:

1. `benk` blir scaffold/digipomps-workbench.
2. Pakkeformålene (17) og runtime-nodene (11) blir noder i Book 23.
3. Seks duplikater slås sammen. Arbeidsbenk-assistenten flyttes med barna sine til `benk.workbench-assistant`.
4. PDD-formålene (423) går inn nå som candidate.
5. Avsluttede PDD-er skrives ikke om. De leses gjennom normaliseringen.

Grunnlag: CellProtocolDocuments `34a7774` + denne grenen, CellProtocol `256ea62`, CellScaffold `fdee678`. Swift bygges og testes på Macen gjennom køen. Ingen GitHub Actions-minutter, og ingen PR i CellProtocol før Mac-testen er grønn, fordi en PR starter Actions.

## Arbeidspakker

| WP | Blad | Hva | Test som skal bli grønn | Utfører |
|---|---|---|---|---|
| WP0 | (pakke) | Baseline: `purpose_dev.py validate` (5 feil fra før), `purpose_notation.py check-registry` (154), fixtures (0) | test.regression (før) | Claude, i skyen |
| WP1 | A | Regelen endelig: `haven_purpose_notation_v1.json` får status `v1`. Nodeskjemaet (`haven_purpose_composition_v0.schema.json#/$defs/node`) får `scope`, `scopeName`, `status`-enum, `formerRefs`, `replacedBy` og `matchingHints.frames`. Book 23 får et avsnitt om skrivemåten. | test.notation.fixtures-py, test.notation.no-own-regex | Claude |
| WP2 | B, E | `PurposeRefNotation` i CellBase (CellProtocol), med `normalize(_:) throws` og `validate(node:)`. Regelen leses fra en kopi av notation-fila i pakken. Testen kjører de samme fixtures. Leveres først, fordi formålsbetingelsen i Agreement venter på den. | test.notation.fixtures-swift | Claude skriver, kjøres i køen på Macen |
| WP3 | C | Migrering av Book 23: scope på alle noder, `candidate.`-prefikset fjernet med `formerRefs`, `hints` → `matchingHints`. Pakkeregisteret og lærdomsregisteret får ny form, og `purpose_dev.py`-malen skriver `purpose://<slug>` med status candidate. Commons-nodene fra PR #70 flettes inn når den er merget. | test.registry.check, test.registry.no-candidate-prefix, test.registry.former-refs-resolve, test.purpose-dev.validate | Claude |
| WP4 | D, G | Inn i Book 23 med status candidate: forslagene (147 + 6 sammenslått), uttrykkene fra kartleggingstråden og PDD-formålene (423). De 48 PDD-avvikene rettes. Det gjelder 22 uten forelder, 18 uten tittel, 13 uten sammendrag og 8 med bredere scope enn forelderen. Hver rettelse står i en tabell. Lages også: importfil for Formål-fanen. | test.proposals.table, test.proposals.purpose-review, test.registry.check | Claude |
| WP5 | F | T2 på registeret slik det ligger i Book, sammen med kartleggingstråden. Terskelen (0,160, satt for 97 noder) settes på nytt på et eget utviklingssett, ikke på testsettet. | test.t2.rerun | Kartleggingstråden måler, Claude leverer registeret |
| WP6 | (pakke) | TESTRESULT.md og ACCEPT.md bygget fra loggene, kontrollert av en uavhengig lesning. Book 35 og lærdommer oppdateres. | test.docs-updated, test.status-current | Claude |

Rekkefølge: WP0 → WP1 → WP2 (Swift, inn i køen straks) → WP3 → WP4 → WP5 → WP6. WP3 og WP4 kan gå mens WP2 bygger på Macen.

## Det som teller som fremdrift (FORMAALSSPEC §3)

- CellProtocolDocuments-PR med regel, migrert register og kandidater.
- CellProtocol-gren med `PurposeRefNotation` og grønn Mac-test, deretter PR.
- Importfil for Formål-fanen.
- TESTRESULT.md med tall før og etter.

Ingen PR merges før du har sett testresultatet.

## Risiko

- PR #70 (commons) endrer den samme fila. Jeg fletter etter den, og ikke før.
- Endrer andre tråder Book 23 i mellomtiden, tar migreringsskriptet dem med. Skriptet kjøres på nytt rett før PR.
- Flere noder gir flere falske treff (16,7 % → 20–23 %). Registeret er ikke klart for kjøretid før terskelen er satt på nytt i WP5.
