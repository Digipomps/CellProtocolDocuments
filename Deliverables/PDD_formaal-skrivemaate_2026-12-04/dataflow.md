# Dataflyt — én skrivemåte for formål

Ingen celle og ingen kjøretidsflyt er laget i denne PDD-en. Flyten under er hvem som leser regelen og registeret.

```mermaid
flowchart LR
  R[haven_purpose_notation_v1.json] --> PY[purpose_notation.py]
  R -. kopi med paritetstest .-> SW[PurposeRefNotation i CellBase]
  F[haven_purpose_notation_v1.fixtures.json] --> PY
  F -. kopi .-> SW
  KB[haven_purpose_knowledge_base_v0.json] --> PY
  PY --> DEV[purpose_dev.py validate / new / lookup]
  PY --> MIG[migrate_notation_v1.py]
  MIG --> KB
  R --> CM[check_commons_mapping.mjs]
  KB --> CM
  KB --> REV[kandidater.purpose-review.json]
  SW --> PC[PurposeCondition i Agreement, egen tråd]
  SW --> PR[purposeRefs-lesere, egen tråd]
```

| Fra | Til | Hva går over | Kontrakt |
|---|---|---|---|
| regelfila | `purpose_notation.py` | mønster, scope, status, reserverte ledd | `haven.purpose-notation.v1` |
| regelfila | `PurposeRefNotation` (Swift) | det samme, som kopi i kode | paritetstest i `PurposeRefNotationTests` |
| fixtures | Python og Swift | inndata og forventet ref eller feilkode | `haven_purpose_notation_v1.fixtures.json` |
| Book 23 | `purpose_notation.py` | noder med `formerRefs`, `replacedBy`, `status` | nodeskjemaet |
| `migrate_notation_v1.py` | Book 23 | migrerte noder og kandidater | nodeskjemaet, `check-registry` 0 feil |
| regelfila og Book 23 | `check_commons_mapping.mjs` | `ref.pattern`, `ref.maxLength`, noder | commons `mappings.purposeRef` |
| Book 23 | `kandidater.purpose-review.json` | kandidater med forfedre | `haven.purpose-review.v0` |
| `PurposeRefNotation` | PurposeCondition, purposeRefs-lesere | normalisert ref eller feilkode | eies av de trådene |
