# G1-GUI-bilder — Min Palazzo speiler meg, og Sicilia kan fordypes

Rendret 2026-12-14 med **Palazzos egen tegner for /visitt** (`Public/js/palazzo-visitt.js`) og Palazzo-temaet
(`palazzo-communale.css`, `palazzo-visitt.css`, `palazzo-butler-panel.css`) fra PalazzoScaffold `origin/main` 7ddebdb,
i Chrome via Playwright, uten server: `/visitt/flate` er byttet ut med tilstandsfilene i `kilde/flater/`.
md5 for filene: `kilde/md5-pz-7ddebdb.txt`. Gjenta: `python3 kilde/lag_flater.py` og
`WEB_SRC=<mappe med Public-filene> NODE_PATH=<playwright> node kilde/render.cjs`. Skjelettene ligger i `../skeleton/`.

Hvert bilde finnes i to bredder: `-mobil-` (400 px) og `-skjerm-` (1024 px).

| Bilde | Viser |
|---|---|
| `innstillinger-tom` | Ny gjest uten innstillinger: én kort linje der listene ellers er, nivå «ikke satt» med tre valg |
| `innstillinger-fylt` | Eksempelgjest: liker vin, etna, pistasj; unngår fritert; maten «nytt for meg», vinen «kan det grunnleggende». Hver nivårad viser bare de to andre nivåene som knapper |
| `sicilia-standard` | «Fra Sicilia» uten innstillinger: dagens tekst og rekkefølge |
| `sicilia-tilpasset` | Samme gjest: artikler med treff først, «Passer fordi du liker …», 2 artikler skjult (arancini, cannoli: fritert) med «Vis dem likevel». Rekkefølge og antall er regnet av `lag_flater.py` fra husets ekte åtte artikler |
| `artikkel-fordypning` | Etna-vin for en som kan det grunnleggende om vin: husets tekst, så «Mer om dette» med to utdrag og kreditering |
| `artikkel-vis-mer` | Granita for en som har sagt at maten er ny: knappen «Jeg kan dette, vis mer» |
| `samtykke-foerste-gang` (iterasjon 2) | Forespørselen gjesten får første gang hun knytter seg til Palazzo: tre ting huset vil lese, vilkåret, og de tre eksisterende valgene. Rendret med /visitt-tegneren; i drift er det samme skjelett en modal, og tegneren kan ikke vise modal |
| `delt-med-palazzo-innstillinger` (iterasjon 2) | «Delt med Palazzo» med en rad for innstillingene, vilkåret og «Trekk tilbake». Datoen er eksempel |
| `artikkel-ingen-treff` | Pasta con le sarde når kildesamlingen ikke har noe: «Palazzo har ikke mer om dette ennå.» (Dette bildet antar at maten er satt til «Vil ha detaljer», ikke samme gjest som de andre.) |

## Knapper og handlinger målt i kjøringen

| Bilde (mobil) | Knapper | Tekster | Handling sendt ved første trykk | Sidefeil |
|---|---|---|---|---|
| `innstillinger-tom-mobil-v1.png` | 13 | Legg til, Nytt for meg, Kan det grunnleggende, Vil ha detaljer, Nytt for meg, Kan det grunnleggende, Vil ha detaljer, Nytt for meg, Kan det grunnleggende, Vil ha detaljer, Nytt for meg, Kan det grunnleggende, Vil ha detaljer | – | 0 |
| `innstillinger-fylt-mobil-v1.png` | 18 | Flytt til «unngå», Fjern, Flytt til «unngå», Fjern, Flytt til «unngå», Fjern, Legg til, Fjern, Nytt for meg, Kan det grunnleggende, Vil ha detaljer, Sett: Kan det grunnleggende, Sett: Vil ha detaljer, Sett: Nytt for meg, Sett: Vil ha detaljer, Nytt for meg, Kan det grunnleggende, Vil ha detaljer | `a:entity.settings.interest.toAvoid` | 0 |
| `sicilia-standard-mobil-v1.png` | 8 | Åpne, Åpne, Åpne, Åpne, Åpne, Åpne, Åpne, Åpne | `a:guest.article.open` | 0 |
| `sicilia-tilpasset-mobil-v1.png` | 7 | Vis dem likevel, Åpne, Åpne, Åpne, Åpne, Åpne, Åpne | `a:guest.sicilia.showHidden` | 0 |
| `artikkel-fordypning-mobil-v1.png` | 3 | Vil smake, Lagre, Ikke for meg | `a:entity.article.react.wantToTaste` | 0 |
| `artikkel-vis-mer-mobil-v1.png` | 4 | Jeg kan dette, vis mer, Vil smake, Lagre, Ikke for meg | `a:entity.settings.level.grunnleggendeFraArtikkel` | 0 |
| `artikkel-ingen-treff-mobil-v1.png` | 3 | Vil smake, Lagre, Ikke for meg | `a:entity.article.react.wantToTaste` | 0 |

Handlingsnavnene (`entity.settings.*`, `guest.sicilia.*`) er forslag; endelige keypaths settes i PLAN (G2) mot `PalazzoEntityCell` og gjestecellen.

## RENDERINGSERKLÆRING

Det dagens /visitt-tegner ikke kan, og hva bildene gjør med det:

- **Overskrifter og tekststiler:** tegneren lager hver `Text` som et vanlig avsnitt og ser bort fra `fontStyle`/`fontWeight`. Derfor er artikkeltittel, «Du liker» og «Mer om dette» like store som brødteksten. Bildene viser det slik det blir. Å få stiler på /visitt er arbeid i Palazzo-skeleton-PDD-en (`PDD_palazzo-communale-skeleton_2026-12-11`), ikke i denne.
- **Lenker:** tegneren kan bare lage lenke for taxi-knappen. Kildeadressen vises derfor som tekst, ikke klikkbar. Klikkbar kilde er ikke med i denne skiven.
- **Knappetekst på tekstfelt:** i dag står det alltid «Oppdater utkast». Bildene er rendret med en endring på én linje (`kilde/tegner-submitlabel.patch`): tegneren bruker `submitLabel` fra feltet, her «Legg til». Den endringen er en del av skiven.
- **Valgt nivå:** tegneren kan ikke merke en valgt knapp. Nivået står i teksten («Vinen: Kan det grunnleggende»), og cellen viser bare de to andre som knapper (`rowSkeletons` per rad, som tegneren støtter).
- **Utdragene er eksempeltekst**, merket «[Eksempeltekst, ikke hentet]» i bildet, og hentedatoen er `<dato>`. Ekte utdrag hentes ordrett fra kildene i `../contract/kilder-sicilia.json` når lisensen er bekreftet.
- **Butler:** inngangen «Min Butler» skjules av `palazzo-guest-entry.js` når siden ikke er koblet til HAVEN, derfor synes den ikke i bildene. Den er uendret.

Motstykket ved G3 tas på staging som syntetisk testpar, i samme to bredder, med Playwright mot `/visitt`.
