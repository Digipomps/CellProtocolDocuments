# ACCEPT — formålsbetingelse i Agreement

Last verified against code: 2026-12-05 (CellProtocol 6cb9729, cellscaffold 276054a, denne branchen).
Dette er trådens leveransekontroll, ikke Kjetils G3. Samlet status: **pass med ett åpent punkt** (hele CellScaffold-suiten, r6) og **ikke landet**.

## Forventning mot faktisk (FORMAALSSPEC §3)

| Forventning | Faktisk | Vurdering |
|---|---|---|
| `PurposeCondition` med vilkårstype `purpose`, sjekk ved hver bruk, admisjon som tillater kortere liste | Levert i CellProtocol branch `claude/project-thread-qmsbcd` (6cb9729). 11 tester i `PurposeConditionTests` grønne, også gjennom ekte kontrakt og `set`. Avslag har egen vei `.deniedPurpose` og egne grunnkoder. Formålet gir aldri tilgang (subset-testen). | pass |
| Leveres som PR i Digipomps/CellProtocol | Ingen PR: en PR starter Actions (Kjetil 25.11: ingen Actions-minutter). Lander i stedet med `land-cellprotocol.sh` på Macen etter Kjetils ja. | planbytte |
| De tre cellene uten egen formålsliste | Correspondence: lista ligger nå i avtalemalen (`sendMessage`), join godtar bare innsnevring. ContactEndpoint og AssistantCorrespondence beholder lista (G2-valget) men bruker `PurposeCondition.evaluate`; ingen egen sjekk igjen. | pass |
| Wire-fixture for Kotlin | `Book/agreement_purpose_condition_fixture_v1.json`. Swift-testen dekker de samme tilfellene, men leser ikke fila. | pass, merknad |
| Book 04 §3 oppdatert | §3.1 skrevet. Den sier at koden ikke er på main ennå og må rettes når CellProtocol er landet. | pass etter landing |
| Hele `swift test` i CellProtocol og CellScaffold, før og etter | CellProtocol 2132 → 2144, 0 feil. CellScaffold 84 → 85, 0 feil, men med testfilter. Hele suiten (r6) er bestilt. | åpent (r6) |

## Endret oppførsel som Kjetil bør vite om

1. **ContactEndpoint nekter forespørsel uten formål.** Før slapp den inn en forespørsel uten `purpose`. Nå gir den `purpose_missing`. Klienter som ikke sender formål vil få avslag.
2. **Malens formålsliste gjelder også gamle kontrakter.** Correspondence-kontrakter fra før endringen får formålssjekken ved neste bruk, fordi malens `purpose`-vilkår brukes ved hver bruk.
3. **En dekket `get` kan bli nektet.** Dekker en betingelse en keypath, må også lesing oppgi formål. I Correspondence dekker den bare `sendMessage`.
4. **Gammel runtime feiler lukket.** En runtime som ikke kjenner `purpose` kan ikke dekode avtalen og avviser den helt (testet).
5. **Eierveien snevres ikke inn.** Eieren trenger ikke oppgi formål.

## Igjen etter denne leveransen

- Correspondence beholder oppslaget av oppbevaring per formål (det er lagring, ikke tilgang). Det gir fortsatt `.purposeNotAllowed` på eierveien.
- `PurposeRefSyntax` byttes mot `PurposeRefNotation.isValid` når skrivemåte-tråden er på main.
- Kotlin-porten må lese fixture-fila (meldes i fredagsrapporten til Vegar).
- cellscaffold sin `Package.swift` peker på CellProtocol dc1de6f og må løftes til den landede commiten.

## docs

FORMAALSSPEC, PLAN, TESTRESULT og STATUS beskriver det som faktisk er bygget og testet. Book 04 §3.1 må oppdateres etter landing.

## stubs

Ingen stubber og ingen no-op-celler.
