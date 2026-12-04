# TESTRESULT: Informasjonssystemer som gruppeentitet

Status 2026-11-19. G1, G1-GUI og G2 er godkjent. G3 er ikke vurdert.

## Baseline (WP0), før endringer

| Kjøretid | Resultat | Hvor |
|---|---|---|
| Swift CellBase, Linux-porten (Docker `swift:6.1-noble`, samme kopiering som `cellprotocol-swift-linux.yml`) | 42 tester, 1 hoppet over, 0 feil | CellProtocol b9e7576 |
| Python | 256 bestått, 1 hoppet over | PyCellProtocol b874d65 |
| Go | 86 PASS | GoCellProtocol 9ea5cc9 |

## Etter WP1–WP10

| Kjøretid | Resultat | PR |
|---|---|---|
| Swift, Linux-porten med organisasjons-, TrustedIssuer- og IdentityLink-suitene | 108 tester, 1 hoppet over, 0 feil | CellProtocol #91 |
| Swift, Linux-porten slik CI kjører den (inkl. interop-fixturene) | 65 tester, 1 hoppet over, 0 feil | CellProtocol #91 |
| Python `pytest` | 327 bestått (71 nye), 1 hoppet over | PyCellProtocol #3 |
| Go `go test ./...` | 95 PASS (9 nye), `go vet` rent | GoCellProtocol #37 |

## På Mac-en, 2026-11-19

Kjørt i nye kloner under `/tmp/orgtest-20261119/` på Kjetils Mac (Xcode 27.2, Swift 6.4.2, macOS 27; CI bruker macos-26). Logger i `/tmp/orgtest-20261119/logs/`, sammendrag i `/tmp/orgtest-20261119/logs/summary.txt`.

| Kontroll | Resultat |
|---|---|
| CellProtocol #91 (4878dd5), `swift test --filter InteropFixturesV1Tests` | 2 tester, 0 feil, 1 hoppet over |
| CellProtocol #91, hele suiten | 1977 tester, 0 feil, 6 hoppet over |
| CellProtocol #91, TSan-steget fra `security-regression-macos.yml`, 3 ganger | 249/249, 249/249, og 1 feil i tredje kjøring (se under) |
| `Scripts/verify-transport-security-floor.sh` | PASS |
| CellProtocol main (1ddf107), hele suiten og TSan én gang | 1967 tester, 0 feil; 249/249 |
| Binding (scheme HAVEN, macOS) bygget mot 4878dd5 | Bygger. CellApple kompilerer. |
| BindingTests, pin 36e2959 (dagens) mot 4878dd5 | 707 bestått og 6 feil, mot 706 bestått og 7 feil (738 tester, 25 hoppet over) |
| PyCellProtocol #3, `pytest` | 327 bestått, 1 hoppet over. Slik CI installerer (`.[scaffold,dev]`): 336 bestått |
| GoCellProtocol #37, `go vet` og `go test ./...` | rent; 95 PASS |

Feil som ikke kommer fra dette arbeidet:

- `BridgePeerV3Tests.testPeerMuxHeldPhysicalSubmissionFencesReusedIDAndCIDWhileSiblingWorks` (`BridgeMuxSendLifetimeTests.swift:57`) feilet én av tre TSan-kjøringer. Alene er den 10/10 grønn både på #91 og på main. Den leser deinit-telleren rett etter `hold.release()` og taper kappløpet under last. Samme linje har feilet i CI på en annen gren (fd60666) og på main 9a5bae5. #91 rører ingen bro-, mux- eller transportfiler. Testen kan fortsatt gjøre CI rød til den er rettet.
- To Binding-tester mot `cell://staging.haven.digipomps.org/ConferenceAIGatewayPreview` henger med ny CellProtocol. De henger også med main b9e7576 uten #91, og er grønne med 36e2959. Årsaken ligger i main-endringene mellom de to (bro-livssyklus #87 og admission #90 er nærmest) sammen med levende staging. Binding har ingen CI, så dette møter den som flytter pinnen i Binding.
- `BindingTests/localStartupPortholeExposesAgentSetupWorkbenchWhenOptedIn()` hang i over 20 minutter på dagens pin og ble hoppet over.

## Tester knyttet til formålene

| Test | Swift | Python | Go |
|---|---|---|---|
| test.ge.genesis (forsegling, endret felt, manglende signatur, utenforstående) | ✓ | ✓ | ✓ |
| test.ge.not-person (ingen person blir same_entity med gruppa) | ✓ | – (ingen IdentityLinkRegistry i portene) | – |
| test.ge.agreement-templates (8 tilfeller, umulig krav avvises når policyen lages) | ✓ | ✓ | ✓ |
| test.ge.owner-change (Kjetil alene → Petter lagt til → tredje eier krever begge) | ✓ | ✓ | ✓ |
| test.ge.chain-negative (hoppet versjon, feil forgjenger, byttet innhold, rolleforslag som endring) | ✓ | ✓ (delvis) | ✓ (delvis) |
| test.ge.vault-negative (feil nøkkel, gjenbrukt nonce, endret innhold, feil sammendrag) | ✓ | – (hvelvet er Swift-only) | – |
| test.ge.journal (hvem godkjente hva, hashkjede) | ✓ | – | – |
| test.ge.role-vc-fixture (samme bytes og signatur på tvers) | ✓ | ✓ | ✓ |
| test.ge.revoke-next-access, test.ge.status-offline | ✓ | ✓ | ✓ |
| test.ge.condition-interop (felles tabell, 7 scenarioer) | ✓ | ✓ | ✓ |
| test.ge.issuer-not-trusted | ✓ | ✓ | ✓ |

Felles fasit: `fixtures/interop/v1/org.*` (23 signerte tilfeller) og `org.access-matrix.json` (7 scenarioer), laget av Swift og kopiert uendret til Python og Go. Hver port bygger også policy, forsegling, rolle-VC og statusliste selv og får de samme bytene som Swift.

Testene er kontrollert mot én bevisst feil ("én person teller én gang" slått av): 6 Python-tester og 3 Go-tester feilet, som de skal.

## Avvik fra planen

- Den første, tomme statuslisten (sekvens 1) signeres når hvelvet opprettes, uten en godkjenningsrunde, slik at speilet finnes fra første dag. Den journalføres med ruleID `genesis`.
- Hvelvet har sin egen journal og sitt eget nonce-sett, i stedet for å gjenbruke `EntityAuthorityJournal` eller `CellSecuritySigningChallengeReplayStore`, som begge er laget for andre formål.
- Python og Go porterer ikke selve `ProvedClaimCondition`, men de TrustedIssuer-sjekkene vilkåret bygger på (`role_access` / `RoleAccess`), med de samme årsakskodene. Den felles tabellen viser at de gir samme svar.
- Tilgangsmatrisen kjører som tabelltester i hver kjøretid, ikke som en levende node-til-node-matrise i `interop/matrix`. En levende "org"-flyt kan legges til der senere.
- Python-CI kjører ikke `pytest`, bare den levende matrisen. Python-testene er derfor bare kjørt lokalt.

## Funnet underveis, ikke rettet

`AnyKeypathExpression.parseStatement` (Swift) leser `a == "x"` som operatoren `=` med verdien `= "x`, fordi `=` står før `==` i regex-alternativene. Et vilkår skrevet med `==` treffer derfor aldri en tekstverdi. Det stenger, det åpner ikke. Vilkårene i dette arbeidet bruker `=`, som de eksisterende testene.

<a id="iterasjon6-grunnlinje"></a>
## Iterasjon 6: grunnlinje (I6-0), før endringer

Kjørt 2026-12-03 i skyriggen (Linux), før noen kode i iterasjon 6 er endret. Ingen kode er endret i denne pakken.

| Kjøretid | Hode | Resultat | Forventet |
|---|---|---|---|
| CP Linux-porten, Swift 6.1.3 (`swift:6.1-noble`), filter `ge-filter-full.txt` (42 klasser) | CP 724302e | 524 tester, 1 hoppet over, 0 feil; bygg exit 0, test exit 0 | – |
| CP Linux-porten, Swift 6.4.3, samme filter | CP 724302e | 524 tester, 1 hoppet over, 0 feil; bygg exit 0, test exit 0 | – |
| CP Linux-porten, Swift 6.1.3, hele porten (filter `.`) | CP 724302e | 933 tester, 1 hoppet over, 0 feil | ≈ 933 (STATUS.md, 2.12) |
| CP Linux-porten, Swift 6.4.3, hele porten (filter `.`) | CP 724302e | 933 tester, 1 hoppet over, 0 feil | ≈ 933 (STATUS.md, 2.12) |
| PY `pytest` (avhengigheter som CI: `cryptography`, `fastapi`, `uvicorn[standard]`, `websockets`, `pytest`) | PY e7492e3 | 492 bestått, 0 hoppet over, 0 feil | – |
| PY gruppetilfeller (`tests/test_interop_group.py`) | PY e7492e3 | 122 bestått, herav 96 fixturtilfeller | 96 av 96 (STATUS.md, 2.12) |
| GO `go test ./...` (Go 1.24.7, `-count=1`) | GO 5d02d2d | 112 PASS, 1 SKIP (`TestCloudBridgeStagingSmoke`), 0 FAIL; `go vet` rent | – |
| GO gruppetilfeller (`TestGroupFixturesEveryCaseMatchesSwift`) | GO 5d02d2d | 96 av 96 tilfeller lik Swift (14 typer) | 96 av 96 (STATUS.md, 2.12) |
| CS `GroupEntityWebHostTests` | CS 766a742c | 81 tester grønne med Swift 6.1 og 6.4 | ikke kjørt på nytt; tall fra kjøringen 2.12 oppgitt av orkestratoren |

