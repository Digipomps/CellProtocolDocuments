# Chapter 35 — Purpose-Driven Development Workflow

Status: draft-canonical-source · Created 2026-09-03 · Last verified against tooling: 2026-09-03

This chapter is the contract for how development work in HAVEN is defined,
agreed, built, tested and remembered. It applies to code (CellProtocol,
CellScaffold, Binding, PalazzoScaffold, Python companions), to
CellConfiguration/skeleton work, and to combinations of cells. It is the
development-side counterpart of Chapter 30 (panel task decomposition): Chapter 30
adjudicates claims; this chapter delivers things Kjetil will see and use.

The method is intended to become cells in HAVEN. Until then, the skill
`.claude/skills/haven-purpose-driven-dev/SKILL.md`, the JSON files in `Book/`,
and `Tools/PurposePackages/purpose_dev.py` are the reference implementation.

## 1. The problem the workflow solves

Three recurring failures are on record and each has a mechanism here:

| Failure (lesson ref) | Mechanism |
|---|---|
| Kjetil expected something else than what was shown, usually GUI (`lesson.text-ux-is-not-design`) | Gate **G1-GUI**: a rendered image per surface and state is approved before any implementation; the image is the acceptance reference. |
| A plan or document was delivered instead of the thing (`lesson.plan-instead-of-delivery`) | §3 *expectation contract* lists the concrete artifacts; after **G2** only those count as progress. |
| Known mistakes were repeated (`lesson.bridge-inferred-architecture-from-one-use`, `lesson.cellscaffold-two-holes`, tooling lessons) | The **lessons register** is matched on tags/purposeRefs and printed at decomposition time; preventions become derived tests on packages. |

## 2. Objects

### 2.1 Purpose node

Same shape as `haven.purpose-knowledge-base.v0` nodes (Chapter 23):
`purposeRef`, `parentRef`, `title`, `summary`, `status`, `goal{goalRef, lifecycle,
outcome, successSignals[], verifier}`, `matchingHints`. Package nodes add
`derivedTests[]` (below). New task-local nodes are `purpose://<slug>.<name>`
with `status: candidate` (the status is a field, never part of the ref; Chapter 23 §2.1); they enter Book 23 only through the capture process in
Chapter 23 §8, never by side effect.

Decomposition is **classification first**: choose from Book 23 and the packages,
then name what is missing. A model may select among candidates; it never mints
`purpose://` refs (Small_Model_Purpose_Decomposition_Research_2026-07-11).

### 2.2 Derived test

```json
{ "testRef": "test.gui.parity", "kind": "inspection",
  "description": "Side-om-side referanse/faktisk per flate.",
  "how": "Screenshot fra Porthole/Binding i samme viewport som referansen; lim inn i ACCEPT.md.",
  "evidence": "ACCEPT.md#parity" }
```

`kind` ∈ `command | inspection | measurement | artifact`. A test without `how`
and `evidence` is an intention and fails validation. Status at run time:
`venter | grønn | rød | blocked`.

### 2.2a Observable goal (`observable`, since 2026-11-09)

A purpose that sits on a GUI element (`SkeletonModifiers.purposeRef`, CellProtocol
`Docs/Skeleton_Purpose_Ref_Contract.md`) or on a cell action may carry an optional
list `observable`, on the node itself or on a derived test. Each entry is an object
with `kind` from a closed vocabulary and the arguments that word requires. A generic
runner (Playwright for Porthole web, a Swift test for cells) reads the list and
performs it; `purpose_dev.py validate` rejects anything outside the vocabulary
(`Tools/PurposePackages/purpose_observable.py`).

| kind | required | optional | what the runner checks |
|---|---|---|---|
| `opensTab` | `tab` | | the Tabs element's `activeTabStateKeypath` becomes `tab` |
| `dispatches` | `actionKeypath` | `payloadShape` (key → `string|integer|number|bool|object|list|null`) | the element sends that action, with a payload of that shape |
| `showsState` | `keypath` | `equals` | the value at `keypath` is visible, optionally equal to `equals` |
| `insertsWidget` | `widgetKind` | | a component of that kind appears on the surface |
| `navigatesTo` | `configuration` | | that configuration opens |
| `changesState` | `keypath` | `equals` | after the action the cell's state at `keypath` changed, optionally to `equals` |

```json
{ "purposeRef": "purpose://game-workshop.project.create-from-wish",
  "observable": [ { "kind": "dispatches", "actionKeypath": "gameHelper.ask", "payloadShape": { "text": "string" } },
                  { "kind": "showsState", "keypath": "gameHelper.helper.state.message" } ] }
```

The vocabulary grows only through the lessons register, when a pilot shows a word is
missing (decided by Kjetil 2026-11-08, PDD `formaal-som-gui-test`). An `observable`
never grants a right; it says what a test may expect to see.

### Acceptance through the user's normal entry point

The executor derives acceptance conditions from the user's intent. Someone asking to “keep the bridge up” need not know the protocol or the diagnostic commands. Use this rule when defining a job and when a failed dependency changes the work required to complete it.

