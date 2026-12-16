# Tillegg til planen: iterasjon 6, rolle som node

Dato 2026-12-03. Status: **kandidat, G2 godkjent 2026-12-03.** G1 for iterasjon 6 ble godkjent 2026-12-03 15:54Z («6. ja 7. ja 8. rollenavn i rollekatalogen 9. ja 10. i en egen medlemskapscelle 11. ja G1 godkjent.»). Ingen kode endres før G2.

Grunnlag: `ROLLE-SOM-NODE.md` (a til i), FORMAALSSPEC §1 (radene merket iterasjon 6), §3, §5 og §6 svar 6 til 11.

## Hva svarene betyr for koden

| Spm. | Svar | Følge i koden |
|---|---|---|
| 6 | ja | `GovernancePolicy` får `ownerRoleID` og `memberRoleID`. Begge går inn i policy-hashen og endres bare med `policy.amend`. Ingen kode finner eier eller medlem ved ordet. |
| 7 | ja | Rolle-, regel- og mal-id-er som en gruppe eller en mal lager, er ASCII `[a-z0-9-]` med fast lengde, uten mening. Alt annet avvises likt i Swift, Python og Go. Malene har faste id-er. Regel-id-er er unike i en policy. |
| 8 | rollenavn i rollekatalogen | Rollenavn per språk i rollekatalogen (eierstyrt, samme form som `Term.labels`), unike per språk. Navn på handlinger og maler følger med CellBase. Det som signeres (`payloadSummary`) er språknøytralt: meldingskode med id-er. Navnet settes inn ved visning, i godkjennerens språk, med fingeravtrykk av id-ene. |
| 9 | ja | Oppslag fra kontekst bygges, etter første ekte genesis. |
| 10 | i en egen medlemskapscelle | Moderatorer tar opp medlemmer i en egen celle med egen Agreement-mal. Gruppecellen er fortsatt bare for eiere. |
| 11 | ja | Handlingsklassene (`role.issue`, `policy.amend`, `membership.admit` og de andre), meldingskoder, `admittedVia`-verdier og term-id-er beholder lesbare koder. Flatene viser alltid et lokalisert navn. |

## Kort om repoene

| Forkortelse | Sti | Gren og hode 3.12 |
|---|---|---|
| CP | `/home/user/cpwt/group-entity` | `claude/cellbase-group-entity`, 724302e |
| CB | CP/`Sources/CellBase` | |
| ORG | CB/`Organization` | |
| GE | CB/`Organization/GroupEntity` | |
| HC | CP/`commons/schemas/haven.core/Sources/HavenCoreSchemas` | |
| FX | CP/`fixtures/interop/v1` (177 filer) | |
| PY | `/home/user/pycellprotocol` | `claude/group-entity-parity-a`, e7492e3 |
| GO | `/home/user/gocellprotocol` | `claude/group-entity-parity-a`, 5d02d2d |
| CS | `/home/user/cswt/group-host` | `claude/gruppeentitet-vertskobling`, 766a742c |
| M527 | `/home/user/cellscaffold`, lokal ref `pr527` | `claude/dimy-modeller-studentrolle`, 866d549e |

Alle stier under er sjekket i repoene 3.12. Nye filer er merket «ny».

## Utførere

- **Claude (sky, Linux):** CellBase med Docker `swift:6.1-noble` og Swift 6.4, Python, Go, CellScaffold-suitene som bygger i riggen, dokumenter, bilder.
- **Mac (Claude i et vindu Kjetil åpner):** Kjetil åpner vinduet på Mac-en; Claude kjører der. Binding og CellApple mot kandidaten, full CellScaffold-app, `test.ge.approve-binding`. Ett vindu for I6-1 til I6-9, etter at alt i Linux er grønt. I6-10 kommer senere og får et eget Mac-vindu.
- **Codex:** bare der koden ligger hos Codex (Palazzo House, hvis det finnes House-kode). Får en overlevering, ikke en ordre.
- **Kjetil:** G2, G1-GUI v2, svar om SSH, lesing av noder i I6-8, fletting. Claude fletter aldri og tagger aldri.
- **Deploy:** Claude deployer aldri. Deploy er en forespørsel til HAVEN-Deploy som Kjetil godkjenner.

## Arbeidspakker i rekkefølge

I6-1 til I6-5 er én endring i tre språk og må lande sammen, før første ekte genesis. I6-6 og I6-7 følger rett etter. I6-8 er porten før fletting. I6-10 kommer etter første ekte genesis.

### I6-0 Grunnlinje

- **purposeRef:** ingen (grunnlinje).
- **Hva:** kjør dagens tester før endring og før tallene: CP Linux med Swift 6.1 og 6.4 (sist 933 grønne), PY `pytest`, GO `go test ./...` (96 av 96 gruppetilfeller), CS `GroupEntityWebHostTests`. Skriv ned at PY har 177 fixturfiler og GO 168. Forskjellen er forklart: GO `interop/testdata/v1/` mangler nøyaktig de ni medlemskapsfilene `org.bundle.membership-admit.moderator`, `org.bundle.role-issue.moderator`, `org.membership.{access-matrix,moderator,national-id,pseudonym-vectors,tampered}`, `org.policy.moderated` og `org.status.membership-revoked`. PY har alle 177, men åtte av dem har annet innhold enn FX, blant annet `group.contract.json` og `manifest.json`. Begge rettes i I6-5.
- **Utfører:** Claude (Linux).
- **Tester:** ingen nye. Tall som «forventet ≈ N (kilde, dato)».
- **Artefakt:** TESTRESULT.md#iterasjon6-grunnlinje.