Den ene hoppede Swift-testen er `InteropFixturesV1Tests.testWriteInteropFixturesV1` (skriver fixturer bare med `HAVEN_WRITE_INTEROP_FIXTURES=1`). Forskjellen 524/933 er filteret: 933 er hele Linux-porten, 524 er klassene i `ge-filter-full.txt`.

Logger: `/home/user/cpwt/ge-gate/test61.log` og `test64.log` (filtrert), `test61-all.log` og `test64-all.log` (hele porten). [Rettet 4.12: disse navnene ble skrevet over av senere kjøringer, så tallene over kan ikke lenger sjekkes mot en logg. Hele-porten-kjøringen fra 3.12 (933) ligger nå i `test61-whole-baseline-1203.log` og `test64-whole-baseline-1203.log`; hele-porten-kjøringen etter I6-4/I6-6 (984) i `test61-whole-i6-6.log` og `test64-whole-i6-6.log`. Loggene for de filtrerte kjøringene 524, 553, 560, 573 og 594 finnes ikke lenger. Fra og med review-rettingene (iterasjon6-linux) beholdes hver kjøring under eget navn.]

### Fixturfiler

| Mappe | Filer |
|---|---|
| FX `fixtures/interop/v1` | 177 |
| PY `tests/fixtures/interop/v1` | 177 |
| GO `interop/testdata/v1` | 168 |

`diff -rq` FX mot GO: GO mangler nøyaktig de ni filene `org.bundle.membership-admit.moderator`, `org.bundle.role-issue.moderator`, `org.membership.{access-matrix,moderator,national-id,pseudonym-vectors,tampered}`, `org.policy.moderated` og `org.status.membership-revoked` (alle `.json`). I tillegg har GO annet innhold enn FX i `group.contract.json` og `manifest.json`; planen nevnte bare de manglende filene.

`diff -rq` FX mot PY: alle 177 finnes, åtte har annet innhold: `group.contract.json`, `manifest.json`, `org.bundle.membership-admit.moderator.json`, `org.bundle.role-issue.moderator.json`, `org.membership.moderator.json`, `org.membership.national-id.json`, `org.membership.tampered.json`, `org.policy.moderated.json`.

Begge rettes i I6-5 (hele FX kopieres på nytt; `diff -r` skal gi ingen forskjell).

<a id="role-node"></a>
## I6-1 Rolle som node: id-format, eier og medlem i policyen (2026-12-03)

CP `claude/cellbase-group-entity`, commits `2e48f8b`, `9dd79de`, `d9b6fe5`, `edeac50` (pushet; HEAD `edeac50`).

| Port | Filter | Tester | Hoppet over | Feil |
|---|---|---|---|---|
| Swift 6.1 | full (44 klasser, `ge-filter-full.txt`) | 553 | 1 | 0 |
| Swift 6.1 | `.` (hele porten) | 943 | 1 | 0 |
| Swift 6.4 | full (44 klasser) | 553 | 1 | 0 |
| Swift 6.4 | `.` (hele porten) | 943 | 1 | 0 |

Grunnlinje før I6-1: 933 / 1 / 0 (`.`). Nye testklasser i filteret: `GroupRoleNodeTests`, `GroupTrustListingTests`, `GroupMembershipTests`. Hoppet over = `testWriteInteropFixturesV1` (skriver bare med `HAVEN_WRITE_INTEROP_FIXTURES=1`).

Ett `.`-løp på 6.1 krasjet (signal 11) i den kjente ustabile `FeedAuthorizationRegistryTests.testBurstKeepsOrderAndPropagatesNormalCompletion`; neste løp uten endring var grønt (943/1/0). Testen er ikke i filteret.

### Fixturer regenerert (`WRITE_FIXTURES=1`, Swift 6.1)

FX `fixtures/interop/v1`: 192 filer (var 177). 15 nye: `org.policy-validate.*` (12: sole-proprietorship, owners-without-members, moderated, member-is-owner, member-approves, owner-not-held, owner-not-required, membership-without-member-role, amendment-rule-missing, role-id-word, role-id-non-ascii, role-id-padded) og `group.role-condition.role-{word,padded,non-ascii}`. 102 endret: alle `group.definition-validate.*`, `group.ledger-*`, `group.role-condition.*`, `group.contract`, `group.definition-hash`, `group.seal-hash`, `group.catalogue-wire.closed`, `manifest`, alle `org.policy.*`, `org.bundle.*`, `org.genesis.*`, `org.role.*`, `org.approval.role-issue.*`, `org.proposal.role-issue`, `org.membership.{moderator,national-id,tampered,access-matrix}`, `org.access-matrix` og `README.md`. Årsak: `ownerRoleID` i definisjonshashen og `ownerRoleID`/`memberRoleID` i policyhashen, og rolle-id-er i stedet for ord. PY og GO synkes i I6-5.

### Utsatt

- Format på regel- og mal-id-er ("roles", "governance", "membership", "signatur") følger med I6-2, fordi de også er koder i `GroupMessages` (I6-2/I6-3).
- `nextPolicy` dropper fortsatt moderatorer ved endring: I6-2.
- Visning med etikett i stedet for rå id i sammendrag: I6-3.
- `OrganizationRole.chair/boardMember/ceo/procurist` er beholdt (styreroller, ingen gruppemal bruker dem), men består ikke `validate()`. Spørsmål til G2.
- CS `GroupApprovalCeremony` bruker `.owner` og brekker når CS-pinnen flyttes: I6-6.

<a id="quorum"></a>
## I6-2 Kvorum per tilgang og eierskapsmaler (2026-12-03)

CP `claude/cellbase-group-entity`, commits `9ae79f8`, `c7f0a73`, `a1f4523`, `2ff4d38` (pushet; HEAD `2ff4d38`).

| Port | Filter | Tester | Hoppet over | Feil |
|---|---|---|---|---|
| Swift 6.1 | full (45 klasser, `ge-filter-full.txt`) | 560 | 1 | 0 |
| Swift 6.1 | `.` (hele porten) | 950 | 1 | 0 |
| Swift 6.4 | full (45 klasser) | 560 | 1 | 0 |
| Swift 6.4 | `.` (hele porten) | 950 | 1 | 0 |

Før I6-2: 553 (full) og 943 (`.`). Ny testklasse i filteret: `GroupQuorumPerAccessTests` (7 tester). Hoppet over = `testWriteInteropFixturesV1`.

Dekning:
- test.ge.quorum-per-access (Swift-delen): `GroupQuorumPerAccessTests`. Alle fire maler med regel-id-er og mal-id-er byttet til tilfeldige id-er (3 runder per mal) gir samme verdikter (`decide`, fem handlingsklasser × fire godkjennersett) og samme kravtekst på engelsk og norsk. Kravet for `membership.admit` er «one moderator, or one owner» / «én moderator, eller én eier», ikke styringskvorumet. En handlingsklasse dekket av flere regler viser alle, i evaluatorens filter (klassen eller `*`). Duplikat regel-id avvises (`duplicateRuleID`), også som policyendring i hvelvet. En policyendring godtas når to regler dekker `policy.amend`, og avvises når bare den første (ikke `amendmentRuleID`) er oppfylt. Evaluatoren gir samme verdikt som før (`evaluate` returnerer fortsatt første oppfylte regel).
- test.ge.ownership-templates og test.ge.policy-chain: `OrganizationGenesisTests`, `GroupEntityCellProposalTests`, `GroupCellStackTests` grønne med mal-id-er uten mening.
- Regresjon: eierendring (legge til, fjerne, bytte mal) i en gruppe med moderator beholder moderatoren, medlemskapsregelen og `memberRoleID`; hvelvet godtar endringen og moderatoren tar opp et medlem etterpå (`testAnOwnerChangeKeepsTheModeratorsAndTheMembershipRule`).

Faste id-er: maler `t5mldasy6an7` (roller én / styring alle), `u0g9tw6zabro` (alt krever to), `1h147n3qo0gx` (én eier alene), `zvwnkzsnj4e7` (to av tre); regler `zjvs21ajbrx8` (`role.*`), `irp22kteeet5` (`policy.amend`, `amendmentRuleID`), `4ctzes9n47n8` (`membership.*`), `n4tdhqbhkxc3` (`soleProprietorship`).

### Fixturer regenerert (`WRITE_FIXTURES=1`, Swift 6.1)

FX `fixtures/interop/v1`: 198 filer (var 192). 6 nye: `org.policy-validate.rule-id-{duplicate,word,non-ascii}`, `org.policy.two-amend-rules`, `org.bundle.amend-two-rules.{only-alice,both}`. 100 endret (mal- og regel-id-er i policy-, definisjons- og seglhasher, `group.contract` med nye meldingskoder, `manifest`) pluss `README.md` (håndskrevet: `decide`, `invalidRuleID`, `duplicateRuleID`). Verdikt for `ApprovalBundle` er nå `GovernancePolicyEvaluator.decide`. PY og GO synkes i I6-5 og må porte `decide` (policy.amend bare under `amendmentRuleID`), unike regel-id-er og formatet for regel-id.

