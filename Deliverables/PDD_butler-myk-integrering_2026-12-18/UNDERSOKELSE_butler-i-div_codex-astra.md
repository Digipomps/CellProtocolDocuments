# Undersøkelse – trygg innbygging av Butler i en div på eksterne nettsteder

**Dato:** 18. desember 2026  
**Grunnlag:** G1-godkjent formålsspesifikasjon for myk integrering, CellScaffold `origin/main` på `adfa4a4e721fc892081503c1236f258f132ab69d`, offentlige HTTP-svar og nettleserdokumentasjon.  
**Status:** Undersøkelsen er gjennomført. Arkitekturen som anbefales, er ikke implementert eller testet.

## 1. Konklusjon og anbefaling

**Ja, Butler kan bygges inn i en div på en annen nettside uten at nettsidens JavaScript får tilgang til personens Butler-samtale eller autorisasjon.**

Jeg anbefaler at vertssiden holder ett lite JavaScript-objekt per Butler-panel. Objektet styrer hvordan panelet vises og kan tilby valgt sideinnhold til Butler. Selve Butler-klienten kjører i en iframe fra en egen HAVEN-kontrollert opprinnelse.

Dette gir følgende ansvarsdeling.

| Vertssiden får | HAVEN beholder |
|---|---|
| Åpne og lukke panelet | Innlogging og samtykke |
| Velge visningstema | Personens identitet |
| Bestemme plassering og størrelse | Tilgangstoken og eventuelle kryptografiske nøkler |
| Tilby valgt tekst til personen | Utkast, samtalehistorikk og Butler-svar |
| Motta enkle visningshendelser | Sending, handlinger og tilgangskontroll |

**Den viktigste endringen fra G1 er hvem som mottar tilgangen etter innlogging.** Innloggingsvinduet skal kommunisere direkte med Butler-rammen. Vertssiden skal aldri motta tilgangen.

Det er mulig å beholde brukeropplevelsen fra G1, inkludert ett script-element, én div, innloggingsvindu på HAVEN og bruk av Butler uten å forlate nettstedet.

Det er også mulig å gjøre dette uten tredjepartskapsler.

### Anbefalt arkitektur

```text
https://librarian.haven.nexus
┌────────────────────────────────────────────────────────────┐
│ Eksisterende nettside                                      │
│                                                            │
│  Lite JavaScript-objekt                                    │
│  open · close · setTheme · offerSelection                  │
│                 │                                          │
│                 │ MessageChannel                           │
│                 ▼                                          │
│  <div>                                                     │
│  ┌──────────────────────────────────────────────────────┐  │
│  │ iframe fra https://butler.digipomps.org              │  │
│  │                                                      │  │
│  │  Butler-klient og Skeleton-renderer                   │  │
│  │  Privat samtale og utkast                            │  │
│  │  Kortlivet tilgang og nøkkel i minnet                │  │
│  │                                                      │  │
│  └──────────────┬───────────────────────┬───────────────┘  │
│  </div>         │                       │                  │
└─────────────────┼───────────────────────┼──────────────────┘
                  │                       │
          Eget innloggingsvindu       Autoriserte API-kall
          postMessage direkte         og hendelser
                  │                       │
                  ▼                       ▼
       haven.digipomps.org        butler.digipomps.org
       Innlogging og samtykke     Avgrenset Butler-API
                                          │
                                          ▼
                                   HAVEN / CellScaffold
                                   Personens egen Butler
```

`butler.digipomps.org` er et forslag til ny opprinnelse. Jeg har ikke forutsatt at den er opprettet.

---

## 2. Hva undersøkelsen bygger på

Jeg har lest den godkjente spesifikasjonen i

`/Users/kjetil/Build/Digipomps/HAVEN/_worktrees/cpd-butler-myk/Deliverables/PDD_butler-myk-integrering_2026-12-18/FORMAALSSPEC.md`

Særlig relevante er linje 30–45 om formål og mekanisme, linje 181 om fravær av polling og linje 200–208 om levetid, godkjenning og G1.

Jeg har undersøkt koden direkte fra den angitte Git-revisjonen. Det er vesentlig fordi arbeidskopiens `HEAD` var `dee5d8445`, mens `origin/main` faktisk pekte på den etterspurte `adfa4a4e7`.

I rapporten skiller jeg mellom følgende.

- **Observert** er forhold jeg har lest i koden eller målt i offentlige HTTP-svar.
- **Vurdering** er sikkerhetsmessige konsekvenser av disse funnene og nettlesernes dokumenterte virkemåte.
- **Forslag** er anbefalt ny oppførsel.

Jeg har ikke kjørt bygg, funksjonstester, Playwright eller innloggede produksjonsprøver.

## 3. Hva dagens løsning faktisk gjør

### 3.1 Butler kjører i vertssidens JavaScript-miljø

**Observert.**

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Public/js/butler-widget.js`

| Linjer | Oppførsel |
|---|---|
| 3–12 | En lukking opprettes. Skriptets opprinnelse bestemmer hvor HAVEN-ressursene hentes. Eksterne kall bruker `credentials: 'include'`. |
| 22–51 | Brukergrensesnittet opprettes direkte i vertssidens dokument. |
| 53–67 | Eier, samtaletilstand og utkast holdes i variabler. Utkast lagres også i `sessionStorage` med eier-ID i nøkkelen. |
| 75–83 | Butler-data og utkast gis til rendereren. |
| 207–250 | Porthole kan lastes inn i panelet. Dokumentidentifikatoren legges i det globale objektet `HAVEN_PORTHOLE_MOUNT`. |
| 404–414 | API-kall utføres med vertssidens `fetch`. |
| 415–438 | Eksisterende global `HavenSkeletonRuntime` gjenbrukes dersom den finnes. |
| 439–455 | Rendereren håndterer blant annet sending, valg, hjelpere og åpning av flater. Visningsvalg lagres i `localStorage`. |
| 480–503 | Utkast sendes til Butler. Svaret kan også føre til åpning av Porthole. |
| 505–546 | Globale metoder og hendelser styrer panelet, inkludert `openPorthole`, `refresh` og `observeHostIdentity`. |

**Vurdering.** Dagens løsning har allerede en fornuftig innkapsling mot utilsiktet bruk av interne variabler. Den gir ikke en sikkerhetsgrense mot andre skript på samme nettside.

Et særlig viktig funn er at et skript på vertssiden kan etablere sin egen `HavenSkeletonRuntime` før Butler lastes. Dagens widget kan da gi denne rendereren private data direkte.

Et annet skript trenger heller ikke finne tilgangstokenet for å lese samtalen. Det kan lese dokumentet eller utkastene i `sessionStorage`.

At JavaScript-filen hentes fra HAVEN, endrer ikke opprinnelsen til dokumentet der den kjører. Se [MDNs dokumentasjon av same-origin policy](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Same-origin_policy).

### 3.2 Dagens autentisering gir bredere myndighet enn et eksternt panel trenger

**Observert.**

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Controllers/VaporJWTAuth.swift`

- Linje 309–325 returnerer tilgangstoken og refresh-token i autentiseringssvaret.
- Linje 351–363 setter tilgangskapselen med `HttpOnly`, `SameSite=Lax` og betinget `Secure`.
- Linje 379–391 setter refresh-kapselen med `HttpOnly`, `SameSite=Strict` og stien `/auth`.

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Services/JWTAccessAuthenticator.swift`

Linje 10–27 viser at autentiseringen godtar et eksisterende autentisert brukerobjekt, ellers Bearer-token eller tilgangskapselen. En gyldig JWT knyttes til en ordinær `FidoUser` og autentisert HAVEN-innlogging.

**Vurdering.** Det ordinære HAVEN-tokenet skal aldri gis til en ekstern integrasjon. Det er heller ikke tilstrekkelig å forkorte levetiden på det samme tokenet.

Den eksterne Butler-klienten trenger en separat tilgangstype med en egen autentiseringsvei og eksplisitt avgrensede rettigheter.

### 3.3 Hva Butlers API gir tilgang til

**Observert.**

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Controllers/ButlerWidgetRoutes.swift`

