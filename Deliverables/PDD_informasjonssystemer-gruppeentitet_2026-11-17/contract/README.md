# Kontrakter for gruppeentiteten

PDD `informasjonssystemer-gruppeentitet`, G2-artefakt, skrevet 04.12.2026. Ingenting her er nytt: filene er kopiert byte for byte fra CellProtocol `claude/cellbase-group-entity` ved `4b8d851` (med `git show 4b8d851:<sti>`), og tabellene under er lest ut av dem. Er filene i koden endret senere, er det koden som gjelder. Flyten mellom cellene står i `../dataflow.md`, planen i `../PLAN-TILLEGG_ITERASJON6.md`.

## Filene

| Fil her | Kilde i CellProtocol | sha256 (fila) | Lik i PY og GO |
|---|---|---|---|
| `group.contract.json` | `fixtures/interop/v1/group.contract.json` | `d1baa7e6e5b8ba680575eacc41a41f27ed19eb1851a762811982ef28d0c9c7de` | ja: PY `tests/fixtures/interop/v1/`, GO `interop/testdata/v1/` (`cmp`, PY `b8bcfe1`, GO `a292e24`) |
| `group.membership-contract.json` | `fixtures/interop/v1/group.membership-contract.json` | `78212922d665f2e5c0d4baaa58e0db8353640a058d4b8497394be1419bcf5523` | ja, samme steder |
| `group-entity-cell.contract.json` | `Tests/CellBaseTests/GroupEntity/Fixtures/group-entity-cell.contract.json` | `002b86c9753f70202040109ceaad94eca9d826aad763debcce16cf13a2ea33f2` | bare Swift (cellen vertes bare i Swift) |
| `organization-vault-cell.contract.json` | `Tests/CellBaseTests/GroupEntity/Fixtures/organization-vault-cell.contract.json` | `3e33c5a1db43b6d63e3726febf0550cee861afaa6d4922b6a738907629de7dbe` | bare Swift |
| `group-membership-cell.contract.json` | `Tests/CellBaseTests/GroupEntity/Fixtures/group-membership-cell.contract.json` | `3d77e77e6721cdac7a4e7ae437838ff69a5880c20af6f3e875340c90bf228f88` | bare Swift |

`canonicalSHA256Hex` i de to interop-filene er hashen av det kanoniske objektet, ikke av fila: `201b963a…c878` for `group.contract`, `27810c62…909b` for `group.membership-contract`.

Navnene i koden står i `Sources/CellBase/Organization/GroupEntity/GroupEntityContract.swift` (`OrganizationVaultCellContract`, `GroupEntityContract`, `GroupMembershipContract`, `GroupEntityRefusal`). Katalogcellens nøkler står i `GroupDirectoryCell+Access.swift` (`GroupDirectoryContract`).

## Hvem tester at kontrakten holder

| Kontrakt | Test |
|---|---|
| `group.contract`, `group.membership-contract` | Swift: `Tests/CellBaseTests/InteropFixturesV1GroupCases.swift` (lager og leser fixturene). Python: `tests/test_interop_group.py`. Go: `interop/group_labels_test.go` (`goMembershipContractObject`) og gruppetestene i `interop/`. |
| `group-entity-cell.contract.json` | `GroupEntityContractFixtureTests.testContractFileMatchesTheExploreManifest` |
| `organization-vault-cell.contract.json` | `OrganizationVaultCellContractFixtureTests.testContractFileMatchesTheExploreManifest` |
| `group-membership-cell.contract.json` | `GroupMembershipCellContractFixtureTests.testContractFileMatchesTheCell` |

Positive og negative kall ligger i CellProtocol under `Tests/CellBaseTests/GroupEntity/Fixtures/contract/` ved `4b8d851`. De er ikke kopiert hit:

| Celle | Positive | Negative |
|---|---|---|
| gruppecellen (`group`) | 25 | 31 |
| hvelvcellen (`vault`) | 10 | 21 |
| medlemskapscellen (`membership`) | 7 | 18 |
| sum | 42 | 70 |

## De fire cellene

