# Kontrakter

Editoren innfører ingen ny kontrakt. Den bruker disse, som eies av CellScaffold:

- `haven.document.v1` (get `document.current`) og `haven.document.change.v1` (set `document.change`): `CellScaffold/Sources/App/Cells/RichDocument/RichDocumentModel.swift` og `RichDocumentCell.swift`, lest på `abe093df`.
- Klientsiden: `CellProtocol/Sources/CellBase/RichText/RichDocumentClient.swift`, lest på `a84475407`.

Iterasjon 2 bruker `kind: presence` uten `range` som «flaten er forlatt». Feltet er valgfritt i dag. Betydningen må avtales med HD-0821 før WP17.

Fixtures for delta ligger i `CellProtocol/Tests/CellBaseTests/Fixtures/`.
