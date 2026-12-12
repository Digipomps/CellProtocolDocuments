# Bilder til G1-GUI — bokprosjekt-deltakercelle (v1, 12.12.2026)

Rendret med den ekte web-rendereren i CellScaffold `f31b109be` (origin/main 12.12): `Public/js/skeleton-runtime.js` og `Public/css/porthole-webo.css`, i Chrome via Playwright. Skeleton og tilstander: `../skeleton/flater.v1.json`, `../skeleton/tilstander.v1.json`. Kjør på nytt med
`NODE_PATH=<node_modules med playwright> node skeleton/render.js <mappe med js/ og css/> images [chrome]`.

Alle data er syntetiske («Testdeltaker A–E», `@eksempel.no`, `deltakere-syntetisk.xlsx`). Ingen opplysninger fra det ekte regnearket.

Hva er ekte og hva er tegnet:
- Ekte: rendereren og elementtypene (VStack, HStack, Text, Button, List, Grid, Toggle, TextField, FileUpload, Spacer).
- Tegnet: dataene og nøkkelstiene (`import.*`, `register.*`, `invite.*`, `room.*`, `chat.*Group`, `log.*`). Cellene som skal svare på dem, finnes ikke ennå.
- Rommet lenker til eksisterende verktøy (analyserommet, RichDocument, Samtaler). Bildene viser bare inngangen, ikke verktøyene selv.
- Binding (Swift) er ikke rendret. Det er vanlige skeleton-elementer; paritet sjekkes ved G3.
- Kjent avvik: tekstfeltet blir mørkt i `view-mode` (samme som i tidligere PDD-bilder). Rettes i implementeringen.
- Plassering av adminflatene (egen side under Admin eller fane i eksisterende admin) avgjøres i G2.

| Fil | Flate og tilstand | §3-rad |
|---|---|---|
| `admin-deltakere-tom-laptop-v1.png` | Admin › Deltakere: tom, last opp regneark | 1 |
| `admin-deltakere-forhandsvisning-laptop-v1.png` | Kolonnetilordning, 35 nye / 3 finnes / 2 feil, første rader, Bekreft | 1 |
| `admin-deltakere-feil-laptop-v1.png` | Feilrader med grunn; lagre de gyldige | 1 |
| `admin-register-laptop-v1.png` | Register med status per deltaker, Inviter valgte/alle, Logg, Slett, Slett hele importen | 2 |
| `invitasjon-{laptop,iphone}-v1.png` | Invitasjonen med informasjon (art. 14) og Ja / Ikke nå / Aldri: slett meg | 3 |
| `rommet-{laptop,iphone}-v1.png` | Én inngang: Dokumentanalyse, Skriv sammen, Samtaler, siste aktivitet, kvote | 4 |
| `samtaler-grupper-{laptop,iphone}-v1.png` | Hele bokprosjektet, gruppe fra kolonnen «Kapittel», gruppe laget av kjetil2 | 5 |
| `samtaler-ny-gruppe-{laptop,iphone}-v1.png` | Lag en mindre gruppe med valgte medlemmer | 5 |
| `logg-admin-laptop-v1.png` | Logg per deltaker for kjetil2: bare handling, tid, sted | 6 |
| `logg-egen-{laptop,iphone}-v1.png` | «Min logg» for deltakeren, med Be om sletting | 6 |
