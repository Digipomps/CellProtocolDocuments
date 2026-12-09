# TESTRESULT: purposeRef lest og påkrevd (WP6)

PDD: `purposeref-paakrevd` · 8. desember 2026, revidert 21Z og 9. desember 13Z (bevisradene) · G3: ikke gitt.
Skrevet av Claude (WP6) bare fra bevisfilene og GitHub. Hvert tall er kopiert fra en navngitt kilde.
Står det «Ikke i bevisfilene», finnes ikke tallet i noen av kildene under. Da er det ikke anslått.
Står det **«blocked: venter på bygg (kø/disk)»**, er beviset bestilt som en jobb i Losen-køen, men ikke kjørt ferdig. Jobb-id står ved siden av.
Står det i tillegg «ikke køet», er jobben ikke lagt inn ennå, og grunnen står i «Åpne punkter».

## Kilder

| Kort navn | Sti eller adresse |
|---|---|
| svar-filer | `HAVEN-Deploy/_handoff/PURPOSEREF-20261204/*.svar.md` |
| svar bare i køen | `_losen-queue/done/purposeref-wp1-r1.svar.md`, `purposeref-wp2-r1.svar.md`, `purposeref-wp5-r1.svar.md`, `purposeref-wp3-suite-r9.svar.md` |
| PR-utkast | `HAVEN-Deploy/_handoff/PURPOSEREF-20261204/pr/*.md` |
| WP1-bevis | `wp1/LEVERANSE.md` og `wp1/evidence/*` i denne mappen |
| WP6-bevis | `HAVEN-Deploy/_handoff/PURPOSEREF-20261204/wp6/*.svar.md` og `wp6/*.log` (kjørt 08.12 for denne fila) |
| WP6-bevis i repoet | `wp6/evidence/` i denne mappen: svar-filene for 09.12-kjøringene, skriptene og `WP6KATALOG`-linjene fra katalogloggene (de fulle loggene er 0,6 MB hver og ligger bare lokalt) |
| WP2-bevis | klonen `_worktrees/deploy-purposeref-wp2`, gren `codex/purposeref-wp2`, mappen `_handoff/PURPOSEREF-20261204/` |
| Gate rød | CellScaffold run 48017880374, jobb 147311876288, hode 71042332c, runner `haven-bygg-vert-midlertidig`: https://github.com/Digipomps/CellScaffold/actions/runs/48017880374 |
| Gate grønn | CellScaffold run 48032289035, jobb 147360764342, hode c313e8566, runner `haven-bygg-midlertidig`: https://github.com/Digipomps/CellScaffold/actions/runs/48032289035 |
| PR-status | `gh pr view` lest 2026-12-08 21Z (se ACCEPT.md) |

**Slik er gate-tallene talt.** Jobbloggen er hentet med `gh api …/actions/jobs/<id>/logs` og renset for fargekoder.
Jeg teller linjer som starter med tidsstempel og så `Test Case '…' passed|failed|skipped`, uten innrykk og uten `##[error]`.
Innrykkede linjer og `##[error]`-linjer er gjentak i feilsammendraget og telles ikke.
Noen tester kjører i to bolker. Derfor oppgir jeg også antall unike testnavn.

| Gate | passed-linjer | unike passed | failed-linjer | unike failed | skipped | Sluttlinje i loggen |
|---|---|---|---|---|---|---|
| 48017880374 (71042332c) | 3765 | 3730 | 2 | 1 | 20 | `RESULTAT: 1 av 49 bolker feilet (bolknummer: 49)` (08:57:18Z) |
| 48032289035 (c313e8566) | 3781 | 3731 | 0 | 0 | 20 | `alle 49 bolker grønne` (10:27:13Z) |

I den grønne kjøringen står 29 testnavn mer enn én gang: 26 to ganger og 3 ni ganger (`EntityPersonBridgeProcessTests`). Det gir 26 + 3·8 = 50 ekstra linjer (3781 − 3731). Eksempel: `ConfigurationCatalogCellTests.testDefaultCatalogConfigurationsNowExposeExpandedDiscoverySet` i bolk 9 og bolk 24.
PR-teksten for #546 (`pr/cs-t5-fix.md`) sier «3 781 «passed»-linjer, 3 731 unike tester». Ordlyden «3781 bestått» står i `_losen-queue/done/purposeref-wp3-suite-r9.svar.md:3`. Den er linjetallet, ikke antall unike tester.

**Om «feil» i CellScaffold-svarene.** `feil=` teller feilregistreringer, ikke tester.
`HAVEN-Deploy/_handoff/PURPOSEREF-20261204/cellscaffold-main-roede.md` sier at 89 registreringer var 29 tester.
Antall røde tester under er talt som `rød:`-linjer i svar-fila.

---

<a id="f0"></a>
## T0: én felles sjekk av en ref (F0)