### I6-1 Rolle som node: id-format, eier og medlem i policyen

- **purposeRef:** `role-node` (ny); endrer `owners` og `roles`.
- **Hva:**
  1. Én validator for id-er: ASCII `[a-z0-9-]` med fast lengde, én konstant i CB som Py og Go kopierer. Brukes for rolle-id i katalogen, policyroller, regel-id, `amendmentRuleID` og mal-id. Ingen trimming før sjekk.
  2. `GovernancePolicy` får `ownerRoleID` og `memberRoleID`, inne i hashen. `GovernancePolicy` har ingen rolleliste; roller finnes bare i `members[].roles` og i `RoleCount`. Policyvalideringen er derfor:
     - `ownerRoleID` er påkrevd, har formatet fra punkt 1, holdes av minst ett medlem i `members`, og kreves (`RoleCount`) i regelen `amendmentRuleID` peker på.
     - `memberRoleID` er påkrevd bare når en regel dekker `membership.*`. Da har den formatet fra punkt 1, er ulik `ownerRoleID` og ulik hver rolle som står i en `RoleCount` i en regel (medlemsrollen holdes av beviseiere, ikke av policymedlemmer, og gir aldri godkjenningsrett). Uten en slik regel er feltet valgfritt; står det likevel, gjelder de samme kravene.
     - Rolle-id-er i policyen trenger ikke finnes i katalogen (katalogen er utenfor hashen); flaten viser plassholderen fra I6-3 punkt 5 hvis merkelapp mangler.
     Fixtures: eieroppsett uten moderator og uten `memberRoleID` (`soleProprietorship`) godtas; `memberRoleID` lik `ownerRoleID` avvises; `memberRoleID` som står i en `RoleCount` avvises; `ownerRoleID` som ingen holder avvises; `ownerRoleID` som amendment-regelen ikke krever avvises; medlemskapsregel uten `memberRoleID` avvises.
  3. Ingen strengsammenligning med `owner`, `moderator`, `member` eller `student`: `policy.owners` bruker `ownerRoleID`; hvelvet krever `credential.role == policy.memberRoleID` for `membership.admit` og `!=` for `role.issue`, også ved gjenoppretting; `unsigned()` med `admittedVia` sjekker mot policyens `memberRoleID`. `admittedVia` = `moderator` står som protokollkode (spm. 11).
  4. `isOwner`, `storedOwner`, tilstand og sammendrag bruker `ownerRoleID`.
  5. Katalogens rolle-id-er og Informasjonssystemers roller får id-er uten mening; Student, Forsker og Veileder blir merkelapper (I6-3).
  6. Ingen faste rolle-id-er i koden. Malbyggerne i `OwnershipAgreement` og `soleProprietorship` (ORG/`GovernancePolicy.swift:194`) tar eierrolle-id, moderatorrolle-id og `memberRoleID` som parametre, fra definisjonen eller katalogen. Fjernes som rolle-id-er: Swift `OrganizationRole.owner` og `.moderator` (ORG/`GovernancePolicy.swift:31`, `:38`, brukt i ORG/`OwnershipAgreement.swift:134-185`) og `OrganizationRoleCredential.memberRole` (ORG/`OrganizationRoles.swift:39`, brukt i `unsigned()` :78 og i hvelvet ORG/`OrganizationVault.swift:512`); PY `OWNER`, `MODERATOR` og `MEMBER_ROLE` (`organization.py:69`, `:70`, `:739`); GO `RoleOwner`, `RoleModerator` og `RoleMember` (`organization.go:45`, `:46`, `:60`). De andre faste rollene i `OrganizationRole` (`chair`, `boardMember`, `ceo`, `procurist`) brukes ikke av gruppeentiteten og vurderes i G2; de går ikke inn i noen gruppemal.
  7. `trust.list`: ved oppføring slås rolle-id-en opp i gruppas katalog; den som fører opp skriver aldri ordet. En oppføring med merkelapp feiler, med id godtas. Flyttet hit fra I6-7, fordi test.ge.ids-before-genesis i I6-5 krever den.
