# PLAN — formålsspesifikasjoner i Developer Workbench

Oppgavemappe: `CellProtocolDocuments/Deliverables/PDD_formaalsspec-i-workbench_2026-11-19` · Skrevet 2026-12-12 · G2 godkjent 2026-12-12 13:49Z · hd: HD-0474

Porter før planen:
- G1 ble godkjent 2026-11-30 for iterasjon 2. Rettelsen 2a og tillegget 2b kom etterpå.
- G1-GUI ble godkjent 2026-12-12 13:28Z, med krav om trevisning og interesser. Tillegget v2 er laget; se `images/README.md`.

Kodefakta er sjekket mot CellScaffold origin/main `f31b109be` (2026-12-12):
- `PurposeReviewCell` (`Sources/App/Cells/Purpose/PurposeReviewCell.swift`) er `identityUnique` og `persistant`. Den har eiersjekk og lagrer beslutninger. Den sender også `purpose.review.decision`.
- I dag krever `requestChanges` en kommentar (linje 516).
- Workbench har allerede en «Formålstre»-seksjon med `purposeTree`, som bare finnes i web (`DeveloperWorkbenchConfiguration.swift:257`).

## Hovedvalg

**Vi utvider `PurposeReviewCell`, vi lager ikke en ny celle.** Cellen har allerede det C3, C4 og D3 krever: eier, lagring, Flow og avtalemal. Spesifikasjonene legges inn som en ny posttype ved siden av dagens trær. Dagens trær og beslutninger skal virke som før.

Flaten er `skeleton/formaalsspec.cellconfiguration.json`, med de samme elementene som i bildene. Den kobles til cellen gjennom nøkkelstiene under `review.spec.*` i stedet for kandidatstiene `formaalsspec.spec.*`.

## Rekkefølge

```
WP0 målinger ─ WP1 parser ─┬─ WP2 celle: import og lesing ─┬─ WP4 beslutning ─ WP5 tilbake til mappa ─┐
                           │                                └─ WP3 flaten i Workbench ───────────────────┤
                           └─ WP6 publisering fra Mac-en ────────────────────────────────────────────────┤
WP7 graf-renderer (bare med ditt ja) ──────────────────────────────────────────────────────────────────┤
                                                                                       WP8 paritet ─ WP9 staging/prod ─ WP10 docs og ACCEPT
```

- **Første leveranse:** WP0–WP5 lokalt. Da kan du publisere en spesifikasjon fra Mac-en, åpne den i Workbench lokalt, avgjøre en port og se beslutningen i STATUS.md.
- **Andre leveranse:** WP8–WP9. Da kjører det samme på staging og prod, og i Binding.
- WP7 gjøres bare hvis du sier ja til grafrettingen. Uten den vises formålstreet i fanen «Formål» som innrykket tre, og fanen «Formålstre» kommer ikke med.

## Utførere og bygg

- **Claude** skriver parser, Swift, skjelett, skript og tester.
- **Bygg og tester på Mac-en** følger CLAUDE.md:
  - Claude kjører selv `swift build --build-tests` og `swift test --filter` for suitene som er endret. Det skjer på `/Volumes/HavenBygg/formaalsspec`, bare når `_losen-queue/running/` er tom, med levetid (`perl -e 'alarm …'`) og START/FRIGITT i KOORDINERING.md.
  - Hele gaten, imaget og Binding-snapshot går gjennom Deploy-køen.
- **Ingen GitHub Actions-minutter:**
  - CellScaffold-gaten går på `haven-bygg`.
  - PR mot CellProtocol bare hvis WP7 blir godkjent. Den skal da samles med annet arbeid og avtales med Deploy.
- **Deploy-eieren** tar staging og prod. Du gir prod-ja ved G2 eller etterpå, etter regel D i CLAUDE.md.

## Arbeidspakker

