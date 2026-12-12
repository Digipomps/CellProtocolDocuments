# Handoff — innlegg etter arrangement, skive 1

- Kode: bare CellScaffold. Gren `claude/etterinnlegg-<dato>` oppå SHA-en Deploy peker på (se PLAN.md «Forutsetning»).
- Lokalt før køen (regel A): `swift build --build-tests` og `swift test --filter EventRecap` på `/Volumes/HavenBygg/etterinnlegg`, med levetid, bare når `_losen-queue/running/` er tom, START/FRIGITT i `_losen-queue/KOORDINERING.md`.
- Kø: skript-jobb i `_losen-queue/inbox-<bane>/` med `.prompt.md` ved siden av `.job`; skript under `HAVEN-Deploy/_handoff/ETTERINNLEGG-20261212/`, idempotent, tørrkjøring som standard.
- Samtaler-oppgraderingen (AP6) trenger ny digest og fikstur, slik HD-0603 gjorde (`SamtalerBuiltInConfigurationUpgrade.swift`).
- Tester på celledata sammenligner `ValueType` som JSON med sorterte nøkler, aldri `XCTAssertEqual` på verdiene.
- Ingen push som starter GitHub-runnere; gate og image på `haven-bygg`.
