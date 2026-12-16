# Group entity in CellBase: the design to build (revised after three reviews)

Nothing was compiled or run. This revision rests on the previous design, three critiques (security, buildability, friction), and my own reading of the code at the commits below to check each critique point. 44 points were raised; 39 are resolved in the text, 5 are rejected or answered differently (appendix).

Citation keys: `CP:` is CellProtocol `Sources/CellBase/` at origin/main 1d07a40. `CS:` is CellScaffold `Sources/ScaffoldKit/GroupEntity/` at e25e860c. `D§n` is `wp11-design.md`. `FS:` is `FORMAALSSPEC.md`.

**On #119 and what is actually hanging**
- CellProtocol PR #119 ("Organization vault: store and restore") exists and is merged as `0a0c138`. The latest tag is `2026.9.18`.
- CellScaffold has no pull request for `claude/informasjonssystemer-wp11`. CellScaffold's own #119 is an unrelated change. That is why "#119" looks missing from the scaffold side.
- CellScaffold main (cb0b38f0) has no group-entity file at all, and pins CellProtocol by revision `dc1de6f` (`Package.swift:131`, `Package.resolved`), not by tag. No `2026.9.19` tag is needed; it is dropped from the plan.
- The local WP11 branch is at d3d667c3, three commits ahead of origin (e25e860c): the WP12 passkey verifier, the recipient resolver and a draft App adapter. **These three commits exist only in this container and must be pushed first** (§12 step 1).
- CellProtocol has a remote branch `claude/medlemsbevis-gruppe` that is not fetched locally. Its code was not read.

**Base and what changed in this revision**
- The base is unchanged: security-first, groups as data, Informasjonssystemer keeps its names.
- A node ledger in CellBase (signed, hash-chained) now carries cell UUIDs, definitions of runtime groups, stops and genesis windows. It replaces the host-written storage index.
- The vault is bound by cell instance, not by a signature the caller could make itself.
- One host per resolver; cells reach their group through their own resolver, not a process static.
- The directory cell is built before the scaffold switches over, so describe, declare, stop, resume and trust listing need no restart.
- The scaffold work starts from main, and the old `ScaffoldKit/GroupEntity` never reaches main.

## 1. Goal and non-goals

**Goal**
- A group entity is a CellBase feature: `import CellBase`, one host object per resolver, no group-specific Swift.
- Any number of groups run in one process, each with its own owner identity, organization key, storage, refusal state and stop.
- A group is data. It is declared (a definition file, or a node-owner call at runtime) or created from a surface with one passkey gesture.
- Every guarantee the WP11 cells give today survives (§2). Five get stronger: owner drift refuses instead of deleting, writes are verified, status rollback is refused after restart, a stop is node-signed, and a lost cell file is never read as an empty group.
- CellScaffold keeps only host concerns: Vapor wiring, WebAuthn, account lookup, the identity manifest.
- A consumer (membership proof, student quota, Palazzo) lists a group for its own trust context with one call and reads status from another node.

**Non-goals**
- No change to the notary core: `OrganizationVault`, the evaluator, snapshot/restore checks, `OrganizationKeyCustodian` (`CP:Organization/OrganizationVault.swift:17-47, 182-191`).
- No new Agreement condition type (`CP:Agreement/Condition/ConditionType.swift:6-16`) and no new skeleton element type.
- No WebAuthn, Vapor or Fluent in CellBase.
- No production key custody (KMS/HSM). The protocol is delivered; the software test key is the only implementation.
- No vault on another node than its group cell. `binding.prove` from the previous design is withdrawn (§4).
- No hosting of group cells in Python or Go in this delivery (§11, decision 3).
- No UUID addressing of group cells from outside; names stay the address.
- No defence against look-alike names beyond case, width and whitespace folding (§7).

## 2. Threat model and guarantees

| # | Guarantee | Mechanism | Test |
|---|---|---|---|
| G1 | The vault signs exactly one thing per accepted bundle | Unchanged actor, `signingInProgress` and nonce guard (`CP:Organization/OrganizationVault.swift:66-71, 182-191`) | Existing `OrganizationVaultTests`; migrated signing suite; concurrent-approval test |
| G2 | The storage owner cannot forge, alter or reorder a group's journal | Restore re-derives from custodian key and approvals (`CP:Organization/OrganizationVault.swift:95-113`); the expected seal hash comes from the trust anchor, never from group storage (§6) | Migrated restart tests; "storage swapped under a valid anchor" |
| G3 | A lost or emptied cell file is never a new group | The node ledger records both cell UUIDs when the cells are created. A recorded cell that storage does not hold refuses `storage_missing` at every start, inside the genesis window too. Genesis needs "no cell record" and an open window | Migrated deployment tests; "recorded, file gone, window open"; "ledger unavailable is not empty" |
| G4 | A refused restore fails closed and rewrites nothing | Fixed codes (`CS:GroupEntityContract.swift:115-157`), no write during install, refusal held per group | Migrated hardening suite; "one refused, one ready" |
| G5 | One owner = one key, one decision per owner | Descriptor match (decision 5); per-cell `GroupMutationGate` (`CS:GroupProposalLog.swift:175`) | Migrated auth-negative suite |
| G6 | An approval binds proposal, decision and approver, max 120 s old | `GroupApprovalChallenge` (`CS:GroupEntityRuntime.swift:39-58`). Production hosts have no clock parameter. A test host has one, fixed at construction, and every state it serves carries `testHost: true` | Migrated proposal suite; "production host has no clock to widen"; "test host is marked and refuses non-exportable custody" |
| G7 | Another group on the node cannot read, sign for, refuse or starve group A | One table per resolver, keyed by owner signing-key fingerprint; one host per resolver; first registration of a key wins with its adapters; duplicate anchor, owner key, custodian key or cell name refused; per-group caps | Two-group suite; "second host on one resolver refused"; "A's status list under B's DID refused" |
| G8 | Nothing in storage selects the group | The cell looks itself up by its proven owner key in its own resolver's table; the stored anchor ID can only cause `group_binding_mismatch` | Binding-mismatch test |
| G9 | The operator can stop and resume but cannot sign, issue or read owner data | Operator template carries only `operate.*` grants (`CS:GroupEntityContract.swift:31-34`); custodian key never owns a cell | Migrated operator-stop suite; resume and cross-group stop tests |
| G10 | Start and restore never create an identity and never delete storage | Owner policy stored on the resolve and honoured at all four sites (§3.1 fix 2). Identities are created only by two explicit acts: `prepareDeclared` (node owner) and `create.confirm` (after fresh auth) | Migrated registration tests; "mistyped context mints nothing"; "owner drift refuses, live and stored"; "refresh-from-vault leaves group resolves alone" |
| G11 | A failed write is never reported as stored | `persistCellSnapshotVerified` over `VerifiablePersistedState` (§3.1 fix 3) | Failing-storage and crash-point tests |
| G12 | A software key never starts silently | `KeyCustodyRequirement` in the definition plus an acknowledging custody type; state always carries `keyNote` | Migrated key-note tests |
| G13 | The group cell talks only to its own vault instance | Before any `get`/`set` the group cell compares the cell its resolver returns at the vault name with the UUID and owner UUID the host recorded for this group. Same-process only | "Other cell at the vault name refused before any call" |
| G14 | A rolled-back status list is refused on relying nodes after restart | High-water mark per issuer DID, loaded into `CredentialStatusRegistry` by the host before any cell serves (§3.1 fix 6); relying nodes are fed by `status.list` (§8) | Status-rollback test across a restart; mirror test between two resolvers |
| G15 | Withdrawn | The recovery authorization is an empty token (`CP:Cells/CellResolver/CellResolverProtocol.swift:70-73`) and scopes nothing. See stated limits | none |
| G16 | A ledger record cannot be forged, altered or reordered without the node key. With external anchoring a dropped tail is also refused | Hash-chained records under a head signed by the node owner; founders hold a receipt; `groups.verify` reports a receipt newer than the live head as `truncated` | Forged, altered, reordered records; truncation with and without external anchor; receipt check |
| G17 | Creating or declaring a group grants no trust | Listing in TrustedIssuers is a separate node-owner act (FS:63-64) | "New group's credential fails `ProvedClaimCondition` until listed" |
| G18 | A stop cannot be lifted by editing or restoring the vault cell's file | Stop and resume are node-signed ledger records; at start the ledger decides. A stop in cell state without a ledger record also stays stopped | "Pre-stop cell file restored, still stopped"; "stop field stripped, still stopped" |
| G19 | A stop or required group named in configuration cannot fail open | Unknown anchor in the stop list, a missing identity or a wrong key throws at start, as today (`CS:GroupEntityRegistration.swift:79-99`) | "Typo in stop anchor stops startup" |

