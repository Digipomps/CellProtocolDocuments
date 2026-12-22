# G1-GUI-bilder: Informasjonssystemer som gruppeentitet

Rendret 2026-11-18 med den ekte web-rendereren i CellScaffold (`Public/js/skeleton-runtime.js`,
`porthole-webo.css`, `admin-skeleton.css`, CellScaffold `b95f156d`) via `skeleton/render.js`.
Skjelett-JSON og tilstander ligger i `skeleton/`. Bredder: laptop 1280, iPhone 390.

| Flate | Tilstand | Filer |
|---|---|---|
| Gruppeflaten (eiere) | v1, Kjetil alene, forslag om Petter som eier venter | `gruppe-forslag-{laptop,iphone}-v1.png` |
| Gruppeflaten (eiere) | v2, to eiere, tre aktive roller og én trukket | `gruppe-eier-fylt-{laptop,iphone}-v1.png` |
| Gi rolle | utfylt, student MasterHAVEN26 | `gi-rolle-{laptop,iphone}-v1.png` |
| Mine roller (medlem) | to gyldige roller | `min-rolle-gyldig-{laptop,iphone}-v1.png` |
| Mine roller (medlem) | studentrollen trukket | `min-rolle-trukket-{laptop,iphone}-v1.png` |

## Renderingserklæring: hva bildene ikke viser

- Alle keypaths under `group.*` og `myRole.*` er forslag. Ingen finnes i CellScaffold i dag.
- Binding (SwiftUI) er ikke rendret. Paritet mot Binding er en egen test (`test.gui.parity`).
- Godkjenning med passkey/Face ID er en systemdialog og vises ikke.
- Status-teksten i en rad har én farge (grønn) også for «trukket»; skjelettet kan ikke velge farge etter verdien uten en egen rad per tilstand. Implementeringen kan gi «trukket» en egen rad med rød farge.
- Mørke felt og nedtrekkslister er rendererens standard for `TextField`/`Picker` i `view-mode` (kjent fra tidligere PDD-er).
- Navnene «Sara Nilsen», «Ola Student» og «Testkonto 3» er fiktive testdata.

## v2 (iterasjon 6, rolle som node), rendret 2026-12-03

Grunnlag: `ROLLE-SOM-NODE.md` og Kjetils svar på spm. 6 til 11 (3.12.2026). Bare det iterasjon 6 krever er endret. v1-bildene og `render.js` står urørt.

| Flate | Tilstand | Filer |
|---|---|---|
| Gruppeflaten (eiere) | forslag om Petter som eier venter | `gruppe-forslag-{laptop,iphone}-v2.png` |
| Gruppeflaten (eiere) | to eiere, tre aktive roller og én trukket | `gruppe-eier-fylt-{laptop,iphone}-v2.png` |
| Gi rolle | utfylt, Student MasterHAVEN26 | `gi-rolle-{laptop,iphone}-v2.png` |
| Mine roller (medlem) | to gyldige roller | `min-rolle-gyldig-{laptop,iphone}-v2.png` |
| Mine roller (medlem) | rollen Student trukket | `min-rolle-trukket-{laptop,iphone}-v2.png` |

### Hva som er endret fra v1 til v2

- Roller vises med merkelapp fra rollekatalogen (Student, Forsker, Veileder, Eier), aldri med id. Det gjelder Utstedte roller, journalen, rollevalget i Gi rolle, forhåndsvisningen og Mine roller. «Forsker (researcher)» og «Veileder (supervisor)» er blitt «Forsker» og «Veileder». Eierrollen skrives «Eier» med stor forbokstav, som de andre merkelappene; «eier siden 18.11» og «som eier» er vanlig tekst, ikke merkelappen.
- Én lokalisert merkelapp per handlingsklasse (svar 11), samme ord overalt: «Gi eller trekke rolle» (`role.issue`, `role.revoke`) og «Endre policy eller eiere» (`policy.amend`). Eierskapsavtalen har derfor to rader, ikke tre som i v1. Teksten under malvalget viser til kravet for «Endre policy eller eiere». I Gi rolle står «Gi eller trekke rolle: én eier er nok».
- Malen heter «Én eier gir roller, alle endrer policy» (var «Roller: én eier · Styring: alle eiere»). Navnet er kort nok til å vises helt på 390 punkter. Kravene står i radene over valget.
- Det godkjenneren skal signere, er språknøytralt (meldingskode med id-er, svar 8). Flaten viser et sammendrag på godkjennerens språk med et kort fingeravtrykk: «Ref. 7f3a·c2.» i forslaget og «Ref. 2b9e·41.» i Gi rolle. Forslaget sier «Sammendraget hvelvet har laget, vist på norsk», og overskriften i Gi rolle er «Dette signerer gruppa, vist på norsk». «Policy v1 blir v2» erstatter pilen fra v1.
- Kravlinja i forslaget er «Krever alle eiere, det er bare deg nå. Ingen har godkjent ennå. Utløper 25.11.2026.» (var «Regel «styring» krever alle eiere. I v1 er det bare deg.»). Antallet er det policy v1 faktisk har: én eier.
- Journalen sier «Policy v2: Petter Nielsen får rollen «Eier», godkjent av Kjetil».
- Mine roller: titlene er bare merkelappen («Forsker», «Student»), og gruppa står i linja «Utstedt av Informasjonssystemer». Merknaden sier «trakk rollen «Student»» (var «trakk studentrollen»). Et sammensatt norsk ord eller «Forsker i Informasjonssystemer» kan ikke lages fra en merkelapp per språk.
- Id-ene i tilstandsfilene er uten mening (svar 7): roller `r-k3m9x2`, `r-p7q4d1`, `r-w2h8n5`, maler `t-a4c8e1` osv. De er eksempler; formatet og lengden bestemmes i G2. Ingen id vises på skjermen.

