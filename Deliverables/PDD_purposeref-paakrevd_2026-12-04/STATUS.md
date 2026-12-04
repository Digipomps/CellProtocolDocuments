# STATUS purposeref-paakrevd
- G1: godkjent 2026-12-04 (Kjetil, beslutningskort, med forslagene i §6)
- G2: godkjent 2026-12-04 (Kjetil, beslutningskort)
- G3: ikke startet

## Arbeidspakker
- WP0 (CellProtocol, Claude på Macen, HD-0538): gren `claude/purposeref-wp0`, under arbeid.
- WP1 (CellProtocolDocuments, Codex Astra, HD-0539): gren `codex/purposeref-wp1` fra `claude/project-thread-qs586y`, lagt i Losen-køen.

## Planbytter
- 2026-12-04: Portene for WP0 kjøres som skript-jobb på `/Volumes/HavenBygg` etter mønsteret i `HAVEN-Deploy/_handoff/HD-0530/cp-suite.sh`, ikke med `land-cellprotocol.sh PORTS_ONLY=1`. Grunn: landingsskriptet bygger grunnlinja i `/tmp` og worktreen på interndisken, og det er forbudt etter Kjetils regel 03.12. Portene er de samme: komplett kjøring, exit 0, ingen nye røde tester, og testtallsdifferansen er lik antall nye testmetoder.
- 2026-12-04: Ingen PR mot CellProtocol før Kjetil har sagt ja til landingsmåten. En PR som endrer `Sources/**` starter macOS- og Linux-workflows.