**Stated limits**
- Whoever holds the disk, the identity vault and the configuration can replay a complete older state of everything. G14 and external anchoring make that visible on other nodes.
- Without external anchoring (`same_node` tier), cutting the ledger back to an older signed head passes local verification. The newest groups then answer `not_registered` and a runtime stop recorded after that head is gone. Only a stop carried in configuration survives the storage owner on that tier. Founders' receipts expose the cut.
- With a software custodian the operator holds the key.
- A single-owner group has no defence against its one key.
- In-process host code is trusted. The resolver's recovery SPI can restore any name for code that imports it; the group host uses it only for names in the ledger and the definitions.
- `TrustedIssuerCell` reads `CredentialStatusRegistry.shared`, a process singleton. Two hosts in one process share status mirrors.

## 3. Module layout in CellProtocol

### 3.1 Core fixes (each its own PR with tests)

1. **Idempotent decoder registration.** `public func registerPersistedCellType(_:) throws` on `CellResolver`; `addCellResolve` calls it before `storeNamedResolve`. Today a second persistent name for one type throws `duplicatedCodingName` after the resolve is stored (`CP:Cells/CellResolver/CellResolver.swift:2673-2701`, `CP:PersistingCells/Codable/CellJSONCoder.swift:16-19`).
2. **Resolve owner policy, stored on the resolve.**
   - `CellResolve` gains `let ownerPolicy: CellResolveOwnerPolicy` and an initialiser that takes the owner `Identity` explicitly instead of reading `CellBase.defaultIdentityVault` (`CP:Cells/CellResolver/CellResolve.swift:83-86`).
   - `.strict` means: never create an identity, never replace the owner, refuse on mismatch. The default is today's behaviour.
   - Honoured at all four sites: identity creation in `CellResolve.init` (`:83`); the live-cell unregister (`CellResolver.swift:1992-1993`); the stored-cell delete (`:2005-2009`); and `refreshNamedResolveOwnersFromCurrentVault` (`:2706-2718`, called from CS `configure.swift:1152`), which skips strict resolves.
3. **Verified persist.**
   - `public protocol VerifiablePersistedState { func persistedStateDigest() throws -> Data }`, implemented by both group cells and the directory cell over their canonical coded state.
   - `persistCellSnapshotVerified` writes, reloads through storage and compares digests. It throws on mismatch, on `.unavailable` and when the write itself failed; `persistCellSnapshot` returns `true` even then (`CellResolver.swift:690-730`, `CP:PersistingCells/TypedCellsUtility.swift:102-109`).
   - `LargeStackCoding` moves from ScaffoldKit into CellBase and wraps the encode and the read-back. Whether these cells need it on a default Linux stack is measured in the gate, not assumed.
4. **A cell knows its resolver.** The resolver sets a weak `owningResolver` on every `GeneralCell` it creates or loads, before `ensureRuntimeReady`. `GeneralCell.requireSigningOwner(in vault:)` is built from `identity(forUUID:)`, `signingPublicKeyFingerprint` and `proveControl` (`CP:Identity/IdentitySigningChallenge.swift:167, 219`). It replaces `PaymentGateOwnerIdentitySupport.requireSigningIdentity` and the two reads of `CellBase.defaultCellResolver`/`defaultIdentityVault` (`CS:GroupEntityCell.swift:420-423`, `CS:OrganizationVaultCell.swift:407-411`).
5. **TrustedIssuers keeps what it is told.**
   - `TrustedIssuerCell` persists with fix 3 after every accepted upsert. It has coded state but no persist call of its own today.
   - New key `trustedIssuers.issuer.addContext {issuerId, contextId}` merges. `issuer.upsert` replaces the whole profile (`CP:VerifiableCredentials/TrustedIssuerCell.swift:613-628`), so two consumers would overwrite each other.
6. **Status high-water mark.**
   - `CredentialStatusRegistry.highWaterMarks() -> [String: Int]` and `restoreHighWaterMarks(_:)`; `accept` refuses a lower sequence. `sequence` is `Int` (`CP:Organization/OrganizationRoles.swift:86`). `clear()` clears the marks too.
   - The marks are loaded by the host at construction, before any cell can offer a list, and saved in the node anchor store (§5). They are not restored lazily inside a cell.
7. **`CellBaseTestSupport` library product.** In-memory storage with byte-level tamper and failure switches, an accepting verifier, and the test-host initialiser (§5). Palazzo, the scaffold and the membership branch can import it.

### 3.2 New directory `Sources/CellBase/Organization/GroupEntity/`

Class names `OrganizationVaultCell` and `GroupEntityCell` are kept so stored type names still decode.

| File | Origin | Contents |
|---|---|---|
| `GroupAnchor.swift` | new | `GroupAnchor`, `GroupNames`, hand-written Codable that validates |
| `GroupDefinition.swift` | `CS:GroupEntityDeployment.swift`, reworked | `GroupDefinition`, `GroupRoleCatalogue`, `KeyCustodyRequirement`, `GroupTrustAnchor`, `identityContexts` |
| `GroupMessages.swift` | new | `GroupMessageTable`: code to sentence, per definition; a neutral English table ships |
| `GroupEntityContract.swift` | moved | Key names, `GroupEntityRefusal`, schema; the constants at `CS:GroupEntityContract.swift:17-18, 39-48, 97-111` are deleted |
| `GroupApprovalChallenge.swift`, `GroupProposalLog.swift` | moved as is | |
| `GroupHostProtocols.swift` | `CS:GroupEntityRuntime.swift:17-37`, plus new | Host protocols and refusing defaults (§5) |
| `GroupNodeLedger.swift` | new | Record, head, receipt, verdict function (pure) |
| `GroupEntityHost.swift` | replaces `GroupEntityRuntime` and `GroupEntityRegistration` | `GroupEntityHost`, `GroupHostAdapters`, `GroupRegistrationReport`, the per-resolver table |
| `OrganizationVaultCell.swift`, `GroupEntityCell.swift` | moved with changes | §4, §8 |
| `GroupOperatorControl.swift` | `CS:GroupEntityOperatorStop.swift` | stop and resume; no environment key |
| `GroupDirectoryCell.swift` | new | Node-level cell: describe, declare, stop, trust, creation |
| `GroupTrustListing.swift`, `GroupStatusMirror.swift` | new | Consumer helpers |
| `GroupSurfaceConfiguration.swift` | new | The approved owner surface, parameterised by `GroupNames` |

### 3.3 Types and signatures