- **Filer:** ORG/`GovernancePolicy.swift`, ORG/`OwnershipAgreement.swift`, ORG/`OrganizationRoles.swift`, ORG/`OrganizationVault.swift`, ORG/`OrganizationGenesis.swift`, ORG/`GroupMembership.swift`, GE/`GroupDefinition.swift`, GE/`GroupRoleCondition.swift`, GE/`GroupEntityCell.swift`, GE/`GroupEntityCell+Proposals.swift`, GE/`GroupEntityCell+Catalogue.swift`, GE/`GroupEntityCell+State.swift`, GE/`GroupEntityHost+Directory.swift` og GE/`GroupDirectoryCell+Access.swift` (`trust.list`), ny CB/`Organization/GroupIdentifier.swift` (validator og lengde). Tester: `GroupEntity/GroupTrustListingTests.swift`, CP/`Tests/CellBaseTests/GovernancePolicyEvaluatorTests.swift`, `OrganizationVaultTests.swift`, `OrganizationVaultRestoreTests.swift`, `GroupMembershipTests.swift`, `GroupEntity/GroupDefinitionTests.swift`, `GroupEntity/GroupEntityCellTests.swift`, ny `GroupEntity/GroupRoleNodeTests.swift`.
- **Utfører:** Claude (Linux).
- **Tester som skal bli grønne:** test.ge.role-node (Swift-delen: id-format, policyvalideringen i punkt 2 med fixturene der, bytte av merkelapp gir samme verdikt og hash, tilfeldige id-er for eier, moderator og medlem gir samme verdikter, eier følger `ownerRoleID`, grep etter `"owner"`, `"moderator"` og `"member"` som rolle-id i CB gir 0 treff, medlemsbevis-PDD-ens test.mod.scope-negative), test.ge.owners-rules, test.ge.role-vc-fixture (Swift-delen).
- **Artefakt:** TESTRESULT.md#role-node.

### I6-2 Kvorum per tilgang og eierskapsmaler

- **purposeRef:** `quorum-per-access` (ny); endrer `ownership-agreement`.
- **Hva:**
  1. Malene (`roles-one-governance-all` og de tre andre) og `soleProprietorship` får faste mal-id-er og regel-id-er uten mening i formatet fra I6-1. Rolle-id-ene er ikke faste: malbyggerne tar eier-, moderator- og medlemsrolle-id som parametre (I6-1 punkt 6), og malen setter `ownerRoleID` og `memberRoleID` fra dem.
  2. Policyvalideringen avviser to like regel-id-er.
  3. En policyendring evalueres direkte mot regelen `amendmentRuleID` peker på, ikke mot første regel som dekker `policy.amend`.
  4. `rule(for:)` gir alle regler som dekker handlingsklassen, med samme filter som evaluatoren. Flaten bygger kravteksten fra handlingsklassen og rollenes merkelapper, ikke fra regel-id. Kravet for `membership.admit` viser moderator-klausulen.
  5. `nextPolicy` beholder moderatorer, medlemskapsregel og `memberRoleID` ved eierendring (i dag fjernes de).
  6. Evaluatoren endres ikke.
- **Filer:** ORG/`OwnershipAgreement.swift`, ORG/`GovernancePolicy.swift`, ORG/`OrganizationGenesis.swift`, GE/`GroupEntityCell+State.swift`, GE/`GroupEntityCell+Proposals.swift`, GE/`GroupDefinition.swift` (mal-id i definisjonen). Tester: `GovernancePolicyEvaluatorTests.swift`, `OrganizationGenesisTests.swift`, `GroupEntity/GroupEntityCellProposalTests.swift`, `GroupEntity/GroupEntityCellSurfaceTests.swift`, ny `GroupEntity/GroupQuorumPerAccessTests.swift`.
- **Utfører:** Claude (Linux).
- **Tester:** test.ge.quorum-per-access (Swift-delen), test.ge.ownership-templates, test.ge.policy-chain (skal fortsatt være grønn), ny regresjon: eierendring i en gruppe med moderator beholder moderatoren.
- **Artefakt:** TESTRESULT.md#quorum.

### I6-3 Lokaliserte merkelapper og språknøytralt sammendrag

- **purposeRef:** `localized-labels` (ny); endrer `approve`.
- **Hva:**
  1. `GroupRole.label: String` blir `labels: [språk: String]` i katalogen. Merkelapper må være unike per språk i en katalog. Katalogen er fortsatt gruppetilstand utenfor policy-hashen (beslutning 6).
  2. Navn på handlingsklasser og maler følger med CellBase som data per språk (nb-NO og en-US), ikke som setninger i Swift-kode. Lastemåten er bestemt nå, før I6-5, så Mac-sjekken ikke kan tvinge fram en ny runde: kilden er FX/`group-labels.v1.json`. CellBase får den som en generert Swift-fil med JSON-en som strengliteral (ny GE/`GroupLabelsData.swift`, laget av et lite skript fra FX-fila), og en test sjekker at literalen er byte-lik FX-fila. Ingen SwiftPM-ressurs og ingen `resources:` på CellBase-målet, så Binding bygger som før. Python og Go kopierer FX-fila. Formatet gjenbruker konvolutten fra `haven.localization-catalog.v1` (brukt i CB/`Skeleton/SkeletonLocalization.swift` og `fixtures/localization/`) hvis den kan bære nøkler per handlingsklasse og mal; ellers begrunnes et eget format i G2.
  3. Gruppas meldingstabell (nodeoperatøren) kan ikke endre det en godkjenner ser: kodene `rule.*` og `agreement.template.*` tas ut av tabellen og av definisjonsvalideringen (GE/`GroupMessages.swift:20-23`, oppslaget `"agreement.template." + templateID` på :204-206). Kravtekst kommer fra handlingsklassens navn, og malnavn slås opp i `group-labels.v1.json` med mal-id-en. «Meldingskoder (`agreement.template.*`, `rule.*`)» i svar 11 betyr fra nå nøkler i CellBase-dataene, ikke oppføringer i operatørens tabell.
  4. `LocalizationDefaults.resolveText` sorterer nøklene før normalisering, slik at utfallet er deterministisk. Endringen er i felles HavenCoreSchemas og treffer også TaxonomyResolver (`TaxonomyResolver.swift:407`); den gjelder bare rekkefølgen, ikke hvilke språk som velges. TaxonomyResolver- og haven.core-testene står på regresjonslista i I6-9.
  5. Regel for manglende merkelapp: følg reserverekkefølgen; mangler alle språk, vis nøytral plassholder («ukjent rolle» fra CellBase-dataene) med kort fingeravtrykk av id-en, og rapporter hullet. Påvirker aldri en beslutning. Rå id vises aldri som navn.
  6. `payloadSummary` blir språknøytral: meldingskode med id-er og argumenter, for rolleutstedelse, statusliste ved tilbaketrekking, statusliste ved opprettelse (`genesisSummary`) og policyendring. Sammendraget for policyendring får koder for eiere, moderatorer, medlemskapsregel, `amendmentRuleID`, `ownerRoleID`, `memberRoleID`, mal-id og rolle-id-er. Hvelvet regner det ut på nytt som før.
  7. En visningsfunksjon i CellBase gjør sammendraget om til tekst i godkjennerens språk, med fingeravtrykk.
  8. Flatene som viser rå id i dag, viser merkelapp: utstedt rolle, åpen katalog, forhåndsvisning av ny rolle, katalogsammendraget.