### Merknader

- Nye meldingskoder i `GroupMessageCode`: `requires.moderator-one`, `requires.moderator-count`, `requires.both`, `requires.either`, `action.membership`. Koder `rule.*` velges nå fra handlingsklassen (`GroupMessageCode.rule(forActionClass:)`), og `agreement.template.*` slås opp fra mal-id-en med en fast tabell. I6-3 flytter disse til `group-labels.v1.json`.
- En rolle som verken er eierrollen eller en moderatorrolle vises som «unknown» i kravteksten til merkelapper finnes (I6-3).
- `GovernancePolicyEvaluator` har fått to tillegg, ikke endrede verdikter: `evaluate(policy:bundle:underRule:now:)` og `decide(policy:bundle:now:)`. Feilen `amendmentRuleNotUsed` kastes ikke lenger i praksis; vakten står igjen som fail-closed.
- `amendment-rule-missing`-fixturen bruker fortsatt `"nowhere"` som `amendmentRuleID`; verdiktet er uendret (`amendmentRuleMissing`).

<a id="localized-labels"></a>
## I6-3 Lokaliserte merkelapper og språknøytralt sammendrag (2026-12-03)

CP `claude/cellbase-group-entity`, commits `cb66a6a`, `44bc766`, `4db6f4d`, `2f7f14f`, `5dd0a85` (pushet; HEAD `5dd0a85`).

| Port | Filter | Tester | Hoppet over | Feil |
|---|---|---|---|---|
| Swift 6.1 | full (46 klasser, `ge-filter-full.txt`) | 573 | 1 | 0 |
| Swift 6.1 | `.` (hele porten) | 963 | 1 | 0 |
| Swift 6.4 | full (46 klasser) | 573 | 1 | 0 |
| Swift 6.4 | `.` (hele porten) | 963 | 1 | 0 |

Før I6-3: 560 (full) og 950 (`.`). Ny testklasse i filteret: `GroupLocalizedLabelsTests` (13 tester). Hoppet over = `testWriteInteropFixturesV1`. `Scripts/generate-group-labels.py --check` går.

Dekning (test.ge.localized-labels, Swift-delen), `GroupLocalizedLabelsTests`:
- `testTheShippedLabelsAreTheFixtureFileByteForByte`: `GroupLabelsData.json` er FX `group-labels.v1.json`, byte for byte.
- `testEveryLabelCellBaseUsesIsInBothLanguages`: alle nøkler CellBase slår opp, finnes på nb-NO og en-US.
- `testLabelsAreUniquePerLanguage`: like merkelapper per språk (case-foldet) i en katalog avvises (`duplicate_role_label` / `role_label_duplicate`).
- `testNoLabelShowsAPlaceholderNeverTheID`, `testAMissingLanguageFallsBackInOrderAndIsReported`: reserverekkefølge nb-NO, nb, en-US, en; mangler alle, plassholder med fingeravtrykk, og hullet står i `labelGaps`.
- `testTheFallbackDoesNotDependOnKeyOrder`: `resolveText` gir samme svar uansett nøkkelrekkefølge.
- `testTheSameSummaryInTwoLanguages`, `testANewTranslationChangesNoHash`: samme forslag på nb-NO og en-US har samme `payloadSummary` og proposalHash; ny oversettelse eller nytt rollenavn endrer verken forslags- eller policyhash.
- `testAnAmendmentThatOnlyAddsAModeratorSaysSo`: policyendring som bare legger til en moderator gir et sammendrag som ikke er tomt.
- `testTheOperatorTableCannotNameWhatAnApproverSees`: et endret malnavn eller en `rule.*`/`agreement.template.*`-kode i operatørens meldingstabell avvises eller endrer ikke det godkjenneren ser.
- `testNoSurfaceShowsARawIDAsAName`, `testTheGroupShowsLabelsInItsLanguage`: flatesvar skannes etter rå rolle-, mal- og regel-id-er.
- `testNoNorwegianSentenceIsWrittenInTheGroupCode`: grep etter norske setninger i `Sources/CellBase/Organization/`.
- Regresjon: `GroupSurfaceConfigurationTests` (godkjente skjeletter `gruppe.v1.json` og `gi-rolle.v1.json` byte for byte) og `GroupCellStackTests` grønne i `.`-kjøringen.

### Fixturer regenerert (`WRITE_FIXTURES=1`, Swift 6.1)

FX `fixtures/interop/v1`: 215 filer (var 198). 17 nye: `group-labels.v1.json`, `group.definition-validate.{catalogue-single-label,catalogue-duplicate-label,catalogue-label-locale,catalogue-no-labels,locale-invalid}`, `group.summary-text.{role-issue.nb,role-issue.en,role-issue.fallback,role-revoke,role-unknown,member-admit,status-list-genesis,policy-amend,catalogue,catalogue-open,unknown}`. Endret: definisjoner og hvelv-/policyfixturer med `labels`, `locale` og summary-koder, `group.contract`, `manifest` og `README.md` (avsnitt «Labels and signed summaries»). PY og GO synkes i I6-5.

### Merknader

- `payloadSummary` er nå kanonisk JSON `{"args":{...},"code":"summary.*"}` (koder `role-issue`, `role-revoke`, `status-list-genesis`, `policy-amend`, `catalogue`, `catalogue-open`). Fingeravtrykk: SHA-256 av sammendraget, tre første byte, `xxxx·xx`.
- Kodene `rule.*`, `agreement.template.*`, `action.role|owner|agreement|membership` og `catalogue.summary*` er tatt ut av `GroupMessageCode`; en definisjon som har dem, avvises. CS-malen (I6-6) bruker dem fortsatt og må skrives om før pin.
- Definisjonen har et valgfritt `locale` (utenfor definisjonshashen) for gruppas visningsspråk. `GroupLabels.render` tar hvilket som helst språk, så en godkjenner på web eller i Binding kan få sitt eget (I6-6). Språk per spørrer i cellen er ikke laget.
- `owner.agreement.note` i testdefinisjonen står uendret («…etter regelen for styring.») fordi `gruppe.v1.json` er godkjent byte for byte; v2-teksten kommer med skjelett v2 i I6-6.
- v2-bildene er ikke rendret på nytt: de er rendret fra PDD-skjeletter og tilstandsfiler, som I6-3 ikke endrer, og G1-GUI v2 er godkjent. Kravlinja i implementasjonen («{rule}: krever {requires}. {approved} har godkjent.») og v2-bildet («Krever alle eiere, det er bare deg nå …») er ennå ikke like; det er operatørtekst som tilpasses v2 i I6-6.

<a id="access-in-agreement"></a>
## I6-4 Egen medlemskapscelle for moderatorer (2026-12-04)

CP `claude/cellbase-group-entity`, commits `903e51c`, `dd04ce1`, `05c01e9`, `6f515ca` (pushet; HEAD `6f515ca`).

| Port | Filter | Tester | Hoppet over | Feil |
|---|---|---|---|---|
| Swift 6.1 | full (49 klasser, `ge-filter-full.txt`) | 594 | 1 | 0 |
| Swift 6.1 | `.` (hele porten) | 984 | 1 | 0 |
| Swift 6.4 | full (49 klasser) | 594 | 1 | 0 |
| Swift 6.4 | `.` (hele porten) | 984 | 1 | 0 |

Før I6-4: 573 (full) og 963 (`.`). 21 nye tester: `GroupMembershipCellTests` (14), `GroupMembershipCellContractFixtureTests` (3), `GroupHostStartTests` (2), `GroupHostRestartTests` (1), `GroupEntityAuthNegativeTests` (1). Hoppet over = `testWriteInteropFixturesV1`. Fixturkjøringen med `WRITE_FIXTURES=1` (Swift 6.1, full) ga 593 tester, 0 feil, før auth-negative-testen kom til.