Cellenavn, eier og formålsprefiks er data i gruppas definisjon. Kontraktfilene skriver dem som `$groupCellName`, `$vaultCellName`, `$membershipCellName` (gruppecellens navn pluss `-membership`), `$ownerContext` og `$purposePrefix`. CellBase navngir ingen gruppe.

| Celle | Kodefil | Referanse | Hvem slipper inn |
|---|---|---|---|
| `GroupEntityCell` | `GroupEntityCell.swift` (+ `+Proposals`, `+State`, `+Catalogue`, `+Membership`) | `group` | Åpne nøkler med bevis på nøkkelkontroll. Resten med Agreement fra malen, og bare så lenge den som spør er eier i policyen som gjelder. Cellens egen eier kommer ikke inn med eierbevis. |
| `OrganizationVaultCell` | `OrganizationVaultCell.swift` | `vault` | Bare cellens eier (gruppas eieridentitet) med eierbevis på `state`, `ledger`, `genesis`, `propose`, `sign`. Nodeeieren får en operatørmal med bare `operate.*`. |
| `GroupMembershipCell` | `GroupMembershipCell.swift` | `membership` | Agreement fra malen, og den som spør må ved hvert kall være medlem av policyen som gjelder, med en rolle som en regel for `membership.*` krever. Ingen flate bruker cellen ennå. |
| `GroupDirectoryCell` | `GroupDirectoryCell.swift`, `GroupDirectoryCell+Access.swift` | `groups`, cellenavn `Groups` | Nodeeieren på erklæring, genesis, stopp, gjenopptak og `trust.list`. Andre med Agreement etter opprettelsespolicyen. |

## Nøkler og tilganger (fra `group.contract.json` og cellekontraktene)

### Gruppecellen

| Tilgang | Nøkler |
|---|---|
| Åpen (bevis på nøkkelkontroll) | `admission.admitted`, `identity.describe`, `credentials.mine`, `status.list` |
| Lese `r---` | `state`, `log`, `genesis.seal`, og `feed` (flyt) |
| Skrive `-w--` | `genesis.create`, `proposal.create`, `proposal.challenge`, `proposal.approve`, `proposal.reject`, `owner.propose`, `agreement.propose`, `agreement.template.set`, `role.revoke`, `role.new`, `newRole.recipient.set`, `newRole.validUntil.set`, `newRole.role.set`, `newRole.cohort.set`, `newRole.submit`, `newRole.cancel`, `catalogue.propose` |
| Vilkår i malen | `target.admission.admitted` = `true` |
| Flyt | `group.genesis.created`, `group.proposal.created`, `group.proposal.approved`, `group.proposal.rejected`, `group.proposal.expired`, `group.proposal.failed`, `group.proposal.signed` |
| Formål | gruppas prefiks pluss `owns-cells`, `vault`, `genesis`, `owners`, `roles`, `revoke`, `approve`, `owner-surface`, `ownership-agreement`, `owner-onboarding`; alt annet gir `purpose_unknown` (`purpose://prompt.unknown`) |

Det finnes ingen nøkkel `receipt` på gruppecellen. Kvitteringen for opprettelsen leses i katalogcellen (`groups.mine`) og sjekkes med `groups.verify` (kommentar i `GroupEntityContract.swift`, fixturen `group.unknown-key.get-receipt`).

### Hvelvcellen

| Tilgang | Nøkler |
|---|---|
| Bare eierbevis, lese | `state`, `ledger` |
| Bare eierbevis, endre | `genesis`, `propose`, `sign` |
| Operatørmal (nodeeieren), vilkår `target.admission.operator` | `operate.state` `r---`, `operate.stop` `-w--`, `operate.resume` `-w--` |
| Flyt | `vault.operate.stopped`, `vault.operate.resumed` |

### Medlemskapscellen

| Tilgang | Nøkler |
|---|---|
| Åpen | `admission.admitted` |
| Lese `r---` | `proposals.mine` |
| Skrive `-w--` | `admit.propose`, `revoke.propose`, `proposal.challenge`, `proposal.approve`, `proposal.reject` |
| Handlingsklasser | `membership.admit`, `membership.revoke` |
| Formål | gruppas prefiks pluss `access-in-agreement` |

