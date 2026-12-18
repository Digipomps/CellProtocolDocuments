# Formålsspesifikasjon — butler myk integrering

Oppgavemappe: `PDD_butler-myk-integrering_2026-12-18` · Opprettet 2026-12-18 · Iterasjon 0 (ikke godkjent)

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

> Kjetil 2026-12-18 11:48Z, hologramrom-tråden: «"På librarian-adressen åpner Butler fortsatt i ny fane." - vi skal ha den i en div på samme side. Dette er funksjonalitet vi trenger uansett så vi kan tilby en "soft" integrering av HAVEN og Butler til eksisterende nettsider.»

Funn i koden (dette er det som må endres, ikke en premiss):
- Butler-komponenten (`CellScaffold/Public/js/butler-widget.js`, origin/main) bruker bare innloggingskapselen. På et annet nettsted kaller den `fetch(..., {credentials: 'include'})`.
- Kapselen settes med `SameSite=Lax` (`CellScaffold/Sources/App/Controllers/VaporJWTAuth.swift`). Nettleseren sender den ikke med fra et annet nettsted, i noen nettleser. Safari blokkerer i tillegg alle tredjepartskapsler.
- `HAVEN_BUTLER_PANEL_ORIGINS` (prod: bare `https://palazzo.digipomps.org`) styrer bare hvem som får svar. Palazzo virker fordi det ligger på samme nettsted (digipomps.org).
- `min-butler.html` sendes med `X-Frame-Options: DENY`, så en iframe er heller ikke en vei i dag.
Altså: ingen side utenfor digipomps.org kan i dag vise en innlogget Butler i samme vindu.