Dekning (test.ge.access-in-agreement, Swift-delen):
- `testAModeratorGetsIntoTheMembershipCellAndNotIntoTheGroupCell`, `GroupEntityAuthNegativeTests.testAModeratorWithAMembershipAgreementReachesNoKeyOfTheGroupCells`: moderator slipper inn i medlemskapscellen; i gruppecellen og hvelvcellen nektes hver nøkkel, også med signert Agreement på medlemskapscellen, og journalen står stille.
- `testNobodyElseGetsIntoTheMembershipCell`, `testNoKeyIsReachedWithoutAnAgreement`, `testAGroupWithoutAMembershipRuleLetsNobodyIn`: fremmed, cellens eieridentitet (eierbeviset) og en gruppe uten medlemskapsregel gir ingen tilgang; uten Agreement nås bare den åpne proben; en grant Agreementen ikke har, nås ikke.
- `testWhatARoleReachesIsTheGrantsOfTheAgreementsThatAcceptIt`: tilgangslista en rolle når er lik grants i Agreementene som godtar den, sjekket direkte mot `advertise().contractTemplate` for gruppecellen og medlemskapscellen.
- `testTheTemplateGrantsOnlyTheMembershipKeys`, `testTheGroupCellTemplateIsUnchanged`: malen gir bare `proposals.mine` (r) og `admit.propose`, `revoke.propose`, `proposal.challenge`, `proposal.approve`, `proposal.reject` (w); gruppecellens mal og kontraktfil er uendret (`group-entity-cell.contract.json` og FX `group.contract.json` uten diff mot `5dd0a85`).
- `testAModeratorAdmitsAMemberThroughTheGroupsLogAndVault`, `testAModeratorReachesNoOtherActionClass`, `testAModeratorCanOnlyAdmitWithTheMemberRole`, `testAModeratorRemovedByAnAmendmentIsRefusedAtTheNextCall`, `testAStoppedGroupTakesNoMembershipProposal`: forslag går til gruppas ene logg og hvelv; ingen annen handlingsklasse; rollen settes av hvelvet; vilkåret leses på nytt ved hvert kall; stoppet gruppe tar ikke imot forslag.
- `testTheConditionFollowsThePolicyOnly`: vilkårsverdiktene i FX `group.membership-contract.json` (12 rader, fire policyer) holdes mot koden.
- Kontrakt (test.cell.contract-fixtures): `group-membership-cell.contract.json`, 7 positive (`200`–`206`) og 18 negative `membership.*`-fixturer (wrong-payload-shape, unknown-key, missing-grant, wrong-requester, wrong-purpose, wrong-scope, stopped).
- Vert: `testTheHostStartsAMembershipCellBesideTheGroupCell`, `testAMembershipCellNameHeldByAnotherCellLeavesTheGroupWithoutOne`, `testTheMembershipCellIsRegisteredAgainAndItsProposalsSurviveARestart`: registrert per gruppe med samme eieridentitet; opptatt navn gir ingen celle, gruppa går som før; etter omstart registreres cellen på nytt og ventende forslag avgjøres.

### Fixturer regenerert (`WRITE_FIXTURES=1`, Swift 6.1)

FX `fixtures/interop/v1`: 216 filer (var 215). Ny: `group.membership-contract.json`. Endret: `manifest.json`, `README.md`. Ingen andre fixturer endret. PY og GO synkes i I6-5.

### Merknader

- Ingen flate for moderatoren er bygget (ikke godkjent bilde, G1-GUI).
- I begge celler er `storedOwner` byttet ut med `storedMember(actingOn:)`: medlem av policyen med en rolle som en regel som avgjør forslagets handlingsklasse krever (`policy.amend` og katalog: bare `amendmentRuleID`-regelen).

<a id="ids-before-genesis"></a>
## I6-5 Fixturer på nytt og samme bytes i Python og Go (2026-12-04)

<a id="ids-before-genesis-go"></a>
### I6-5, Go-delen

GO `claude/group-entity-parity-a`, commits `8f674c2`, `5ac7b7d`, `0f30bc5` (pushet; HEAD `0f30bc5`), målt mot CP `6f515ca`.

| Kjøring | Resultat |
|---|---|
| `go test ./... -count=1 -v` (Go 1.24.7) | 118 PASS, 1 SKIP (`TestCloudBridgeStagingSmoke`), 0 FAIL; `go vet ./...` rent |
| herav pakken `interop` | 59 PASS, 0 FAIL |
| `TestGroupFixturesEveryCaseMatchesSwift` | 116 av 116 `group.*`-tilfeller lik Swift (19 typer), herav `group.summary-text` 11/11, `group.role-condition` 15/15, `group.definition-validate` 31/31, `group.membership-contract` 1/1 |
| `org.*`-tilfeller (bytes, signatur, verdikt) | 48 av 48, herav `org.policy-validate.*` 15/15 (verdikt fra `GovernancePolicy.Validate`) |
| `diff -r` CP `fixtures/interop/v1` mot GO `interop/testdata/v1` | ingen forskjell; 216 filer (var 168; de ni medlemskapsfilene er med) |

Før I6-5: 112 PASS, 1 SKIP, 96 gruppetilfeller (GO 5d02d2d). Seks nye tester: `TestGroupLabelsAreTheFixtureFileByteForByte`, `TestResolveTextReadsKeysInSortedOrder`, `TestGroupIdentifiers`, `TestRandomRoleIDsGiveTheSameVerdicts`, `TestAmendmentIsDecidedUnderTheAmendmentRule`, `TestAmendmentSummaryNamesEveryChange`.

- Tilfeldige rolle-id-er (test.ge.ids-before-genesis): fem runder med `RandomGroupIdentifier` for eier, moderator og medlem gir Swift-verdiktene for `org.bundle.membership-admit.moderator` og `org.bundle.role-issue.moderator`; i tillegg holder hvert `met:`-verdikt i `org.*` med rolle-id-ene byttet konsekvent i policy og godkjenninger.
- `group.membership-contract`: Go bygger de fire policyene, de seks presenterte nøklene og begge cellers vilkår selv, for hver rad Swift lister; kanoniske bytes er like.
- Etiketter: `interop/group-labels.v1.json` er innebygd (`go:embed`) og byte-lik FX-fila; `ResolveText` (`interop/localization.go`) leser nøkler sortert.
- Grep i GO-koden og -testene etter `decisionFourRuleIDs`, `medlemskap`, `roller` og `styring`: 0 treff; identifikatorene `RoleOwner`, `RoleModerator`, `RoleMember`, `RolesRuleID`, `GovernanceRuleID` og `MembershipRuleID` finnes ikke lenger (testene bruker id-ene fra `TestRoleIDs.swift`). `interop/testdata/membership/` er fjernet.
- Ikke gjort: group-host-malen som definisjonsfil finnes ikke i FX ennå (CS-malen skrives i I6-6), så den dekodes ikke i `go test`.

<a id="ids-before-genesis-py"></a>
## I6-5 Fixtures og samme bytes i Python (2026-12-04)

PY `claude/group-entity-parity-a`, commits `c2f2965`, `ae389e4`, `0d33e0d`, `5f6728e` (pushet; HEAD `5f6728e`). Mot CP `6f515ca`. Go er en egen pakke og ikke med her.

| Kjøring | Hode | Resultat |
|---|---|---|
| `diff -r` CP `fixtures/interop/v1` mot PY `tests/fixtures/interop/v1` | CP 6f515ca / PY 5f6728e | ingen forskjell; 216 filer |
| PY `pytest` (Python 3.13.18; `cryptography`, `fastapi`, `uvicorn[standard]`, `websockets`, `pytest`) | PY 5f6728e | 560 bestått, 0 hoppet over, 0 feil (før: 492) |
| PY `tests/test_interop_group.py` | PY 5f6728e | 149 bestått, herav 116 av 116 `group.*`-fixturtilfeller (var 96) |
| PY `tests/test_interop_organization.py` | PY 5f6728e | 146 bestått; 48 av 48 `org.*`-tilfeller, bytes og verdikt (var 30) |

Portert fra I6-1 til I6-4:
- `GROUP_ID_LENGTH` = 12 og alfabetet `[a-z0-9-]` (`is_valid_group_id`), sjekket som gitt; `OWNER`, `MODERATOR`, `MEMBER_ROLE` og modulkonstantene for regel-id er fjernet; malbyggerne tar rolle-id-ene som parametre; malene og regelen i `sole_proprietorship` har de faste id-ene.
- `GovernancePolicy.owner_role_id`/`member_role_id` (i hashen) og `validate()` med Swift-kasusnavnene; `org.policy-validate.*` (15) gir samme verdikt og samme bytes bygget i Python.
- `decide`/`evaluate_under_rule`: `policy.amend` avgjøres bare under `amendmentRuleID` (`org.bundle.amend-two-rules.*`); kjeden og seglet validerer policyen.
- Språknøytrale sammendrag (`OrganizationSummary`), `localization.resolve_text` med sorterte nøkler, `group_labels` (kopi av `group-labels.v1.json`, byte-lik, test holder dem like) og `render`: alle 11 `group.summary-text.*` gir samme tekst, fingeravtrykk og hull.
- Definisjonen: `ownerRoleID`, `locale`, merkelapper per språk med `duplicate_role_label`; meldingskodene `rule.*`, `agreement.template.*`, `action.*`, `catalogue.summary*` er ute, de fire nye `requires.*` inne; rollevilkåret gir `role_invalid`.
- Medlemskapscellen: `group.membership-contract.json` bygges i Python, med policyene fra Python-malbyggeren og de 12 vilkårsverdiktene fra Python-vilkårene.

Dekning (Python-kolonnen):
- test.ge.ids-before-genesis: `diff -r` tom; grep etter `decisionFourRuleIDs`, `medlemskap`, `roller` og `styring` i PY-kode og -tester (`*.py`) gir 0 treff som id; de eneste treffene er `roller` inne i `Controllers` i fire stinavn (omdøpingsshimen og `met:medlemskap:*` er fjernet).
- test.ge.role-node: `test_random_role_ids_give_the_same_verdicts` og `test_random_role_ids_give_the_verdicts_swift_gave` (tilfeldige id-er for eier, moderator og medlem gir Swift-verdiktene; ordet `owner` som rolle gir `approverLacksRole`), `test_a_role_word_is_never_an_id`, `test_a_new_label_changes_no_hash`.
- test.ge.quorum-per-access: `test_an_amendment_is_decided_only_under_the_amendment_rule`, `test_an_amended_policy_must_validate`.
- test.ge.localized-labels: `group.summary-text.*`, `test_summary_text_is_language_neutral_until_shown`, `test_resolve_text_reads_keys_in_sorted_order`, `test_shipped_labels_are_the_fixture_byte_for_byte`.
- test.ge.access-in-agreement (Py): `group.membership-contract`.

