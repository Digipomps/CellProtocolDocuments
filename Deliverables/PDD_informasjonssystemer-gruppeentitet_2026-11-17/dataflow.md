# Dataflyt: gruppeentiteten

PDD `informasjonssystemer-gruppeentitet`, G2-artefakt, skrevet 04.12.2026 etter koden i CellProtocol `claude/cellbase-group-entity` ved `4b8d851`. Kantene har navn (K1, K2 …), så tester og `ACCEPT.md` kan vise til dem. Nøklene og tilgangene står i `contract/README.md`. Alle kodestier er under `Sources/CellBase/Organization/GroupEntity/` når ikke annet står.

Den godkjente kjeden (test.cells.dataflow-matches-contracts) er: eier → forslag → hvelv → rollebevis → student → celle med vilkår. Under er den kjeden slik koden gjør den, og det som ligger rundt.

## Aktørene

- **Nodeeieren**: eier noden og katalogcellen `cell:///Groups` (`GroupDirectoryCell`). Fører nodeledgeren (`GroupNodeLedger.swift`) og lister grupper som betrodd (`trust.list`).
- **Verten**: `GroupEntityHost` per resolver. Registrerer gruppas celler i resolverens tabell (`GroupResolverTable.swift`). I CellScaffold kobles den inn i `Sources/App/Support/GroupEntityHostWiring.swift` og `Sources/GroupEntityWebHost/`.
- **Eierne**: personene i gruppas policy med eierrollen (`GovernancePolicy.ownerRoleID`). De handler gjennom gruppecellen (`GroupEntityCell`).
- **Moderatorer**: medlemmer med en rolle som en regel for `membership.*` krever. De handler gjennom medlemskapscellen (`GroupMembershipCell`).
- **Hvelvet**: `OrganizationVaultCell`. Har gruppenøkkelen og signerer bare når styringsregelen er oppfylt.
- **Innehaveren** (for eksempel en student): får et rollebevis.
- **Målcellen**: en hvilken som helst celle med `GroupRoleCondition` i Agreement-malen sin, på en node som stoler på gruppa.

## Opprettelse

```mermaid
flowchart LR
    NE((Nodeeier)) -->|K1 declare.prepare / declare.confirm / genesis.open| D[cell:///Groups]
    D -->|K2 post i kjeden, hodet signert| L[(Nodeledger)]
    D -->|K3 registrerer cellene| H[GroupEntityHost]
    H -->|K3| T[Gruppetabell i resolveren]
    F((Grunnlegger)) -->|K4 genesis.create| G[Gruppecellen]
    G -->|K5 genesis, med eierbevis| V[Hvelvcellen]
    D -->|K6 groups.mine: kvittering| F
```

| Kant | Fra → til | Hva som går | Når det feiler | Kode |
|---|---|---|---|---|
| K1 | nodeeier → `cell:///Groups` | Erklæring av en gruppe og åpning av genesis. Med opprettelse åpen: `create.prepare`, `create.confirm`, `create.cancel` under Agreement. | Andre enn nodeeieren nektes på `declare.*`, `genesis.open`, `operate.*`, `trust.list` (`-w-s`). Opprettelse er lukket som forvalg: `creation_closed`. | `GroupDirectoryCell+Access.swift` |
| K2 | katalogcellen → nodeledgeren | Poster `declared`, `reserved`, `released`, `cells`, `active`, `abandoned`, `genesisOpened`, `stopped`, `resumed`, hver med hashen av posten før. Nodeeieren signerer hodet. | 21 faste avslag ved tillegg (`group.contract.json`, `ledger.appendRefusals`). En ledger som ikke verifiserer mot nodeeierens nøkkel: `ledger_invalid`. | `GroupNodeLedger.swift`, `GroupNodeAnchorStore.swift` |
| K3 | verten → resolverens tabell | Hvilke celler som er gruppecellen, hvelvet og medlemskapscellen, og eieren til hver. | To grupper med samme anker, cellenavn, cellenøkkel, forvalternøkkel eller visningsnavn nektes. Feil binding: `group_binding_mismatch`. Ingen oppføring: `not_registered`. | `GroupEntityHost.swift`, `GroupEntityHost+Start.swift`, `GroupResolverTable.swift` |
| K4 | grunnlegger → gruppecellen | `genesis.create`: seglet over definisjonen, signert av grunnleggerne. | Avslag med fast kode fra `GroupEntityRefusal`. | `GroupEntityCell.swift` |
| K5 | gruppecellen → hvelvet | `genesis` med seglet, som gruppecellens eier med eierbevis. Ingen Agreement dekker nøkkelen. | Feil segl: `seal_not_expected`. | `GroupEntityCell.swift` (`vault.set(keypath: genesis)`) |
| K6 | katalogcellen → grunnlegger | Kvitteringen for opprettelsen i grunnleggerens rad i `groups.mine`; sjekkes mot ledgeren med `groups.verify`. Gruppecellen har ingen `receipt`. | Verdikter `valid`, `mismatch`, `truncated`, `invalid`. | `GroupDirectoryCell+Access.swift`; `GroupEntityContract.swift` (kommentar om `receipt`) |

