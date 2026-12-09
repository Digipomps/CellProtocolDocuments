# STATUS purposeref-paakrevd
- G1: godkjent 2026-12-04 (Kjetil, beslutningskort, med forslagene i §6)
- G2: godkjent 2026-12-04 (Kjetil, beslutningskort)
- G3: godkjent 2026-12-09 13:20Z (Kjetil, beslutningskort: «G3 godkjent, T7b i runde 3»). Bevis: `TESTRESULT.md` og `ACCEPT.md`, rådata i `wp6/evidence/`.
- Runde 3: T7b, de 1756 refs med ugyldig form utenfor konfigurasjonsfeltene i CellScaffold (mest `Tools/ButlerParity/`). Ikke startet.

## Arbeidspakker
- WP0 (CellProtocol, Claude på Macen, HD-0538): gren `claude/purposeref-wp0`, kandidat `7ab7000` på `origin/main` `4e4a9c8`. Pushet, ingen PR.
  - Portjobb `purposeref-wp0-suite-r2` på HavenBygg, 2026-12-04 21:46–21:58Z. Grunnlinja hadde 2161 tester, 0 feil, 3/3 bundles og var komplett. Kandidaten hadde 2171 tester, 0 feil, 3/3 bundles og var komplett. Differansen på 10 er lik antall nye testmetoder.
  - Rød først: `testModifiersRejectPurposeRefWithWrongForm` er rød mot uendret CellBase (probe `c588cd4`, ikke pushet).
  - Fixtures: 13 av 18 normalize-tilfeller avgjøres av formen og er like i Swift og Python. 5 trenger registeret og telles for seg. Alle refs i registeret og i commons-tilordningene i fixturene har gyldig form.
  - Bevis: `HAVEN-Deploy/_handoff/PURPOSEREF-20261204/wp0-suite-r2.svar.md`. r1 (`wp0-suite-r1.svar.md`) stoppet på én kompileringsfeil i den nye testen.
  - Docs-commit `dcea3427` med `[skip ci]`: avsnittet «Formen på `purposeRefs`» i `Docs/Admission_and_Catalog_Contracts.md`.
- WP1 (CellProtocolDocuments, Codex Astra, HD-0539): gren `codex/purposeref-wp1` fra `claude/project-thread-qs586y`. Pushet.
  - Køjobb `purposeref-wp1-r1` (`9e1a44f5`). 32 nye tester, røde først.
  - `ae88e699`: hele `purpose_dev`-suiten er grønn, 79/79. To røde tester som også var røde på grunnlaget, er rettet ved rotårsak:
    - fem lærdommer pekte på en ref som ikke var registrert
    - et fast tall (18) var foreldet
    - `validate` krevde FORMAALSSPEC også for mapper som ikke er PDD-er (en skjult WP1-regresjon)
  - Bevis: `Deliverables/PDD_purposeref-paakrevd_2026-12-04/wp1/LEVERANSE.md` på den grenen.
- WP2 (HAVEN-Deploy, Codex Astra, HD-0541): lokal gren `codex/purposeref-wp2` (`aa99f06`, `c255814`), ingen remote.
  - unittest: 10/10 før, 32/32 etter. En kopi av den levende køen validerer med 0 problemer (542 poster).
  - Tørrkjøring av tilbakefyllingen: 31 poster nevner en PDD, men bare 1 har en sikker kandidat (HD-0125). 65 PDD-er mangler en lesbar §1-rot. Ingenting er skrevet.
- WP3 (CellScaffold, Claude, HD-0542): gren `claude/purposeref-wp3`, ikke pushet.
  - Pin `aa20af2f9`, røde tester `38f0d3ba8`, implementasjon `79f1eac92`.
  - Suitejobbene `purposeref-wp3-grunnlinje-r1` og `purposeref-wp3-suite-r1` er i køen.
- WP5 (HavenAgentD, Codex Astra, HD-0540): gren `codex/purposeref-wp5`, pin `1a2a105`. Køjobb `purposeref-wp5-r1` kjører.

## Planbytter
- 2026-12-04: Portene for WP0 kjøres som skript-jobb på `/Volumes/HavenBygg` etter mønsteret i `HAVEN-Deploy/_handoff/HD-0530/cp-suite.sh`, ikke med `land-cellprotocol.sh PORTS_ONLY=1`. Grunn: landingsskriptet bygger grunnlinja i `/tmp` og worktreen på interndisken, og det er forbudt etter Kjetils regel 03.12. Portene er de samme: komplett kjøring, exit 0, ingen nye røde tester, og testtallsdifferansen er lik antall nye testmetoder.
- 2026-12-04: Kloner under `_worktrees/` i stedet for `git worktree`. `git worktree add/list` i CellProtocol hang, fordi flere registrerte worktrees ligger på `/Volumes/Backup`.
- 2026-12-04: Ingen PR mot CellProtocol før Kjetil har sagt ja til landingsmåten. En PR som endrer `Sources/**` starter macOS- og Linux-workflows.
- 2026-12-04 22:22Z: Kjetil valgte landingsmåten «PR med `[skip ci]`». PR-ene skal ikke merges i denne runden. Ved merge må `[skip ci]` også stå i merge- eller squash-meldingen.
