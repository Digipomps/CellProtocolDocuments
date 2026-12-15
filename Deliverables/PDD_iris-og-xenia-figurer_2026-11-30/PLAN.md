# PLAN — Iris og Xenia

**Status: venter på G2.** G1 godkjent av Kjetil 2026-11-30 («ja - greit for nå»), med Iris som gir seg når brukeren er over, og `haven-figure-traits.v2` som forslag.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå | Si «G2 godkjent» (eller «auto») | Da skriver jeg personene og malene. |
| Etterpå | Les de to persondokumentene og si hva som skal endres | G3 er ditt ord. |

## Arbeidspakker

| AP | Formål | Hva | Utfører | Tester |
|---|---|---|---|---|
| 1 | `.mal` | `maler/haven-figure-template.v1.json` + forslag `haven-figure-traits.v2` (tålmodig, gjestfri) | Claude | test.mal.gyldig |
| 2 | `.maler` | `maler/lag_figur.py`: lager og avviser instanser | Claude | test.mal.avviser |
| 3 | `.iris`, `.iris.grenser` | `IRIS_PERSONA.md`, `maler/iris.v1.json` | Claude | test.iris.* |
| 4 | `.xenia`, `.xenia.grenser` | `XENIA_PERSONA.md`, `maler/xenia.template.v1.json` | Claude | test.xenia.dok, .instans, .grenser |
| 5 | `.xenia.palazzo` | `maler/xenia.palazzo.v1.json`, kontroll mot `PalazzoConciergeCorpusCell.swift` og Palazzo-stilguiden | Claude | test.xenia.palazzo |
| 6 | `.ikke-kjoretid` | Kontroll: ingen endring i CellScaffold eller PalazzoScaffold | Claude | test.ingen-kode |

Alt er filer i denne mappen. Ingen bygg, ingen push.
