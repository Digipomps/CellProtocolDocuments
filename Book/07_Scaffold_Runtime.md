
# Chapter 07 — Scaffold and Runtime Model

Last verified against code: 2026-09-09 for section 9, CellScaffold branch
`pdd/scaffold-admin-delegering`, worktree `CellScaffold/_wt-sad-20260909`.
Other sections retain their earlier evidence scope, including the 2026-07-13 audit.

The Scaffold is the execution environment that hosts Cells, Resolvers, storage,
identity vaults, and transport bridges. It functions like a minimal operating
system designed to host privacy-first distributed applications and make
deterministic behavior possible where Cells and runtime services satisfy a
declared contract.

For dated implementation evidence rather than architectural intent, see the
[HAVEN cross-repository robustness audit](../Deliverables/HAVEN_Cross_Repo_Robustness_Audit_2026-07-13.md).

## 1. Goals of the Scaffold

The Scaffold runtime aims to provide:

- **deterministic execution** for explicitly bounded, tested inputs and state
- **isolation** between Cells to ensure safety  
- **structured concurrency** with supervision  
- **local-first operation**, with optional networking  
- **replay support** where ordered durable history and replay semantics exist
- **modular extensibility** without affecting the protocol core  

The Scaffold is intentionally small, stable, and predictable.

## 1.1 Scaffold Boundaries and Repo Strategy

`CellScaffold` should be treated as a reference/workbench scaffold, not as the
long-term deployment unit for every HAVEN or DiMy surface.

Near-term, it is acceptable to incubate new runtime capabilities inside
`CellScaffold` while their interfaces are still changing. Once the seams are
clear, domain-specific or operationally-specific runtime surfaces should be
split into their own focused scaffolds.

Recommended boundary:

- `Digipomps/HAVEN` keeps open, reusable protocol/runtime work:
  CellProtocol, generic cells, diagnostics, reference scaffolds, documentation,
  and public examples.
- DiMy-specific products should move into separate scaffolds or repos, for
  example conference, SMI, miniting, or other commercial/domain-specific
  surfaces.
- The user simulation runtime should eventually become a minimal scaffold of
  its own, depending only on CellProtocol/CellBase, the needed transport/runtime
  libraries, and scenario/persona artifacts.

This avoids turning the reference scaffold into a monolith and makes it easier
to run, deploy, license, scale, and audit each surface independently.

Extraction should not happen too early. First let the implementation prove the
right shape inside the workbench scaffold, then extract when the boundary is
visible.

Trigger to revisit this decision:

- the user simulation scaffold has passed real bridgehead integration against a
  target scaffold
- the coordinator/worker API, metrics, sharding, and run-artifact format are
  stable enough that downstream users can depend on them
- at least one domain-specific DiMy surface needs deployment without the full
  CellScaffold workbench payload
- shared bootstrap concerns are clear enough to extract into a small
  `ScaffoldRuntime` or `CellScaffoldKit` layer instead of copying runtime setup
  across repos

When these conditions are met, prefer extracting the simulator first. It has a
clean operational purpose, a narrow dependency surface, and fewer product UI
concerns than conference or SMI scaffolds.

## 2. Major Components

### 2.1 Resolver  
The enforcement engine that validates identity, capabilities, conditions, and
flow integrity.

### 2.2 Storage Engine  
Responsible for:

- state persistence  
- FlowElement history  
- replay data  
- safe snapshots  

### 2.3 Identity Vault  
Manages private keys, rotation, signing, and local cryptographic operations.

Runtime hardening rule:

- all generated key/IV/nonce bytes must come from OS-backed CSPRNG sources
  (Apple: `SecRandomCopyBytes`, Linux: `/dev/urandom`)
- deterministic or convenience random APIs are not valid entropy sources for
  cryptographic material

### 2.4 Replay support
May reconstruct declared state when the runtime has a complete compatible
history and the Cell implements deterministic replay semantics.

### 2.5 Transport Bridges  
Provide network connectivity without owning Cell semantics.

Current first-party implementation evidence in this audit covers WebSocket and
local/in-process routing paths. QUIC, WebRTC, IPC, and offline bundles are
architectural targets or experiments until an owning implementation and
contract tests are identified; they must not be advertised as generally
supported transports.