| Felt | Innhold |
|---|---|
| Repo | CellProtocol (Swift), CellProtocolDocuments (Python), CellScaffold, HavenAgentD |
| Rød først | Bare for første variant (`PurposeRefFormat`, #124): rød probe c588cd4, `Executed 12 tests, with 8 failures` (`wp0-suite-r2.svar.md:8–16`). For `PurposeRefNotation` (#125) finnes ingen rød kjøring. |
| Grønn, Swift | `PurposeRefNotationTests` `testCompiledRuleMatchesRuleFile`, `testNormalizeFixtures`, `testSyntaxFixtures`, `testValidateNodeFixtures` m.fl. passed på 4ea1a1a6 (`wp0v2-suite-r2.svar.md:22–27`) og på 181f807 (`cp-validators-r2.svar.md:22–27`). |
| Grønn, CellScaffold | `PurposeRefSyntaxParityTests` (3 tester) passed, gate 48032289035, 10:27:13.618Z. |
| Grønn, HavenAgentD | `testT9FormatCodesLegacyNormalizationAndSentinel` er blant de 16 XCTest som er grønne i `wp5-suite-r9.svar.md:12`. |
| Python | Bare i PR-tekst: «`purpose_notation.py fixtures`: 0 feil», «85 tester, alle grønne» (`pr/cpd-validators.md`, CPD #77, åpen). #76 sier at Python kjører de samme fixtures (`pr/cpd-notation-fixtures.md`). Ingen loggfil. |
| Sammenligning | `normalize-avvik.md`: `PurposeRefFormat.normalize` og `PurposeRefNotation.normalize` ga samme svar på 1053 inndata. `partition` avvek i 5. Swift mot Swift, ikke Python mot Swift. |
| Commits | CP 4ea1a1a6 / b9777113 (#125, merget ff67a6f5), CP 181f807 (#128, åpen) |
| Status | **Delvis.** Swift-siden er grønn. Python-siden står bare i PR-tekst. Ingen logg viser Python og Swift på samme fixtures side om side. |

<a id="katalog"></a>
## T1: katalogen bruker `discovery.purposeRefs` (A1)

| Felt | Innhold |
|---|---|
| Repo | CellScaffold |
| Test | `PurposeRefRequiredTests.testT1CatalogContractRefsAreConfigurationRefsNotTitleTokens` |
| Rød først | Rød (kompilering), 09.12. Proben e069a1d97 (main før #545 + `PurposeRefRequiredTests.swift` fra c313e8566) kompilerer ikke: `value of type 'ButlerSignalMatch' … has no member 'purposeRef'` (`:140`) og `'entityExtensionPurposeRefs' is inaccessible due to 'private' protection level` (`:71`), `EXIT=1` (`wp6/wp3-rodforst-r5.svar.md:5–18`). Begge API-ene legges til av #545 (eed653ab1, `git diff eed653ab1^1 eed653ab1`). Rødt her er altså at testen ikke kan bygges uten funksjonen, ikke en feilende assertion. Tidligere forsøk: den røde commiten 9615d9d8d kompilerer ikke på CP-pinnen 07ae223 (`cannot find 'PurposeRefFormat' in scope`, `wp6/wp3-rodforst-r2.svar.md:7–21`), og r5 08.12 nådde levetiden. |
| Grønn | Gate 48017880374 og 48032289035 (10:27:13.3948Z). Lokalt på c313e8566 med filter `PurposeRefRequiredTests`: «Executed 8 tests, with 0 failures» (`wp6/groenn-c313e8566.utdrag.log:9–20`), med T1 navngitt på linje 12. |
| Commits | 9615d9d8d (rød), 31b7151ee (impl.), merget via #545 (eed653ab1) |
| Status | **Grønn. Rød først: kompileringsrød på proben.** Katalogkontrakten før og etter: se [#katalog-utdrag](#katalog-utdrag). |

<a id="copilot"></a>
## T2: Co-Pilot-lageret bruker samme refs (A2)

| Felt | Innhold |
|---|---|
| Repo | CellScaffold |
| Test | `PurposeRefRequiredTests.testT2EntityExtensionRefsAreWrittenRefsOnly` |
| Rød først | Testen er ikke med i den røde commiten 9615d9d8d. Proben e069a1d97 tar den med og kompilerer ikke uten #545 (se T1, `wp6/wp3-rodforst-r5.svar.md:5–18`). |
| Grønn | Passed i begge gatene (48032289035: 10:27:13.3952Z). |
| Status | **Grønn. Rød først: kompileringsrød på proben.** |

<a id="ruter"></a>
## T3: ruteren slipper ikke pseudo-refs inn (A3)

| Felt | Innhold |
|---|---|
| Repo | CellScaffold |
| Tester | `testT3RouterTurnsFreeTextPurposeIntoUnknownNotPseudoRef`, `testT3RouterKeepsWrittenRefAndAddsNoPseudoRef` |
| Rød først | Kompileringsrød på proben e069a1d97 (se T1, `wp6/wp3-rodforst-r5.svar.md:5–18`). |
| Grønn | Begge passed i begge gatene (48032289035: 10:27:13.3957Z og .3961Z). |
| Status | **Grønn. Rød først: kompileringsrød på proben.** |

<a id="binding"></a>
## T4: Binding rangerer på refs (A4)

| Felt | Innhold |
|---|---|
| Repo | Binding. PR [#50](https://github.com/Digipomps/Binding/pull/50), hode a5afdd356, merget adbfb7be8 (2026-12-08 14:14Z). |
| Tester | `HavenSurfaceRelevanceTests` (Swift Testing), bl.a. `aSurfaceWithTheRightRefBeatsOneWithOnlySimilarWords`, `aRefHitOnANarrowerPurposeStillRanksAboveWords`, `aSurfaceWithoutRefsIsStillFoundByItsWords`, `queryRefsAreReadWithPurposeRefNotation` |
| Rød først | r5, ledd `roedt` 23096f03e: kompileringsfeil, `value of type 'HavenSurfaceDescriptor' has no member 'purposeRefs'` (`wp4-binding-suite-r5.svar.md:39–52`). |
| Grønn | r6, kandidat a5afdd356: «Suite HavenSurfaceRelevanceTests passed», 9 tester passed, ingen failed (`wp4-binding-suite-r6.svar.md`, tillegget nederst). |
| Hele suiten | Grunnlinje ad5709663 (r5): 249 XCTest, 3 failures; 546 Swift Testing, 2 issues. Kandidat a5afdd356 (r6): 252 XCTest, 3 failures; 550 Swift Testing, 2 issues. De tre røde er de samme i begge (`r5:34–37`, `r6:34–37`). Ingen nye røde. |
| De tre røde | Finnes på Binding main fra før. Rettes i HD-0601 (gren `claude/binding-main-groenn`), ikke i denne PDD-en. |
| Dekning | `WP4-DEKNING: 0 av 3 konfigurasjoner har gyldige deklarerte purposeRefs` (`r6:38`). Bindings egne konfigurasjoner har ingen refs ennå. Rangeringen er testet, men brukes ikke av noen flate med ref. |
| Status | **Grønn for T4, merget. Hel suite har tre røde fra main.** |

<a id="butler"></a>
## T5: Butler-evner har formål (A5)

| Felt | Innhold |
|---|---|
| Repo | CellScaffold |
| Test | `PurposeRefRequiredTests.testT5EveryButlerCapabilityHasRegisteredPurposeRefAndMatcherReadsIt` |
| Rød på main-koden | Gate 48017880374 (71042332c = merget #545): failed, `PurposeRefRequiredTests.swift:144`, «meeting: matcher gave nil for «Sett opp et møte med Vegar tirsdag», expected purpose://event.meeting.draft-request» (08:57:18.17Z). |
| Årsak | Ifølge `pr/cs-t5-fix.md`: testen leste `purposeRef` med `Mirror`, som ikke ser en beregnet egenskap etter #541. |
| Grønn | Gate 48032289035 på c313e8566 (#546): passed (10:27:13.3967Z). |
| Merget | #546 merget 2026-12-08 12:50Z, merge-commit e31235cc1. Gaten kjørte på hodet c313e8566, ikke på merge-commiten. |
| Rød først | Rød på main-koden finnes (over). Før impl.: proben e069a1d97 kompilerer ikke uten #545 (se T1). |
| Status | **Grønn, merget.** |

<a id="skjelett"></a>
## T6: skjelettets formål leses (A6)

| Felt | Innhold |
|---|---|
| Repo | CellProtocol (dekoding), CellScaffold (katalog) |
| Rød først | `SkeletonTests.testModifiersRejectPurposeRefWithWrongForm` rød på c588cd4: «XCTAssertThrowsError failed: did not throw» (`wp0-suite-r2.svar.md:15–16`). |
| Grønn | Samme test passed på 7ab7000 (`wp0-suite-r2.svar.md:46`), 4ea1a1a6 (`wp0v2-suite-r2.svar.md:40`) og 181f807 (`cp-validators-r2.svar.md:40`). |
| Katalogdelen | Ingen egen test. T1 regner `modifiers.purposeRef` fra skjelettet med i forventede refs (`Tests/AppTests/PurposeRefRequiredTests.swift:19–21` og `:253–269` i CellScaffold). `SkeletonEditorCellTests.testPurposeRefOnElementGroupsThePageAndRejectsNonPurposeRefs` passed i gate 48032289035. |
| Commits | CP #125 (merget ff67a6f5) |
| Status | **Grønn.** Katalogdelen er bare dekket gjennom T1. |

<a id="form"></a>
## T7: konfigurasjonens refs har riktig form (A7)

| Felt | Innhold |
|---|---|
| Krav i §5 | En skanner av repoene: refs uten `purpose://` = 0 |
| Skanner | `HAVEN-Deploy/_handoff/PURPOSEREF-20261204/wp6/purposeref_scan.py`. Gyldig form = `Notation.check_syntax` + fullmatch fra CPD dc6940a0 (753 noder i registeret). Utskrift: `wp6/t7-dekning.svar.md`. |
| T7a: konfigurasjonsfelt | `discovery.purposeRefs` og skjelettets `modifiers.purposeRef` i produkt-JSON. CellScaffold før (d90e3923e): refs=44, gyldig=0, ugyldig=44, **RØD** (`t7-dekning.svar.md:100`). CellScaffold main 8850007be: refs=44, gyldig=44, ugyldig=0, **GRØNN** (`:230`). Binding, CellProtocol og HavenAgentD: 0 refs i slike felt (`:307`, `:383`, `:434`, `:462`). |
| T7b: alle andre refs | Alle andre `purposeRef`/`purposeRefs` i produktkode, JSON og Swift-literaler. CellScaffold main: 1756 med ugyldig form, 1317 av dem i `Tools/ButlerParity/` (`:231–236`). Binding 94, HavenAgentD 10, CellProtocol 0 (`:308`, `:463`, `:435`). |
| Beslektede tester | CP: `testDiscoveryDecodeSetsInvalidRefsAsideAndRewritesLegacy`, `testEntityAtlasDescriptorRefsHaveThePurposeForm` passed (`wp0v2-suite-r2.svar.md:16–17`). CS: `PurposeRefSyntaxParityTests` og 5 `PurposeRefValidatorCallSiteTests` passed i gate 48032289035. |
| Status | **Grønn for konfigurasjonene (T7a).** Ikke 0 i resten av koden (T7b): 1756 i CellScaffold, mest testverktøy. Om T7b hører til A7, er et spørsmål om omfang som Kjetil avgjør. |

<a id="hd"></a>
## T8: hd-poster (B1)

| Felt | Innhold |
|---|---|
| Repo | HAVEN-Deploy, gren `codex/purposeref-wp2` i klonen `_worktrees/deploy-purposeref-wp2` (aa99f06, c255814). Ingen remote. |
| Rød først | `t8-red.log:153–155`: `Ran 14 tests`, `FAILED (failures=16)` (16 feil med underpunkter). |
| Grønn | `t8-green.log:3–5`: `Ran 22 tests`, `OK`. Testene: `tests/test_task_purpose_ref.py` (22 metoder, bl.a. `test_missing_ref`, `test_invalid_unknown_and_placeholder`, `test_new_pdd_prose_root`). |
| Terminalutskrift | `wp6/hd-task-new.svar.md`, kjørt 08.12 10:52Z i en kast-klone av c255814. Se [#hd-utskrift](#hd-utskrift). |
| Ikke landet | HAVEN-Deploy `main` er 4c2a8de. `schema/task.schema.json` der har 0 forekomster av `purposeRef` (grep 08.12). Endringen finnes bare på den lokale grenen. Merge inn i HAVEN-Deploy krever Kjetils ord. |
| Status | **Grønn i klonen. Ikke landet.** |

<a id="agentjob"></a>
## T9: agentjobber (B2)

| Felt | Innhold |
|---|---|
| Repo | HavenAgentD |
| Tester | `testT9MCPRejectsMissingMalformedUnknownAndSentinel`, `testT9RegistryMissingFailsClosedAndPDDRootIsAccepted`, `testT9ClaudeBridgeRejectsMissingRefBeforeLaunch`, `testT9LegacyJobFixtureStillDecodes`, `testT9JobSchemaRequiresRefAndValidatesExample`, `testT9FormatCodesLegacyNormalizationAndSentinel`, `testT9ClaudeRejectsMalformedAndUnknownBeforeProcessLaunch` |
| Rød først | Rød, 09.12, på proben 9f29146 (lokal gren `claude/wp6-hagd-rodprobe`): 4a998f0 «WP5 tester røde først: T9–T12» pluss to byggrettinger. (1) Testmålet `HavenAgentCellRuntimeTests` er fjernet: det kolliderer med CellBase i CP-pinnen 7ab7000 (`'FlowPlacementRunner' is ambiguous`, `wp6/wp5-rodforst-r6.svar.md:5–15`; `ambiguous use of 'IdentityLinkClient'`, `wp6/wp5-rodforst-r8.svar.md:5–21`). Målet har ingen purposeRef-tester. (2) `setAttributes(_:atPath:)` er rettet til `ofItemAtPath:` i `PurposeRefRequiredTests.swift:140`, slik main har det (`wp6/wp5-rodforst-r9.svar.md:5–8`). Resultat: bygget gikk (`BUILD_EXIT=0`), og 9 av 10 tester er røde (`wp6/wp5-rodforst-r10.svar.md:5–16`): «Executed 10 tests, with 51 failures» (`:26`). Den ene grønne er `testT9LegacyJobFixtureStillDecodes` (`:29`), som sjekker at gamle jobbfiler fortsatt kan leses. Den skal være grønn også før endringen. |
| Grønn | `wp5-suite-r9.svar.md:12`: `tester=16 feil=0` (XCTest) på 5da9043. Igjen 09.12 på main e979970: «Executed 16 tests, with 0 failures» og «Test run with 2 tests in 1 suite passed» (`wp6/wp5-rodforst-r8.svar.md:23–35`). |
| Hvordan 16 er knyttet til T9–T12 | Ved 5da9043 finnes `XCTestCase` bare i `PurposeRefSchemaTests.swift` (1), `PurposeRefAdmissionEdgeTests.swift` (6) og `PurposeRefRequiredTests.swift` (9) = 16 (`git grep` i `_worktrees/hagd-purposeref-wp5`). |
| Commits | 5da9043, merget som #55 (hode 31958a7 er en tom commit oppå 5da9043; merge 0afcccb5) |
| Status | **Grønn. Rød først på proben 9f29146.** Terminalutskrift: se [#agentjob-utskrift](#agentjob-utskrift). |

<a id="inntak"></a>
## T10: inntakene arver riktig formål (B3)

| Felt | Innhold |
|---|---|
| Tester | `testT10PDDRootsAreInheritedAndMissingRootIsNotRegistered`, `testT10RealLosenDescriptorInheritsRootWithoutReadingPrompt`, `testT10LosenNewMissingRejectedButOldAndDoneRemainVisible`, `testT10RootParserUsesSectionOneAndUniqueExternalParent`, `testT10CutoffSurvivesRestartAndOnlyMirrorIsRejected` |
| Rød først | Bare for cutoff-regelen: `importOfJobsCreatedBeforeTheCutoffWithoutPurposeRefIsAcceptedAndMarkedWithoutPurpose` rød på 94a8c6d (`wp5-suite-r8.svar.md:5–9`). |
| Grønn | De 16 XCTest i r9 (`wp5-suite-r9.svar.md:12`). `PDDGateIntakeTests` alene: 6 tester passed (`wp5-suite-r9.svar.md:5–8`). |
| Status | **Grønn.** Rødbevis bare for cutoff-delen. |

<a id="prompt"></a>
## T11: prompt-køen (B4)

Tester: `testT11PromptQueueRequiresRefAndPreservesWireRef`, `testT11LegacyPromptDecodesAndRefFilterIgnoresFreeText`.
Grønn: de 16 XCTest i `wp5-suite-r9.svar.md:12`. Rød først: rød på proben 9f29146 (se T9, `wp6/wp5-rodforst-r10.svar.md:5–16`).
Status: **Grønn. Rød først.**

<a id="planlagt"></a>
## T12: planlagte jobber (B5)

Tester: `testT12ScheduledDefinitionWithoutValidRefDoesNotLoad`, `testT12MixedDefinitionsLoadOnlyValidAndExposeReason`.
Grønn: de 16 XCTest i `wp5-suite-r9.svar.md:12`. Rød først: rød på proben 9f29146 (se T9, `wp6/wp5-rodforst-r10.svar.md:5–16`).
Status: **Grønn. Rød først.**

<a id="workitem"></a>
## T13: arbeidsposter (B6)

| Felt | Innhold |
|---|---|
| Repo | CellScaffold |
| Tester | `testT13WorkItemWithoutRefAndWithoutProjectRefIsRejected`, `testT13WorkItemKeepsValidRefAndRejectsWrongForm`, `testT13WorkItemInheritsProjectRef` |
| Rød først | Kompileringsrød på proben e069a1d97 (se T1, `wp6/wp3-rodforst-r5.svar.md:5–18`). |
| Regresjon underveis | `WorkItemCellTests.testWorkItemDraftCaptureAndEvidence` rød på 664ccef74 (`wp3-suite-r4.svar.md:16, :33`). Ikke rød i r5 (`wp3-suite-r5.svar.md:22–26`). Commit 4d605fb77: «draft capture inherits the project's purposeRef». |
| Grønn | Alle tre passed i begge gatene (48032289035: 10:27:13.393Z), og lokalt på c313e8566 (`wp6/groenn-c313e8566.utdrag.log:9–11`). |
| Status | **Grønn. Rød først: kompileringsrød på proben.** |

<a id="pdd"></a>
## T14: PDD-verktøyet (B7)

| Felt | Innhold |
|---|---|
| Repo | CellProtocolDocuments, `Tools/PurposePackages/` |
| Rød først | `wp1/evidence/purposeref-wp1-red.txt:591–593`: `Ran 32 tests`, `FAILED (failures=46)`. `test_new_requires_parent … FAIL` (:23), `test_validate_requires_scope … FAIL` (:74). `wp1/evidence/manifest.json`: 32 røde metoder, 46 feil med underpunkter. |
| Grønn | `wp1/evidence/new-tests-final.txt:35–37`: `Ran 32 tests`, `OK`. På merget kode e6772bebd (#75): `test_purpose_dev_parent_scope` verbose, `Ran 32 tests`, `OK` (`wp6/wp1-suite.svar.md:21–55`). |
| Forbehold | Rød og grønn i `wp1/evidence/` ble kjørt på en arbeidskopi uten commit (manifest-hode aa369219, `wp1/LEVERANSE.md:4` og `wp1/evidence/manifest.json:3`; «ingen commit» på `wp1/LEVERANSE.md:9`). Den røde kjøringen finnes ikke på en commit. |
| Hele suiten i bevisfila | Før 47 tester, `FAILED (failures=2)` (`purposeref-wp1-before.txt:89–91`). Etter 79, `FAILED (failures=2)`, samme to tester (`after.txt:90–92`, `LEVERANSE.md:163–176`). |
| 79/79 | `Ran 79 tests`, `OK` på ae88e699, f6598bf2 og merget e6772bebd (`wp6/wp1-suite.svar.md:4–14`). CPD main dc6940a0: `Ran 84 tests`, `OK` (`:16–18`). |
| Commits | #75 merget e6772beb (hode f6598bf2) |
| Status | **Grønn på merget kode, også hel suite.** Rødt bare på arbeidskopi. |

---

## Det du kommer til å se (§3)

<a id="hd-utskrift"></a>
### `hd new` uten ref, og med `--pdd`

Kilde: `HAVEN-Deploy/_handoff/PURPOSEREF-20261204/wp6/hd-task-new.svar.md`. Kjørt 2026-12-08 10:52Z i en kast-klone av
`_worktrees/deploy-purposeref-wp2` på c255814, med registeret fra CPD dc6940a0. Ikke mot den levende køen: WP2 er ikke landet.

```
$ hd task new --title WP6-bevis --owner claude --origin claude --mutation none
hd: purpose-ref-required: bruk --purpose-ref <ref> eller --pdd <mappe>
exit=2

$ hd task new … --purpose-ref purpose:fritekst
hd: bad-syntax: 'purpose:fritekst'; …
exit=2

$ hd task new … --purpose-ref purpose://candidate.foo
hd: unknown: purpose://foo; …
exit=2

$ hd task new … --purpose-ref purpose://purpose-taxonomy.capture-and-place
HD-0082
exit=0

$ hd task new … --pdd …/Deliverables/PDD_purposeref-paakrevd_2026-12-04
HD-0083
exit=0
```

Postene som ble skrevet i kast-klonen (`:51–52`): HD-0082 har `purposeRef: purpose://purpose-taxonomy.capture-and-place`.
HD-0083 har `purposeRef: purpose://purpose-refs.read-and-required`, arvet fra PDD-ens §1-rot.
Ved avvisning ble ingen post skrevet: bare HD-0082 og HD-0083 er nye filer i `queue/tasks/` (`:45–48`).

<a id="agentjob-utskrift"></a>
### Agentjobb uten ref sendt til HavenAgentD

Kjørt 09.12 (`wp6/agentjob-mcp-r7.svar.md`, skript `wp6/agentjob-mcp-v2.sh`). HavenAgentD e979970 (inneholder #55) bygget på /Volumes/HavenBygg. `haven-agentd-mcp` startet med egen rot i kjøremappa og registeret fra CellProtocolDocuments dc6940a0. Rota har en config fra `haven-agentd print-example-config` med agentJobs slått på og bare kjøremappa som tillatt arbeidsrot. Ingen daemon kjørte, så en godtatt jobb ble bare registrert, aldri utført.

| Variant | purposeRef | Svar | Kilde |
|---|---|---|---|
| uten ref | – | `isError=True`: «purposeRef: missing» | `:11–16` |
| ugyldig form | `purpose:fritekst` | `isError=True`: «invalid form (not-a-purpose-ref)» | `:18–23` |
| reservert første ledd | `purpose://candidate.foo` | `isError=True`: «unknown in registry» | `:25–30` |
| ikke i registeret | `purpose://finnes.ikke-her` | `isError=True`: «unknown in registry» | `:32–37` |
| gyldig og registrert | `purpose://purpose-taxonomy.capture-and-place` | `isError=False`: «Accepted asynchronous job wp6-bevis-…-6ee7b903» | `:39–43` |

Den godtatte jobben ble slettet etterpå: `slettet HAVENAgent/Jobs/wp6-bevis-…` og ingen filer igjen (`:51–52`).
Tidligere runder stoppet på oppsett, ikke på koden: filgrensen (r2), delt scratch (r3), Backup borte (r4), manglende config.json (r5) og manglende `executablePath` (r6).

<a id="katalog-utdrag"></a>
### Katalogkontrakten før og etter

Kilde: `wp6/katalog.svar.md`, laget med `wp6/katalog_sammenlign.py` fra testutskriften `WP6KATALOG` (testen
`WP6CatalogContractDumpTests`, lagt til bare for dette beviset) i `wp6/katalogfoer-d90e3923e.log`.

**Før (d90e3923e, main 06.12, før #544 og #545):** 163 kontrakter, 756 refs. 24 har gyldig form, 732 har ikke. 0 kontrakter har bare gyldige refs.
Refs-listen er ord fra tittelen. Eksempler:

| Konfigurasjon | purposeRefs før |
|---|---|
| AI-hjelp | få, hjelp, av, en, språkmodell |
| Actor Directory | actor, directory |
| Admin Copilot Workspace | admin, rådgivningsutkast |
| Admin Korrespondanse | purpose:, candidate.korrespondanse, i, admin.root |

**Etter (21beaf8b8 = CellScaffold main 672b662ca + dumptesten, 09.12):** 163 kontrakter, 35 refs, alle 35 med gyldig form. 0 ugyldige og 0 pseudo-refs (`purpose:<tekst>`). 16 kontrakter har bare gyldige refs, og 147 har ingen ref. 54 refs med gyldig form står utenfor registeret og er holdt utenfor kontrakten (`wp6/katalog-etter.svar.md:10–16`, `:37`). Kjøring: `wp6/wp3-katalog-r6.svar.md:5–6` (`EXIT=0`), rålogg `wp6/katalogetter-21beaf8b8.log`. Rått tellet i loggen: 0 strenger på formen `"purpose:<tekst>"` uten `//`, både før og etter.

| Konfigurasjon | purposeRefs før | purposeRefs etter |
|---|---|---|
| Admin Copilot Workspace | admin, rådgivningsutkast | purpose://scaffold.operations |
| Admin Korrespondanse | purpose:, candidate.korrespondanse, i, admin.root | purpose://contact.communication |
| AI-hjelp | få, hjelp, av, en, språkmodell | – |

Tidligere forsøk: r2 mistet loggen (HavenBygg falt ut), r5 08.12 og r5 09.12 ble stoppet av diskvakta (`EXIT=75`).

<a id="dekning"></a>
### Dekningstall

Kilde: `wp6/t7-dekning.svar.md` (skanneren i [T7](#form)). «Gyldig» er form etter notasjonen. «Registrert» er at noden finnes i registeret.

| Hva | Repo og commit | Antall | Med ref | Gyldig form | Registrert | Kilde |
|---|---|---|---|---|---|---|
| Skjelett-refs (`modifiers.purposeRef`) | CellScaffold før d90e3923e | 44 refs | 44 | 0 | | `:8` |
| Skjelett-refs | CellScaffold main 8850007be | 44 refs | 44 | 44 | | `:137` |
| Konfigurasjoner (JSON i produktkode) | CellScaffold main 8850007be | 9 | 0 | 0 | | `:140` |
| Butler-evner | CellScaffold før d90e3923e | 16 | 0 | 0 | 0 | tillegget nederst i fila |
| Butler-evner | CellScaffold main 8850007be | 16 | 16 | 16 | 16 | `:229` |
| Konfigurasjoner | Binding WP4-kandidat a5afdd356 | 3 | 0 | 0 | | `wp4-binding-suite-r6.svar.md:38` |
| Katalogkontrakter (Co-Pilot) | CellScaffold før d90e3923e | 163 | 163 | 0 med bare gyldige | | `wp6/katalog.svar.md` |
| Katalogkontrakter | CellScaffold main 672b662ca (21beaf8b8) | 163 | 16 (35 refs) | 35 av 35, 0 pseudo | 35 (54 uregistrerte holdt utenfor) | `wp6/katalog-etter.svar.md:10–16` |

Andre tall i kildene:

| Tall | Kilde |
|---|---|
| Book 23: 745 noder, 0 feil (`check-registry`) | `pr/cpd-validators.md` (PR-tekst) |
| hd-poster: 542 totalt, 1 kan få ref, 541 resterende, 0 skrevet | `_worktrees/deploy-purposeref-wp2/_handoff/PURPOSEREF-20261204/backfill-live.log` |
| hd-poster: 9 med `purpose://` i `purpose`, 31 nevner en PDD | `wp2-LEVERANSE.md:77–78` |

---

<a id="regresjon"></a>
## Hele suiten: regresjon per repo

| Repo | Grunnlinje | Kandidat | Kilde |
|---|---|---|---|
| CellProtocol WP0 v1 | 4e4a9c8: 2161 tester, 0 feil, 6 hoppet, komplett | 7ab7000: 2171, 0 feil, 6 hoppet, komplett. Differanse 10 = 10 nye | `wp0-suite-r2.svar.md:4–6, :18–20, :49–54` |
| CellProtocol WP0 v2 (#125) | 5bcae7d8: 2167, 0 feil, 6 hoppet | 4ea1a1a6: 2177, 0 feil, 6 hoppet. Differanse 10 = 10 nye | `wp0v2-suite-r2.svar.md:4–10, :43–48` |
| CellProtocol validatorer (#128) | 07ae223: 2203, 0 feil | 181f807: 2206, 0 feil. Differanse 3 = 3 nye | `cp-validators-r2.svar.md:4–10, :43–48` |
| CellProtocolDocuments WP1 | 47 tester, 2 feil (arbeidskopi) | Merget e6772bebd: 79 tester, OK. Main dc6940a0: 84, OK | `wp1/evidence/purposeref-wp1-before.txt:89–91`, `wp6/wp1-suite.svar.md:12–18` |
| CellProtocolDocuments validatorer (#77) | Ikke i bevisfilene | «85 tester, alle grønne» bare i PR-tekst | `pr/cpd-validators.md` |
| HAVEN-Deploy WP2 | 10 tester, OK | 32 tester, OK. Køkopi: 542 poster, 0 problemer før og etter | `wp2-LEVERANSE.md:36–70`, `baseline-tests.log`, `after-tests.log` |
| CellScaffold (lokal) | da05fca25: 3994 tester, feil=89, 29 røde, komplett=0 | 34f09e445 (WP3 før rebase): 4022, 0 feil, 26 hoppet, komplett=1 | `wp3-grunnlinje-r1.svar.md:5–50`, `wp3-suite-r8.svar.md:5–6` |
| CellScaffold (main 06.12) | d90e3923e: 4001 tester, feil=90, 29 røde (`rød:`-linjer) | | `cs-main-roede-r1.svar.md:5–50` |
| CellScaffold (gate) | 71042332c: 3765 passed-linjer, 1 rød test (T5), 20 skipped | c313e8566: 3781 passed-linjer, 0 failed, 20 skipped | Gate-tabellen øverst |
| HavenAgentD | afd1916: swift-testing 20+25+301+59+33 = 438 passed, XCTest 0 | 5da9043: swift-testing 20+25+302+59+35 = 441 passed, XCTest 16, 0 feil | `hagd-main-groenn-r1.svar.md:10–17`, `wp5-suite-r9.svar.md:10–17` |
| Binding | ad5709663: 249 XCTest, 3 failures; 546 Swift Testing, 2 issues | a5afdd356: 252 XCTest, 3 failures; 550 Swift Testing, 2 issues. Samme 3 røde, 0 nye | `wp4-binding-suite-r5.svar.md:30–37`, `r6.svar.md:30–37` |

Merknader:
- Grunnlinje og kandidat i CellScaffold lokalt er ikke samme base. da05fca25 er main 04.12. 34f09e445 inneholder også HD-0570-endringene i formen fra før rebase, ikke #544-hodet 3df56de47 (`pr/cs-main-groenn.md`).
- Lokal suite (4022) og gate (3781 linjer) kjører ikke samme mengde. Kildene forklarer ikke forskjellen.
- HavenAgentD r9 har `komplett=0` i linje 12, selv om `EXIT=0` og alle fem swift-testing-linjer sier «passed». Årsaken er tellerregelen: 7 XCTest-sammendrag mot 1 «.xctest started», så DONE ≠ BUNDLES. Seks av sammendragene har 0 tester (`wp6/wp5-r9-komplett.svar.md`, bekreftet i rå logg).
- Binding r4 navnga 0 røde i alle tre ledd. r5 og r6 navngir tre røde i både grunnlinje og kandidat. Kandidaten 3f301f471 i r5 feilet på kompilering (`switch must be exhaustive`, `wp4-binding-suite-r5.svar.md:61`). a5afdd356 retter det (`.TimeInput, .DateInput` i `inspectSkeleton`).
- CP #125 ble merget på b9777113. Den er ikke kjørt selv. PR-teksten sier at treet er likt 4ea1a1a6, bortsett fra en README i fixtures (`pr/cellprotocol-wp0-v2.md`).

---

## Åpne punkter

**Ingen rader står lenger som «blocked: venter på bygg».** De fire jobbene ble kjørt ferdig 09.12 (se T1, T9, #agentjob-utskrift og #katalog-utdrag).
Rødt for CellScaffold er kompileringsrødt på en probe. Rødt for HavenAgentD er på en probe med to byggrettinger. Begge er beskrevet der de står.

Andre åpne punkter:

1. **WP2 (B1):** i HAVEN-Deploy main etter Kjetils «merge hd» 08.12 (aa99f06 og c255814, fulgt av 124067b og d14d18b som leser registeret fra CPD main).
2. **F0-validatorene:** CellProtocol #128 og CellProtocolDocuments #77 er merget (08.12).
3. **Erstattede PR-er:** CellProtocol #124 og CellProtocolDocuments #73 er lukket etter Kjetils «lukk de gamle» (08.12).
4. **Binding main har tre røde** som ikke kommer fra denne PDD-en. Rettet i HD-0601, Binding [#52](https://github.com/Digipomps/Binding/pull/52) (åpen).
5. **T7b:** 1756 refs med ugyldig form utenfor konfigurasjonsfeltene i CellScaffold, mest i `Tools/ButlerParity/`. Om de hører til A7, avgjør Kjetil.
6. **Python-siden av T0** og «85 tester» for #77 står bare i PR-tekst.
7. **Rødt for T14** ble kjørt på en arbeidskopi uten commit.
8. `STATUS.md` er eldre enn PR-ene. Den sier for eksempel at WP0 har «ingen PR» og at WP3 er «ikke pushet».
9. FORMAALSSPEC §0 sier 533 hd-poster. WP2 målte 542 (`wp2-LEVERANSE.md:77–78`).