- **Filer:** GE/`GroupDefinition.swift`, GE/`GroupEntityCell+Catalogue.swift`, GE/`GroupMessages.swift`, GE/`GroupEntityCell+State.swift`, GE/`GroupEntityCell+Proposals.swift`, GE/`GroupSurfaceConfiguration.swift`, ORG/`OrganizationApproval.swift`, ORG/`OrganizationRoles.swift`, ORG/`OrganizationVault.swift`, ORG/`OrganizationGenesis.swift`, HC/`LocalizationContracts.swift`, ny FX/`group-labels.v1.json`, ny GE/`GroupLabelsData.swift` (generert literal) og skriptet som lager den, ny GE/`GroupLabels.swift` (oppslag og plassholder), ny ORG/`OrganizationSummaryCode.swift`. testfixturen `Tests/CellBaseTests/GroupEntity/Fixtures/group-definition.informasjonssystemer.json` (har `rule.membership` «medlemskap» og de andre `rule.*`). Tester: `GroupEntity/GroupMessageTableTests.swift` (:71-86 og :100-101 forventer `roller`, `styring`, `medlemskap` og «Regel «roller»»; skrives om), `GroupEntity/GroupEntityCellCatalogueTests.swift`, `GroupEntity/GroupSurfaceConfigurationTests.swift`, `GroupEntity/GroupPasskeyApprovalTests.swift`, `OrganizationVaultTests.swift`, ny `GroupEntity/GroupLocalizedLabelsTests.swift`.
- **Utfører:** Claude (Linux). Binding bygger på Mac i I6-9 som før; lastemåten krever ingen egen Mac-sjekk.
- **Tester:** test.ge.localized-labels (Swift-delen, inkludert skann av flatesvar etter rå id og grep etter norske setninger i CB-kode), test.ge.approve-web (samme bundle-format, nytt sammendrag), suksesssignalene i `approve`: en policyendring som bare legger til en moderator gir et sammendrag som ikke er tomt; samme forslag på nb-NO og en-US har samme proposalHash; et endret malnavn i operatørens tabell endrer ikke det godkjenneren ser.
- **Bilder:** v2-bildene (`images/*-v2.png`, rendret 3.12 med `skeleton/render-files.js`, se `images/README.md`) er laget. Kjetil ser dem som G1-GUI v2 før I6-6. Endres kravtekst eller sammendrag i I6-3, rendrer Claude bildene på nytt med samme kommando før G1-GUI.
- **Artefakt:** TESTRESULT.md#localized-labels.

### I6-4 Egen medlemskapscelle for moderatorer

- **purposeRef:** `access-in-agreement` (ny).
- **Hva:**
  1. Ny celle i CellBase med egen Agreement-mal. Malen gir bare nøklene for å foreslå, godkjenne og avvise `membership.admit` og `membership.revoke`, og lesing av egne ventende forslag. Vilkåret er «medlem av policyen med en rolle som en regel for `membership.*` nevner».
  2. Signeringsregelen i hvelvet avgjør handlingen som før. Cellen sender forslag og godkjenninger til samme hvelv og samme forslagslogg som gruppecellen.
  3. Gruppecellens mal og innslipp endres ikke: bare eiere.
  4. I begge celler byttes `storedOwner` ut med «medlem av policyen med en rolle i en regel som dekker forslagets handlingsklasse».
  5. Verten registrerer cellen per gruppe, med egen eieridentitet som gruppecellen (beslutning 2).
  6. Kontrakt med positive og negative fixtures.
  7. En flate for moderatoren er nytt utseende. Den bygges ikke før G1-GUI for den er godkjent; cellen og testene kommer først.