```swift
public struct GroupAnchor: Hashable, Sendable, Codable {   // init(from:) calls init(validating:)
    public let id: String                         // "entity:<slug>", slug [a-z0-9-]{3,48}
    public init(validating id: String) throws
    public var ownerContext: String { get }       // == id
    public var custodianContext: String { get }   // id + ":custodian"
}
// Runtime-created anchors are "entity:g-<slug>". The "g-" prefix is reserved for them.

public struct GroupNames: Equatable, Sendable, Codable {
    public let group: String                      // default "Group-<slug>"
    public let vault: String                      // default "GroupVault-<slug>"
    public init(derivedFrom anchor: GroupAnchor)
    public init(validatingGroup: String, vault: String) throws
}

public enum GroupRoleCatalogue: Equatable, Sendable, Codable {
    case closed([GroupRole])                      // wire: {"mode":"closed","roles":[{"id":..,"label":..}]}
    case open                                     // wire: {"mode":"open"}
}
public enum KeyCustodyRequirement: String, Sendable, Codable { case nonExportableRequired, softwareTestKeyAllowed }
public enum GroupTrustAnchor: Equatable, Sendable {
    case pinned(genesisOpenUntil: String?)        // definition came from the start-time files
    case nodeLedger                               // declared or created at runtime
}

public struct GroupDefinition: Equatable, Sendable {
    public let anchor: GroupAnchor
    public let names: GroupNames
    public let displayName, credentialType, ownershipTemplateID, sealedAt, timeZoneID: String
    public let initialRoles: GroupRoleCatalogue
    public let purposePrefix: String
    public let founders: [IdentityPublicKeyDescriptor]
    public let custodianKey, cellOwnerKey: IdentityPublicKeyDescriptor
    public let keyCustody: KeyCustodyRequirement
    public let messages: GroupMessageTable
    public let trust: GroupTrustAnchor
    public init(validating draft: Draft) throws
    public static func decode(_ data: Data) throws -> GroupDefinition   // strict unknown-key check
    public func canonicalFileData() throws -> Data
    public func expectedSealHash() throws -> Data
    public func definitionHash() throws -> Data                         // excludes initialRoles, messages, trust
    public static func identityContexts(of definitions: [GroupDefinition]) -> [GroupIdentityContext]   // pure, no host
}

public final class GroupEntityHost: @unchecked Sendable {              // CellResolver is not Sendable
    public init(resolver: CellResolver, identityVault: IdentityVaultProtocol,
                nodeOwner: Identity, adapters: GroupHostAdapters) async throws
    public func start(declared: [GroupDefinition], options: GroupStartOptions) async throws -> GroupRegistrationReport
    public func prepareDeclared(_ request: GroupDeclarationRequest) async throws -> GroupDefinition
    public func declare(_ definition: GroupDefinition) async -> GroupStatus
    public func openGenesis(for anchor: GroupAnchor) async throws      // fixed 24 hours, a ledger record
    public func status(of anchor: GroupAnchor) async -> GroupStatus?
    public var protectedCellNames: Set<String> { get async }
    public func listTrust(for anchor: GroupAnchor, context: GroupTrustContext) async throws
    public func mirrorStatus(issuerDID: String, from endpoint: String) async throws
}
public struct GroupStartOptions { public var optional: Set<GroupAnchor>; public var configStops: [GroupAnchor: String] }
public enum GroupStatus: Equatable, Sendable { case ready, awaitingGenesis, stopped, refused(GroupEntityRefusal) }
public struct GroupTrustContext { public let contextID, claimPath: String; public let requireRevocationCheck: Bool }

public struct GroupLedgerRecord: Codable, Equatable, Sendable {        // canonical bytes via CanonicalPayloadEncoder
    public let sequence: UInt64
    public let previousRecordHash: Data
    public let anchor: GroupAnchor
    public let kind: Kind       // declared | reserved | released | cells | active | abandoned | genesisOpened | stopped | resumed
    public let definition: Data?                 // canonical definition; on declared and reserved
    public let definitionHash, sealHash: Data?
    public let groupCellUUID, vaultCellUUID: String?   // only on a cells record
    public let actor: IdentityPublicKeyDescriptor      // creator or node owner
    public let reason: String?                   // stopped
    public let expiresAt: String?                // reserved, genesisOpened
    public let createdAt: String
}
public struct GroupLedgerHead: Codable, Equatable, Sendable { sequence, headHash, nodeKey, signature }
public struct GroupFoundingReceipt: Codable, Equatable, Sendable { seal, record, head }
public enum GroupLedgerVerdict: String, Sendable { case valid, brokenChain, badSignature, sequenceRegression, unknownNodeKey }
public func verifyGroupLedger(records:head:nodeKey:) -> GroupLedgerVerdict
```

- `start` is idempotent for equal definitions; the boot calls it twice (CS `configure.swift:2494, 2652`). It throws for configuration faults on a group not listed as optional: missing identity, wrong key, name collision, definition conflict, an unknown anchor in `configStops`, or a config stop that did not take on a group that is not refused. Storage that cannot be restored does not throw; the group answers with its refusal code, as today.
- A second host on the same resolver throws `host_already_attached`. A second registration of an owner key keeps the first entry and its adapters.
- `listTrust` returns nothing `Sendable`-sensitive; `ValueType` is not `Sendable` (`CP:ValueTypes/ValueType.swift:11`), so payloads never cross the host's API.
- The package is at tools-version 5.8; the declarations are written to be correct in Swift 6 language mode too.

**New refusal codes:** `group_binding_mismatch`, `not_registered`, `definition_conflict`, `vault_binding_mismatch`, `storage_missing`, `ledger_unavailable`, `ledger_invalid`, `key_store_not_durable`, `creation_closed`, `creation_limit`, `display_name_taken`, `owner_descriptor_label_differs`, `host_already_attached`. Each is a fixed string and carries nothing from storage.

## 4. Addressing and coexistence of many groups

**Names and identities**
- Each group has two `.scaffoldUnique` persistent cells at `cell:///<names.group>` and `cell:///<names.vault>`.
- Informasjonssystemer gives its two existing names, so `cell:///InformasjonssystemerGroup` and the approved skeleton are untouched. Its identity contexts `entity:ifi-informasjonssystemer` and `…:custodian` equal today's constants (`CS:GroupEntityContract.swift:45, 48`).
- Each group has two identities: a cell owner and a custodian. The custodian never owns a cell and is never a requester.

**Checks before any resolve is added**
- No two groups share an anchor, a cell name, a `cellOwnerKey`, a `custodianKey` or a folded display name.
- No group name collides with a name the resolver knows under another type. The host registers every name it has ever recorded (declared, reserved, abandoned, refused) as protected in the resolver.
- Both identities exist in the host's identity vault and match the definition. Nothing is created.

**How an instance finds its group**
- Cells are built with `init(owner:)` only (`CP:Cells/CellResolver/CellResolve.swift:69-74`).
- The table lives on the resolver. A cell reaches it through `owningResolver` (fix 4), never through a static.
- At each access the cell proves its owner key against the host's identity vault and looks up the entry by fingerprint. The lookup is not done once inside `installCellRuntimeBindingsForAccess`: a throw there makes restore return `runtimePreparationFailed` and blocks persistence (`CP:Cells/GeneralCell/GeneralCell.swift:2176-2189`). No entry yields `not_registered`, which clears when the entry arrives.
- After the first successful lookup the cell stores `groupAnchorID`. A later disagreement refuses `group_binding_mismatch`. The cell never falls back to anything in its own storage.

**Group cell to vault cell**
- The entry holds `vaultCellUUID` and `groupCellUUID`, set by the host when it restores or creates the cells.
- The group cell asks its own resolver for the cell at the vault name and compares that cell's `uuid` and owner UUID with the entry before the first `get` or `set`. A mismatch refuses `vault_binding_mismatch`. No class cast is needed, and the owner identity is handed to nothing else. This replaces the cast at `CS:GroupEntityCell.swift:431-434` and is at least as strong.
- `binding.prove` is withdrawn. The group cell calls the vault as the shared owner with a signing-capable handle (`CP:Identity/Identity.swift:284-289`), so anything answering at the name could sign the nonce itself. A vault on another node needs a key the caller never holds and a signature on every answer; that is a later design.

