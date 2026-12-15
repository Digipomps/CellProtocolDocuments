# STATUS — formaalsspec i workbench

- surfaces: cell, gui, porthole, scaffold, skeleton, web
- tags: formaal, gui, pdd, verktoy

## Porter
- G1: godkjent 2026-11-30 (Kjetil 08:22Z: «G1 godkjent», iterasjon 2)        (formålsspesifikasjon godkjent av Kjetil)
- G1-GUI: godkjent 2026-12-12 (Kjetil 13:28Z: «G1-GUI godkjent - men du skal legge til trevisning av formål - og vurdere å ta med interesser i visningen», bilder v1 + tillegg v2)        (rendret bilde godkjent — bare for GUI-oppgaver)
- G2: godkjent 2026-12-12 (Kjetil 13:49Z: «Ja til G2, prod når WP9-stegene er grønne på staging for SHA X»)        (plan godkjent; arbeidspakker 1:1 mot bladformål)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
-

## Logg
- 2026-11-19: opprettet
- 2026-11-19 09:55Z: FORMAALSSPEC iterasjon 1 skrevet (R + A–D, 12 bladformål). Treet i `formaalsside/tree.json` (purpose_dev.py tree fra origin/main, hierarki riktig) og i Formålstrær-siden som `trees/formaalsspec-i-workbench`. Måling: purpose_dev.py tree på 121 PDD-er med FORMAALSSPEC: 81 gyldige, 11 flate, 29 feiler. G1 bedt om; tre spørsmål med standardvalg i §6.
- 2026-11-19: Uhell under målingen: `purpose_dev.py tree` uten `--stdout` skrev `formaalsside/tree.json` i PDD_dokumentverktoy_2026-11-18 og PDD_argumentkart-native-analyse_2026-11-18 (ikke i git). Filene er ikke brukt av noen; kan slettes.
- 2026-11-19 19:30Z: Iterasjon 2 etter Kjetils krav 19:14Z («alt som rendrer skeleton … staging og prod»). Målt: Binding rendrer ikke purposeTree; felles elementer brukes. 20 egne formål. G1 bedt om på nytt.
- 2026-11-30 08:22Z: G1 godkjent av Kjetil. Samme dag fant Claude at forespørselen hans bygde på feil tall («4 av 128 i git», «81 riktige»); rettet i §0/§2 som 2a. Kjetil er spurt om §6.2 (publisering) står; G1 er ikke endret av Claude.
- 2026-11-30: G1-GUI-bilder v1 (11) laget, web-renderer, ikke Binding. Presisering av C1 foreslått: bare porten som er neste i rekken og har dokument, kan avgjøres. HD-0474 opprettet.
- 2026-11-30 08:23Z: §6.2 avklart av Kjetil: «Spesifikasjonene publiseres fra Macen». Meldingen kom før rettelsen av git-tallene; Claude har bedt ham si fra hvis rettelsen endrer valget.
- 2026-12-12 13:28Z: G1-GUI godkjent av Kjetil med to krav: trevisning av formål skal legges til, og interesser skal vurderes i visningen. Godkjenningen omfatter presiseringen av C1. Tillegget lages som bilder v2 (ny fane «Formålstre», interesser i formålsdetaljen).
- 2026-12-12: Tillegg v2 laget: fanen «Formålstre» (graph med faste x/y) og interesser fra formålsbasen, B5 og to tester i FORMAALSSPEC (rad 2b). Krever retting av graf-visningen i web-rendereren og nytt felt `labels: "all"`; Kjetil spurt.
- 2026-12-12: PLAN.md skrevet (WP0–WP10, utvider PurposeReviewCell, WP7 graf-renderer bare med ja). G2 spurt.
- 2026-12-12 13:49Z: G2 godkjent. Betinget prod-tillatelse (regel D): prod når WP9-stegene er grønne på staging. SHA-en er ikke navngitt ennå («SHA X»); Claude navngir kandidat-SHA-ene når WP9 står på staging, og tillatelsen gjelder først når Kjetil har bekreftet dem. WP7 (graf-renderer, labels:all) er ikke eksplisitt besvart og regnes ikke som godkjent.
- 2026-12-12: WP0 målt (evidence/wp0.md): ingen autorisert skrivevei Mac→PurposeReview på staging; Kjetil spurt om A (ett steg selv) eller B (delegert agenttilgang). WP1 levert lokalt: CPD 5ceb5f6a på claude/formaalsspec-wp1-20261212 (_worktrees/cpd-formaalsspec-wp1, ikke pushet): purpose_dev.py spec + purpose_spec.py, A1-under-A i purpose_tree, 98 tester grønne. Målt 115 av 149 FORMAALSSPEC leses lokalt (70 med merknader), 34 feiler (26 uten purposeRef-tabell i §1, 8 uten «## 1.»).
- 2026-12-12: WP2–WP4 skrevet: CellScaffold 7f41e288b på claude/formaalsspec-wp2-20261212 (/Volumes/HavenBygg/formaalsspec-cs, oppå origin/main f31b109be, ikke pushet). PurposeSpecReview.swift + PurposeSpecWorkbench.swift + PurposeReviewCell (review.spec.*), fanen «formålsspesifikasjoner», 9 tester i PurposeSpecReviewTests. Ikke kompilert ennå: køjobb formaalsspec-r1 (inbox-formaal) venter bak det som kjører. Grafen er av (graphTabEnabled=false) til WP7 er godkjent.
- 2026-12-13 18:49Z: Kjetil valgte skrivevei «A så B». A (publiseringsfil som limes inn i fanen, beslutninger kopieres ut og føres inn med `decisions --from-file`) bygges nå i WP5/WP6. B (delegert agenttilgang) blir en egen skive etter A, på «neste»-lista.
- 2026-12-13: Skrivevei A skrevet. CPD 3076a513 (lokal, _worktrees/cpd-formaalsspec-wp1): `purpose_dev.py publish --bundle` og `decisions --from-file`, 103 tester grønne; i dag 36 mapper med klar port, 875 KB. CellScaffold 01bb853e6 (lokal): «Legg inn fra Mac-en» og «Beslutninger til Mac-en» i fanen. r1 (7f41e288b) feilet på to kompileringsfeil, rettet i acd9d5707; r3 bygger 01bb853e6 i eget byggetre. Endring: `sha256` dekker nå også dokumentet den klare porten gjelder.
- 2026-12-13 19:48Z: r3 (01bb853e6): appen kompilerer; testmålet feilet på 5 `await` inne i XCT-autoclosures. Rettet i 140b35897, r4 i køen. r2 døde fordi skriptet ble redigert mens det kjørte.
- 2026-12-15 10:10Z: r4 (140b35897): BUILD exit=0; testkjøringen stoppet på XCTest «Timed out while preparing execution worker» (0 tester kjørt). r5 kjører `swift test --skip-build --filter` i stedet (bygg-test-st.sh). Kjetil limte 15.12 pakken inn i den gamle trefanen; spesifikasjonsfanen er ikke på staging.
- 2026-12-15 12:00Z: r5 (CS 140b35897): BUILD grønn, PurposeSpecReviewTests + PurposeReviewCellTests + PurposeKnowledgeCellTests 28 tester, 0 feil.
- 2026-12-15 21:18Z: Kjetil (prosjektchat): «Ja til nytt felt labels: "all" G2 ok - prod hvis staging deploy virker.» WP7 er dermed godkjent. Prod-vilkåret navngir ingen SHA; Claude sender SHA-ene når staging er grønn.
- 2026-12-15: WP7 skrevet: CS da79d161b retter grafkantene i web-rendereren (preserveAspectRatio none, non-scaling-stroke) og legger til spec.labels = "all"; fanen «Formålstre» er på. Rendret med den endrede renderer-fila: images/formaalstre-dokumentverktoy-v3.png og formaalstre-formaalsspec-v3.png (kanter treffer nodene, alle navn vises). Binding viste alle navn fra før. r6 i køen.