1. **Name the outcome.** Identify the actor and role, their starting state, their normal entry point, their action and the effect they or the intended recipient can observe. Record any required route, authority or data constraint.
2. **Define the evidence before choosing a fix.** Identify the environment and shipped versions that must work together. Pick an observation that distinguishes success from the reported failure. For a continuing service, include a relevant transition such as idle time, lease renewal or a second participant joining. Choose a duration that crosses it. Record which thresholds come from the requester and which the executor derived.
3. **Challenge the test.** Could it pass with the original defect present? Use an old version, a safe negative control or a recorded failing trace where useful. Tighten the test if the wrong account, a cached value, a service health check or a fresh connection could produce the same evidence. An isolated reproducer can establish cause. Acceptance uses the agreed user path.
4. **Own the dependency.** When a required step fails, record the failure and take repairing its cause as a subgoal of the original job. Trace the first failing boundary, repair it within the granted authority, repeat the failed step, then repeat the original user journey. Count interrupted operations even when a retry succeeds. Work that depends on the failed step waits for verification. When further progress requires an owner's consent, access or scope decision, request the specific item and continue independent work. Keep the original purpose open.
5. **Give a checkable receipt.** Record the versions, role, entry point, observation period, expected and observed effect, and evidence location. Preserve the product’s privacy guarantees in the receipt. Distinguish reproduction, repair tested in isolation and verification in the intended environment. Missing evidence leaves that criterion open. The requester retains the G3 acceptance decision.

A compact specification is “As **[actor in starting state]**, I can **[act through the real entry point]** and **[observe the intended effect]**, including **[relevant transition]**. The executor owns failures in the necessary steps. Verify with **[evidence that would fail for the original defect]**.”

| Worked case | Observable acceptance | What would wrongly pass a weaker test |
|---|---|---|
| Binding and BridgeCell | With the existing pairing, open the installed app and read a cell through its single or multiplexed bridge. On the original open surface, observe a fresh update after idle time and after each signed renewal, with the physical connection and existing subscription intact. Confirm that each renewal advanced the expiry. For the five-minute lease in this incident, use three cold starts and one continuous run of at least ten minutes covering two renewals. Require zero unexpected disconnects and zero duplicated writes. | The agent process stays alive, HTTP returns 200, or a newly opened bridge reads a cell while the original subscription has stopped. |
| A poll in a conversation with an invited participant | An authorized test participant accepts the invitation, opens the poll through the conversation and votes. The participant gets the permitted confirmation. When results are released, an authorized viewer sees one additional ballot in the same poll. Use controlled starting totals and preserve voter anonymity where required. | The organizer votes with their own account, the UI displays a poll, or a fixture already contains a vote. |

This section is the common rule. Project instructions, templates and Deploy handoffs link here. Task records hold the local thresholds and results.

### 2.3 Purpose package (`haven.purpose-package-set.v0`)

`Book/haven_purpose_packages_v0.json`. A package is a reusable bundle:
`packageRef`, `triggers{surfaces[], tags[]}`, `purposes[]` (nodes with derived
tests), `inheritedPurposeRefs[]` (Book 23 nodes and facets that ride along),
`requiredArtifacts[{path, gate, description}]`, `lessonRefs[]`. Packages in
`alwaysAttach` are attached to every task. Packages are *not* rights and do not
authorize anything (Purpose_Bound_External_Action_Contract_2026-08-03).

Initial packages: `pkg.std.everything-works` (always), `pkg.std.gui-surface`,
`pkg.std.cell-contract`, `pkg.std.cell-combination`, `pkg.std.codex-handoff`.
Chapter 23's five facets are the de facto older form of the same idea; packages
reference them through `inheritedPurposeRefs` rather than duplicating them.

### 2.4 Lesson (`haven.lessons-register.v0`)

`Book/haven_lessons_register_v0.json`. Required fields: `lessonRef, date,
symptom, cause, prevention, purposeRefs, tags, source`; `severity` ∈
`blocker | major | minor`. `symptom` is the observation; `cause` is what is
documented (write `ukjent` rather than guess); `prevention` is phrased so it can
be lifted into a `derivedTest`. Lessons are matched on `tags ∩ (task tags ∪
surfaces)` or `purposeRefs ∩ attached purposes`.

Optional since 2026-12-18 (HAVEN mode WP-A, Kjetil): `occurrences[]` (`{date,
source}` per observation) and `enforcedBy[]` (`preflight:|runner:|ci:|cell:|script:<what>`
or `judgment:<why>`). A lesson with two or more occurrences and no `enforcedBy`
fails `validate`: a rule broken twice becomes a check, not more text. Once a
lesson is enforced, the matching text in CLAUDE.md/AGENTS.md is removed.
`purpose_dev.py enforcement` prints how many lessons are enforced.

### 2.5 Task folder