**Restore after restart**
- Name-to-UUID mapping in the resolver is memory only. The ledger is the authority:
  - a `cells` record and the file present: restore by UUID through `restorePersistedNamedScaffoldCell`;
  - a `cells` record and the file missing: `storage_missing`, never genesis;
  - no `cells` record: the cells have never existed on this node. New cells are built only when the trust anchor allows genesis, and a `cells` record is appended with a verified persist before either cell serves;
  - ledger unreadable: `ledger_unavailable` for every group. It is never read as empty.
- A host may add a second authority (`additionalNameAuthority`, §5). If either says "mapped", the name is mapped. The scaffold keeps its own mapping this way.

**Isolation**
- Refusal and stop are fields of the entry. One damaged group refuses only itself; today one value refuses both cells for the life of the process (`CS:GroupEntityRegistration.swift:118, 358-374`).
- Draft and pending caps (64 each) are per cell instance.
- Tests still run serially with a full reset in `setUp`/`tearDown`, and the scaffold keeps its process-isolation entry. `CredentialStatusRegistry.shared`, `IdentityLinkRegistry.shared` and the `CellBase` statics the rig sets are process-wide.

## 5. Host protocols and defaults

```swift
public struct GroupHostAdapters {
    public init(freshAuth: any GroupApprovalFreshAuthVerifying,      // CS:GroupEntityRuntime.swift:17, unchanged
                recipients: any GroupRecipientResolving,             // :32, unchanged
                custody: any OrganizationKeyCustodyProviding,
                nodeAnchor: any GroupNodeAnchorStoring,
                ledgerAnchoring: GroupLedgerAnchoring,
                creation: GroupCreationPolicy,
                delivery: any GroupCredentialDelivering,
                additionalNameAuthority: (any GroupNameAuthority)? )
}
public protocol OrganizationKeyCustodyProviding: Sendable {
    var durability: GroupKeyDurability { get }                        // .durable | .ephemeral
    func custodian(for anchor: GroupAnchor, expecting key: IdentityPublicKeyDescriptor) async throws -> any OrganizationKeyCustodian
    func provision(for anchor: GroupAnchor) async throws -> GroupProvisionedKeys
    func discard(for anchor: GroupAnchor) async throws                // only keys never used in a seal
}
public protocol GroupNodeAnchorStoring: Sendable {                    // directory cell UUID, last head, status high-water marks
    func load() async -> GroupNodeAnchorLookup                        // .none | .found(GroupNodeAnchor) | .unavailable
    func store(_ anchor: GroupNodeAnchor) async throws
}
public enum GroupLedgerAnchoring { case external(any GroupLedgerHeadAnchoring); case sameNode(acknowledging: SameNodeTrustTier) }
public enum GroupCreationPolicy { case closed; case nodeOwnerApproval(maxGroupsPerCreator: Int)
                                  case credential(type: String, trustContext: String, maxGroupsPerCreator: Int) }
```

Every parameter except the last is required. The shipped values make each choice one line and fail closed.

| Adapter | Shipped in CellBase | Effect |
|---|---|---|
| Fresh auth | `RefusingFreshAuthVerifier()` | Every approval and creation refuses `fresh_auth_unavailable` |
| Recipients | `NoRecipientDirectory()` | `recipient_resolver_unavailable`, as today |
| Custody | `SoftwareTestKeyCustody(vault:durable:acknowledging: .exportableTestKey)` over `SoftwareOrganizationKeyCustodian` | Serves only `.softwareTestKeyAllowed` groups; state carries `keyNote` |
| Node anchor | `FileGroupNodeAnchorStore(directory:)`, Foundation only | One small file outside cell storage. `.unavailable` refuses with `ledger_unavailable` |
| Ledger anchoring | `.sameNode(acknowledging: .pinOnSameDisk)` or `.external` | The tier is shown in `groups.policy` and in each group's state |
| Creation | `.closed` | The directory refuses `create.*` with `creation_closed` |
| Delivery | `HolderFetchOnly()` | The holder reads the credential through `credentials.mine` (§8) |
| Extra name authority | none | A host that keeps its own name mapping adds it here |
| Clock | Not a parameter | `Date()` |

- `NoStoredCells()` from the previous design is gone. There is no adapter left whose default could turn a restart into a new group.
- Adapters are fixed per host and stored in each entry.
- **Test host.** `GroupEntityHost(testing:…, clock:, heartbeat:)` lives in `CellBaseTestSupport`. The clock is fixed per entry at construction; there is no process-wide setter. A test host stamps `testHost: true` into every state and refuses any group whose custody is `nonExportableRequired`. The accepting verifier marks its evidence method `test`. Today's override is an internal static (`CS:GroupEntityRuntime.swift:186-191`); this is no easier to reach by accident and is visible when reached on purpose.
- Resolver test helpers are `#if DEBUG` (`CP:Cells/CellResolver/CellResolver.swift:222-229`), so the group suites run in debug builds. No release-mode claim is made.
- The heartbeat interval (today `GroupEntityRuntime.heartbeatInterval`) is a constant in production and a parameter of the test host.

**What a host can weaken:** approvals (a weak verifier), custody (visible), the ledger tier (visible), availability.

**What a host cannot weaken:** the evaluator and quorum; store-before-release; seal verification; one decision per owner; the 120-second bound; refusal codes; per-group isolation; the rule that start and restore create no identity and delete no storage.

## 6. Trust anchor and restore

The seal contains the custodian key, and restore verifies journal, status list and credentials against it. The anchor supplies only the expected seal hash and the answer to "may this be a new group".

**The node ledger**
- One append-only chain of `GroupLedgerRecord` under a head signed by the node owner's key. It is held in `GroupDirectoryCell`'s state and persisted with a verified write. The directory cell's UUID and the last head are in the node anchor store.
- At construction the host verifies chain and head against the node owner's public key from the identity vault, not from cell storage. Every append goes through one gate, so two concurrent appends cannot share a sequence.
- With `.external` anchoring the head is published after every append; a local head older than `latest()` refuses the ledger (`sequenceRegression`). With `.sameNode` the tier is `same_node` and the truncation limit in §2 applies.
- A ledger that fails verification refuses every group that depends on it: all tier-2 groups, and tier-1 groups that have a `cells` record expected. A tier-1 group whose ledger is invalid is refused, not re-founded.

**Tier 1, `pinned`** (definition in the start-time files)
- The seal hash is computed from the definition, which arrives from outside cell storage and outside the identity vault (D§3).
- Genesis needs no `cells` record and an open window. The window is `genesisOpenUntil` in the file, or a `genesisOpened` ledger record made by the node owner with a fixed 24-hour expiry.
- Informasjonssystemer uses this tier.

**Tier 2, `nodeLedger`** (declared at runtime, or created from the surface)
- The canonical definition is stored in the `declared` or `reserved` record and checked against `definitionHash` in the signed chain. Restore takes `credentialType` and founders from there, outside the vault snapshot (`CP:Organization/OrganizationVault.swift:258-260`).
- The expected seal hash is the record's `sealHash`.
- When the same definition later appears in the start-time files, the group is pinned from then on.
- A `GroupFoundingReceipt` is returned at founding. `groups.verify` compares it with the live ledger: a different record is `mismatch`, a receipt head above the live head is `truncated`.

