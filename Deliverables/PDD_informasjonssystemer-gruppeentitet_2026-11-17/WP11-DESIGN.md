> **Erstattet 2026-12-02** av [GRUPPEENTITET-I-CELLBASE-DESIGN.md](GRUPPEENTITET-I-CELLBASE-DESIGN.md) (gruppeentiteten flyttes til CellBase). §3 (forseglingsfesting), §5 (stopp) og §6 (identiteter) føres videre der de er sitert. §7 (oppstart feiler hardt) gjelder fortsatt for konfigurasjonsfeil; for lagringsfeil erstattes den av rapporten per gruppe. Resten av dokumentet er historikk.

# WP11 implementation design: `OrganizationVaultCell` and `GroupEntityCell` in ScaffoldKit

Revision 2, 2026-11-30. Read-only work: nothing was built or run. Every signature is a proposal, and every "unverified" mark is real.

Paths: `CS` = `/home/user/cellscaffold` (branch `claude/informasjonssystemer-gruppeentitet`, `9fc98442`). `CP` = `/home/user/cellprotocol/Sources/CellBase`. Organization files are cited from `origin/main` (`0a0c138`). The line references a critique touched were re-read; the rest are carried over from revision 1.

## 0. Premises, and what changed from revision 1

**Premises that still hold**
- **Target is ScaffoldKit, not App.** The cloud rig builds only ScaffoldKit and ScaffoldTestKit (`/home/user/orgrig/sk919/Package.swift`, CellProtocol revision `0a0c138`).
- **No tag carries restore yet.** `CS/Package.swift:129-132` pins `exact: "2026.9.18"`. Restore is `0a0c138` (#119).
- **Tests are XCTest.** There is no `import Testing` in the repo and no Swift Testing rule in `AGENTS.md`. The base class is `IsolatedCellTestCase` (`CS/Sources/ScaffoldTestKit/IsolatedCellTestCase.swift:12`).
- **The addendum header still says "venter på Kjetils godkjenning"** (`PLAN-TILLEGG_WP11-13.md:3`) and `STATUS.md` "Planbytter" is empty. Step 0 in §10 records the approval.
- **`OrganizationVault.amend` is async** (`OrganizationVault.swift:568`), and the custodian also signs every journal entry (`:248, :690`).

**What changed, in one list** (details in the sections named)
1. Cell keys are label-relative: the cell registers `state`, `proposal.approve`; the surface path is `group.state`, `group.proposal.approve` through reference label `group` (§2).
2. The custodian key and the cell owner are two identities (§6). This deviates from the PDD sentence "cellens eier er gruppas nøkkel" and needs Kjetil's word (§9, question 3).
3. The stop key moved to the vault cell under its own one-grant template. The scaffold owner gets no Agreement on the group cell (§5). The surface path becomes `vault.operate.stop` (§9, question 4).
4. The expected seal hash is derived from the deployment file alone, which now carries the custodian's public descriptor (§3).
5. Empty storage is refused unless the deployment file opens a dated genesis window (§3).
6. Nothing is persisted during install; the snapshot and the log are stored as raw bytes; both cells are restored explicitly at boot (§3).
7. The passkey challenge binds proposal, decision and approver (§4).
8. WP11 owns every `group.*` key the approved skeletons use, and the genesis keys (§2).
9. The shipped `GroupEntityConfigurationFactory`, the `operator_cannot_be_owner` rule, `pinnedSealHash` and `clearStopReceipt` are removed.

## 1. Files

Repo paths are relative to `CS`.

### Add in `Sources/ScaffoldKit/GroupEntity/`

**`GroupEntityContract.swift`**
```swift
public enum OrganizationVaultCellContract {
    public static let cellName = "InformasjonssystemerVault"
    public static let endpoint = "cell:///InformasjonssystemerVault"
    public static let label = "vault"                       // surface path = "vault." + key
    // owner proof only
    public static let state = "state", ledger = "ledger"
    public static let genesis = "genesis", propose = "propose", sign = "sign"
    public static let ownerOnlyMutations: Set<String> = [genesis, propose, sign]
    // operator template
    public static let operatorAdmission = "admission.operator"
    public static let operateState = "operate.state", operateStop = "operate.stop"
}
public enum GroupEntityContract {
    public static let cellName = "InformasjonssystemerGroup"
    public static let endpoint = "cell:///InformasjonssystemerGroup"
    public static let label = "group"                       // surface path = "group." + key
    public static let identityDomain = "entity:ifi-informasjonssystemer"            // cell owner
    public static let custodianDomain = "entity:ifi-informasjonssystemer/custodian" // vault key only
    public static let admission = "admission.admitted", describeIdentity = "identity.describe"
    public static let state = "state", log = "log", genesisSeal = "genesis.seal"
    public static let genesisCreate = "genesis.create"
    public static let proposalCreate = "proposal.create"
    public static let proposalApprove = "proposal.approve", proposalReject = "proposal.reject"
    public static let ownerPropose = "owner.propose", agreementPropose = "agreement.propose"
    public static let agreementTemplateSet = "agreement.template.set"
    public static let roleRevoke = "role.revoke", roleNew = "role.new"
    public static let newRoleRecipientSet = "newRole.recipient.set"
    public static let newRoleValidUntilSet = "newRole.validUntil.set"
    public static let newRoleRoleSet = "newRole.role.set", newRoleCohortSet = "newRole.cohort.set"
    public static let newRoleSubmit = "newRole.submit", newRoleCancel = "newRole.cancel"
    public static let readKeys: [String]; public static let writeKeys: [String]
    public static let acceptedPurposes: Set<String>   // see §2
    public static let unknownPurpose = "purpose://prompt.unknown"
}
/// Fixed refusal codes. No case carries a value, so nothing from an unverified
/// snapshot can reach a reader.
public enum GroupEntityRefusal: String, Codable, Sendable, CaseIterable {
    case deploymentMissing = "deployment_missing"
    case cellOwnerUnavailable = "cell_owner_unavailable", cellOwnerNotExpected = "cell_owner_not_expected"
    case custodianUnavailable = "custodian_unavailable", custodianKeyNotExpected = "custodian_key_not_expected"
    case softwareKeyNotAllowed = "software_key_not_allowed"
    case snapshotMissing = "snapshot_missing", snapshotUndecodable = "snapshot_undecodable"
    case snapshotSchemaUnsupported = "snapshot_schema_unsupported"
    case sealNotExpected = "seal_not_expected", credentialTypeNotExpected = "credential_type_not_expected"
    case policyChainInvalid = "policy_chain_invalid", journalInvalid = "journal_invalid"
    case statusListInvalid = "status_list_invalid", credentialsInvalid = "credentials_invalid"
    case custodianKeyMismatch = "custodian_key_mismatch", restoreFailed = "restore_failed"
    case cellStorageMissing = "cell_storage_missing", cellStorageUnavailable = "cell_storage_unavailable"
    case cellRestoreRejected = "cell_restore_rejected"
    case logUndecodable = "log_undecodable", vaultBehindGroupLog = "vault_behind_group_log"
    case vaultUnreachable = "vault_unreachable"
    init(_ error: Error)   // maps OrganizationVaultError / …SnapshotError; default .restoreFailed
}
```

**`GroupEntityDeployment.swift`**
```swift
public struct GroupEntityDeployment: Equatable, Sendable, Decodable {
    public var anchorID: String                 // "entity:ifi-informasjonssystemer"
    public var displayName: String              // "Informasjonssystemer (Ifi, UiO)"
    public var credentialType: String           // "InformasjonssystemerRoleCredential"
    public var founders: [IdentityPublicKeyDescriptor]   // may be empty before step C in §9 q.2
    public var custodianKey: IdentityPublicKeyDescriptor // public descriptor of the vault key
    public var cellOwnerKey: IdentityPublicKeyDescriptor // public descriptor of the cell owner
    public var ownershipTemplateID: String      // "roles-one-governance-all"
    public var sealedAt: String                 // fixed ISO 8601, also policy validFrom
    public var allowSoftwareTestKey: Bool       // true only in the staging file
    public var genesisOpenUntil: String?        // ISO 8601; absent = genesis closed
    private enum CodingKeys: String, CodingKey { /* exactly the ten fields above */ }

    public static let pathEnvironmentKey = "CELL_SCAFFOLD_GROUP_ENTITY_CONFIG_PATH"
    /// nil when the variable is unset. Throws when it is set and the file is
    /// missing, unreadable, has a key outside CodingKeys, has duplicate
    /// founders (uuid or key bytes), or custodianKey == cellOwnerKey.
    public static func load(environment: [String: String]) throws -> GroupEntityDeployment?
    public func initialPolicy() throws -> GovernancePolicy
    public func unsignedSeal() throws -> OrganizationGenesisSeal
    public func expectedSealHash() throws -> Data          // from this file only
    public func genesisIsOpen(now: Date) -> Bool
}
```
- `load` reads the top-level JSON object first and refuses any unknown key. A file containing `operatorKey` is refused (`unknown_key`).
- `initialPolicy()` calls `GovernancePolicy.ownerGroup(policyID:version:previousPolicyHash:owners:agreement:evidence:validFrom:ownerValidFrom:)` (`OwnershipAgreement.swift:128-137`).

**`GroupEntityRuntime.swift`**
```swift
public protocol GroupApprovalFreshAuthVerifying: Sendable {
    /// Must check: clientDataJSON.type is "webauthn.get", its challenge is
    /// `expectedChallenge`, origin and rpId are this deployment's, user
    /// verification is set, and the signature verifies under a passkey
    /// registered to the account behind `approver.uuid`.
    func verify(evidence: IdentityLinkFreshAuthEvidence, expectedChallenge: Data,
                approver: IdentityPublicKeyDescriptor, now: Date) async -> Bool
}
public protocol GroupRecipientResolving: Sendable {
    func resolve(reference: String, requester: Identity) async -> (descriptor: IdentityPublicKeyDescriptor, label: String)?
}
public enum GroupApprovalChallenge {
    /// SHA-256("haven.group.approval.v1\n" + proposalHash + decision.rawValue + "\n" + approverUUID)
    public static func challenge(proposalHash: Data, decision: OrganizationApprovalDecision, approverUUID: String) -> Data
    public static let maximumAge: TimeInterval = 120
}
public enum GroupEntityRuntimeError: Error, Equatable { case alreadyInstalled(String) }
public enum GroupEntityRuntime {
    public static func install(deployment: GroupEntityDeployment) throws
    public static func install(operatorKey: IdentityPublicKeyDescriptor) throws
    public static func install(freshAuthVerifier: any GroupApprovalFreshAuthVerifying) throws
    public static func install(recipientResolver: any GroupRecipientResolving) throws
    static var deployment: GroupEntityDeployment? { get }          // internal reads
    static var operatorKey: IdentityPublicKeyDescriptor? { get }
    static var bootRefusal: GroupEntityRefusal? { get set }        // internal
    static var nowProvider: () -> Date { get set }                 // internal, tests
    static var heartbeatInterval: TimeInterval { get set }         // internal, tests
    static func resetForTesting()                                  // internal, @testable import
}
```
- Storage is one private lock-protected box. Each `install` succeeds once and throws `alreadyInstalled` afterwards, so no module can swap the verifier after boot.
- `operatorKey` is not part of `GroupEntityDeployment`. It can only arrive through `install(operatorKey:)`.

**`GroupProposalLog.swift`**
```swift
public struct GroupProposalEvent: Codable, Equatable, Sendable {
    public var sequence: Int; public var previousEventHash: Data?
    public var at: String; public var kind: String   // created|approved|rejected|signed|expired|failed|genesis
    public var proposalID: String?; public var actorUUID: String; public var detail: String
    public func eventHash() throws -> Data
}
public struct GroupProposalRecord: Codable, Equatable, Sendable {
    public enum Status: String, Codable, Sendable { case pending, signed, rejected, expired, failed }
    public var proposal: OrganizationActionProposal
    public var payloadJSON: Data              // exact bytes from the vault; never re-encoded
    public var approvals: [OrganizationApproval]   // at most one per approver.uuid
    public var status: Status; public var statusReason: String?
    public var resultRef: String?             // credential id | status sequence | policy version
}
public struct GroupProposalLog: Codable, Equatable, Sendable {
    public var records: [GroupProposalRecord]; public var events: [GroupProposalEvent]
    public mutating func append(_ kind: String, proposalID: String?, actorUUID: String, detail: String, now: Date) throws
    public func isIntact() -> Bool
}
actor GroupMutationGate { func acquire() async; func release() }   // own copy; the App one is private
```

**`OrganizationVaultCell.swift`**
```swift
public enum OrganizationVaultCellError: Error, Equatable {
    case notReady(GroupEntityRefusal?), stopped, invalidPayload(String), persistenceUnavailable
}
public final class OrganizationVaultCell: GeneralCell, MeddleOperationAuthorizationRequirementProviding {
    public enum Phase: Equatable { case awaitingGenesis, ready, refused(GroupEntityRefusal), storeFailed }
    struct StopRecord: Codable, Equatable { var receiptID, at, byUUID, reason: String }
    private enum CodingKeys: String, CodingKey { case snapshotData, stop }   // snapshotData: Data?
    public required init(owner: Identity) async
    public required init(from decoder: Decoder) throws       // reads bytes only; never decodes the snapshot
    public override func encode(to encoder: Encoder) throws   // pending ?? committed
    public override func installCellRuntimeBindingsForAccess() async throws   // §3; computes, never persists
    public override func validateCellSpecificAccess(_:at:for:) async -> Bool  // only ("r---", "admission.operator")
    public func meddleAuthorizationRequirement(for:keypath:) async throws -> String?
    private func persist(snapshotData: Data?, stop: StopRecord?) async throws // pattern B with read-back
    private func genesis(_:), propose(_:), sign(_:), operateStop(_:requester:)
    private func startHeartbeat(); deinit
}
```

**`GroupEntityCell.swift`**
```swift
public final class GroupEntityCell: GeneralCell {
    private enum CodingKeys: String, CodingKey { case logData }   // Data?
    public required init(owner: Identity) async
    public required init(from decoder: Decoder) throws
    public override func encode(to encoder: Encoder) throws
    public override func installCellRuntimeBindingsForAccess() async throws   // keys and template only
    public override func validateCellSpecificAccess(_:at:for:) async -> Bool
    static let admissionCondition = LookupCondition(keypath: "target.admission.admitted", expectedValue: .bool(true))
    private func ensureStarted() async            // first get/set after install: load vault view, reconcile in memory
    private func isAdmitted(_ requester: Identity) async -> Bool
    private func vault() async throws -> Meddle   // resolved lazily as the cell owner
    private func createGenesis, createProposal, decide(approve:), submitNewRole, proposeOwner, proposeAgreement, revokeRole
    private func signIfSatisfied(_ record: inout GroupProposalRecord, now: Date) async
    private func sweep(now: Date); private func persistLog(_ next: GroupProposalLog) async throws
    private func stateValue(for requester: Identity) async -> ValueType   // Object.build
}
```

**`GroupEntityRegistration.swift`**
```swift
public enum GroupEntityRegistrationError: Error, Equatable {
    case identityNotProvisioned(String), identityNotExpected(String), vaultUnavailable
}
public enum GroupEntityRegistration {
    /// Idempotent. Checks both identities in CellBase.defaultIdentityVault against the
    /// deployment before any addCellResolve, then restores mapped cells.
    public static func register(on resolver: CellResolver, deployment: GroupEntityDeployment,
                                operatorIdentity: Identity) async throws
    public static func assertRegistered(on resolver: CellResolver) async throws
}
public enum GroupEntityOperatorStop {
    public static let reasonEnvironmentKey = "CELL_SCAFFOLD_GROUP_ENTITY_STOP_REASON"
    /// Requests the operator Agreement on the vault cell and sets operate.stop.
    public static func requestStop(on resolver: CellResolver, operatorIdentity: Identity, reason: String) async throws
}
```

### Tests and fixtures
- `Tests/GroupEntityTests/`: `GroupEntityTestSupport.swift`, `OrganizationVaultCellTests.swift`, `GroupEntityCellTests.swift`, `GroupEntityAuthNegativeTests.swift`, `GroupEntityRestartTests.swift`, `GroupEntityDeploymentTests.swift`, `GroupEntityContractFixtureTests.swift`.
- `Tests/GroupEntityTests/Fixtures/`: `organization-vault-cell.contract.json`, `group-entity-cell.contract.json`, `contract/positive/*.json`, `contract/negative/*.json`, `group-state.genesis.json`, `group-surface.sample-configuration.json` (§7).
- `Tests/AppTests/GroupEntityRegistrationTests.swift` (CI only).
- The contract files and fixtures are copied to `…/PDD_informasjonssystemer-gruppeentitet_2026-11-17/contract/` (`PLAN.md:42`).

### Change
- **`Package.swift`.** Add `.testTarget(name: "GroupEntityTests", dependencies: [ScaffoldKit, ScaffoldTestKit, CellBase, CellVapor], resources: [.copy("Fixtures")])` after the `FlowPlacementHomeTests` target (`:338-345`). Move the CellProtocol requirement to `revision: "0a0c1387f20b3aa3fa81962bd8f5cef6a4e02687"` until the tag exists.
- **`ci/check_package_releases.py:20`.** Replace the `CellProtocol` entry in `integration_pins` with the same revision; update `Package.resolved:44-45`.
- **`Sources/App/configure.swift`.** One call site, inside the `ScaffoldOwnerResolveReconciler` closure (`:2392`), after `reconcilePortholePublishedCellResolves()`. See §7.
- **`Sources/App/Support/CellScaffoldRuntimeIdentityRegistry.swift`.** Add feature `groupEntity` and two bindings (§6).
- **`Tests/AppTests/CellScaffoldRuntimeIdentityRegistryTests.swift`.** Keep the default-profile assertion at 28 (`:45`); add a test that the profile with the feature on has 30 bindings and the two new ids.
- **`ci/test-filter.txt`.** See §8.

## 2. Keypaths and who may call them

**Keys are label-relative.** The porthole strips the reference label and calls the cell with the rest (`TextAnalysisRoomConfigurationFactory.swift:29` with label `analyse` and cell key `state`; `GeneralCell.swift:1900-1912`). The approved skeletons read `group.state.*` and set `group.proposal.approve` (`skeleton/gruppe.v1.json`). So the cell registers `state` and `proposal.approve`, and the configuration references it with label `group`. `group.state.owners` then arrives as `state.owners` and resolves through the root `state` intercept (`GeneralCell.swift:1920-1950`). The names in `PLAN.md:51-53` are surface paths.

### `OrganizationVaultCell` (label `vault`)

**Owner-proof keys.** Each intercept requires `decision.allowed && decision.path == .ownerProof` (pattern `ScaffoldAdministratorRegistryCell.swift:195-201`). Sets declare `-w-s` through `meddleAuthorizationRequirement`. No template grant covers these keys, so no contract can.

| Key | Method | Payload → result |
|---|---|---|
| `state` | get | `{phase, refusal, stopped, sealHash, policyVersion, policyHash, statusSequence, journalCount, issuedCount, keyIsExportable, issuerDID, credentialType, genesisOpen}`. In `refused` and `storeFailed`: only `phase`, `refusal`, `stopped`, `keyIsExportable` |
| `ledger` | get | policy in force with members, journal entries, status list, and every issued credential as signed JSON bytes. Refuses with `notReady` unless `ready` |
| `genesis` | set | `{sealJSON: .data}` → `OrganizationVault.init(seal:initialPolicy:custodian:credentialType:store:)` (`OrganizationVault.swift:212`). Only in `awaitingGenesis`, only while `genesisIsOpen(now)`, only if `seal.sealHash() == deployment.expectedSealHash()` |
| `propose` | set | `{kind, …, proposer}` → `proposeRole` / `proposeRevocation` / `proposeAmendment` (`:455, :479, :498`); returns `{proposalJSON: .data, payloadJSON: .data, summary}`. Nothing is signed |
| `sign` | set | `{bundleJSON: .data, payloadJSON: .data}` → by `proposal.actionClass`: `issueRole` (`:515`), `revoke` (`:543`), `amend` (`:568`); returns `{resultJSON: .data, journalSequence}` |

- **Bytes, not objects.** Proposal, bundle and payload cross the cell boundary as `ValueType.data` holding the JSON the vault produced. A `ValueType` object round trip could change number or `Data` encoding and break the payload hash (`OrganizationVault.swift:662`).
- **After every successful `revoke` and after genesis** the cell calls `CredentialStatusRegistry.shared.accept(signedList)` before returning (`OrganizationRoles.swift:172`). The plan says "speilet til noden ved hver endring" (`PLAN.md:24`).
- **Linked identities cannot become owner.** Both cells call `IdentityLinkRegistry.shared.markOrganization(ownerUUID: owner.uuid, machineIdentityUUIDs: [])` (`IdentityLinkRegistry.swift:103`) in install.

**Operator template.** `agreementTemplate.conditions = [LookupCondition("target.admission.operator" == true)]`, `agreementAdmissionPolicy = .automaticWhenConditionsMet`, and exactly two grants.

| Key | Method | Grant | Notes |
|---|---|---|---|
| `admission.operator` | get | open before admission | true only when the requester's descriptor equals `GroupEntityRuntime.operatorKey` and `verifyRequesterIdentityControl(requester)` passes (`GeneralCell.swift:2556`) |
| `operate.state` | get | `r---` | `{phase, refusal, stopped, stoppedAt}`. Nothing else |
| `operate.stop` | set | `-w--` | `{reason}` (8–512 characters); §5 |

The operator's contract can carry only these two grants (`GeneralCell.swift:1694`). It reads no owner names, no roles and no journal.

### `GroupEntityCell` (label `group`)

- **Template.** `agreementTemplate.conditions = [LookupCondition("target.admission.admitted" == true)]`, `.automaticWhenConditionsMet`. A `target.` lookup counts as authorization-enforcing (`GeneralCell.swift:1677-1680`); the pattern is `TextAnalysisRoomCell.swift:171, 247-248`.
- **Who is admitted.** The probe is true when the requester passes `verifyRequesterIdentityControl` and their descriptor (`IdentityLinkProtocolService.descriptor(for:)`) is:
  - a member of the policy in force, by the evaluator's exact equality, when the vault is `ready`;
  - a configured founder, in every other phase.
  - The scaffold owner and role holders are never admitted here.
- **The condition is re-evaluated at every access** (`GeneralCell.swift:2497-2503`), so a removed member loses access without `removeMember`.
- **Open before admission:** `("r---", "admission.admitted")` and `("r---", "identity.describe")`. Both require proof of key control before answering. `identity.describe` returns the requester's own public descriptor and nothing else (§9, question 2).
- **Every intercept calls `validateAccess` first.** After that the only narrowing is by phase, since everyone admitted is an owner or a founder.
- **Purpose.** A set payload may carry `purposeRef`. A value outside `acceptedPurposes` is refused with `purpose_unknown` (pattern `MediaCoreContract.swift:153-156`). Accepted, all under `purpose://candidate.informasjonssystemer-gruppeentitet.`: `owns-cells`, `vault`, `genesis`, `owners`, `roles`, `revoke`, `approve`, `owner-surface`, `ownership-agreement`, `owner-onboarding`.
- **Denial form.** Sets throw `CellAuthorizationError.denied` with a `reasonCode`. Gets return `.string("denied")` (`TextAnalysisRoomCell.swift:270`).

| Key | Method | Grant | Phase | Payload → result |
|---|---|---|---|---|
| `admission.admitted` | get | open | any | boolean |
| `identity.describe` | get | open | any | requester's own descriptor |
| `state` | get | `r---` | any | see "State" below |
| `log` | get | `r---` | ready | own proposal log: events and records |
| `genesis.seal` | get | `r---` | awaitingGenesis | `{sealJSON, sealHash, founders, signedBy, genesisOpenUntil}` built from the deployment |
| `genesis.create` | set | `-w--` | awaitingGenesis | `{sealHash}`. The cell signs the seal with the requester's own identity (`OrganizationGenesisSeal.sign(as:)`, `OrganizationGenesis.swift:104`). When every founder has signed, it forwards to `vault.genesis` |
| `proposal.create` | set | `-w--` | ready | `{kind: "role.issue", subject \| recipient, role, cohort?, validUntil}`, `{kind: "role.revoke", credentialIDs}` or `{kind: "policy.amend", templateID?, addOwner?, removeOwnerUUID?}` → `{proposalID, proposalHash, proposalJSON, summary, rule, expiresAt}` |
| `proposal.approve` | set | `-w--` | ready | `{proposalID, approvalJSON}`; `decision == .approve` |
| `proposal.reject` | set | `-w--` | ready | same, `decision == .reject`; final (`GovernancePolicyEvaluator.swift:74-75`) |
| `owner.propose` | set | `-w--` | ready | `{recipient \| subject}` → `policy.amend` adding that owner |
| `agreement.template.set` | set | `-w--` | ready | `{id}` → requester's draft `selectedTemplate` |
| `agreement.propose` | set | `-w--` | ready | `{}` → `policy.amend` with the drafted template |
| `role.revoke` | set | `-w--` | ready | `{id}` (row id = credential id) → `role.revoke` proposal |
| `role.new` | set | `-w--` | ready | resets the requester's new-role draft (navigation is WP12) |
| `newRole.recipient.set`, `.validUntil.set`, `.role.set`, `.cohort.set` | set | `-w--` | ready | one draft field each |
| `newRole.submit` | set | `-w--` | ready | `role.issue` proposal from the draft |
| `newRole.cancel` | set | `-w--` | ready | clears the draft |

- **The specific keys are thin wrappers** around the same `createProposal`. The proposer is always the requester's own descriptor.
- **Drafts** are per requester uuid, held in memory, never persisted, at most 64.
- **Recipients.** `subject` is a full descriptor. `recipient` is a reference (invitation code or identity id) resolved by `GroupEntityRuntime` `recipientResolver`. With no resolver installed, `recipient` is refused with `recipient_resolver_unavailable`. WP12 installs the resolver; WP11 tests use a stub.
- **Amendments.** The cell builds the next policy itself from the policy in force: same `policyID`, `version + 1`, `previousPolicyHash`, the new owner list, and the template from `OwnershipAgreement.templates` (`OwnershipAgreement.swift:92-100`). Two owners sharing key bytes are refused (`duplicate_owner_key`).
- **State.** Built with `Object.build` (`AGENTS.md`).
  - `ready`: every key in `skeleton/gruppe-tilstander.v1.json` and `gi-rolle-tilstander.v1.json` (`newRole.*` from the requester's draft, `selectedTemplate`), plus `phase`, `stopped`, `keyIsExportable`, `keyKind`, `sealHash`. Rows in `proposals` and `roles` carry `id` (addendum item 4).
  - `awaitingGenesis`: `phase`, `keyNote`, `genesis` (as `genesis.seal`), and empty lists.
  - `refused` and `storeFailed`: `phase`, `refusal`, `keyNote`. Nothing from the stored snapshot.
- **Flow.** Events go out with `pushFlowElement` (`GeneralCell.swift:2852`), `topic` = `group.proposal.created|approved|rejected|signed|expired`, `group.genesis.created`, `vault.operate.stopped`. Content is ids only.
- **Role holders (WP13).** A holder is not admitted to this cell. The signed credential, the approver uuids and the revocation entry are all in `vault.ledger`. WP13's holder cell gets its own template and reads the ledger as the group identity (§9, question 5).

## 3. Snapshot storage, configuration and refused restore

**Where the snapshot is stored**
- It is the vault cell's persisted state, as raw bytes: `CodingKeys.snapshotData` holds the JSON of an `OrganizationVaultSnapshot` (`OrganizationVault.swift:114`). `init(from:)` reads the bytes and never decodes them, so a damaged snapshot cannot make the cell undecodable.
- The cell hands the vault an `OrganizationVaultStore` (`:158`) that calls `persist`:
  1. set the pending bytes;
  2. `resolver.persistCellSnapshot(self)` (`CellResolver.swift:690`);
  3. read back with `TypedCellUtility.loadTypedCellPublisher(with: uuid)` and compare SHA-256 of the bytes;
  4. commit, or throw `persistenceUnavailable`.
- The read-back is required: a failed write is swallowed by `storeAsTypedCell` (`CP/PersistingCells/TypedCellsUtility.swift:96-108`).
- A throwing store makes the vault refuse further signing with `stateNotStored` (`OrganizationVault.swift:628, 640-642`). The cell goes to `storeFailed`, drops the actor, and rebuilds from the last committed bytes on the next call.
- **Nothing is persisted during install.** `persistCellSnapshot` runs `ensureRuntimeReady()` (`CellResolver.swift:704, 3120-3124`), which awaits the install task already running (`GeneralCell.swift:47-66`). Restore signs nothing and never calls the store, so the vault cell's install is safe. Genesis and signing run from set intercepts, after install.
- The resolves carry no `lifecyclePolicy`, so no persisted-data TTL is tracked for them (`CellResolver.swift:774, 3107-3108`).

**How `expectedSealHash` and `credentialType` arrive**
- Both come from the deployment file named by `CELL_SCAFFOLD_GROUP_ENTITY_CONFIG_PATH`. The file is deploy configuration and holds public keys only.
- `expectedSealHash()` is computed from the file alone: `initialPolicy()` → `OrganizationGenesisSeal(anchorID:displayName:initialPolicyHash:custodianKey:founders:sealedAt:)` with `custodianKey` taken from the file → `sealHash()`, which excludes signatures (`OrganizationGenesis.swift:95-101`).
- The identity vault's key for `custodianDomain` is compared against `deployment.custodianKey`. A different key gives `custodian_key_not_expected`. The identity vault file sits under the same document root as the cell storage (`CellVapor/VaporIdentityVault.swift:613-616`), so it must not be an input to the hash.
- Nothing in the stored snapshot decides what to expect.

**Explicit restore at boot.** `GroupEntityRegistration.register` runs in the owner reconciler, after the orchestrator has restored `NamedEmitters.json` (`configure.swift:2356-2358`).
1. Check both identities against the deployment (§6). A mismatch throws before any `addCellResolve`. This keeps the resolver away from the path that deletes a persisted cell whose owner uuid differs from the resolve's owner (`CellResolver.swift:2006-2009, 2201-2213`).
2. Add the two resolves if absent (§7).
3. For each cell name with a uuid in `resolver.namedCells(requester:)`, call `restorePersistedNamedScaffoldCell(uuid:named:as:requester:authorization:)` (`CellResolver.swift:2835`; used the same way in `AdminScaffoldRuntime.swift:389-396`).
   - `.restored`: continue.
   - `.missing` → `bootRefusal = .cellStorageMissing`; `.unavailable` → `.cellStorageUnavailable`; `.rejected` → `.cellRestoreRejected`.
4. A set `bootRefusal` makes both cells start in `refused` with that code. It is logged as an error and reported through `assertRegistered`.

**Start sequence, in `installCellRuntimeBindingsForAccess`.** First match wins.

| Condition | `state.phase` |
|---|---|
| No deployment installed | `refused(deployment_missing)` |
| `bootRefusal` set | `refused(<that code>)` |
| Cell owner cannot sign, or differs from `cellOwnerKey` | `refused(cell_owner_unavailable)` / `refused(cell_owner_not_expected)` |
| No identity for `custodianDomain`, or it differs from `custodianKey` | `refused(custodian_unavailable)` / `refused(custodian_key_not_expected)` |
| Key is exportable and `allowSoftwareTestKey` is false | `refused(software_key_not_allowed)` |
| No snapshot bytes, genesis window open, founders configured | `awaitingGenesis` |
| No snapshot bytes otherwise | `refused(snapshot_missing)` |
| Bytes do not decode | `refused(snapshot_undecodable)` |
| Restore throws | `refused(<mapped code>)` |
| Restore succeeds | `ready` |

Restore is `OrganizationVault(restoring:expectedSealHash:credentialType:custodian:store:)` (`:261-267`).

**The genesis window.** `genesisOpenUntil` is absent by default, and then empty storage is always refused. The staging file sets it a few days ahead for the first creation. After that date a wiped or remapped store gives `snapshot_missing`, with no config change needed to close the door. While the window is open and the vault is `ready`, `state.genesisOpen` is true so the surface can say so.

**When the phase is `refused` or `storeFailed`**
- Install does not throw, so the cell still resolves and says why with a fixed code.
- The stored bytes are never rewritten with different content. A stop persisted in this phase writes the same bytes back.
- `genesis`, `propose`, `sign` and `ledger` throw `notReady(code)`.
- The status list is not offered to `CredentialStatusRegistry`, so role checks close after 600 s (`OrganizationRoles.swift:160, 196-197`).
- On the group cell only configured founders are admitted, and they see `phase`, `refusal` and `keyNote`.
- A cell file that cannot be read at all never reaches a phase: the resolver throws `persistedCellUnavailable` and creates nothing (`CellResolver.swift:2937-2942`). The boot step reports it as `cell_storage_unavailable`.

**When `ready`.** The cell calls `CredentialStatusRegistry.shared.accept(statusList)` and repeats it every `heartbeatInterval` (300 s). Re-accepting the same list refreshes the mirror (`OrganizationRoles.swift:175-177`).

**What this does not protect against.** Whoever controls the scaffold's disk can hand back an older complete snapshot (`OrganizationVault.swift:107-113`). The node's status mirror is in memory, so it is empty after a restart and cannot expose the rollback. The group log is a tripwire only (§4): it catches a vault file rolled back alone, and it lives on the same disk. On staging the same party also holds the key (§6).

## 4. Proposal log, approvals, one owner = one key

**The log**
- It is the group cell's persisted state, raw bytes of a `GroupProposalLog` under `CodingKeys.logData`, written with the same read-back pattern. Bytes that do not decode give `refused(log_undecodable)`.
- Every transition appends a hash-chained `GroupProposalEvent`. SHA-256 comes from `Crypto`, already a ScaffoldKit dependency.
- The vault journal is untouched. It records only signatures (`OrganizationVault.swift:673-694`).
- **No write in install.** Install registers keys and the template. `ensureStarted()` runs under the gate on the first get or set: it resolves the vault, reads `state` and `ledger`, and reconciles in memory. The result is persisted with the next mutation.

**Create.** The cell calls `vault.propose` with the requester's descriptor as proposer and stores the proposal and payload bytes as `pending`. The summary shown is the vault's own (`:472, :491`).

**Approve or reject.** Checks, in order:
1. the record is `pending` and not expired;
2. `approval.proposalHash == proposal.proposalHash()`, and `approval.decision` matches the key called;
3. `approval.approver` equals the requester's descriptor;
4. `approval.signatureIsValid()` (`OrganizationApproval.swift:142`);
5. fresh auth, all of:
   - `freshAuthEvidence` is present;
   - `evidence.challenge == GroupApprovalChallenge.challenge(proposalHash, decision, approver.uuid)`;
   - `clientDataJSON`, when the cell can parse it, carries the same challenge;
   - `performedAt` is not in the future and at most 120 s old;
   - the installed verifier returns true;
6. no decision from that `approver.uuid` is recorded (`already_decided`).

- With no verifier installed, step 5 refuses with `fresh_auth_unavailable`.
- **Why the challenge includes the decision.** The web identity's key is held by the server (`CS/Sources/App/Controllers/VaporIdentityLink.swift:511-519`), so the approval signature alone does not show what the person agreed to. With the decision in the challenge, an assertion given to reject cannot be placed in an approval. The addendum says "over forslagets hash"; this is a stricter form of the same rule (§9, question 6).
- WP12 implements the verifier with the checks listed on the protocol and builds the approval with `OrganizationApproval.signed(proposal:approver:role:decision:freshAuthEvidence:)` (`:118`). The struct is unchanged, so fixture equality with Binding holds.

**Signing**
- After each approval the cell pre-evaluates with `GovernancePolicyEvaluator.evaluate(policy:bundle:now:)` against the policy in force.
- `.clauseNotSatisfied` leaves the record `pending`. Success calls `vault.sign`.
- A reject makes the record `rejected`; nothing goes to the vault.
- A signed credential's bytes stay in the vault. The record keeps `resultRef` only.

**Error mapping from `vault.sign`**

| Vault error | Record |
|---|---|
| `refused(.policyHashMismatch)`, `payloadDoesNotMatchApprovedHash`, `refused(.proposalExpired)` | `expired`, with reason |
| `signingInProgress` (`:66`) | unchanged; caller gets `retry`. The cell's gate normally prevents it |
| `stateNotStored` (`:69`) | unchanged; cell reports degraded |
| `credentialAlreadyIssued`, `credentialNotForThisVault` (`:60, :63`) | `failed` |
| `nonceAlreadyUsed` | reconciled: `signed` if the journal holds the proposal hash |
| `stopped` | unchanged; caller gets `stopped` |

**Sweep.** On every read and write, a pending record becomes `expired` when the time is past `expiresAt`, when `proposal.policyHash` no longer matches the policy in force, or when a revocation's stored `sequence` is no longer the current sequence plus one.

**Reconcile in `ensureStarted()`**
- A pending record whose proposal hash is in the vault journal becomes `signed`. This covers a crash between the vault's store and the log's store.
- A `signed` record whose proposal hash is not in the vault journal sets `refused(vault_behind_group_log)`. This is the tripwire named in §3.

**One owner = one key**
- Membership is exact descriptor equality, the evaluator's own test.
- `ownerGroup` refuses duplicate uuids (`OwnershipAgreement.swift:139-142`). The cell and `GroupEntityDeployment.load` also refuse two owners with the same key bytes.
- The log keeps one decision per `approver.uuid`. The evaluator counts one vote per member uuid.
- No second key per person is ever added (addendum item 2).
- Risk: the descriptor includes `displayName`. If Kjetil's web identity changes display name, membership fails closed until an amendment.

## 5. The stop key

- **Where.** `operate.stop` on the vault cell, surface path `vault.operate.stop`. It is the only write grant in the vault cell's template, and the template's condition admits only the scaffold owner (§2). This is what "gis bare til scaffold-eieren" needs: a cell has one template, and a contract may carry any subset of its grants (`GeneralCell.swift:1686-1700`), so a stop grant on the group cell's template would be available to every owner, and proposal grants to the scaffold owner.
- **Who.** The requester whose descriptor equals `GroupEntityRuntime.operatorKey`, proven by key control.
- **Where `operatorKey` comes from.** `configure.swift` installs it inside the `ScaffoldOwnerResolveReconciler` closure from the closure's verified `identity` parameter (`:2392`). The owner state is not resolved earlier in boot (`:2469`), and context lookups before the release identity gate are forbidden (`:964-972`).
- **Who calls it.** The scaffold owner has no login. `GroupEntityOperatorStop.requestStop` runs in the same reconciler step when `CELL_SCAFFOLD_GROUP_ENTITY_STOP_REASON` is set. It requests the operator Agreement and sets the key as the scaffold owner, through the cell like any other caller. Stopping is therefore an ops request through HAVEN-Deploy: set the variable, restart.
- **Effect.** `stop = {receiptID, at, byUUID, reason}` is persisted with read-back, and a `vault.operate.stopped` flow event is pushed. The call is idempotent, so a variable left set does nothing on later starts.
- **While stopped**
  - `genesis`, `propose` and `sign` throw `stopped`. The refusal sits where the key is used.
  - The group cell refuses every set with `stopped` and shows `state.stopped = true`.
  - Reads still work. The status heartbeat continues, so issued roles keep working. A stop halts the group's actions; it does not revoke roles.
- **Works in every phase,** including `refused`.
- **What the scaffold owner cannot do.** No Agreement on the group cell. On the vault cell, no grant on `propose`, `sign`, `genesis`, `state` or `ledger`.
- **Resume.** Not built. The addendum approves one key (§9, question 1).

## 6. Keys on staging and the test-key label

**Two identities, both in the scaffold's `VaporIdentityVault`**

| Context | Used for | Signs |
|---|---|---|
| `entity:ifi-informasjonssystemer` | owner of both cells | contracts at admission (`GeneralCell.swift:1489-1520`) and owner-proof challenges (`:2560-2585`) |
| `entity:ifi-informasjonssystemer/custodian` | wrapped in `SoftwareOrganizationKeyCustodian` inside the vault cell | status lists, role credentials and journal entries, each after an accepted bundle |

- **Why two.** If the custodian identity owned the cells, the group key would sign a contract for every admission and a challenge for every call from the group cell to the vault cell. None of that is approved by owners or journaled. That breaks "signs exactly one thing per accepted ApprovalBundle" (`OrganizationVault.swift:8-15`) and the vault goal (`FORMAALSSPEC.md:58`). A KMS custodian also could not be a cell owner, because a cell owner must be an `Identity` that signs locally.
- **Cost.** The PDD says "Cellens eier er gruppas nøkkel" (`FORMAALSSPEC.md:66`). Here the owner is the group's cell identity, named in the deployment file, and the group key is used only by the vault (§9, question 3).
- **The custodian identity is never a requester and never a cell owner.** `load` refuses a file where the two descriptors are equal.

**No key material in the repo or in config**
- The repo change is one feature and two bindings in `CellScaffoldRuntimeIdentityRegistry`:
  - `CellScaffoldRuntimeIdentityFeature.groupEntity`, off in `productionDefault` (`:84-87`), on when the deployment variable is set. Unverified: where the flags are built from the environment; follow `identityDemoSurfacesEnabled`.
  - `binding(id: "runtime.entity-ifi-informasjonssystemer", kind: .staticRuntime, context: "entity:ifi-informasjonssystemer", purpose: ["purpose://access.audit.privacy"], phase: .startupRequired, consumers: ["InformasjonssystemerGroup", "InformasjonssystemerVault"], provisioningPolicy: .requireExisting, activationCondition: .feature(.groupEntity))`.
  - The same for `runtime.entity-ifi-informasjonssystemer-custodian`, consumer `InformasjonssystemerVault`.
  - With the feature off the default profile keeps its 28 bindings.
- The keys are generated in the staging vault by the existing offline provisioner (`CS/Sources/App/Support/CellScaffoldRuntimeIdentityProvisioner.swift`; details not read). Both public descriptors then go into the deployment file. This is a step in the HAVEN-Deploy request before deploy (addendum item 7).

**Registration never creates an identity**
- `CellResolve.init` takes the owner from `CellBase.defaultIdentityVault` with `makeNewIfNotFound: true` (`CellResolve.swift:83`). So `register` checks that same vault first, with `makeNewIfNotFound: false`, for both contexts.
- Missing → `identityNotProvisioned(context)`. Present but different from the deployment descriptor → `identityNotExpected(context)`. Either way no `addCellResolve` runs.

**The label is derived, not configured**
- `vault.state.keyIsExportable` comes from `OrganizationVault.keyIsExportable` (`:447`).
- When true, `group.state.keyNote` is exactly the approved text: "Testnøkkel på staging: gruppenøkkelen ligger i programvare i hvelvet til KMS finnes." (`skeleton/gruppe-tilstander.v1.json`). `keyIsExportable = true` and `keyKind = "software-test"` are set beside it.
- A software key will not start at all unless the file says `allowSoftwareTestKey: true`.

**Known limit.** Whoever controls the scaffold vault can sign as the group, and can replace the deployment file, the identities and the storage together (addendum, "Ærlig om testnøkkelen"). The design makes accidents and partial changes fail closed. It does not stop the scaffold owner acting on purpose.

## 7. Resolver registration and configuration samples

**Call site** in `configure.swift`, inside the reconciler closure (`:2392`):
```swift
if let deployment = try GroupEntityDeployment.load(environment: ProcessInfo.processInfo.environment) {
    try GroupEntityRuntime.install(deployment: deployment)
    try GroupEntityRuntime.install(operatorKey: IdentityLinkProtocolService.descriptor(for: identity))
    try await GroupEntityRegistration.register(on: resolver, deployment: deployment, operatorIdentity: identity)
    if let reason = Environment.get(GroupEntityOperatorStop.reasonEnvironmentKey), !reason.isEmpty {
        try await GroupEntityOperatorStop.requestStop(on: resolver, operatorIdentity: identity, reason: reason)
    }
}
```
- **Variable unset:** nothing is registered and the feature is off. That is the state of every environment without a group.
- **Variable set and the file missing, unreadable or invalid:** `load` throws and startup fails. It is never skipped.
- **Identity missing or unexpected:** `register` throws and startup fails. Today's path skips silently (`configure.swift:956-963`); this one does not go through `addCellResolveIfNeeded`.
- **Refused restore:** startup continues, the cells report the code, and an error is logged. One group's damaged storage should not take the scaffold down.
- The reconciler runs on every start, so `register` must be idempotent. `addCellResolve` throws `duplicatedEndpointName` on a second call (`ResolverAuditor.swift:273-276`).

**Inside `register`**
```swift
let names = Set(await resolver.resolverRegistrySnapshot(requester: Identity()).resolves.map(\.name))
if !names.contains(OrganizationVaultCellContract.cellName) {
    try await resolver.addCellResolve(name: OrganizationVaultCellContract.cellName, cellScope: .scaffoldUnique,
        persistency: .persistant, identityDomain: GroupEntityContract.identityDomain, type: OrganizationVaultCell.self)
}
if !names.contains(GroupEntityContract.cellName) {
    try await resolver.addCellResolve(name: GroupEntityContract.cellName, cellScope: .scaffoldUnique,
        persistency: .persistant, identityDomain: GroupEntityContract.identityDomain, type: GroupEntityCell.self)
}
// then the explicit restore from §3
```
The guard is the one `addCellResolveIfNeeded` uses (`configure.swift:984-992`). The file imports `@_spi(CellRuntimeRecovery) import CellBase`, as `AdminScaffoldRuntime.swift:6` does.

**Deployment file** (staging; public keys only):
```json
{ "anchorID": "entity:ifi-informasjonssystemer",
  "displayName": "Informasjonssystemer (Ifi, UiO)",
  "credentialType": "InformasjonssystemerRoleCredential",
  "ownershipTemplateID": "roles-one-governance-all",
  "sealedAt": "2026-12-01T00:00:00Z",
  "founders": [ { "uuid": "<Kjetils web-identitet>", "displayName": "<som i identiteten>",
                  "publicKey": "<base64>", "algorithm": "<…>", "curveType": "<…>" } ],
  "custodianKey": { "uuid": "<…>", "displayName": "<…>", "publicKey": "<base64>", "algorithm": "<…>", "curveType": "<…>" },
  "cellOwnerKey": { "uuid": "<…>", "displayName": "<…>", "publicKey": "<base64>", "algorithm": "<…>", "curveType": "<…>" },
  "allowSoftwareTestKey": true,
  "genesisOpenUntil": "2026-12-08T00:00:00Z" }
```

**CellConfiguration sample.** A test fixture only (`group-surface.sample-configuration.json`), with no `discovery` and no menu slot. WP11 ships no surface; WP12 owns `gruppe.v1.json`. The sample exists to show the label binding:
```swift
var configuration = CellConfiguration(name: "Informasjonssystemer (kontraktprøve)")
configuration.addReference(CellReference(endpoint: GroupEntityContract.endpoint, label: GroupEntityContract.label))
var elements = SkeletonElementList()
elements.append(.Text(SkeletonText(text: "Informasjonssystemer (Ifi, UiO)")))
elements.append(.Visualization(SkeletonVisualization(kind: "table", keypath: "group.state.owners")))
elements.append(.Visualization(SkeletonVisualization(kind: "table", keypath: "group.state.proposals")))
elements.append(.Visualization(SkeletonVisualization(kind: "table", keypath: "group.state.journal")))
configuration.skeleton = .VStack(SkeletonVStack(elements: elements))
```
- `group.state.owners` reaches the cell as `state.owners` and resolves under the root key `state`.
- Only existing element types are used. The attach line is the one in `AdminDashboardConfigurationFactory.swift:246`.
- The vault cell gets no configuration.

## 8. Tests

Goals come from `PLAN.md:29` and `FORMAALSSPEC.md:66, 156-158, 375, 387-388`. All suites subclass `IsolatedCellTestCase` and use `@testable import ScaffoldKit`.

**Rig, in `GroupEntityTestSupport.swift`**
- `CellBase.defaultIdentityVault = EphemeralIdentityVault()`, `CellBase.persistedCellMasterKey = Data(repeating: 0x5a, count: 32)`, and a resolver from `CellResolver.makeIsolatedForTesting()` (`Tests/FlowPlacementHomeTests/FlowPlacementHomeVenueTests.swift:34-37`).
- `resolver.tcUtility` and `CellBase.typedCellUtility` set to one `TypedCellUtility`.
- `CredentialStatusRegistry.shared.clear()` and `GroupEntityRuntime.resetForTesting()` in `setUp`.
- A "restart" helper: keep `namedCells`, make a new isolated resolver on the same document root, `setNamedCells`, run `register`, resolve with `cellAtEndpoint`. Unverified: that a second isolated resolver reads the first one's storage; the rig must confirm it in step 1.
- Composite values are compared as canonical JSON.

**Target `GroupEntityTests`** (cloud rig and CI)

| Suite · test | Covers |
|---|---|
| `GroupEntityCellTests.testBothCellsAreOwnedByTheGroupCellIdentityOnAScaffoldWithAnotherOwner` | test.ge.owns-cells: owner is the identity for `entity:ifi-informasjonssystemer`; it is not the scaffold owner, not the founder and not the custodian |
| `…testScaffoldOwnerGetsNoAgreementOnTheGroupCellAndCannotProposeARole` | owns-cells: `addAgreement` is `.rejected`; `proposal.create{kind: role.issue}` and `newRole.submit` are denied; vault journal unchanged |
| `…testScaffoldOwnerStopsThroughTheServerSidePathAndNothingIsSignedAfterwards` | owns-cells and §5: `GroupEntityOperatorStop.requestStop` succeeds; owner's create and approve refuse `stopped`; `vault.sign` called directly as the group identity refuses `stopped`; state still reads |
| `…testOperatorContractCarriesOnlyTheTwoOperateGrants` | §5: a request for `sign`, `propose` or `ledger` grants is rejected |
| `…testFounderReadsTheSealSignsItAndTheGroupExists` | genesis keys; one-founder and two-founder case |
| `…testOwnerCreatesApprovesAndTheVaultIssuesTheRole` | `PLAN.md:51-54` edges 1–4; log shows created, approved, signed; the signed credential is in `vault.ledger` |
| `…testEveryActionKeypathInTheApprovedSkeletonsHasACellKey` | reads the action keypaths from the copied `gruppe.v1.json` and `gi-rolle.v1.json`, strips `group.`, and finds each in the Explore manifest |
| `…testNewRoleDraftIsPerRequesterAndSubmitBuildsTheRoleProposal`, `…testOwnerProposeAndAgreementProposeBuildTheNextPolicy` | wrappers and amendment building |
| `…testRejectionAndPendingApprovalsAreInTheGroupLogNotTheVaultJournal` | addendum item 6 |
| `…testOneOwnerOneKeySecondDecisionFromSamePersonIsRefused`, `…testPolicyWithTwoMembersSharingAKeyIsRefused` | addendum item 2 |
| `…testApprovalWithoutFreshAuthOrWithoutVerifierIsRefused` | addendum item 3 |
| `…testAssertionGivenForRejectCannotBeUsedToApprove`, `…testStaleOrFutureFreshAuthIsRefused` | §4 step 5 |
| `…testFreshAuthVerifierCanBeInstalledOnlyOnce` | §1 |
| `…testPendingProposalExpiresWhenPolicyOrStatusListMoved` | addendum, "utløpt" |
| `…testRevocationReachesTheStatusRegistryWithoutAHeartbeatTick` | `PLAN.md:24`: registry answers `.revoked` straight after the revoke is signed |
| `…testStateCarriesTestKeyNoteWhileKeyIsExportable`, `…testStateMatchesTheGenesisFixture` | test-key label; state shape |
| `GroupEntityAuthNegativeTests.testStrangerIsNotAdmittedAndEveryKeyIsDenied` | test.cell.auth-negative, wrong requester, both cells |
| `…testProbeAnswersFalseForADescriptorWithoutKeyProof` | §2: a requester presenting a member's descriptor without the key gets false on both probes |
| `…testUnknownKeypathAndUngrantedKeypathAreDenied` | auth-negative, wrong keypath, both cells; includes a member whose contract lacks the grant |
| `…testUnknownPurposeIsRefusedAndWP12PurposesAreAccepted` | auth-negative, `purpose://prompt.unknown`; `approve` and `owner-surface` pass |
| `…testVaultCellOwnerKeysRefuseEveryoneButTheGroupCellIdentity` | no side door: founder, scaffold owner (with its contract) and stranger are denied on `state`, `ledger`, `genesis`, `propose`, `sign` |
| `…testSubmittingAnotherMembersApprovalIsRefused` | approver must be the requester |
| `…testRoleHolderIsNotAdmittedToTheGroupCell` | §2 |
| `OrganizationVaultCellTests.testGenesisOnlyWithTheSealTheConfigurationExpectsAndOnlyWhileTheWindowIsOpen` | §3 |
| `…testSoftwareKeyRefusedUnlessDeploymentAllowsTestKey` | §6 |
| `…testSignRefusesMissingBundleForeignApproverChangedPayloadAndSummaryMismatch` | `FORMAALSSPEC.md:366` at the cell, through the `{bundleJSON, payloadJSON}` decode |
| `…testStoreFailureStopsSigningAndRebuildsFromLastStoredSnapshot` | `stateNotStored` |
| `…testSecondSignWhileBusyIsReportedAsRetry` | `signingInProgress` |
| `…testNothingIsPersistedDuringInstall` | §3: install completes within a timeout with a snapshot present, and the storage write count is unchanged |
| `GroupEntityRestartTests.testIssuedRoleStatusSequenceAndNonceSurviveARestartResolvedByEndpoint` | addendum item 1, through `cellAtEndpoint` on a new resolver: revoke works, sequence continues, replayed bundle refuses |
| `…testEmptyStorageAfterTheGenesisWindowIsRefusedNotTreatedAsANewGroup` | §3: mapping removed, new resolver → `snapshot_missing` |
| `…testRestoreIsRefusedForWrongSealHashWrongCredentialTypeOrTamperedSnapshot` | §3: fixed code, bytes unchanged, sets refuse, founder sees only `phase`, `refusal`, `keyNote` |
| `…testUndecodableSnapshotBytesGiveARefusedPhaseNotAnUnloadableCell` | §3 |
| `…testRefusalCodesCarryNothingFromTheSnapshot` | a snapshot with a hostile `schema` and `credentialType` string never appears in `state` |
| `…testChangedCellOwnerOrCustodianIdentityFailsRegistrationAndLeavesStorageUntouched` | §3 step 1: the cell directory still exists afterwards |
| `…testStopSurvivesARestart` | §5 |
| `…testPendingRecordSignedInVaultIsReconciled`, `…testSignedRecordMissingFromVaultJournalRefuses` | §4 |
| `GroupEntityDeploymentTests.testExpectedSealHashIsDerivedFromTheFileAlone` | §3: changing the identity vault's custodian does not change the hash |
| `…testFileWithOperatorKeyOrAnyUnknownKeyIsRefused`, `…testDuplicateFoundersAreRefused`, `…testSetPathWithMissingFileThrows`, `…testRegisterThrowsWhenAnIdentityIsNotProvisioned`, `…testRegisterTwiceIsHarmless`, `…testProposalLogChain` | §1, §6, §7, addendum item 7 |
| `GroupEntityContractFixtureTests.testContractFilesMatchTheExploreManifest`, `…testPositiveFixturesAreAccepted`, `…testNegativeFixturesAreRefusedWithTheStatedReasonCode` | test.cell.contract-fixtures. Each fixture is `{cell, key, method, requester, payload, expect, reasonCode}`. Negative set per cell: wrong payload shape, unknown key, missing grant. Unverified: whether the repo has a shared contract validator to reuse |

**Target `AppTests`** (CI only; the cloud cannot build it)
- `GroupEntityRegistrationTests.testBothEndpointsResolveAfterConfigureWithTheGroupCellIdentityAsOwner`
- `…testStartupFailsWhenTheVariableIsSetAndTheFileOrAnIdentityIsMissing`
- `…testGroupSurvivesAnAppRestartResolvedByName`: boot, create the group, shut down, boot again, resolve `cell:///InformasjonssystemerVault`, expect `ready`. This is the only test of the `NamedEmitters.json` path (`ScaffoldOrchestratorCell.swift:1556-1631`). Unverified: that creating a named cell triggers `saveNamedEmitters`.
- `CellScaffoldRuntimeIdentityRegistryTests`: default profile still 28; feature on gives 30.
- Pattern: `withRuntime { app in }` from `Tests/AppTests/ScaffoldAdministratorRegistryTests.swift:300-342`.

**`ci/test-filter.txt`**, appended. The `---` lines give the block its own process (`ci/run-tests.sh:38-41`), because `CredentialStatusRegistry.shared`, `IdentityLinkRegistry.shared` and `GroupEntityRuntime` are process-global:
```
---
OrganizationVaultCellTests
GroupEntityCellTests
GroupEntityAuthNegativeTests
GroupEntityRestartTests
GroupEntityDeploymentTests
GroupEntityContractFixtureTests
GroupEntityRegistrationTests
---
```

**Cloud run.** `/home/user/orgrig/sk919/Sources/ScaffoldKit` is already a symlink into the repo, so new sources are visible without copying. Add the `GroupEntityTests` target to the rig's `Package.swift`, create `/home/user/orgrig/sk919/Tests`, symlink `Tests/GroupEntityTests` into it, and run through `/home/user/orgrig/dk.sh`. Only CI proves the App side.

**Evidence.** Results go to `TESTRESULT.md#owns-cells`, `#auth` and `#contract`, filled from the log files.

## 9. Open questions for Kjetil (each has a default, so work proceeds)

1. **How does a stopped group start again?** The addendum approves one key.
   - Default: nothing is built. A stop on staging stays until you decide. Starting a stop needs an explicit variable and a restart, so it cannot happen by accident.
   - Options when you want one: a config field naming the stop's receipt id, or a resume the owners approve like any other proposal.
2. **How do the public descriptors get into the deployment file?** The seal hash is derived from them, so they must be fixed before you create the group (WP18). The sequence is:
   - A. HAVEN-Deploy provisions the two group identities and puts their public descriptors in the file.
   - B. Deploy with `founders` empty. The group shows `refused(snapshot_missing)`.
   - C. Your web identity's descriptor is read with `identity.describe` and added to the file together with `genesisOpenUntil`. Restart; no new build.
   - D. You create the group.
   - Default: as listed, with template `roles-one-governance-all` and `sealedAt` set at step C. Step C is a config change and a restart after the deploy, which `PLAN.md:36` does not mention. WP11 tests use generated identities and are not blocked.
3. **May the cell owner be a group identity other than the group key?** `FORMAALSSPEC.md:66` says "cellens eier er gruppas nøkkel".
   - Default: two identities (§6). The group key then signs only what owners approved.
   - Alternative: one identity, as the PDD text says. The group key would then also sign every admission contract and every internal call, unjournaled. I would record that as a deviation from the vault goal instead.
4. **Is `vault.operate.stop` acceptable as the name?** The addendum says `group.operate.stop`.
   - Default: the key sits on the vault cell (§5), because a cell has one template and the stop grant must be the scaffold owner's alone.
   - Alternative that keeps the name: a third small cell referenced with label `group` that holds only the stop key. It costs one more cell and resolve.
5. **Where do role holders fetch their credential?** WP13 needs the signed credential, the approver names and the revocation date.
   - Default: WP13 adds a holder cell with its own template (admits the subject of an issued credential, one read key returning only the requester's own). It reads `vault.ledger` as the group cell identity. WP11 keeps the signed credentials and approver uuids available there and adds nothing holder-facing.
6. **Passkey challenge.** The addendum says the passkey signs the proposal hash.
   - Default: it signs a hash of the proposal hash, the decision and the approver (§4), and a rejection needs a passkey too. Say so if rejection should not need one.

## 10. Build sequence (small commits, branch `claude/informasjonssystemer-gruppeentitet`)

0. Bookkeeping in the PDD folder: addendum header to "godkjent" with the date Kjetil gave it; a "Planbytter" line in `STATUS.md`; the deviations in questions 3, 4 and 6 listed as awaiting his word.
1. `Package.swift`: the temporary `revision:` pin, the `integration_pins` entry and `Package.resolved`; the `GroupEntityTests` target with one placeholder test. Rig: add the target and the `Tests` symlink. This proves the rig reaches the target, and from here draft-PR CI compiles against restore.
2. `GroupEntityContract.swift`, `GroupEntityDeployment.swift`, `GroupEntityRuntime.swift`; `GroupEntityDeploymentTests` (derivation, strict keys, duplicates, loader, install-once).
3. `GroupProposalLog.swift` and the gate; chain test.
4. `OrganizationVaultCell`: raw-bytes persistence, start sequence, `state`, `genesis`; the genesis, software-key, refused-restore and no-persist-in-install tests.
5. `OrganizationVaultCell`: `propose`, `sign`, `ledger`, status accept after revoke, heartbeat; the sign-negative, store-failure and busy tests.
6. `OrganizationVaultCell`: operator template, `admission.operator`, `operate.state`, `operate.stop`; `GroupEntityOperatorStop`; the stop tests.
7. `GroupEntityCell`: template, probe, `identity.describe`, `state`, `genesis.seal`, `genesis.create`; the owner test and `GroupEntityAuthNegativeTests`.
8. `GroupEntityCell`: `proposal.*`, signing, sweep, reconcile; the flow, one-key, fresh-auth and expiry tests.
9. `GroupEntityCell`: the wrapper keys and drafts; the skeleton-keypath test and the state fixture.
10. `GroupEntityRegistration.swift` with explicit restore; `GroupEntityRestartTests`.
11. Contract files, positive and negative fixtures, `GroupEntityContractFixtureTests`, the sample configuration fixture.
12. App wiring: `configure.swift`, `CellScaffoldRuntimeIdentityRegistry.swift`, `CellScaffoldRuntimeIdentityRegistryTests`, `GroupEntityRegistrationTests`. Not buildable in the cloud; draft-PR Linux CI is the build check, and it can compile because of step 1.
13. `ci/test-filter.txt`; contract files copied to the PDD folder; the `images/README.md` deviation note (label-relative keys, added selection and draft keys, `vault.operate.stop`); results into `TESTRESULT.md#owns-cells`, `#auth`, `#contract`.
14. After Kjetil tags CellProtocol: replace the revision pin with the tag in `Package.swift`, `Package.resolved` and `ci/check_package_releases.py`. The PR stays draft until then, because the integration pin must not be merged.

Run `ci/check-value-literals.sh` before each push (`AGENTS.md`).

## Appendix: critique points not adopted as written

Every other point in the three critiques was checked against the code, found valid and resolved above.

| Point | Decision | Why |
|---|---|---|
| Keep the snapshot in a separate store that the resolver's owner refresh and TTL deletion cannot touch (critique 1 item 2, critique 2 item 2) | Not adopted | The resolver owns encryption and lifecycle for persisted cells (`CellResolver.swift:685-688`), and a second store would sit on the same disk under the same operator. The delete path is closed another way: registration refuses a changed identity before any resolve exists, no TTL is tracked without a `lifecyclePolicy`, and a deleted cell comes back as `snapshot_missing`, never as a new group. A test covers the changed-identity case |
| Store a high-water mark outside the cell's file (critique 1 item 4) | Claim removed; mark not built | The critique itself notes it is only an obstacle unless the store is out of the scaffold owner's reach, and staging has no such store. The `status_sequence_rolled_back` claim is gone, §3 states the limit, and the group log is kept as a tripwire for a vault file rolled back alone |
| Admit role holders to the group cell and add a holder read key there (critique 3 item 3) | Moved to WP13, vault side kept in WP11 | A cell has one template, so a holder's contract could carry proposal grants. That is the same defect the critiques raise for the scaffold owner. The need is real: `vault.ledger` now returns signed credentials with approver uuids, and question 5 fixes where the holder cell goes |
| Fail startup whenever the runtime binding is declared and the environment is release or staging (critique 3 item 13) | Adopted in a different form | The bindings are behind a feature that is on only when the deployment variable is set, so production is not forced to carry a group. With the variable set, a missing file or identity fails startup everywhere. A staging deploy that forgets the variable is caught by the deploy request's check that the endpoint resolves, not by CI |
| A temporary `revision:` pin "is rejected unless added to `integration_pins`" (critique 2 item 7) | Adopted, with one correction | `integration_pins` already has a `CellProtocol` entry for another revision (`ci/check_package_releases.py:17-20`). It is replaced, not added |
| WP11 should make genesis possible after a single deploy (critique 3 item 7) | Partly | The genesis keys are in WP11. The founder's descriptor still has to enter the deployment file before genesis, because the seal hash must not come from storage. That is a config change and a restart, stated in question 2 |