Verdiktene for vilkåret står i `group.membership-contract.json` (`verdicts`, 12 rader over policyene `owners-only`, `moderated`, `no-moderators`, `wildcard`). Eksempler: en moderator i `moderated` slipper inn i medlemskapscellen og ikke i gruppecellen; en moderator med annen uuid eller annen nøkkel slipper ikke inn; en moderator med ny merkelapp slipper inn; i `wildcard` slipper eieren inn i gruppecellen og ikke i medlemskapscellen.

### Katalogcellen `cell:///Groups`

| Nøkkel | Hvem | Metode | Tilgang |
|---|---|---|---|
| `admission.admitted`, `identity.describe` | åpen | get | `r---` |
| `groups.head`, `groups.mine`, `groups.policy` | Agreement | get | `r---` |
| `groups.verify` | Agreement | set | `-w--` |
| `create.prepare`, `create.confirm`, `create.cancel` | Agreement mens opprettelse er åpen | set | `-w--` |
| `declare.prepare`, `declare.confirm`, `genesis.open`, `operate.stop`, `operate.resume`, `trust.list` | nodeeieren | set | `-w-s` |
| `operate.state` | nodeeieren | get | `r---` |

Malen etter opprettelsespolicy: `closed` gir bare lesing og `groups.verify` (automatisk når vilkåret holder). `credential` og `nodeOwnerApproval` gir i tillegg `create.*`, og krever eierens godkjenning.

## Faste verdier

| Hva | Verdi | Kilde |
|---|---|---|
| Godkjenningsutfordring | domeneskille `haven.group.approval.v2\n`, nonce 32 byte, høyst 120 s gammel, høyst 1024 utestående, høyst 16 per godkjenner | `group.contract.json` `approval`; `GroupApprovalChallenge.swift` |
| Nonce-avslag | `fresh_auth_nonce_missing`, `fresh_auth_nonce_expired`, `fresh_auth_challenge_mismatch`, `fresh_auth_nonce_limit` | `nonceRefusalCodes` |
| Hendelser i forslagsloggen | `approved`, `created`, `expired`, `failed`, `genesis`, `rejected`, `signed` | `proposalEventKinds`; `GroupProposalLog.swift` |
| Avslagskoder for cellene | 37 faste koder, ingen med verdi | `refusalCodes`; `GroupEntityRefusal` |
| Meldingskoder | 98 koder med nøytral engelsk tekst og plassholdere; skjermteksten kommer fra merkelapper per språk | `messageCodes`; `GroupMessages.swift`, `GroupLabels.swift` |
| Nodeledgeren | 9 posttyper (`declared`, `reserved`, `released`, `cells`, `active`, `abandoned`, `genesisOpened`, `stopped`, `resumed`), 6 verdikter, 21 avslag ved tillegg, hodet signeres med `haven.group.ledger-head.v1\n`, reservasjon høyst 600 s, genesisvindu høyst 86400 s | `ledger`; `GroupNodeLedger.swift` |
| Tekstregler | lengde i Unicode-skalarer, rolle-id høyst 12, visningsnavn høyst 120, setning høyst 400, Unicode høyst 15.0, 7 avviste kategorier | `textRules` |

## Det kontrakten ikke sier

- Hvordan et rollebevis fra `credentials.mine` havner i innehaverens identitet, der `GroupRoleCondition` leser det (`credentialKeypath`). I CellProtocol `Sources/` står `credentialKeypath` bare i `GroupRoleCondition.swift`, og ingen gruppekode i CellScaffold `Sources/` leser `credentials.mine` (grep 04.12). Vi har ikke funnet kode som legger beviset i identiteten. Se kant K14 i `../dataflow.md`.
- Medlemskapscellen har ingen flate. Den venter på eget bilde (G1-GUI), ifølge `status` i `group-membership-cell.contract.json`.
- Navnet `myRole`, som skjelettet for «Mine roller» leser fra, er ikke bundet av noen celle (ACCEPT.md §3, «Mine roller»).
