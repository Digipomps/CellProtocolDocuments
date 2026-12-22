# PR-utkast: CellProtocol `claude/cellbase-group-entity` mot `main`

Ikke åpnet. Utkast skrevet 4.12.2026. CellProtocol har ingen PR-mal (`.github/` har bare `CODEOWNERS`, `MAINTAINERS` og `workflows`).

**Tittel:** Gruppeentitet i CellBase: gruppecelle, hvelv, katalog, medlemskapscelle og rolle som node (iterasjon 5 og 6)

## Hva

Gruppeentiteten (en gruppe som eier celler, styres av eierne etter en signert policy og utsteder roller som VC) ligger i CellBase, uten gruppespesifikk Swift og uten Vapor, WebAuthn eller Fluent. PDD: `Deliverables/PDD_informasjonssystemer-gruppeentitet_2026-11-17` i CellProtocolDocuments (PR #46).

- `Sources/CellBase/Organization/GroupEntity/`: `GroupEntityCell` (forslag, godkjenning, journal, flatetilstand), `OrganizationVaultCell` (hvelvet som signerer), `GroupDirectoryCell` (katalog, opprettelse, erklæring, `trust.list`, stopp og gjenopptak), `GroupMembershipCell` (moderatorer tar opp medlemmer, egen Agreement-mal), `GroupRoleCondition`, statusspeil og `GroupDefinition` (lukket filformat, ukjente nøkler avvises).
- Iterasjon 6, rolle som node: rolle-, regel- og mal-id-er er id-er på 12 tegn `[a-z0-9-]` uten mening. Merkelapper per språk ligger i rollekatalogen og utenfor policy-hashen. `ownerRoleID` og `memberRoleID` står i policyen. Kvorum per tilgang. Språknøytralt signert sammendrag med fingeravtrykk.
- Interop-fixturer i `fixtures/interop/v1/` er kilden for PyCellProtocol og GoCellProtocol (byte-like, se under).

Hva endres uttrykkelig ikke: ingen ekte genesis lages, ingen node konfigureres, og ingen eksisterende Agreement-vilkår endres.

## Tester (Linux, CP `7090ad4`)

| Kjøring | Resultat | Kilde |
|---|---|---|
| Swift 6.1, hele porten (filter `.`) | 1002 tester, 2 hoppet over, 0 feil (andre løp; det første krasjet med signal 11 i den kjente ustabile `FeedAuthorizationRegistryTests.testBurstKeepsOrderAndPropagatesNormalCompletion`, `/home/user/cpwt/ge-gate/test61-whole-fix.log:681`) | `/home/user/cpwt/ge-gate/test61-whole-fix-rerun.log:2585` |
| Swift 6.4, hele porten | 1002 / 2 / 0 (andre løp; det første krasjet i samme test, `/home/user/cpwt/ge-gate/test64-whole-fix.log:680`) | `/home/user/cpwt/ge-gate/test64-whole-fix-rerun.log:2584` |
| Swift 6.1 og 6.4, gruppefilteret `ge-filter-full.txt` | 624 / 2 / 0 | `/home/user/cpwt/ge-gate/test61-full-fix.log:1477`, `/home/user/cpwt/ge-gate/test64-full-fix.log:1476` |
| `diff -r` fixturer CP mot PY og GO | ingen forskjell, 225 filer | `/home/user/orgrig/revfix-diff.log` (tom) |

Ikke kjørt: macOS (full suite og TSan), CI (ingen check-runs uten PR), Binding og CellApple mot denne revisjonen. Det gjøres i Mac-vinduet (I6-9).

## Før fletting

1. **Porten I6-8:** det må være dokumentert at ingen ekte genesis finnes på noen node. Iterasjon 6 endrer policy-hash, segl-hash og id-er for alle maler. Sjekklista står i PDD-mappen, `I6-8-sjekkliste.md`.
2. **Samlet landing:** CellProtocol, PyCellProtocol (`claude/group-entity-parity-a`) og GoCellProtocol (`claude/group-entity-parity-a`) flettes samlet. CellScaffold `claude/gruppeentitet-vertskobling` pinner denne grenen på revisjon `4b8d851`, ikke på hodet `7090ad4`. Pinnen må flyttes til den CellProtocol-commiten som flettes (og senere til `main` eller en tag), og riggen må kjøres på nytt før CellScaffold flettes.
3. **DCO:** ingen av de 190 commitene på grenen har `Signed-off-by` (`git log <merge-base>..HEAD | grep -c Signed-off-by` gir 0). `CONTRIBUTING.md` sier at PR-er uten DCO kanskje ikke flettes.
4. Grenen er 2 commits bak `origin/main` (`256ea62`).
5. G3 er ikke godkjent (PDD `ACCEPT.md`).

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_014bpJepyLeQXgDj5LZCdBvN
