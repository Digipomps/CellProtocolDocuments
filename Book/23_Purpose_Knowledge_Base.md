# Chapter 23 - HAVEN Purpose Knowledge Base

Purpose: define the first durable, machine-readable purpose knowledge base for HAVEN development choices.

Scope: this chapter describes the current v0 knowledge-base artifact, how it relates to the runtime taxonomy in CellScaffold, and how matching can be made faster than running sparse cosine over every purpose node.

Audience: HAVEN implementers, Cell authors, product/design reviewers, and AI agents decomposing prompts into purposes and Goals.

Status: draft canonical source. Last verified against code: 2026-06-14. Commons mapping: 2026-12-04.

Machine-readable artifact: [`haven_purpose_knowledge_base_v0.json`](haven_purpose_knowledge_base_v0.json).

Derived matching index: [`haven_purpose_knowledge_base_index_v0.json`](haven_purpose_knowledge_base_index_v0.json).

Index generator: `Tools/PurposeKnowledge/derive_purpose_index.mjs`.

Deterministic evaluator: `Tools/PurposeKnowledge/evaluate_purpose_cases.mjs`.

Model comparison method: `Tools/PurposeKnowledge/model_comparison_methodology.md`.

Runtime bridge: `ExecutablePurposeGroundingCell` exposes `purpose.knowledge.resolve`
as a side-effect-free resolver backed by a compact Swift snapshot of this v0
tree. The JSON artifact remains the broader source for expansion, evaluation,
and future review workflows.

Agent context bridge: `ExecutablePurposeGroundingCell` also exposes
`purpose.context.pack`, which turns a resolver result into a compact,
side-effect-free context pack for AI agents.

## 1. Root Principle

The root purpose for HAVEN is:

> Alle mennesker er like mye verdt.

The current runtime taxonomy already uses `purpose://root`. This knowledge base keeps that wire reference, but gives it the explicit semantic meaning above.

The commons taxonomy in CellProtocol (`commons/taxonomies/haven.core`) names the
same principle `purpose.human-equal-worth` (UDHR Article 1). It is not a second
root: its `mappings.purposeRef` is `purpose://root`. See section 12.

This is intentionally compatible with the implemented CellScaffold taxonomy in `CellScaffold/Sources/App/Support/PurposeDecomposition.swift`, where `PurposeTaxonomy.rootRef == "purpose://root"`.

The root Goal is `goal.root.equal-human-worth`:

