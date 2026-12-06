# TESTRESULT — formålsbetingelse i Agreement

Kjørt på Kjetils Mac (Backup/HavenBygg). r1–r2 gikk gjennom Astra-køen 04.12, bestilt av tråden «Fikse åpning av Victoria-post i admin-flaten». r4–r5 gikk 05.12 gjennom en Remote Control-økt fra denne tråden (Kjetils ja 05.12 kl. 17:00), jobb HD-0552. Ingen GitHub Actions, ingen push fra kjøringene.
Logger på Macen: r1/r2 under `/Volumes/HavenBygg/qmsbcd-20261204/` (finnes ikke lenger); r4 `/Volumes/HavenBygg/qmsbcd-20261205/kjoring-20261205T160206Z/` (`cs-main-test.log`, `cs-gren-test.log`); r5 `/Volumes/HavenBygg/qmsbcd-20261205/kjoring-r5-20261205T165910Z/cs-flett-test.log`. Svarfiler i `HAVEN-Deploy/_handoff/QMSBCD-20261204/`.
Tallene er slik de kjørende øktene rapporterte dem. De er ikke lest fra loggfilene i skyøkten.

## #build

| Kjøring | Revisjon | Resultat |
|---|---|---|
| r1 | CellProtocol branch 04a7d2f | Bygget ikke: `CellSecurityEvent.swift:323` switch manglet `.deniedPurpose` (funksjonen kom med #53 etter at branchen ble laget). Rettet i 6cb9729. |
| r2 | CellProtocol branch 6cb9729 (main 4e4a9c8 merget inn) | Bygger |
| r3 | CellScaffold e6b4d6e mot CellProtocol 6cb9729 | Kjørte aldri (Mac-økten som hadde den gikk offline 04.12 kl. 16:34). Et tidligere forsøk stoppet i pakkeoppløsningen fordi oppsettet manglet DiMyMicropayments og DiMyMint; feil i oppsettet, ikke i koden. |
| r4 | CellScaffold e6b4d6e | Bygget ikke: `ConferencePublicConfigurationPolicy.swift:51` og `:122` manglet `.DateInput`/`.TimeInput` fordi branchen lå bak main (Skeleton-spec). Ikke fra formålsbetingelsen. Rettet ved å flette main 4b80308 inn (276054a). |
| r5 | CellScaffold 276054a mot CellProtocol 98cb39c + 6cb9729 flettet lokalt (DiMyMicropayments 3eaee11, DiMyMint dd176ff) | Bygger |

## #regression

| Revisjon | Tester | Feil | Hoppet over |
|---|---|---|---|
| CellProtocol main 4e4a9c8 (baseline) | 2132 | 0 | 6 |
| CellProtocol branch 6cb9729 | 2144 | 0 | 6 |

| CellScaffold main 4b80308 mot CellProtocol 98cb39c (baseline, filter*) | 84 | 0 | 0 |
| CellScaffold branch 276054a mot flettet CellProtocol (r5, filter*) | 85 | 0 | 0 |
| CellScaffold main 4b80308 mot CellProtocol 98cb39c, hele suiten (r6) | 4000 | 42 | 26 |
| CellScaffold branch 276054a mot flettet CellProtocol, hele suiten (r6) | 4001 | 42 | 26 |
| CellProtocol qs586y 5bcae7d (baseline r7) | 2167 | 0 | 6 |
| CellProtocol c35bc5b (formålsbetingelse oppå PurposeRefNotation, r7) | 2179 | 0 | 6 |
| CellScaffold main d90e392 mot CellProtocol 3de4279 (baseline r7) | 4001 | 40 | 26 |
| CellScaffold 90184ff mot CellProtocol c35bc5b (r7) | 4002 | 42 | 26 |

\* Filter: `ContactEndpointCellTests|AssistantCorrespondence|CorrespondenceRelationshipHost|AdminCorrespondenceParticipant`. FORMAALSSPEC §3 krever hele `swift test` i CellScaffold; r6 kjørte den 05.12 (ferdig 21:24 Oslo). De 42 feilene er de samme på main og branchen; ingen feil finnes bare på branchen. Fordeling: 11 Conference-/Arendalsuka-ruter, 8 BookReferenceRoutes, 4 MarkdownRendererCell, 4 AIAssistantThreadCell, 3 ContractChallenge-/Micropayments-MVP-ruter, 2 ButterpopStudioProduct, 2 SkeletonElementParityMatrix, 2 SkeletonRuntimeSource, 6 Conference-celler, 1 MusicPublishingCells, 1 PortholeConfigurationLoading. Navneliste: `/Volumes/HavenBygg/qmsbcd-20261205/kjoring-r6-20261205T194700Z/rode-main.txt`. De må rettes før G3 (regelen om at hele suiten skal være grønn). r7 (06.12, ferdig 20:04 Oslo): de to feilene som bare finnes på branchen er `SkeletonElementParityMatrixTests` (`testMatrixRevisionMatchesPackagePin`, `testNamedCorpusMatchesPinnedSkeletonElementEnumAndRoundTrips`), som sammenligner CellProtocol-SHA-en med `cellProtocolRevision` i matrisen. Det er en opphavssjekk; Skeleton-kilden er lik i 3de4279 og c35bc5b. Rettet ved å løfte pin og matrise til c35bc5b i cellscaffold 8835093. De 40 røde på main rettes i tråden «Gjøre purposeRef påkrevd overalt». Liste med feilmeldinger: `/Volumes/HavenBygg/qmsbcd-20261206/kjoring-r7-20261206T171121Z/rode-med-melding.txt`.

CellProtocol: differansen er 12. Det stemmer med antall nye testmetoder: 11 i `PurposeConditionTests` og 1 i `CorrespondenceRelationshipTests`. Ingen eksisterende test ble endret.

## #contract, #auth, #admission

Alle i `PurposeConditionTests` passerte i r2:

| Test-id (FORMAALSSPEC §5) | Testmetode |
|---|---|
| test.pc.roundtrip | testPurposeConditionRoundTripsThroughTheAgreementWire |
| test.pc.old-runtime-fails-closed | testARuntimeThatDoesNotKnowTheConditionRejectsTheWholeAgreement |
| test.pc.fixture | testConditionValidityMatchesTheWireFixtureCases (samme tilfeller som `Book/agreement_purpose_condition_fixture_v1.json`; testen leser ikke fila) |
| test.pc.notation | testAnInvalidConditionIsUnmetAtAdmissionAndRefusesEveryUse |
| test.pc.missing / unknown / outside / parent-only / exact-allowed | testEveryUseMustDeclareAnExactAllowedPurpose, testCoverageIsByKeypathAndAllCoveringConditionsMustAccept |
| test.pc.subset-property, test.pc.no-grant-no-access | testWithTheConditionAccessIsAlwaysASubsetOfAccessWithoutIt |
| (grunnkode og path) | testADeniedPurposeHasItsOwnPathAndReasonCode |
| (eierveien uendret) | testTheOwnerPathIsNotNarrowed |
| test.pc.admission-subset / widen / empty | testAdmissionAcceptsANarrowerListAndRejectsAWiderOrEmptyOne |
| test.pc.checked-on-every-use (ekte kontrakt og set) | testAnAdmittedMemberMustDeclareAnAllowedPurposeOnEveryUse |

Merknad om parent-only: Med den felles skrivemåten er en ref et navn og ikke en sti. Derfor gir både forelder og barn `purpose_not_allowed`. Det finnes ingen egen grunnkode for treff bare på forelder.

## #local-checks

| Test | Resultat |
|---|---|
| CorrespondenceRelationshipTests/testCorrespondencePurposeIsDecidedByTheAgreementCondition | grønn (r2) |
| Eksisterende Correspondence-tester | grønne (inngår i 2144/0) |
| ContactEndpointCellTests/testMissingUnknownAndUnlistedPurposesAreRejected | grønn (r5, 0,021 s) |
| AssistantCorrespondence*-testene | grønne (r5, inngår i 85/0) |
| Eksisterende ContactEndpoint-tester (nå med `purpose` i forespørselen) | grønne (r5) |