**Stops**
- `stopped` and `resumed` are ledger records. At start a group whose last such record is `stopped` starts stopped, whatever the vault cell's file says. A stop found only in cell state also stays stopped.
- Stops from configuration are applied by `start` before any cell serves and are re-applied at every start while configured.
- Resume re-runs restore verification before the vault serves again.

**Crash during creation**
- `reserved` is appended before keys are provisioned, `cells` before either cell serves, `active` after genesis.
- At start, a group with `cells` but no `active` whose stored seal matches gets `active` appended. Any other incomplete creation gets `abandoned`; its cells are left in place and never served, its keys are discarded through custody, and its anchor and names are never reused.

**Backstop at relying parties.** TrustedIssuers names the group by issuer DID. A swapped group has another custodian key and is not trusted. Fix 6 turns a status rollback into a refusal on other nodes.

## 7. Creating a group

### Developer API (once per host)

```swift
import CellBase

let host = try await GroupEntityHost(
    resolver: resolver, identityVault: vault, nodeOwner: scaffoldOwner,
    adapters: GroupHostAdapters(
        freshAuth: WebAuthnGroupApprovalVerifier(manager: webAuthn, store: passkeys),   // CellScaffold library
        recipients: AccountRecipientDirectory(app),                                     // host code
        custody: SoftwareTestKeyCustody(vault: vault, durable: true, acknowledging: .exportableTestKey),
        nodeAnchor: FileGroupNodeAnchorStore(directory: configDirectory),
        ledgerAnchoring: .sameNode(acknowledging: .pinOnSameDisk),
        creation: .closed,
        delivery: HolderFetchOnly(),
        additionalNameAuthority: orchestrator.groupNameAuthority))

let files = try definitionFiles.map { try GroupDefinition.decode(Data(contentsOf: $0)) }
let report = try await host.start(declared: files, options: .init(configStops: stopsFromEnvironment))
```

That is the whole integration. The host registers `cell:///Groups`, every declared group and every verified ledger group, and protects their names in the resolver.

### Declared group, without a restart

1. The founder opens "Groups" and reads their descriptor from `identity.describe` on the directory cell. It exists before any group does.
2. The node owner sets `declare.prepare` with display name, slug, ownership template and the founder's descriptor. The host provisions both identities through custody, fills `sealedAt`, `credentialType`, `purposePrefix`, names and custody requirement, validates, and returns the finished definition and its canonical file bytes.
3. The node owner sets `declare.confirm`. The host appends `declared` and `genesisOpened` and registers the group. Nothing restarts.
4. The founder confirms `genesis.create` with one passkey gesture.
5. The node owner lists trust for each consumer context with `trust.list` (§8).
6. Optional: the file bytes from step 2 are placed in deploy configuration. From the next start the group is pinned.

Identity creation happens only in step 2, on an explicit node-owner act. On a scaffold this needs the identity policy in §9; Informasjonssystemer does not, because its two contexts are already static bindings.

### Created from the surface (when creation is not `.closed`)

1. The user opens "Groups" and chooses "New group". Admission follows the creation policy (§8).
2. They type a name and a short slug and pick an ownership agreement. The founder is always the requester's own proven descriptor.
3. `create.prepare` refuses a name that equals an existing group's after NFKC, case and whitespace folding (`display_name_taken`), and a taken slug. It appends a `reserved` record, then provisions keys, builds definition and seal, and returns the seal hash, a summary and a fresh-auth challenge. The summary shows the anchor and the trust tier, and states that nobody trusts the group until a node owner lists it.
4. One passkey gesture: `create.confirm { sealHash, evidence }`.
5. The directory appends `cells`, builds and persists both cells, runs vault genesis, offers the status list, and appends `active`.
6. The user lands on the owner surface, built by `GroupSurfaceConfiguration` for the new names, holding the receipt.
7. Co-owners are added through the existing `owner.propose`.

**Limits on creation**
- Reservations are ledger records, so they survive a restart. A creator may hold one open reservation, and reserved plus active groups count against `maxGroupsPerCreator`.
- A reservation expires after 10 minutes; expiry and `create.cancel` append `released` and call `custody.discard`.
- Without `durability == .durable` the directory refuses with `key_store_not_durable`.
- The create surface has no approved image and needs G1-GUI before it is switched on.

## 8. Keypaths, Agreement templates, Explore

All keys are registered with `registerGet`/`registerSet` so they survive strict Explore mode. Schemas and descriptions carry no member data, because Explore is readable without a grant.

**GroupEntityCell** (label `group`)
- Existing keys are unchanged from `CS:GroupEntityContract.swift:50-93`: open `admission.admitted` and `identity.describe`; read on `state`, `log`, `genesis.seal`; write on `genesis.create`, `proposal.*`, `role.new`, `newRole.*`, `owner.propose`, `agreement.*`, `role.revoke`.
- New keys:
  - `status.list`, open: the signed status list. It holds an issuer DID, a sequence and revoked credential IDs, and no names.
  - `credentials.mine`, open with proof of key control: only credentials whose subject is the requester's own key.
  - `catalogue.propose`, write: a change to the role catalogue (below).
  - `receipt`, read, for ledger-tier groups.
- The template is unchanged: `.automaticWhenConditionsMet` with a `LookupCondition` on `target.admission.admitted`, re-evaluated at every access (`CS:GroupEntityCell.swift:770-830`).
- **Text.** The approved skeleton binds text straight to sentences the cell produces (`group.state.keyNote`, `policyLabel`, `newRole.preview`, and the item keys `summary`, `rule`, `requires`, `what`, `validity`). The cell therefore keeps producing sentences, rendered from the definition's `messages` table, and adds a code next to each. The Informasjonssystemer file carries today's Norwegian sentences byte for byte; a test holds the rendered state against the approved fixture. No sentence remains in Swift except the neutral English default table.
- **Role catalogue.** The definition gives the initial catalogue. After genesis it is group state: `catalogue.propose` is decided by the owners under the governance rule with passkeys, and the cell stores the approval bundle and re-verifies it at restore. The vault signs nothing for it. The catalogue is a guard against typing mistakes; issuing any role still needs the owners' quorum. Adding `moderator` is one owner decision, with no file edit and no restart.
- Founders for admission, the time zone and the purpose prefix come from the entry's definition (replaces `CS:GroupEntityCell.swift:803, 1311, 2181-2184`, `CS:GroupEntityContract.swift:97-111`).
- State gains `trustTier` (`pinned`, `same_node`, `externally_anchored`), `anchor`, `testHost` when true, and the codes.

**OrganizationVaultCell** (label `vault`)
- The operator template has three grants: `operate.state`, `operate.stop`, `operate.resume`. It reads no owner names, roles or journal (D§5). Each stop and resume is written to the ledger before it takes effect in the cell.
- `state`, `ledger`, `genesis`, `propose` and `sign` are answered on the owner-proof path to the shared cell owner (`CS:OrganizationVaultCell.swift:18-22, 545-555`). See decision 2.
- The custodian comes from `adapters.custody.custodian(for:expecting:)`. A returned key that differs from `definition.custodianKey` refuses.

**GroupDirectoryCell** (`cell:///Groups`, label `groups`, owned by the node owner)

| Key | Grant | Purpose |
|---|---|---|
| `admission.admitted`, `identity.describe` | open, proof of key control | Lookup target and the requester's own descriptor |
| `groups.mine` | read | The requester's own groups: anchor, name, endpoint, status. Never other people's |
| `groups.policy`, `groups.head` | read | Creation policy and trust tier; the signed head |
| `groups.verify` | write | Checks a receipt: `valid`, `mismatch`, `truncated` |
| `create.prepare`, `create.confirm`, `create.cancel` | write | Creation (§7); absent from the template under `.closed` |
| `declare.prepare`, `declare.confirm`, `genesis.open` | node owner | Declared groups without a restart |
| `operate.state`, `operate.stop`, `operate.resume` | node owner | Per-anchor stop and resume |
| `trust.list` | node owner | Adds the group's issuer and one consumer context to the node's TrustedIssuers: `issuer.addContext` plus `policy.upsert` (credential type, claim path, revocation check). Both are needed for an evaluation to pass (`CP:VerifiableCredentials/TrustedIssuerCell.swift:746-747, 785`) |