Ikke gjort her: group-host-malen som definisjonsfil finnes ikke i FX ennå (CS-malen skrives om i I6-6), så «malen dekodes i pytest» er ikke kjørt.

<a id="approve"></a>
## I6-6 CellScaffold: definisjonsmal, godkjenning, pin (2026-12-04)

CS `claude/gruppeentitet-vertskobling`, commits `10d3b3f5`, `ba243fc4` og `1aaedec5` (pushet `766a742c..1aaedec5`). Pinnen er CP `6f515ca8c1ab0b892c6c4db1ae3a007bc965efe2` i `Package.swift`, `Package.resolved`, `ci/check_package_releases.py` (kjørt: «policy passed») og `Tests/fixtures/SkeletonElementParityMatrix.v1.json`. Riggen `/home/user/orgrig/sk919` har samme pin, og `Package.resolved` ble løst på nytt.

| Kjøring | Resultat |
|---|---|
| Riggen, Swift 6.1 (`dk.sh … swift test`): `GroupEntityWebHostTests` og `GroupEntityFileStorageTests` | 83 tester, 0 feil (byggefeilen før endringen var `OrganizationRole.owner` i `GroupApprovalCeremony.swift:160`) |
| Riggen, Swift 6.4 (`dk64.sh … swift test --scratch-path .build64`) | 83 tester (77 + 6 i to bunter), 0 feil |

Før I6-6 var tallet 81 ifølge orkestratoren (2.12). De 2 nye testene ligger i `GroupPasskeyApprovalTests`:
- **`testThePromptShowsTheSignedSummaryInTheApproversLanguage`** (test.ge.approve-web og test.ge.localized-labels):
  - nb-NO og en-US gir samme `proposalHash`, samme kode og samme fingeravtrykk, men ulik tekst;
  - teksten viser merkelappen «Student» og aldri rolle-id-en, og har ingen hull;
  - fingeravtrykket er `GroupLabels.fingerprint` av `payloadSummary` i forslaget fra gruppas logg.
- **`testTheApprovalIsSignedInTheDefinitionsOwnerRoleAndNoOther`**:
  - ordet `owner` som rolle gir `roleInvalid`;
  - en gyldig id som eieren ikke har, avvises av gruppecellen med `approver_lacks_role`, og forslaget venter fortsatt;
  - med definisjonens `ownerRoleID` blir forslaget signert.

`InformasjonssystemerDefinitionTemplateTests`:
- malen er lik CellBase-fixturen ved `6f515ca` bortsett fra deploy-verdiene; ny SHA-256 er `96155cac…71ba0a`;
- mal-id, `ownerRoleID` og rolle-id-er har riktig format;
- katalogen har merkelapper per språk;
- operatørens tabell har ingen kode som begynner med `rule.`, `agreement.template.` eller `action.`.

Ikke kjørt eller ikke gjort:
- **App-målet** bygger ikke på Linux. Endringen i `Sources/App/Controllers/GroupEntityApprovalRoutes.swift` er ikke bygget. Ruten sender rolle, språk og tidssone fra definisjonen, og `approve-options` svarer med `summary`, `summaryFingerprint` og `summaryLocale`. Den bygges på Mac i I6-9.
- **Godkjennerens språk** er i ruten definisjonens `locale` (nb-NO). Ceremonien tar ethvert språk.
- **Rollen ved godkjenning** er definisjonens `ownerRoleID`. Hvis en `policy.amend` en gang bytter `ownerRoleID`, avvises godkjenninger til definisjonen følger etter (fail closed). Svaret fra `proposal.challenge` i CP sier ikke hvilken rolle godkjenneren har.
- **Tekst på flatene mot v2-bildene** er ikke endret i CS. Kravlinjen («Krever alle eiere, det er bare deg nå …») og eiernotatet («… slik kravet for «Endre policy eller eiere» sier») ligger i CellBase-fixturen og i CP sin `GroupSurfaceConfiguration`. CS-malen må være byte-lik CP-fixturen. Endringen hører derfor til CP sammen med skjelett v2.
- **Klienten** (`Public/js/porthole-webo.js`) er ikke endret til å vise sammendraget fra `approve-options`. Kortet viser allerede sammendraget og fingeravtrykket fra gruppecellens `state`.

### I6-7 punkt 1 (M527, som patch)

Patchen er `/mnt/project-files/masterhaven26/pdd-informasjonssystemer/iterasjon6-pr527.patch` mot `pr527` `866d549e`. `git apply --check` er grønn. Den er ikke committet eller pushet, fordi #527 tilhører en annen tråd.

- `StudentRoleEligibility.swift` fra patchen er typesjekket med `swiftc -typecheck` (Swift 6.1) mot CellBase ved CP `6f515ca` fra riggens bygg, med stubber for `HostedModelEligibility`. Resultat: 0 feil. En bevisst typefeil ga feil, så sjekken virker.
- `StudentRoleEligibilityTests` (5 tester for kontrakten, hvorav 4 nye) er ikke kjørt. App-målet bygger ikke på Linux; de kjøres på Mac.

Kontrakten står i `iterasjon6-pr527-README.md`. Notatene om medlemsbevis og Palazzo står i `iterasjon6-forbrukernotat.md`.

<a id="iterasjon6-linux"></a>
## Iterasjon 6 på Linux etter gjennomgangen (2026-12-04)

Rettinger etter gjennomgangen av I6-1 til I6-6. Commits (pushet):
- CP `claude/cellbase-group-entity`: `7c67cb8`, `26d2b20`, `146daba` (fra `6f515ca`).
- PY `claude/group-entity-parity-a`: `9f2bc9d` (fra `5f6728e`).
- GO `claude/group-entity-parity-a`: `5e6830d`.
- CS `claude/gruppeentitet-vertskobling`: `aa5efab3` (pin CP `146daba0bee590a9a7d337983cdb36c19f6fb19c` i `Package.swift`, `Package.resolved`, `ci/check_package_releases.py` («policy passed») og `Tests/fixtures/SkeletonElementParityMatrix.v1.json`) og `4c363c2d`.

| Kjøring | Revisjon | Resultat | Logg |
|---|---|---|---|
| CP Linux-porten, Swift 6.1, `ge-filter-full.txt` (49 klasser) | CP 146daba | 596 tester, 1 hoppet over, 0 feil; bygg exit 0, test exit 0 | `/home/user/cpwt/ge-gate/test61-full-review.log` |
| CP Linux-porten, Swift 6.4, samme filter | CP 146daba | 596 tester, 1 hoppet over, 0 feil; bygg exit 0, test exit 0 | `/home/user/cpwt/ge-gate/test64-full-review.log` |
| CP fixturskriving (`WRITE_FIXTURES=1`, Swift 6.1) | CP før commit | 596 tester, 1 feil: den forventede «built but not in the manifest» for de 5 nye tilfellene, før de ble kopiert inn | `test61-full-review-write.log` |
| PY `pytest` (hele pakka, venv med alle avhengigheter) | PY 9f2bc9d | 567 bestått, 0 hoppet over, 0 feil; `tests/test_interop_group.py` 156 bestått | – |
| GO `go test -count=1 ./...` og `go vet ./...` | GO 5e6830d | 120 PASS, 1 SKIP (`TestCloudBridgeStagingSmoke`), 0 FAIL; vet rent; gruppetilfellene 121 av 121 lik Swift (`group.definition-validate` 35/35, `group.summary-text` 12/12) | – |
| CS-riggen `/home/user/orgrig/sk919`, Swift 6.1 (`GroupEntityWebHostTests`, `GroupEntityFileStorageTests`) | CS 4c363c2d, CP 146daba | 85 tester, 0 feil | `/home/user/orgrig/i66r-t61.log` |
| CS-riggen, Swift 6.4 (`--scratch-path .build64`) | samme | 85 tester (79 + 6), 0 feil | `/home/user/orgrig/i66r-t64.log` |
| `diff -r` FX mot PY `tests/fixtures/interop/v1/` og mot GO `interop/testdata/v1/` | CP 146daba | ingen forskjell; 221 filer i alle tre (var 216) | – |

Den hoppede Swift-testen er `InteropFixturesV1Tests.testWriteInteropFixturesV1`. Forskjellen 594 → 596 er to nye tester i `GroupLocalizedLabelsTests`. CS 83 → 85 er to nye tester i `GroupPasskeyApprovalTests`. Hele porten (filter `.`) er ikke kjørt på nytt.