### 2.6 Scheduling and concurrency
Coordinates tasks and Cell work. Swift actors, tasks, transports, and external
services do not provide a universal total order; any ordering or single-flight
claim must be explicit in the owning component.

### 2.7 Supervisors  
Monitor Cells, Bridges, and subscriptions for errors and anomalies.

## 3. Execution Model

Supported Scaffold paths should preserve these boundaries:

- outbound streams use Emit/FlowElement contracts
- externally callable state changes use explicit Meddle/action contracts
- protected external access uses Resolver/Cell authorization
- flows are recorded only when the configured runtime declares durable replay
- Cells should not share application state implicitly; explicit connections and
  process-global runtime services remain reviewable coupling points

### Deterministic Scheduling  
Given the same:

- inputs  
- state  
- flow history  

… a deterministic Cell and runtime path should produce the same declared
outcome. The claim excludes wall-clock input, randomness, external services,
unordered concurrency, missing history, and version drift unless those are
captured by the contract.

## 4. Storage, Snapshots, and Replay

### 4.1 Storage  
Storage backends that claim durable restart/replay must provide:

- atomic writes  
- ordered FlowElement persistence  
- safe startup and shutdown  

This section describes the Scaffold's own persistence duties. It is distinct
from the `s` position in a subject's `rwxs` Grant. `s` authorizes that subject
to retain received output; it does not configure the storage engine.
`ColdStorageCondition` is a third, separate concept that governs lifecycle
policy for persisting an inactive Cell.

Agreement Workbench follows the same boundary when authoring Grants. It emits
canonical four-character permissions, accepts legacy three-character input
without inferring Storage, and exposes `---s` and `r--s` as explicit retention
choices. Its user-facing guidance states that `S` permits persistent retention
of received output but does not authorize forwarding.

### 4.2 Snapshots  
Snapshots allow:

- fast startup  
- checkpointing for long-running systems  
- offline packaging for bundle sync  

A Scaffold may call `CellResolver.persistCellSnapshot(_:)` when a persistent
Cell reaches an application-defined checkpoint and waiting for eviction would
risk losing acknowledged application state. The call refuses non-persistent
Cells and reports whether the Resolver completed its selected local storage
write. The Scaffold must still authorize the triggering action and must not
interpret success as a remote replication, quorum, or crash-durability receipt.

### 4.3 Replay  
Replay is triggered for:

- debugging  
- crash recovery  
- offline sync  
- evidence generation  

A path may claim exact replay only when the same compatible inputs, state,
ordering, and deterministic handlers reproduce the declared result in a
regression gate.

### 4.4 Validated owner-private contact persistence

`EntityAnchorCell` has an additive, fail-closed contact persistence gate for
Apple and Vapor runtimes:

- reserved keypath family: `relations.validatedContacts.<relationID>`
- batch schema: `haven.entity-validated-contact-batch.v1`
- record schema: `haven.entity-validated-contact-record.v1`
- owner-signed `entity.batchPersist` authority commit is mandatory
- commit purpose is `purpose://access.audit.privacy`
- storage authorization is explicit and disclosure authorization must be false
- e-mail and E.164 telephone values, provenance, purpose refs, relation binding,
  size limits, and the closed record shape are validated before persistence
- generic direct writes and legacy batch schemas are denied for the reserved
  keypath family
- `entityContactSchema` exposes value-free schema metadata to the owner

The gate returns the normal signed Entity authority receipt and supports
read-after-write plus storage reload verification in the CellScaffold helper
path. The current receipt still declares `local_authority_only`; it is not proof
of distributed quorum or remote replication.

This does not make the rest of legacy `EntityAnchorData` strictly validated,
does not authorize contact disclosure or message delivery, and does not yet
provide selective erasure of personal values from already committed authority
journal history. Do not claim complete Entity storage validation or deletion
support from this bounded gate.

### 4.5 Owner-private relation records and interaction events

Implemented in the security integration at CellProtocol `c85754c` (2026-09-10),
with equivalent Apple and Vapor EntityAnchor admission:

- `relations.records.<relationID>` stores `haven.entity-relation-record.v1`;
- `haven.entity-relation-batch.v1` uses the existing `entity.batchPersist`
  operation and owner-proof boundary; signed commit requests retain their
  journal/receipt contract, while unsigned legacy batches remain local writes;