- **Filer:** ny GE/`GroupMembershipCell.swift`, GE/`GroupEntityContract.swift`, GE/`GroupEntityHost+Start.swift`, GE/`GroupResolverTable.swift`, GE/`GroupEntityCell+Proposals.swift`, GE/`GroupProposalLog.swift`, ny FX/`group.membership-contract.json`. Tester: ny `GroupEntity/GroupMembershipCellTests.swift`, `GroupEntity/GroupEntityAuthNegativeTests.swift`, `GroupEntity/GroupEntityContractFixtureTests.swift`, `GroupEntity/GroupHostStartTests.swift`, `GroupEntity/GroupHostRestartTests.swift`.
- **Utfører:** Claude (Linux).
- **Tester:** test.ge.access-in-agreement (moderator slipper inn i medlemskapscellen og ikke i gruppecellen; fremmed nektes; ingen tilgang utenom vilkår og eierbeviset; tilgangslista en rolle viser er lik grants i Agreementene som godtar den, sjekket direkte mot `advertise().contractTemplate` for gruppecellen og medlemskapscellen, uten oppslaget i I6-10), test.cell.auth-negative, test.cell.contract-fixtures, test.mod.scope-negative fra medlemsbevis-PDD-en.
- **Artefakt:** TESTRESULT.md#access-in-agreement, kontrakt i `contract/`.

### I6-5 Fixtures på nytt og samme bytes i Python og Go

- **purposeRef:** `ids-before-genesis` (ny); fullfører paritetsdelen av `role-node`, `quorum-per-access` og `localized-labels`.
- **Hva:**
  1. Lag FX på nytt fra Swift (`HAVEN_WRITE_INTEROP_FIXTURES=1`, `InteropFixturesV1Tests.swift`): alle `org.*` og `group.*` som endres (`org.policy.*`, `org.approval.*`, `org.bundle.*`, `org.proposal.*`, `org.genesis.*`, `org.role.*`, `org.membership.*`, `org.status.*`, tilgangsmatrisene, `group.seal-hash`, `group.definition-hash`, `group.catalogue-wire.{open,closed}`, `group.role-condition.*`, `group.definition-validate.*`). Nye: id med ikke-ASCII (avvises), duplikat regel-id, duplikat merkelapp per språk, policyendring med to regler for `policy.amend`, sammendragskoder, group-host-malen som definisjonsfil, `group-labels.v1.json`.
  2. PY og GO kopierer hele FX på nytt. Sjekken er byte-likhet for hele mappa: `diff -r` mellom FX og PY `tests/fixtures/interop/v1/`, og mellom FX og GO `interop/testdata/v1/`, gir ingen forskjell. Det retter de ni manglende filene i GO og de åtte avvikende i PY (I6-0).
  3. Bruddet `medlemskap` mot `membership`: `MEMBERSHIP_RULE_ID` (PY `src/cellprotocol/interop/organization.py:194`) og `MembershipRuleID` (GO `interop/organization.go:55`) går bort sammen med `RolesRuleID` og `GovernanceRuleID`; regel-id-ene leses fra malene.
  4. Omdøpings-shimmene fjernes: PY `tests/test_interop_organization.py` (omdøpingen rundt :349) og forventningene `met:medlemskap:*` (:398, :403); GO `interop/group_membership_test.go` (`decisionFourRuleIDs`, :21 til :39, :136) og `interop/group_test.go:512`.
  5. `ownerRoleID`, `memberRoleID`, id-validatoren, unike regel-id-er, sjekk mot `amendmentRuleID`, katalog med merkelapper per språk, sammendragskoder og plassholderregelen portes.
  6. `resolveText` portes med sorterte nøkler (ny PY `src/cellprotocol/interop/localization.py`, ny GO `interop/localization.go`).
  7. Meldingstabellene i PY og GO slutter å avvise en hel definisjon for en ukjent `rule.*`- eller `agreement.template.*`-kode på samme måte som Swift etter I6-3, slik at group-host-malen dekodes i alle tre.
  8. Faste rolle-id-er fjernes i PY (`OWNER`, `MODERATOR`, `MEMBER_ROLE`) og GO (`RoleOwner`, `RoleModerator`, `RoleMember`), som i I6-1 punkt 6. Nytt tilfelle i begge: maler bygget med tilfeldige rolle-id-er for eier, moderator og medlem gir samme verdikter som Swift-fixturen.
  9. Medlemskapscellen: ny FX/`group.membership-contract.json` og verdiktene for vilkåret i medlemskapscellen (I6-4) portes og testes i PY og GO.
- **Filer:** FX (alle over); CP `Tests/CellBaseTests/InteropFixturesV1Tests.swift`, `InteropFixturesV1OrganizationCases.swift`, `InteropFixturesV1MembershipCases.swift`, `InteropFixturesV1GroupCases.swift`; PY `src/cellprotocol/interop/organization.py`, `group.py`, `tests/fixtures/interop/v1/`, `tests/test_interop_organization.py`, `tests/test_interop_group.py`, `tests/test_interop_fixtures.py`; GO `interop/organization.go`, `group_definition.go`, `group_messages.go`, `group_contract.go`, `group_membership.go`, `interop/testdata/v1/`, `organization_test.go`, `group_test.go`, `group_membership_test.go`, `fixtures_test.go`.
- **Utfører:** Claude (Linux).
- **Tester:** test.ge.ids-before-genesis (byte-likt i tre språk med `diff -r`; grep etter `decisionFourRuleIDs`, `medlemskap`, `roller` og `styring` som id i CP-, PY- og GO-testene gir 0 treff; malen dekodes i pytest og go test), Py- og Go-kolonnene i test.ge.access-in-agreement (`group.membership-contract.json` og vilkårsverdiktene), Py- og Go-kolonnene i test.ge.role-node, test.ge.quorum-per-access, test.ge.localized-labels, test.ge.owners-rules, test.ge.ownership-templates, test.ge.role-vc-fixture, test.ge.genesis, test.ge.condition-interop.
- **Artefakt:** TESTRESULT.md#ids-before-genesis med antall fixturfiler og tester per språk.