| Påstand / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| Komponenten kan lastes inn i en div på et annet nettsted | retrieved: ja, skriptet og oppsettet hentes fra HAVEN | butler-widget.js linje 7–12, 425–430 |
| Den kan være innlogget der | contradicted: kapselen følger ikke med | VaporJWTAuth.swift (SameSite=Lax) |
| Opprinnelseslista er nok | contradicted | målt 17.12 23:25Z, KOORDINERING.md |
| Tidligere arbeid med samme formål | søkt i Deliverables (stikkord tredjeparts, SameSite, partner, embed): ingen PDD for innlogging på andre nettsteder funnet; HD-0580 (Palazzo-overlay) gjelder samme nettsted | Deliverables/*, prosjektminne |

## 1. Formålstre

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://butler-myk-integrering.root | Butler på andres nettsider | purpose://gui | service | gui | En person på en godkjent nettside utenfor digipomps.org åpner Butler i et panel på samme side, logger inn med HAVEN og bruker sin egen Butler uten å forlate siden | test.myk.ende-til-ende | candidate |
| purpose://butler-myk-integrering.innlogging | Innlogging uten tredjepartskapsel | purpose://butler-myk-integrering.root | service | gui | «Logg inn med HAVEN» i panelet åpner et lite vindu på haven.digipomps.org (eget nettsted, passkey virker); etter innlogging og samtykke er panelet innlogget, i Safari, Chrome og Firefox, med tredjepartskapsler blokkert | test.myk.innlogging | candidate |
| purpose://butler-myk-integrering.samtykke | Personen ser hvem som får tilgang | purpose://butler-myk-integrering.root | service | gui | Vinduet viser nettstedets navn og hva det får (bruke Butler mens siden er åpen, i høyst N minutter), og personen godtar eller avslår; avslag gir ingen tilgang | test.myk.samtykke | candidate |
| purpose://butler-myk-integrering.avgrenset-tilgang | Tilgangen er smal og kortvarig | purpose://butler-myk-integrering.root | service | gui | Siden får en kortlivet tilgang bundet til sin egen opprinnelse og bare Butlers API; den virker ikke fra en annen opprinnelse, ikke etter utløp og ikke etter tilbakekalling; den lagres ikke i kapsel eller localStorage | test.myk.avgrensning | candidate |
| purpose://butler-myk-integrering.godkjente-sider | Bare godkjente nettsteder | purpose://butler-myk-integrering.root | service | gui | Vinduet nekter å utstede tilgang til en opprinnelse som ikke står i lista over godkjente nettsteder; lista endres bare med eierens ja | test.myk.godkjente-sider | candidate |
| purpose://butler-myk-integrering.oversikt | Personen kan se og trekke tilbake | purpose://butler-myk-integrering.root | service | gui | I Min Butler ser personen hvilke nettsteder som har aktiv tilgang og kan trekke den tilbake; panelet på nettstedet går da til «Logg inn med HAVEN» | test.myk.tilbaketrekking | candidate |
| purpose://butler-myk-integrering.innbygging | Én linje for nettstedet | purpose://butler-myk-integrering.root | service | gui | Et nettsted tar Butler i bruk med ett script-element og ett div-element, dokumentert på én side; hologramrommet på librarian.haven.nexus er første bruker | test.myk.innbygging | candidate |
| purpose://butler-myk-integrering.ingen-polling | Ingen polling | purpose://butler-myk-integrering.root | service | gui | Panelet og vinduet venter på hendelser (postMessage, svar på kall), 0 oppvåkninger uten hendelse | test.myk.ingen-polling | candidate |

Forslag til mekanisme (anbefalt, til G1): vinduet på haven.digipomps.org sender en kortlivet tilgang tilbake til siden med `postMessage` til nøyaktig den godkjente opprinnelsen. Komponenten holder tilgangen i minnet og sender den som `Authorization: Bearer` til Butlers API. Serveren godtar den bare når `Origin` er den samme som tilgangen ble gitt til. Dette er samme mønster som «Logg inn med …»-knapper bruker, og det trenger ingen tredjepartskapsel.

Alternativer som er vurdert:
- iframe fra haven.digipomps.org: trenger `SameSite=None`-kapsel og at Safari spør personen hver gang (Storage Access). I dag sperret av `X-Frame-Options: DENY`. Ikke anbefalt.
- Vise siden fra en digipomps.org-adresse: virker for våre egne sider (bestilt for hologramrommet), men ikke for andres nettsider.

**Iterasjon 2 (godkjent 2026-12-18 12:24Z):** `UNDERSOKELSE_butler-i-div_codex-astra.md` (gpt-6.3-astra, 2026-12-18) viser at tilgangen ikke kan holdes trygt i vertssidens JavaScript (closure, objekt eller Worker): vertsskript kan endre `fetch`, `postMessage` og prototyper, eller fange tilgangen før komponenten laster. Forslaget er at div-en på nettstedet inneholder en iframe fra en HAVEN-opprinnelse. Butler-klienten, samtalen og tilgangen ligger i rammen. Vertssiden får et lite JavaScript-objekt (åpne, lukke, tema, tilby valgt tekst) over en MessageChannel. Innloggingsvinduet sender en engangskode (PKCE) direkte til rammen, ikke til vertssiden, og tilgangen bindes til en ikke-eksporterbar nøkkel (DPoP). Vertssiden kan da ikke lese samtale, utkast eller tilgang, men kan fortsatt skjule, flytte eller etterligne panelet; handlinger med følger for andre krever bekreftelse i et HAVEN-vindu. Dette endrer formålene innlogging og avgrenset-tilgang, og er Kjetils valg.

Det personen må vite (iterasjon 1): skript på det godkjente nettstedet kan bruke tilgangen mens siden er åpen. Derfor bare godkjente nettsteder, kort levetid og tilbaketrekking.

## 2. Avgrensning og avhengigheter

Hva dette IKKE er:
- Ikke innlogging i hele HAVEN på andres nettsted, bare Butler-panelet.
- Ikke deling av sideinnhold med Butler uten at personen gjør det (som i dag).
- Ikke en åpen tjeneste for hvem som helst: nettsteder må godkjennes.

| Kapabilitet | Kilde (fil) | Avgrensning | Må virke før test? |
|---|---|---|---|
| Butler-komponenten på annen opprinnelse | CellScaffold Public/js/butler-widget.js | bruker kapsel i dag; skal få Bearer-vei | ja |
| Innlogging og passkey på haven.digipomps.org | VaporJWTAuth.swift | uendret | ja |
| Opprinnelsesliste | HAVEN_BUTLER_PANEL_ORIGINS, ButlerPanelOriginPolicy | gjenbrukes som liste over godkjente nettsteder | ja |
| Testparet hos Deploy | HAVEN-Deploy/_handoff/SVERM | innlogget prøve i Safari og Chrome | ja |

## 3. Forventningskontrakt — «Det du kommer til å se»

Én rad per leveranse. Dette er det eneste som teller som fremdrift etter G2.
**GUI-oppgave:** hver flate og hver viktig tilstand (tom, fylt, feil) må ha et rendret bilde i `images/` som Kjetil har godkjent før G1-GUI. Porthole-preview av skeleton-JSON når formatet tillater det; ellers mockup med eksplisitt liste over hva dagens skeleton ikke kan rendre.
| Leveranse | Type (bilde / fil / testutdata / kjørende flate) | Hvor | Referanse (images/…-v1.png osv.) | Godkjent |
|---|---|---|---|---|
| Panelet på et annet nettsted, utlogget, med «Logg inn med HAVEN» | bilde | images/ | panel-utlogget-v1.png | nei |
| Innloggingsvinduet med samtykke (nettstedets navn, hva det får, varighet) | bilde | images/ | samtykke-v1.png | nei |
| Panelet innlogget i hologramrommet på librarian.haven.nexus | bilde, så kjørende flate | images/, https://librarian.haven.nexus/Hologramrom/ | panel-innlogget-v1.png, panel-innlogget-mobil-v1.png | nei |
| Oversikt over tilkoblede nettsteder i Min Butler, med «Trekk tilbake» | bilde | images/ | oversikt-v1.png | nei |
| Innloggingsprøve med testparet i Safari og Chrome, tredjepartskapsler blokkert | testutdata | TESTRESULT.md#innlogging | | nei |
| Én dokumentasjonsside: slik legger et nettsted inn Butler | fil | CellScaffold docs | | nei |

## 4. Tilknyttede formålspakker og lærdommer (auto fra purpose_dev.py lookup)

## Formålspakker som festes
- **pkg.std.everything-works** — Alt skal virke (standard kvalitetsport)
    - purpose://quality.build-and-regression: Alle berørte mål bygger og eksisterende tester passerer uten at tester er fjernet eller svekket.
        - test test.build [command]: Bygg alle berørte mål. → TESTRESULT.md#build
        - test test.regression [command]: Kjør hele eksisterende testmengde. → TESTRESULT.md#regression
    - purpose://quality.docs-in-same-change: Alle dokumenter som beskriver endret oppførsel er oppdatert og datert 'Last verified against code'.
        - test test.docs-updated [inspection]: Hver endret kontrakt/atferd har tilsvarende doc-diff. → ACCEPT.md#docs
    - purpose://quality.work-is-visible: Oppgavemappen har oppdatert STATUS.md med gate-tilstand, og et eventuelt planbytte er datert og begrunnet.
        - test test.status-current [inspection]: STATUS.md speiler faktisk tilstand. → ACCEPT.md#status
    - artefakt FORMAALSSPEC.md (port G1): Godkjent formålsspesifikasjon.
    - artefakt PLAN.md (port G2): Arbeidspakker 1:1 mot bladformål.
    - artefakt TESTRESULT.md (port G3): Utdata fra alle avledede tester.
    - artefakt ACCEPT.md (port G3): Forventning mot faktisk, per leveranse.
    - artefakt STATUS.md (port G3): Gate-tilstand og planbytter.
- **pkg.std.gui-surface** — GUI-flate (bilde før kode)
    - purpose://gui.expectation-agreed-before-build: Et rendret bilde per flate/tilstand er godkjent av Kjetil og lagret som referanse i oppgavemappen.
        - test test.gui.reference-image-exists [artifact]: Godkjent referansebilde finnes for hver flate og hver viktig tilstand (tom, fylt, feil). → images/
    - purpose://gui.parity-with-approved-image: Screenshot av faktisk flate ligger side om side med referansebildet i ACCEPT.md, og alle avvik er enten rettet eller godkjent av Kjetil med begrunnelse.
        - test test.gui.parity [inspection]: Side-om-side referanse/faktisk per flate. → ACCEPT.md#parity
    - purpose://gui.surface-loads-in-time: Flaten er synlig innen terskelen angitt i FORMAALSSPEC.md (standard 5 s) på det avtalte miljøet.
        - test test.gui.load-time [measurement]: Lastetid ≤ terskel, tre forsøk. → TESTRESULT.md#load-time
    - purpose://gui.ways-in-are-reachable: SkeletonReachabilityAudit rapporterer ingen elementer som aldri kan sees, og handlingene FORMAALSSPEC §3 navngir finnes i reachableActionKeypaths.
        - test test.skeleton.no-unreachable-elements [command]: Ingen flate har elementer som aldri kan sees; funn navngir handlingene som gaar tapt. → TESTRESULT.md#reachability
        - test test.skeleton.purpose-actions-reachable [inspection]: Hver handling forventningskontrakten (§3) navngir finnes i flatens reachableActionKeypaths. → ACCEPT.md#ways-in
    - artefakt images/ (port G1-GUI): Godkjente referansebilder, ett per flate og tilstand.
    - artefakt skeleton/ (port G1-GUI): CellConfiguration/skeleton-JSON som bildet er rendret fra. Er bildet en mockup i stedet for Porthole-preview, kreves i stedet en renderingserklæring i images/README.md som lister hva skjelettet ikke kan rendre.
- **pkg.std.cell-contract** — Cellekontrakt
    - purpose://cell.contract-explicit: Book/<celle>_contract_v<n>.json finnes, og en validator kjører grønt på alle fixtures.
        - test test.cell.contract-fixtures [command]: Kjør kontraktvalidator mot positive/negative fixtures. → TESTRESULT.md#contract
    - purpose://cell.authorization-honours-keypath: Negative tester viser at feil requester, feil keypath og purpose://prompt.unknown alle avvises.
        - test test.cell.auth-negative [command]: Feil requester / feil keypath / ukjent formål avvises. → TESTRESULT.md#auth
    - purpose://cell.no-empty-stubs: Ingen endepunkt i kontrakten er implementert som no-op uten status 'not-implemented'.
        - test test.cell.stub-scan [inspection]: Liste alle no-op-handlere og avstem mot Gap_Analysis.md. → ACCEPT.md#stubs
    - artefakt contract/ (port G2): Kontrakt-JSON + fixtures (kan være lenke til Book/).
- **pkg.std.cell-combination** — Cellekombinasjon og dataflyt
    - purpose://cells.dataflow-declared: dataflow.md (eller .graffle/.json) finnes med alle kanter navngitt med endepunkt/event.
        - test test.cells.dataflow-matches-contracts [inspection]: Hver kant i dataflow finnes i en kontrakt. → PLAN.md#dataflow
    - purpose://cells.capabilities-declared-with-boundary: FORMAALSSPEC.md §2 lister hver antatt kapabilitet med kildefil og hva den ikke dekker.
        - test test.cells.capability-audit [inspection]: Alle kapabilitetspåstander har audit-status retrieved. → FORMAALSSPEC.md#audit
    - artefakt dataflow.md (port G2): Diagram + kant-tabell.

## Lærdommer du må lese før dekomponering
- **lesson.text-ux-is-not-design** (2026-05-06, major): Kjetil forventet en helt annen flate enn den som ble vist; den tekstlige UX-beskrivelsen var godkjent, bildet var det ikke.
    - forebygging: Rendret bilde (Porthole-preview eller mockup) godkjennes før implementering; bildet er akseptansereferanse.
- **lesson.parity-was-correctness-not-decoration** (2026-05-06, major): Parity-audit mellom Porthole og Binding viste at problemet ikke var manglende dekorasjon, men produktkorrekthet (feil oppførsel).
    - forebygging: Akseptanse sammenligner både bilde og oppførsel (knapper trigger keypaths, felt tar input) — begge i ACCEPT.md.
- **lesson.surface-load-alias-miss** (2026-08-24, blocker): Flatelasting tok 46 541 ms (klientens 45 s-timeout) ved bom, 5 000 ms ved treff; målingen 10.08 målte en mislykket lasting.
    - forebygging: Mål lastetid tre ganger og sjekk logg for navnebom før en flate erklæres ferdig; aliaser må løses server-side eller ikke brukes.
- **lesson.cellscaffold-two-holes** (2026-09-01, blocker): CellScaffold har tomme booking-/concierge-stubber og autorisasjon som kaster nøkkelstien og bare sjekker eierskap.
    - forebygging: Ikke porter celler fra CellScaffold til PalazzoScaffold uten å lukke begge hullene; test.cell.auth-negative og test.cell.stub-scan må være grønne.
- **lesson.unresolvable-condition-is-invisible** (2026-09-05, blocker): Relasjoner-flaten viste tittel og ingen vei inn: ingen filopplasting, ingen knapper. Alle tester gronne.
    - forebygging: SkeletonReachabilityAudit kjores over hver flate; test.skeleton.no-unreachable-elements feiler med elementene som aldri kan sees og handlingene som gaar tapt med dem. Betingelser hoerer hjemme inne i List/Grid/Reference-rader, der radens verdi sendes videre; ellers skal cellen avgjore og innhold bindes.
- **lesson.scaffold-without-porthole-host-has-no-preview** (2026-09-07, minor): G1-GUI måtte bruke mockups rendret fra skeleton-JSON; ekte Porthole-preview var umulig.
    - forebygging: For scaffolds uten Porthole-vert: (1) images/README.md må si eksplisitt at bildene er mockups og hva skeleton ikke kan rendre, (2) paritet (test.gui.parity) planlegges som egen slice med kjørende scaffold + Binding/Porthole via bridge, ikke som del av implementeringsjobben.
- **lesson.a-conditional-artifact-must-still-cost-something** (2026-09-18, minor): purpose_dev.py validate ble rød på PDD_entitetsdata-egen-kontroll fordi artefaktet 'skeleton/' manglet, selv om G1-GUI var godkjent på bilder Kjetil faktisk hadde sett. Pakken beskrev artefaktet som påkrevd «når Porthole-preview er brukt»; validatoren krevde det alltid.
    - forebygging: Et betinget krav oppfylles av et *annet krav*, aldri av et fravær. Feltet 'satisfiedByDeclaration' peker på en fil og en overskrift og krever minst ett punkt under den: enten viser du skjelett-JSON-en bildet er rendret fra, eller du skriver ned hva skjelettet ikke kan rendre. Begge tvinger frem spørsmålet «kan flaten dette?». Feilmeldingen navngir begge veier ut. Sjekket begge veier: rød uten erklæring, grønn med.
- **lesson.location-is-not-ownership** (2026-09-22, major): dataflow.md begrunnet at AIGateway matte ligge i appen med at «en gateway utenfor entiteten gjor prompten til noen andres data». Kjetil: en celle i skyen som eies av meg er pr definisjon innenfor min entitet.
    - forebygging: Regelen er uniform og gjelder alle scaffolds likt: ingen andre, scaffold-admin inkludert, nar data ELLER funksjonalitet i en celle jeg eier uten en Agreement som sier det. Et vern som bare gjelder skyen er et tegn pa at grensen er tegnet feil. Negative tester skal kjores i begge oppsett, lokalt og sky, og gi samme svar — og de skal dekke handlinger, ikke bare felter. Den positive motsatsen ma ogsa testes: en Agreement apner nayktig sitt eget omfang.
- **lesson.lookup-again-when-a-surface-is-added** (2026-09-24, major): De nye seksjonene i «Utvid entiteten» (B10) var portet på synlighet med rot-scope, og listen med verktøyets forespørsel forsvant — samme feil som lesson.unresolvable-condition-is-invisible fra 05.09.
    - forebygging: For hver ny eller endret skjelettflate: kjør `purpose_dev.py lookup --tags skeleton gui` før utformingen, og `BindingTests/CellConfigurationVerifierXCTest/testNoLocalSurfaceHidesItsOwnWaysIn` + `testPersonalCopilotLocalSurfacesLoadWithoutReferenceFailures` før flaten vises eller committes.
- **lesson.picker-state-keypath-is-read-and-written** (2026-09-24, minor): Velgeren «Verktøy» i «Gi tilgang» sto på «Velg verktøy» selv om cellen hadde valgt verktøyet.
    - forebygging: `selectionStateKeypath` skal være en nøkkel cellen både leser (`{selected}`) og skriver; test rundturen (`pickerSelectionRoundTrips`).
- **lesson.sketch-assumed-a-renderer-it-did-not-have** (2026-09-25, major): Skissen v2 (HTML) var venstrestilt, men «Utvid entiteten» i HAVEN viste all tekst sentrert, også etter at hAlignment «leading» var satt.
    - forebygging: Før en skisse godkjennes: finn CellProtocol-committen HAVEN-bygget bruker, les hvordan Text/VStack/HStack rendres der, og list i §3 hva den ikke kan (her: venstrestilt tekst). Et HTML-bilde er ikke bevis for at rendreren kan det samme.
- **lesson.maxwidthinfinity-also-stretches-height** (2026-09-25, minor): En tekst i en listerad ble kuttet med «…» etter fem linjer når en HStack med wrap og maxWidthInfinity sto i samme rad; uten maxWidthInfinity ble teksten hel.
    - forebygging: Ikke sett maxWidthInfinity på elementer i listerader. Se etter «…» i skjermbildet av hver rad med lang tekst, i et smalt vindu.
- **lesson.wrap-gives-each-item-its-ideal-width** (2026-09-25, minor): Knappen «Par agenten med denne HAVEN-en» gikk ut over kortet og ble klippet i et smalt vindu.
    - forebygging: Knapper i vanlig HStack, som kan krympe og bryte teksten; wrap bare for korte merkelapper. Se på flaten i et smalt vindu før den vises fram.
- **lesson.empty-list-keeps-its-slot** (2026-09-25, minor): Tomme lister og tomme tekster ga store hull i «Utvid entiteten».
    - forebygging: Én liste per kort, der cellen bestemmer radene (`kind`) og en rad med en kort linje står der det ellers ville vært tomt. Ingen faste høyder på lister, og ingen tekst på toppnivå som kan bli tom.
- **lesson.text-field-sends-a-string** (2026-09-25, major): Adressefeltet i «Utvid entiteten» kunne aldri starte en forespørsel: Enter ga alltid «Si hvilket scaffold dette gjelder — `audience` …».
    - forebygging: For hvert tekstfelt: en kontraktstest som sender feltets egen payload (.string) til targetKeypath og venter et svar som ikke er feil.
- **lesson.placeholder-example-leaks-into-judgement** (2026-09-28, minor): I «Dommerbenken — chat» v2 var plassholderen i fritekstfeltet «f.eks. «status på prosjektet»». Kjetil skrev nøyaktig «status på prosjektet» som sin egen tolkning i to av tretti saker («hvor står vi nå på prosjektet», «hva står igjen»). Eksempelet var hentet fra meningen til en sak i settet.
    - forebygging: Eksempler, plassholdere og hjelpetekst i en dommerflate skal hentes fra et domene som ikke finnes i settet, og testes: ingen sak i settet skal ha gold hvis tittel eller alias overlapper eksempelteksten. Rapporter saker der dommerens fritekst er lik eksempelet som svakere.
- **lesson.approved-image-had-no-way-to-be-photographed-on-the-live-page** (2026-10-06, minor): Telefonbildet som ble godkjent ved G1-GUI, kunne ikke få et skjermbilde fra nett ved siden av seg ved G3: nettleserverktøyet holder vinduet på 1280 punkter, og siden nekter å bli vist i en ramme.
    - forebygging: Ved G1-GUI står det for hvert bilde hvordan motstykket på nett skal tas ved G3, og veien er prøvd én gang mot siden slik den står. Kan et bilde ikke tas, sies det ved G1-GUI. Test: hvert godkjent bilde har en navngitt opptaksvei som har gitt en fil.
- **lesson.render-candidate-skeleton-with-the-web-renderer-before-g1-gui** (2026-10-02, major): G1-GUI-bilder har vært mockups (butler-PDD-en) eller krevd en kjørende CellScaffold med Porthole-preview. Begge gir enten feil piksler eller en byggerunde før Kjetil får se noe.
    - forebygging: For en ny flate: eksporter de to filene fra CellScaffold origin/main (md5 i images/README.md), rendre kandidat-skjelett-JSON med eksempeldata i Playwright/Chromium (images/render.js i PDD_lister), lagre bildene som G1-GUI-referanse og mål oppførsel (onAction-payloads) i samme kjøring. Etter implementering: en test som krever at Swift-fabrikken gir kanonisk byte-lik JSON som fixturen bildet ble rendret fra, og en ny render fra cellens ekte state med pikseldiff mot referansen. PDD_lister: 0 piksler avvik på tre flater.
- **lesson.gui-image-number-from-another-source** (2026-11-17, minor): G1-GUI-bildet for dekningsvisningen sa «21 elementer»; den bygde flaten sa 19. Oppdaget i ACCEPT (parity), ikke før.
    - forebygging: Hvert tall i et G1-GUI-bilde regnes av samme kode og samme data som flaten kommer til å bruke, eller merkes som plassholder i §3 med kilden oppgitt. Sammenlign tallene i bildet mot datakilden før bildet sendes til godkjenning.
- **lesson.placeholder-text-in-approved-image** (2026-11-17, minor): Dialogen i det godkjente bildet viste rapportnavnet «coverage/spillverksted-2026-11-09.json»; den bygde flaten viser kjørerens ekte reportRef «playwright/purpose-driver». Avviket måtte godkjennes i ettertid.
    - forebygging: Ingen oppdiktede strenger i et G1-GUI-bilde: bruk den verdien kjøreren faktisk skriver, eller sett «eksempel» synlig i bildet og list strengen i §3 som noe som vil endre seg.

## Book 23-noder som kan være forelder/gjenbruk (leksikalsk forslag, verifiser)
- purpose://copilot.explain-own-capabilities [candidate] — Fortell meg hva du kan hjelpe med
- purpose://game-workshop.platform [candidate] — Eget scaffold? Ikke nå
- purpose://game-workshop.platform.no-new-scaffold-yet [candidate] — Ingen nytt scaffold nå, men egen sandkasse for spill
- purpose://gui.quality.functional-accessible [active] — Functional accessible GUI
- purpose://scaffold.join [candidate] — Bli med i eller installere et scaffold
- purpose://scaffold.operations [candidate] — Scaffold operations
- purpose://scaffold.operations.owner-bootstrap [candidate] — Scaffoldet får en stabil eier ved første oppstart
- purpose://sdg.food-security-and-nutrition [candidate] — Food Security and Nutrition
- purpose://workbench-assistant.select-tools-by-purpose [candidate] — Velger verktøy og GUI-elementer ut fra formål

## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.myk.ende-til-ende | purpose://butler-myk-integrering.root | Testparet åpner hologramrommet på librarian.haven.nexus, logger inn i panelet og sender én melding til Butler uten å forlate siden | TESTRESULT.md#ende-til-ende | venter |
| test.myk.innlogging | purpose://butler-myk-integrering.innlogging | Playwright i Safari (WebKit) og Chrome med tredjepartskapsler blokkert: «Logg inn med HAVEN» → vindu → innlogget panel | TESTRESULT.md#innlogging | venter |
| test.myk.samtykke | purpose://butler-myk-integrering.samtykke | Avslag i vinduet gir ingen tilgang og panelet forblir utlogget; godta viser nettstedets navn | TESTRESULT.md#samtykke | venter |
| test.myk.avgrensning | purpose://butler-myk-integrering.avgrenset-tilgang | Tilgangen avvises fra en annen Origin, etter utløp, etter tilbakekalling og mot andre API enn Butlers; den finnes ikke i kapsel eller localStorage | TESTRESULT.md#avgrensning | venter |
| test.myk.godkjente-sider | purpose://butler-myk-integrering.godkjente-sider | Vinduet åpnet fra en opprinnelse som ikke står i lista sender ingen tilgang | TESTRESULT.md#godkjente-sider | venter |
| test.myk.tilbaketrekking | purpose://butler-myk-integrering.oversikt | Trekk tilbake i Min Butler; neste kall fra nettstedet gir 401 og panelet viser «Logg inn med HAVEN» | TESTRESULT.md#tilbaketrekking | venter |
| test.myk.innbygging | purpose://butler-myk-integrering.innbygging | En tom testside med bare script-elementet og div-elementet fra dokumentasjonen viser panelet | TESTRESULT.md#innbygging | venter |
| test.myk.ingen-polling | purpose://butler-myk-integrering.ingen-polling | Tell nettverkskall og tidtakere i 600 s uten handling: forventet 0; diff-sjekk for polling-mønstre | TESTRESULT.md#ingen-polling | venter |
| test.build | purpose://quality.build-and-regression | Prosjektets byggkommando (xcodebuild / swift build / pytest) — angis i PLAN.md. | TESTRESULT.md#build | venter |
| test.regression | purpose://quality.build-and-regression | Prosjektets testkommando; sammenlign antall tester før/etter. | TESTRESULT.md#regression | venter |
| test.docs-updated | purpose://quality.docs-in-same-change | Les diff; kryss av i ACCEPT.md. | ACCEPT.md#docs | venter |
| test.status-current | purpose://quality.work-is-visible | Sammenlign STATUS.md med filene i mappen. | ACCEPT.md#status | venter |
| test.gui.reference-image-exists | purpose://gui.expectation-agreed-before-build | purpose_dev.py validate sjekker images/ mot FORMAALSSPEC.md §3. | images/ | venter |
| test.gui.parity | purpose://gui.parity-with-approved-image | Screenshot fra Porthole/Binding i samme viewport som referansen; lim inn i ACCEPT.md. | ACCEPT.md#parity | venter |
| test.gui.load-time | purpose://gui.surface-loads-in-time | Stoppeklokke/logg-tidsstempel; noter alle tre tider. | TESTRESULT.md#load-time | venter |
| test.skeleton.no-unreachable-elements | purpose://gui.ways-in-are-reachable | xcodebuild -only-testing:BindingTests/CellConfigurationVerifierXCTest/testNoLocalSurfaceHidesItsOwnWaysIn | TESTRESULT.md#reachability | venter |
| test.skeleton.purpose-actions-reachable | purpose://gui.ways-in-are-reachable | Sammenlign §3-radene mot SkeletonReachabilityAudit.reachableActionKeypaths(skeleton). | ACCEPT.md#ways-in | venter |
| test.cell.contract-fixtures | purpose://cell.contract-explicit | python3 checks/validate_contract.py | TESTRESULT.md#contract | venter |
| test.cell.auth-negative | purpose://cell.authorization-honours-keypath | Tre enhetstester navngitt etter tilfellet. | TESTRESULT.md#auth | venter |
| test.cell.stub-scan | purpose://cell.no-empty-stubs | Søk i berørte filer; skriv listen i ACCEPT.md. | ACCEPT.md#stubs | venter |
| test.cells.dataflow-matches-contracts | purpose://cells.dataflow-declared | Tabell kant→kontrakt i PLAN.md. | PLAN.md#dataflow | venter |
| test.cells.capability-audit | purpose://cells.capabilities-declared-with-boundary | Tabell i FORMAALSSPEC.md §0. | FORMAALSSPEC.md#audit | venter |

## 6. Åpne spørsmål til Kjetil

1. Mekanisme: innloggingsvindu som sender en kortlivet tilgang til siden (anbefalt), eller iframe med tredjepartskapsel (Safari spør hver gang)?
2. Hvor lenge skal tilgangen vare før personen må logge inn på nytt: til fanen lukkes, eller høyst én time? Anbefalt: til fanen lukkes, høyst én time.
3. Hvem godkjenner et nytt nettsted på lista? Anbefalt: bare du, og lista ligger i oppsettet på prod som i dag.

## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-12-18 | Opprettet fra Kjetils ønske 11:48Z, med funn i koden og forslag til mekanisme | Claude (hologramrom-tråden) |
| 2 | 2026-12-18 | Iframe i div-en, tilgang bare i rammen (Codex-undersøkelsen); godkjent av Kjetil 12:24Z med krav om sikkerhetsvurdering | Claude |
| 1 | 2026-12-18 | G1 godkjent 12:06Z med anbefalingene i §6; fem bilder til G1-GUI | Claude |