- direct writes, whole-family replacement, selector aliases, unknown JSON
  fields, mismatched IDs and partial-record deletion are rejected;
- a null at exactly one relation ID deletes that record, not retained journal
  history or historical backups;
- `entityRelationSchema` is an owner-only, value-free metadata surface.

New interaction events use **`haven.relation-interaction-event.v2`**. Their
stored `id` matches `chronicle[id=relation-event-<relationID>-<eventID>]`, while
`eventID` retains the short logical ID exposed by Swift `event.id`. The former
feature-branch v1 shape put the short ID into the selector field, so subsequent
reads could miss the entry and append duplicates. V1 values remain readable and
re-encodable; new admission requires v2. There is no automatic migration of
existing feature-branch chronicle data.

An identical stored event may be retried. Different content or a different
relation/event binding at an occupied v1-style address is rejected, including
within one batch. This preserves the address format without silently overwriting
colliding hyphen-separated ID pairs. It does not make the local summary fold
`applying` a deduplicating distributed merge operation.

Ordinary owner history keeps its existing `chronicle[+]` object format,
including legacy objects without an ID. The compatibility correction at
[CellProtocol `d9aebaa`](https://github.com/Digipomps/CellProtocol/blob/d9aebaa32103cf84a33ce80630469dbaaa703e32/Docs/ChronicleAppendCompatibility-2026-09-10.md)
checks both the address and payload: ordinary appends cannot supply a reserved
`relation-event-` ID or declare a relation-interaction-event schema. An exact
ordinary `chronicle[id=...]` selector cannot carry a different ID in its value.
Multiple ordinary appends preserve batch order beside protected events; they
do not participate in the reserved event collision map. Root/index/descendant
replacement remains denied. No stored history is migrated. The final consumer
gate exposed the original overly broad append rejection; the correction and
subsequent consumer pin changes require their own passing test receipts.

Capture defaults to metadata. `off` admits no event; full content requires the
already stored owner policy `person.relations.interactionPolicy = "full"`.
Malformed settings disable capture. An event cannot authorize its own content,
and a simultaneous policy change does not grant authority to that same batch.
An owner setting does not establish third-party consent. Standing and evidence
references likewise do not themselves verify a credential or grant capability.

Relation records remain private data. The channel validator excludes obvious
raw addresses; it is not a universal scrubber for names, notes or other declared
fields. A reach plan proposes an action and does not authorize or send a message.

The shared [v2 JSON fixture](https://github.com/Digipomps/CellProtocol/blob/c85754c/Tests/CellBaseTests/Fixtures/EntityRelationEventV2.json)
and [integration/migration notes](https://github.com/Digipomps/CellProtocol/blob/c5c9a4c/Docs/EntityRelationSecurityParity-2026-09-10.md)
record the tested wire shape and current boundaries. Full local regression at
this source revision: 1082 tests, zero failures; final integration/CI evidence
is tracked in the source repository.

## 5. Transport Integration

Transport bridges may:

- serialize and wrap FlowElements into envelopes  
- preserve declared ordering metadata
- carry or verify signatures when required by the wire policy
- reconnect automatically when possible  
- handle multi-hop relaying  

Transport must not own Cell authorization or application semantics. Current
bridges still need parity, ordering, denial, reconnect, and remote-
acknowledgement tests; moving bytes alone does not prove semantic equivalence.

## 6. Local-First Operation

HAVEN systems often run:

- entirely offline  
- on local networks  
- in edge devices  
- with periodic sync to peers  

The Scaffold is optimized for these environments.

## 7. Supervision and Fault Management

The Scaffold should isolate failures with explicit bounds and supervision:

- a faulty Cell should not take down unrelated services
- bridge restart/backoff must be bounded and observable
- invalid flows should fail closed for the affected path
- contract violations must be denied; revocation propagation needs its own
  implementation and tests

Errors should produce typed, observable outcomes. Universal fault containment
or deterministic escalation is not currently proven.

## 8. Summary

The Scaffold aims to provide:

- a safe runtime for Cells  
- contract-bounded deterministic execution
- modular transport support  
- secure identity and contract enforcement  
- replay and auditability where the required history is captured
- local-first, privacy-preserving operation  

It is the foundation for running HAVEN applications across desktops, servers,
mobile devices, and constrained environments.

## 9. Registered administrator per scaffold <a id="scaffold-administrator"></a>

Last verified against code: 2026-09-09 — CellScaffold branch
`pdd/scaffold-admin-delegering`. This is verified worktree behavior, not deployed
staging state. The authorization model is described in
[Chapter 04](04_Agreements_Contracts.md#13-scaffold-administrator-and-single-hop-mandates).

`ScaffoldAdministratorRegistryCell` and `ScaffoldMandateCell` use the existing
resolver's `.scaffoldUnique` scope and `.persistant` storage in the scaffold's
own data root. There is no global administrator registry. On first creation,
`CELL_SCAFFOLD_REF` supplies the public deployment label, defaulting to
`scaffold:cellscaffold`; changing the environment later does not overwrite the
persisted label. This label confers no authority.

The scaffold owner explicitly calls `administrator.register` with an
organization `entity:` reference and a reason. Repeating the same registration
is idempotent. A different organization requires `administrator.transfer`, with
its own receipt and retained audit of old organization, new organization,
acting Identity and reason. The new registration receipt invalidates the old
representative authority domain and mandates. Public `administrator.state`
contains no person identity: `registeredBy` and policy `setBy` are `null`, while
the acting Identity is retained in private audit state. The reference's format
is validated; an organization name is not proof of legal status or signing power.

`administrator.thresholdPolicy` is persisted policy, not a hard-coded ongoing
signature requirement. Its initial `requiredSignatures` is **1**, reason
**«utviklingsfase, styreleder alene»**, date `2026-09-09T00:00:00Z`.
`administrator.thresholdPolicy.set` accepts 1–5 and a reason; raising it to 2
requires no code change. Distinct signer counting is enforced by the mandate
Cell. Registry mutations require owner proof; admin role labels authorize none
of them.

The existing `/health/ready` response reports:

| Condition | `runtimeAdvisories` entry |
| --- | --- |
| No administrator registration | `scaffold_administrator_not_provisioned` |
| Registered signature threshold below 2 | `scaffold_administrator_threshold_below_two`, with scaffold, reason and policy date |

A different data root does not inherit administrator authority. Startup says
when registration is missing; it does not create an organization or restore
lost mandates. An unavailable/corrupt registry also reports
`scaffold_administrator_registry_unavailable` through existing readiness
diagnostics.

Registration factories are reconciled after the orchestrator restores its
named mappings. Require-existing mode must preserve a fresh root without
creating these Cells. Provision-only mode excludes both from the canonical
bootstrap inventory. Normal provision-if-missing may create an empty registry,
but never silently register an organization. Successful mutations persist a
snapshot and read it back before acknowledgement; this is local storage evidence,
not distributed replication or a crash-durability guarantee.

Evidence: [register and transfer](../Deliverables/PDD_scaffold-admin-delegering_2026-09-08/TESTRESULT.md#registry),
[threshold policy](../Deliverables/PDD_scaffold-admin-delegering_2026-09-08/TESTRESULT.md#threshold),
[fresh-root advisories](../Deliverables/PDD_scaffold-admin-delegering_2026-09-08/TESTRESULT.md#advisory)
and [bootstrap regression repairs](../Deliverables/PDD_scaffold-admin-delegering_2026-09-08/TESTRESULT.md#regression).
The later full regression recorded under
[authorization](../Deliverables/PDD_scaffold-admin-delegering_2026-09-08/TESTRESULT.md#auth)
is 2150 tests, 90 failures, 29 unique failing tests, **zero new failures** against
the main `e1f3e22f` baseline; the whole suite is not green.

**Planned operations:** WP10 deployment and provisioning are not executed.
`entity:digipomps` and `entity:dimy` have not been created on staging. Digipomps
is the planned administrator for CellScaffold staging; DiMy is planned for
Palazzo and later the moved conference scaffolds. Production has its own data
root and ceremony after staging verification. Publishing-access restoration
and legal assessment of organizational affiliation remain separate work.

## 10. Group entities on a node (iteration 6, 2026-12-04) <a id="group-entities"></a>

A group entity (for example the research group Informasjonssystemer at Ifi,
UiO) is an organization entity with its own key, owners and governance policy.
It is not a scaffold administrator: the administrator registry in section 9
still holds one `administratorEntityRef`, and a group needs none. The node
hosts the group; the group owns its own cells.

**Status:** built and tested on Linux on branches only. Nothing under
`Sources/CellBase/Organization/GroupEntity/` is on CellProtocol `main`
(`256ea62`, 2026-12-03), no pull request exists for the iteration 6 branches,
and no group exists on staging. Branches (heads on 2026-12-04):
CellProtocol `claude/cellbase-group-entity` (`7090ad4`), CellScaffold
`claude/gruppeentitet-vertskobling` (`63fdc731`, pinning CellProtocol
`4b8d851`), PyCellProtocol and GoCellProtocol
`claude/group-entity-parity-a` (`47d167f`, `a4025fb`).

| Part | Code path (CellProtocol unless noted) |
|---|---|
| Group cell, the owners act through it (label `group`) | `Sources/CellBase/Organization/GroupEntity/GroupEntityCell*.swift` |
| Vault cell, holds the group key and signs only when the rule is met (label `vault`) | `GroupEntity/OrganizationVaultCell.swift`, `Organization/OrganizationVault.swift` |
| Membership cell, moderators admit and remove members (label `membership`) | `GroupEntity/GroupMembershipCell.swift` |
| Node directory `cell:///Groups` and the node ledger | `GroupEntity/GroupDirectoryCell*.swift`, `GroupEntity/GroupNodeLedger.swift` |
| Host per resolver | `GroupEntity/GroupEntityHost*.swift`, `GroupEntity/GroupResolverTable.swift` |
| Agreement condition "holds a role from this group" | `GroupEntity/GroupRoleCondition.swift`, `GroupCredentialStatusCheck.swift`, `GroupStatusMirror.swift` |
| Localized labels and message codes | `GroupEntity/GroupLabels.swift`, `GroupEntity/GroupMessages.swift` |
| Contracts | `GroupEntity/GroupEntityContract.swift`; `fixtures/interop/v1/group.contract.json`, `group.membership-contract.json` |
| Scaffold wiring (CellScaffold) | `Sources/App/Support/GroupEntityHostWiring.swift`, `Sources/GroupEntityWebHost/` |
| Python and Go (formats, hashes, ledger, verdicts; no host, no cells) | PY `src/cellprotocol/interop/group.py`, `group_labels.py`, `organization.py`; GO `interop/group_*.go`, `interop/organization.go` |

Iteration 6 ("a role is a node") in short: role, rule and template ids carry no
meaning; what a role may reach is what the Agreements that accept it grant.
The policy names its owner and member roles (`ownerRoleID`, `memberRoleID`).
Role names on screen are labels per language in the group's role catalogue,
and the signed summary is a message code with ids, so a new translation
changes no hash. Access to every cell is by Agreement only, and the group cell
stays the owners' cell. A role credential is accepted by a target cell only if
the node owner lists the group as trusted for the condition's context
(`trust.list`) and a fresh mirrored status list says it is not revoked.

Known gap: no code yet places a credential read from `credentials.mine` in the
holder's identity, where `GroupRoleCondition` reads it.

Evidence and the full edge list: the PDD
[`PDD_informasjonssystemer-gruppeentitet_2026-11-17`](../Deliverables/PDD_informasjonssystemer-gruppeentitet_2026-11-17/),
its [`dataflow.md`](../Deliverables/PDD_informasjonssystemer-gruppeentitet_2026-11-17/dataflow.md),
[`contract/`](../Deliverables/PDD_informasjonssystemer-gruppeentitet_2026-11-17/contract/README.md)
and [`ACCEPT.md`](../Deliverables/PDD_informasjonssystemer-gruppeentitet_2026-11-17/ACCEPT.md)
(G3 not approved).

## Binding refusal diagnostics (2026-10-07)

GeneralCell's additive diagnostic contract is documented in
`CellProtocol/Docs/Runtime_Binding_Refusals.md` on
`fix/hd-0181-binding-refusal-reported` (not yet merged/released). Denied setup
keeps the existing authorization policy, emits a refusal line, and appears in
`registeredKeypathAudit().refused` with `ok=false`. An awaited refusal during
the installation hook makes `ensureRuntimeReady()` throw instead of marking
the cell ready. Historical refusals remain visible; the hook must await its
setup work. Verification results belong to the a30 handoff, not this source
inspection note.