### I6-6 CellScaffold: definisjonsmal, flater, godkjenning, pin

- **purposeRef:** `localized-labels`, `approve`, `role-node` (endringer i vertsappen).
- **Forutsetning:** I6-1 til I6-5 grønne på Linux. Eierbildene, gi-rolle-bildene og Mine roller v2 (rendret av Claude, se I6-3 «Bilder») er sett av Kjetil (G1-GUI v2) før flatene endres.
- **Hva:**
  1. Definisjonsmalen for Informasjonssystemer: rolle-id-er uten mening, merkelapper per språk i katalogen (i dag blandet språk, for eksempel «Forsker (researcher)»), `rule.*`-tekstene ut, mal-id uten mening.
  2. Flatene etter `GroupSurfaceConfiguration` og skjelettene viser merkelapper og kravtekst fra handlingsklassen. Skjelettene i PDD-mappen (`skeleton/gruppe.v1.json`, `gi-rolle.v1.json`) får v2 med samme struktur og nye tekster.
  3. Godkjenningsseremonien viser det språknøytrale sammendraget som tekst i godkjennerens språk, med fingeravtrykk, og setter rollen godkjenneren faktisk har (i dag alltid `.owner`, `GroupApprovalCeremony.swift:160`).
  4. Pin flyttes til CP-revisjonen med I6-1 til I6-5, på alle steder `git grep 724302e` viser: `Package.swift`, `Package.resolved`, `ci/check_package_releases.py`, `Tests/fixtures/SkeletonElementParityMatrix.v1.json`, `Deployment/config/group-entity/README.md`, `Sources/App/Support/GroupEntityHostWiring.swift`, `Sources/App/Support/GroupEntityNameMapping.swift`, `Tests/GroupEntityWebHostTests/InformasjonssystemerDefinitionTemplateTests.swift` (treffet i `ScaffoldOrchestratorCell.swift` sjekkes; det er trolig ikke pinnen).
- **Filer:** CS `Deployment/config/group-entity/informasjonssystemer.group.json.template`, `Deployment/config/group-entity/README.md`, `Sources/GroupEntityWebHost/GroupApprovalCeremony.swift`, `Sources/GroupEntityWebHost/GroupEntityConfiguration.swift`, `Sources/App/Support/GroupEntityHostWiring.swift`, pin-filene over; tester `Tests/GroupEntityWebHostTests/InformasjonssystemerDefinitionTemplateTests.swift`, `GroupPasskeyApprovalTests.swift`, `GroupEntityConfigurationTests.swift`; PDD-mappen `skeleton/*.v2.json`.
- **Utfører:** Claude (Linux for `GroupEntityWebHostTests`); full app på Mac i I6-9.
- **Tester:** test.ge.approve-web, test.ge.localized-labels (flateskann i CS), test.skeleton.no-unreachable-elements, test.skeleton.purpose-actions-reachable, test.gui.parity mot v2-bildene etter G1-GUI.
- **Artefakt:** TESTRESULT.md#approve, ACCEPT.md#parity.

### I6-7 Forbrukere