## Fra forslag til rollebevis

```mermaid
flowchart LR
    E((Eier)) -->|K7 role.new + newRole.* + newRole.submit| G[Gruppecellen]
    G -->|K8 propose, med eierbevis| V[Hvelvcellen]
    G -->|K9 hendelse i forslagsloggen| PL[(Forslagslogg)]
    E2((Annen eier)) -->|K10 proposal.challenge| G
    G -->|K10 nonce, 120 s| E2
    E2 -->|K11 proposal.approve / proposal.reject, passkey over utfordringen| G
    G -->|K12 sign med godkjent bunt| V
    V -->|K13 rollebevis, journal, statusliste| V
    M((Moderator)) -->|K7m admit.propose / revoke.propose| MC[Medlemskapscellen]
    MC -->|K7m samme logg og samme hvelv| G
```

| Kant | Fra → til | Hva som går | Når det feiler | Kode |
|---|---|---|---|---|
| K7 | eier → gruppecellen | Skjemaet for ny rolle (`newRole.recipient.set`, `newRole.role.set`, `newRole.cohort.set`, `newRole.validUntil.set`, `newRole.submit`) eller `proposal.create`, `owner.propose`, `agreement.propose`, `role.revoke`, `catalogue.propose`. | Den som spør må være eier i policyen som gjelder ved hvert kall. Ukjent formål: `purpose_unknown`. | `GroupEntityCell+Proposals.swift`, `GroupEntityCell+Catalogue.swift` |
| K7m | moderator → medlemskapscellen → gruppecellen | `admit.propose`, `revoke.propose` og avgjørelsene. Medlemskapscellen holder ingenting selv; forslagene går i gruppecellens logg. | Vilkåret i malen spør ved hvert kall om den som spør er medlem med en rolle en regel for `membership.*` krever. Gruppecellen sjekker at den som ringer er medlemskapscellen verten har ført opp. | `GroupMembershipCell.swift`, `GroupEntityCell+Membership.swift` |
| K8 | gruppecellen → hvelvet | `propose`: hvelvet bygger forslaget av egen tilstand og gir tilbake `proposalJSON` og `payloadJSON`. Gruppecellen sjekker forslagsstiller, handlingsklasse og anker. | Avvik: forslaget tas ikke imot. | `GroupEntityCell+Proposals.swift` (`vault.set(keypath: propose)`) |
| K9 | gruppecellen → forslagsloggen | Hendelsene `created`, `approved`, `rejected`, `expired`, `failed`, `signed`, `genesis`, hver med hashen av den før. Avslag, ventende og utløpte forslag står bare her. | Loggen ligger på samme disk som hvelvet: den viser endringer i midten, ikke at de siste er kuttet. `log_undecodable`, `vault_behind_group_log`. | `GroupProposalLog.swift` |
| K10 | eier ↔ gruppecellen | `proposal.challenge`: en nonce for nøyaktig dette forslaget, denne avgjørelsen og denne godkjenneren. 32 byte, høyst 120 s, brukes én gang, bare i minnet. | `fresh_auth_nonce_missing`, `_expired`, `_challenge_mismatch`, `_limit`. Etter omstart er alle gamle nonces ugyldige. | `GroupApprovalChallenge.swift` |
| K11 | eier → gruppecellen | `proposal.approve` eller `proposal.reject` med passkey-svar over utfordringen (domeneskille `haven.group.approval.v2\n`). Avslag krever også passkey. | Feil eller gjenbrukt svar nektes. | `GroupApprovalChallenge.swift`, `GroupEntityCell+Proposals.swift`; i CellScaffold `GroupApprovalCeremony.swift` |
| K12 | gruppecellen → hvelvet | `sign` med `bundleJSON` (godkjenningene) og `payloadJSON`. Rollekatalogen signeres ikke av hvelvet; den avgjøres av eierne og holdes i gruppecellen. | Regelen ikke oppfylt, endret innhold, gjenbrukt nonce, feil policy-hash: ingen signatur ut. | `GroupEntityCell+Proposals.swift` (`vault.set(keypath: sign)`), `OrganizationVault.swift`, `GovernancePolicyEvaluator.swift` |
| K13 | i hvelvet | Rollebeviset signert med gruppenøkkelen, en post i journalen (hashkjede), og statuslista oppdatert ved tilbaketrekking. | Snapshot som ikke stemmer med definisjonen gir fast kode (`journal_invalid`, `status_list_invalid`, `credentials_invalid` …). | `OrganizationVault.swift`, `OrganizationVaultCell.swift` |

## Fra rollebevis til tilgang