Endringer i selve skjelettet: `gruppe.v2.json` har ny tekst under malvalget, `gi-rolle.v2.json` har ny overskrift over forhåndsvisningen. `min-rolle.v2.json` er lik v1; bare tilstandene er endret. Alt annet er tilstandsdata.

### Slik er v2 rendret

`skeleton/render-files.js` leser `skeleton/<flate>.v2.json` og `skeleton/<flate>-tilstander.v2.json` og rendrer med samme side, CSS, bredder (1280 og 390, høyde 900) og deviceScaleFactor 2 som `render.js`. Kjøringen stopper hvis en sjekk feiler:

- `skeleton/sjekk.v2.json` lister tekst som må finnes og tekst som ikke får finnes, blant annet researcher, supervisor, Regel, styring, roles, governance, membership, medlemskap, de gamle handlingsnavnene, «ref » med liten forbokstav, pil, og et regulært uttrykk for id-er av typen `r-k3m9x2` og `t-a4c8e1`. Sjekken tar med valgt verdi i nedtrekkslister og felt.
- Synlig bredde: for hver nedtrekksliste og hvert felt måles teksten med elementets egen skrift og sammenlignes med plassen innenfor polstring og pil. Er teksten bredere, er den kuttet på skjermen, og kjøringen feiler. Sjekket med det gamle malnavnet: iPhone feiler (440 mot 276 px), laptop går.

```
cd skeleton
node render-files.js <CellScaffold> ../images . v2 gruppe gi-rolle min-rolle
```

Rendrer: CellScaffold `766a742c` (`claude/gruppeentitet-vertskobling`). Rendreren er CellScaffolds `skeleton-runtime.js` og CSS på en testside, ikke en kjørende CellScaffold- eller Porthole-server. Før v2 ble v1 rendret på nytt fra `*.v1.json` med både `b95f156d` og `766a742c`; alle ti v1-bildene ble piksellike med de godkjente. Samme kommando kjørt to ganger på `766a742c` gir piksellike v2-bilder (sjekket 3.12 med `cmp`).

Størrelse: v2-bildene av gruppeflaten er lavere enn v1 (én rad mindre i eierskapsavtalen). `gi-rolle-iphone-v2.png` er 780×1344 mot 780×1310, fordi fingeravtrykket gir forhåndsvisningen én linje til. Mine roller har samme størrelse som v1.

### Hva v2 ikke viser

- Alt i listen over for v1 gjelder fortsatt.
- Merkelapper vises bare på norsk (nb-NO). Engelsk (en-US) og plassholderen «ukjent rolle» med fingeravtrykk når en merkelapp mangler, er ikke rendret.
- Setningene rundt merkelappene («trakk rollen «Student»», «Rollen «Forsker» gitt til …») er norske meldinger. I implementeringen kommer de fra en meldingskode med merkelappen satt inn, ikke fra sammensatt tekst.
- Fingeravtrykkene er oppdiktet. Hvordan de regnes ut fra id-ene, bestemmes i G2.
- Oppslaget «hvor får jeg denne tilgangen, og hvem gir den» (svar 9) og medlemskapscellen for moderatorer (svar 10) har ingen flate ennå og er ikke tegnet.
