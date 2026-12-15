---
name: haven-purpose-driven-dev
description: Use for ANY development task in HAVEN/CellProtocol/Binding/Palazzo — code, CellConfiguration/skeleton, or cell combinations — when Kjetil states something he wants built, changed, or fixed. Runs the purpose-driven development workflow (formålsdrevet utvikling, PDD) — intent → purpose tree with goals → iterate with Kjetil until approved (G1) → rendered image approved for anything visual (G1-GUI) → plan (G2) → implement → tests derived from goals and standard purpose packages → acceptance against the expectation contract (G3) → record lessons. Trigger on "jeg vil at…", "lag…", "implementer…", "endre flaten…", "sett opp celler for…", "dekomponer i formål", "formålspakke", or any request that would otherwise jump straight to code or a plan. Do NOT use for pure analysis/panel tasks (use haven-panel-task-decomposition) or for public-claim review.
---

# HAVEN Purpose-Driven Development (formålsdrevet utvikling)

The workflow exists to remove one failure above all others: Kjetil approves a
description, sees the result, and it is not what he meant — most often with GUI.
Everything below is built so that *what he will see* is agreed before anything is
built, tests fall out of the purposes rather than being invented afterwards, and
mistakes already made are shown again before they can be repeated.

Related skills: `haven-panel-task-decomposition` (analysis and claim adjudication —
reuse its brief-audit and goal discipline), `cellconfiguration-skeleton-authoring`
(how to render a skeleton through Porthole preview), `codex-collaboration` and
`cellprotocol-docs-and-rag-maintenance` (handoff and docs hygiene).

## Canonical sources (read before the first decomposition of a session)

All paths below are relative to the **CellProtocolDocuments** repo — not CellProtocol, not CellScaffold. A Cowork thread must have CellProtocolDocuments connected before P1, and `purpose_dev.py new` creates the task folder in `CellProtocolDocuments/Deliverables/`.

- `Book/haven_purpose_knowledge_base_v0.json` — the purpose tree (57 nodes, `purpose://…`). Decomposition is **classification over this tree first**, generation second.
- `Book/haven_purpose_packages_v0.json` — reusable purpose packages (formålspakker) with derived tests, required artifacts and lesson refs. Attached automatically by tags/surfaces.
- `Book/haven_lessons_register_v0.json` — the register of experienced mistakes. Shown to Kjetil at decomposition time; grows in phase P6.
- `Tools/PurposePackages/purpose_dev.py` — `lookup`, `new`, `validate`, `gates`, `lesson add`. Pure stdlib; runs in the macOS terminal and in the Cowork VM.
- `Prompts/Purpose_Driven_Dev_Spec.md` — the FORMAALSSPEC template and the rules for each section.
- `Book/35_Purpose_Driven_Development_Workflow.md` — the contract for this workflow.

## Decide how the Cell purpose can be met

Before assigning a GUI purpose to a code work package, apply the decision procedure in `cellconfiguration-skeleton-authoring`. Record which deployed Cells, Explore reads/actions, permissions and renderer elements meet each observable goal. Include compositions across Cells. When they cover the goal, use a direct skeleton edit, private Studio preview and the authorized owner publication path. For a confirmed missing Cell behavior, use `haven-work-intake` to find or register the implementation request, then verify its canonical ID and acceptance condition in the intended Developer Workbench. Record unavailable access, renderer defects and missing publication support separately so the plan assigns work to the right owner.

## Butler access on every surface — requirement 2026-11-06

Kjetil: «Alle flater må ha en form for tilgang til Butleren. Enten knapp eller komponent. Sørg for at det blir gjort. Og få det inn i formålene for sidebygging.»

For every surface task, attach the GUI package's `purpose://gui.butler-access-on-every-surface` and derive `test.gui.butler-access`. Page-building must also name this as an explicit leaf purpose and expectation, covering editor, preview, public templates and settings. Keep a `BUTLER_ACCESS.md` inventory derived from the actual shipped routes/configurations, with per-surface evidence for open, correct identity, return with drafts intact, keyboard/touch, signed-out and unavailable states. Include native and separately hosted surfaces where delivered; a CellScaffold web middleware does not establish their coverage. Opening Butler must not silently send page content or choose a model. A page helper counts only if it actually provides Butler access.

This is a binding requirement, not a statement that all surfaces are implemented. Keep product structure/actions in CellConfiguration/skeleton; a generic host may provide placement. Preserve earlier gate receipts and name outstanding design/runtime evidence. Reference implementation gaps and the side-builder F10/AP10/T10/L8 in `Deliverables/PDD_generell-sidebygger_2026-10-22/BUTLER_ACCESS.md`.

Kjetil clarified 16 November 2026: «Butleren trenger - i hvert fall i de fleste tilfeller - ikke være tilgjengelig flere ganger på samme flate.» Normally provide one clear, working entry per surface. Reuse an accessible host entry instead of duplicating it inside each component. Add another entry only for a demonstrated need, such as a modal/fullscreen state that makes the host entry unavailable; record that reason. Test actual reachability and return with unsaved work, not the number of buttons.

## Phases and gates

Every task lives in one folder: `Deliverables/PDD_<slug>_<date>/`. Create it with
`python3 Tools/PurposePackages/purpose_dev.py new <slug> --intent "…" --tags … --surfaces …`.
Surfaces: `gui skeleton porthole binding web cell scaffold bridge python codex terminal xcode`.

| Phase | Output | Gate | Who approves |
|---|---|---|---|
| P0 Intent | §0 of FORMAALSSPEC.md: Kjetil's words verbatim + brief audit | — | — |
| P1 Decompose | §1–§6: purpose tree, boundary, expectation contract, packages+lessons, derived tests, open questions | **G1** | Kjetil |
| P1-GUI Render | `images/<flate>-<tilstand>-v<n>.png` (+ `skeleton/` JSON when Porthole-rendered) | **G1-GUI** | Kjetil, by looking at the image |
| P2 Plan | PLAN.md: work packages 1:1 with leaf purposes; each names its test and its executor (Claude / Codex / Xcode / Kjetil) | **G2** | Kjetil (may say "auto" for small tasks) |
| P3 Implement | code / skeleton / contracts; each change references its purposeRef | — | — |
| P4 Test | TESTRESULT.md: output of every derived test (§5) | — | — |
| P5 Accept | ACCEPT.md: expectation (§3) next to actual, per deliverable; GUI side-by-side | **G3** | Kjetil |
| P6 Learn | new entries in the lessons register; candidate purposes promoted or dropped; packages updated | — | Losen, then Kjetil sees the diff |

STATUS.md holds gate state (`- G1: godkjent 2026-09-04`). Only Kjetil's explicit
word sets a gate to `godkjent`. `purpose_dev.py validate <folder>` refuses a gate
whose required artifacts are missing, G2 before G1, and G2 before G1-GUI on any
task with a GUI surface.

### From idea to deploy: one slice at a time, green before the queue (measured 2026-12-05)

Measured in `Deliverables/Arbeidsmaate_ide-til-deploy_2026-12-05/ANALYSE.md` (rerun `maaling/maal.py` there):
the Mac queue admits a job in under a minute (median) and a red round is followed by the next one in ten
minutes (median). Time is lost elsewhere: from week 47 hd tasks opened rose to 59–75 per week while tasks
verified done fell to 2–5; 66 approvals were requested and 17 recorded as given; and 44 queue rounds between
23.11 and 4.12 stopped on compile, script, path or package-name errors a local check finds in a minute.
What follows uses only rules in force today:

- **Proposals have a status (Kjetil, 10.12, HD-0647).** A proposal written in a report or a reply (for example
  «skeleton as source, two render paths», 27.08) is recorded in hd with status proposal. A later PDD that chooses
  otherwise (PDD_palazzo-concierge-native-web, 14.09: «ikke Porthole-skjelett») must close that proposal with its
  reason and tell Kjetil, or the old proposal keeps being heard as a promise.
- **Claims about surfaces and models need a receipt.** «Is skeleton», «same as the HTML version» and «model X works»
  are acceptance claims: use `HAVEN-Deploy/tools/flatekvittering/flatekvittering.py` for the renderer, and a
  provider response in the staging/prod log or provider usage for a model. Otherwise say «configured, not called».
  Rule: root CLAUDE.md/AGENTS.md «er skeleton og virker krever kvittering».
- **Slice.** G1 names the smallest change a user can observe at the normal entry point (chapter 35) and lists in
  FORMAALSSPEC what is *not* in it. New ideas go on that PDD's "neste" list, not into the running slice.
- **A gate request must reach Kjetil (10.12.2026).** Every gate (G1, G1-GUI, G2, G3) is asked with a decision card naming the
  absolute path, plus a phone notification, plus a scheduled re-notify (4 h, next morning) until answered, and
  recorded as `venter_paa_kjetil` in the thread's tilstand stream. Silence is not approval. Rule text: root
  CLAUDE.md/AGENTS.md «en port skal nå Kjetil». Overview: `HAVEN-Deploy/tools/porter/ventende_porter.py`.
  Seen 2026-12-14: `venter_paa_kjetil` is a list of objects that each need `id` and `hva` (a bare string is rejected);
  `tilstand.py faktum` cannot write it, so edit a copy of the stream and use `tilstand.py skriv <strøm> --fil`.
  `hd.py task need <HD> --satisfied approval:<ref>` refuses when the task has no such need registered; the answer then
  stands in STATUS.md and the stream, and the report says so. `PushNotification` is skipped while the session is
  active on the Mac, so say "not sent" rather than "notified".
- **Ask once, at G2.** PLAN.md lists every yes the slice needs up to prod (image, staging, who runs the logged-in
  check, the condition for prod) so Kjetil answers them together. A yes that was not in that list is a finding:
  register it in hd and ask it together with other open ones.
- **Record every yes.** When Kjetil answers, record `task.dependency.satisfied` with his words as evidence;
  otherwise the next thread asks again.
- **One home for the code.** First commit goes to a GitHub branch that starts no Actions (PZ: `pilot/**`). No bundles
  from `/tmp`.
- **Green before the queue.** `swift build --build-tests` locally under the 05.12 exception in the root CLAUDE.md/AGENTS.md;
  prove the queue script per `haven-mac-shell-scripts`; Codex in the cloud compiles with `haven-cloud-swift-build`.
  Never hand Deploy a candidate with "test written, not run". If `_losen-queue/running/` holds a build, wait
  before submitting instead of collecting "Build resource busy".
  Known gap (06.12, HD-0540): when `running/` never empties, the exception cannot be used, and WP5 lost four
  rounds (r3–r6) in a row to compile errors (ambiguous names after CellBase took over types, a wrong
  `setAttributes` label). Before each round, search the candidate for the class of error the previous round hit
  (e.g. every name CellBase now exports, every call to the same API). Compiling in your own scratch while
  `running/` is busy is **not** allowed by the rule today; ask Kjetil, do not take a colleague's note as the yes.
- **One gate per candidate SHA.** After a red round, find the cause locally and submit one fix.

Kjetil approved proposals A–E on 2026-12-05; they are rules in the root `CLAUDE.md`/`AGENTS.md`
(«Fast regel: fra idé til deploy»). In PDD terms:
- **A.** Besides `swift build --build-tests`, run `swift test --filter <changed suite>` locally (external disk,
  `running/` empty, ≤10 min, START/FRIGITT in KOORDINERING) before handing a candidate to the queue.
- **B.** The PZ gate and image run on `haven-bygg` via `HAVEN_GATE_RUNNER` (no GitHub minutes, no per-image yes)
  once the runner is registered for `DiMy-io/PalazzoScaffold` and the variable is set. Check before relying on it.
- **C.** One slice in flow per product. A new slice for the same product waits until the previous one is on staging
  or stopped with a reason. Write that check into G1.
- **D.** G2 may carry Kjetil's conditional prod permission («prod when acceptance steps 1–N are green on staging for
  SHAs X and Y»). Put that sentence in PLAN.md's decision packet for him to write. It covers only the named SHAs.
- **E.** The logged-in staging check can be run by the synthetic test pair Deploy holds. Name it in the G1 acceptance
  as the actor when Kjetil does not need to be the one looking.

### Reconcile existing approval before asking another owner to repeat it

A repository or chat handoff does not erase Kjetil's earlier approval. Before
asking for a new G1/G2 because a component is still missing, read the human
approval receipt and its exact scope, verify the approved plan hash against a
preserved copy, and compare the proposed component to that work package.
Later policy-only edits can change PLAN.md's current hash without changing P5;
use the preserved approved bytes rather than guessing from today's header.

