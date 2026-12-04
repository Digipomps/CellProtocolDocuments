# PLAN — formålsbetingelse i Agreement

G1 godkjent 2026-12-04 (Kjetil, med anbefalingene i FORMAALSSPEC §6). Denne planen venter på G2.

Grunnlag: CellProtocol `256ea62`, CellScaffold `fdee678`. Bygg og tester kjøres på Macen gjennom køen (ingen GitHub Actions-minutter, ingen Swift i skyøkten). Koden skrives av Claude i denne tråden.

## Måling før plan (FORMAALSSPEC §2, rad «AssistantCorrespondence utsteder kontrakter per relasjon»)

Målt i kode 04.12, ikke på kjørende tjeneste:

| Celle | Hvor formålslista bor | Hvem ber om bruk | Kan bli PurposeCondition i en Contract nå? |
|---|---|---|---|
| CorrespondenceCell (CellProtocol) | `CorrespondenceRetentionPolicy.defaultSecondsByPurpose`, felles for cellen | Medlemmer med kontrakt fra `CorrespondenceAgreementTemplates.withAttachments` | Ja. Malen får betingelsen direkte. |
| AssistantCorrespondenceCell (CellScaffold) | `AssistantCorrespondenceGrant.allowedPurposeRefs`, per relasjon, signert inn i en egen `AssistantCorrespondenceAccessCredential` (Ed25519) som HavenAgentD holder | Enhetsagenter via `signedRequest`, ikke via Contract | Ikke uten å bytte credential-formatet HavenAgentD bruker. Det ville endre godkjenningsflyten. |
| ContactEndpointCell (CellScaffold) | `ContactEndpointPolicy.allowedPurposes`, per endepunkt | Hvem som helst som kjenner endepunktet (nonce), uten kontrakt | Nei, det finnes ingen kontrakt å henge den på. |

Konsekvens for planen: Correspondence flyttes helt over på betingelsen. De to i CellScaffold beholder lista der den bor, men slutter å ha egen sjekkregel. De kaller den samme evaluatoren som betingelsen bruker (`PurposeCondition.evaluate`), så regelen (eksakt treff, manglende formål avvises, `purpose://prompt.unknown` avvises, forelder gir ikke barn) finnes ett sted. Å flytte AssistantCorrespondence-credentialen inn i en Contract er en egen PDD.

Dette er en presisering av bladformålet `local-checks-replaced`: «egen formålsliste» blir «egen formålsregel». Lista kan ligge i en credential eller et endepunkt, men den evalueres av protokollens kode.

## Arbeidspakker

| WP | Bladformål | Hva | Test som skal bli grønn | Utfører |
|---|---|---|---|---|
| WP0 | (pakke) | Baseline: hele `swift test` i CellProtocol og CellScaffold på ren eksport av main, tall og røde tester notert | test.build, test.regression (før) | Claude, kjørt i køen på Macen |
| WP1 | condition-on-wire, shared-notation | `PurposeCondition` (`allowedPurposeRefs`, valgfri `appliesToKeypaths`), `ConditionType.purpose`, koding i `Agreement.encode`/`TypedCondition`, validering via `PurposeRefNotation` fra skrivemåte-tråden. `isMet` ved admisjon sjekker bare at betingelsen er gyldig. | test.pc.roundtrip, test.pc.fixture, test.pc.notation, test.pc.old-runtime-fails-closed | Claude |
| WP2 | template-decides | `conditionsMatchTemplate`: for `PurposeCondition` godtas en ikke-tom delmengde av malens liste; alle andre vilkår krever fortsatt byte-likhet | test.pc.admission-subset / widen / empty | Claude |
| WP3 | checked-on-every-use, narrows-never-grants | `purposeRef` i `CellAuthorizationRequest`; `authorizationDecision(requestedAccess:at:for:purposeRef:)`; kontrakt med betingelse som dekker keypath krever eksakt treff; grunnkoder `purpose_missing`, `purpose_unknown`, `purpose_not_allowed`, `purpose_parent_only`. Eierveien og kontrakter uten betingelse er uendret. Offentlig `PurposeCondition.evaluate(declared:allowed:)` for celler uten kontrakt. | test.pc.missing / unknown / outside / parent-only, test.pc.exact-allowed, test.pc.subset-property, test.pc.no-grant-no-access | Claude |
| WP4 | local-checks-replaced | Correspondence: malen får `PurposeCondition` med dagens to formål for `sendMessage`; sjekken på linje 754 fjernes som tilgangssjekk; oppbevaringstabellen beholdes | test.pc.cells-green (CorrespondenceCellTests m.fl.) | Claude |
| WP5 | local-checks-replaced | CellScaffold: løft CellProtocol-pinnen til WP1–4; AssistantCorrespondence og ContactEndpoint kaller `PurposeCondition.evaluate`; ContactEndpoint avviser manglende formål | test.pc.cells-green, test.pc.contact-no-purpose, test.pc.local-checks-gone | Claude |
| WP6 | docs-and-ports | Book 04 §3 med dato; `Book/agreement_purpose_condition_fixture_v1.json`; kort note til Kotlin-porten i neste fredagsrapport til Vegar | test.docs-updated | Claude |
| WP7 | (pakke) | Hele `swift test` begge repoer etter endring, TESTRESULT.md og ACCEPT.md bygget fra loggene | test.build, test.regression (etter) | Claude, kjørt i køen på Macen |

Rekkefølge: WP0 → WP1 → WP2 → WP3 → WP4 → (CellProtocol-PR) → WP5 → (CellScaffold-PR) → WP6 → WP7. WP1 venter på `PurposeRefNotation` fra skrivemåte-tråden. Til den lander, bruker WP1 en midlertidig sjekk med samme fixtures, og den byttes ut før PR.

## Det som teller som fremdrift (FORMAALSSPEC §3)

PR i CellProtocol (WP1–4), PR i CellScaffold (WP5), fixture og Book 04 (WP6), TESTRESULT.md med tall før og etter (WP0, WP7). Ingen PR merges før Kjetil har sett testresultatet.

## Risiko

- CellScaffold-pinnen: andre tråder kan løfte den samtidig. Sjekk main rett før WP5.
- Røde tester i baseline registreres som egne avvik og rettes (regel 03.12), ikke forklares bort.