```mermaid
flowchart LR
    S((Innehaver)) -->|K14 credentials.mine| G[Gruppecellen]
    S -.->|K15 beviset i egen identitet, ikke funnet i koden| I[Innehaverens identitet]
    NE((Nodeeier)) -->|K16 trust.list| TI[cell:///TrustedIssuers]
    MI[GroupStatusMirror] -->|K17 status.list| G
    S -->|K18 Agreement med GroupRoleCondition| C[Målcellen]
    C -->|K19 les beviset| I
    C -->|K20 status sjekket mot speilet| MI
    C -->|K21 trustedIssuers.evaluate| TI
```

| Kant | Fra → til | Hva som går | Når det feiler | Kode |
|---|---|---|---|---|
| K14 | innehaver → gruppecellen | `credentials.mine`: bevisene gruppa har utstedt til den som spør, ingenting om andre. Åpen nøkkel med bevis på nøkkelkontroll. | Uten nøkkelkontroll: nektet. | `GroupEntityCell.swift`, `GroupEntityCell+State.swift` |
| K15 | innehaver → egen identitet | Beviset må ligge i innehaverens identitet på `credentialKeypath` for at vilkåret skal finne det. | Ikke funnet i koden: `credentialKeypath` står bare i `GroupRoleCondition.swift` i CellProtocol `Sources/`, og ingen gruppekode i CellScaffold `Sources/` leser `credentials.mine` (grep 04.12). Kanten er et hull. | ingen |
| K16 | nodeeier → TrustedIssuers | `trust.list` på `cell:///Groups`: gruppas utsteder-DID listes for en tillitskontekst. Bare id, ikke merkelapp. | Uten oppføring: vilkåret svarer `notTrustedByNode`. Fjernet oppføring virker ved neste evaluering. | `GroupDirectoryCell+Access.swift`, `GroupRoleCondition.swift` |
| K17 | speilet → gruppecellen | `status.list`: signert liste med utsteder-DID, anker, sekvens og tilbaketrukne id-er, uten navn. Svaret behandles som upålitelige byte. | Lista installeres bare når den har riktig DID og anker og er signert av den nøkkelen. For gammel liste gjør bevisene `unknown`. | `GroupStatusMirror.swift`, `GroupStatusFreshness.swift` |
| K18 | innehaver → målcellen | Agreement fra målcellens mal med `GroupRoleCondition`: anker, utsteder-DID, rolle-id, eventuell bevistype, tillitskontekst. | Rolle-id i feil format eller manglende kontekst: vilkåret er `.unresolved` (fixturene `group.role-condition.*`). | `GroupRoleCondition.swift` |
| K19 | målcellen → innehaverens identitet | Beviset leses fra `identity.<path>` hos den som spør, aldri fra en annen. | Annen keypath enn den som spør sin egen: `.unresolved`. | `GroupRoleCondition.swift` |
| K20 | målcellen → speilet | `GroupCredentialStatusCheck`: gruppe, utsteder, subjekt, rolle, type, gyldighet, speilets anker og tilbaketrekkinger. Ingen nettverkskall til gruppa per sjekk. Ved skriving sjekkes det igjen rett før. | Tilbaketrukket, utløpt, annet anker eller ukjent status: ikke oppfylt. | `GroupCredentialStatusCheck.swift` |
| K21 | målcellen → TrustedIssuers | `trustedIssuers.evaluate` med utsteder-DID, kontekst, den som spør og beviset. TrustedIssuers må eies av nodeeieren til gruppeverten på samme resolver. | Alt annet enn `trusted`: `notTrustedByNode`. | `GroupRoleCondition.swift` (`nodeTrusts`) |

## Stopp og gjenopptak

| Kant | Fra → til | Hva som går | Kode |
|---|---|---|---|
| K22 | nodeeier → hvelvcellen | `operate.state`, `operate.stop`, `operate.resume` under operatørmalen. Flyt `vault.operate.stopped` og `vault.operate.resumed`. Operatøren leser ingen eiernavn, roller eller journal. | `OrganizationVaultCell.swift`, `GroupOperatorControl.swift` |
| K23 | nodeeier → `cell:///Groups` | `operate.stop` og `operate.resume` for en gruppe, ført som `stopped` og `resumed` i nodeledgeren. En gjenopprettet cellefil fra før stoppen er fortsatt stoppet. | `GroupDirectoryCell+Access.swift`, `GroupNodeLedger.swift` |

## Det som ikke finnes

- Ingen kant fra noen målcelle tilbake til gruppa. Målcellen spør speilet og sin egen nodes TrustedIssuers.
- K15 er ikke bygget (se over). Uten den kan ingen målcelle lese et rollebevis fra gruppa i en ekte kjøring. Testene legger beviset i identiteten selv (`presentAt` i `Tests/CellBaseTests/GroupEntity/GroupRoleCredentialCheckTests.swift`).
- Ingen gruppe finnes på staging (ACCEPT.md §2 rad 5).
- Python og Go har kontrakten, hashene, ledgeren og verdiktene (`group.py`, `organization.py`, `interop/group_*.go`, `interop/organization.go`), men ingen vert og ingen celler. Vertskap er bare i Swift (beslutning 3).
