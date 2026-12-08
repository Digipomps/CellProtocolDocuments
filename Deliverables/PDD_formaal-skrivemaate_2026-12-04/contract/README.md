# Kontrakt — én skrivemåte for formål

Kontrakten ligger i Book, ikke her. Det skal bare finnes én kopi av regelen.

| Fil | Hva |
|---|---|
| `Book/haven_purpose_notation_v1.json` | Regelen: mønster, lengde, reserverte ledd, scope, status, felt, normaliseringstrinn |
| `Book/haven_purpose_notation_v1.fixtures.json` | Samsvarsfixtures (positive og negative): `syntax`, `normalize`, `validateNode` |
| `Book/haven_purpose_composition_v0.schema.json#/$defs/node` | Nodeskjemaet med `scope`, `scopeName`, `status`, `formerRefs`, `replacedBy`, `matchingHints` |

Implementasjoner som kjører de samme fixtures:
- Python: `Tools/PurposePackages/purpose_notation.py fixtures`
- Swift: `PurposeRefNotationTests` i CellProtocol (`Tests/CellBaseTests/Fixtures/PurposeNotation/` er en kopi; testen feiler når kopi og kode er uenige)