| WP | Bladformål | Hva den lager | Test som må bli grønn | Utfører |
|---|---|---|---|---|
| WP0 | A3, D1 | Målinger før koden: (1) skriver Workbench-profilen lokalt til `purposeReview` uten feil, og (2) hvilken skrivevei fra Mac-en til cellen på staging som faktisk er etablert og autorisert (Porthole-handling med eierens identitet eller agentd-broen). Svaret står i `evidence/wp0.md` før WP6 starter | `evidence/wp0.md` med kommandoer og utdata | Claude |
| WP1 | B1, B3, B5 | Parser for FORMAALSSPEC/STATUS i `Tools/PurposePackages` (Python, ved siden av `purpose_dev.py`), flyttet fra `skeleton/gen.py`: §1 med hierarki fra Forelder-kolonnen eller kodeprefiks, `anchor`, en valgfri kolonne `Interesser`, §0/§2/§3/§5/§6/§7, porter og advarsler. Utdata følger et eget JSON-skjema `haven.purpose-spec.v0`. Interesser hentes langs ankerkjeden i `haven_purpose_knowledge_base_v0.json` | `test.fs.tree-hierarchy`, `test.fs.sections`, `test.fs.parse-warnings`, `test.fs.interests`. I tillegg måles det på alle FORMAALSSPEC på origin/main: antall som parses, antall med advarsel og antall som feiler, og tallene skrives i STATUS. Ingen fil gir tom flate | Claude |
| WP2 | A1, A2, D3 | `PurposeReviewCell`: `review.spec.import` (eier, tar imot `haven.purpose-spec.v0` med sha og mtime), `review.spec.list`, `review.spec.open` og `review.spec.close`, og `review.spec.selectPurpose`, `selectTab` og `expandPurpose`. Revisjonen øker bare når sha endres. Snapshot-koding holder seg bakoverkompatibel (gamle snapshot uten spec-felt dekodes). Ikke-eier får avslag og ser ikke at noe finnes | `test.fs.list`, `test.fs.reload`, `test.cell.auth-negative` (lese og liste), og dagens `PurposeReviewCell`-tester uendret grønne | Claude |
| WP3 | B2, B4, D1 | Fanen «Formålsspesifikasjoner» i `DeveloperWorkbenchConfiguration.swift`, med skjelettet fra G1-GUI. Den eksisterende «Formålstre»-seksjonen blir stående. Tomtilstanden viser «Ingen formålsspesifikasjoner er publisert hit ennå». Fanen er bare synlig for eieren på staging og prod | `test.fs.workbench` (konfigurasjonen dekodes, alle nøkkelstier finnes i cellens Explore), og web-skjermbilde av de samme tilstandene som bildene | Claude |
| WP4 | C1, C2, C4, C5 | `review.spec.selectGate`, `setDraftComment`, `approve` og `reject`. Bare den neste porten som venter og har dokumentet sitt, kan velges (presiseringen av C1 du godkjente). Både godta og avvis virker uten kommentar, og dette gjelder bare spesifikasjoner: `requestChanges` for trær beholder kravet om kommentar. Beslutningen lagrer port, utfall, kommentar, sha, revisjon, identitet og tid, og sender `purpose.review.decision` med `kind: spec`. Endret sha etter en beslutning gir «endret etter godkjenning» | `test.fs.gate-choice`, `test.fs.decide-no-comment`, `test.fs.stale`, `test.cell.auth-negative` (godta, avvis og skrive) | Claude |
| WP5 | C3, D2 | `purpose_dev.py decisions <mappe> --from <miljø>`: henter beslutningene, skriver dem til `beslutninger.jsonl` og fører porten inn i STATUS.md med kilden «Workbench» og sitatet. En port settes bare når sha-en i beslutningen er lik fila; ellers skrives en advarsel. `purpose_dev.py gates` viser siste beslutning | `test.fs.decision-written`, `test.fs.agent-reads` | Claude |
| WP6 | A3 | `purpose_dev.py publish [--env local\|staging\|prod] [<mappe>…]` publiserer det WP1 gir til `review.spec.import`, langs veien WP0 har funnet. Den legger aldri inn noe som ikke er en PDD-mappe, og den skriver hva som ble sendt | `test.fs.publish` (lokalt: publiser fixture, se den i lista, publiser endret fixture og få ny revisjon) | Claude |
| WP7 | B5 | **Bare med ditt ja.** Web: `preserveAspectRatio="none"` på graf-SVG-en og et nytt felt `labels: "all"` (alle etiketter, ingen nedtoning). Binding: sjekk at `VisualizationNetworkView` viser alle etiketter, og legg til samme felt hvis den ikke gjør det. Skjemaet for `Visualization` får feltet i begge renderere | `test.fs.tree-graph` (noder og kanter lik §1 i begge renderere, alle etiketter synlige), web-renderernes egne tester uendret grønne | Claude, Deploy (Binding-bygg) |
| WP8 | B4 | Paritet: de samme tilstandene rendres i web (headless Chromium) og i Binding (`SkeletonSnapshotRenderXCTest`), og bildene ligger i `evidence/parity/` | `test.fs.parity`, ingen «støttes ikke» | Claude, Deploy-køen (Binding) |
| WP9 | D1, D3 | Staging og så prod via Deploy: imaget med WP2–WP4 og WP7 (hvis godkjent). Publiser fra Mac-en til staging, avgjør en port på en test-PDD, hent beslutningen. Det syntetiske testparet viser at en ikke-eier ikke ser noe | `test.fs.workbench` på staging, `test.cell.auth-negative` på staging, og kvittering fra `flatekvittering.py` for flaten | Deploy, Claude |
| WP10 | pakke | `Documentation/` i CellScaffold og docs for `purpose_dev.py publish/decisions`, oppdatert i samme endring. ACCEPT.md bygges fra evidensen, med inngang, rolle, versjoner og observert effekt (kapittel 35) | `test.docs-updated`, `test.status-current` | Claude |

## Avhengigheter som kan stoppe planen

1. **Skriveveien fra Mac-en til staging (WP0).** Den er ikke målt. Finnes det ingen autorisert vei, stopper WP6 for staging og prod. Det sier jeg da fra om, med det som mangler.
2. **Ja til WP7.** Uten ja leveres alt annet, men ikke grafisk formålstre.
3. **Deploy-køen** for full gate, image og Binding-snapshot.
4. **Den samme cellen brukes av PDD-en `formaalstre-i-haven`.** Endringer i `PurposeReviewCell` meldes i KOORDINERING.md før de skrives, som 19.11.

## Ja som trengs fram til prod (samles her, regel D)

- G2 for denne planen.
- WP7: retting av grafvisningen og det nye feltet `labels: "all"` (spurt 12.12).
- Prod-ja. Du kan gi det betinget: «prod når WP9-stegene er grønne på staging for SHA X».

## Neste ideer (ikke i denne skiven)

- **Skrivevei B (Kjetil 13.12: «A så B»):** delegert, avgrenset agenttilgang til `review.spec.import` og lesing av beslutninger, og et `purposeReview`-mål i HavenAgentD. Egen skive etter A, med G1 for identitet og tilgang.

- Avgjørelse per formål (§6.1, standard nei).
- Interesser skrevet i §1 av nye PDD-er, slik at treet får egne interesser og ikke bare arvede.