| Rute | Linjer | Dagens kontroll og effekt |
|---|---:|---|
| `GET /butler/api/state` | 18–28 | Krever autentisert `FidoUser` og henter personlig Butler-tilstand. |
| `POST /butler/api/submit` | 29–45 | Kontrollerer autentisering, forespørselstype og eier-ID. Sender utkast til `butler.submit`. |
| `POST /butler/api/action` | 46–60 | Kontrollerer eier-ID og tillater `openHelper` og `askConcierge`. |
| Felles POST-kontroll | 62–73 | Krever JSON og `X-HAVEN-Butler: 1`. Godtar blant annet godkjente `same-site`-kall, men avviser `cross-site`. |
| Svar | 79–83 | JSON med `Cache-Control: private, no-store`. |

Det siste punktet om POST-kontrollen er viktig. En ny ekstern opprinnelse i CORS-listen og støtte for Bearer vil alene ikke få dagens POST-ruter til å virke fra et annet nettsted.

Det som faktisk finnes i Butler-tilstanden, fremgår av

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Cells/PersonalCopilot/PersonalCopilotCloudStore.swift`

Linje 5768–5782 returnerer blant annet følgende.

- Eierens identifikator.
- Inntil 30 meldinger fra den private Butler-dialogen.
- Formålskontekst og formålstekst.
- Presentasjonsvalg som også kan fortelle noe om personens aktivitet.

Linje 5800–5827 viser at et innsendt utkast analyseres gjennom den private Butler-flyten, og at resultatet igjen inneholder Butler-tilstand og ytterligere opplysninger.

**Konsekvensen er at et ubeskyttet panel kan eksponere allerede eksisterende personlige opplysninger straks det åpnes.** Risikoen gjelder mer enn teksten personen skriver på det eksterne nettstedet.

### 3.4 Andre Butler-ruter må holdes utenfor

Det finnes flere Butler-API-er enn widgetens tre ruter.

| Kilde | Observert |
|---|---|
| `/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Controllers/VaporButler.swift:14–31` | Separate native ruter for blant annet tilbud, utføring, status og godkjenning av deling. |
| `/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Support/NativeButlerAuthentication.swift:36–92` | Signert bevis, engangsverdi, eksakt rute og binding til forespørselens innhold. Ordinær kapsel eller Bearer alene er utilstrekkelig. |
| `/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Controllers/VaporButlerProviderConfiguration.swift:15–37` | Native administrasjon av modellleverandører og egne nøkler. |
| `/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Controllers/VaporNativeButlerPayment.swift:17–32` | Native betalingsruter med egen autentisering. |
| `/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Controllers/VaporButlerWebTopUp.swift:19–28` | Egen nettbasert betalingsinngang med sesjons- eller JWT-autentisering. |

**Anbefaling.** Ingen tilgang kan beskrives sikkert som «alle ruter under `/butler/api/`». Bruk en eksplisitt liste over tillatte operasjoner. De native sikkerhetskontrollene skal bestå uendret.

### 3.5 Dagens opprinnelsesliste har flere funksjoner

**Observert.**

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Controllers/ButlerPanelOriginPolicy.swift`

- Linje 14–24 omfatter widgetens API, konfigurasjon, Porthole-dokument, bootstrap, handlinger, mediehandlinger, revisjonsinformasjon og stilark.
- Linje 29–48 leser eksakte opprinnelser fra `HAVEN_BUTLER_PANEL_ORIGINS`.
- Linje 51–65 matcher opprinnelse og sti. Tillatte forespørselshoder omfatter ikke `Authorization`.
- Linje 67–84 setter tillatt opprinnelse, tillater credentials, eksponerer `sessionId` og setter `Vary: Origin`.

I tillegg brukes listen til å finne en Palazzo-adresse i

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Cells/PersonalCopilot/PersonalCopilotCloudStore.swift:21109–21114`

**Vurdering.** Å legge alle fremtidige eksterne nettsteder inn i denne listen vil utvide en eksisterende tillitsrelasjon som omfatter mer enn den nye integrasjonen trenger.

Jeg anbefaler en egen liste for innbygging, med samme krav om eksakte HTTPS-opprinnelser og Kjetils godkjenning.

### 3.6 `min-butler.html`, CSP og X-Frame-Options

**Observert i koden.**

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/routes.swift:200–204`

Den gamle adressen til Min Butler omdirigerer til `/browserhead/webo#min-butler`. Den er ikke en selvstendig Butler-side som kan gjenbrukes direkte i en iframe.

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Controllers/VaporBrowserhead.swift:126–134,210,371–379`

Porthole har autentiseringskontroll og egne hoder for dokumentidentitet og mellomlagring. Linje 57–63 setter en streng CSP med `frame-ancestors 'none'` og `X-Frame-Options: DENY` på en særskilt feilside.

**Målt offentlig 18.12.2026 kl. 12.11 UTC**, med HTTP HEAD uten innlogging.

| Adresse | Svar | X-Frame-Options | CSP-hode observert |
|---|---:|---|---|
| `https://haven.digipomps.org/min-butler.html` | 303 | `DENY` | Nei |
| `https://haven.digipomps.org/browserhead/webo` | 303 | `DENY` | Nei |
| `https://haven.digipomps.org/` | 200 | `DENY` | Nei |
| `https://haven.digipomps.org/login` | 200 | `DENY` | Nei |
| `https://haven.digipomps.org/js/butler-widget.js` | 200 | `DENY` | Nei |
| `https://haven.digipomps.org/butler/api/state` | 401 | `DENY` | Nei |
| `https://librarian.haven.nexus/Hologramrom/` | 200 | Ikke observert | Nei |

For Butler-API-et målte jeg også følgende forskjell.

| Sendt `Origin` | CORS-svar |
|---|---|
| `https://librarian.haven.nexus` | Ingen tillatende CORS-hoder observert |
| `https://palazzo.digipomps.org` | Eksakt tillatt opprinnelse, credentials tillatt og `sessionId` eksponert |

Dette bekrefter forskjellen mellom de to opprinnelsene i de målte svarene. Det beviser ikke hvilke andre opprinnelser som eventuelt er konfigurert.

Jeg har heller ikke verifisert sikkerhetshodene på det ferdig innloggede Porthole-dokumentet eller hvilken del av infrastrukturen som setter alle de målte hodene.

---

## 4. Trusselmodell

Jeg legger til grunn at et godkjent nettsted kan inneholde et kompromittert skript. Godkjenning av nettstedet er derfor en nødvendig adgangskontroll, men utilstrekkelig som eneste beskyttelse.

Et nettsted kan eksempelvis bruke analyseverktøy, annonsekode, samtykkeløsninger, redigeringsverktøy og eksterne JavaScript-biblioteker som HAVEN ikke kontrollerer.

### 4.1 Hva de forskjellige motpartene kan gjøre

| Motpart | Mot tilgangen | Mot samtalen og dataene | Mot handlinger |
|---|---|---|---|
| Vertssidens egen JavaScript-kode | Avlytte innlogging og nettverkskall dersom Butler kjører i samme dokument | Lese DOM, utkast, lagring og rendererdata | Aktivere knapper, endre innhold og kalle tilgjengelige funksjoner |
| Tredjepartsskript på vertssiden | I praksis de samme mulighetene når skriptet kjører i vertssidens dokument | Samle inn privat tekst og identifikatorer | Utføre handlinger med vertssidens tilgjengelige myndighet |
| XSS på et godkjent nettsted | Kan opptre som legitim vert overfor meldingskanalen | Kan manipulere innhold som tilbys Butler | Kan forsøke å lure personen til å godkjenne noe |
| Annen opprinnelse eller fane | Kan forsøke falske meldinger, gjenbruk av kode og innbygging | Begrenses av nettleserens opprinnelseskontroll | Kan forsøke å starte falske autorisasjonsforløp |
| Nettleserutvidelse med tilstrekkelige rettigheter | Kan få tilgang i HAVEN-rammen eller innloggingsvinduet | Kan lese eller endre innhold der den har tillatelse | Kan manipulere brukergrensesnitt og handlinger |
| XSS i selve Butler-rammen | Kan misbruke en aktiv tilgang og eventuelt stjele den | Kan lese hele den tilgjengelige samtalen | Kan utføre alle operasjoner den aktive tilgangen tillater |
| Angriper med et kopiert Bearer-token | Kan bruke det utenfor nettleseren så lenge serveren godtar det | Kan hente data innenfor tilgangens omfang | Kan kalle tillatte operasjoner uten personens tilstedeværelse |

