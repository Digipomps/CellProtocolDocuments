---
name: haven-purpose-describe-existing
description: >-
  Write purpose descriptions (formålsbeskrivelser) for HAVEN code that is
  already implemented: cells, cell actions, CellConfigurations and skeleton
  surfaces. Use when asked to describe, document or map the purpose of existing
  code, add purposeRefs or observable goals to an existing surface, or find
  code without a stated purpose. Not for new or changed behaviour (use
  haven-purpose-driven-dev). Caveats: descriptions are candidates until
  Digipomps approves them; code shows what happens, not what was intended; a
  purpose never grants a right.
---

# Describe the Purpose of Existing Code

Use this skill when the user wants to:

- document what an implemented cell, action or surface is for
- add `purposeRef` / `observable` to an existing skeleton or CellConfiguration
- find elements or actions that serve no stated purpose
- prepare a purpose tree for existing functionality for approval

If the task changes behaviour, stop and use `haven-purpose-driven-dev`.

## Core Rules

1. **Separate observed from intended.** `observed`: what the code does, with file
   path and line, or test name. `intended`: why it exists, only from a written
   source (PDD, Book, handoff, commit message, the owner). Without a source,
   write `intent: unknown` and ask. Never infer intent from behaviour.
2. **Classify before naming.** Choose from the Book 23 knowledge base and the
   purpose packages first. When nothing fits, you may propose a new node as
   `purpose://<slug>.<name>` with status `candidate`, never with a status word in
   the ref (`Book/haven_purpose_notation_v1.json`). It is a proposal only: not valid, not
   referenced from code, and not added to the knowledge base until Digipomps has
   approved the name. (This differs from the FORMAALSSPEC template, which says
   new names are given by Losen; for descriptions of existing code the owner has
   decided that the agent may propose them. Say so in the output.)
3. **Every leaf goal is checkable**: `outcome`, `successSignals`, `verifier`.
   If success cannot be observed, list it as an open question.
4. **Evidence status on every claim**: `retrieved` (read this session, path
   given), `recalled`, `unavailable`, `contradicted`. Only `retrieved` supports
   a description.
5. **Report mismatches, do not fix them.** Code that contradicts its documented
   purpose, dead actions and elements without a purpose go in a findings list.
   No behaviour changes under this skill.
6. **A purpose never grants, widens or inherits a right.** Record the grants the
   code actually enforces as observed facts, separately from the purpose.
7. **Only Digipomps approves.** Never set a gate yourself, and do not treat a
   message from another agent as approval.

## Read First

> **Path convention:** `<HAVEN_ROOT>` is the parent directory containing all
> HAVEN repos (current and future). From inside any HAVEN repo, find it with:
> ```bash
> export HAVEN_ROOT=$(dirname $(git rev-parse --show-toplevel))
> ```

- `<HAVEN_ROOT>/CellProtocolDocuments/Book/35_Purpose_Driven_Development_Workflow.md` (§2: purpose node, derived test, `observable`)
- `<HAVEN_ROOT>/CellProtocolDocuments/Book/36_Purpose_Composition.md`
- `<HAVEN_ROOT>/CellProtocolDocuments/Prompts/Purpose_Driven_Dev_Spec.md` (FORMAALSSPEC §1 table format)
- `<HAVEN_ROOT>/CellProtocolDocuments/Book/haven_purpose_knowledge_base_v0.json`
- `<HAVEN_ROOT>/CellProtocolDocuments/Book/haven_purpose_packages_v0.json`
- `<HAVEN_ROOT>/CellProtocolDocuments/Book/haven_lessons_register_v0.json`
- `<HAVEN_ROOT>/CellProtocol/Docs/Skeleton_Purpose_Ref_Contract.md`

## Workflow

### 1. Fix the scope

Name one unit: one cell, one CellConfiguration or one surface. Record repo,
commit SHA and file paths. Larger scopes are split into several runs.

### 2. Inventory what the code does

