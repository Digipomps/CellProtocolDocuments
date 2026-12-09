# WP5 purposeref-paakrevd: HavenAgentD-suiter 2026-12-09T12:24:13Z
Kjøremappe: /Volumes/HavenBygg/purposeref-20261204/wp5-20261209T122413Z
CELLPROTOCOL_DOCUMENTS_ROOT=/Volumes/HavenBygg/purposeref-20261204/cpd-book-wp5 (CellProtocolDocuments fb0244d5)

## rod 9f29146 filter=PurposeRef
BUILD_EXIT=0 sekunder=1378
EXIT=1 sekunder=160 bundles=0/6 tester=0 feil=0 hoppet=0 krasj=0 komplett=0
    rød: HavenAgentDMCPTests.PurposeRefRequiredTests.testT10LosenNewMissingRejectedButOldAndDoneRemainVisible
    rød: HavenAgentDMCPTests.PurposeRefRequiredTests.testT10PDDRootsAreInheritedAndMissingRootIsNotRegistered
    rød: HavenAgentDMCPTests.PurposeRefRequiredTests.testT10RealLosenDescriptorInheritsRootWithoutReadingPrompt
    rød: HavenAgentDMCPTests.PurposeRefRequiredTests.testT11PromptQueueRequiresRefAndPreservesWireRef
    rød: HavenAgentDMCPTests.PurposeRefRequiredTests.testT12ScheduledDefinitionWithoutValidRefDoesNotLoad
    rød: HavenAgentDMCPTests.PurposeRefRequiredTests.testT9ClaudeBridgeRejectsMissingRefBeforeLaunch
    rød: HavenAgentDMCPTests.PurposeRefRequiredTests.testT9MCPRejectsMissingMalformedUnknownAndSentinel
    rød: HavenAgentDMCPTests.PurposeRefRequiredTests.testT9RegistryMissingFailsClosedAndPDDRootIsAccepted
    rød: HavenAgentDMCPTests.PurposeRefSchemaTests.testT9JobSchemaRequiresRefAndValidatesExample

Logger: /Volumes/HavenBygg/purposeref-20261204/wp5-20261209T122413Z
Slutt 2026-12-09T12:49:57Z

## Tillegg (Claude, 2026-12-09T13:10:22Z): utdrag av rå logg /Volumes/HavenBygg/purposeref-20261204/wp5-20261209T122413Z/rod.log
   5 	 Executed 0 tests, with 0 failures (0 unexpected) in 0.000 (0.000) seconds
   3 	 Executed 0 tests, with 0 failures (0 unexpected) in 0.000 (0.001) seconds
   2 	 Executed 0 tests, with 0 failures (0 unexpected) in 0.000 (0.002) seconds
   1 	 Executed 1 test, with 2 failures (0 unexpected) in 0.049 (0.049) seconds
   1 	 Executed 10 tests, with 51 failures (0 unexpected) in 103.545 (103.546) seconds
   1 	 Executed 10 tests, with 51 failures (0 unexpected) in 103.545 (103.547) seconds
   1 	 Executed 9 tests, with 49 failures (0 unexpected) in 103.495 (103.496) seconds
Test Case '-[HavenAgentDMCPTests.PurposeRefRequiredTests testT9LegacyJobFixtureStillDecodes]' passed (0.001 seconds).
Probe 9f29146 = 4a998f0 + c24c130/8633a2a (fjerner HavenAgentCellRuntimeTests, som kolliderer med CellBase i CP-pin 7ab7000) + 9f29146 (setAttributes ofItemAtPath:, som på main). Gren claude/wp6-hagd-rodprobe, lokal.
