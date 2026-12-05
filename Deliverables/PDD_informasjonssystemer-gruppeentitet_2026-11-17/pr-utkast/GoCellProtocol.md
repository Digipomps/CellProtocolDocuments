# PR-utkast: GoCellProtocol `claude/group-entity-parity-a` mot `main`

Ikke åpnet. Utkast skrevet 4.12.2026. GoCellProtocol har ingen PR-mal (`.github/` har `upstream` og `workflows`).

**Tittel:** Gruppeentitet: samme kontrakt, hasher og verdikter som CellProtocol (iterasjon 5 og 6)

## Hva

Go-siden av gruppeentiteten fra CellProtocol `claude/cellbase-group-entity`. Vertskapet ligger i Swift; her er kontrakten: policy og hasher, rollekatalog med id-er uten mening og merkelapper per språk, `GroupRoleCondition`-verdikter, tilgangsmatrisen (`TestAccessMatrixMatchesSharedTable`), sammendragstekster og meldinger (`interop/organization.go` med flere).

Fixturene i `interop/testdata/v1/` er kopiert byte-likt fra CellProtocol `7090ad4`.

## Tester (GO `a4025fb`)

| Kjøring | Resultat | Kilde |
|---|---|---|
| `go test -count=1 ./...` og `go vet ./...` | 121 PASS, 1 SKIP, 0 FAIL (toppnivå); vet rent | `/home/user/orgrig/revfix-go-test.log` |
| `diff -r` fixturer mot CellProtocol og PyCellProtocol | ingen forskjell, 225 filer | `/home/user/orgrig/revfix-diff.log` (tom) |

Ikke kjørt: CI (ingen PR ennå).

## Før fletting

1. Flettes samlet med CellProtocol `claude/cellbase-group-entity` og PyCellProtocol `claude/group-entity-parity-a`, og etter porten I6-8 (se `I6-8-sjekkliste.md` i PDD-mappen).
2. **DCO:** ingen av de 13 commitene på grenen har `Signed-off-by`.
3. Grenen er ikke bak `origin/main` (`c57f14d` er merge-basen).
4. G3 er ikke godkjent (PDD `ACCEPT.md`).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_014bpJepyLeQXgDj5LZCdBvN