Hva som er rettet:
- **Godkjenningsseremonien (CS):** `proposal.challenge` tar nå `locale` og svarer `shownSummary`, gruppecellas egen tekst med policyen i kraft, den foreslåtte policyen eller katalogen og bevisene. Seremonien bruker den og sjekker fingeravtrykket mot forslaget i loggen. Nye CS-tester: en ny eier vises som «Petter Nielsen får rollen «Eier».» uten hull og likt med gruppas tilstand (nb-NO og en-US); en tilbaketrekking viser ««Student» for …», ikke `bevis …`. En `membership.admit`-test i CS er ikke laget: Informasjonssystemer-malen har ingen moderator, så den krever en policyendring først. Medlemsrollen navngis av den samme gruppeteksten, og CP-fixturen `group.summary-text.member-admit` dekker den.
- **Omdøpt rolle vises (CP/PY/GO):** et katalogforslag vises med katalogen i kraft, og hver rolle som beholder id og bytter merkelapp sies med gammelt og nytt navn («Rollen Student (253e·db) får navnet Forsker.»). Ny label `summary.catalogue-relabel`, ny fixtur `group.summary-text.catalogue-relabel`. Det signerte sammendraget er uendret (id-er og versjon).
- **Merkelapper unike slik de vises (CP/PY/GO):** katalogen avviser to roller som vises likt gjennom reserveordenen (hver nøkkel, grunnspråket og et språk ingen rolle har), ikke bare lik rå nøkkel. Alle merkelapper sjekkes før noen sammenlignes, og nøklene leses sortert, så avvisningskoden er lik i alle tre og på hver kjøring. Nye fixturer `catalogue-duplicate-shown-label`, `catalogue-duplicate-label-key-case`, `catalogue-invalid-and-duplicate-label`. Endret forventning: `{nb-NO: Student}` mot `{en-US: Student}` ble godtatt før og avvises nå (`GroupDefinitionTests`, `GroupLocalizedLabelsTests`).
- **Ny nøkkel navngis (CP/PY/GO):** `membersChanged` tar med et medlem som får ny nøkkel eller nye vilkår også når rollene endres. Ingen eksisterende fixtur endret seg.
- **Malen som fixtur (I6-5, test.ge.ids-before-genesis):** CS-malen ligger byte for byte i CP `Tests/CellBaseTests/GroupEntity/Fixtures/informasjonssystemer.group.json.template` og er FX-tilfellet `group.definition-validate.host-template`. Det dekodes i pytest og go test.
- **v2-tekster (I6-6 punkt 2), delvis:** `gruppe.v2.json` og `gi-rolle.v2.json` har erstattet v1 i CP-testene. Merknaden under malvalget og overskriften over forhåndsvisningen har v2-teksten i CP-fixturdefinisjonen og i CS-malen. **Fortsatt åpent:** kravlinja i forslaget. v2 sier «Krever alle eiere, det er bare deg nå. Ingen har godkjent ennå.», men malen har fortsatt `proposal.rule` = «{rule}: krever {requires}. {approved} har godkjent.». v2-teksten krever nye meldingskoder (null godkjent, «bare deg nå»), og de må inn i kontrakten og i PY og GO. test.gui.parity mot v2 er derfor ikke oppfylt.
- **Ankre og logger:** Python-delen av I6-5 har ankeret `ids-before-genesis-py`; `ids-before-genesis` peker på I6-5 som helhet. Loggnavnene er rettet ovenfor (Logger-linja under grunnlinja).

<a id="v2-rule-line"></a>
## Kravlinja i forslaget fra v2 (2026-12-04)

Commits (pushet):
- CP `claude/cellbase-group-entity`: `e808ad9` (koder og tester), `81c6223` (fixturer) (fra `146daba`).
- PY `claude/group-entity-parity-a`: `9675bba` (fra `9f2bc9d`).
- GO `claude/group-entity-parity-a`: `6c5f95a` (fra `5e6830d`).
- CS `claude/gruppeentitet-vertskobling`: `a4624f42` (fra `4c363c2d`): pin CP `81c622342bd13d559906bfd6300e3a6f9436702c` i `Package.swift`, `Package.resolved`, `ci/check_package_releases.py` («policy passed») og `Tests/fixtures/SkeletonElementParityMatrix.v1.json`; malen og fixturkopien med de nye tekstene; ny kontrollsum i `InformasjonssystemerDefinitionTemplateTests`.

| Kjøring | Revisjon | Resultat | Logg |
|---|---|---|---|
| CP Linux-porten, Swift 6.1, `ge-filter-full.txt` (49 klasser) | CP 81c6223 | 599 tester, 1 hoppet over, 0 feil; bygg exit 0, test exit 0 | `/home/user/cpwt/ge-gate/test61-full-rule.log` |
| CP Linux-porten, Swift 6.4, samme filter | CP 81c6223 | 599 / 1 / 0; exit 0 / 0 | `test64-full-rule.log` |
| CP hele porten (filter `.`), Swift 6.1 | CP 81c6223 | 989 / 1 / 0; exit 0 / 0 | `test61-whole-rule.log` |
| CP hele porten (filter `.`), Swift 6.4 | CP 81c6223 | 989 / 1 / 0; exit 0 / 0 | `test64-whole-rule.log` |
| CP fixturskriving (`WRITE_FIXTURES=1`, 6.1, full) | CP før fixturcommit | 599 tester, 1 feil: den forventede «canonical bytes differ» for `group.definition-validate.host-template` før kopien | `test61-full-rule-write.log` |
| PY `pytest` (hele pakka, venv med `.[scaffold,dev]`) | PY 9675bba | 568 bestått, 0 hoppet over, 0 feil | – |
| GO `go test -count=1 ./...` og `go vet ./...` | GO 6c5f95a | 121 PASS, 1 SKIP (`TestCloudBridgeStagingSmoke`), 0 FAIL; vet rent | – |
| CS-riggen `/home/user/orgrig/sk919`, Swift 6.1 (`GroupEntityWebHostTests`, `GroupEntityFileStorageTests`), riggens CP-pin flyttet til 81c6223 | CS a4624f42 | 85 tester, 0 feil | `/home/user/orgrig/rule-t61.log` |
| CS-riggen, Swift 6.4 (`--scratch-path .build64`) | samme | 85 tester (79 + 6), 0 feil | `/home/user/orgrig/rule-t64.log` |
| `diff -r` FX mot PY og mot GO | CP 81c6223 | ingen forskjell; 221 filer i alle tre | – |

Hoppet over (Swift) = `testWriteInteropFixturesV1`. 596 → 599: tre nye tester (`testTheProposalRuleLineIsTheApprovedV2Text`, `testTheProposalRuleLineInNeutralEnglish`, `testANarrowerCodeNotWordedSaysTheGroupsWiderOne`). PY 567 → 568 og GO 120 → 121: én ny test hver. Fixturer endret: `group.contract.json` og `group.definition-validate.host-template.json`, pluss `README.md`.

Hva som er laget:
- To nye koder i operatørens meldingstabell (`GroupMessageCode`, samme sted som `proposal.rule` og `requires.*`, ikke i `group-labels.v1.json`): `requires.all-only-you` (sies i stedet for `requires.all` på leserens forslagslinje når gruppa har én eier og det er leseren) og `proposal.rule.none-approved` (ingen har godkjent ennå; plassholdere `{rule}`, `{requires}`). Cellen velger koden; `ruleCode` i tilstanden er den som ble brukt. Eierskapsavtalen viser fortsatt «alle eiere», som v2.
- `{rule}` er ikke lenger påkrevd i `proposal.rule` og `proposal.rule.none-approved`: v2 nevner ikke handlingsklassen på kravlinja, tittelen står over. `{requires}` (og `{approved}` i `proposal.rule`) er fortsatt påkrevd.
- En gruppe som ordlegger `requires.all`/`proposal.rule`, men ikke de nye kodene, får sine egne ord for den bredere koden (`unwordedFallsBackTo` i `group.contract`), aldri engelsk midt i norsk. En gruppe uten noen av dem får CellBase sin engelske.
- Norsk i malen/fixturen: `proposal.rule` «Krever {requires}. {approved} har godkjent.», `proposal.rule.none-approved` «Krever {requires}. Ingen har godkjent ennå.», `requires.all-only-you` «alle eiere, det er bare deg nå». Cellen gir da nøyaktig v2-linja: «Krever alle eiere, det er bare deg nå. Ingen har godkjent ennå. Utløper 09.12.2026.» (testen bytter bare datoen i bildeteksten). Med to eiere og én godkjenning: «Krever alle eiere. 1 har godkjent. Utløper …».
- Engelsk (en-US, CellBase sin nøytrale tabell): «Change policy or owners: needs all owners, which is only you now. Nobody has approved yet. Expires 2026-12-09.»
- Billig retting i samme runde: forhåndsvisningen i gi-rolle sier nå «… bekrefter at {who} har rollen «{role}» i kullet …» som v2 (var «er {role}»).

**Til Kjetils gjennomgang (ordlyd jeg har funnet på):** engelsk `requires.all-only-you` «all owners, which is only you now» og `proposal.rule.none-approved` «{rule}: needs {requires}. Nobody has approved yet.»; norsk `proposal.rule` med én eller flere godkjent («Krever {requires}. {approved} har godkjent.», bare null-varianten står i v2); at `{rule}` kan utelates på kravlinja; forhåndsvisningen uten kull («{group} bekrefter at {who} har rollen «{role}», gyldig til …»), som v2 ikke viser. Kodene ligger i operatørtabellen, som ikke har status per tekst; merkingen står derfor her.

