# PLAN — tillegg: én kanonisk kilde, deklarerte tilleggskilder

**Status: venter på G2.** G1 godkjent av Kjetil 2026-12-15. Formålene står i `TILLEGG_KILDER_2026-11-30.md`. Dette er Python og JSON, uten Swift og uten bygg.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå | Si «G2 godkjent» | Da lager jeg kilderegisteret og de tre kontrollene. |
| Etter AP4 | Si hvilke av de gjenværende frasekollisjonene som er riktige (for eksempel samme frase på forelder og barn) | Bare du kan si at en kollisjon er ment. |

## Arbeidspakker

| AP | Formål | Hva | Utfører | Test |
|---|---|---|---|---|
| 1 | `kilder-deklarert` | `Book/purpose_sources_v0.json`: hver fil med formål, med rolle (`canon`, `overlay`, `supply`, `demand-candidate`, `generated`), eier, status og sha256 | Claude | test.kilder.ingen-udeklarert |
| 2 | `kilder-deklarert` | `Tools/PurposeKnowledge/check_sources.py`: finner alle filer med `purpose://` i CellScaffold, CellProtocolDocuments og Kallimachos, og feiler på en som ikke er registrert | Claude | test.kilder.ingen-udeklarert |
| 3 | `skal-ikke.stille-overstyring` | Samme verktøy avviser et tillegg som endrer tittel, mål eller forelder på en kanonisk node (negativ prøve) | Claude | test.kilder.overstyring-avvist |
| 4 | `frase-eies-av-en` | Frasekontroll på tvers av kildene, med en liste over godkjente unntak. Rapport over dagens åtte kollisjoner | Claude | test.kilder.frase-unik |
| 5 | `kopier-er-genererte` | Kontroll av `sourceSHA256` i runtime-kopien og kapabilitetsindeksen. I dag har de ingen hash, så kontrollen rapporterer «ikke generert». Selve generatoren hører til WP2 i dette PDD-et og krever bygg | Claude | test.kilder.kopi-fersk |

PR mot CellProtocolDocuments (ingen CI). Ingen endring i Book 23-nodene, Swift eller CellScaffold. Kontrollen blir ikke et CI-krav før du sier det.
