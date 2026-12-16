# STATUS — medlemsbevis gruppe

- surfaces: binding, cell, gui, python, scaffold, skeleton, web
- tags: agreement, credentials, identity, organization, privacy

## Porter
- G1: godkjent 2026-11-25 (Kjetil 08:40Z «G1 godkjent», iterasjon 2; §6-forslagene tatt som valgt, se FORMAALSSPEC §7)
- G1-GUI: godkjent 2026-11-30 (Kjetil 08:39Z «G1-GUI godkjent.»; 18 bilder i images/)
- G2: godkjent 2026-11-30 (Kjetil 13:43Z, beslutningskort: «G2 ok, egen test-OIDC (A)»)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-12-04: Gruppeentitet iterasjon 6 (godkjent av Kjetil 3.12): `GovernancePolicy.memberRoleID` holder test.mod.scope-negative. En moderator kan bare gi og trekke tilbake rollen som policyen kaller `memberRoleID`, og `role.issue` for en annen rolle avvises. Rollen `member` er ikke lenger et fast ord, men en id på 12 tegn `[a-z0-9-]` uten mening som bare endres med `policy.amend`; «Medlem» er en merkelapp. Moderatorer tar opp medlemmer i en egen medlemskapscelle med egen Agreement-mal; gruppecellen er bare for eiere. `admittedVia` = `moderator` står som protokollkode. Koden (CP `claude/cellbase-group-entity`, Py/Go `claude/group-entity-parity-a`) eies av Informasjonssystemer-tråden og er ikke flettet. Når den flettes, må studentarket og HF-09-07 slutte å kalle rollen `member`.
- 2026-11-30: WP0–WP7 og WP12 implementert på grener; TESTRESULT.md skrevet. Full Swift-test på Macen gjenstår
- 2026-11-30: G2 godkjent (A: egen test-OIDC). Implementering startet med WP0
- 2026-11-30: G1-GUI godkjent. PLAN.md, dataflow.md og contract/ skrevet, G2 spurt
- 2026-11-25: G1 godkjent av Kjetil. G1-GUI-bilder rendret, G1-GUI spurt
- 2026-11-24: opprettet; iterasjon 1 av FORMAALSSPEC, G1 spurt
- Kjent: `purpose_dev.py validate` melder 5 feil i lessons-registeret (purposeRef testflyt-verktoycelle.*) som ikke kommer fra denne mappen