Gjenstående forskjeller mot v2-tilstandene (sjekket mot det CP-cellen rendrer for samme scenario; statiske tekster i `gruppe.v2.json`/`gi-rolle.v2.json` er byte-like og ikke listet):
1. **Forslagstittel:** CP «Endre policy (v2)», v2 «Legg til Petter Nielsen som eier (policy v2)». Krever en tittelkode per type policyendring (eier lagt til/fjernet, mal byttet) med `{who}`; ikke gjort.
2. **Forslagssammendrag:** CP «Policy v1 blir v2. Petter Nielsen får rollen «Eier». Endrer hvem som bestemmer: Endre policy eller eiere. Ref. 25c9·31.», v2 «Sammendraget hvelvet har laget, vist på norsk: Petter Nielsen (identitet …7c41) får rollen «Eier» fra i dag. Policy v1 blir v2. Ref. 7f3a·c2.». Forskjeller: innledningen, rekkefølgen, identitetssuffiks, «fra i dag», og CP sier i tillegg «Endrer hvem som bestemmer …» fordi kvorumet «alle eiere» regnes om fra 1 til 2 når en eier legges til. `sjekk.v2.json` krever «Policy v1 blir v2. Ref. 7f3a·c2.» som sammenhengende tekst; det oppfylles ikke (også fingeravtrykket er bildets eget). Sammendraget er signert innhold og ligger i labels/PY/GO-fixturer; ikke billig.
3. **Journal:** CP «Tom statusliste ved opprettelsen.», «Forslag: <hele sammendraget>», «Godkjent av kjetil: <sammendrag>» og den signerte linja hver for seg; v2 «Gruppa opprettet med policy v1 (Kjetil eneste eier)», «Rollen «Forsker» gitt til Sara Nilsen, godkjent av Kjetil», «Forslag: Petter Nielsen som eier», «Policy v2: Petter Nielsen får rollen «Eier», godkjent av Kjetil» (én linje per vedtak).
4. **Utstedte roller:** trukket rolle har status «trukket» i CP, «trukket 19.11» i v2; detaljlinja sier «gitt av …» i CP, «trukket av Petter» i v2; innehaver vises som `credentialSubject.id`, ikke navn.
5. **gi-rolle:** forhåndsvisningen mangler «Ref. 2b9e·41.» (fingeravtrykket av det som skal signeres; krever at sammendraget bygges ved utkast), og `{group}` er visningsnavnet «Informasjonssystemer (Ifi, UiO)», ikke «Informasjonssystemer». `recipientResolved` er «Ola Student (identitet …19ae)» uten «, har akseptert invitasjonen».
6. **min-rolle (gyldig/trukket):** ingen flate i CP eller CS rendrer «Mine roller» ennå; ikke sammenlignet.

<a id="g3-rettinger"></a>
## G3-rettinger: flatene mot v2 (2026-12-04)

Det som var merket «rettes» i ACCEPT.md §3. Det som er merket «trenger ditt ja», er ikke endret.

Commits (pushet):
- CP `claude/cellbase-group-entity` (fra `a6cbdfc`): `3dc8d32` (meldingskoder), `cf395b8` (labels, visning, fixturer), `df93642` (cellen: journal, roller, titler, forhåndsvisning, datoer, `credentials.mine`-tilstand).
- PY `claude/group-entity-parity-a` (fra `9675bba`): `183f4c1` (koder), `74a679a` (labels og fixturer).
- GO (fra `6c5f95a`): `1bacafb` (koder), `a496ff6` (labels og fixturer; telleren for gruppecaser 121 → 124).
- CS `claude/gruppeentitet-vertskobling` (fra `a4624f42`): `2e1e9a6b` (mal og fixturkopi, ny kontrollsum), `f98c8d9d` (pin CP `df93642b4e1ee87760cb24abc7c9c370b9dfe5db` i `Package.swift`, `Package.resolved`, `ci/check_package_releases.py` («policy passed»), paritetsmatrisen og malens README; `GroupPasskeyApprovalTests` leser navn med identitetssuffiks og innledningen i tilstanden). Riggen `sk919` er pinnet på samme revisjon (`Package.swift`, `Package.resolved`; checkout `df93642`).

| Kjøring | Revisjon | Resultat | Logg |
|---|---|---|---|
| CP Linux-porten, Swift 6.1, `ge-filter-full.txt` | CP df93642 | 601 tester, 2 hoppet over, 0 feil; bygg exit 0, test exit 0 | `/home/user/cpwt/ge-gate/test61-full-g3r.log` |
| CP Linux-porten, Swift 6.4, samme filter | CP df93642 | 601 / 2 / 0; exit 0 / 0 | `test64-full-g3r.log` |
| CP hele porten (filter `.`), Swift 6.1 | CP df93642 | 991 / 2 / 0; exit 0 / 0 | `test61-whole-g3r.log` |
| CP hele porten (filter `.`), Swift 6.4 | CP df93642 | 991 / 2 / 0; exit 0 / 0 | `test64-whole-g3r.log` |
| CP tilstandsskriver (`HAVEN_WRITE_ACCEPT_STATES=1`, 6.1) | CP df93642 | 1 test, 0 feil | `test61-accept-states-g3r.log` (kopi i `images/accept/tilstander/`) |
| PY `pytest` (venv med CI-avhengigheter) | PY 74a679a | 571 bestått, 0 feil | – |
| GO `go test -count=1 ./...` og `go vet ./...` | GO a496ff6 | 121 PASS, 1 SKIP (`TestCloudBridgeStagingSmoke`), 0 FAIL; vet rent | – |
| CS-riggen, Swift 6.1 | CS f98c8d9d, CP df93642 | 85 tester, 0 feil | `/home/user/orgrig/g3r-t61.log` |
| CS-riggen, Swift 6.4 (`--scratch-path .build64`) | samme | 85 tester (79 + 6), 0 feil | `/home/user/orgrig/g3r-t64.log` |
| `diff -r` fixturer CP mot PY og mot GO | CP df93642 | ingen forskjell; 224 filer i alle tre | – |
| `skeleton/render-files.js` med ny tekstsjekk, v2 | – | 10 bilder ok | – |
| samme, faktisk | CP df93642 | 10 bilder ok, ingen tekst kuttet | – |
| samme, negativ kontroll (v2 med `did:key` i stedet for et navn) | – | stopper: «past the page edge (583 > 390 px)» på `gruppe-forslag-iphone` | – |

Hoppet over (Swift) = `testWriteInteropFixturesV1` og `testWriteAcceptStates` (begge styrt av miljøvariabler). 599 → 601 (filter) og 989 → 991 (hele): ny `testTheOwnerSurfaceSaysWhatTheApprovedV2Says` og skrivertesten fra `a6cbdfc`. PY 568 → 571: de tre nye fixturene. Nye fixturer: `group.summary-text.role-revoke.one`, `policy-amend.today`, `policy-amend.journal`; endret: `group-labels.v1.json`, `group.contract.json`, `group.definition-validate.host-template.json`, de sju `group.summary-text.*`, `manifest.json`.

Hva som er laget:
- **Innehaver:** navnet fra det gruppa har (eiernes navn i policyen, mottakeroppslaget i loggen, visningsnavnet i beviset), ellers «identitet …xxxx». Aldri `did:key`. I sammendrag for godkjenning står navnet med suffiks («Petter Nielsen (identitet …0006)», label `identity.named`); i journalen uten.
- **Journal:** én rad per vedtak: `journal.genesis(-one-owner)` fra opprettelsen, `journal.role-issued`/`journal.role-revoked` per bevis med hvem som godkjente, `journal.policy-amended` (sammendraget i journalform, uten «Policy vX blir vY.»), `journal.signed` for resten; fra loggen bare forslag som venter (med tittel), avvist, utløpt og feilet.
- **«rolle(r)»** er borte: `summary.role-revoke-one` for én, `summary.role-revoke` sier «{count} roller».
- **Tittel per type policyendring:** `proposal.title.owner-add`, `owner-remove`, `agreement`, med reserve `proposal.title.policy-amend-version`.
- **Trukket rad:** `role.status.revoked-on` («trukket 03.12») og `role.revoked-by` («trukket av …»), dato og godkjenner fra journalen.
- **Rekkefølge:** utstedte roller eldste først (journalens rekkefølge).
- **gi-rolle:** forhåndsvisningen har «Ref. …» (`previewFingerprint`, fingeravtrykket av sammendraget som blir signert, sjekket mot forslagets i testen), gruppens korte navn står i malens tekst, og `recipient.resolved-accepted` når vertens oppslag svarer `invitationAccepted == true` (ny metode på `GroupRecipientResolving`, standard nil).
- **Datoene:** «Policy v1 · siden 01.12» er riktig: policy v1 gjelder fra definisjonens `sealedAt` (2026-12-01T00:00Z), og hvelvet fører opprettelsen på samme tid; testklokka starter 02.12. «Policy v2 · siden 02.12» var en feil: `validFrom` i neste policy er tiden forslaget ble laget. Flaten bruker nå tiden hvelvet signerte policyen (raden `policy.amend` i journalen med policyens hash), og «eier siden» tiden eieren ble lagt til.
- **Mine roller:** `credentials.mine` svarer også med `state` (roller med tittel, status, utsteder, gyldighet; merknad om trukket rolle), fra kodene `my-role.*`. Den ligger i CellBase fordi designet (GRUPPEENTITET-I-CELLBASE-DESIGN) legger innehaverens tilgang der; PLAN.md WP13 nevnte CellScaffold.
- **Signert innhold er uendret:** `payloadSummary` er fortsatt en kode med id-er; endringene er i visningen, med samme bytes i CP, PY og GO (fixturene over).
- **`render-files.js`:** stopper når en synlig tekstnode (ord for ord) går utenfor boksen til et element den ligger i, blir klippet, eller går forbi sidekanten.

