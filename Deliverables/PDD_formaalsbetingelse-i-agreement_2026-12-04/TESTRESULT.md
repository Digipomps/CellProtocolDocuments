# TESTRESULT — formålsbetingelse i Agreement

Kjørt på Kjetils Mac (Backup/HavenBygg) gjennom Astra-køen, bestilt av tråden «Fikse åpning av Victoria-post i admin-flaten». Ingen GitHub Actions, ingen push fra kjøringen.
Logger på Macen: `/Volumes/HavenBygg/qmsbcd-20261204/kjoring-20261204T134001Z/` (r1) og `/Volumes/HavenBygg/qmsbcd-20261204/kjoring-r2-20261204T141643Z/` (r2).
Tallene nedenfor er slik den kjørende tråden rapporterte dem 04.12. De er ikke lest fra loggfilene i denne økten.

## #build

| Kjøring | Revisjon | Resultat |
|---|---|---|
| r1 | CellProtocol branch 04a7d2f | Bygget ikke: `CellSecurityEvent.swift:323` switch manglet `.deniedPurpose` (funksjonen kom med #53 etter at branchen ble laget). Rettet i 6cb9729. |
| r2 | CellProtocol branch 6cb9729 (main 4e4a9c8 merget inn) | Bygger |
| r3 | CellScaffold e6b4d6e mot CellProtocol 6cb9729 | Venter i køen. r2 stoppet i pakkeoppløsningen fordi testoppsettet manglet DiMyMicropayments og DiMyMint ved siden av CellProtocol. Feilen var i oppsettet, ikke i koden. |

## #regression

| Revisjon | Tester | Feil | Hoppet over |
|---|---|---|---|
| CellProtocol main 4e4a9c8 (baseline) | 2132 | 0 | 6 |
| CellProtocol branch 6cb9729 | 2144 | 0 | 6 |

Differansen er 12. Det stemmer med antall nye testmetoder: 11 i `PurposeConditionTests` og 1 i `CorrespondenceRelationshipTests`. Ingen eksisterende test ble endret.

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
| ContactEndpointCellTests/testMissingUnknownAndUnlistedPurposesAreRejected | blocked: venter på r3 |
| AssistantCorrespondence*-testene | blocked: venter på r3 |
