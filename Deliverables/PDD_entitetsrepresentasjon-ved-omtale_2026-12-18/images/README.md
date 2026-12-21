# Bilder til G1-GUI (v1, 2026-12-20)

Referansebilder: `<flate>-<tilstand>-v<n>.png`. Bare bilder Kjetil har godkjent i FORMAALSSPEC.md §3 teller. Ingen er godkjent ennå.

## Hvordan de er laget

Rendret med CellScaffolds egen web-renderer alene (ingen tjener), i Chromium med Playwright 1.55.1. Ingen piksel er tegnet for hånd.
Filene er hentet fra CellScaffold `6fd91a861fa1c9481ef874480443499ab90b83ed` (det som kjører på staging og i prod 2026-12-20):

| Fil | md5 |
|---|---|
| `Public/js/skeleton-runtime.js` | 4c1740515b17fa273d9f6a4864f9fa0b |
| `Public/js/haven-localization.js` | e424e58703fc8b1514a29bf9ab045259 |
| `Public/css/porthole-webo.css` | 2f97a7f0648b78c31772008f169cf8e6 |

Kjør: `python3 images/kilde/gen_skeleton.py <fanget bootstrap-json>` og så `WEB_SRC=<mappe med de tre filene> NODE_PATH=<node_modules med playwright> node images/kilde/render.js`.
Skjelett og tilstand ligger i `skeleton/`. `render-report.json` har feil (0), knapper og hva hver knapp sendte.

- **Samtalen** er ikke tegnet på nytt. Tittel, deltakerlinje, meldingsliste, skrivefelt, Send og tilkoblingslinje er elementene staging sendte til en teststudent 2026-12-20 for flaten Samtaler. Lagt til: forslag under skrivefeltet, typevalg, og to lister under en melding.
- **Posten** («Personer og grupper») er et nytt kandidatskjelett. Flaten finnes ikke i dag.
- Web er 960 px bredt med pekerutstyr, mobil er 390 px med berøring. Utseendet er HAVENs standard, slik staging viser det.

## Bildene

| Bilde | Viser | Formål |
|---|---|---|
| `omtale-velg-web-v1.png`, `-app-` | Brukeren har skrevet @. Deltakerne står som valg. | eksplisitt-omtale |
| `omtale-ny-web-v1.png`, `-app-` | @Sintef er ikke en deltaker. Brukeren velger person, gruppe, organisasjon eller selskap. | person-eller-gruppe |
| `omtale-sendt-web-v1.png`, `-app-` | Meldingen er sendt. Under den står hva som ble lagret hos den som nevnte, med «Åpne posten». | post-hos-hver, eier-ser-og-retter |
| `lagre-web-v1.png`, `-app-` | En annen deltaker ser omtalen og får spørsmålet «Vil du lagre posten hos deg?» med ja og nei. | post-hos-hver |
| `entitet-post-web-v1.png`, `-app-` | Lista over lagrede, og én åpen post med navn, type, hvor og når nevnt, «Lagre endring» og «Slett posten». | eier-ser-og-retter |
| `entitet-tom-web-v1.png`, `-app-` | Ingen er lagret ennå. | eier-ser-og-retter |

## Det bildene tar bort eller ikke kan vise

- Tatt bort fra samtalen for å vise omtalen: trådlista til venstre, «Inviter én gjest personlig», Palazzo-knappen, gruppelenken og «Finn et tidspunkt sammen». De blir stående i den ekte flaten.
- Portholes topplinje og Butler-knappen er vertens, ikke skjelettets, og er ikke med. Butler-tilgangen på flaten endres ikke.
- Rendereren kan ikke farge eller lenke @navn inne i meldingsteksten. Navnet står som vanlig tekst, og det som ble lagret står på egne linjer under meldingen.
- Rendereren kan ikke vise en nedtrekksliste ved markøren. Forslagene står i et felt under skrivefeltet.
- Rendereren kan ikke markere hvilken typeknapp som er valgt. Posten skriver derfor typen som tekst («Type: gruppe, organisasjon») over knappene.
- En knapp i en listerad må ha en fast `label` i skjelettet; teksten kommer fra `labelKeypath`.
- Fire typeknapper i én rad ble klippet på 390 px. De står derfor to og to.
- Tegngrenser, feiltilstand (lagring feilet) og dokumentflaten er ikke tegnet. Dokument er utenfor denne skiven.

## Funn som endrer forutsetningen (målt 2026-12-20 på staging 6fd91a86)

En teststudent kan ikke åpne Entity Studio. Flaten svarer: «Kunne ikke åpne «Entity Studio»: kildecellene entityStudio er ikke tilgjengelige i dette miljøet for identiteten din.» Entity Studio er i dag en demoflate med faste poster og knapper som «Nullstill demo».
Formålet `eier-ser-og-retter` sier at eieren retter og sletter «i Entity Studio». Bildene viser derfor en egen, liten flate, «Personer og grupper», som åpnes fra meldingen.

**Spørsmål til Kjetil:** skal studentene se og rette postene i en egen flate «Personer og grupper» (forslaget, vist i bildene), eller skal Entity Studio åpnes for studentkontoer og få posten der?
Første valg gir en flate bare for dette og lar Entity Studio være. Andre valg krever at Entity Studio ryddes for demoinnhold og får tilgang for vanlige kontoer før noe kan prøves.

## Håndgrep, talt fra bildene

- Nevne en deltaker: 2 (skriv @, trykk navnet).
- Nevne en som ikke er deltaker: 3 (skriv @navn, trykk type, send). Det er ett mer enn §3 sa.
- Lagre hos en annen deltaker: 1 per navn (ja), eller nei.
- Rette eller slette: 2 fra meldingen («Åpne posten», så «Lagre endring» eller «Slett posten»).
