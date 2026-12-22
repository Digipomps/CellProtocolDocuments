# cs-invitation: CellScaffold svarer på invitationAccepted

CS `claude/gruppeentitet-vertskobling`, commit `b40958ed` (pushet, `git ls-remote` viser `b40958ede19b…`). CP-pinnen er uendret (`4b8d851`). Ingenting i CP er endret.

## Hva som er gjort

- `GroupRecipientDirectoryResolver.invitationAccepted(reference:requester:)` finnes nå (`Sources/GroupEntityWebHost/GroupRecipientDirectoryResolver.swift`). Mottakeren slås opp på nytt etter de samme reglene og med den samme tellingen av bom som `resolve`, og bare kilden som fant mottakeren blir spurt.
- `GroupRecipientSource` har fått `invitationAccepted(reference:recipient:requester:)`, med nil som standard (kilden fører ingen invitasjoner).
- `IdentityVaultRecipientSource` svarer alltid nil: en identitets-id er en person, ikke en invitasjon.
- Ukjent betyr ikke vist. Det gjelder ukjent referanse, en eier som er stoppet etter for mange bom, en kilde som ikke vet, og svaret fra en annen kilde enn den som fant mottakeren.

## Kilden til «har akseptert invitasjonen» finnes ikke i CellScaffold

Søk i `Sources/App` (`grep -rn -i "invitationCode|inviteCode|acceptedBy"` og `invitation`) fant bare invitasjoner som hører til andre flater:
- chattråder: `PersonalCopilotCloudStore.swift:10087` (`acceptInvite`, `invitationStatusByUUID`);
- Workbench-tilgang: `WorkbenchAccessGrantCell.swift:164` (`acceptedByIdentityUUID`);
- musikkgjennomgang: `MusicWorkspaceReviewCell.swift:208`;
- deltakelse: `ParticipationModels.swift:185` (`acceptedByEntityRef`);
- konferansetråder: `ConferenceSessionThreadCell.swift:363` (`sessionThread.acceptInvitation`).

Ingen av dem er en invitasjon til en rolle i gruppa, og ingen har en kode av formen i «Gi rolle» (`K7QX-2M`). Å svare ut fra en av dem ville vise et faktum som ikke gjelder gruppa. Den koblede verten (`Sources/App/Support/GroupEntityHostWiring.swift:214`) har derfor bare identitetskilden, og linja vises fortsatt uten «, har akseptert invitasjonen». Det samme gjelder invitasjonskoder: CellScaffold-oppslaget tar bare hele identitets-id-er, så feltets «invitasjonskode» finner ingen.

Forslag til ACCEPT §3 gi-rolle, rad 1: «rettet (i cellen og i vertens oppslag); kilden til invitasjonskoder finnes ikke i CellScaffold» og merkingen «trenger ditt ja»: hvilken invitasjon skal gjelde (egen gruppeinvitasjon med kode, eller ta «invitasjonskode» ut av feltteksten og bildet)?

## Tester

Ny fil `Tests/GroupEntityWebHostTests/GroupRecipientInvitationTests.swift`, 5 tester:
- `testAnIdentityIDNamesNoInvitation`
- `testAnAcceptedInvitationIsSaidAndAPendingOneIsNot` (true, false og nil hver for seg; en kode ingen har, spør ikke kilden)
- `testOnlyTheSourceThatFoundTheRecipientIsAsked`
- `testARequesterWhoIsStoppedIsToldNothing` (bom gjennom dette spørsmålet teller som bom gjennom `resolve`)
- `testGiRolleSaysAcceptedOnlyWhenTheHostsSourceKnowsIt`: gjennom gruppecellen gir koden «Ola Student (identitet …xxxx), har akseptert invitasjonen», en ventende invitasjon gir linja uten, en uten navn gir «identitet …xxxx, har akseptert invitasjonen», og samme person via identitets-id gir linja uten.

Mutasjon: når resolveren svarer `true` uansett, feiler 4 av de 5 testene med 8 feil (`/home/user/orgrig/inv-mut61.log`, «Executed 5 tests, with 8 failures»). Koden er satt tilbake før kjøringene under.

| Kjøring | Resultat | Logg |
|---|---|---|
| Riggen, Swift 6.1, filter `GroupRecipient` | 20 tester, 0 feil | `/home/user/orgrig/inv-f61.log` |
| Riggen, Swift 6.1, hele | 90 tester, 0 feil (var 85) | `/home/user/orgrig/inv-t61.log:219` |
| Riggen, Swift 6.4, hele (`--scratch-path .build64`) | 84 + 6 = 90 tester, 0 feil | `/home/user/orgrig/inv-t64.log:237`, `:256` |

## Gjennomgang av App-ruten (lest, ikke bygget)

`Sources/App/Controllers/GroupEntityApprovalRoutes.swift` er lest mot `GroupApprovalCeremony.swift` og CellBase ved `4b8d851`. App-målet bygger ikke på Linux, så dette er ubygget.

Typene stemmer slik jeg leser dem:
- `prompt.summary?.display`, `.fingerprint` og `.locale` finnes i `GroupApprovalSummary` (`GroupApprovalCeremony.swift:73-85`);
- `definition.ownerRoleID`, `displayLocale` og `timeZoneID` finnes i `GroupDefinition` (CP `GroupDefinition.swift:308, 312, 335`);
- `OrganizationRole(rawValue:)` kan ikke feile (`GovernancePolicy.swift:32`);
- `abort(for:)` dekker alle seks tilfellene i `GroupApprovalCeremonyError` (`GroupApprovalCeremony.swift:131-144`);
- `decide(group:prompt:assertion:requester:)` har standardverdi for `receivedAt` (`:302-308`);
- `GroupApprovalOutcome` har `proposalID`, `status`, `statusReason` og `resultRef` (`:123-128`).

Funn (ikke rettet, fordi det endrer det eieren ser):
1. Klienten (`Public/js/porthole-webo.js:8949-8990`, `runGroupPasskeyApproval`) leser ikke `summary`, `summaryFingerprint` eller `summaryLocale` fra `approve-options`. Den sjekker ikke at fingeravtrykket er det samme som kortet viste, før passkey-spørsmålet. Har forslaget endret seg mellom visning og klikk, får eieren ikke vite det i klienten. Verten avviser bare hvis sammendraget ikke hører til forslagets hash (`GroupApprovalCeremony.swift:194-197`).
2. Ruten sender ikke `gaps` (merkelapper som vises på et annet språk) eller `code`. Klienten kan derfor ikke si at en rolle vises med en merkelapp fra et annet språk.
3. `summary` er valgfri i svaret, men `prompt()` kaster hvis sammendraget mangler (`:191`), så feltet er aldri tomt når ruten svarer 200.
