# Testresultater — HD-0566

Last verified against code: 2026-12-06. Docs-base fb0244d5b2ca65da4544454e4ef64516a9e29909 (PR 74). Swift-base d90e3923e1c942a08b0ff306eaae64a607ca2043; Swift-kandidat 4e78565f9d1ef644c4dc03a9813897f17a167919.

| Måling | Før | Etter |
|---|---:|---:|
| Book positive kontroller | 0/6 | 5/6 |
| Book falske positive | 0/6 | 0/6 |
| Book eksisterende korpus | 49/65 | 49/65 |

Ingen nye issues og ingen endrede topPurposeRefs i de 65 regresjonstilfellene. Alle 745 gamle noder er uendret. Registervalidator: 746 noder, 0 feil. Notasjonsfixtures: 0 feil. Indeks regenerert to ganger med identiske bytes. Patchens seks kjørbare JS-kontroller består.

Den gamle basen c861f312 ble kjørt på nytt: 55/65. Korpuset er byte-identisk med dagens. Endringen til 49/65 er allerede til stede i PR 74-basen; detaljene er bevart i maaling/upstream-baseline-drift.json. Dette er ikke en fullt grønn eksisterende suite, selv om kandidatens differanse er grønn.

Swift-kilden i gammel base 4b803082 og dagens main er byte-identisk. git apply --check og ci/check-value-literals.sh består. Dette beviser ikke kompilering. XCTest er åpen; den tidligere native-measurement.json målte adapteren, ikke AppTests. Kandidaten har én replay-test med 97 rader og den opprinnelige testen med fem eksempler.

## Reproduksjon

Lag en ren baseline-utsjekk på docs-base ovenfor. Fra kandidatens repo:

```sh
node Tools/PurposeKnowledge/compare_evidence_sufficiency.mjs <baseline-repo> <output-dir>
python3 Tools/PurposePackages/purpose_notation.py check-registry
python3 Tools/PurposePackages/purpose_notation.py fixtures
node Tools/PurposeKnowledge/test_evidence_sufficiency.mjs
```

Swift skal kjøres fra det SHA-bundne køskriptet i HAVEN-Deploy/_handoff/HD-0566 etter Deploy-admission, på HavenBygg med repoets bounded runner. Ingen direkte swift-kommando her autoriserer å gå utenom køen.