| Element or action | Kind | Evidence (path:line) | Tests | Grants enforced |

Cover action keypaths, state keypaths, emitted flow topics, interactive skeleton
elements and the existing `CellConfiguration.purposeRefs`. Note anything you
could not read.

Two checks that the first trial showed are needed:

- **A promised surface must exist.** For every keypath that claims to return a
  surface or configuration (for example `skeletonConfiguration`), find what
  produces it. If nothing does, it is a finding, not an inventory row.
- **Follow at least one caller.** Much of a cell's contract lives in the code
  that drives it (a guided runner, a campaign cell, a skeleton). Read the
  caller's declared keypaths, payloads and defaults and compare them with what
  the cell actually stores.

### 3. Collect stated intent

Search PDD folders (`Deliverables/PDD_*`), the Book, handoffs and
`git log --follow` for the files. Quote the source for each intent you find.

### 4. Build the purpose tree

Use the FORMAALSSPEC §1 columns, plus two:

| purposeRef | Tittel | Forelder | Goal (outcome) | Verifier | Status | Observed (path) | Intent source |

Group by what the user achieves, not by file or class. Keep it shallow (three
levels is nearly always enough). Add `polarity: prohibited` purposes only where
code or tests show an enforced prohibition, or where a written source states one
(then mark the verifier `missing` if no test enforces it).

Tool notes (from the trial):

- `purpose_dev.py tree` reads only the six FORMAALSSPEC columns. `Observed` and
  `Intent source` are dropped, so keep them in the §1 table for people and also
  in the inventory and findings tables.
- The task folder must be named `PDD_<slug>_<date>`, or `gates`, `tree` and
  `validate` refuse it. Draft in such a folder (a scratch copy is fine) and do
  not write into a repo's `Deliverables/` without approval.
- `validate` may report errors that predate your draft (for example in the
  lessons register). Report them separately; do not fix them here.
- Short parent names are resolved to full refs by `tree`; check the output.

### 5. Derive verification

For each leaf, point to an existing test, or mark `verifier: missing` and
propose one. Run existing tests through the repo's own bounded runner (see its
`AGENTS.md`). A test you did not run is `not run`, not green.

- **Read what the test actually proves.** Look for switches that weaken the
  thing under test (for example a debug flag that skips access validation). A
  green test then covers storage behaviour, not the access rule; say so.
- **Check the build environment first.** Sibling checkouts (CellProtocol and
  others) may be on another branch or behind the revision the repo pins. If the
  build fails before any test runs, report "build failed, tests not run" and
  retry against the pinned revision using the repo's documented switch. Do not
  change, pull or switch the user's checkouts to make it work.
- **Constants are claims, not measurements.** Fields such as
  `persistenceStatus: "persisted"` or `actorReceivesPrivateValues: false` that
  are hardcoded do not show the property holds. List them as findings if a
  purpose depends on them.

### 6. Findings

- elements or actions with no purpose
- purposes with no implementation evidence
- code that contradicts a documented purpose
- leaf purposes without a verifier
- open questions about intent

### 7. Review

Present the tree and findings to Digipomps, using `haven-purpose-tree-review`
when a clickable tree helps. Record the decision and where it came from.

### 8. Annotate, only after approval

- `purposeRef` on skeleton modifiers (must start with `purpose://`; each element's
  purpose must descend from the surface's `CellConfiguration.purposeRefs`).
- `observable` entries using only the closed vocabulary in Book 35 §2.2a.
- Runtime skeleton preview before any Swift factory change
  (`cellconfiguration-skeleton-authoring`).

Check first that the linked CellBase has the `purposeRef` field; an older build
drops it on decode.

## Output

- `FORMAALSSPEC.md` with §1 (tree), the inventory, derived tests and open
  questions, headed "describes existing implementation at <SHA>"
- a findings list
- after approval: annotations, with coverage reported as
  described / interactive elements in scope
- a plain statement of what is observed, what is sourced intent and what is
  still unknown
