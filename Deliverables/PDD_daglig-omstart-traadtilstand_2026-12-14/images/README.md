# Bilder til G1-GUI (v1, 2026-12-14)

Referansebilder: `<flate>-<tilstand>-v<n>.png`. Bare bilder Kjetil har godkjent i FORMAALSSPEC.md §3 teller.
Kjetil godkjente alle fem bildene (v1) 14.12.2026 ca. 13:05Z, og valgte plasseringen «Under Jobber». Alle id-er, tider, titler og tall i bildene er **eksempler** og er merket slik i bildet. Ingen tråd er fønikset.

## Utviklerbenken: rendret med web-rendereren alene

| Bilde | Tilstand | Data |
|---|---|---|
| `utviklerbenk-tom-v1.png` | ingen tråder registrert | `../skeleton/state-utviklerbenk-tom.json` |
| `utviklerbenk-fylt-v1.png` | 2 registrert: 1 overtatt i annen modell, 1 utsatt med grunnen «mangler siste endring» | `../skeleton/state-utviklerbenk-fylt.json` |
| `utviklerbenk-ukjent-v1.png` | som fylt, pluss én kilde (sky og Cowork) med «ukjent dekning» | `../skeleton/state-utviklerbenk-ukjent.json` |

Hvordan: `gen_skeleton.py` skriver kandidat-skjelettet `../skeleton/foniks-utviklerbenk.cellconfiguration.json` og de tre tilstandsfilene. `render.js` laster skjelettet i CellScaffolds egen web-renderer i installert Google Chrome (Playwright 1.55.1, `channel: 'chrome'`), 1500 px bredt, lyst tema, og tar bilde av `#porthole-skeleton-root`. Ingen server, ingen celle, ingen piksel tegnet for hånd. `render-report.json` har 0 feil, 0 ukjente elementer og 0 px vannrett overløp for alle tre.

Filene rendereren ble kjørt med:

| Fil | Fra | md5 |
|---|---|---|
| `Public/js/skeleton-runtime.js` | CellScaffold `origin/main` a09c8e24 | c67415883d06828660eaa921317d8a98 |
| `Public/css/porthole-webo.css` | CellScaffold `origin/main` a09c8e24 | f34b29e9b375030c69cfa259367cf24a |
| `Public/js/haven-localization.js` | CellScaffold `origin/main` a09c8e24 | e424e58703fc8b1514a29bf9ab045259 |
| `Public/css/developer-workbench.css` | gren `claude/jobbkort-20261202` 0996e83dd | fa01974ba82697a03525555b0af86528 |

Temaet er hentet fra jobbkort-grenen fordi stilrollene for «Jobber → Agenter» (`job-agent-*`) ikke finnes på main. Bildet viser altså lista slik den blir **etter** at jobbkort-grenen er landet.

Lista er en tredje visning under «Vis» i fanen Jobber (Jobber, Agenter, Føniks), ikke en ny flate. Radene har samme oppbygning og de samme stilrollene som `JobbkortWorkbenchConfiguration.agentRow()` på grenen: fire kolonner, statusprikk, knapp med etikett fra raden og merkelapp under. Ingen ny stilrolle og ingen ny CSS.

Hver rad viser: gammel og ny tråd (kort id) i knappen, modell før og etter i merkelappen, formål, status (med grunn når tråden er utsatt) og tid. Høyre kolonne viser den valgte tråden, «Åpne overleveringen» og Butler-knappen.

Brukte elementer: VStack, HStack, Section, Tabs, Grid, List, Text, Button, Spacer.

### Hva knappene sender (målt i samme kjøring, `render-report.json` → `behaviour`)

| Knapp | keypath | payload |
|---|---|---|
| raden (gammel → ny) | `jobGrant.jobGrant.foniks.select` | `{"foniksId": …}` |
| Åpne overleveringen | `jobGrant.jobGrant.foniks.handover.open` | `{"foniksId": …}` |
| Vis kilde | `jobGrant.jobGrant.foniks.source` | `{"foniksId": …}` |
| Jobber / Agenter / Føniks | `jobGrant.jobGrant.mode.set` | `{"mode": "foniks"}` |
| 🛎️ Butler | `addConfiguration` | `{"configurationLookup": {"name": "Butler", "sourceCellEndpoint": "cell:///Butler"}}` |

De tre `foniks.*`-handlingene og feltene `foniksRows` og `selectedFoniksRows` finnes ikke i noen celle. De er formen cellen må levere. Butler-knappen har samme form som `DeveloperWorkbenchConfiguration.butlerButton()` på grenen; navn og endepunkt i bildet er satt inn for hånd og må leses fra `WorkbenchHelperContract` ved implementering.