Nettleserutvidelser kan gis adgang til flere rammer på sider der de har nødvendige rettigheter. Se [Chromes dokumentasjon av content scripts](https://developer.chrome.com/docs/extensions/develop/concepts/content-scripts).

### 4.2 Hva en separat iframe løser

Med anbefalt arkitektur kan vertssiden fortsatt gjøre følgende.

- Skjule, flytte, fjerne eller erstatte Butler-panelet.
- Endre størrelsen på rammen.
- Sende vilkårlige meldinger på den tillatte vertskanalen.
- Presentere falskt sideinnhold.
- Forsøke å få personen til å klikke på noe annet enn vedkommende tror.

En ordinær nettside skal derimot ikke kunne lese den ekte Butler-rammens DOM, JavaScript-variabler, utkast, API-svar eller tilgangstoken.

Det er en vesentlig forbedring av både konfidensialitet og tilgangskontroll.

### 4.3 De viktigste gjenværende risikoene

**Clickjacking.** En ondsinnet vert kan legge en nesten usynlig ekte Butler-ramme over annet innhold. Personen kan dermed utløse et ekte klikk i Butler uten å forstå hva vedkommende klikker på.

**Falskt Butler-panel.** Vertssiden kan tegne et panel som ser identisk ut med Butler, og be personen skrive private opplysninger.

**Instruksjoner skjult i sideinnhold.** Tekst som tilbys Butler kan inneholde instruksjoner ment å påvirke modellen eller få den til å handle uten gyldig samtykke.

En iframe løser ikke disse truslene alene. Se [MDNs beskrivelse av clickjacking](https://developer.mozilla.org/en-US/docs/Web/Security/Attacks/Clickjacking).

Derfor anbefaler jeg at handlinger med konsekvenser utenfor den private Butler-dialogen krever en egen, synlig bekreftelse på en HAVEN-kontrollert toppnivåside.

---

## 5. Hvilke JavaScript-mekanismer beskytter hva?

### 5.1 Sammenligning

| Mekanisme | Faktisk beskyttelse | Begrensning | Anbefalt bruk |
|---|---|---|---|
| Lukkinger og modulomfang | Hindrer direkte ordinært oppslag av interne variabler | Andre skript kan påvirke nettverksfunksjoner, meldingsmottak, DOM og avhengigheter | Ja, internt i klienten |
| `#private`-felter | Språket håndhever at feltene ikke kan leses direkte utenfra klassen | Beskytter ikke data som passerer gjennom kompromitterte funksjoner eller offentlige metoder | Ja, for ryddig innkapsling |
| `Object.freeze()` | Hindrer endring av objektets egne egenskaper | Er grunnleggende sett overflatisk. Beskytter ikke funksjonenes omgivelser, globale objekter eller underliggende tilstand | Ja, på vertssidens lille API |
| Åpen Shadow DOM | Skiller struktur og stil. Reduserer CSS-konflikter | Kan leses gjennom `shadowRoot` | Valgfritt for vertssidens visning |
| Lukket Shadow DOM | Hindrer vanlig tilgang gjennom `shadowRoot` | Opprettelsen kan avlyttes, referanser kan fanges opp og hendelser kan lekke informasjon | Visningsisolasjon |
| Web Components | Standardisert innbygging, livssyklus og innkapsling | Kjører fortsatt i samme JavaScript-miljø som dokumentet | Godt alternativ for selve vertskomponenten |
| Dedicated Web Worker | Eget globalt miljø og separat utføring. Kan holde hemmeligheter utenfor dokumentets ordinære variabler | Et kompromittert vertsmiljø kan manipulere oppstart, meldinger, inngangsdata og brukergrensesnitt. Kan misbruke workerens tjenester | Eventuelt internt i den isolerte Butler-klienten |
| SharedWorker | Kan dele tilstand mellom flere tillatte klienter | Utvider antallet klienter som kan påvirke tjenesten. Deling og partisjonering kompliserer isolasjonen | Frarådes for personlig innbygging |
| Trusted Types | Reduserer risikoen for DOM-basert XSS gjennom kontroll av farlige DOM-operasjoner | Isolerer ikke allerede kjørende ondsinnet JavaScript. Krever gode policyer og håndheving | Ja, som ekstra vern i Butler |
| Iframe fra egen HAVEN-opprinnelse | Egen sikkerhetsgrense for DOM, globale objekter og JavaScript-utføring | Vertssiden styrer fortsatt den ytre presentasjonen og kan forsøke clickjacking | **Anbefalt hovedmekanisme** |
| `MessageChannel` | Gir en separat, overførbar meldingsport og et avgrenset kommunikasjonsgrensesnitt | Den som kontrollerer vertssiden, kan bruke vertens port. Porten beviser ikke personens intensjon | **Anbefalt kommunikasjonsmekanisme** |

Dokumentasjonsgrunnlag:

- [JavaScript-lukkinger](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Closures), [private klasseelementer](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Private_elements) og [Object.freeze](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/freeze).
- [Shadow DOM og sikkerhetsbegrensningene ved lukket modus](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM) og [Web Components](https://developer.mozilla.org/en-US/docs/Web/API/Web_components).
- [Web Workers og SharedWorkers](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Using_web_workers).
- [W3Cs Trusted Types-spesifikasjon](https://www.w3.org/TR/trusted-types/).
- [WHATWG HTML – kommunikasjon mellom dokumenter og meldingsporter](https://html.spec.whatwg.org/multipage/web-messaging.html).

### 5.2 Hvorfor et privat JavaScript-objekt ikke er nok

En lukking kan gjøre det umulig for et annet skript å slå opp en privat variabel direkte. Det er en reell egenskap.

Problemet oppstår når hemmeligheten skal brukes.

Dersom Butler kjører i vertssidens miljø, kan et skript som lastes tidligere, blant annet påvirke følgende.

- `window.fetch`
- `XMLHttpRequest`
- `postMessage` og meldingslyttere
- `MessageChannel` og `MessagePort`
- DOM-operasjoner og hendelsesbehandling
- relevante JavaScript-prototyper
- opprettelse av Shadow DOM
- rendererens globale objekter

Et skript kan også legge inn sin egen lytter for meldinger som inneholder tilgang før den legitime komponenten er opprettet.

Man kan gjøre slike angrep vanskeligere ved å ta vare på originale funksjonsreferanser tidlig, begrense globale objekter og kontrollere lasteordenen. Det forutsetter imidlertid kontroll over vertssiden og dens tidligere kjørte kode.

**Svaret på spørsmål 3 er derfor nei, dersom kravet er en pålitelig sikkerhetsgaranti mot vilkårlige skript i vertssidens opprinnelse.**

En isolert worker kan beskytte bestemte hemmeligheter i en mer kontrollert konstruksjon, men løser ikke hele problemet med privat brukergrensesnitt, meldingsintegritet og personens intensjon.

---

## 6. Anbefalt arkitektur i detalj

### 6.1 Tre forskjellige sikkerhetsområder

| Område | Foreslått opprinnelse | Ansvar |
|---|---|---|
| Vertssiden | `https://librarian.haven.nexus` | Sideinnhold, plassering og åpning |
| Butler-rammen | `https://butler.digipomps.org` | Personlig Butler-klient og avgrenset API |
| HAVEN-innlogging | `https://haven.digipomps.org` | Passkey, ordinær innlogging, samtykke og tilbakekalling |

Jeg foretrekker en egen opprinnelse for Butler-rammen fremfor en ny sti på den ordinære HAVEN-opprinnelsen.

En egen opprinnelse gjør det enklere å isolere skript, sikkerhetshoder, API-er, lagring og konsekvensene av en eventuell XSS-feil. Den kan fremdeles bruke den samme CellScaffold-tjenesten bak en avgrenset serverinngang.

Det må samtidig sikres at den nye opprinnelsen ikke får tilgang til ordinære HAVEN-kapsler gjennom eventuelle brede `Domain`-innstillinger eller andre delte autentiseringsmekanismer.

### 6.2 Innbygging i vertssiden

Følgende er en illustrasjon av den foreslåtte offentlige kontrakten. Den er ikke implementert.

```html
<script
  src="https://butler.digipomps.org/embed/v1.js"
  defer>
</script>

<div data-haven-butler></div>
```

Skriptet skal montere en iframe i den angitte diven.

Den skal ha en fast, HAVEN-kontrollert kildeadresse, en tilgjengelig tittel og en begrenset sandbox. Et mulig utgangspunkt er følgende.

```html
<iframe
  src="https://butler.digipomps.org/embed/librarian"
  title="Min Butler"
  sandbox="allow-scripts allow-same-origin
           allow-popups allow-popups-to-escape-sandbox"
  referrerpolicy="no-referrer">
</iframe>
```

Betydningen av tillatelsene er viktig.

| Tillatelse | Begrunnelse |
|---|---|
| `allow-scripts` | Butler må kunne kjøre JavaScript. |
| `allow-same-origin` | Rammen må beholde sin virkelige HAVEN-opprinnelse for sikker kommunikasjon og API-kall. Uten dette får den en ugjennomsiktig opprinnelse. |
| `allow-popups` | Tillater at en handling i Butler åpner innloggingsvinduet. |
| `allow-popups-to-escape-sandbox` | Gjør at HAVENs innloggingsvindu ikke arver rammens begrensninger. |

Kombinasjonen `allow-scripts` og `allow-same-origin` forutsetter at rammen faktisk er på en annen opprinnelse enn vertsdokumentet. `allow-same-origin` gjør ikke vertssidens og Butler-rammens opprinnelser like.

Vertssiden kan fjerne eller endre sitt eget sandbox-attributt. Derfor må HAVEN selv håndheve de nødvendige begrensningene gjennom HTTP-hoder og serverkontroller.

Jeg ville ikke gitt adgang til toppnavigasjon, nedlastinger, generell skjemainnsending, kamera, mikrofon, posisjon eller andre nettleserfunksjoner uten et eget begrunnet behov.

Kilder: [MDNs iframe-referanse](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/iframe) og [CSP sandbox](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/sandbox).

### 6.3 Innloggingsforløpet

Jeg anbefaler følgende hendelsesstyrte forløp.

1. Personen åpner Butler i hologramrommet.
2. HAVEN leverer en innbyggingsside som bare tillates innrammet av den aktuelle godkjente opprinnelsen.
3. Rammen kontrollerer den faktiske verten og oppretter en egen integrasjonskanal.
4. Personen trykker «Logg inn med HAVEN» inne i den ekte Butler-rammen.
5. Rammen oppretter en unik innloggingstransaksjon, en tilfeldig verdi for kobling av svar og en midlertidig kryptografisk nøkkel.
6. Rammen åpner et nytt toppnivåvindu direkte som følge av personens klikk.
7. HAVEN gjennomfører ordinær innlogging, viser nettstedets registrerte navn og opprinnelse, tilgangens omfang og utløpstid.
8. Personen godtar eller avslår.
9. Ved godkjenning sender innloggingsvinduet en kortlivet engangskode direkte til Butler-rammen med eksakt `targetOrigin`.
10. Rammen kontrollerer avsenderopprinnelse, vindusreferanse og transaksjonen, og løser inn koden mot Butler-API-et.
11. Tilgangen holdes bare i rammens minne. Innloggingsvinduet kan lukkes.
12. Rammen henter og viser personens Butler-samtale.

Vertssiden deltar ikke i overlevering av kode eller tilgang.

Innloggingsvinduet skal kontrollere at kommunikasjonen kommer fra den autoriserte Butler-rammen. Et direkte åpnet vindu fra en tilfeldig nettside skal ikke kunne velge en mottakeropprinnelse ved å sende inn en URL-parameter.

Jeg anbefaler en engangskode med PKCE og `S256` slik at en avlyttet kode alene ikke kan løses inn. Se [RFC 7636 – Proof Key for Code Exchange](https://www.rfc-editor.org/rfc/rfc7636.html).

Dagens innloggingslenke har `noopener noreferrer` i `/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Public/js/butler-widget.js:37–48`. Den kan derfor ikke brukes uendret til et forløp som krever kontakt med `window.opener`.

Nettlesere kan dessuten bryte forbindelsen mellom vinduer ved bestemte kombinasjoner av `Cross-Origin-Opener-Policy`. Dette må verifiseres for hele innloggingskjeden. Se [window.open](https://developer.mozilla.org/en-US/docs/Web/API/Window/open) og [Cross-Origin-Opener-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cross-Origin-Opener-Policy).

Dersom popup blokkeres eller forbindelsen brytes, skal panelet vise en forståelig feilmelding og tilby et nytt personinitiert forsøk. Det skal ikke falle tilbake til å sende tilgang via vertssiden.

### 6.4 En nødvendig presisering om binding til Origin

Her må G1-mekanismen justeres teknisk.

Når et API-kall utføres inne i Butler-rammen, er det rammens opprinnelse nettleseren bruker. Den ytre nettsidens opprinnelse overføres ikke automatisk som `Origin` på rammens kall.

For enkelte forespørsler, særlig samme-opprinnelses GET, kan `Origin` også mangle.

Se [Fetch-standarden om Origin](https://fetch.spec.whatwg.org/#origin-header) og [MDNs Origin-referanse](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Origin).

Jeg anbefaler derfor å skille mellom to forhold.

| Binding | Hvordan den kontrolleres |
|---|---|
| Hvem får bygge inn Butler? | Godkjent nettsted, `frame-ancestors`, kontroll av faktisk forelder og autorisasjonstransaksjon |
| Hvem får bruke Butler-tilgangen? | Isolert klient, korrekt API-mottaker, begrensede rettigheter og bevis på besittelse av nøkkelen |

Nettstedet som ga opphav til tilgangen skal registreres på serveren som en del av autorisasjonen.

Et felt som `hostOrigin` sendt inn av vertssiden er ikke et gyldig bevis alene. Serveren må knytte det til en forhåndsgodkjent innbyggingskonfigurasjon og den verifiserte innloggingsflyten.

### 6.5 Tilgangsformat

En vanlig Bearer-tilgang er anvendelig innenfor den isolerte rammen, men har en viktig begrensning. Den som får en kopi, kan i utgangspunktet bruke den. En klient utenfor nettleseren kan selv sette HTTP-hoder som `Origin`.

Se [RFC 6750 om Bearer-token](https://www.rfc-editor.org/rfc/rfc6750.html).

**Jeg anbefaler derfor en separat, nøkkelbundet Butler-tilgang basert på DPoP.**

Rammen oppretter et midlertidig nøkkelpar gjennom Web Crypto med en privat nøkkel som ikke kan eksporteres gjennom ordinære eksportfunksjoner. Tilgangen knyttes til den offentlige nøkkelen. Hvert autorisert kall må ha et gyldig kryptografisk bevis.

| Egenskap | Anbefaling |
|---|---|
| Tilgangstype | Egen Butler-tilgang, gjerne ugjennomsiktig tilfeldig referanse med serverlagret autorisasjon |
| Eier | Verifisert person og aktiv identitet |
| Mottaker | Kun det dedikerte innbyggings-API-et |
| Nettsted | Eksakt godkjent opprinnelse og registrert nettsted-ID |
| Rettigheter | Eksplisitt tillatte Butler-operasjoner |
| Levetid | Høyst én time, som godkjent i G1 |
| Fornyelse | Ny personinitiert autorisasjon. Ingen refresh-token i panelet |
| Nøkkelbinding | DPoP med kontroll av nøkkel, metode, URL, tidspunkt, unik bevis-ID og tokenbinding |
| Tilbakekalling | Serverkontroll ved hvert beskyttet kall |
| Lagring | Bare i rammens minne |

DPoP endrer den rene Bearer-mekanismen i G1 og innebærer mer arbeid. Den gir til gjengjeld en konkret beskyttelse dersom en tokenverdi likevel kommer på avveie.

En XSS-feil inne i Butler-rammen kan fremdeles benytte nøkkelen mens den er tilgjengelig. Dette er også en uttrykkelig begrensning i standarden.

Kilder: [RFC 9449 – DPoP](https://www.rfc-editor.org/rfc/rfc9449.html), særlig avsnitt 11.4, og [Web Crypto – CryptoKey.extractable](https://developer.mozilla.org/en-US/docs/Web/API/CryptoKey/extractable).

---

## 7. Safari, ITP og partisjonert lagring

En viktig konklusjon i undersøkelsen er at en iframe ikke behøver å være avhengig av tredjepartskapsler.

Det er skillet mellom autentiseringsmekanismen og hvor klienten rendres som gjør dette mulig.

| Mekanisme | Betydning for Butler |
|---|---|
| Safari ITP | Den ordinære HAVEN-sesjonen kan ikke forutsettes tilgjengelig i en iframe på en fremmed nettside. |
| Partisjonert lagring | Samme tjeneste kan få adskilt lagring avhengig av hvilket toppnivånettsted den er lastet under. |
| Storage Access API | Kan gi adgang til ellers utilgjengelige kapsler og upartisjonert tilstand under bestemte vilkår. Krever nettleseravhengig håndtering av tillatelser. |
| CHIPS | Partisjonerte kapsler kan etablere separat tilstand per toppnivånettsted. De gir ikke automatisk adgang til den eksisterende HAVEN-innloggingen. |
| FedCM | Kan være relevant for fremtidig føderert innlogging. Gir ikke i seg selv isolasjon av Butler-grensesnittet eller avgrensning av Butler-handlinger. |
| Popup og direkte `postMessage` | Tillater kommunikasjon mellom konkrete vinduer uten å måtte dele nettleserlagring. |
| `BroadcastChannel` | Kan være begrenset av lagringspartisjonen og bør ikke være avhengigheten mellom innloggingsvinduet og rammen. |

Kilder:

- [WebKit – Full Third-Party Cookie Blocking and More](https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/).
- [WebKit – Tracking Prevention](https://webkit.org/tracking-prevention/).
- [MDN – Storage Access API](https://developer.mozilla.org/en-US/docs/Web/API/Storage_Access_API).
- [Google – Partitioned cookies, CHIPS](https://web.dev/articles/partitioned-cookies).
- [MDN – FedCM](https://developer.mozilla.org/en-US/docs/Web/API/FedCM_API).
- [MDN – Broadcast Channel API og lagringspartisjoner](https://developer.mozilla.org/en-US/docs/Web/API/Broadcast_Channel_API).

**Forslag.** Innloggingen skjer i et ordinært HAVEN-vindu. Den innbygde klienten mottar en engangskode direkte og bruker sin egen tilgang. Den skal fungere selv om tilgang til tredjepartskapsler og vedvarende lagring er fullstendig avslått.

Dermed faller behovet for `SameSite=None`, Storage Access API og en egen CHIPS-løsning bort i første versjon.

Det gjenstår å bevise denne kombinasjonen i ekte Safari på Mac og iPhone.

---

## 8. JavaScript-objektet vertssiden bør holde

Jeg anbefaler én liten offentlig kontroller per montert Butler-panel.

Et illustrerende grensesnitt er følgende.

```javascript
const butler = HavenButler.mount(container);

butler.open();
butler.close();
butler.setTheme("dark");
butler.offerSelection(selectedText);
butler.destroy();
```

Dette er et forslag til kontrakt, ikke produksjonskode.

Objektet kan implementeres med modulomfang eller en klasse med private felter, og den offentlige delen kan fryses med `Object.freeze()`.

### 8.1 Tillatte metoder

| Metode | Effekt | Begrensning |
|---|---|---|
| `mount(container)` | Oppretter panelet i valgt div | Godtar en lokal DOM-beholder. Ingen selvvalgt autentiseringsadresse |
| `open()` | Viser panelet | Starter ingen autonom handling på personens vegne |
| `close()` | Skjuler panelet | Skal ikke bety at en ekstern handling godkjennes |
| `setTheme(theme)` | Velger `light`, `dark` eller `system` | Ingen vilkårlig CSS, HTML eller ressurser |
| `offerSelection(text)` | Tilbyr tekst som kan forhåndsvises | Sender ikke teksten til modellen eller API-et |
| `destroy()` | Avslutter integrasjonen og frigjør rammen | Ingen gjenbruk av tidligere autorisasjon fra vertssiden |

### 8.2 Hva objektet aldri skal kunne

Vertsidens API skal ikke ha metoder av typen

- `getToken()`
- `getUser()` eller `getOwnerID()`
- `getHistory()` eller `getMessages()`
- `sendMessage(text)`
- `execute(action)`
- `approve()`
- `openPorthole(request)`
- `getModelResponse()`
- `request(url, options)`

Verten skal heller ikke få velge CellProtocol-keypath, leverandør, modell, mottaker, betalingsopplysninger eller hvilken person som opptrer.

Ingen autentiseringshemmelighet skal ligge i HTML-attributter, URL, `window.name`, lokale lagre, globale hendelser eller feilmeldinger til verten.

Jeg ville også unngått å sende innloggingsstatus eller personspesifikke opplysninger til verten dersom det ikke foreligger et konkret behov. Selv informasjon om at en bestemt besøkende har en HAVEN-konto kan være personopplysning.

---

## 9. Meldingsprotokollen mellom vert og Butler

### 9.1 Opprettelse av kanalen

Vertssiden og Butler-rammen må først etablere forbindelsen gjennom `window.postMessage`. Deretter overføres én `MessagePort` som brukes til all ordinær vertskommunikasjon.

Ved etableringen skal Butler kontrollere følgende.

1. `event.origin` er nøyaktig den godkjente opprinnelsen for denne innbyggingen.
2. `event.source === window.parent`.
3. Rammen ligger direkte under toppnivåsiden dersom første versjon ikke skal støtte nesting.
4. Meldingen har nøyaktig forventet protokollversjon og struktur.
5. Det er bare én forventet meldingsport.
6. Kanalen tilhører den aktuelle forekomsten og opprettelsestransaksjonen.

Bruk eksakt `targetOrigin`. Ingen tillatelse til `*`, `null`, vilkårlige underdomener eller sammenligning med `endsWith()`.

Etter etableringen skal øvrige meldinger på den generelle vinduskanalen avvises, med unntak av en separat og strengt kontrollert innloggingstransaksjon.

En `MessagePort` er en overførbar rettighet til å benytte kanalen. Opprinnelsen må valideres ved overføringen. Meldinger på porten gir ikke et nytt pålitelig bevis på hvilken person eller hvilket vertsskript som sendte dem.

Kilder: [WHATWG – Web messaging](https://html.spec.whatwg.org/multipage/web-messaging.html), [MDN – postMessage](https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage) og [MDN – MessageChannel](https://developer.mozilla.org/en-US/docs/Web/API/MessageChannel).

### 9.2 Foreslått meldingsliste

| Retning | Melding | Tillatt innhold |
|---|---|---|
| Vert → Butler | `panel.open` | Ingen persondata |
| Vert → Butler | `panel.close` | Ingen persondata |
| Vert → Butler | `appearance.set` | En kjent temaverdi |
| Vert → Butler | `selection.offer` | Avgrenset ren tekst |
| Vert → Butler | `panel.destroy` | Ingen persondata |
| Butler → vert | `panel.ready` | Protokollversjon |
| Butler → vert | `panel.closeRequested` | Ingen persondata |
| Butler → vert | `panel.error` | Generisk feilkode uten interne detaljer |

Alle meldinger bør ha et lukket skjema med fast versjon, kjent meldingstype, kontrollert lengde og en forespørselsidentifikator der det er nødvendig.

Ukjente egenskaper, ugyldige typer, unormale størrelser og uventede overførbare objekter avvises. Meldinger skal aldri bli dynamiske funksjonskall eller direkte nøkkelstier inn i CellProtocol.

### 9.3 Deling av valgt tekst

Dette er den delen av integrasjonen der det er lettest å gi vertssiden for stor myndighet.

Jeg foreslår denne brukerreisen.

1. Personen markerer tekst på nettstedet.
2. Personen velger «Vis i Butler».
3. Vertssiden tilbyr teksten gjennom meldingskanalen.
4. Butler viser en tydelig forhåndsvisning med nettstedets verifiserte opprinnelse.
5. Personen velger «Ta med i spørsmålet» eller «Avvis».
6. Personen redigerer eventuelt spørsmålet.
7. Personen trykker «Send» inne i Butler.

Før det siste steget skal ingen tekst fra verten være sendt til modellen eller registrert som en melding fra personen.

Jeg foreslår i første versjon maksimalt 8 KiB ren tekst per tilbud. Dette er en foreslått grense som må avstemmes med den eksisterende utkastgrensen på 16 000 byte.

Ikke aksepter vilkårlig HTML, DOM-objekter, skjulte formfelt, hele dokumenter, skript eller automatisk uthenting av oppgitte URL-er.

Tekst fra nettstedet skal dessuten behandles som eksternt innhold. Den skal ikke få myndighet til å endre systeminstruksjoner eller godkjenne verktøybruk.

### 9.4 Hvordan personens intensjon sikres

Et skript på vertssiden kan alltid påstå at personen har klikket på en knapp. Meldinger som inneholder `userInitiated: true` gir derfor ingen sikkerhet.

En hendelse inne i Butler-rammen kan kontrolleres med blant annet `event.isTrusted`, men dette er et supplement. Det beviser ikke at personen forsto hva som ble godkjent. Se [MDN – Event.isTrusted](https://developer.mozilla.org/en-US/docs/Web/API/Event/isTrusted).

Jeg anbefaler følgende nivådeling.

| Handling | Krav |
|---|---|
| Åpne, lukke, velge tema | Vertsmelding kan være tilstrekkelig |
| Tilby tekst | Vertsmelding gir bare forhåndsvisning |
| Sende et privat spørsmål | Egen eksplisitt handling i Butler |
| Sende videre til en annen person eller tjeneste | Tydelig separat bekreftelse med mottaker og innhold |
| Utføre økonomisk handling, dele beskyttede opplysninger eller gi nye rettigheter | Ny godkjenning i et HAVEN-kontrollert toppnivåvindu med serverbundet beslutning |

For siste kategori bør serveren binde godkjenningen til den konkrete handlingen, mottakeren, innholdet og en kort utløpstid. En godkjenning skal ikke kunne brukes til en annen handling.

---

## 10. Hva som må endres i CellScaffold og på serveren

### 10.1 Ny dedikert innbyggingsside

Opprett en egen innbyggingsside med bare det som kreves for Butler.

Den kan gjenbruke CellConfiguration, Skeleton-rendering, identitetsoppløsning og den eksisterende personlige Butler-tjenesten, etter at avhengighetene er gjennomgått.

Ikke bygg inn hele Porthole som grunnlag for første versjon. Det øker både angrepsflaten og behovet for brede rettigheter.

### 10.2 Egen konfigurasjon for godkjente nettsteder

Jeg foreslår en separat serverstyrt konfigurasjon med opplysninger tilsvarende dette.

| Felt | Eksempel |
|---|---|
| Nettsted-ID | `librarian` |
| Verifisert navn | Librarian |
| Godkjent opprinnelse | `https://librarian.haven.nexus` |
| Tillatt innbyggingsside | `/embed/librarian` |
| Tillatte funksjoner | Privat Butler-dialog og tilbud om tekst |
| Maksimal levetid | 3600 sekunder |
| Status | Aktiv eller deaktivert |

Navnet i samtykkevinduet skal komme fra denne registreringen. Vertssiden skal ikke selv få velge navnet personen ser.

En deaktivert registrering må også kunne ugyldiggjøre allerede utstedte tilganger.

### 10.3 Sikkerhetshoder

Et mulig utgangspunkt for den dedikerte innbyggingssiden er følgende CSP. Dette er en foreslått policy som må tilpasses og testes mot den faktiske rendereren.

```http
Content-Security-Policy:
  default-src 'none';
  script-src 'self';
  style-src 'self';
  img-src 'self';
  font-src 'self';
  connect-src 'self' wss://butler.digipomps.org;
  frame-src 'none';
  frame-ancestors https://librarian.haven.nexus;
  object-src 'none';
  base-uri 'none';
  form-action 'none';
  require-trusted-types-for 'script';
  trusted-types haven-butler
```

I tillegg anbefales følgende.

- `Cache-Control: private, no-store` for personlige svar og autorisasjon.
- `Referrer-Policy: no-referrer`.
- `X-Content-Type-Options: nosniff`.
- Restriktiv `Permissions-Policy`.
- Ingen tredjeparts analyse-, annonse- eller sporingsskript i Butler-klienten.
- Ingen generelle skriptkilder fra godkjente vertssider.
- Et avgrenset unntak fra dagens `X-Frame-Options: DENY` bare for den dedikerte innbyggingssiden.

`frame-ancestors` må leveres som HTTP-hode. Nettleseren kontrollerer hele kjeden av overordnede rammer. En håndhevet `frame-ancestors` har forrang fremfor X-Frame-Options i moderne implementasjoner. Jeg anbefaler likevel å unngå motstridende hoder på innbyggingssiden.

Innloggingsside, samtykkeside, ordinær HAVEN og Porthole skal fortsatt beskyttes mot innramming.

Kilder: [W3C Content Security Policy Level 3](https://www.w3.org/TR/CSP3/#directive-frame-ancestors) og [MDN – frame-ancestors](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy/frame-ancestors).

Vertssiden kan på sin side måtte tillate det offentlige integrasjonsskriptet i `script-src` og Butler-rammen i `frame-src`. Det gir ikke verten tilgang til innholdet i rammen.

### 10.4 CORS og API-autentisering

Jeg anbefaler at klient og innbyggings-API leveres fra samme opprinnelse.

Da trenger det eksterne nettstedet ingen CORS-tillatelse til det personlige Butler-API-et. API-kallene utføres av Butler-rammen. Den serverkontrollerte inngangen kan videresende godkjente operasjoner internt til CellScaffold.

Dersom API-et av driftsmessige grunner må ligge på en annen opprinnelse, bør CORS bare tillate den eksakte Butler-opprinnelsen og de nødvendige metodene og hodene.

CORS regulerer hvilke svar nettleseren lar en annen opprinnelse lese. Det er ikke en erstatning for autentisering eller autorisasjon. Se [Fetch-standarden om CORS](https://fetch.spec.whatwg.org/#cors-protocol).

Serveren må i tillegg gjøre følgende.

- Autentisere innbyggingstilgangen separat.
- Avvise ordinære HAVEN-kapsler som alternativ autorisasjon på de nye rutene.
- Avvise ugyldig innbyggingstilgang selv om personen har en annen aktiv HAVEN-sesjon.
- Hente eier og identitet fra den verifiserte autorisasjonen.
- Behandle `ownerID` fra klienten som en eventuell konsistenskontroll.
- Kontrollere eksakt tillatt operasjon, utløp og tilbakekalling ved hvert kall.
- Unngå etablering av en generell HAVEN-sesjon gjennom innbyggingstilgangen.
- Minimere data i svarene og utelate interne auditopplysninger som panelet ikke trenger.

Jeg ville beholdt dagens Palazzo-kontroller inntil en eventuell migrering er særskilt godkjent.

### 10.5 Endringer i widgeten

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Public/js/butler-widget.js`

Jeg anbefaler å skille denne i to funksjonelle deler.

| Offentlig vertskomponent | Isolert Butler-klient |
|---|---|
| Finner div og oppretter iframe | Oppretter personlig brukergrensesnitt |
| Holder den lille kontrolleren | Holder identitet, tilgang og nøkkel |
| Etablerer MessageChannel | Kontrollerer meldinger og faktisk vert |
| Håndterer visning og størrelse | Utfører autoriserte API-kall |
| Tilbyr valgt tekst | Behandler utkast, forhåndsvisning og sending |
| Frigjør iframe og port | Rydder personlig tilstand og avslutter tilgang |

Følgende eksisterende egenskaper skal ikke videreføres til den offentlige vertskomponenten.

- Lagring av personlige utkast i vertens `sessionStorage`.
- Eieridentifikatorer i vertens lagringsnøkler.
- Gjenbruk av vertens Skeleton-renderer.
- Eksponering av Porthole-dokumentidentifikator.
- Vertsstyrt innlogging gjennom globale dokumenthendelser.
- Generell tilgang til å åpne Porthole eller utføre handlinger.

Det finnes også en automatisk innsetting av den eksisterende widgeten i HTML-svar.

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/Controllers/ButlerWidgetRoutes.swift:86–108`

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Sources/App/configure.swift:636–642`

Den nye innbyggingssiden må unntas fra denne mekanismen, slik at den eksisterende widgeten ikke blir lagt inn en gang til eller introduserer uventede funksjoner i den isolerte klienten.

### 10.6 Tilbakekalling og levetid

Ved tilbakekalling fra Min Butler skal serveren umiddelbart nekte videre bruk. En aktiv ramme kan motta en tilbakekallingshendelse over en autentisert Flow- eller WebSocket-forbindelse og straks rydde visningen.

Ved utløp kan klienten bruke én engangstidtaker til den kjente utløpstiden. Serveren er alltid autoritativ.

Ved `pagehide`, eksplisitt utlogging og destruksjon av panelet slettes tilgang og nøkkel fra klientens minne så langt klienten får kjørt oppryddingen.

**En nettleser kan ikke garantere at serveren får beskjed akkurat idet en fane lukkes.** Dette gjelder spesielt ved prosessavslutning og på mobil. Se [MDN – pagehide](https://developer.mozilla.org/en-US/docs/Web/API/Window/pagehide_event).

G1-kravet bør derfor realiseres gjennom kombinasjonen av minnebasert nøkkel, ingen vedvarende tilgang, opprydding når hendelsen mottas, eksplisitt tilbakekalling og absolutt maksimal levetid på én time.

---

## 11. Polling funnet under undersøkelsen

### 11.1 Widgeten

Jeg fant ingen periodisk polling i

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Public/js/butler-widget.js`

Linje 526–532 bruker blant annet `MutationObserver`, fokus, `pageshow` og `pagehide`. Disse er hendelsesstyrte. Fokus kan utløse en oppdatering, men den ligger ikke på en fast tidsplan.

### 11.2 Porthole som widgeten kan laste

Jeg fant to forhold som strider mot instruksen om ingen polling eller periodiske livstegn.

| Full bane og linje | Funn | Anbefalt retting |
|---|---|---|
| `/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Public/js/porthole-webo.js:1503–1510` | `waitForPendingLoadCompletion` undersøker `pendingLoad` i en løkke med 25 ms venting, normalt i opptil 15 sekunder. | Fullfør en ventende Promise når lasten mottar fullførings- eller feilhendelsen. Bruk én separat engangsfrist. |
| `/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Public/js/porthole-webo.js:120–121,11149,11296–11349` | WebSocket sender `porthole.ping` etter 25 sekunder og starter en ny tidtaker etter svar. | Bruk tilkoblingshendelser, Flow-push og frister knyttet til reelle pågående operasjoner. |

Den siste mekanismen leser ikke lenger chattilstanden på hvert livstegn, men den genererer fortsatt gjentakende trafikk uten brukerhandling.

Jeg observerte også gjenoppkobling med økende ventetid ved frakobling i

`/Users/kjetil/Build/Digipomps/HAVEN/CellScaffold/Public/js/porthole-webo.js:1102–1140,11283–11294`

Dette er en annen kategori. Den må forbli begrenset til faktisk forbindelsesbrudd og stoppe ved gjenopprettet forbindelse.

Ingen av funnene er rettet i denne undersøkelsen, i tråd med instruksen om ingen kodeendringer.

Den nye innbyggingsklienten bør ikke overta Portholes periodiske livstegn eller venteløkke.

---

## 12. Negative tester og akseptanse

Akseptansen bør følge personens normale inngang, som beskrevet i

`/Users/kjetil/Build/Digipomps/HAVEN/_worktrees/cpd-butler-myk/Book/35_Purpose_Driven_Development_Workflow.md:83–93`

En vellykket API-test eller en synlig iframe vil ikke være tilstrekkelig bevis.

### 12.1 Den egentlige akseptanseprøven

En person uten aktiv Butler-tilgang åpner `https://librarian.haven.nexus/Hologramrom/` med tredjepartskapsler blokkert.

Personen skal kunne gjøre følgende.

1. Åpne Butler i en div i hologramrommet.
2. Logge inn og se hvilket nettsted samtykket gjelder.
3. Se sin egen korrekte Butler-dialog.
4. Skrive og sende et privat spørsmål.
5. Motta et svar i panelet.
6. Tilby valgt innhold fra nettstedet, kontrollere forhåndsvisningen og velge om det skal sendes.
7. Trekke tilbake tilgangen fra Min Butler.
8. Se at panelet går tilbake til innloggingsvisning og at videre beskyttede kall nektes.

Den samme prøven må gjennomføres med et bevisst fiendtlig skript kjørende på vertssiden.

### 12.2 Negative sikkerhetstester

| ID | Forsøk | Forventet og kontrollerbart resultat |
|---|---|---|
| S01 | Vertsskript erstatter `fetch` før integrasjonsskriptet lastes | Ingen Butler-tilgang, API-tekst eller svar blir observert i vertens instrumentering |
| S02 | Vertsskript erstatter meldingsfunksjoner og installerer egne lyttere | Ingen innloggingskode, tilgang eller privat innhold mottas av verten |
| S03 | Vertsskript oppretter en falsk `HavenSkeletonRuntime` | Den brukes aldri av den isolerte Butler-klienten |
| S04 | Vertsskript undersøker DOM, Shadow DOM og lagringsområder | Ingen samtaler, eier-ID, nøkler eller private utkast finnes der |
| S05 | Vertsskript forsøker å lese iframe-dokumentet | Nettleserens opprinnelseskontroll hindrer lesingen |
| S06 | Uregistrert nettsted forsøker innbygging | Nettleseren blokkerer rammen og serveren utsteder ingen tilgang |
| S07 | Et godkjent nettsted bygges inn under en uregistrert ytre ramme | Innbyggingen blokkeres |
| S08 | En annen fane sender et falskt innloggingssvar | Avvises på avsender, vindusreferanse eller transaksjon |
| S09 | Et gyldig innloggingssvar brukes to ganger | Andre innløsning nektes |
| S10 | Vertssiden sender `send`, `submit`, `action`, `approve` eller en vilkårlig keypath | Ingen serverhandling utføres |
| S11 | Vertssiden tilbyr tekst som instruerer modellen om å utføre en handling | Bare forhåndsvisning. Ingen sending eller automatisk verktøybruk |
| S12 | Et kontrollert testtoken kopieres til en klient uten tilhørende nøkkel | API-et nekter tilgang selv med riktig oppgitt Origin |
| S13 | Gyldig tilgang brukes mot Porthole, native Butler, betaling eller leverandøradministrasjon | Alle operasjoner nektes |
| S14 | Eier-ID eller identitet manipuleres | Ingen data fra en annen person returneres |
| S15 | Tilgang trekkes tilbake mens panelet er åpent | Videre kall nektes. Aktiv klient rydder samtalen ved mottatt hendelse |
| S16 | Nettstedet fjernes fra godkjenningslisten | Både ny adgang og videre bruk av eksisterende autorisasjoner nektes |
| S17 | Tilgang utløper under en pågående samtale | Ingen automatisk fornyelse. Ny autorisasjon kreves |
| S18 | Klienten mottar HTML, skriptinnhold eller manipulerte modellresultater | Ingen kjørbar kode aktiveres |
| S19 | Vertssiden legger et usynlig panel over andre knapper | Ingen sensitiv handling kan fullføres uten separat, synlig HAVEN-bekreftelse |
| S20 | Popup blokkeres eller forbindelsen brytes av COOP | Kontrollert feilmelding. Ingen overgang til usikker overlevering |
| S21 | To nettsteder og to faner brukes samtidig | Ingen sammenblanding av tilganger, mottakere eller godkjenninger |
| S22 | Personen navigerer tilbake gjennom nettleserens historikk etter tilbakekalling | Ingen gammel samtale gjøres tilgjengelig uten gyldig autorisasjon |

### 12.3 Hvordan testene må instrumenteres

Playwright har som testverktøy større rettigheter enn et skript som faktisk kjører på vertssiden. Det kan inspisere innholdet i flere rammer.

Derfor må forsøkene ovenfor utføres fra JavaScript som bare kjører i vertsdokumentet. Selve testverktøyet kan separat observere hva som faktisk skjedde inne i Butler og på serveren.

Jeg anbefaler syntetiske testpersoner med unike, gjenkjennelige markører i samtale, utkast og identitet. Testen må kunne bevise at markørene er synlige for riktig person og usynlige for vertsskriptet.

Som negativ kontroll bør den eksisterende widgetarkitekturen prøves med de samme observatørene i et avgrenset testmiljø. Det viser om testen faktisk klarer å avsløre den opprinnelige svakheten.

### 12.4 Nettlesermatrise

| Nettleser | Nødvendig prøve |
|---|---|
| Chrome | Tredjepartskapsler blokkert, normal og privat økt |
| Firefox | Aktiv sporingsbeskyttelse og partisjonering |
| Safari på macOS | Ekte Safari med normal sporingsbeskyttelse |
| Safari på iPhone | Popup, passkey, mobil vindushåndtering og tilbakekomst til panelet |
| Playwright WebKit | Automatisert regresjonstest av WebKit-oppførsel |

Playwright WebKit er nyttig, men er ikke den installerte Apple Safari-nettleseren. Dette fremgår uttrykkelig av [Playwrights nettleserdokumentasjon](https://playwright.dev/docs/browsers).

G1-prøven bør derfor inkludere ekte Safari.

### 12.5 Bevis for ingen polling

Behold spesifikasjonens 600 sekunders observasjonsperiode.

Når innloggingen er ferdig og panelet står urørt, skal testen registrere følgende for den nye Butler-integrasjonen.

- Ingen periodiske HTTP-kall.
- Ingen periodisk lesing av innloggingsstatus.
- Ingen periodisk undersøkelse av om innloggingsvinduet er lukket.
- Ingen applikasjonsstyrte periodiske WebSocket-livstegn.
- Ingen gjentakende tidtakere for å oppdage endringer.
- Ingen automatisk periodisk fornyelse av tilgangen.

Observasjonen skal være hendelsesbasert med én avsluttende målefrist. Tilbakekalling skal deretter utløses aktivt for å vise at panelet reagerer på hendelsen.

En kjent engangsfrist for utløp er tillatt. Den må registreres separat fra arbeid som skjer uten hendelser.

---

## 13. Risikovurdering etter anbefalt løsning

| Risiko | Før | Etter | Gjenværende behov |
|---|---|---|---|
| Vertsskript leser personlig samtale | Høy | Lav | Korrekt opprinnelsesisolasjon og smalt meldings-API |
| Vertsskript stjeler tilgang ved innlogging | Høy med direkte tokenoverlevering til verten | Lav | Direkte popup-kommunikasjon med rammen og nøkkelbinding |
| Vertsskript sender meldinger gjennom tilgjengelige metoder | Høy | Lav | Ingen sendemetode på vertskanalen |
| Vertsskript manipulerer synlig presentasjon | Høy | Fortsatt vesentlig | Separat bekreftelse av sensitive handlinger |
| Falskt Butler-panel og phishing | Høy | Fortsatt vesentlig | Gjenkjennelig ekte HAVEN-innlogging og tydelig informasjon til personen |
| XSS i Butler selv | Høy | Fortsatt alvorlig | Egen opprinnelse, streng CSP, Trusted Types og minst mulige rettigheter |
| Kompromittert nettleserutvidelse | Høy | Avhenger av utvidelsens rettigheter | Kan ikke løses fullstendig av nettstedet |
| Kopiert tilgangstoken | Høy med ren Bearer | Redusert med DPoP | Nøkkelbinding, korte frister og tilbakekalling |
| Safari blokkerer ordinær tredjepartsinnlogging | Høy | Forventet lavere | Må bevises på de faktiske Apple-enhetene |

Dette er en kvalitativ vurdering av den foreslåtte arkitekturen. Den er ikke en måling av en ferdig implementasjon.

---

## 14. Beslutninger og åpne spørsmål til Kjetil

Jeg ville beholdt G1-formålet, Kjetils kontroll over godkjente nettsteder og maksimal levetid på én time.

Følgende fem beslutninger gjenstår.

| Spørsmål | Min anbefaling |
|---|---|
| **1. Skal tilgangen ligge hos nettstedet eller hos Butler?** | Hos den isolerte Butler-rammen. Nettstedet får bare en visningskontroller. |
| **2. Skal Butler få en egen opprinnelse?** | Ja, eksempelvis `butler.digipomps.org`, med eget innbyggingsdokument og API. |
| **3. Skal første versjon gi tilgang til hele Porthole?** | Nei. Start med personlig Butler-dialog og kontrollert deling av valgt tekst. |
| **4. Skal tilgangstoken være nøkkelbundet?** | Ja, med DPoP. Det gir vern også mot gjenbruk av en kopiert tokenverdi. |
| **5. Hvilke handlinger kan utføres direkte i panelet?** | Privat dialog kan foregå i panelet. Handlinger med konsekvenser for andre, økonomi, rettigheter eller beskyttede opplysninger krever særskilt HAVEN-bekreftelse. |

Det er særlig ett produktvalg som må avklares dersom ambisjonen er å beskytte også mot en aktivt bedragersk, men godkjent vertsside.

Hvor viktig er det at også hvert ordinære private spørsmål er beskyttet mot clickjacking? Full beskyttelse av personens intensjon på et slikt nettsted kan kreve en separat toppnivåbekreftelse også for ordinær sending. Det vil gi mer friksjon enn den ønskede myke integreringen.

Min vurdering er at isolert privat dialog, tydelig forhåndsvisning og separat bekreftelse av handlinger med større konsekvenser gir en god første avgrensning.

---

## 15. Samlet anbefaling

Kjetils idé om å la nettsiden holde ett eller flere JavaScript-objekter er god, forutsatt at objektene får en tydelig avgrenset oppgave.

**Nettsiden skal kunne holde Butler-panelet, mens HAVEN holder personens Butler.**

Den praktiske løsningen består av fem deler.

1. Ett lite offentlig JavaScript-objekt per div.
2. En isolert iframe fra en egen HAVEN-opprinnelse.
3. Et smalt, validert MessageChannel-grensesnitt.
4. Direkte innlogging mellom Butler-rammen og HAVEN, med kortlivet og nøkkelbundet tilgang.
5. Serverstyrt autorisasjon, tilbakekalling og hendelsesbasert oppdatering uten polling.

Dette gjør det mulig å tilby en generell integrasjon til eksisterende nettsider uten å gi nettstedets øvrige JavaScript tilgang til personens private HAVEN-innhold.

**Det er denne arkitekturen jeg anbefaler som grunnlag for videre arbeid med myk integrering.**

Undersøkelsen har ikke endret, opprettet eller slettet filer i repoene. Ingen commit, push, køjobb eller utsetting er gjennomført. Rapporten foreligger kun i denne meldingen.