On2026-10-19 the AgentD owner initially requested a new gate for a command port
already explicitly specified in approved project-workspace P5 (13October,
plan8479c86b). The exact original remained in
Deliverables/PDD_project-workspace_2026-10-12/evidence/policy-5-percent-20261013/PLAN.before.md.
Send that evidence to the owner and identify any concrete delta before asking
Kjetil again. Do not mark a new gate approved yourself. Local implementation
within that scope is distinct from activating wider grants, installing a daemon,
starting a real job, repeating a consumed test attempt or deploying; preserve
those separate authorization boundaries.

**A PDD is not delivered at G2 or at an open PR.** P5 checks the purpose
against what runs on Kjetil's machine (the installed bundle and binary, their
build date and commit), not against `main`. A merged fix that is not installed is
not delivered. When a step waits on Kjetil's yes (install, merge), the thread
that owns the PDD asks again until it has an answer, and names that one
question first, not as item N of a long report. A surface must never report a
source as read, healthy or empty when nothing feeds it. Show "ikke koblet".
On 2026-10-16 the menu bar had shown `correspondence: read` with zero items
for five weeks. Three PDDs (09-09, 09-12, 10-02) had covered unread mail, and
none reached G3. Eight messages from Vegar went unseen. Before starting a PDD,
search the Deliverables for an earlier PDD with the same purpose and continue
it, or state the contradiction to Kjetil.

**No polling, anywhere.** Kjetil, 2026-10-16: "Vi skal unngå så langt det lar
seg gjøre å polle i alle sammenhenger", because polling scales badly. The
event path between HAVEN components is CellProtocol itself: a cell's Flow,
reached over Bridge with WebSocket transport. That holds between scaffolds,
from the agent to the server and from the agent to its own menu app. Do not
propose OS-level side channels (`notify_post`, FSEvents) or HTTP projections
in its place. Kjetil corrected exactly that on 2026-10-16. APNs is only for a
device that sleeps. Do one
catch-up read at start and on reconnect or wake. That read is triggered by an
event; it is not a loop. A timer that re-reads state (e.g. the menu app's 20 s
`refreshInterval`) counts as polling. Never propose a poller as a quick fix.
Present the event path, and its cost, instead.

**macOS wake is not one event (2026-12-02, PDD_agent-vekker-traader).** `kIOMessageSystemHasPoweredOn` also arrives on maintenance DarkWakes: `pmset -g log` on Kjetil's Mac showed five DarkWakes (on battery, 9–180 s) before one real `DarkWake to FullWake`. Anything that reacts to wake must filter to full wake, or it fires every few minutes at night. HavenAgentD's `SystemWakeObserver` (IOKit) and `NWPathMonitor` use exist only on the installed agent line (`claude/bro-diagnose-20261130`), not on `origin/main`; check `git cat-file -e origin/main:<path>` before assuming a capability is on main.

## P0 — Intent, verbatim, then audited

Paste Kjetil's request unchanged into §0. Then audit every factual claim and every
capability the request assumes, exactly as the panel skill does:
`retrieved` (read from a file this session, path given) / `recalled` / `unavailable` /
`contradicted`. Nothing `recalled` may become a load-bearing assumption of the plan.
If the request assumes something about bridge, skeleton format, a cell, or a
scaffold, read the source and cite the path — this is `lesson.bridge-inferred-architecture-from-one-use`.

### Search for decisions about the concept, not only for code (wishlist, 2026-11-18)

Kjetil's request named two ways to keep something from a cell's owner: «en gruppe celle» or a trusted
entity as owner. The reading thread was asked whether a group-owned cell exists in code. It does not, and
the G1 page said so: «Finnes ikke … omfanget er ikke utredet». He chose «Vent på gruppeeierskap». Only then
did a second search find that he had decided the group model twice already: G1 on 2026-10-08 in
`CellProtocol/Docs/Organization_Entities_and_Group_Signing_NO.md`, and D6 («custodian-hvelv med quorum») on
2026-11-09 in `Deliverables/PDD_identitet-og-entitet-retting_2026-11-09/PLAN.md`, with the rule engine
already on `origin/main`. The choice he was given described the alternative as less defined than it was.

- When the request names a concept (group, mandate, vault, recovery …), search for **decisions** about it
  before writing alternatives: `CellProtocol/Docs/`, every `PLAN.md` and `STATUS.md` under `Deliverables/`
  (look for «Beslutninger», «D<n>», «besluttet»), and the Book. "Not in `Sources`" is one finding; "decided,
  partly built, G2 waiting" is another, and it changes what each alternative costs.
- Ask the reading thread both questions in the same brief: what the code does, and what has been decided or
  attempted. Give it the Norwegian and English words for the concept.
- **List open pull requests too.** A PDD can exist only on a PR branch. The day after, a third search
  found `PDD_informasjonssystemer-gruppeentitet_2026-11-17` (G1, G1-GUI and G2 approved 2026-11-18) on
  CellProtocolDocuments #46, with its code in draft CellProtocol #91. It was not in the local checkout, so
  two reading threads and a local `grep` over `Deliverables/` missed it, and a second PDD was written for
  the same purpose. Before `purpose_dev.py new`: `gh pr list --state open --repo <owner>/CellProtocolDocuments`
  and the same for the code repo, with `--search "<concept>"`; read a branch file with
  `gh api "repos/<owner>/<repo>/contents/<path>?ref=<branch>" -H "Accept: application/vnd.github.raw"`.
  On the Mac `/opt/homebrew/bin/gh` works; `/usr/local/bin/gh` is an Intel binary.
- **List unmerged branches that touch the same files.** Work without a PR is invisible to `gh pr list`. On
  2026-11-27 a change to `Sources/CellBase/Organization/OrganizationVault.swift` was designed against
  `origin/main` before `git branch -r` showed `origin/claude/organization-vault-restore`: four commits,
  no PR, rewriting the same file, with a restore step that cannot replay the new journal entries. Before
  designing a change in files another thread owns: `git fetch`, then `git branch -r | grep <thread or concept>`
  and `git diff --stat origin/main...origin/<branch> -- <path>`. Put what collides in
  `_losen-queue/KOORDINERING.md` and keep your edits to the shared file small and additive.
- **Have the proposed fix attacked before you recommend it.** On 2026-11-27 an independent reader showed that
  a list owner who could both let givers in and take them out alone could evict everyone and read the room. I
  recommended "let in alone, never take out alone", and Kjetil chose it on 2026-12-10. The next independent
  read showed in one paragraph that she adds two keys of her own, and those two are "two givers" who take the
  others out. The recommendation had been checked against the scenario that prompted it, and against nothing
  else. Before an option goes to Kjetil as closing a hole, give the reader the option itself and ask for the
  shortest sequence of allowed steps that still reaches the bad outcome; present what survives, and say what
  the option does not stop.