`Deliverables/PDD_<slug>_<date>/` with `FORMAALSSPEC.md` (§0–§7, see
`Prompts/Purpose_Driven_Dev_Spec.md`), `STATUS.md` (gates, surfaces, tags, plan
switches), and after G1: `PLAN.md`, `TESTRESULT.md`, `ACCEPT.md`, plus the
artifacts the attached packages require (`images/`, `skeleton/`, `contract/`,
`dataflow.md`, `handoff/`).

## 3. Phases and gates

```
P0 Intent ──► P1 Decompose ──G1──► [P1-GUI Render ──G1-GUI──►] P2 Plan ──G2──► P3 Implement ──► P4 Test ──► P5 Accept ──G3──► P6 Learn
                 ▲    │                                                                                          │
                 └────┘ iterate until Kjetil approves                                                            └──► lessons, promotions, package updates
```

| Gate | Set by | Precondition enforced by `validate` |
|---|---|---|
| G1 | Kjetil | `FORMAALSSPEC.md` exists, no TBD/TODO |
| G1-GUI | Kjetil, looking at the image | `images/` non-empty (and `skeleton/` when Porthole-rendered); required whenever surfaces include `gui skeleton porthole binding web` |
| G2 | Kjetil (or "auto" for small tasks, said explicitly) | G1 approved; G1-GUI approved for GUI tasks; `PLAN.md` and package artifacts present |
| G3 | Kjetil | `TESTRESULT.md`, `ACCEPT.md`, `STATUS.md` present |

A gate is a word from Kjetil, recorded as `- G1: godkjent <date>` in STATUS.md.
The tool cannot approve; it can only refuse.

## 4. Tooling

`Tools/PurposePackages/purpose_dev.py` (stdlib Python; runs in the macOS terminal
and in the Cowork VM through `device_bash`):

- `lookup --tags … --surfaces …` — which packages attach, their purposes and
  derived tests, the lessons to read, and Book 23 nodes that lexically match.
- `new <slug> --intent "…" --tags … --surfaces …` — creates the task folder with
  the spec prefilled (§4 and §5 generated).
- `validate [taskdir]` — schema and reference integrity of packages and lessons;
  gate/artifact consistency of a task folder.
- `gates <taskdir>` — gate readiness at a glance.
- `lesson add <taskdir>` — append a lesson interactively.

Codex follows the same files: give it the task folder path and the skill path;
it needs nothing else.

## 5. Where this knowledge lives — evaluation of RAG, graph and files

Kjetil asked whether the purpose packages and lessons should go into a RAG store,
a graph database, or something else. Decision for v0: **files in git are the
source of truth; indexes are derived; no new database.** Reasons:

1. Chapter 23 already defines the purpose tree as a JSON source with a derived
   index (`derive_purpose_index.mjs`: ordinals, DFS ranges, ancestor bitsets,
   token/capability/goal postings) and a deterministic resolver. Packages use the
   same node shape, so they can be merged into that index without a new store.
2. `Tools/ModelKnowledge/extract_haven_graphs.py` already derives
   `haven_purpose_graph.json`, the Book link graph and the claim/source graph.
   A graph *view* exists; a graph *database* would add an operational dependency
   for 57 + 12 nodes and 15 lessons.
3. The research on small-model decomposition (2026-07-11) and the AI Act
   derivation (2026-08-18) both concluded that matching must be classification
   over a known, structured set with confidence routing — which is what a
   versioned file plus a deterministic index gives, and what free-text RAG
   retrieval does not guarantee (`lesson.free-text-is-not-a-declaration`).
4. Retrieval for humans and agents already exists read-only through
   `Tools/HavenDocsMCP`; adding the two JSON files to its resources makes them
   searchable without a second retrieval path.

Revisit when any of these holds: more than ~300 lessons; lessons must be found by
semantic similarity across repositories rather than by tags/purposeRefs; or the
method has moved into cells and the runtime needs its own store. At that point the
natural home is a HAVEN cell that owns the register, with the same schema — not an
external database.

## 6. Roles

- **Kjetil** states intent, approves G1/G1-GUI/G2/G3, decides promotions to Book 23.
- **Losen (Claude)** decomposes, renders, plans, records lessons, keeps STATUS.md true.
- **Codex** implements work packages from PLAN.md and runs `command` tests; reports
  into TESTRESULT.md.
- **Xcode / Porthole** render and build; screenshots from them are the parity evidence.

## 7. Boundaries and non-goals

- Purposes never create, widen or inherit rights; `purpose://prompt.unknown` fails closed.
- No canonical mutation of Book 23 without Kjetil; task-local nodes stay `candidate`.
- No documentation of planned behaviour as implemented; every artifact carries a date.
- This chapter does not define how the method becomes cells; that is a later chapter
  with its own contract JSON.

## 8. First trial

The first real run is the Palazzo guest-ordering skeleton
(`Deliverables/PDD_palazzo-gjestebestilling_<date>/`), chosen because it exercises
all three: GUI gate, cell contracts (`lesson.cellscaffold-two-holes`) and cell
combination with OrderX/GastroPlanner/Planday integration boundaries.
