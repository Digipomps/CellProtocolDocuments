# TESTRESULT — native dokumenteditor, iterasjon 2 (uten polling)

CellProtocol `f0ac0665dbd4e460dbb6be4bef9adbd72756a21f`, gren `claude/dokumenteditor-uten-polling`, fra main `a844754`. Kjørt 2026-12-29 20:49–20:58Z på Mac, Xcode-verktøykjeden, gjennom byggekøen (`dokeditor-proev-r5`). Gjelder ikke iterasjon 1: der finnes ingen TESTRESULT.

## build

`swift build --build-tests`: grønt.

## regression

2539 tester listet, 2539 kjørt, 6 hoppet over av testene selv (egne arbeidsprosesser og dumpeverktøy), **1 rød**.

| Rød | Årsak |
|---|---|
| `BridgeChannelTransportTests.testAll29CommandsAndSeparateResponsesFailBeforeLookupOrCellInBothDirections` | Venter 29 brokommandoer, `enum Command` har 31 etter CellProtocol #164. Lest i main `a844754`: samme test og samme enum. Denne grenen rører ingen av filene. Main er ikke kjørt separat |

Nye tester: 18 (16 i `RichDocumentWithoutPollingTests`, 2 i `RichDocumentFlowOverBridgeTests`). Dokumentprøvene alene: 45 kjørt, 0 uventede feil.

## uten-polling

| Test | Resultat |
|---|---|
| test.native.stille-null | Grønn: 1 lesing ved åpning, så 0 lesinger, 0 sendinger og 0 tidtakere på 3600 s styrt klokke |
| test.native.annen-klient | Grønn: en annen klients tekst vises etter Flow-hendelsen, uten at klokken går |
| test.native.lukk-aapne | Grønn |
| test.native.backoff | Grønn: 1, 2, 4 … høyst 60 s, bare når cellen ikke nås, stopper ved svar |
| test.native.presence-hendelser | Grønn |
| test.native.markering-etter-90 | **Ikke prøvd.** Serverdelen ligger i HD-0821 og er ikke i drift |

Søk i diffen etter polling: ett treff i `Sources/`, engangsventingen `RichDocumentClock.system`. Ett treff i testene, en pause på 20 ms som lar påbegynt arbeid bli ferdig. Ingen gjentar seg med fast takt.

## flow-etter-brudd

| Del | Resultat |
|---|---|
| Kanalen lever | Grønn: `document.change` når `PortholeViewModel.flowElements` |
| Kanalen er byttet | **Feil i broen.** Cellen som abonnerte før byttet, får ikke Flow innen 5 s og får ikke beskjed. En ny abonnent på den nye kanalen får Flow straks |
| Mot staging | Ikke prøvd |

Målt i prosess med testtransport, ikke etter ekte 300 s. Prøven er merket med streng `XCTExpectFailure`: den blir rød når broen er rettet, og merkingen må da fjernes. Funnet er meldt til eieren av `cellbridge-aldri-nede` (B2).

Et tidligere resultat fra samme dag er forkastet: prøven la da den nye kanalen utenpå den lukkede transporten. Kontrollen med ny abonnent ble lagt til og avslørte det.

## Vilkår for fletting, status

- Ikke oppfylt: B2 for app mot server i main.
- Ikke oppfylt: full suite grønn. Krever at testen fra #164 rettes i main.
- Ikke prøvd: ekte HAVEN.app, iOS-bygg, staging.
