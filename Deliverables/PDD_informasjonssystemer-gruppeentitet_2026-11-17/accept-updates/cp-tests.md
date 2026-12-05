# cp-tests: testhull på kodesiden (2026-12-04)

Revisjoner etter denne runden: CP `b49f32f` (5 commits over `4b8d851`), PY `b599dca`, GO `93dddae`. CS er ikke endret (hode `b40958ed`; riggen bygger mot CP `4b8d851`). Alle er pushet. Ingen kildefil i CP er endret: `git diff --stat 4b8d851..b49f32f -- Sources Package.swift` er tom. Endringene er tester, én fixtur med README, og to Docs-filer.

## Testkjøringer

| Kjøring | Revisjon | Resultat | Bevis |
|---|---|---|---|
| Swift 6.1, filteret `ge-filter-full.txt` | CP b49f32f | 624 tester, 2 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test61-cptests-full.log:1477` |
| Swift 6.4, filteret `ge-filter-full.txt` | CP b49f32f | 624 tester, 2 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test64-cptests-full.log:1476` |
| Swift 6.1, hele porten (filter «.»), første forsøk | CP b49f32f | krasj (signal 11) i `FeedAuthorizationRegistryTests.testBurstKeepsOrderAndPropagatesNormalCompletion` | `/home/user/cpwt/ge-gate/test61-cptests-whole.log:677-679` |
| Swift 6.1, hele porten, kjørt på nytt | CP b49f32f | 1002 tester, 2 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test61-cptests-whole-rerun.log:2585` |
| Swift 6.4, hele porten | CP b49f32f | 1002 tester, 2 hoppet over, 0 feil | `/home/user/cpwt/ge-gate/test64-cptests-whole.log:2584` |
| pytest, ny venv med `.[scaffold,dev]` | PY b599dca | 574 bestått | `/home/user/cpwt/py-cp-tests.log` (siste linje) |
| go test -count=1 -v ./... | GO 93dddae | 121 PASS, 0 FAIL, 1 SKIP (toppnivå) | `/home/user/cpwt/go-cp-tests.log` (`grep -c "^--- PASS"` osv.) |
| CS-riggen, Swift 6.1 | CS b40958ed, CP 4b8d851 | 90 tester, 0 feil | `/home/user/orgrig/cptests-t61.log:331` |
| CS-riggen, Swift 6.4 | CS b40958ed, CP 4b8d851 | 84 + 6 tester, 0 feil | `/home/user/orgrig/cptests-t64.log:364, 383` |

De to hoppede Swift-testene er skriverne `InteropFixturesV1Tests.testWriteInteropFixturesV1` og `GroupAcceptStatesWriterTests.testWriteAcceptStates` (styres av miljøvariabler). Krasjen i første helkjøring er i en test som ikke er endret, i kode som ikke er endret, og den kom ikke igjen i neste kjøring eller i 6.4. Det er første gang den står i loggene under `/home/user/cpwt/ge-gate` og `/home/user/orgrig` (`grep -l "Signal 11"`). Den bør følges opp som ustabil test, ikke som en del av gruppeentiteten.

`ge-filter-full.txt` har fått `GroupSurfaceReachabilityTests` og `GroupStatusMirrorTests` (den siste var ikke med i filteret før).

## (a) Veier inn: test.skeleton.no-unreachable-elements og test.skeleton.purpose-actions-reachable

`testNoLocalSurfaceHidesItsOwnWaysIn` finnes ikke i noe repo under `/home/user` (`grep -rn HidesItsOwnWaysIn --include=*.swift`, 0 treff). Jeg har skrevet det tilsvarende for gruppeflatene i ny testklasse `GroupSurfaceReachabilityTests` (`/home/user/cpwt/group-entity/Tests/CellBaseTests/GroupEntity/GroupSurfaceReachabilityTests.swift`), som bruker `SkeletonReachabilityAudit` på skjelettene definisjonen bygger. 6 tester, 0 feil i begge helkjøringene (`test61-cptests-whole-rerun.log:1876`, `test64-cptests-whole.log:1875`).

| Test (linje) | Hva den viser |
|---|---|
| `testEveryActionThePurposeNamesIsOnAGroupSurface` (62) | Eierflaten har nøyaktig godkjenn, avvis, foreslå ny eier, foreslå endring, trekk rolle og gi rolle; «Gi rolle» har mottaker, gyldig til, send og avbryt. Alle er nøkler gruppecellen svarer på. |
| `testTheGiveRoleSurfaceHidesNoWayIn` (74) | «Gi rolle» skjuler ingenting, også uten rotdata. |
| `testTheOwnerSurfaceHidesNoWayInWhereTheRendererHasRootData` (108) | Med rotdata skjuler eierflaten ingenting. |
| `testTheOwnerSurfaceHidesOnlyThePendingProposalsWithoutRootData` (89) | Funn 1, låst som funnet. |
| `testThePickersReachNoSetKeyOfTheCell` (120) | Funn 2, låst som funnet. |
| `testNoGroupSurfaceIsAWayIntoTheMembershipCell` (140) | Funn 3. |

**Funn 1 (trenger ditt ja, skjelettendring):** Seksjonen «Venter på godkjenning» med godkjenn og avvis vises bare når `group.state.hasProposals` er sann, et vilkår på rotnivå (`GroupSurfaceConfiguration.swift:321`). CellApples `SkeletonView` gir rotdata fra `PortholeViewModel.skeletonRootData`, men ingen linje i CP setter den (`grep -rn skeletonRootData Sources` gir bare deklarasjonen og lesingen i `PortholeView.swift:37`). I Binding, hvis appen ikke setter den selv, vises seksjonen derfor aldri, og godkjenn og avvis er borte. Binding-koden er ikke lest (uten bevis). Webrendereren slår opp rotvilkår i `state.rootData` (`/home/user/cswt/group-host/Public/js/skeleton-runtime.js:7895`); at gruppas tilstand ligger der, er ikke sjekket (uten bevis). Testen er skrevet slik at den feiler når skjelettet rettes, og da skal den byttes til `audit(...) == []`. Forslag: flytt vilkåret inn i en rad (List over forslagene) eller fjern det, slik reglen i FORMAALSSPEC (forebygging, linje 217) sier. Det endrer det godkjente skjelettet, altså G1-GUI.

**Funn 2 (trenger ditt ja, skjelettendring):** Plukkerne for rolle, kull og mal har bare `selectionStateKeypath` (`group.state.newRole.selectedRole`, `…selectedCohort`, `group.state.selectedTemplate`) og ingen `selectionActionKeypath`. CellApple sender valget til `selectionStateKeypath` (`Sources/CellApple/Cells/Porthole/Utility Views/CellPickerView.swift:180-183`), og den nøkkelen er ikke en skrivenøkkel i gruppecellen (`GroupEntityContract.writeKeys`). Nøklene cellen har for dette (`newRole.role.set`, `newRole.cohort.set`, `agreement.template.set`) står ikke på noen flate. `GroupEntityCellSurfaceTests.swift` sier det samme («A picker in the approved skeletons names no key to set»). Hvordan webrendereren skriver et plukkervalg, er ikke sjekket (uten bevis). Forslag: legg `selectionActionKeypath` på de tre plukkerne. Det endrer skjelettfilene, altså G1-GUI.

**Funn 3:** Medlemskapscellen har ingen flate, så moderatorenes handlinger (`admit.propose`, `revoke.propose`, `proposal.approve`, `proposal.reject`) står ikke i noen `reachableActionKeypaths`. Det følger av designet (`GroupMembershipCell.swift`, toppkommentaren: ingen flate før bildet er godkjent). Testen feiler hvis en ny gruppeflate kommer uten å bli lagt til her.

Forslag til status: `test.skeleton.no-unreachable-elements` Delvis (testen finnes, funn 1 står åpent). `test.skeleton.purpose-actions-reachable` Delvis (alle handlingene finnes med rotdata; uten rotdata mangler godkjenn og avvis; plukkerne og medlemskapscellen har ingen vei inn).

## (b) test.ge.vault-negative: utløpt forslag i hvelvet

ACCEPT sier at ingen test prøver et utløpt forslag mot signeringen i hvelvet. Det stemmer ikke. To tester gjorde det allerede ved CP `4b8d851`:

- `Tests/CellBaseTests/OrganizationVaultTests.swift:89` (`assertVault(.refused(.proposalExpired))`, mot `OrganizationVault`).
- `Tests/CellBaseTests/GroupEntity/OrganizationVaultCellSigningTests.swift`, i `testSignRefusesMissingBundleForeignApproverChangedPayloadAndSummaryMismatch`: «A proposal that has expired», `refusedByVault(..., .refused(.proposalExpired), "expired proposal")` (linje 383-385), mot hvelvcellens `sign`.

Ny egen test: `testAnApprovedProposalIsRefusedAtTheVaultOnceItHasExpired` (`OrganizationVaultCellSigningTests.swift:407`). Et forslag eierne godkjente i tide, avvises 1 sekund, 1 minutt og 1 døgn etter `expiresAt` med `proposalExpired`; ingenting signeres, lagres eller føres i journalen, og cellen står i `ready`. Ved `expiresAt` signerer de samme bytene én gang. Bestått i begge helkjøringene (`test61-cptests-whole-rerun.log:2139`, `test64-cptests-whole.log:2138`).

Forslag til status: Oppfylt (Linux). Alle fem tilfellene i §5 (uten bundle, gjenbrukt nonce, utløpt, fremmed godkjenner, endret payload) har nå bevis.

## (c) test.ge.status-offline: årsakskode og nettverkskall

**Spesifikasjonen og koden er uenige om navnet, ikke om oppførselen.**

- FORMAALSSPEC §5 (linje 398) og PLAN.md (linje 26) sier «avvist med `role_status_unknown`».
- CellBase har to lag. `GroupCredentialStatusCheck` svarer med avgjørelsen `unknown` (`GroupCredentialStatusDecision.unknown`, `GroupCredentialStatusCheck.swift:43`), egen og aldri `revoked` eller manglende rolle. Gjennom TrustedIssuers heter grunnen `revocation_status_unknown` (`TrustedIssuerCell.swift:1175`), og det er den fixturen deler med PY og GO (`fixtures/interop/v1/org.access-matrix.json`, scenario `status-unknown`).
- `role_status_unknown` er en avslagskode i kvotetjenesten i Mistral-PDD-en: `pdd-mistral-kvote/FORMAALSSPEC.md:66` og `:75` (svarform) og `PR-B-ombasering.md:10` («Den skiller unknown, revoked og expired, så unknown gir role_status_unknown»). Kvotetjenesten oversetter altså CellBase sin `unknown` til sin egen kode.

Jeg har ikke endret noen offentlig kode. **Anbefaling (trenger ditt ja):** endre teksten i FORMAALSSPEC §5 `test.ge.status-offline` (og PLAN.md linje 26) til: «avvist med `unknown` (`GroupCredentialStatusDecision`), grunnen `revocation_status_unknown` gjennom TrustedIssuers; en tjeneste med egne koder oversetter, kvotetjenesten til `role_status_unknown`». Å døpe om koden i CellBase ville bryte fixturen i tre språk og TrustedIssuers sin grunnliste, uten at noe blir sikrere.

**Nettverkskall:** spesifikasjonen ber om at nettverkskall til gruppa per vilkårssjekk telles og er 0. Ny test `testARoleCheckMakesNoCallToTheGroup` (`GroupStatusMirrorTests.swift:448`): speilets henting er den eneste veien til gruppa og telles. Én oppfrisking, så 50 sjekker med ferskt speil (alle `valid`) og 50 etter 601 sekunder (alle `unknown`); tellingen står på 1. Bestått i begge helkjøringene (`test61-cptests-whole-rerun.log:1803`, `test64-cptests-whole.log:1802`). PY og GO har ingen henting i det hele tatt: `CredentialStatusRegistry` er bare et lokalt speil (`organization.py:1247-1248`, «Checks are local»; `organization.go:1520-1541`), så der finnes ingen kall å telle.

Forslag til status: Oppfylt (Linux) for oppførselen; navnet på koden venter på ditt ja til teksten over.

## (d) test.ge.condition-interop: «fremmed» og 3 × 5

Nytt scenario `stranger` i `fixtures/interop/v1/org.access-matrix.json` (linje 14): en fremmed konto uten rollen viser fram et gyldig rollebevis utstedt til studenten. Forventet `unresolved` med grunnen `subject_binding_mismatch`. Feltet `requester: stranger` sier hvem som viser det fram (Swift: ny identitet med beviset i sitt eget anker; PY og GO: party `carol`). Tabellen har nå 8 scenarioer, og alle tre språk sjekker at de fem i §5 finnes. Fixtur og README er kopiert til PY og GO; `diff -rq` av `fixtures/interop/v1` mot `tests/fixtures/interop/v1` (PY) og `interop/testdata/v1` (GO) gir ingen forskjell, 225 filer. Ingen signert fixtur er endret, så skriveren er ikke kjørt.

Tabellen 3 × 5 til TESTRESULT.md#condition-interop:

| Scenario | Forventet | Swift | Python | Go |
|---|---|---|---|---|
| positiv (`valid`) | met, `revocation_status_valid` | met | bestått | PASS |
| fremmed (`stranger`) | unresolved, `subject_binding_mismatch` | unresolved | bestått | PASS |
| feil rolle (`wrong-role`) | unresolved, `claim_predicate_not_met` | unresolved | bestått | PASS |
| tilbaketrukket (`revoked`) | unresolved, `revocation_check_failed` | unresolved | bestått | PASS |
| utløpt (`expired`) | unresolved, `vc_subject_validity_expired` | unresolved | bestått | PASS |

Bevis: Swift skriver én linje per scenario, `test61-cptests-whole-rerun.log:2224-2231` (og `test64-cptests-full.log:1310` og videre), og testen er bestått (`:2232`); Python `py-cp-tests.log:612-619` (én parametrisert test per scenario); Go `go-cp-tests.log:300-307` (én deltest per scenario, ny). De tre andre scenarioene (`tampered`, `issuer-not-trusted`, `status-unknown`) er også grønne i alle tre.

Forslag til status: Oppfylt (Linux).

## (e) test.docs-updated: CP Docs for iterasjon 6

- `Docs/GroupEntity_Consumer_Role_Check.md`: eksemplene bruker en rolle-id, ikke ordet «staff»; nytt avsnitt «Unknown status, and no call to the group» (linje 93) om `unknown`, `revocation_status_unknown` og kvotetjenestens egen kode; nytt avsnitt 5 «Roles are ids (iteration 6)» (linje 236) om id-er uten mening, `ownerRoleID` og `memberRoleID`, rollenavn i katalogen, medlemskapscellen og språknøytrale sammendrag.
- `Docs/Organization_Entities_and_Group_Signing_NO.md`: nytt avsnitt «Iterasjon 6: rolle som node (bygd 2026-12-04)» (linje 336), som også sier at `member`, `moderator` og `OrganizationRole.moderator` i avsnittet om medlemsbevis ikke lenger er faste roller.

Book 07 og CellScaffold sine dokumenter er ikke endret i denne runden (`Book/07_Scaffold_Runtime.md` har en ucommittet endring fra en annen agent i PDD-repoet). Forslag til status: CP Docs gjort; samlet status avhenger av Book 07.

## Commits

CP (`claude/cellbase-group-entity`): `8ed5e3b` veier inn, `70c6724` utløpt forslag i hvelvet, `128d408` ingen kall til gruppa, `29f2267` scenario fremmed, `b49f32f` Docs. PY (`claude/group-entity-parity-a`): `b599dca`. GO (`claude/group-entity-parity-a`): `93dddae`.