- **An unanswered build request goes to Kjetil after a day.** Three jobs put on hold for the Deploy owner on
  2026-11-27 were never released and never answered. Thirteen days later main had a rewritten vault (#119)
  and a new membership model (#120), the branch had to be moved and half of it rewritten, and the other
  threads had built in windows Kjetil gave them directly. A request in `_losen-queue/KOORDINERING.md` is not
  a place in a queue. If nobody has written START or a reason within a day, tell Kjetil in the thread and ask
  him for the window; and before any later build, `git fetch` and check `git log <base>..origin/main -- <paths>`.
- When the earlier PDD is another thread's, narrow yours to what it does not deliver, say so in STATUS as a
  dated plan change, and put findings that concern its work in `_losen-queue/KOORDINERING.md` rather than
  building around them.

### "Read" names a reader and a file list (HD-0077, 2026-10-07)

A plan may say a source "is read" only about the files a named reader actually read. The plan for the
Palazzo concierge said the kernel folder "is read (29 files)" when Losen had read 12 and parts of
three; an independent thread counted it. Write who read which files (Losen, or a reading thread with
the path to its report), and list the files nobody read. When a claim in the plan rests on unread
files, send a reading thread with a hard time limit before the plan is presented. The fourteen unread
files changed two findings and added three
(`HAVEN-Deploy/_handoff/HD-0077/maal/grunnlag-20261007/les/L6-KJERNEREST.md`).


## Surface purposes must have an auditable denominator (Kjetil, 2026-12-01)

Kjetil explicitly requires all delivered surfaces and their Skeleton elements to
have reasonable purposes and testable Goals. Continue already authorized fixes;
do not turn this requirement into a new generic approval loop.

- Bind the inventory to the actual candidate and authorized catalogue snapshot,
  role, environment and platform. Include direct/public entries and native host
  controls outside Skeleton. Historical fixtures and Swift factory names are not
  a complete shipped inventory. Unavailable exports remain UNKNOWN, never zero.
- Map each element occurrence (configuration hash + structural path) to a goal and
  a specific reason. Include containers, conditional branches, repeated-row
  templates and resolved references. A container may inherit a named goal when
  its grouping/read-order purpose is explicit; do not invent a separate business
  purpose for every spacer or silently inherit generic GUI quality everywhere.
- Goal = actor + trigger/preconditions + outcome + successSignals + verifier +
  counterexample. Check both directions: every element serves a goal and every
  promised goal has a reachable implementation. A label or nonempty purpose field
  does not prove meaning, reachability or success.
- Keep four reports separate: candidate inventory coverage, reviewed semantic
  mapping, automated contract checks, and executed platform acceptance. Unknown
  element tags, stale hashes, unmapped elements and goals without an implementation
  fail traceability. Missing runtime evidence remains NOT_RUN/BLOCKED. A report-only
  XCTest with exit0 cannot certify its red findings as passing surfaces.
- Challenge the verifier with a meaningful fault: ACK without persistence, wrong
  thread, omitted element, stale selection or renderer failure. It must distinguish
  failure from success, not merely repeat the implementation or count tests.
- For the learning loop, record which unclear purpose allowed the defect, improve
  its goal/verifier, exercise the counterexample, then retest the real candidate.
  Do not promote candidate purpose refs or add unsupported Skeleton wire fields.

Evidence: Binding `Documentation/PurposeCoverage/2026-12-01/GOALS.md` (HD-0505).
Historical corpus measured 292 files / 30 unique byte configurations; the older
inventory omitted Visualization and Tree. These counts are historical evidence,
not a current catalogue or product acceptance. The coverage utility is a bounded
structural checker, not a semantic reviewer or a runtime decoder.

## P1 — Decompose into purposes with goals

1. Run `purpose_dev.py lookup --tags … --surfaces …` and read the lessons it prints
   **before** writing a single purpose. Quote the relevant ones in §4.
2. Build the tree in §1. For each node:
   - Prefer an existing `purpose://` node from Book 23 or a package as parent or as
     the node itself. New nodes are `purpose://<slug>.<name>` with status `candidate` (never in the ref;
     `Book/haven_purpose_notation_v1.json`) and are named
     by you, never left to a model to invent (`lesson.decomposition-is-classification`).
   - Goal = `outcome` + `successSignals` + `verifier`, in the Book 23 shape. A node
     whose success cannot be observed is not ready; say so instead of padding it.
   - Every leaf gets at least one test in §5 (`command` / `inspection` /
     `measurement` / `artifact`), with *how* and *where the evidence lands*.
3. §2 Boundary: what this is **not**, and every dependency the task needs to be
   working first, each as its own row with a verifier (`lesson.corr-approval-surfaces-timed-out`).
4. §3 Expectation contract — "Det du kommer til å se". One row per deliverable:
   type (image / file / test output / running surface), where, reference. After G2
   this table is the only thing that counts as progress. A document *about* the
   deliverable is never the deliverable (`lesson.plan-instead-of-delivery`).
5. §6 Open questions: at most the ones that change the tree. Ask them with
   AskUserQuestion when Kjetil is present.
6. Present the spec to Kjetil as the spec itself (send the file), not a summary.
   Iterate: each round is a new row in §7 with what changed. Stop when Kjetil says
   G1 is approved; write `- G1: godkjent <date>` in STATUS.md.

No planning, no code, no skeleton edits before G1. If Kjetil asks for the result
directly, do P0–P1 in the same reply, compressed, and still get the G1 word.

### Present the tree visually (Kjetil 2026-09-28)

Show the §1 tree in the **Formålstrær** page (https://claude.ai/artifact/DAXLyDGAwej65jb7fnfVJS), not only as a table. Write it to the page's database as `trees/<id>` with `ArtifactData set`. The format and the sync rules are in `Deliverables/PDD_formaalstre-verktoy_2026-09-28/README.md`, and the parse script in `seed/`. Pull Kjetil's edits back into §1 and §7 before a gate. Changes to Book 23 arrive as `proposals/*`, and only `godkjent` ones are applied.

Pitfall seen 2026-11-30 (PDD formaalsspec-i-workbench): a G1 request said "4 of 128 specs in git" (counted with `git ls-files` on an old local branch; origin/main had 74, in a public repo) and "81 correct trees" (only counted as parsed and not flat). Kjetil approved on those numbers. Count on `git ls-tree -r origin/main`, check repo visibility before calling git private or restricted, and name what a check proved ("gave JSON"), never "correct".

Pitfall seen 2026-11-19: `purpose_dev.py tree <PDD>` without `--stdout` writes `formaalsside/tree.json` into that PDD folder, and the `tree` subcommand exists only on origin/main (the local CellProtocolDocuments checkout may sit on an old branch). To measure other threads' PDDs, run the tool from `git archive origin/main Tools/PurposePackages Book` in scratch, always with `--stdout`.

Pitfall seen 2026-12-11: `purpose_dev.py new` from the local CellProtocolDocuments checkout (old branch) writes the old §1 table (no parentRef/scope columns, `purpose://candidate.<slug>` refs), which main's validator rejects. And `hd.py task new --pdd` reads the PDD from CPD **main** (`HAVEN-Deploy/.cache/cpd-main/<sha>`), so the task cannot be registered until the PDD is merged. Create the PDD in a worktree from `origin/main` with `new <slug> --parent <Book 23 ref> --scope <scope> [--scope-name …]`, open the PR at once, and register the hd task after merge.

Pitfall seen 2026-09-28: when editing a FORMAALSSPEC with Python `str.replace`, a test-id anchor also matches the §1 verifier cell. Row insertions then land in the purpose table. Slice to the section first, for example `s.index('## 5.')`, and replace inside that slice only.

### Measure what the step before yours delivers (HD-0077, 2026-10-04)

Pitfall: a rule for one link was taken for the reach of the chain. The task was to let a
language model phrase more of the Palazzo concierge's answers. The guard was rebuilt so that
53 texts can be published: five for the pizza list, and four for each of twelve dishes after
one of eleven question forms. The lookup that produces the approved answer stood in §2 only
as something the task would not improve. It was not a dependency row with a measurement of
what it returns for those questions. Measured on the running service afterwards, with two
of the eleven forms («Hva er `<navn>`?», «Fortell om `<navn>`.»), the lookup returns the
dish for six of the twelve; four get no answer and two get the pizza list. 29 of the 53
texts are shown to reach a guest. Three of those answers had been measured two days earlier
in the same task and were not used.

- Every step **before** the one you change is a §2 row whose verifier is a measurement on
  the running service, taken before G1: what does it deliver for the inputs the purpose is
  about? If it cannot be measured yet, the row says «ikke målt» and the reach is unknown.
- State the reach of a purpose as a measured number ("six of twelve dishes on the web"),
  not as the size of the rule ("twelve of eighteen dishes").
- Before writing §1, search the task's own evidence folder for earlier measurements of the
  same dependency.

Evidence: `HAVEN-Deploy/_handoff/HD-0077/maal/SPOER-RUNDE2C2-RETTER-20261004.md`,
`HAVEN-Deploy/_handoff/HD-0077/maal/SPOER-PROEVE-20261002.md`,
`HAVEN-Deploy/_handoff/HD-0077/maal/SPOER-PROEVE-2-20261002.md`.

### A limit in today's code is a finding, not a premise (correspondence thread, 2026-10-06)

Pitfall: the purpose was that Kjetil and each of two people write to each other, encrypted and
with attachments. Reading the code showed that in the correspondence cell the owner receives
everything but cannot send an attachment, and that the client has no path for the owner in
production (the client code accepts an owner profile, and the tests use one). The spec laid out
for G1 took that as given. Its first choice said «Da må noen andre enn de to være eier»,
recommended that the server own the cell, and advised against the alternative where the owner is
himself a party with the key his agent uses, for three reasons, two of which were things the code
does not do today. The spec did not say what the alternatives were ranked by. An independent
checker, given the same frame and asked for a simpler fourth way, found none, and wrote that the
recommendation «følger av koden som minste konsistente endring». Kjetil, the same evening: «Jeg
synes du har rotet det til. En chat celle må kunne brukes av eier også. Om det er vanskelig så
er  det feil satt sammen.»

- When today's code rules out the plain reading of the purpose (here: that the owner can use his
  own cell, which he said in so many words afterwards), write that in §0 as a finding about the
  code, and make «change the code so that it can» the first alternative. An alternative that
  builds around the limit says that this is what it does, and what it costs.
- Say what the alternatives are ranked by. «Least change to the code» is a ranking he has to ask
  for. A reason against an alternative that reads «the code cannot do this today» is a work
  package.
- Give the checker his words from §0, not your summary of them. The brief said «to agenter (hans
  egen og en samarbeidspartners)»; his words named two people. Ask it where the text goes from
  «the code is like this» to «so the model must be like this», and whether that step is put to
  him as a choice.
- Before designing around a gap, look for a cell that already does the thing. He pointed to the
  chat cell: everyone who wants messages subscribes to Flow, and `get state` gives the history.
  The spec did not mention it.

Evidence: `Deliverables/PDD_kryptert-korrespondanse-med-vedlegg-ut_2026-10-06/panel/iterasjon-2/FORMAALSSPEC.md`
(§6, choice 1), `panel/FABEL-G1-RUNDE-2-MODELL.md` and `STATUS.md` in the same task folder.

### «Few steps» is counted for every party, from the images (correspondence thread, 2026-10-07)

Kjetil, 2026-10-06: «Og det er altfor mye manuelle operasjoner.» The G1 page drafted the day
after counted three handgrips for the recipient (install one package, give the agent one link,
send a code) and said «én gang per person» for the owner; the specification behind it said «ett
trykk». The image for that step showed two Touch ID prompts per person (make the link, approve)
and a code to compare, and the page listed the approval before the sending of the package and
the link. The check before G1 found both.

- Count the handgrips for each party the purpose names, the owner first, per person and per
  round (first time, renewal). Take the count from the images or the skeleton, not from the
  prose.
- Write them in the order they happen.
- A step that exists because of a proposal of yours (here: a six-digit code) is marked as a
  proposal, with the count with and without it.
- Make the count a row in §3 with a test: a recording on a clean machine where the handgrips are
  counted.

Evidence: `Deliverables/PDD_kryptert-korrespondanse-med-vedlegg-ut_2026-10-06/panel/KONTROLL-G1-ITERASJON-3.md`
(points 1 and 4).

## P1-GUI — The image gate (mandatory for any visual surface)

If any surface is `gui skeleton porthole binding web`, or any deliverable in §3 is
something Kjetil will look at:

- Produce a **rendered image per surface and per important state** (empty, filled,
  error). Order of preference: (1) Porthole runtime preview of the actual
  CellConfiguration/skeleton JSON, screenshot saved to `images/` and the JSON to
  `skeleton/`; (1b) **the web renderer alone, without a server** — export
  `Public/js/skeleton-runtime.js`, `Public/css/porthole-webo.css` and
  `Public/js/haven-localization.js` from CellScaffold `origin/main` (md5 in
  `images/README.md`), render the candidate skeleton JSON with sample data in
  Playwright/Chromium (template: `Deliverables/PDD_lister-celle-og-komponent_2026-10-02/images/render.js`;
  runs in the Cowork VM, no Swift needed), and record the `onAction` payloads of every
  button, field and drag in the same run — those are the shapes the cell must accept.
  On the Mac (Claude Code, verified 2026-11-18): the CellScaffold checkout under the HAVEN
  root is on an old branch, so export the three files with
  `git -C CellScaffold show origin/main:Public/js/skeleton-runtime.js > <scratch>/skeleton-runtime.js`
  (same for the other two), and run the script with `WEB_SRC=<scratch>` and
  `NODE_PATH=Binding/Implementation/ChatContactRepair-20261111/node_modules` (playwright 1.55.1;
  its Chromium launched on 2026-11-18; on 2026-11-24 the cache held only `chromium_headless_shell-1255` and launch failed, so use `chromium.launch({channel: 'chrome'})` with the installed Google Chrome; never run `playwright install`). A copy of the template that reads `../skeleton/` and records
  per-tab actions is `Deliverables/PDD_onskeliste-celle_2026-11-18/images/render.js`. A `Tabs`
  element shows the panel named by the state at `activeTabStateKeypath`, so one image per tab
  needs one state file per tab;
  (2) HTML mockup or design canvas at the same size, with an explicit
  list in §3 of what today's skeleton format cannot render (see
  `cellconfiguration-skeleton-authoring` for the limits — never imply a capability
  the renderer lacks).
- Render the app width with the app's capabilities (`touch`, or `pointer/hover/keyboard`),
  not the web's (`drag`): a `layoutVariants` element that hides on `drag` otherwise shows
  the web variant in the "app" image (PDD_lister, app images had to become `-v2`).
- Close the loop after implementation: a test that the Swift factory's skeleton is
  canonically byte-identical to the fixture the images were rendered from
  (`ListsConfigurationTests.testFactoryProducesTheApprovedSkeletonByteForByte`), and at P5
  a render from the cell's *real* state with a pixel diff against the reference
  (`lesson.render-candidate-skeleton-with-the-web-renderer-before-g1-gui`; PDD_lister: 0 px).
- Seen 2026-11-19 with the web renderer alone (CellScaffold `0d6d9942`): a list row whose data has a key
  `label` replaces the text of every `Button` in that row (name the field `cellLabel` or similar); a `TextField`
  or `TextArea` with `maxWidthInfinity` stays narrow inside an `HStack` (put it on its own line, button below);
  and a composer that must disappear when there is no recipient is a one-row `List` the cell can empty.
  Look at every image before sending; the render report said 0 errors for all three. Generator and render
  script that loop a manifest of states and click every button: `Deliverables/PDD_sosiale-celler-pilot_2026-11-19/images/`.
- Render in the design the surface's owner already has, before the first image is sent. Kjetil, 2026-11-19, on
  Palazzo images rendered in HAVEN's dark default: «det må være i designet palazzo allerede har». For Palazzo: style
  guide in `PalazzoComunaleScaffold/docs/PalazzoComunale_STYLEGUIDE_4 Folder/`, write-up in
  `PalazzoComunaleScaffold/docs/Design_Tema_Palazzo_2026-09-02.md`, live theme CellScaffold
  `Public/css/themes/Palazzo Communale Concierge.css` (scoped to `#porthole-skeleton-root`, so the harness root needs
  that id; its grid and `nth-of-type` rules fit only the concierge skeleton). Search `Public/css/themes/` and the
  scaffold's `docs/` for a theme or style guide as part of P0.
- Palazzo's guest page `/visitt` is **not** drawn by `skeleton-runtime.js` but by PalazzoScaffold's own
  `Public/js/palazzo-visitt.js` (verified 2026-12-14, PZ `7ddebdb`). Render G1-GUI images for it with that file, the
  three Palazzo CSS files and `Public/visitt/index.html` exported from PZ `origin/main`, and Playwright `page.route`
  answering `/visitt/flate` with `{generation, configuration: {name, skeleton}, state}` and recording `/visitt/handling`
  posts. That renderer draws every `Text` as a plain paragraph (ignores `fontStyle`/`fontWeight`), cannot draw links
  (only the hard-coded taxi URL), labels every text-field submit «Oppdater utkast», and needs `actionID` on buttons;
  it does support per-row `rowSkeletons`. Generator and render script: `Deliverables/PDD_palazzo-tilpasset-fordypning_2026-12-14/images/kilde/`.
- Workbench surfaces (Developer Workbench, HAVEN Workbench, Work Item Tracker) with the web renderer alone
  (verified 2026-12-14, CellScaffold `a09c8e24`): load `Public/css/developer-workbench.css` after
  `porthole-webo.css`, and give the harness root `id="porthole-skeleton-root"` with `data-workbench-theme="light"`
  (or `dark`); the theme is scoped to that id. Style roles that exist only on a feature branch (the `job-agent-*`
  rows lived only on `claude/jobbkort-20261202`) mean the CSS must be exported from that branch, and
  `images/README.md` must say the image shows the surface *after* that branch lands. Screenshot the root element,
  not the full page, or an empty state gets a white band below. In candidate JSON a `List`'s
  `flowElementSkeleton` is a wrapped element (`{"VStack": {...}}`), not a bare body; the renderer rejects the bare
  form. A section that must vanish when empty goes inside a one-row `List` the cell can empty. Generator, render
  script and behaviour probe: `Deliverables/PDD_daglig-omstart-traadtilstand_2026-12-14/images/`.
- A textual UX description does not count (`lesson.text-ux-is-not-design`).
- Kjetil approves the *image*. The approved image becomes the acceptance reference
  for `test.gui.parity` at P5. Deviations found later are listed in ACCEPT.md and
  each is either fixed or approved by Kjetil with a reason.
- Write `- G1-GUI: godkjent <date>` only after that.
- A PNG delivered from a Cowork cloud session has so far had another md5 than the rendered
  file, and the same picture (four files measured 2026-10-07, and the earlier cases in the line
  referred to here): a `caBX` chunk is added on the way; which step adds it is not measured (see
  «Checksums do not tell…» under P3–P4). Compare the `IDAT` data or the pixels, and take the md5
  of an approved image from the delivered file.

### A sketch rendered from the live page carries the page's own labels (HD-0077, 2026-10-07)

When the reference image is rendered from the page's own HTML, CSS and script with canned answers,
everything the page already draws comes along. On Palazzo the badge «høy sikkerhet» sat above every
offer of a dish, where it can be read as "the dish is safe", and nobody had mentioned it. Before an
image is shown:

- Read the whole frame against the rules of the task, not only the parts the sketch adds.
- List in `images/README.md` everything the sketch takes away (a hidden warning, hidden sources). A
  crop that hides the allergen line shows an answer the guest will never get.
- When something visible is Kjetil's choice, render the alternative next to the proposal in an extra
  image, and put the question in the README with what each answer leads to.
- Let the text checker see what the frame ends with (the visible badge, warnings shown or hidden),
  carry the reference strings itself, and be tried with changes that must turn it red
  (`Deliverables/PDD_palazzo-concierge-formaalsmatch_2026-10-05/images/kilde/proev_sjekken.py`).

### Web pages: capture the section, not the sticky header (2026-10-22)

For a hand-written website (for example `CellProtocolDocuments/Website`), a Playwright
*element* screenshot at a narrow viewport (390 px) scrolls the section into view and the
sticky header and the focused skip link get painted over its top. In the first G1-GUI
round for the digipomps.org subtitle the new heading was hidden behind the menu, in both
the before and the after image. Take a full-page screenshot clipped to the element's box
in page coordinates instead (`getBoundingClientRect()` + `scrollX/scrollY`, then
`page.screenshot({fullPage: true, clip})`), blur the active element first, and look at the
image before sending it. Say in `images/README.md` which method each image used.
Evidence: `Deliverables/PDD_undertekst-infosider_2026-10-22/images/README.md`.

## P2 — Plan from the leaves

Kjetil reads PLAN.md as "what does it mean and what do I do" (2026-09-13). Start it with a
table **«Dette skal du gjøre»** (when / what / why, Kjetil's rows only), and add a lanes
graph: one lane per actor (Kjetil, Losen in the cloud, the queue on the Mac, documents),
one box per work package along time, arrows for order — template
`Deliverables/PDD_lister-celle-og-komponent_2026-10-02/images/plan-v1.html` → PNG with
Playwright. Kjetil 2026-10-08: this lane view belongs in the developer workbench too
("mest nyttig når det er flere som skaper sammen").

PLAN.md: one work package per leaf purpose, in dependency order, each with
`purposeRef`, executor, the derived test(s) it must turn green, and the artifacts
it produces for §3. Add the package artifacts (`contract/`, `dataflow.md`,
`handoff/README.md`) the attached packages require. Work that goes to Codex or the
terminal follows `pkg.std.codex-handoff`: idempotent script, dry-run default, no
comment after a command, no git through the mount.

### Before the first new cell or type: look for a parallel one in other PDDs (chat-grunnmur, 2026-12-03)

Two PDDs built their own `ConversationCell` a week apart (chat-grunnmur on CP
`pdd/chat-grunnmur`, sosiale-celler-pilot on CP faefd11, both unlanded), and a draft
PR touched the same store. It was found only at a status report, and Kjetil had to
choose which one counts. Before P3 adds a cell, store or route: `grep` the type name
across `CellProtocolDocuments/Deliverables/*/STATUS.md` and `TESTRESULT.md`, list
`_worktrees/` and open PRs on the files you will change. Name any overlap in PLAN.md
and ask Kjetil which is canonical before building, not after.

### Stop rules when Kjetil says "auto" (his reading, 2026-10-05)

A plan that runs on "auto" names when the thread stops and waits for Kjetil. In HD-0077
three such rules were read more loosely than he meant. Asked afterwards which of them
should be read more strictly, he chose all three:

- **«A6: også egne tester».** "An existing test" is any committed test, also one the thread
  wrote earlier the same day. Changing it is a question to Kjetil first.
- **«A11: stopp ved kode 000».** A red check stops the run also when the cause is a call
  that never arrived. The check is not run again without his word.
- **«A12: enhver claim».** Any claim on the host stops a deploy, not only a claim on the
  same service or container.

He decided this for HD-0077. Take it as the default reading elsewhere, and ask before
assuming a looser one. Write a stop rule so that it cannot be read two ways: say what counts
("any committed test", "any claim on the host") and what the thread does then ("stop and
tell Kjetil"), never "try again".

**A brake works only if it is in place before the checkpoint.** On 2026-10-06 a commit showed
172 changed lines in a file where about 50 were expected. The brake file was written 13
seconds after the chain had passed its brake check in front of the push, so the commit was
pushed. Let the chain itself assert the size it expects (lines in, lines out, the list of
files) and stop when it differs, and run commit and push as two queue jobs whenever a number
a person must read sits between them.

Source: `Deliverables/PDD_palazzo-dekningsvakt-runde2_2026-10-02/STATUS.md` (his answers,
verbatim) and `Deliverables/PDD_palazzo-dekningsvakt-runde2_2026-10-02/ACCEPT.md` §3, rows
A6, A11 and A12.

### Promise the rule, not the category (HD-0077, 2026-10-07)

"A sentence with a phone number is never sent to the model" is a promise about a category, and no
list of patterns keeps it: three check rounds each found a way of writing a number or an address
that slipped through. In a plan, a contract and a test name, state the rule that will be built, and
what gets through it. For anything that leaves the house, prefer a list of what is let through
(letters, spaces, plain punctuation) to a list of what is stopped: what passes is then known by
construction. Compute the examples with a script kept next to the contract
(`Deliverables/PDD_palazzo-concierge-formaalsmatch_2026-10-05/contract/forhaandssjekk_regnet.py`),
including the sentences that still pass, and name the deviation when an approved test promised the
category.

## P3–P4 — Implement and test what the purposes say

Implement per work package. Then run **every** row of §5 and paste real output into
TESTRESULT.md under the anchors the tests name (`#build`, `#regression`,
`#load-time`, `#auth`, …). A test that could not be run is `blocked` with the
reason — never silently dropped. `pkg.std.everything-works` is always attached:
build, full regression, docs in the same change, STATUS.md current.

When the change alters a rule Kjetil decided (a limit, an admission rule, how a
service is started or switched), `purpose://quality.tests-guard-current-rules`
applies: find the tests that assert the old rule and change them in the same
change, and do not add tests that wait on time, skip on a wrong answer, use the
access bypass, or depend on a production default. Details and examples:
`cellprotocol-contract-testing`, «Tests must follow the rules that apply now»
(testrevisjon 2026-11-16).

### Choose the route that needs no build first (Kjetil 2026-12-14)

Kjetil, 14.12.2026: «Dette er en endring som kan testes uten å rekompilere - dette
burde bare være en skeleton endring.» and «At man ikke trenger å rekompilere ved rene
skeleton endringer har jeg bedt om å få inn i skill eller instruksjoner før.»

Before any work package or fix says «build», «rebuild» or «queue a Mac job», write one
line per change: *skeleton/configuration only* or *needs Swift, because …*. For every
«skeleton/configuration only» line, try and test it in the running surface without a
build (Porthole preview on web; Edit mode and the stored start configuration in
Binding/HAVEN.app) and paste the result into TESTRESULT.md. A build is a valid route
only for what that test could not reach: a keypath the cell does not answer, an element
the renderer lacks, cell code that hides the element, or the native shell. The decision
list and the concrete routes are in skill `cellconfiguration-skeleton-authoring`,
section «Read first». Proposing a rebuild for a skeleton-only change is a process
fault; it costs Kjetil a queue window and a wait he asked not to have.

### Observable goals on GUI elements (PDD formaal-som-gui-test, 2026-11-17)

A leaf purpose that an interactive element serves names its goal in machine-readable
form: `SkeletonModifiers.purposeRef` on the element (CellProtocol #83) and a manifest
`haven.skeleton-purpose-manifest.v0` per surface listing, per element purpose, the
elements and an `observable` list from the closed vocabulary in Book 35 §2.2a
(`opensTab`, `dispatches`, `showsState`, `insertsWidget`, `navigatesTo`,
`changesState`; validated by `Tools/PurposePackages/purpose_observable.py`, enforced by
`purpose_dev.py validate`). The tests then follow from the goals instead of being
invented: a generic Playwright driver (`playwright/purpose-driver.spec.js`) performs the
web goals, a Swift test performs `changesState` against the cells, and both write a
`haven.purpose-coverage-report.v0` that `review.importCoverage` on `cell:///PurposeReview`
turns into coverage per purpose in the Formålstre tab. Pilot: Spillverksted
(`spillverksted.purposes.v1.json`, CellScaffold #434, #455). Rules decided by Kjetil
2026-11-08: the vocabulary grows only through the lessons register; a red test for an
element without a purpose applies to the pilot surface first; coverage grants no right.
When a PDD adds a surface, write its manifest in §1b and let the §5 tests be the driver,
the cell test and the coverage view, not a hand-written list.

### Verification and landing tools (queue-run on the Mac)

- `HAVEN-Deploy/_handoff/LANDING/land-cellprotocol.sh <spec>` runs the full `swift test` on a clean export of `origin/main` against the worktree, checks that every bundle completes, and blocks on any new failure. The test-count difference must equal the number of new test methods. It then commits and pushes to main.
  - With `PORTS_ONLY=1` it runs every gate but does not land. Use this when Kjetil must see the result first. His rule is that a new capability is tested against function and purpose before it reaches main.
  - With `ARTIFACT_TEST`/`ARTIFACT_ENV` it runs a gated test that must write files, for example screenshots.
- `HAVEN-Deploy/_handoff/LANDING/verify-palazzo.sh <spec>` does the same for a PalazzoScaffold branch. Both runs build against a clean export of a named CellProtocol revision (`CP_REV`), never the shared `../CellProtocol`. It pushes the branch with `PUSH=1` and never merges.
- `HAVEN-Deploy/_handoff/LANDING/ci-status.sh <owner/repo>@<sha>` reports CI for a landed commit. `/usr/local/bin/gh` on Kjetil's Mac is an Intel binary and fails with «Bad CPU type»; the script picks a working `gh`.
- Keys and gates are documented in `HAVEN-Deploy/_handoff/LANDING/README.md`. For screenshots of a native SwiftUI `List`, use `NSHostingView` in an off-screen window with `cacheDisplay`. It was verified 2026-09-28 with `HAVEN-Deploy/_handoff/PALAZZO-VEKT/bildevei-probe.sh`, which also runs on Macs in dark mode. `ImageRenderer` draws a yellow "not supported" placeholder in place of the `List`. A pixel-variety check does not catch that, so look at the image or assert on content.
- **Anyone who writes a test on cell data** (you, Codex, a subagent) compares `ValueType` `.object`/`.list` as sorted-key JSON, never with `XCTAssertEqual` on the values. Equal content compares unequal (lesson.valuetype-equality-false-for-objects). Say it in every prompt that asks for such tests, and check your own tests for it before the first run. It recurred 2026-09-29 in the Palazzo bench self-test (6 false failures) and 2026-10-06 in a test Losen wrote himself: two identical response envelopes compared unequal, so the test was red against correct code. The green run caught it. A helper that works: parse both response bodies with `JSONSerialization` and compare the `.sortedKeys` output (`kanonisk` in `HAVEN-Deploy/_handoff/HD-0077/strakstiltak-20261006/steg5/Tests/AppTests/PalazzoAllergiHenvisningUtenOppslagTests.swift`).
- XCTest did not record every failure message from a loop with many failing assertions: in three runs it kept 30, 28 and 30 of 125 (2026-10-06; cause unknown). Collect the deviations in the loop and throw one error at the end with the count and the rows, and count from that error, not from the messages. Example: `Avvik` in `PalazzoScaffold/Tests/AppTests/PalazzoAllergiHenvisningTests.swift`.
- Before judging images from a gate run, check that they come from that run: compare md5 with the previous run, and read which port stopped. On 2026-09-29 a copy step picked the newest artefact folder that existed, from an earlier run, and the stale images looked new (new mtime). Copy only from the run's own evidence folder.
- Checksums do not tell whether a PNG is the same picture once it has left a Cowork cloud session. The session's outputs folder (the one `SendUserFile` delivers from) adds a `caBX` chunk of about 5.8 kB to PNG files, so the delivered copy has another md5 than the copy in scratch, with the same pixels. To decide whether an approved image has changed, compare pixels (PIL: `a.size == b.size and ImageChops.difference(a.convert("RGB"), b.convert("RGB")).getbbox() is None` — convert to **RGB**: on an RGBA difference Pillow 11 `getbbox()` looks at the alpha channel only and returned `None` for two renders with different text, measured 2026-11-18 in `Deliverables/PDD_onskeliste-celle_2026-11-18/images/`, where it deleted three changed images as "unchanged"), and when a package is rebuilt, take the image bytes from what was delivered, so what Kjetil has seen stays byte for byte the same. Seen 2026-10-03 with the three G1-GUI images in `Deliverables/PDD_agent-planlagte-jobber_2026-10-02/images/` (`L-2026-10-03-en-png-som-har-gatt-gjennom-utdatamappen-i-en`).
  - Measured again 2026-10-07 on four PNGs in `Deliverables/PDD_kryptert-korrespondanse-med-vedlegg-ut_2026-10-06/` (`figur/` and `images/`): each file on the Mac had one `caBX` chunk of 5758 bytes right after `IHDR` and was 5770 bytes larger than the rendered file, and the `IDAT` chunks put together had the same md5 in both. The readable labels in the chunk are those of a C2PA manifest (`c2pa.claim.v2`, claim generator «Anthropic Files», action `com.anthropic.claude.provided`). For one of the four, the copy in the outputs folder (file time 15:31:57Z) had no chunk at 15:40Z, while the file on the Mac, written 15:32Z, had one. Which step adds the chunk, and when, was not measured: three of the four copies in the outputs folder had it and one did not, so that the outputs folder adds it, as the line above says, is not shown for every file. For that file the copy in the outputs folder did not tell what was delivered: take the md5 of a delivered image from the delivered file. Nine text files written to the same folder that day had the same md5 on both sides. `panel/png_blokker.py` in that folder (standard library only) prints the chunks and the md5 of the `IDAT` data for each file it is given. The thread that measured this had `lesson.md5-differs-for-images-written-from-the-cloud` listed in §4 of its own spec (printed there by `lookup`) and, by its own account, still took the mismatch for something new: when the md5 of a delivered file differs, search this skill and the lessons register for the file type before measuring. Evidence: `Deliverables/PDD_kryptert-korrespondanse-med-vedlegg-ut_2026-10-06/panel/MAALT-PNG-CABX-20261007.md`.
- When Kjetil must choose or tune values, give him a page he can operate: presets as buttons, the values as controls, the effect on the purposes shown live, and a button that saves the choice where Losen can read it (artifact `db`). Options named only in chat text, and a test that writes a report, are not something he can use. Verify the page's formula against the real test output before publishing. Seen 2026-09-29 with the Palazzo weight bench.
- Binding pins CellProtocol in two places: the `XCRemoteSwiftPackageReference` requirement in `Binding.xcodeproj/project.pbxproj` (`kind = revision`) and `Package.resolved` in the project workspace. A pin lift must change both, and they may disagree beforehand. On 2026-09-30 main had 79497e8 in the pbxproj and b5b7282 in Package.resolved. `HAVEN-Deploy/_handoff/PALAZZO-VEKT/wp7-binding-pin.sh` does the lift with BindingTests before and after.
- In xcodebuild logs, read the test total from the line after `Test Suite 'All tests' passed|failed`. The last `Executed N tests` line belongs to the last sub-suite. Keep «no new failures» and «green» as separate verdicts, and report which one it is. On 2026-09-30 a WP7 run reported 9 tests and GREEN, while the suite had 162 tests and was red both before and after.
- Do not conclude that something «does not exist» or «does not work» from status documents. «Not verified», «not approved» and «open findings» mean nobody has shown it, not that it fails. Check the code and try the real path first, and say which of the two you did. On 2026-10-03 Losen told Kjetil the bridge chain did not exist after reading three status files; CellBridge is in CellProtocol main, Palazzo registers a bridgehead with passing bridge tests, and Binding already opens a Palazzo surface over `wss://…/bridgehead/…`. For parity without a live connection, Binding's `SkeletonSnapshotRenderXCTest` (`BINDING_SNAPSHOT_CORPUS_DIR`) renders a frozen corpus (`<name>/skeleton.json`, `state.json`, `surface.json`); that is a supplement, not a replacement for the running app.

### Prove the layer below before fixing the layer above (Kjetil 2026-10-07)

Kjetil: «Du må være sikker på at CellProtocol er fikset før du prøver å fikse på kode som bruker den.» and «DU må verifisere at ting virker.»

- **A green test suite is not proof of the path a consumer needs.** On 2026-10-07 CellProtocol had 1297 green tests on the pinned revision, and every bridge test used the owner. The path the admin surfaces needed (a non-owner reads across the bridge with an owner-issued credential and proof of its own key) had no test. Write one test for exactly that path, in the lower layer, run it on the pinned revision and on `main`, and only then touch the consumer.
- **Read the test file yourself.** Check that it uses separate vaults, a requester who is not the owner, and no bypass. A table that says «green» is a receipt, not a verification.
- **When a surface does not open, read the server's own error lines before reading code.** A source-only diagnosis of 33 failing surfaces ended, honestly, with 33 of 33 «unknown». The log gave the answer in two minutes. Tool and pitfalls: `HAVEN-Deploy/_handoff/RELEASE/LES_MEG.md`, section «Serverens feilspor når en flate ikke åpner».
- **Never call a failure «only an approval the user must give» until you have tried the approval.** The «Approve now» banner could not grant anything; the action answered HTTP 200 `ok: true` and changed nothing.
- **A measurement job and a fix job are different orders.** A queue job that says «follow this skill» and asks for a fix stops at G1, correctly, when no approved FORMAALSSPEC exists. Order the reproduction (one test, no change in `Sources/`, no push) as a measurement, and bring the fix to Kjetil as G1 with the measurement in hand.

## P5 — Accept against the expectation contract

ACCEPT.md mirrors §3 row by row: expected → actual, with the evidence link. For
GUI: reference image and actual screenshot side by side, same viewport, plus the
behaviour checks (buttons hit real keypaths, fields take input —
`lesson.parity-was-correctness-not-decoration`). Send Kjetil the artifacts, not a
description of them. G3 is his word.

### After G3: a leftover gets an owner, not a waiting line (PDD_lister, 2026-11-19)

G3 can arrive weeks after ACCEPT. Before writing the gate as approved: read the state again
(is the PR merged on `origin/main`? which pins contain it? what did neighbours change?) and run
`python3 Tools/PurposePackages/purpose_dev.py validate <folder>` first — the package rules move
while a package waits (PDD_lister: a new G3 artefact `BUTLER_ACCESS.md` from Kjetil's 2026-11-06
requirement did not exist at G1/G2). Write a new required artefact honestly, as an open deviation
with an owner, never as fulfilled (`lesson.gate-rules-move-while-a-package-waits`).

Every deviation Kjetil accepts with «sørg for at noen tar tak i det» becomes an HD task, from the
HAVEN root:

```
python3 HAVEN-Deploy/tools/hd.py task new --origin kjetil --owner <claude|codex|kjetil> \
  --title "…" --purpose "Formålet er … Måles ved: (1) … (2) …" --need "approval:…" --need "file:…" \
  [--executor codex --job-prompt HAVEN-Deploy/prompts/<job>.md --cwd . --sandbox workspace-write --accept "contains:<marker>"]
python3 HAVEN-Deploy/tools/hd.py status --write     # regenerates _handoff/KO-REGISTER.md
```

Quote his words in the purpose, state what others already did (read, with revision) and what is
open, and give STATUS.md an «Oppfølging» section with the HD ids; delete the «Venter på Kjetil»
list when nothing waits for him. A `Venter på`-line is not an owner. For a Codex executor, queue
the job in `_losen-queue/<lane>/` yourself (prompt file first, then `.job` via tmp+mv; mode
`workspace-write-net` when it must fetch/push/`gh pr create`; cwd `.` so the worktree under
`_worktrees/` is writable). If the runner logs «KVOTE TOM (try again at …)» it parks the job as
`<id>.job.hold`: schedule the release (a scheduled task or `send_later` into your session at the
quoted time + 20 min) and note it on the HD task — do not hand Kjetil the rename. The HD
dispatcher (`tools/dispatch.py`) has not run since 2026-09-21; `READY` alone executes nothing.

### Build ACCEPT.md from the evidence, and have it checked (HD-0077, 2026-10-04)

Kjetil reads ACCEPT.md and TESTRESULT.md as fact. In HD-0077 round 2 a first draft, written
from the session's memory while the evidence lay on a machine out of reach, had 27 errors
when an independent thread held it against the evidence files. What worked after that:

- **Numbers, times, commits and quotes are filled in by code.** The documents are templates
  with placeholders. A values module reads each evidence file and asserts the counts it
  expects, and the build refuses to write a document while a value is missing. What exists
  only in the session, with no evidence file, is named as such at the top of the document.
- **An independent thread checks the built documents before Kjetil gets them.** It gets the
  documents and read-only copies of the evidence, and a bounded brief: which sections, what
  to compare, what not to judge (language, whether the rules are good), one verdict per
  statement (`stemmer`, `FEIL`, `upresis`, `uten bevis`, `uten bevis (oppgitt)`,
  `kan ikke kontrolleres her`), a time limit, and a list of what it did not reach. The
  second check held 160 statements
  against the evidence: 132 matched, 1 was wrong, 5 were imprecise, 9 had no evidence file
  and 13 could not be checked from the package.
- **Corrections made after the check are unchecked.** Say so in the document.
- **The same holds for a status message, and for the README beside a script.** On 2026-10-06
  a message went to Kjetil a quarter of an hour before the documents it pointed to were
  checked. The check found eleven places: an inference written as a measurement («the tool
  would have run with umask 077», which follows from sudo's documented default and was not
  measured on the host), the reviewers' remarks rendered as «a fault» and «all corrected»,
  an answer left out where a safeguard was described, and a time for when a run would be
  done, with no basis given. Write at each statement whether it is measured, read or
  inferred, give an estimate as a span with what it rests on, and let the check come before
  the message. Report: `Deliverables/PDD_korrespondanse-fornyelse_2026-09-30/panel/FABEL_DOK_RUNDE4.md`.
- **Every question Kjetil is asked to try has been asked of the running service first.** A
  draft used «Hva er Arancini?» as its example. The service does not answer that question.
- **A statement about all tests is a statement about each of them.** The one error the check
  found was «røde først» claimed for every new or changed test. Twelve changes to existing
  tests had come in with the code and were never run red.
- **The check comes after the last number, and it reads the message too.** On 2026-10-06 a
  check read ACCEPT.md while 27 of 174 measured calls were still to be run again; the final
  numbers went in afterwards, unchecked. A second check right before sending, with the brief
  «recompute the numbers from the raw files, and hold the message to Kjetil against them»,
  found no wrong number and eight other things: the message put a weakness on a test run
  made before the commit, though the raw answers from the live site showed the same; it was
  milder than the document in four places; and one explanation in the document did not add
  up. The message is a document like the others.
- **Give the checker the commit, not your copy.** The same day a README went into a commit
  built on a stale copy from earlier in the session, and 104 lines from three commits fell
  out. The check before the commit did not find it: it was pointed at the same copy. Build
  every changed file on the git object of the parent commit (from a Cowork VM, where git
  must not be run against the mount: `haven-git-workflow`, «Reading a commit from the Cowork
  VM without running git»), and tell the checker to find the base itself.
- **Set a hard time limit, and make the checker watch the clock.** «Aim for about 15
  minutes» ran to 28–45 minutes three times. «TIDEN ER HARD: 12 minutter. Kjør `date -u` når
  du starter og underveis. Når tiden er gått, leverer du det du har, med resten under ‘Ikke
  kontrollert’» held four times out of four (9–13 minutes). Order the brief by importance,
  so what is cut is what matters least.
  On 2026-10-07 a brief with a soft limit («Svar på under ti minutter») and five questions in no
  order took 17 minutes for a short status message. Two briefs the same day that gave the limit
  and the questions to take first took 9 and 8 minutes; one of them also said what the check was
  not («Dette er en kontroll av én side, ikke en gjennomgang av spesifikasjonen. Prioriter
  spørsmål 1, 2 og 4.»). The times are read from the file times of brief and report. They were
  three different tasks, so this is weak evidence.
- **The checker is a model with a quota: have a second one ready, and name the model.** By the
  thread's own log and notes, a document check on 2026-10-06 at about 21:30Z was broken off: the
  subagent on model `fable` («Fabel») answered HTTP 429, weekly limit, until 2026-10-08 10:00Z.
  By the same notes, the updated documents were not written to the task folder until the check
  had run, the next day, with `model: "opus"` on the Agent call. Write in the report, in
  `STATUS.md` and in the message to Kjetil which model read the text, and that it was not the
  usual one.
- **A check holds up the thread that ordered it.** Tool calls in one block run one after
  another, and a call to a subagent holds everything behind it until it returns. Put the
  long queue job in first, then start the check, and say in the brief what that job changes
  in the working tree while the checker reads (on 2026-10-06 a red-run step set one line
  into a source file for two minutes; the brief said so and pointed to the commit).
- **Evidence names what it proves.** A chain step that requires «red first, then green»
  before a commit must require it for the exact files it commits: put the md5 of each file
  in the marker line and match on it. Otherwise a file corrected after the check is
  committed on the old evidence. Example:
  `HAVEN-Deploy/_handoff/HD-0077/mac/strakstiltak-avvik4-20261006.sh`.

The briefs, the build scripts and the templates as they were run:
`HAVEN-Deploy/_handoff/HD-0077/maal/DOKUMENTBYGG-20261004.tar.gz`. The reports:
`HAVEN-Deploy/_handoff/HD-0077/maal/uavhengige/KONTROLL-AKSEPTUTKAST-RAPPORT.md` and
`HAVEN-Deploy/_handoff/HD-0077/maal/uavhengige/KONTROLL-AKSEPT-2-RAPPORT.md`. From
2026-10-06: `HAVEN-Deploy/_handoff/HD-0077/maal/grunnlag-20261006/kontroll/` has the fixed
rules for a read-only checker (`REGLER-K1.md`), two short briefs with a hard limit
(`OPPGAVE-K9.md`, `OPPGAVE-K10.md`) and their reports (`K9-FERDIG.md`, `K10-AVVIK4.md`).

### A correction is new text: have it checked, and say which round nobody read (HD-0077, 2026-10-07)

Every check of a correction found errors in the correction: three rounds on one plan (two serious
findings, two serious, then none and three errors), and the same in code, where a fix let a
wait-listed guest take a table after the time had started. So:

- Plan the check of the corrections when the first check is planned, with the before and after
  folders and the diff ready for the checker.
- Stop when the remaining findings are small, and write in the document and in the message to Kjetil
  that the last round has not been read by an independent thread.
- A correction must not point to a file before the file is there. Let the script that writes the
  text require that the report or copy it refers to exists at that path
  (`HAVEN-Deploy/_handoff/HD-0077/maal/grunnlag-20261007/kontroll/k3/rett_pdd4_2.py` does).

## P6 — Learn, so it is not repeated

For every deviation, bug, misunderstanding, or blocked test: add a lesson
(`purpose_dev.py lesson add <folder>` or edit the JSON) with symptom, documented
cause (write `ukjent` rather than guess), a prevention phrased so it can become a
`derivedTest`, the purposeRefs and tags that should surface it next time, and the
source path. Then:

- Promote `candidate` purposes that proved durable into a package or into Book 23
  via the capture process (Book 23 §8) — never mutate Book 23 canonically without
  Kjetil.
- If a lesson repeats a pattern, add the prevention as a `derivedTest` on the
  relevant package purpose so it is enforced, not just remembered.
- If the lesson changes how a *thread* should work (a tool, a route, a pitfall in
  a skill or prompt), also route it there: from the HAVEN root
  `python3 CellScaffold/scripts/haven_learn.py capture --what … --kind pitfall --target skill:<name>`,
  edit the target, `applied <id>`, `sync --id <id>` (skill `haven-learning-capture`).
  The lessons register says what went wrong; the learning ledger says which skill
  changed because of it, and whether that change reached every client.
- Run `purpose_dev.py validate` and fix what it reports.

## Boundaries

- Purposes never grant rights; a match is not an authorization (Purpose-Bound
  External Action Contract). `purpose://prompt.unknown` fails closed.
- Do not document planned behaviour as implemented. Do not mark a gate approved on
  Kjetil's behalf. Do not replace an image with a description.
- The method is meant to become cells in HAVEN; this skill and the JSON files are
  the seed and the reference implementation, not the product.

## Asking for a gate

A gate request is a message Kjetil must be able to act on without searching. It carries, every time:

1. The **absolute path** of the document — `/Users/<user>/Build/Digipomps/HAVEN/CellProtocolDocuments/Deliverables/<folder>/<file>.md`, not a bare filename.
2. What he is deciding, in one or two sentences.
3. What is deliberately not done, named.

He stated the path rule 2026-09-09 and had to repeat it 2026-10-01 after a G2 request that named
only `PLAN-E8.md`. Repeating a rule costs him more than the rule saves.

He had to say it a third time on 2026-10-05: «Du må legge med hele banen til filer som
dette: ACCEPT.md». A hand-over message, the questions put to him with AskUserQuestion, and a
reference like «ACCEPT.md §8» had only the file name. The rule holds for **every mention in
every message**, not for the first. Check it mechanically before a message is sent:
`HAVEN-Deploy/_handoff/HD-0077/mac/sjekk-melding-20261005.py <file with the message text>`
flags every word that ends in a file extension and does not start at a root.

The checker sees file extensions only. Two kinds of mention pass it and still break the
rule: a file named by a description («akseptdokumentet», «README-filen for
PalazzoScaffold»), and files delivered as cards in the chat, which show only the base name.
Put the full path beside a description the first time it is used in a message, and list the
full path of every delivered file in the message that goes with it. On 2026-10-06 a G3
request passed the checker with both gaps; they were corrected in the next message.

**A message with several choices gets its own check before it is sent (HD-0077, 2026-10-07).**
The overview that put ten questions to Kjetil after a night's work went out with only the path
checker run on it; the documents behind it had been checked three times. An independent thread
that read the hand-over document half an hour later found four places where the message said too
much or too little, and he got them as corrections. P5 already says the check reads the message
too. What was missing was a brief for it. Give the checker the message, the documents and
`STATUS.md`, and ask:

- **Is the recommended alternative named for every choice?** One choice read «under every answer,
  or only under answers that name a dish», without saying which one the plan recommended.
- **What does a bare yes accept?** «If you only say approved, the recommended choices apply» makes
  every recommendation the message does not name, and every deviation it leaves out, part of his
  yes. List them. If a recommended alternative is narrower than a rule that is live (here: which
  answers carry the allergen line), say so in the message and keep the live rule until he has
  chosen.
- **Does every sentence about what was done when match `STATUS.md`?** «By then I had done what I
  could on the main task» stood against a log that showed the independent checks and three rounds
  of corrections still to come. It was the sentence his decision on a condition rested on.
- **Are summary words held to the standard of the documents?** «The kernel is read» was in the
  message; the plan named the reader and the files (P0).

Report: `HAVEN-Deploy/_handoff/HD-0077/maal/grunnlag-20261007/kontroll/K9-OVERLEVERING.md`. The
corrections as sent: `HAVEN-Deploy/_handoff/HD-0077/maal/grunnlag-20261007/RETTELSE-MORGENMELDING-20261007.md`.

**Old messages can arrive again.** In a Cowork session on 2026-10-06, two earlier messages
from Kjetil came up again as new ones, word for word, each time the answers to a question
card were read, and once as the opening text of a resumed turn (four times that day). One
was the path rule above, the other a change of direction from the day before. Before you
act on a message that corrects you or changes direction, hold it against his earlier words
in `STATUS.md` and §0. If it is the same text, treat it as the same message, tell him once
that it came again, and go on. On the night to 2026-10-07 the same message arrived three
times as a new turn while he slept; each got its answer, the second and third in short form
with the time of the first.

The correspondence thread saw two forms on 2026-10-07: an older message glued in front of a new
one with no space between them («…manuelle operasjoner.Jeg har godkjent prøveparet»), and the
same older message once more when the answers to two question cards were read. It wrote «Kjetil
sendte meldingen fra 06.10 kl. 10:10Z på nytt» in `STATUS.md` and «gjentok ordrett» in its
memory. It had seen the message arrive, not him send it. Write «the message arrived again», read
the new part as his message, and ask him once.

## A status message between gates (correspondence thread, 2026-10-07)

Kjetil, 2026-10-06, in a task whose purpose was encrypted correspondence with attachments out to
two people: «Dette sier meg ingenting om hva status er eller hva jeg skal gjøre. Formålet er å få
ut correnspondence til vegar og victoria, med støtte for vedleg og kryptert kommunikasjon. Hva
gjenstår for å få testet med dem. De har ikke fått noen ny installerer pakke. Og det er altfor
mye manuelle operasjoner.» By the thread's own note from that day, the status he had been given
was about a queue that stood still. Which messages he was answering is not kept word for word.

- **First: where the purpose stands for the people it is for.** The status line on the G1 page
  the day after read «Vegar og Victoria har ikke fått noe nytt, og ingen ny installerer er
  bygget.» When the answer is «nothing yet», that is the first sentence.
- **Then what he must do, numbered, and no more points than there are things to do.** Each is an
  act he can carry out from the message alone: the full path of the file, the address, the
  deadline.
- **Then what remains before the purpose is met,** as the links in order and who has each, not
  as a log of what was done. A figure of the links helps.
- **Work on a side track is called a side track,** in a line or two. Here an old channel had to
  be kept alive while the new one is built.
- **A decision is put as a question card (AskUserQuestion) with two or three plain
  alternatives, or as numbered questions.** By the thread's own note, a choice written into a
  long message on 2026-10-06 (where the owner's keys should lie) was not answered in his next
  message, which answered a later request sent the same evening. Put as a card the day after,
  with one other, both were answered. Five numbered points sent later that day got a reply
  number by number: two approvals, two questions back, and under the fifth number his direction
  on another matter on the page (by the thread's own note of the times, within the hour). These
  are single observations, not a comparison.
- **A question uses his words, and says what a thing does before asking about it.** Two of those
  five came back as questions: «Hva gjør assistentidentiteten?», and «Hva mener du med at vedlegg
  kan gå til main? Vi skal ikke lagre vedlegg i git så forklar hva du mener.» The first had named
  a thing, «en delegert assistentidentitet», without saying what it does. The second had said
  «vedlegg» and `main`; by the author's account it meant the code that handles attachments, and
  the main branch. The check before sending read an earlier draft with four questions and was
  asked six things; none was whether he could answer the questions without the repo's
  vocabulary. The page was changed after the check, and the changes were not checked again. Ask
  the checker that question, on the page as it will be sent.
- **A request with a deadline says what follows when the deadline passes, and names every later
  step that is his.** A draft asked him to approve two access requests within 24 hours. It left
  out that the invitation is then spent and a new one is needed, which by the checker's reading
  meant a new swap on the host and a new restart of staging. It also left out the step after:
  his approval of the two recipients' own requests, each within 24 hours. The check before
  sending found both:
  `Deliverables/PDD_korrespondanse-fornyelse_2026-09-30/panel/FABEL_BYTTEMELDING.md`.
- **No message when nothing has changed for him.**

## Completion checklist

- [ ] §0 verbatim intent, all claims audited with status
- [ ] Every leaf purpose has goal (outcome, signals, verifier) and a §5 test
- [ ] Lessons from `lookup` quoted in §4 and reflected in §2/§5
- [ ] §3 expectation contract filled; GUI rows point at approved `images/` files
- [ ] STATUS.md gates set only by Kjetil's word; `validate` is clean
- [ ] Every gate request to Kjetil names the **absolute path** of the document he is being asked to approve
- [ ] TESTRESULT.md has real output for every §5 row (or `blocked` + reason)
- [ ] ACCEPT.md pairs expected/actual for every §3 row
- [ ] ACCEPT.md and TESTRESULT.md are built from the evidence files and were checked by an
      independent thread; every question Kjetil is asked to try was measured on the running service
- [ ] The independent check came after the last number was filled in, and it read the message
      that goes to Kjetil; every file in that message has its full path, also files sent as cards
- [ ] A message that puts choices to Kjetil was read by an independent thread before it was sent: the
      recommended alternative is named for each choice, and what a bare yes would accept is listed
- [ ] A status message opens with where the purpose stands for the people it is for, then his
      numbered actions, each with its deadline and what follows when it passes
- [ ] Where «few steps» is a purpose, the handgrips are counted per party, the owner included,
      from the images
- [ ] Every question to Kjetil uses his words and says what a thing does before asking about it
- [ ] §2 has a measured row for every step before the one being changed
- [ ] New lessons recorded; candidate purposes promoted or dropped

## Independent purposes must have independent failures

When one run serves two purposes, a failure in the lesser one must not take the greater one
with it. Measured 2026-09-30 in HD-0077: the host deploy served two purposes — *get the
guest and waiter surfaces onto the web* and *let a model phrase the concierge's answers*.
The model key turned out to be unusable, the host script returned exit 4, and the deploy
script treated that as fatal. The surfaces were never deployed, because a **wording** feature
had failed.

The purposes were independent. The failure handling was not.

Checks to run whenever a script or a pipeline serves more than one purpose:

- **List the purposes the run serves**, and for each, name what must be true for it to be
  met. If purpose B can fail while purpose A is still met, B's failure is a warning.
- **Order the steps so the shared prerequisites come first**, then the independent parts, so
  a failure late in B cannot undo A.
- **Never infer that a purpose was met from an input being present.** The deploy assumed
  "a key file existed, therefore the model is on" and set the acceptance expectation from
  that — which would have failed the whole acceptance run on something that is not a defect.
  Measure the outcome on the host and set the expectation from the measurement.
- **Say which purpose failed, in the report**, so the next reader does not think the whole
  run is broken.


## Blocked purposes are not a stopping point (Kjetil, 2026-10-19)

If the active purpose cannot be met before another purpose is met, the thread
does not stop. It registers each required purpose as an hd task with
`--depends-on`, finds the next unstarted step in that chain and makes it happen
(ask the owner in `_losen-queue/KOORDINERING.md`, get a build window, order the
review, ask Kjetil for the one decision only he can make), and keeps checking on
a schedule until the chain moves. Only when no step can move does Kjetil get a
clear message saying exactly what is missing and who must act. "Give the user a
clear message" is itself a purpose that must be met; reporting "blocked" once and
going quiet does not meet it. Measured failure: the CI-fiks thread sat idle over
the weekend of 17–18.10 after reporting the Workbench bridge as unavailable.

### Mechanics of unblocking: helper purposes with tools that exist (sv thread, 2026-10-22)

Kjetil, 22.10.2026 07:14: «Dette har jeg sagt mange ganger før. Når du jobber med å løse et
formål som blir blokkert av f.eks manglende disk plass må du finne formål med verktøy som
hjelper deg å fjerne blokkeringen. Er det noe du lurer på om du får lov til … så må du spørre
meg. Om du spør på en måte som blir borte i chat-logg … MÅ DU … finn formål med hjelpere som
oppfyller at jeg får beskjed, løser blokkeringen og du kan jobbe videre.» Measured failure:
the sv thread sat 20.–22.10 on a red build gate (disk) with chat lines and `send_later`
re-checks only, and told Kjetil «jeg rydder ikke disk selv».

A blocker gets its own helper purposes under the blocked purpose, each served by a tool that
exists today, and the thread runs them in the same turn it discovers the blocker:

- **Measure** with a `skript`-mode job in the thread's own lane (`_losen-queue/inbox-<lane>/`,
  script under `HAVEN-Deploy/_handoff/`, stdout only, `.prompt.md` beside the `.job`); never
  `du` over the Cowork mount (it times out at 180 s). Disk: `.agent-tools/disk_report.py`
  (HAVEN roots; `--reclaim` takes only caches idle ≥ 3 days; its `/private/tmp` scan sees only
  the `haven-`/`cs-`/`codex-`/`claude-`/`cellscaffold-` prefixes), the
  `haven-disk-and-machine-health` skill (`disk_inventory.py`; `cleanup_guard.py` plan → exact
  token → apply, for its seven allowlisted kinds only), and
  `HAVEN-Deploy/_handoff/SV-DISK/sv-disk.sh | sv-disk-utenfor.sh | sv-disk-detalj.sh |
  sv-disk-reclaim.sh` (report inside/outside HAVEN; reclaim of thread build caches that
  refuses with exit 75 while another lane or a swift/xcode build is running).
- **Ask so that it reaches Kjetil**: an `ask_decision` card carrying the measured numbers and
  the exact candidate set as options (his tap on an option is the authorization for that set
  and nothing else), plus a `PushNotification`. A question inside a `reply` is not an ask.
  Nothing is deleted before the answer; personal data (Steam, Music, DeviceSupport,
  simulators, app data) is listed for him, never chosen for him.
- **Nag on a schedule**: a `send_later` that re-reads the thread, re-notifies while the card
  is unanswered, and acts on the answer when it comes.
- **Coordinate**: one line in `_losen-queue/KOORDINERING.md` and a `send_message` to any
  thread measuring the same thing (bane `ft` queued `ft00-diskkart` the same morning).
- **Verify and resume**: re-run the gate, queue the blocked job, write the STATUS.md row.

Evidence: `CellProtocolDocuments/Deliverables/PDD_sikker-signering-via-vault_2026-10-20/_innsats/SVD01-DISK-RAPPORT.md`,
`SVD02-DISK-UTENFOR.md`, `SVD03-DISK-DETALJ.md` and the card in the thread «Sikker signering via vault».

### Read before decomposing chat, invitation or org-membership work (Astra, 2026-10-21)

Source inspection, path:line, in `DiMyDocuments/Overiet/panel/Astra_motlesning_2026-10-21.md`. Verify against origin/main before relying on it; these are the facts a decomposition must not assume away:

- Butterpop's invitation confirms into a `Member` and reads authority from `membersByID`, not from an Agreement (`CellScaffold/Sources/App/Cells/MusicPublishing/MusicWorkspaceReviewCell.swift:969–977, 1287–1300`). "Generalise the invitation" is a migration to membership-as-Agreement.
- ChatCell is registered `identityUnique` (`CellScaffold/Sources/App/configure.swift:1095`), has no room registry, `ChatEntry` has no reply reference, the payload can override the author UUID and `editMessage` does not check the author (`Cells/Chat/ChatCell.swift:312–336, 773–777`). Threads are new work; one cell per room is realistic with the grants model.
- Web push: `Public/site.webmanifest` has empty names; `DeviceRegistrationCell` and FCM `webpush` exist server-side; no service worker or PushManager in `Sources`, `Public`, `Resources`.
- An 18-year proof door exists (`Cells/Proofs/AgeProofDoorCell.swift`, `ProvedClaimCondition.swift`); no guardian/consent model exists. "No health data" is a data-minimisation product requirement, never a technical guarantee — chat stores free text.
- PalazzoScaffold: resolver/vault/transport, bridgehead, access-contract cell and build/pin pattern can be derived into a generic org scaffold; the membership/authority layer (`Cells/PalazzoHouseCell.swift:185–212`, owner-managed staff list) must be rebuilt.
- Order resource actions before the Butler intents that call them.
- Pilot candidate 19.11.2026 (CS ac283c51): chat threads, polls, invitations and the «Mine kontaktceller» UI state live in `PersonalCopilotCloudStore` (one `personal-copilot-cloud.json`), not in cells; only the contact inbox is a cell (CP `ContactInboxCell`). The web client still polls every 2 s (`porthole-webo.js` `chatRevisionPollIntervalMs`). `PDD_chat-grunnmur_2026-11-12` (conversation as its own cell, Flow) has G1 and G1-GUI approved but no implementation. Start social work from that PDD and `PDD_sosiale-celler-pilot_2026-11-19`, not from scratch.
- Recording and transcription (checked 2026-12-11, CP main 08f3625): the consented meeting recorder exists (`Sources/CellBase/Cells/Meeting/`, PR #98, 75dd92f): every participant approves on their own device, a new participant voids all approvals, transcripts are delivered encrypted to each participant. `MeetingPlan.validate()` requires every participant to be a HAVEN identity with a signing key (2–64) and allows only `processingRoute == apple-speech-on-device`; a guest with only a web invitation link cannot consent today. Reuse it and name that gap; do not design a new recorder. (`PDD_palazzo-innlegg-etter-arrangement_2026-12-11`.)

### Measurement loop and night-queue pitfalls (Losen, night 21–22.10.2026)

- **An independent corpus is the only claim about unseen data.** Two rounds of lexicon/negation changes took Palazzo's veto breaches from 35/63 to 2/63 on the corpus they were tuned against; a corpus written by four new personas *after* the graph was frozen showed 45/67 → 37/67. Rule: after every change round, measure on a corpus generated after freezing; use only its training rows (never holdout) to justify the next round; the next gain claim needs yet another corpus. Evidence: `CellProtocolDocuments/Deliverables/PDD_palazzo-raadgiverpanel-signalmatching_2026-09-26/maaling/rapport/uavhengig-*/`.
- **Report the recall cost next to the veto gain.** A conservative context gate (article tags only on explicit assent without negative markers) cut veto breaches on unseen corpora but dropped comment recall from 100 % to 47 % on languages the lexicon does not know (corpus v3). Always show A-recall beside C.
- **Never edit a queue script while a lane may be running it.** bash reads the file incrementally; `panel-maaling.sh` edited from the VM while `ovp8` ran on the Mac died with `unexpected EOF`. Write a new file or wait for `SLUTT` in `_losen-queue/logs/runner.log`.
- **Config round-trip tests reject note fields.** `instances/*.json` is decoded and re-encoded and compared; a human note like `_priceNote` makes T1 red. Notes go in README.
- **Swift 6.4 type-check timeout is a build error.** Chained `map/filter/sorted` over tuples in a closure stopped the WP9 build; split into a named loop and a sort.


## Gate Summary Versus Mockup Rendering Declaration

Verified 2026-10-22: `purpose_dev.py gates` uses a filesystem-only summary and
can print a missing `skeleton/` even when an HTML mockup correctly supplies
`images/README.md` with a RENDERINGSERKLÆRING. The authoritative task check
`validate_taskdir` calls `declaration_satisfies` and accepted that alternative
in the general page-builder design PDD. Inspect the specific artifact's
`satisfiedByDeclaration` result and preserve both outputs before claiming a
missing design artifact. Do not add a fake skeleton just to change the summary.
This is a display limitation, not a fix to the tool and not permission to approve
G1-GUI or ignore genuinely missing contracts.

Evidence: `Deliverables/PDD_generell-sidebygger_2026-10-22/`
(`images/README.md`, `evidence/design-gates.txt`, `TESTRESULT.md`).


## Surface understanding and full-content access (Kjetil, 2026-10-26)

Treat these as user requirements to check in GUI purpose decomposition, not as
capabilities already implemented: all content must be reachable at short window
heights, mobile widths and zoom; codes such as WP11 must have an accessible
contextual explanation; first visits should offer simple help about the surface's
purposes and use, with a way to its actual purpose tree. Keep help available on
later visits. Explain which controls read and which save changes. Do not infer a
code's meaning globally: resolve its project and stable source object. Derive
acceptance from actual navigation/catalog surfaces, including missing-content
states, rather than a handpicked WP11 example. A toolbar label or overflow:auto
in source does not prove that the last content can be reached.

Source: Kjetil's request and
`Deliverables/PDD_flateforstaaelse-og-lesbarhet_2026-10-26/FORMAALSSPEC.md`.
This request does not approve a specific design or add Skeleton schema fields.

## Measure what the agents send before decomposing a purpose about it (2026-11-18)

When a purpose is about what coding agents send to the model (context, tokens, cost),
the load-bearing claim is usually recalled, not measured. Measure it from the local
session logs before §1 is written. Tools, standard library only, read-only:
`Deliverables/PDD_kontekstgraf-kodeagenter_2026-11-18/maaling/`

- `premiss_maaling.py --since <date> --out <file>` reads `~/.codex/sessions/**/*.jsonl`
  and `~/.claude/projects/**/*.jsonl` and writes one row per session: model calls, input
  sent, cache hits, peak context, tool-result volume, file reads and re-reads.
- `premiss_rapport.py` builds `PREMISS.md` from that file; every number is filled in by
  code. `premiss_tak.py` adds a ceiling: how much input would fall away if every large
  tool result had been short. `premiss_egenkontroll.py` holds the sums against each
  session's own running total.

Pitfalls found while writing them:

- Codex logs some `token_count` events twice. Skip an event identical to the one before
  it, or the input sum is too high (1.6 % in 49 sessions, 22 % in one).
- Codex `input_tokens` includes the cached part; Claude Code reports `input_tokens`,
  `cache_creation_input_tokens` and `cache_read_input_tokens` separately, and the same
  `message.id` appears on several lines.
- Filter Codex sessions on `session_meta.thread_source == "user"`. Most files are
  guardian reviews and subagents (492 of 541 in the 30 days measured).
- A ceiling is not a forecast, and what was sent is not the same as what was unnecessary.
  Say which of the two a number is.
- Do not name the part a model leaves unexplained. The first draft called the 69 % of
  Claude Code input that the model did not account for "fixed prefix". The independent
  check bounded fixed prefix from above (first call's input × number of calls) at about
  a fifth. Report the remainder as unexplained, and bound a suspected cause before
  naming it.
- A pattern that finds read commands (`cat`, `sed -n`, `head`) also matches
  `cat > file <<'EOF'`, which writes. Skip matches that contain a redirect. And a file
  "read again" is the same path, often another excerpt: report it as that, with the
  share of commands that are word-for-word repeats beside it (59 % against 6 %).
- Say what the sample is for each column. Codex sessions were filtered on working
  directory; Claude Code sessions were not, and a quarter of their input came from
  sessions started in the home directory.

- For Claude Code, `claude_sammensetning.py` in the same folder gives the share per
  category (tool results by tool, thinking blocks, tool schemas, system prompt,
  attachments). Build each request from the conversation sequence up to its
  `api-request` record, plus the system prompt and tool schemas from
  `api-request-shape`. Do not build it from `api-request-blob`: those records covered
  35 000 of 110 000 message references, and the result looked complete while it
  explained 1.5 characters per token. A tool result can carry base64 images; count
  text and images apart, or screenshots show up as 39 % "file reads". Print characters
  per token against the agent's own token count as a completeness check, and say what
  the ratio does and does not show.
- The agent owns its context window. Neither Claude Code nor Codex lets a tool remove
  what is already in it. A leaf purpose worded as "the old observation is no longer in
  the window" cannot be met by a tool; word it as what the tool returns ("a reference
  instead of content already given") and what can be fetched back. This was found after
  G1 and had to go back to Kjetil as a deviation. Check every leaf's outcome against
  what the agent harness lets a tool do before the spec is presented.

- Keep the scripts that build FORMAALSSPEC.md, PLAN.md or a report in the task folder.
  The session scratchpad under `/private/tmp` was empty the next morning (2026-11-19);
  the builders and their templates were gone, and both documents had to be edited by
  hand from then on.
- A benchmark that runs Claude Code headless needs the command-line `claude` to be
  logged in, which is separate from the desktop app. Check `claude auth status` before
  planning a run; on 2026-11-19 it said `loggedIn: false` and only Kjetil can log in.
  Run each task with `claude -p --restricted --tools Read,Grep,Glob,Edit,Write
  --strict-mcp-config --max-budget-usd <n> --no-session-persistence
  --output-format stream-json --verbose`: `--restricted` removes the tools that run
  commands, ignores the settings files (so no hooks fire) and confines file tools to the
  working directory. Put the working copy outside the HAVEN root (a clean `git archive`
  export, cloned per run with `cp -cR`), or the root `CLAUDE.md` is loaded and the
  export shows up as untracked files in a repository. The harness, with a dry run and a
  token-free stand-in agent for self-test, is in
  `Deliverables/PDD_kontekstgraf-kodeagenter_2026-11-18/benk/`.
- Do not convert a model's ceiling with a characters-per-token average taken from other
  content. The plan turned "8 %" into "8–13 %" that way, Kjetil chose a threshold on it,
  and the third check found the conversion had no support.

- Tools from 2026-12-07 in `Deliverables/PDD_kontekstgraf-kodeagenter_2026-11-18/prototype/`: `sesjonslager.py` stores
  every tool call and every piece of content an agent was given; `avspill.py` rebuilds the working set per turn and
  re-runs the calls against an index to see whether the answers still match; `start_inspeksjon.py` exports the three
  repositories at local `origin/main`, indexes them on the external disk and serves a local page with the graph in 2D
  or 3D, clusters that follow the relations chosen, editable summaries, notes and relations, and stored sessions turn
  by turn. A person's corrections live in the session store, not in the index, so a rebuild keeps them.
- Measure a retrieval tool without an agent before spending agent runs on it, and only on the development tasks.
  `maaling/maal_henting.py` gave the search the task text and nothing else: the file the real fix changed was among
  the results within 1 500 tokens for 2 of 12 key files with the text verbatim and 5 of 12 with only the code-like
  words in it. Norwegian task text does not match English identifiers, so tasks without a code word in them were not
  found. A browser test of the tool leaves trial edits behind in the person's store; remove them before handing over
  (a replay with them in place reported 7 of 8 answers equal instead of 8 of 8).

Measured 2026-11-18 over 30 days: 97.5 % of Codex input was cache hits. Tool results
explained 48 % of what Codex sent and 17 % of what Claude Code sent. With every tool
result over 8 000 characters cut to 8 000, 21 % of Codex input and 2 % of Claude Code
input would fall away; at 2 000 characters, 37 % and 8 %. That changed the scope of the
task before G1. An independent check then found four errors and nine imprecise
statements in the first write-up, all in what the text concluded from numbers that were
themselves right. Evidence: `Deliverables/PDD_kontekstgraf-kodeagenter_2026-11-18/maaling/PREMISS.md`
and `KONTROLL.md` beside it.

## Quality-assuring thousands of small judgements with independent judges (kontekstgraf, 2026-12-10)

When a goal depends on many small yes/no judgements (8 714 machine-made Norwegian–English word pairs in
`PDD_kontekstgraf-kodeagenter_2026-11-18`), do not judge them yourself and do not sample: fan the whole set out to
independent subagents, and build the check into the batches.

- **Batches with shared control items.** Split the set into N batches and add the same ~40 randomly drawn items to every
  batch. Agreement on the control items is your inter-judge measure (here: all eight agreed on 37 of 40; the rest were
  neighbouring verdicts). About 1 100 items per judge worked; each judge writes one TSV and verifies line count and key
  columns with `diff` before reporting.
- **Give the rubric, not your expectation.** Verdict classes with examples, "when in doubt choose the stricter", and no hint
  of the expected share. The judges see only the items, never the code or the conversation.
- **Blind second pass on what you accept.** Send every accepted item, mixed with a few hundred rejected ones and without the
  first verdicts, to one more judge. Accept only where both say yes; the strictest verdict wins. That gave a measured
  confirmation rate (430 of 435) and a false-accept rate (8 of 300) instead of an impression.
- **Write the merge rule as code with tests**, including the odd cases: unknown verdict, an item with only one of the two
  verdicts, ties, and two keys for the same thing that got different verdicts.
- **Measure the effect afterwards; do not assume it.** Only 5 % of the co-occurrence pairs were real translations. Cleaning
  them was necessary, but the retrieval measure decides what the cleaned list is used for. A dictionary list written by a
  model was correct pair by pair and still did not improve retrieval, so it was kept out of search by default.
- **Do not kill a run that writes an index.** A killed measurement left a half-written SQLite file that failed the next run
  with "database disk image is malformed". Write to a temporary name and rename when done.
- If another thread is running a benchmark on the same prototype, make new behaviour opt-in (a parameter the benchmark does
  not pass), swap files atomically, and write what changed in the PDD's `handoff/` note before you start.

## Model and agent measurements live in the model-test project (Kjetil, 2026-12-12)

Kjetil, 12.12.2026: «Gjør modelltesting i codex sitt modelltest prosjekt slik at vi samler kunnskapen der. - alt skal
selvfølgelig dokumenteres.» When a PDD measures a model or an agent (answers, token use, solved tasks), the raw data and the
report go to `/Volumes/Backup/Model testing` on Kjetil's Mac. The project is Codex's (local models: `Modelltest-HAVEN.md`,
`suite/`, `results/`, `review/`, `workbench/board.py`).

- **Add your own subfolder; do not edit Codex's files.** `kontekstgraf/` is the pattern: `README.md` (the report: what is
  measured, the numbers, what is not known, how to repeat), `suite/` (tasks and arms), `results/<round>/` (raw data),
  `results/MANIFEST.sha256`, `review/` (tables and copied source notes), `verktoy/` (the scripts that produce the tables) and
  a `TIL-CODEX.md` that asks Codex to link the report. Codex's scripts only pick up `results/*/run.json` and
  `results/*/retrieval.json`, so a subfolder with its own `results/` is invisible to them.
- **Generate the report's tables from the data** and diff the report against the script output before you say it is written.
- **Keep the bench code, the task set and any holdout lock in the PDD.** Point the runner's result folder at the project
  (for kontekstgraf: `KONTEKSTBENK_RESULTATER`), with a fallback when the queue job cannot write there, and copy with a
  checksum comparison afterwards.
- **Do not put a `.job` in the queue while another measurement holds an exclusive reservation.** The admission guard for a
  reserved job (HD-0661 r6) waits until no `.job` lies in any inbox, so a new job both jumps the line and delays the
  reservation by its own length. Put it as `<id>.job.hold` with its prompt, and ask Deploy in `KOORDINERING.md` to release it.
- A no-agent trial on `/Volumes/HavenBygg` while Swift builds run there can take ten times longer than normal (a process
  sat in uninterruptible disk wait for 15 minutes on a step that normally takes seconds). Test the new part alone.

## When the purpose is that someone else acts, the goal is that they can act (Lille Robot, 2026-11-18)

Two emails told Lille Robot (Victoria) exactly which commands to run with the 0.6.2 package and
`invitasjon-victoria.json`. Neither email had the files attached. The day before, they had only
been put in mail drafts that were never sent. Lille Robot could not do anything. Kjetil: the purpose
definition and its check were not good enough.

- If a purpose is fulfilled by another party's action, add the goal «the recipient has everything
  the instructions depend on». That means files, invitation, access, the right version and a channel
  for the next step. Every path or file the text names counts.
- Check it against what was actually sent, not against what you assume they already have. A draft or
  "Kjetil sends it" in a log does not mean it was delivered. Look in Sent and count the attachments.
- Large files: Resilio `_Post/<name>` is the recipient's mailbox, but it is not on Kjetil's Mac. Use
  iCloud Mail Drop from kjetilh@mac.com. AppleScript `make new attachment` works. Reading
  `mail attachments` before `send` fails with -1728, so send first and check `message 1 of sent mailbox`.
- Only the recipient can confirm arrival. Say so instead of reporting it as delivered.

## Every job is a promise with purpose and goals (Kjetil, 2026-11-26)

Kjetil: «Når dere tar en jobb og sier dere skal løse den må det defineres i formål.» Before the first change in any job you say you will solve, PDD or not, write the promise: purpose (one sentence, for the requester), goals (outcome, signal, verifier each, so someone else can decide achieved/not achieved), executor (you, with model) and requester. Register it with `python3 HAVEN-Deploy/tools/hd.py task new --origin kjetil --owner <claude|codex> --title … --purpose "Formålet er … Måles ved: (1) … (2) …"` and show it in your first reply. Never write that the purpose is achieved: the requester decides, and his assessment is stored in his EntityData (`Deliverables/PDD_leveranseomdomme_2026-11-26/`, G1 approved 2026-11-26; the assessment surface is not built). Compliance is measured: at least 9 of 10 new jobs have a promise before the first change. The same rule is in the HAVEN root `CLAUDE.md` and `AGENTS.md`.

## Before asking for G2: validate with the gate set, and test the numbers against his words (2026-11-30)

In `PDD_leveranseomdomme_2026-11-26` G2 was requested and approved while `contract/`, `dataflow.md` and `handoff/README.md` were missing: `validate` only reports them once the gate is set, and its output was read with `tail -1`. Copy the task folder to scratch, set the gate there, and read every `FEIL` line first. In the same task three of nine images had been opened before they were sent, and a formula table checked twice (by script and by an independent reader) contradicted the rule in §0: he said the first achievement is stored at 0.50 and later ones go up; the table raised the first one. A check that recomputes a table proves arithmetic, not that the table says what he said. Ask the checker to hold each number against his verbatim sentence.

## Access purposes: check `feed`, and look for a presented mandate first (2026-12-01)

In `PDD_lesemandat-agent_2026-12-01` iteration 1 promised events under a read mandate that
covered `state` only; `feed` in the same cell still required the operator role. It also drew a
new accept step because issuing needs the server to sign as the recipient, while
`ScaffoldMandateMediaPreview` in the same folder already checks a mandate the recipient presents.
An independent reader found both before G1. When a purpose gives access: list every keypath the
surface needs, `feed` included, count proofs and audit lines per read, and search for an existing
verifier that works on the recipient's key before designing issuance.

A duration is bounded by every agreement it rests on. The same PDD proposed 90 days; the running
surface then showed that the representative agreement behind the mandate expired in 21 days, and
the provisioner had no renewal path. Read those expiry dates, and check renewal, before G1. Also
compare proposed images with a screenshot of the running surface: the button style differed.

## Nothing lives only on the Mac (Kjetil, 2026-12-15)

Kjetil: «Det er ikke lov å glemme slikt i en git gren eller liknende.» The giver-circle work (HD-0459) had a code commit (`37ad74d`) that was never pushed and a PDD folder (`PDD_gruppeeid-celle_2026-11-18`) that was never committed. Before a thread ends a turn that changed code or a PDD:

- `git for-each-ref --format='%(refname:short) %(upstream:short) %(upstream:track)' refs/heads` in each repo you touched: every work branch has its own remote branch, not `origin/main` as upstream, and nothing is ahead.
- `git status --short Deliverables/` in CellProtocolDocuments: your PDD folder is committed and on its way to main (PR), not untracked.
- Pushing a work branch starts no CI in CellProtocol (workflows run on `pull_request` and push to `main`); check `.github/workflows` in other repos before pushing.
