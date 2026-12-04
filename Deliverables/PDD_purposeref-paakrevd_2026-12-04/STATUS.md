# STATUS purposeref-paakrevd
- G1: godkjent 2026-12-04 (Kjetil, beslutningskort, med forslagene i §6)
- G2: godkjent 2026-12-04 (Kjetil, beslutningskort)
- G3: ikke startet

## Arbeidspakker
- WP0 (CellProtocol, Claude på Macen, HD-0538): gren `claude/purposeref-wp0`, kandidat `7ab7000` på `origin/main` `4e4a9c8`. Pushet, ingen PR.
  - Portjobb `purposeref-wp0-suite-r2` på HavenBygg, 2026-12-04 21:46–21:58Z. Grunnlinja hadde 2161 tester, 0 feil, 3/3 bundles og var komplett. Kandidaten hadde 2171 tester, 0 feil, 3/3 bundles og var komplett. Differansen på 10 er lik antall nye testmetoder.
  - Rød først: `testModifiersRejectPurposeRefWithWrongForm` er rød mot uendret CellBase (probe `c588cd4`, ikke pushet).
  - Fixtures: 13 av 18 normalize-tilfeller avgjøres av formen og er like i Swift og Python. 5 trenger registeret og telles for seg. Alle refs i registeret og i commons-tilordningene i fixturene har gyldig form.
  - Bevis: `HAVEN-Deploy/_handoff/PURPOSEREF-20261204/wp0-suite-r2.svar.md`. r1 (`wp0-suite-r1.svar.md`) stoppet på én kompileringsfeil i den nye testen.
- WP1 (CellProtocolDocuments, Codex Astra, HD-0539): gren `codex/purposeref-wp1` `9e1a44f5` fra `claude/project-thread-qs586y`. Pushet, ingen PR.
  - Køjobb `purposeref-wp1-r1`. 32 nye tester, røde først. Hele mengden har 79 tester og de samme 2 feilene som på grunnlaget (`test_purpose_composition`). Claude kjørte dem på nytt.
  - Bevis: `Deliverables/PDD_purposeref-paakrevd_2026-12-04/wp1/LEVERANSE.md` på den grenen.

## Planbytter
- 2026-12-04: Portene for WP0 kjøres som skript-jobb på `/Volumes/HavenBygg` etter mønsteret i `HAVEN-Deploy/_handoff/HD-0530/cp-suite.sh`, ikke med `land-cellprotocol.sh PORTS_ONLY=1`. Grunn: landingsskriptet bygger grunnlinja i `/tmp` og worktreen på interndisken, og det er forbudt etter Kjetils regel 03.12. Portene er de samme: komplett kjøring, exit 0, ingen nye røde tester, og testtallsdifferansen er lik antall nye testmetoder.
- 2026-12-04: Kloner under `_worktrees/` i stedet for `git worktree`. `git worktree add/list` i CellProtocol hang, fordi flere registrerte worktrees ligger på `/Volumes/Backup`.
- 2026-12-04: Ingen PR mot CellProtocol før Kjetil har sagt ja til landingsmåten. En PR som endrer `Sources/**` starter macOS- og Linux-workflows.
