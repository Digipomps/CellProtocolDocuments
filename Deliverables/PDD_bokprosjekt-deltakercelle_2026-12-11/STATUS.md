# STATUS — bokprosjekt deltakercelle

- surfaces: cell, porthole, scaffold, skeleton, web
- tags: admin, chat, document-analysis, entity-register, import, invitation, payment, privacy, writing

## Porter
- G1: godkjent 2026-12-12 (Kjetil 13:19Z: «G1 godkjent. PR 86 er merget»)        (formålsspesifikasjon godkjent av Kjetil)
- G1-GUI: godkjent 2026-12-13 (Kjetil 14:29Z: «G1-GUI godkjent»; images/*-v1.png)        (rendret bilde godkjent — bare for GUI-oppgaver)
- G2: godkjent 2026-12-13 (Kjetil 18:55Z: «1. ja 2. ja 3. ja 4. ja 5. ja - men prod invitasjoner må gå fra prod. 6. ja 7. ja»)        (plan godkjent; arbeidspakker 1:1 mot bladformål)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-12-11: opprettet
- 2026-12-11: FORMAALSSPEC iterasjon 1 (13 formål, 15 tester, 5 spørsmål i §6) skrevet etter audit av CellScaffold main 208aa91ec / prod dbbd9611, CellProtocol main og DocumentToolScaffold. Venter på G1. Ingen kode endret.
- 2026-12-12 13:19Z: G1 godkjent av Kjetil, iterasjon 1 (merget som CPD PR 86, b99a4b68). Ingen merknader; anbefalingene i §6 spm. 1, 2, 3 og 5 gjelder (koordinatorens lesning, ikke Kjetils ord). §6 spm. 4 (kolonneoverskrifter) ubesvart. hd-oppgave HD-0675. Neste: G1-GUI.
- 2026-12-12: G1-GUI v1 sendt Kjetil: 16 bilder i images/ (README med renderingserklæring), skeleton/ (render.js, flater.v1.json, tilstander.v1.json). Syntetiske data. Venter på G1-GUI.
- 2026-12-13 14:29Z: G1-GUI godkjent av Kjetil (16 bilder v1, CPD PR 88). Neste: PLAN.md, dataflow.md, contract/ for G2.
- 2026-12-13: PLAN.md (WP0–WP12, valg V1–V8, sju ja samlet), dataflow.md (E1–E11) og contract/ (ParticipantRegister, ProjectRoom) sendt Kjetil for G2.
- 2026-12-13 18:55Z: G2 godkjent med alle sju ja i PLAN.md. Vilkår til ja 5: invitasjoner til ekte deltakere sendes bare fra prod; staging bruker syntetiske data og testparet. Kjetil sendte regnearket i tråden; bare overskrifter, antall og gruppeverdier er lest (PLAN.md «Regnearket»). Filen er ikke kopiert inn i noe repo. §6 spm. 4 besvart.