**Til Kjetils gjennomgang (ordlyd jeg har funnet på):** norsk i malen for `journal.*`, `proposal.title.owner-add/owner-remove/agreement`, `role.status.revoked-on`, `role.revoked-by`, `recipient.resolved-accepted` og `my-role.*`; engelsk nøytral tekst for alle nye koder; labels `identity.named`, `summary.intro`, `summary.policy.role-granted-from/-today`, `summary.role-revoke-one` (merket `approved` i labelsfila fordi teksten er v2-bildets, men ordlyden for engelsk og for flere roller er min).

Gjenstående forskjeller mot v2 (ACCEPT.md §3, alle «trenger ditt ja»):
1. Setningen «Endrer hvem som bestemmer: Endre policy eller eiere.» i sammendraget og i journalens policy-rad.
2. Policy-raden: «Policy v2: … Godkjent av Kjetil.» mot «…, godkjent av Kjetil».
3. Ventende forslag i journalen: «Forslag: Legg til Petter Nielsen som eier (policy v2)» mot «Forslag: Petter Nielsen som eier».
4. Fullt visningsnavn («Petter Nielsen») mot fornavn («Petter»).
5. Testklokkas datoer, testidentitetenes suffiks og ekte fingeravtrykk (`sjekk.v2.json` krever de oppdiktede).
6. Mine roller: «Brukes av: …» mangler (ingen kilde); ingen celle binder `myRole` ennå.
7. CellScaffold sitt mottakeroppslag (`GroupRecipientDirectoryResolver`) svarer ikke på `invitationAccepted`, så «har akseptert invitasjonen» vises ikke på staging før verten gjør det.

### Etter gjennomgangen av `df93642` (2026-12-04)

Seks funn fra en gjennomgang av rettingene over. Fem er rettet. Ett er en skjelettendring og er lagt i ACCEPT.md §3 som «trenger ditt ja».

Commits (pushet, ikke slått sammen):
- CP `claude/cellbase-group-entity`: `40448e2` (meldingskoder `proposal.title.membership-admit/-revoke`, `recipient.resolved-unnamed(-accepted)`; norsk i fixtur og mal; `group.contract` og `host-template` på nytt), `ea37538` (labels: ett suffiks fra nøkkelen, dato aldri før nå; ny fixtur `policy-amend.after`), `4b8d851` (cellen: navn bare fra vedtak, samme suffiks på skjema og kort, journalrader som sier hvem, titler for medlemskap; nye tester).
- PY `claude/group-entity-parity-a`: `b8bcfe1`. GO `claude/group-entity-parity-a`: `a292e24` (telleren for gruppecaser 124 → 125).
- CS `claude/gruppeentitet-vertskobling`: `c7b908b5` (pin CP `4b8d85149e9716e15d51ff14809a0e071245b489` i `Package.swift`, `Package.resolved`, `ci/check_package_releases.py`, paritetsmatrisen og malens README; norsk for de nye kodene i mal og fixturkopi; ny kontrollsum `5baf1a3d…`), `5e172462` (mottakeroppslaget gir tom etikett i stedet for «Uten navn»; testene leser suffikset fra `did:key`). Riggen `sk919` er pinnet på samme revisjon.

| Kjøring | Revisjon | Resultat | Logg |
|---|---|---|---|
| CP Linux-porten, Swift 6.1, `ge-filter-full.txt` | CP 4b8d851 | 604 tester, 2 hoppet over, 0 feil; bygg exit 0, test exit 0 | `/home/user/cpwt/ge-gate/rev-test61-filtered.log:1423` |
| CP Linux-porten, Swift 6.4, samme filter | CP 4b8d851 | 604 / 2 / 0; exit 0 / 0 | `rev-test64-filtered.log:1422` |
| CP hele porten (filter `.`), Swift 6.1 | CP 4b8d851 | 994 / 2 / 0; exit 0 / 0 | `rev-test61-all.log:2558` |
| CP hele porten (filter `.`), Swift 6.4 | CP 4b8d851 | 994 / 2 / 0; exit 0 / 0 | `rev-test64-all.log:2557` |
| CP tilstandsskriver (`HAVEN_WRITE_ACCEPT_STATES=1`, 6.1) | CP 4b8d851 | 1 test, 0 feil | `test61-accept-states-rev.log` (kopi i `images/accept/tilstander/test61-accept-states.log`) |
| PY `pytest` (scratch-venv med CI-avhengigheter) | PY b8bcfe1 | 572 bestått, 0 feil | – |
| GO `go test -count=1 ./...` og `go vet ./...` | GO a292e24 | 121 PASS, 1 SKIP, 0 FAIL; vet rent | – |
| CS-riggen, Swift 6.1 | CS 5e172462, CP 4b8d851 | 85 tester, 0 feil | `/home/user/orgrig/rev-t61.log` |
| CS-riggen, Swift 6.4 (`--scratch-path .build64`) | samme | 85 tester (79 + 6), 0 feil | `/home/user/orgrig/rev-t64.log` |
| `diff -r` fixturer CP mot PY og mot GO | CP 4b8d851 | ingen forskjell; 225 filer i alle tre | – |
| `render-files.js`, faktisk | CP 4b8d851 | 10 bilder ok, ingen tekst kuttet; varsel: «03.12 09:11» brytes på 2 linjer i `gruppe-eier-fylt-laptop` | – |
| samme, v2 | – | 10 bilder ok, ingen varsel | – |
| `check-text.js` mot `sjekk.v2.json` | CP 4b8d851 | som før: min-rolle ok; mangler bare «Policy v1 blir v2. Ref. 7f3a·c2.», «trukket 19.11», «Ref. 2b9e·41.» (alle «trenger ditt ja») | `images/accept/tilstander/sjekk-v2-mot-faktisk.json` |

601 → 604 tester i filteret og 991 → 994 i hele porten: tre nye tester i `GroupEntityCellSurfaceTests`. PY 571 → 572 og GO 124 → 125 gruppecaser: fixturen `group.summary-text.policy-amend.after`. Endrede fixturer: `group.contract`, `group.definition-validate.host-template`, `group.summary-text.policy-amend`, `-today`, `-journal` (bare suffiksene), `manifest.json`. Signert innhold er uendret: `payloadSummary` og hashene er de samme; bare visningen endres, likt i tre språk.

Funn og hva som er gjort:
1. **Suffikset skiftet mellom skjema og godkjenning.** Policy-sammendrag viste uuid-suffiks, rolle-sammendrag DID-suffiks, og mottakerlinja i Gi rolle uuid-suffiks. Nå er suffikset alltid de fire siste tegnene i nøkkelens `did:key` (`GroupLabels.identitySuffix`); et sammendrag som nevner folk ved uuid, slår opp nøkkelen i policyens medlemmer (`identityKeys`), likt i CP, PY og GO. Testen `testTheRecipientLineAndThePendingSummaryShowTheSameIdentitySuffix` sjekker at mottakerlinja og det ventende kortet har samme suffiks, og at det er DID-suffikset. Rolle-fixturene var allerede DID-baserte og er uendret; i policy-fixturene er Alice nå «…zUHb», som i rolle-fixturen.
2. **Navn fra forslag ingen vedtok.** `knownNames` tar nå navn bare fra policyen (i kraft, så foreslått) og fra mottakeren i forslag hvelvet har signert; senere vedtak går foran tidligere, og policyen går foran alt. Et forslags eget sammendrag bruker fortsatt sin egen mottaker, så godkjenneren ser hvem som foreslås. Testen `testANameFromAProposalTheOwnersTurnedDownNamesNobody`: et avvist forslag med et påfunnet navn gir ikke navnet til den senere rollen. Ordlyden i ACCEPT.md er rettet: beviset har ikke noe visningsnavn. Navnet i et signert forslag kan fortsatt være det eieren skrev ved `subject`-veien; det er det godkjenneren så og godkjente, men det er ikke signert. Jeg har ikke fjernet det, fordi skriver-scenarioet og flere tester gir roller den veien.
3. **«fra 02.12» på kortet dagen etter.** Datoen er nå den seneste av `validFrom` og tiden kortet leses, i CP, PY og GO. Ny fixtur der `now` er etter `validFrom`, og en celletest som leser kortet 20 timer senere og får «fra i dag».
4. **Journalrader uten innhold.** Rader for usignerte forslag der tittelen ikke har verdier, bruker sammendraget i journalform, så et avvist rolleforslag sier hvilken rolle til hvem. `membership.admit/revoke` har egne titler. Godkjenninger på forslag som venter, står fortsatt ikke i journalen (som v2; lagt i ACCEPT som «trenger ditt ja»).
5. **Tidspunkt som brytes på laptop.** Ikke rettet: det er en skjelettendring (G1-GUI). Lagt i ACCEPT.md §3 som «trenger ditt ja». `render-files.js` varsler nå om det (stopper ikke).
6. **«Uten navn» fra verten.** Cellen bruker aldri vertens etikett som navn, bare `displayName` i beskrivelsen. Uten navn sier mottakerlinja «identitet …xxxx» (`recipient.resolved-unnamed`, med `identity.short` som reserve) og forhåndsvisningen sier `identity.short`. CellScaffold-oppslaget gir tom etikett.

**Til Kjetils gjennomgang (ny ordlyd):** «Ta opp medlem», «Fjern medlem», «identitet …{suffix}» og «identitet …{suffix}, har akseptert invitasjonen» i malen; engelsk nøytral tekst for de samme kodene.
