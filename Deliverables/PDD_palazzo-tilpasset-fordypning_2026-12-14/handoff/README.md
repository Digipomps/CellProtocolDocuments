# Overlevering

- **AP5 til Codex (CellScaffold):** prompt skrives til `HAVEN-Deploy/prompts/` og jobben legges i `_losen-queue/inbox-<bane>/` etter G2, med `contract/innstillinger_contract_v1.json` §library og `contract/kilder-sicilia.json` som grunnlag. Idempotent, tørrkjøring først, egen gren fra CS main, PR mot main (regel F). Tester på `ValueType` sammenlignes som JSON med sorterte nøkler.
- **AP1–AP3, AP6 (PalazzoScaffold):** Claude, gren `pilot/**` (starter ingen Actions), etter regel C.
- **Staging (AP7):** forespørsel til Deploy i `_losen-queue/KOORDINERING.md` med kandidat-SHA-er og akseptstegene.
