# Dataflyt — native dokumenteditor, iterasjon 2 (godkjent 2026-12-29)

```
RichDocumentCell --Flow document.change--> bro --> Porthole --> RichDocumentHostView --> editor
editor --get document.current--> Porthole --> bro --> RichDocumentCell
editor --set document.change---> Porthole --> bro --> RichDocumentCell
```

| Fra | Til | Når | Kontrakt |
|---|---|---|---|
| RichDocumentCell | editor | etter hver godtatt kommando | Flow topic `document.change`, tittel `document.<kind>` |
| editor | RichDocumentCell | åpning, Flow-hendelse, gjenopprettet forbindelse, oppvåkning | get `document.current` → `haven.document.v1` |
| editor | RichDocumentCell | tekst endret, eller usendt tekst når cellen nås igjen | set `document.change` → `haven.document.change.v1` |
| editor | RichDocumentCell | markøren flyttet (etter 600 ms) | `kind: presence` med `range` |
| editor | RichDocumentCell | flaten forlatt | `kind: presence` uten `range` |
| editor | enhetens disk | usendt tekst | utkast per `documentId`, sendes ikke andre steder |

Ingen kant utløses av en klokke med fast takt. Status: implementert i CellProtocol `f0ac0665d`, ikke flettet. Første kant stopper når brokanalen byttes, se TESTRESULT.md.