Admission to the directory by creation policy:
- `.nodeOwnerApproval`: `.ownerApprovalRequired`. This is the recommended first setting once creation is opened.
- `.credential`: `.automaticWhenConditionsMet` with a `ProvedClaimCondition`. It needs an issuer for the creator credential that is already listed; nothing in this delivery issues one.
- `.closed`: read keys only.

**Status on another node.** A relying node runs a host with no groups and calls `mirrorStatus(issuerDID:from:)`. The mirror reads `status.list`, verifies the signature against the issuer DID, and feeds the node's registry on the heartbeat. Without it a relying node answers `revocation_check_unsupported` (`TrustedIssuerCell.swift:1029-1037`).

## 9. CellScaffold: what stays, what goes, and Informasjonssystemer as configuration

**Never merged**
- `Sources/ScaffoldKit/GroupEntity/` (eight files) and the WP11 App wiring stay on the WP11 branch, which is closed unmerged. Main has none of it, so nothing is deleted from main.

**Carried over to a new branch from main**
- The WP12 files at d3d667c3: `WebAuthnGroupApprovalVerifier.swift`, `GroupRecipientDirectoryResolver.swift` and their tests (36 by the review's count; I did not recount). They conform to the two protocols, which now come from CellBase. They go in a small library target of their own so Palazzo can use the verifier without the rest of ScaffoldKit.
- The non-group App pieces of WP11 that are still wanted, cherry-picked.

**Thin wiring**
- `configure.swift`: read the definition files, build adapters, create the host, call `start`, log the report.
- `CELL_SCAFFOLD_GROUP_ENTITY_CONFIG_PATH` accepts a directory or a comma list; one file still works.
- `CELL_SCAFFOLD_GROUP_ENTITY_STOP_REASON` takes `anchorID=reason` pairs and becomes `configStops`. A bare reason is accepted when exactly one group is declared. An unknown anchor stops startup.
- `GroupEntityNameMapping` reads `host.protectedCellNames`; the orchestrator's existing mapping becomes `additionalNameAuthority`.
- **Identity manifest.** Bindings for declared groups are generated by the pure `GroupDefinition.identityContexts(of:)` from the same files, with no host, because the provisioner, the migration planner and first-owner enrollment read the registry without one. The profile digest changes when a file is added and never at runtime.
- **Runtime identities.** `declare.prepare` and `create.confirm` create identities under `entity:<slug>` and `entity:g-<slug>`. The scaffold's registry has no dynamic pattern for these (`CellScaffoldRuntimeIdentityRegistry.swift:979-1088`). One reviewed dynamic policy for the two prefixes, with the group host as the only consumer, is added before either is switched on. I did not trace whether the present fallback denies them.
- `Tests/AppTests/GroupEntityRegistrationTests.swift` (824 lines, 6 tests) is rewritten against the host and keeps its process-isolation entry in `ci/test-filter.txt`. The file-level restart and tamper tests stay here too, against the real encrypted `FileSystemCellStorage`.

**Informasjonssystemer as plain configuration**

| Field | Value |
|---|---|
| `anchorID` | `entity:ifi-informasjonssystemer` |
| `names` | `InformasjonssystemerGroup`, `InformasjonssystemerVault` |
| `initialRoles` | closed: `student`, `researcher`, `supervisor`, with today's labels (`CS:GroupEntityCell.swift:191-195`) |
| `timeZoneID` | `Europe/Oslo` |
| `purposePrefix` | `purpose://candidate.informasjonssystemer-gruppeentitet.` |
| `keyCustody` | `softwareTestKeyAllowed` |
| `messages` | today's Norwegian sentences |
| Trust tier | pinned |

- Cell names, endpoints, both identity contexts and every sentence are byte-identical to today, so the approved skeleton and images need no change.
- The file lives with the staging deploy configuration, not in Swift source.
- No stored group data exists on staging, because the App wiring never ran (D§8). No adopt path is built.
- Its two identities are provisioned as already requested from HAVEN-Deploy (PLAN-TILLEGG item 7).

**Other consumers**
- The membership-credential feature adds `moderator` through `catalogue.propose` and lists its own context with `trust.list`. The student-quota feature lists its own context the same way; the two no longer overwrite each other.
- Palazzo constructs one host with its own adapters and needs no storage index, no manifest work for declared files beyond its own identity policy, and no hand-written surface.

## 10. Test plan

**Where the tests live**
- CellProtocol `Tests/CellBaseTests/GroupEntity/`: everything that needs only CellBase.
- CellScaffold: the App wiring suite, the file-level restart and tamper tests, the `VaporIdentityVault` registration cases, and the WP12 verifier tests.

**Honest migration cost.** The rig is not CellBase-only today: 12 of the 14 test files import CellVapor, all run on `LargeStackCellStorage` over CellVapor's file storage, and about 190 call sites use symbols this design removes or changes (`GroupEntityRuntime.*`, the name and domain constants, `GroupEntityRegistration.*`, `GroupEntityOperatorStop.*`, `GroupEntityDeployment.*`, the class casts). The plan is:
- rewrite `GroupEntityTestSupport.swift` (1,042 lines) and `GroupEntityCellTestSupport.swift` (502 lines) on the test host;
- keep fixture-only constants (`FixtureGroup.cellName`, `.endpoint`, `.identityContext`) in test support so the call sites change by name, not by shape;
- no compatibility shim. The earlier "88 call sites compile unchanged" claim is withdrawn.

**Test support** (`CellBaseTestSupport`)
- `InMemoryCellStorage` with write failure, `.unavailable` and byte tampering.
- `IsolatedGroupTestCase`: fresh `MockIdentityVault`, isolated resolver, fresh test host, full reset of the process-wide registries in `setUp` and `tearDown`. Serial execution.
- `AcceptingFreshAuthVerifier`.

**Migrated suites (120 tests at e25e860c)**
- Each cell moves in the same PR as its suites (§12).
- Tests asserting Norwegian text assert the code and, once, the rendered sentence from the fixture table.
- `GroupEntityDeploymentTests` (16) becomes `GroupDefinitionTests`.
- `GroupEntityRestartTests` splits: logic on in-memory storage in CellProtocol, file tampering in CellScaffold.

**New suites**

| Suite | Covers | Stage |
|---|---|---|
| `GroupResolverPolicyTests` | Second persistent name of one type; owner drift at all four sites; mistyped context mints nothing (G10) | 1 |
| `TrustedIssuerPersistenceTests`, `CredentialStatusHighWaterTests` | Listing survives restart; `addContext` merges; rollback refused after restart (G14) | 1 |
| `GroupLedgerTests` | Forged, altered, reordered, truncated; external regression; concurrent appends (G16) | 2 |
| `GroupCoexistenceTests` | Two groups; one refused and one ready; duplicates refused; second host refused; first adapters win (G7) | 2 |
| `GroupBindingTests` | `group_binding_mismatch`; `not_registered` clears; other cell at the vault name (G8, G13) | 2 |
| `GroupPersistenceTests` | Failed write reported; crash-point matrix; recorded cell with file gone inside the window (G3, G11) | 2 |
| `GroupOperatorControlTests` | Stop and resume; restored pre-stop file stays stopped; unknown config anchor throws (G9, G18, G19) | 2 |
| `GroupConcurrencyTests` | Concurrent approvals of one proposal (G1, G5) | 2 |
| `GroupDirectoryTests` | Declare without restart; create without restart; reservation limits across restart; discard on expiry; name folding; receipt verdicts; incomplete creation completed or abandoned | 3 |
| `GroupTrustListingTests`, `GroupStatusMirrorTests` | Fails until listed, then passes; two contexts coexist; status across two resolvers (G17) | 3 |
| `GroupCatalogueTests`, `GroupSurfaceConfigurationTests` | Catalogue change by owner decision, re-verified at restore; generated surface for Informasjonssystemer equals the approved skeleton | 3 |

**Linux CI gate** (`.github/workflows/cellprotocol-swift-linux.yml:91-116`)
- The suite list grows per stage, in the same PR that adds the suite. The loop does `cp "Tests/CellBaseTests/${suite}.swift"` under `set -e`, so a listed but missing file fails the job.
- That copy is flat. The PR that adds the first suite under `GroupEntity/` changes it to carry the subfolder and the `CellBaseTestSupport` sources.
- Jobs pinned to Swift 6.1 and 6.4 are added; today one job uses the runner's Swift and the musl job pins its own.
- One gate test decodes both cells on a default-stack thread to settle the large-stack question.
- Apple platforms are covered by the existing macOS workflow, which runs the full `swift test`.

**Fixtures for Python and Go**
- Existing interop fixtures are flat under one `manifest.json`. New cases are added to that manifest with a `group.` prefix; no subfolder, so no loader change in three repos.
- Cases: `group.definition-validate`, `group.names`, `group.catalogue-wire`, `group.approval-challenge`, `group.proposal-event-hash`, `group.seal-hash`, `group.definition-hash`, `group.ledger-record`, `group.ledger-verdict`, `group.name-folding`, `group.contract` (keys, grants, admission policy and refusal codes for the three cells, with names as placeholders).

## 11. Python and Go parity plan

| Step | Content | Lands with |
|---|---|---|
| A | Python and Go implement the pure functions and verdicts behind the `group.` fixtures in `interop/organization.py` and `interop/organization.go`, and pass them. `pycellprotocol/upstream-lock.json` is refreshed | After stage 3, against its tag |
| B | Python and Go clients drive a Swift group through `get`/`set` over the bridge: admission, state, an approval, `status.list`, `credentials.mine`. One end-to-end test each | After the Swift cells merge |
| C | Port the vault actor and the three cells. Both ports lack typed persistence and the per-resolver table | A later work package, on the owner's word (decision 3) |

- The organization branches in both ports (py 9ef4c41, go 3a9c088) are merged once, after decision 4 is settled, so the 23 organization fixtures are not regenerated twice.
- Until step C the claim is "identical contract, hashes and verdicts in three languages; hosting in Swift".

## 12. Ordered build sequence

"CP" is CellProtocol, "CS" is CellScaffold, "Py"/"Go" are the ports, "Docs" is CellProtocolDocuments.

**Stage 0: clean up what is hanging**
1. CS: push the three local WP12 commits on `claude/informasjonssystemer-wp11` (015fb683, b29328e0, d3d667c3). No PR is opened for that branch.
2. Docs: update `STATUS.md` (#119 merged; no scaffold PR exists; WP11 superseded by this design) and put the PDD changes in §14 up for approval.
3. CP: decision 4. If yes, rename the two rule ids and regenerate the 23 organization fixtures in one commit.
4. Py, Go: open and merge the organization branches, once, on the ids from step 3.
5. CS: from main, one PR that moves the CellProtocol pin from `dc1de6f` to current main and makes `Sources/App` compile and the suite pass. The pin lives in `Package.swift:131`, `Package.resolved`, `ci/check_package_releases.py` and `Tests/fixtures/SkeletonElementParityMatrix.v1.json`. Fourteen CellProtocol commits lie in between and App has been compiled against none of them. No group code.

**Stage 1: core fixes (CP, independent PRs)**
6. `registerPersistedCellType`.
7. Owner policy on `CellResolve`, four sites, explicit owner.
8. `VerifiablePersistedState`, `persistCellSnapshotVerified`, `LargeStackCoding` moved in.
9. `owningResolver` and `requireSigningOwner(in:)`.
10. `TrustedIssuerCell` persistence and `issuer.addContext`.
11. Status high-water marks.
12. `CellBaseTestSupport` product.

**Stage 2: the move (CP, one integration branch, merged to main when all of it is green)**
13. Pure types with fixtures and `GroupDefinitionTests`: anchor, names, definition, messages, contract, approval challenge, proposal log.
14. The ledger: records, head, verdict, `GroupLedgerTests`.
15. Host protocols, shipped defaults, node anchor store, the per-resolver table.
16. `OrganizationVaultCell` with its three suites, and the part of the host that registers it.
17. `GroupEntityCell` with its suites: instance binding, message table, catalogue from the definition.
18. `GroupEntityHost.start` complete, `GroupOperatorControl`, and the stage-2 suites in §10.
19. Workflow: stage-2 suite list, subfolder copy, Swift 6.1 and 6.4 jobs, the stack test.
20. Merge. No tag: the scaffold pins by revision (§0).

**Stage 3: the directory and the consumer pieces (CP)**
21. `GroupDirectoryCell`: describe, declare, genesis window, stop and resume, `trust.list`, `groups.mine`, `groups.verify`. Creation is implemented and tested, and ships `.closed`.
22. `status.list`, `GroupStatusMirror`, `credentials.mine`, `catalogue.propose`.
23. `GroupSurfaceConfiguration`, held equal to the approved skeleton for Informasjonssystemer.
24. Merge, and record the merge commit SHA. No tag is needed. `2026.10.1` and `2026.10.2` already exist on origin on commits without the group entity, so if a tag is wanted later it takes the next free number. Py, Go: parity step A.

**Stage 4: the scaffold switches over (CS, new branch from main after step 5)**
25. Pin CellProtocol by `revision:` to the merge commit SHA from step 24. The WP12 verifier and recipient resolver come over in their own target with their tests, against the CellBase protocols. At no commit does the tree hold both the old ScaffoldKit group types and the new CellBase ones.
26. Host wiring in `configure.swift`, bindings from definition files with a digest test, the name authority.
27. The rewritten App wiring suite and the file-level restart suite.
28. The Informasjonssystemer definition file in staging configuration.
29. One PR. It must compile `Sources/App`. This is the first scaffold PR for the group entity. The WP11 branch is closed.
30. Deploy to staging and run the declared flow for Informasjonssystemer end to end with a real passkey: genesis, one role issued, one revoked, stop and resume.

**Stage 5: switch on what needs the owner**
31. CS: the reviewed identity policy for `entity:` and `entity:g-` contexts; then `declare.prepare` on staging.
32. The create-group surface after G1-GUI approval; creation policy set to `.nodeOwnerApproval`.

**Stage 6**
33. Parity step B, then step C if decided.

Stages 0 to 4 need no owner decision beyond the defaults in §13. Stage 5 needs decision 1 and the image.

## 13. Decisions only the owner can make

Work proceeds on the recommended default for each.

| # | Decision | Recommended default | What it costs if reversed |
|---|---|---|---|
| 1 | **May groups be declared and created at runtime under a node-signed ledger?** It is weaker than a deploy-time file against whoever holds both disk and vault, and without external anchoring a cut-back ledger is not detected locally. Who may create? | Yes. Informasjonssystemer stays pinned. Runtime groups show their tier. Creation starts closed and opens with node-owner approval, five groups per creator | Stage 5 is dropped; stop, resume and cell records still use the ledger |
| 2 | **The vault's access model.** Two identities per group (cell owner and custodian) instead of FS:66's "the cell's owner is the group key". Owner proof on one's own cell counts as the base case of "access only through Agreement conditions". Stop gains resume; only the operator lifts an operator stop | Accept as written in D§5-6 and §8 here | A different answer changes both cells' contracts and fixtures; best settled before step 16 |
| 3 | **Python and Go.** Is "identical contract, hashes and verdicts, hosting in Swift" acceptable for now? | Yes; steps A and B now, step C scheduled separately | Requiring C now roughly doubles the delivery |
| 4 | **Rename the rule ids `roller` and `styring`** (`CP:Organization/OwnershipAgreement.swift:74-75`) to neutral English ids before the first real genesis? They enter every policy hash and the fixtures in three languages | Yes, as step 3, before the ports merge | After a real genesis the rename needs a policy amendment per group |
| 5 | **Owner match without the display name.** Today an owner who renames their identity is locked out, because the descriptor is compared whole, name included (`CP:Identity/IdentityLinkingModels.swift:29-34`, `CS:GroupEntityCell.swift:801`). May the group cell match on identity UUID, key, algorithm and curve, and use the stored descriptor from there on? The model's equality stays as it is | Yes. Until it is built, the lockout answers `owner_descriptor_label_differs`, and a founder not yet past genesis is corrected by a new `declare.confirm`, without a restart | Whether the cell can substitute the stored descriptor everywhere is to be confirmed at step 17; if not, only the code and the correction path ship |
| 6 | **The role catalogue as owner-decided group state** that the vault does not sign (§8) | Yes | Putting it in the governance policy instead is a model change in three languages |

Smaller WP11 items I am settling by default unless told otherwise:
- A rejection needs a passkey, as built.
- Holders fetch their credential through `credentials.mine`. Pushing it into the holder's own entity is an adapter; the keypath the membership branch reads from was not checked, because that branch is not fetched here.

## 14. What changes in the approved PDD

**FORMAALSSPEC.md**
- FS:54 (create a group): add that a group can be declared by the node owner or created from a surface at runtime, and that both use the node ledger tier until a definition file pins them.
- FS:66 ("cellens eier er gruppas nøkkel"): replace with the two-identity rule (decision 2).
- FS:66, stop: add resume; stop and resume are runtime calls recorded in a node-signed ledger.
- FS:63-64: add that founding a group grants no trust, that listing is a separate node-owner act per consumer context, and that status reaches other nodes through an open signed list.
- FS:85 ("DiMy kan opprettes på samme måte"): now literally true; reference the definition file and the directory.
- FS:93 (roles are open strings): the catalogue is per-group state, changed by owner decision (decision 6).
- New purpose: "many groups per node, isolated", with goals from G7, G8, G4.
- New purpose: "the group entity is a CellBase feature", with the Linux and Apple build goals and the no-Vapor rule.
- New purpose: "a consumer uses a group without group-specific code", with goals from G17 and the two-context test.

**PLAN.md**
- WP4 placed `OrganizationVaultCell` in CellBase; WP11 put it in ScaffoldKit. The plan returns to WP4's placement and says so.
- WP11 is rewritten as stages 1 to 4 of §12. Acceptance moves to the CellProtocol suites plus the scaffold wiring and restart suites.
- `PLAN.md:62` (App wiring never compiled) becomes the exit criterion of steps 5 and 29.

**PLAN-TILLEGG_WP11-13.md**
- "Mindre ting", which dropped Python and Go for `test.ge.owns-cells`: replaced by parity steps A to C.
- Item 1 (restart safety): add verified persist, the ledger's cell records and the status high-water mark.
- Item 7 (offline-provisioned identities): stays for Informasjonssystemer; later groups are provisioned by `declare.prepare`.
- WP12 (WebAuthn verifier, recipient resolver): written, on the WP11 branch; becomes host adapters in stage 4, before the staging run.
- WP13 (holder access): becomes `credentials.mine`.
- New work package: the create-group surface, with its own G1-GUI.

**STATUS.md**
- `STATUS.md:16`: the items awaiting the owner are folded into decisions 2, 5 and 6.
- `STATUS.md:25`: the tag line is removed; the scaffold pins by revision.

**Skeleton and images**
- The approved Informasjonssystemer skeleton and images are unchanged, and no localization is added to the configuration.
- The generic owner surface for other groups is the same approved skeleton with other cell references.
- The create-group surface needs a new approved image before step 32.

**wp11-design.md**
- Marked superseded by this design. §3 (seal pinning), §5 (stop) and §6 (identities) are carried over as cited. §7 (startup fails hard) is kept for configuration faults and replaced by the per-group report for storage faults.

## Appendix: critique points rejected or answered differently

| Point | Verdict | Why |
|---|---|---|
| Security 1: "keep `binding.prove` for remote vaults, with every answer signed" | Not kept | A remote vault is out of scope. The instance check covers the only supported case; a half-specified remote proof would be a claim without a test |
| Buildability 20: the large-stack wrapper means these cells may overflow a default stack | Not accepted as fact | The wrapper exists (`Sources/ScaffoldKit/LargeStackCellStorage.swift`), but nothing shows these cells need it. `LargeStackCoding` moves to CellBase anyway and one gate test settles it |
| Friction 5: evidence that `descriptorKeys` makes the display name part of equality | Evidence wrong, problem real | `descriptorKeys` (`CS:GroupEntityDeployment.swift:114`) is the file decoder's allowed-key list. The lockout comes from the descriptor's synthesized equality and the `contains` check. Resolved through decision 5 |
| Friction 9: make the catalogue governed state in the model | Answered at the cell | The model has three proposal kinds and adding one changes three languages. The catalogue restricts nothing the quorum does not already restrict, so an owner-approved, re-verified cell value is enough (decision 6) |
| Friction 13: implement the stored-cell index in CellBase over `CellStorage` | Answered differently | I did not find that `CellStorage` can enumerate, and a scan is what made a lost file look like an empty group. The ledger records the UUIDs instead, and the index adapter is removed |

Points I could not check and have marked as such in the text: the count of 36 WP12 tests; whether the scaffold's identity registry denies `entity:` contexts by default; the keypath the membership branch reads credentials from; whether the group cell can substitute a stored descriptor everywhere (decision 5).

## Files

- `/home/user/cellscaffold` branch `claude/informasjonssystemer-wp11` (origin e25e860c, local d3d667c3): `Sources/ScaffoldKit/GroupEntity/`, `Sources/ScaffoldKit/GroupEntityHost/`, `Tests/GroupEntityTests/`, `Tests/AppTests/GroupEntityRegistrationTests.swift`, `Sources/App/configure.swift`, `Sources/App/Support/GroupEntityNameMapping.swift`, `Sources/App/Support/CellScaffoldRuntimeIdentityRegistry.swift`, `ci/test-filter.txt`, `Package.swift`
- `/home/user/cellprotocol` origin/main (1d07a40): `Sources/CellBase/Organization/`, `Sources/CellBase/Cells/CellResolver/`, `Sources/CellBase/Cells/GeneralCell/GeneralCell.swift`, `Sources/CellBase/Identity/`, `Sources/CellBase/VerifiableCredentials/TrustedIssuerCell.swift`, `.github/workflows/cellprotocol-swift-linux.yml`
- `/home/user/cellprotocoldocuments/Deliverables/PDD_informasjonssystemer-gruppeentitet_2026-11-17/`
- `/mnt/project-files/masterhaven26/pdd-informasjonssystemer/wp11-design.md`
- `/mnt/project-files/masterhaven26/pdd-informasjonssystemer/gruppeentitet-i-cellbase-design.md` (this document)
- `/home/user/pycellprotocol/src/cellprotocol/interop/organization.py`, `/home/user/gocellprotocol/interop/organization.go`