- **purposeRef:** `ids-before-genesis`, `role-node`; knyttet til `consumers`.
- **Hva:**
  1. **Mistral #527 (M527):** `StudentRoleEligibility` slutter å matche ordet `student` (`static let role = "student"`, :20). Rolle-id-en kommer fra én kilde: oppslag i gruppas katalog for konteksten `informasjonssystemer.student` (:19). En verdi i oppsettet er bare en overstyring i tester. Er begge satt og ulike, gis ingen tilgang, og diagnosen sier at oppsett og katalog er uenige. Id-en brukes i `ProvedClaimCondition` og i `trustPolicy.claimSchema.expectedValue`. Diagnosen for «status ukjent» bruker samme id. Test: en id uten mening fra katalogen gir tilgang; ordet `student` som id gir ikke tilgang når katalogen sier noe annet; ulik id i oppsett og katalog gir ingen tilgang og riktig diagnose.
  2. **`trust.list`:** koden og testen ligger i I6-1 punkt 7. Her står bare steget etter deploy: alle oppføringer på alle noder, House inkludert, føres opp på nytt. Det er et eget steg i forespørselen til HAVEN-Deploy, som Kjetil godkjenner.
  3. **Medlemsbevis:** grenene `claude/medlemsbevis-gruppe` i CP, PY og GO er flettet (CellProtocol #120, Py #6, Go #39). I CellScaffold finnes `claude/medlemsbevis-gruppe-eid` (03459628, gruppepseudonym i eID). Den er sjekket 3.12: diffen mot `origin/main` rører bare `EIDAuthenticationProvider.swift`, `EIDConfiguration.swift`, `EIDGroupPseudonymTests.swift` og `ci/test-filter.txt`, og har 0 treff på `role` og `rule`. Den berøres ikke, men tas med i grep-en ved fletting. Endringen treffer koden der gjennom I6-1 og I6-5. Medlemsbevis-PDD-en (`/mnt/project-files/masterhaven26/pdd-medlemsbevis/`) får en dato-linje om at `memberRoleID` holder test.mod.scope-negative, og at rollen `member` ikke lenger er et fast ord.
  4. **Palazzo House:** kort notat til House-tråden om at rolle-id-er nå er uten mening og skal leses fra oppsett eller katalog (kontraktssvaret 1.12 tåler det). Om det finnes House-kode, er ikke verifisert; finnes den, tar Codex endringen.
- **Filer:** M527 `Sources/App/Services/StudentRoleEligibility.swift`, `Tests/AppTests/StudentRoleEligibilityTests.swift`; CP-filene over; notatfiler i `/mnt/project-files/masterhaven26/`.
- **Utfører:** Claude (Linux) for M527 og CP; Mac for M527 i full app; Codex for House-kode hvis den finnes.
- **Tester:** test.ge.consumers-linked, test.ge.generic-consumer (skal fortsatt være grønn), StudentRoleEligibilityTests.
- **Artefakt:** ACCEPT.md#consumers, lenker i STATUS.md.

### I6-8 Port: ingen ekte genesis på noen node

- **purposeRef:** `ids-before-genesis`.
- **Hva:** Før noe av I6-1 til I6-7 flettes, dokumenteres at ingen ekte genesis finnes. Hasher og id-er endres for alle maler, så en ekte gruppe ville stå med en policy som ikke lenger kan leses.
- **Slik sjekkes det.** Hver node får sin rad i TESTRESULT.md#ingen-ekte-genesis med kilde og dato. Kjetils lesing er påkrevd, ikke en reserve: revisjonen alene viser bare at koden mangler, ikke at katalog og ledger er tomme, og suksesssignalet krever at de er lest.

| Node | Sjekk | Hvem | Kilde |
|---|---|---|---|
| Staging | Kjetil leser `groups.mine` og `operate.state` i sin egen nettleserøkt som nodeeier; skjermbilde eller tekst legges ved | Kjetil | nettleser, dato |
| Staging | Hvilken CellScaffold-revisjon som kjører, og om den har gruppeverten | Claude | HAVEN-Deploy-kvitteringen (se under) og git grep i den revisjonen |
| Produksjon (om den finnes) | Som staging | Kjetil, Claude | som staging; finnes ingen produksjonsnode, skrives det med kilde |
| Palazzo House | Kjetil leser samme nøkler, eller bekrefter at House ikke kjører gruppeverten | Kjetil | nettleser eller House-tråden, dato |
| Lokale utviklingsnoder (Kjetils Mac, riggen her) | Mappa der verten lagrer gruppekatalog og ledger er tom eller finnes ikke | Mac-vinduet (I6-9), Claude for riggen | `ls` med sti, dato |
| Binding og Palazzo-apper | git grep etter `OrganizationGenesis` og `genesis(` | Mac-vinduet (I6-9) | repo og revisjon |

  - Kode: CellScaffold `origin/main` (1519201e) har ingen treff på `OrganizationGenesis`, `OrganizationVault`, `GroupDirectoryCell` eller `GroupEntityCell` under `Sources` (git grep 3.12). Gruppeverten finnes bare på grenen CS. Sjekkes på nytt rett før fletting.
  - HAVEN-Deploy: repoet (`Digipomps/HAVEN-Deploy`, lokalt `HAVEN/HAVEN-Deploy` på Kjetils Mac) er ikke klonet her, og `gh api` mot det gir 403 i denne økten (3.12). Kvitteringen leses derfor i Mac-vinduet, eller med `gh api repos/Digipomps/HAVEN-Deploy/contents/<kvitteringssti>` hvis Kjetil gir økten tilgang. Stien til siste kvittering for staging skrives inn når den er lest.
  - SSH: Claude leser katalog og ledger over SSH bare hvis Kjetil sier ja.
  - Vil Kjetil heller godta revisjonen alene for en node, må han si det ved G2, og det skrives i raden.
- **Finnes en ekte genesis, stopper vi.** Da må hver slik gruppe få en policyendring etter gjeldende regel, og planen skrives om.
- **Utfører:** Kjetil (lesing av staging, produksjon og House), Claude (kode, kvittering, riggen), Mac-vinduet (lokale noder, Binding og Palazzo).
- **Tester:** test.ge.ids-before-genesis (siste del: «gruppekatalog og ledger på staging og andre noder lest før fletting, funnet dokumentert»).
- **Artefakt:** TESTRESULT.md#ingen-ekte-genesis med kilde og dato per node.

### I6-9 Verifisering og PR-er

Rekkefølgen er fast:

1. Linux: CP med Swift 6.1 og Swift 6.4 (`swift build` og `swift test`, alle suiter, ikke bare gruppe, også TaxonomyResolver og haven.core etter `resolveText`-endringen). Grønn og «ingen nye feil» rapporteres hver for seg.
2. PY `pytest` og GO `go test ./...` mot de nye fixturene.
3. CS `GroupEntityWebHostTests` og M527-testene i riggen, så langt de bygger.
4. **Ett Mac-vindu som Kjetil åpner:** Binding og CellApple mot kandidaten, full CellScaffold-app med ny pin, M527 i full app, test.ge.approve-binding, radene for lokale noder, Binding og Palazzo i I6-8, HAVEN-Deploy-kvitteringen. Alt i ett vindu; ikke flere runder for I6-1 til I6-9.
5. PR-er i rekkefølge: CellProtocol, PyCellProtocol, GoCellProtocol, CellScaffold (gruppevert), M527 oppdatert. PR-teksten lenker hit og til TESTRESULT. Claude fletter aldri, tagger aldri og deployer aldri.

- **purposeRef:** alle over, pluss `quality.build-and-regression`.
- **Utfører:** Claude (1 til 3, 5), Mac (4), Kjetil (fletting).
- **Tester:** test.build, test.regression, test.ge.cellbase-build, test.ge.approve-binding.
- **Artefakt:** TESTRESULT.md#build, TESTRESULT.md#regression, PR-lenker i STATUS.md.

### I6-10 Oppslag fra kontekst (etter første ekte genesis)

- **purposeRef:** `context-lookup` (ny).
- **Når:** etter første ekte genesis (spm. 9). Går ikke inn i noen hash.
- **Hva:**
  1. Lesenøkkel på katalogcellen (`GroupDirectoryCell`), ikke på gruppecellen: «hvem kan godkjenne handlingsklasse X», roller og antall, aldri personer. Katalogcellen har sin egen Agreement for den som søker tilgang. Gruppecellens mal og innslipp endres ikke: bare eiere (svar 10).
  2. Avledet, skrivebeskyttet oppslag over cellenes `advertise().contractTemplate` og `purposeRefs` fra konfigurasjonskatalogen: hvilke celler godtar rolle R fra gruppe G i formål P, med hvilke grants. Viser om noden har ført opp gruppa.
  3. Oppslaget avgjør aldri. Prøvebeslutningen er målcellens egen; mønsteret som ORer inn et frigivelsesflagg (CS `ConfigurationCatalogCell.swift`, `remoteEventAccessRequirements`) kopieres ikke.
  4. Celler som slipper inn med `LookupCondition` vises ikke som rollens tilgang.
- **Filer:** GE/`GroupDirectoryCell+Access.swift`, GE/`GroupEntityHost+Directory.swift`, ny GE/`GroupAccessLookup.swift`, CB/`ConfigurationCatalog/ConfigurationCatalogContracts.swift` (lesing); ny test `GroupEntity/GroupContextLookupTests.swift`.
- **Utfører:** Claude (Linux), og et eget Mac-vindu som Kjetil åpner før PR. Det er en senere fase, ikke en ekstra runde for I6-1 til I6-9.
- **Tester:** test.ge.context-lookup (Swift; Py og Go etter at `groupRole` evalueres i deres kjøretid), og en negativ test: gruppecellens kontrakt-fixture er uendret.
- **Artefakt:** TESTRESULT.md#context-lookup.

## Endrede formål og hvor de dekkes

| Formål | Endring (G1 3.12) | Pakke |
|---|---|---|
| `owners` | Eierrollen er en rolle-node; `ownerRoleID`; krav på handlingsklasser | I6-1, I6-2, I6-5 |
| `ownership-agreement` | Regel- og mal-id-er uten mening; malnavn er merkelapper | I6-2, I6-3, I6-5 |
| `roles` | `role` i VC-en er id uten mening; Student, Forsker, Veileder er merkelapper | I6-1, I6-3, I6-5, I6-6 |
| `approve` | Språknøytralt sammendrag; vises med merkelapper og fingeravtrykk; viser alle endringer | I6-3, I6-6 |

## Nye formål og hvor de dekkes

| Formål | Pakke | Test |
|---|---|---|
| `role-node` | I6-1, I6-5 | test.ge.role-node |
| `access-in-agreement` | I6-4, I6-5 | test.ge.access-in-agreement |
| `quorum-per-access` | I6-2, I6-5 | test.ge.quorum-per-access |
| `localized-labels` | I6-3, I6-5, I6-6 (v2-bildene: I6-3 «Bilder») | test.ge.localized-labels |
| `context-lookup` | I6-10 | test.ge.context-lookup |
| `ids-before-genesis` | I6-1 (`trust.list`), I6-5, I6-7, I6-8 | test.ge.ids-before-genesis |

## Risiko

- I6-1 til I6-5 endrer hasher i alle maler. De må lande samlet og etter porten I6-8.
- Merkelappdataene lastes som en generert Swift-literal fra FX (I6-3 punkt 2), ikke som SwiftPM-ressurs, så Binding-bygget kan ikke tvinge fram en ny runde. Risikoen er at literalen og FX-fila glir fra hverandre; testen for byte-likhet fanger det.
- Medlemskapscellen er ny tilgang. Den bygges med negative tester først, og ingen flate før G1-GUI.
- M527 er en åpen PR i en annen tråd. Endringen avtales med den tråden før den pushes.
- Petter er fortsatt ingen forutsetning.
