# G1-GUI-bilder v1 (2026-11-30)

Rendret med HAVENs web-renderer fra CellScaffold origin/main (`render.py`, headless Chromium 1280 og 390 px, md5 av rendererfilene i `render-report.json`). Ingen rendererpatch. Alle tilstander ga `valid: true`, ingen konsollfeil, ingen «støttes ikke».
Bare elementer som står i dispatch-koden i både web og Binding er brukt. **Ikke rendret i Binding**; det krever et bygg i Deploy-vindu.

- Tilstandene er laget av `skeleton/gen.py` fra de ekte filene. Cellen finnes ikke; `gen.py` er ikke produktkode og parseren der er ikke bevist.
- Beslutningene i `beslutning-tatt` og teksten i `endret-etter-beslutning` er eksempeldata. «revisjon 1» er også eksempel.
- `liste-fylt` viser et utvalg på 8. «Klar for deg» = første ventende port, og dokumentet den gjelder finnes. Gamle PDD-er kan stå som klare uten at noen har spurt.
- Valgt formål vises under treet; raden er ikke uthevet. Lange ord i tabellceller kuttes med «…».

## Tillegg v2 (2026-12-12), etter Kjetils G1-GUI-krav

Kjetil 12.12 13:28Z: «G1-GUI godkjent - men du skal legge til trevisning av formål - og vurdere å ta med interesser i visningen».

Nye bilder: `formaalstre-formaalsspec-v2.png`, `formaalstre-dokumentverktoy-v2.png` (+ `-smal`), `formaalstre-argumentkart-v2.png`, `formaal-formaalsspec-v2.png`. Rapport: `render-report-v2.json`.

- Ny fane «Formålstre»: `Visualization` med `kind: graph`, som både web og Binding har. Noder får faste x/y (ovenfra og ned), så begge renderere legger dem likt.
- Interesser hentes fra formålsbasen (`Book/haven_purpose_knowledge_base_v0.json`, origin/main): ankeret roten henger under i §1, og videre oppover. Bare 17 av 898 noder i basen har `interests`, så det er nesten alltid arvede interesser fra de øverste formålene. PDD-er uten anker i §1 (som dokumentverktøy) får teksten «Ingen interesser». En kolonne «Interesser» i §1 leses hvis den finnes; ingen PDD har den i dag.
- **Forbehold: v2 er rendret med en rettet kopi av web-rendereren, ikke main.** I main tegner `renderVisualizationNetwork` kantene i en kvadratisk `viewBox` mens nodene plasseres i prosent av bredden, så kantene havner feil, og bare valgt node og naboer av visse typer får etikett. Rettingen i kopien: `preserveAspectRatio="none"` på SVG-en og et nytt felt `labels: "all"` som viser alle etiketter. Det andre er et nytt felt i skjelettet og krever Kjetils ja.
- Binding er ikke rendret. `VisualizationNetworkView` bruker faste x/y på samme måte; om den viser alle etiketter er ikke sjekket.
- Smal skjerm (390 px): grenetikettene overlapper. På telefon er fanen «Formål» (innrykket tre) den lesbare.