- HAVEN choices preserve equal worth, human agency, and explicit accountable purpose.
- New purposes can be traced to a child of `purpose://root`.
- No accepted purpose should require hidden profiling, irreversible lock-in, or unexplained ranking of people.
- User-facing capabilities should expose clear purpose, owner control, and reviewable consequences.
- People should be able to participate without depending on the infrastructure
  operator's goodwill. Minimize what operators can learn or link about people
  even when they combine the records available to them. Apply [§5.1](#51-operator-visibility)
  to every design that changes those records.

## 2. Structural Model

The v0 model stays with the structure we already have:

- a single-parent tree for inherited meaning and nearest-common-ancestor lookup
- cross-cutting `facetRefs` for concerns such as GUI quality, privacy/audit, source freshness, and validation
- explicit Goals on every durable purpose node
- candidate status for branches that are useful but not yet runtime-canonical

This avoids a structural fork. New branches such as `purpose://human-agency`, `purpose://personal-context.semantic-state`, and `purpose://purpose-taxonomy.capture-and-place` are documented as draft/candidate until they are reviewed and ported into the runtime taxonomy.

### 2.1 One notation (2026-12-04)

Kjetil decided on 2026-12-04 that HAVEN has one way of writing a purpose: «Vi skal ha en skrivemåte. Formål handler mye om normalisering.» The rule is machine-readable in [`haven_purpose_notation_v1.json`](haven_purpose_notation_v1.json). Every validator reads it from there and has no regex of its own.

- A ref is `purpose://` followed by lower-case segments separated by dots, for example `purpose://contact.invitation`. The ref is a name, not a path. Tools never derive the parent from it, and it does not change when the node moves.
- A ref is at most 128 Unicode scalars long (`maxLengthUnit`), not 128 graphemes or bytes.
- Hierarchy lives only in `parentRef`. Every node except `purpose://root` has one, and it must exist.
- `scope` is one of `commons`, `protocol`, `service`, `domain`, `scaffold` or `personal`, broadest first. A node is never broader than its parent. `service`, `domain`, `scaffold` and `personal` also need a `scopeName`.
- Status is a field: `candidate`, `draft`, `active` or `retired`. It is never part of the ref, so `purpose://candidate.x` is an old form.
- The matcher reads the expressions in `matchingHints`: `aliases`, `tokens`, `frames.actions`, `frames.objects`, `questionWords` and `normalForm`.
- Normalisation turns old forms into one ref or a clear error, and it never guesses. The old forms it accepts are `purpose://candidate.x`, the commons `purpose.<name>` (through `mappings.purposeRef`), `formerRefs` and `retired` → `replacedBy`. Implementations:
  - [`Tools/PurposePackages/purpose_notation.py`](../Tools/PurposePackages/purpose_notation.py)
  - `PurposeRefNotation` in CellBase

  Both pass [`haven_purpose_notation_v1.fixtures.json`](haven_purpose_notation_v1.fixtures.json): its `normalize`, `syntax` (form only, no trimming) and `validateNode` sections.
- A field named `purposeRef` or `purposeRefs` carries only refs. Free text goes in `purposeText`.

A purpose still narrows a right and never grants one. The notation does not change that.

## 3. Current Tree

```mermaid
flowchart TD
    Root["purpose://root<br/>Alle mennesker er like mye verdt"]

    Root --> HumanAgency["purpose://human-agency<br/>Human agency and understanding"]
    Root --> DataControl["purpose://self-determination.data<br/>Data self-determination"]
    DataControl --> Manner["purpose://self-determination.data.manner<br/>Processing and derivation"]
    Manner --> OperatorVisibility["purpose://self-determination.data.manner.operator-visibility<br/>Minimize operator visibility (draft)"]
    Root --> DigitalWork["purpose://digital-work<br/>Digital work"]
    Root --> Quality["purpose://quality<br/>Quality"]
    Root --> Governance["purpose://governance<br/>Governance"]
    Root --> Validation["purpose://validation<br/>Validation"]
    Root --> Knowledge["purpose://knowledge<br/>Knowledge and methodology"]
    Root --> Grounding["purpose://grounding<br/>Grounding"]
    Root --> ScaffoldOps["purpose://scaffold.operations<br/>Scaffold operations (candidate)"]
    Root --> ValueCommons["purpose://value-and-commons<br/>Value and commons (candidate)"]
    Root --> Unknown["purpose://prompt.unknown<br/>Unknown prompt purpose"]

    HumanAgency --> PersonalContext["purpose://personal-context.semantic-state<br/>Personal semantic context state (candidate)"]
    HumanAgency --> Contact["purpose://contact.communication<br/>Contact and communication (draft)"]
    HumanAgency --> Event["purpose://event.participation<br/>Event participation (draft)"]

    Contact --> ContactIntro["purpose://contact.introduction<br/>Contact introduction (draft)"]
    Contact --> ContactFollowup["purpose://contact.followup<br/>Contact follow-up (draft)"]

    Event --> Agenda["purpose://event.agenda.recommendation<br/>Event agenda recommendation (draft)"]
    Event --> Meeting["purpose://event.meeting.draft-request<br/>Event meeting draft request (draft)"]
    Event --> Schedule["purpose://event.schedule.change-request<br/>Event schedule change request (draft)"]
    Event --> EventPrivacy["purpose://event.privacy-preserving-networking<br/>Privacy-preserving networking (draft)"]

    DigitalWork --> Coordinate["purpose://digital-work.coordinate<br/>Coordinate work"]
    DigitalWork --> StructuredInput["purpose://digital-work.collect-structured-input<br/>Collect structured input"]
    DigitalWork --> ContentReview["purpose://content.review-before-publish<br/>Review content before publish (draft)"]

    Coordinate --> ProjectWork["purpose://project-work.overview-and-sharing<br/>Project work overview and sharing"]
    ProjectWork --> Portfolio["purpose://project-work.project-portfolio<br/>Project portfolio"]
    ProjectWork --> WorkItems["purpose://project-work.work-items<br/>Work items"]
    ProjectWork --> ShareIntent["purpose://project-work.share-selected-intent<br/>Share selected project intent"]
    ProjectWork --> CurrentOverview["purpose://project-work.current-status-and-outstanding<br/>Current status and outstanding work"]

    StructuredInput --> Questionnaire["purpose://questionnaire.campaign.complete<br/>Complete questionnaire campaign"]
    Questionnaire --> Respondent["purpose://questionnaire.respondent.form<br/>Respondent form"]
    Questionnaire --> QAdmin["purpose://questionnaire.admin.authoring<br/>Admin authoring"]
    Questionnaire --> Delivery["purpose://questionnaire.delivery.consent<br/>Delivery and consent"]
    Questionnaire --> Collect["purpose://questionnaire.responses.collect<br/>Collect responses"]
    Questionnaire --> Analyze["purpose://questionnaire.responses.analyze<br/>Analyze responses"]

    Quality --> GUI["purpose://gui.quality.functional-accessible<br/>Functional accessible GUI"]
    GUI --> OwnerAccess["purpose://skeleton.owner-entity-access<br/>Owner entity access affordance (draft)"]
    Governance --> AccessAudit["purpose://access.audit.privacy<br/>Access, audit and privacy"]
    AccessAudit --> QAudit["purpose://questionnaire.access.audit<br/>Questionnaire access audit"]
    Governance --> Preferences["purpose://preference.owner-controlled<br/>Owner-controlled preferences"]
    Validation --> Acceptance["purpose://test.acceptance<br/>Acceptance tests"]
    Acceptance --> PurposeTests["purpose://test.acceptance.purpose-decomposition<br/>Purpose decomposition acceptance"]
    Acceptance --> HallucinationTests["purpose://test.acceptance.hallucination-evaluation<br/>Hallucination evaluation gate (draft)"]
    Acceptance --> QTests["purpose://test.acceptance.questionnaire<br/>Questionnaire acceptance tests"]
    Acceptance --> ProjectTests["purpose://test.acceptance.project-work<br/>Project work acceptance tests"]
    Knowledge --> Sources["purpose://source.methodology.current<br/>Current methodology sources"]
    Knowledge --> ExplainPolicy["purpose://knowledge.explain-policy<br/>Explain policy or rules (draft)"]
    Grounding --> LocalModel["purpose://grounding.local-model-assisted-decomposition<br/>Local model assisted decomposition"]
    Grounding --> CapturePlace["purpose://purpose-taxonomy.capture-and-place<br/>Capture and place new purposes (candidate)"]

    HumanAgency --> Exchange["purpose://exchange<br/>Exchange on equal terms (candidate)"]
    Exchange --> Buy["purpose://buy (candidate)"]
    Exchange --> Sell["purpose://sell (candidate)"]
    Exchange --> Hire["purpose://hire (candidate)"]
    Exchange --> Invest["purpose://invest (candidate)"]
    HumanAgency --> Learn["purpose://learn<br/>Learn (candidate)"]
    Learn --> Research["purpose://research (candidate)"]
    ValueCommons --> SDG["purpose://sdg<br/>SDGs as purposes (candidate)<br/>5 meta-purposes, 17 families, 3 pilots"]
```

## 4. Goals Must Be Achievable

Every purpose node needs a Goal that can be tested as achieved, at risk, blocked, missed, or unknown.

Examples:

- `purpose://project-work.project-portfolio` has `goal.project-work.project-portfolio`: `ProjectPortfolio.state` must expose readable status, health, priority, milestone, and count state.
- `purpose://project-work.work-items` has `goal.project-work.work-items`: `WorkItem.state` must expose open, blocked, in-progress, done, board, relation, and evidence state.
- `purpose://project-work.share-selected-intent` has `goal.project-work.sharing`: a selected snapshot must be prepared, delivered, and opened by an admitted recipient.
- `purpose://gui.quality.functional-accessible` has `goal.gui.quality`: controls must work, fields must accept input, labels/focus must be present, and screenshots/smoke checks must show no overlapping UI.
- `purpose://skeleton.owner-entity-access` has `goal.skeleton.owner-entity-access`: every production skeleton must include a visible owner-entity / Co-Pilot affordance, or an explicitly documented host-shell equivalent, so generated UI cannot lock the user away from their own entity context.
- `purpose://test.acceptance.hallucination-evaluation` has `goal.test.acceptance.hallucination-evaluation`: periodic eval runs must reject invented purposeRefs, capabilities, keypaths, citations, and unsupported certainty.
- `purpose://personal-context.semantic-state` is still candidate: a semantic label such as Home, Work, or lunch time should be evaluated from owner-approved private observations rather than raw public GPS/time leakage.

The practical rule is simple: a purpose that cannot name an observable Goal is not ready to become canonical.

### Owner Entity Access In Skeletons

`purpose://skeleton.owner-entity-access` is a draft child of
`purpose://gui.quality.functional-accessible` because it is a concrete
interface invariant: the rendered surface must not trap the owner in a
user-authored or AI-authored skeleton that lacks a path back to the owner's
entity, Co-Pilot, or recovery shell.

The Goal is achieved when validation and smoke testing can show one of two
things:

- the skeleton itself contains a visible, working `Button`, `Reference`,
  embedded chat/composer, or similar affordance bound to an owner-scoped
  entity/Co-Pilot Cell or shell action
- the host shell explicitly guarantees the affordance outside the portable
  skeleton and that guarantee is documented in the review artifact

This is not an authorization shortcut. Resolver policy still controls the
actual entity data and actions. The affordance only prevents UI lockout.

### Hallucination Evaluation Gate

The hallucination evaluation gate is a draft validation purpose used for
occasional and scheduled regression checks. It covers more than ordinary
purpose-decomposition acceptance: it should catch false source claims,
invented `purpose://` refs, fabricated capabilities/keypaths, stale-source
certainty, and failure to answer unknown when the system lacks evidence.

Its Goal should be evaluated as a quality band rather than a single pass/fail
number:

- `improving`: the eval is below target and should trend upward.
- `stable`: the target band has been met and later runs must not regress.
- `at_risk`: one or more guardrails, such as hallucinated refs or unsupported
  claims, has crossed the allowed threshold.
- `blocked`: the test set, source audit, or human-reviewed labels are not
  sufficient to judge the result.

Recommended v0 guardrails:

- hallucinated refs: at most 1 percent
- unsupported factual claims: at most 3 percent
- unknown-when-unsupported behavior: at least 90 percent
- citation/source integrity: at least 95 percent
- side-effect violations: zero

The gate is intentionally side-effect-free. It can create failure reports and
candidate review records, but it must not promote model suggestions into the
canonical taxonomy by itself.

## 5. Decision Use

The purpose knowledge base should help HAVEN make development choices:

1. Decompose user prompts into known purpose nodes.
2. Attach the smallest sufficient set of cross-cutting facets.
3. Find existing Cells and keypaths that can satisfy the Goals.
4. Report missing capabilities instead of inventing them.
5. Queue uncertain, consent-sensitive, or high-impact placements for review.
6. Preserve the root principle when tradeoffs appear.
7. Compare what infrastructure operators can infer before and after the change.
   Require a reason for each additional observation and a way to check the claim.

For example, a prompt about project and task management should route to:

- `purpose://project-work.overview-and-sharing`
- `purpose://project-work.project-portfolio`
- `purpose://project-work.work-items`
- `purpose://project-work.share-selected-intent`
- `purpose://project-work.current-status-and-outstanding`
- `purpose://gui.quality.functional-accessible`
- `purpose://access.audit.privacy`
- `purpose://test.acceptance.project-work`

### 5.1 Operator visibility

> Brukerens frihet skal i minst mulig grad være avhengig av infrastruktureierens velvilje.

The principle follows from equal human worth and human agency. The dedicated
Goal is `goal.self-determination.data.manner.operator-visibility`. Its purpose
is a documented draft in this book. It grants no access and makes no claim
about protection in a running installation.

**Research question for the HAVEN master's project**

> Hvordan kan mennesker samhandle i HAVEN samtidig som selv den som drifter
> infrastrukturen, får vite minst mulig om hvem de er, hvem de har kontakt
> med og hva de gjør?

For unique representation, can a group detect a second enrolment without
giving the operator an identifier that follows the person into another group?
For simulation, can the researcher estimate the agreed group statistic
without exposing individual histories or a map of relationships across snapshots?

**Design review.** Start with a specific task the owner must be able to complete.
Declare the minimum information each party needs, for what purpose, at which
site, with which permitted processing, for whom and for how long. Include
derived records. A recipient's need to see a message does not establish the
host's need to know when it was read.

| Question | Evidence to collect with synthetic participants |
| --- | --- |
| Who can read content or authorize access? | Identify who holds keys, can recover them, can issue grants or can change the software. Separate an operator inspecting records from one controlling the running host or a client update. |
| What remains visible? | Inspect the node, transport intermediary, notification provider, logs, backups and research export separately. Include identifiers, addresses, timing, sizes, retention and who can join the views. |
| What can be inferred? | Test whether two events refer to one person, reveal a relationship or distinguish a private read from no read. Repeat with the combined records available to the same operator. |
| Does the owner retain control? | Verify create, read, edit and read back. Deny a different owner and an ungranted agent. Withdraw an agent grant during a pending read, check the open feed and a retry after restart, then repeat the owner's own edit and read. |

**A falsifiable comparison.** Use the same synthetic workload and required
service outcome for both designs. Keep the answer key separate. Before the run,
name the observer, permitted disclosures, observation window, utility threshold
and maximum acceptable inference rate. For example, give an evaluator balanced
pairs of sessions from the same or different people in two groups. Count correct
links, false links, missed links and correct separations on held-out pairs.
Report the denominator and uncertainty. Random guessing has 50% expected
accuracy on this balanced task. A near-chance result for one evaluator leaves
other observers and other inference methods untested.

An unnecessary stable identifier, a private read event visible to an unintended
party, continued disclosure after revocation, or loss of owner access fails the
review. Prefer the design that exposes less while meeting the agreed service
goal. Record remaining inferences and untested surfaces explicitly. Let owners
inspect evidence concerning them without building a central activity history.
Publish aggregate results with the revision and test conditions. Keep real
identities, keys and contact graphs out of the evidence.

Related terminology and design considerations are in
[RFC 6973 §5.2.1](https://www.rfc-editor.org/rfc/rfc6973.html#section-5.2.1)
and [§6.1](https://www.rfc-editor.org/rfc/rfc6973.html#section-6.1).

## 6. Matching Faster Than Sparse Cosine

Sparse cosine over all purpose nodes is useful as a fallback, but it should not be the first pass for a structured HAVEN taxonomy.

Recommended v0 matching pipeline:

1. Normalize text and visible capability names.
2. Check exact `purposeRef` and alias hash maps.
3. Use a token inverted index to shortlist nodes from aliases, titles, Goals, interests, and capability hints.
4. Boost candidates with visible Cell/keypath matches.
5. Prefer deeper nodes when evidence is specific.
6. Attach cross-cutting facets separately.
7. Use sparse cosine or embeddings only as a top-K reranker when deterministic lookup is not enough.

This should be faster than full sparse cosine because most prompts will be resolved by hash maps, postings lists, and small top-K reranking.

## 7. Shared Heritage And LCA

For the tree itself:

- assign a stable integer ordinal to each node
- store `parentOrdinal`
- store `depth`
- store DFS `entry` and `exit` numbers for constant-time ancestor checks
- store either binary-lifting parents or an ancestor bitset for lowest-common-ancestor lookup

For small and medium taxonomies, an ancestor bitset is especially attractive:

- `isAncestor(a, b)` is a bit test
- shared heritage is `ancestorBits(a) & ancestorBits(b)`
- nearest shared purpose is the deepest set bit from that intersection

For larger taxonomies, keep Euler tour intervals for `isAncestor` and binary lifting for `LCA(a, b)`.

Cross-cutting facets should not distort the primary ancestor. The runtime already follows this idea by excluding quality/governance/validation/knowledge/grounding branches from the primary LCA and reporting an all-purpose LCA separately.

## 8. New Purpose Capture

The candidate purpose `purpose://purpose-taxonomy.capture-and-place` describes the next layer:

- capture purpose candidates from prompts, failed matches, missing capabilities, reviews, and repeated user corrections
- deduplicate by canonical alias, token signature, capability overlap, and nearest ancestor
- stage high-confidence safe placements without mutating canonical runtime taxonomy
- queue low-confidence, consent-sensitive, or high-impact candidates for a human review accumulator
- summarize trends so humans decide categories and policy, not millions of individual notices

The accumulator should report:

- most requested new purposes
- strongest nearest-parent proposals
- unresolved capability clusters
- candidate Goals that lack verifiers
- consent or privacy-sensitive branches needing explicit approval

`purpose://candidate.tillitspakke-agentflaate.*` is used in the delivered WP1–WP10 of the [agent fleet trust package PDD](../Deliverables/PDD_tillitspakke-agentflaate_2026-09-08/TESTRESULT.md) (see [Chapter 36](36_Agent_Trust_Package.md)); these nodes remain candidates and require Kjetil's approval before promotion to canonical taxonomy.

`purpose://candidate.game-workshop.*`, `purpose://candidate.tool-library.*`, `purpose://candidate.game.*` and `purpose://candidate.workbench-assistant.*` (48 nodes) come from the [game workshop PDD](../Deliverables/PDD_spillverksted_2026-10-09/STATUS.md). Kjetil approved them in the Formålstrær page on 2026-10-09, and they were added on 2026-10-14. The root hangs under `purpose://human-agency`. They are still candidates; adding them does not promote them to canonical runtime taxonomy.

141 candidate nodes come from round 3 of the [purposeRef-required PDD](../Deliverables/PDD_purposeref-paakrevd_2026-12-04/STATUS.md) (T7b, HD-0638, 2026-12-10). CellScaffold product code used these refs without `purpose://`, for example `personal.chat.assist.*`, `arendalsuka.*`, `conference.*` and `admin.*`; the code now writes them in notation form. Each node hangs under an existing node: `purpose://event.participation`, `purpose://copilot.chat`, `purpose://publication.publish-own-work`, `purpose://preference.owner-controlled`, `purpose://knowledge` and others. The title is the ref itself and the summary names where the ref is used. Their meaning has not been reviewed: the owner sets title, Goal and verifier when moving a node from candidate to draft. 13 refs had no clear parent; Kjetil approved a parent for each on 2026-12-13 ([runde3/uten-forelder.md](../Deliverables/PDD_purposeref-paakrevd_2026-12-04/runde3/uten-forelder.md)). 12 of them and the new `purpose://event.privacy-preserving-networking.meet-relevant-people` (replacing the commons term `purpose.meet_relevant_people`) are registered as candidates; `personal.chat.simulation.respond` was a test role and was removed from the code instead. The nodes were made with [runde3/kandidater.py](../Deliverables/PDD_purposeref-paakrevd_2026-12-04/runde3/kandidater.py).

## 9. Current Runtime Bridge

`CellScaffold/Sources/App/Support/PurposeKnowledgeBase.swift` contains the first
runtime snapshot of this knowledge base. It intentionally mirrors the same
single-parent tree and cross-cutting facets, but keeps the implementation small:

- `purpose.knowledge.resolve` accepts either prompt text or explicit
  `purposeRefs`.
- matching uses normalized aliases, token postings, visible capability hints,
  deterministic facet expansion, and nearest-shared-purpose lookup
- the resolver returns `haven.purpose-knowledge-resolution.v0`
- output is side-effect-free and does not mutate Perspective or Entity state
- unknown prompts fall back to `purpose://prompt.unknown` instead of inventing a
  purpose

`purpose.context.pack` builds on that resolver and returns
`haven.purpose-context-pack.v0`:

- compact prompt text for an AI agent (`compactText`)
- selected purpose nodes with Goals and ancestor context
- root principle and nearest shared purpose
- response guidance for how to express purposes in user-facing language
- progressive hydration instructions for loading a local subtree only when
  needed
- candidate-intake metadata when the prompt resolves to unknown

The bridge is deliberately conservative. It does not yet mutate canonical
runtime taxonomy, write new purpose candidates, or load the JSON artifact at
runtime.

## 10. Current Limits

This chapter, JSON file, and runtime snapshot do not yet constitute a complete
automatic purpose-governance system.

Known limits:

- Candidate nodes are not canonical runtime taxonomy until reviewed and promoted.
- The derived JSON index is generated from the JSON artifact; runtime currently
  uses a compact Swift snapshot rather than loading the JSON index directly.
- `purpose.context.pack` is a deterministic context pack, not an autonomous
  prompt authoring engine or model policy.
- External source records are limited to local checked sources in this first pass.
- Personal semantic context cells for Home/Work/lunch-time are not implemented here.
- The human review accumulator is described as a purpose and Goal, not built as a Cell in this change.

## 11. Implementation Next Steps

Recommended next steps:

1. Add a JSON loader/validator path for `haven_purpose_knowledge_base_v0.json`
   once the compact snapshot contract has stabilized.
2. Wire the derived `nodeOrdinal`, `parentOrdinal`, `depth`, DFS intervals, and
   ancestor bitsets into a resolver test.
3. Extend `grounding.decompose` so it can consult `purpose.knowledge.resolve`
   for candidate expansion while keeping deterministic templates authoritative.
4. Let AI/provider prompts request `purpose.context.pack` before model calls, and
   hydrate a subtree only when compact context is insufficient.
5. Add a candidate-intake record type with nearest-parent, evidence, confidence, and review-state fields.
6. Keep runtime canonicalization conservative: automatic staging is allowed, automatic canonical mutation is not.

## 12. Commons Taxonomy Mapping (2026-12-04)

The commons taxonomies in CellProtocol (`commons/taxonomies/haven.core`,
`haven.sdg`, `haven.conference`) and this knowledge base are one purpose tree
with one root. Book 23 holds the tree: hierarchy is only in `parentRef`. Commons
keeps its stable `term_id` values for the TaxonomyResolver, Perspective
documents, and `SDGPilotPurposeCatalog`, and each commons term with
`kind: "purpose"` points into this tree with `mappings.purposeRef`.

Translation rule:

- If Book 23 already has the need, the commons term points to that node. No new
  node is made.
- Otherwise the new node gets the ref `purpose://<name>` for the commons id
  `purpose.<name>`, status `candidate`, and `scope: "commons"`.

| Commons term | Book 23 node | Note |
|---|---|---|
| `purpose.human-equal-worth` | `purpose://root` | same root principle |
| `purpose.net-positive-contribution` | `purpose://value-and-commons` | same need |
| `purpose.network`, `purpose.discuss` | `purpose://contact.communication` | labels added as aliases |
| `purpose.collaborate`, `purpose.share` | `purpose://digital-work.coordinate` | «dele»/«share» is not an alias: too common, gave false hits |
| `purpose.present` | `purpose://event.participation` | labels added as aliases |
| `purpose.buy`, `.sell`, `.hire`, `.invest` | `purpose://buy`, `sell`, `hire`, `invest` under new `purpose://exchange` | new candidates |
| `purpose.learn`, `purpose.research` | `purpose://learn`, `purpose://research` (child of learn) | new candidates |
| `purpose.sdg.*` (25 purpose terms) | `purpose://sdg.*` under new `purpose://sdg` (child of `value-and-commons`) | new candidates; goalRef is the commons goal template |

The commons `broader` relations stay in the packages for the TaxonomyResolver.
Where they disagree with `parentRef` here, this tree decides placement.

Commons terms of other kinds (`goal`, `interest`, `topic`, `role`, `value`,
`skill`) are not purposes and are not mapped. `haven.conference` has topics and
roles only.

Every new node has matching aliases in Norwegian and English, so the matcher can
find it from what people actually write.

Checks:

- `node Tools/PurposeKnowledge/check_commons_mapping.mjs <CellProtocol>/commons/taxonomies`
  fails if a commons purpose term has no `mappings.purposeRef`, the ref does not
  exist here, or `purpose.human-equal-worth` does not map to `purpose://root`.
- CellProtocol `TaxonomyResolverTests.testEveryCommonsPurposeTermMapsToBook23PurposeRef`
  checks the same inside CellProtocol, without reading this repository.
- `Tools/PurposeKnowledge/fixtures/purpose_eval_cases.v0.jsonl` has cases
  `commons.*` for buying, selling, hiring, investing, learning, research, SDG
  references, and networking.

All new nodes are candidates. Adding them does not promote them to canonical
runtime taxonomy, and they are not in the CellScaffold `PurposeKnowledgeBase`
snapshot yet. A purpose only narrows a right; it never grants one.

## Database privacy and key custody candidate (2026-09-22)

`purpose://access.audit.privacy.database-key-custody` is a candidate child of
`purpose://access.audit.privacy`, with goal
`goal.database-key-custody.owner-control`. Preserve owner-controlled access to
private cell data and independent service instances through per-cell SQLCipher,
recipient-encrypted key custody, a separate IdentityVault/Keychain unlocking
root, explicit recovery and bounded local sessions. A model may discover and
explain this solution; discovery supplies neither keys nor authorization.

The candidate is represented in the machine-readable artifact, derived index,
CellScaffold `PurposeKnowledgeBase` and the informational configuration
`Private celledata og sikker nøkkellagring`. The [Book 25 database profile](25_SecretCredentialCell.md#implemented-database-key-profile-2026-09-22)
records concrete APIs and verification limits. Shared multi-user server workloads,
admin access, unattended delegation and hardware custody must not be inferred
from a match on “database” or “keychain”.
