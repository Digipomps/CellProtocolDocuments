# PR-utkast: PyCellProtocol `claude/group-entity-parity-a` mot `main`

Ikke åpnet. Utkast skrevet 4.12.2026. PyCellProtocol har ingen PR-mal (`.github/` har bare `workflows`).

**Tittel:** Gruppeentitet: samme kontrakt, hasher og verdikter som CellProtocol (iterasjon 5 og 6)

## Hva

Python-siden av gruppeentiteten fra CellProtocol `claude/cellbase-group-entity`. Vertskapet (cellene, hvelvet, nettverk) ligger i Swift; her er kontrakten: policy, policy-hash, segl-hash og definisjons-hash, rollekatalog med id-er uten mening og merkelapper per språk, `GroupRoleCondition`-verdikter, tilgangsmatrisen, sammendragstekster og meldinger (`src/cellprotocol/interop/group.py` med flere).

Fixturene i `tests/fixtures/interop/v1/` er kopiert byte-likt fra CellProtocol `7090ad4`. Ingen test omdøper id-er for å få like bytes.

## Tester (PY `47d167f`)

| Kjøring | Resultat | Kilde |
|---|---|---|
| `pytest` i en ren venv med CI-avhengighetene (`pip install -e ".[scaffold,dev]"`) | 574 bestått, 0 feil | `/home/user/orgrig/revfix-py-test.log:9` |
| `diff -r` fixturer mot CellProtocol og GoCellProtocol | ingen forskjell, 225 filer | `/home/user/orgrig/revfix-diff.log` (tom) |

Ikke kjørt: CI (ingen PR ennå).

## Før fletting

1. Flettes samlet med CellProtocol `claude/cellbase-group-entity` og GoCellProtocol `claude/group-entity-parity-a`, og etter porten I6-8 (ingen ekte genesis på noen node; se `I6-8-sjekkliste.md` i PDD-mappen). Hasher og id-er endres for alle maler.
2. **DCO:** ingen av de 14 commitene på grenen har `Signed-off-by`.
3. Grenen er 1 commit bak `origin/main` (`f4b830d`).
4. G3 er ikke godkjent (PDD `ACCEPT.md`).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_014bpJepyLeQXgDj5LZCdBvN