### Hva dagens renderer ikke kan, og hva bildet derfor ikke viser

1. **Ingen tabell.** Kolonnene er et CSS-rutenett fra temaet (`job-agent-row`), ikke et skjelettelement. Uten temaet fra jobbkort-grenen står cellene i raden etter hverandre uten kolonner.
2. **Fire kolonner, ikke sju.** Gammel og ny tråd deler én celle, og modell før og etter står som merkelapp under. Egne kolonner for hver krever ny CSS.
3. **Statusteksten kuttes etter to linjer** (`job-agent-waiting`). «Utsatt · mangler siste endring» får plass ved 1500 px. Smalere vindu er ikke rendret; hele grunnen må da leses i høyre kolonne.
4. **Fargen på prikken er eneste fargekode for status.** Det finnes tre prikker (aktiv, venter, avsluttet). «Utsatt» og «ukjent dekning» bruker samme gule prikk.
5. **Etterfølgerens svar ved siden av fasit** (§3) vises bare som én linje i høyre kolonne. To tekster side om side i et kort er ikke prøvd.
6. **Ingen dialog.** Overleveringen kan ikke åpnes i et vindu over lista; den må vises i høyre kolonne eller som egen flate. Bildet viser bare knappen.
7. **Tom seksjon skjules ikke av seg selv.** Derfor ligger «Kilder uten kjent dekning» og «Avsluttet siste 7 dager» i lister med én rad som cellen kan tømme.

### Hva bildet tar bort eller forenkler

- Bare fanen Jobber har innhold. De seks andre fanene er tomme i kandidat-skjelettet.
- Venstre kolonne har to eksempeljobber og ingen jobbstatus-merker. Teksten «Skriv en ny jobb under «Ny»» og tom-meldingen for jobblista er utelatt.
- «Avsluttet siste 7 dager» (grå rader) er i skjelettet, men ingen tilstand viser den.
- Mobilbredde (390 px) er ikke rendret.
- Hjelperen («✨ Hjelper») i høyre kolonne vises ikke i Føniks-visningen, slik den heller ikke vises i Agenter-visningen.
- «Bestill etterfølger i en annen modell» er ikke med. Det er utenfor første skive (§1b).

## Adminvinduet i HAVEN Agent: MOCKUP, ikke rendring

| Bilde | Tilstand |
|---|---|
| `admin-fylt-v1.png` | 2 registrert: 1 overtatt, 1 utsatt |
| `admin-ikke-koblet-v1.png` | journalen kan ikke leses |

Dette er **håndtegnet HTML** (`admin-mockup.html`, bilde tatt med `shot-admin.js` i Google Chrome). Det er ikke SwiftUI og ikke et skjermbilde av menyappen. Ingen kode er kjørt fra HavenAgentD.

Tegnet etter `Sources/HavenAgentMenu/AdminWindow.swift` og `HavenAgentMenuApp.swift:46` ved HavenAgentD a02b1d8: vindu 940 × 600, sidefelt 240 px med AGENT (Trenger deg, Post, Køer), KILDER og UTENFOR APPEN, innhold til høyre med 20 px marg, kort som `GroupBox`, valgt kort med blå ramme, knapper som `.bordered`.

Nytt i mockupen, finnes ikke i dag:
- siden «Føniks» i sidefeltet, med tall for utsatte tråder (tallet 1 er eksempel);
- **Butler-knappen øverst til høyre. Adminvinduet har ingen inngang til Butleren i dag** (ingen treff på «butler» i `Sources/HavenAgentMenu` ved a02b1d8). Hvordan knappen åpner Butleren (HAVEN-appen eller Scaffold) avgjøres i G2;
- «Åpne overleveringen» på den valgte raden.

Avvik fra ekte SwiftUI som må ventes: skrift, ikoner (mockupen bruker tegn, ikke SF Symbols), linjehøyder og knappestil. Innholdet i sidefeltet under KILDER og statuslinja er plassholdere merket «eksempel». Tilstandene «tom» og «ukjent dekning» er ikke tegnet for adminvinduet.

## Spørsmål bildene stiller

Spørsmål 1 ble stilt og besvart ved G1-GUI: «Under Jobber». Spørsmål 2 og 3 ble ikke stilt som egne valg; bildene er godkjent slik de står.

1. Skal Føniks være en tredje visning under «Vis» i Jobber (som i bildet), eller en egen rad under Oppgaver slik Astra foreslo (M4 punkt 1)?
2. Holder fire kolonner med gammel → ny i én celle, eller vil du ha egne kolonner (krever ny CSS)?
3. Skal «ukjent dekning» stå i egen seksjon under trådene (som i bildet), slik at den ikke teller med i «registrert»?
