# Formålsspesifikasjon — Hologramrommet hos Bibliotekaren

Oppgavemappe: `PDD_hologramrom-bibliotekaren_2026-12-17` · Opprettet 2026-12-17 · Iterasjon 2 (ikke godkjent)

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

Kjetil, 2026-12-17 15:33:48Z:

> Jeg synes vi skal lage noe gøy til jul til studentene. Men det skal ikke være julete da dette skal brukes hele året. Inspirert av Bibliotekarens hus og The Council og small wonders - samt juleselskapet til Losen og Lille Robot. Jeg vil at du skal komme inn igjennom en portal til et sted hvor gulvet er en stor rund plattform av svart marmor med rekkverk og ornamenter med mønster i hvit marmor som blyantegningen.  Designmessig skal du la deg inspirere av moebius comics og juan gimenez art. Midt på plattformen er det en hologramfremviser som når de ankommer viser en 3D graf modell av alle cellene Bibliotekaren vet noe om. Illustrer både instansierte,  persisterte men ikke instansierte celler, absorb / attach koblinger, koblinger til en Identitet - men entiteten er naturligvis skjult - bortsett fra  kanskje våre robot personer om de vil - gruppér etter server, kontainer og tjeneste. Koblingene kan se litt ut som gjennomsiktige nervetråder. interaksjon med en celle åpner er flate som beskriver alle cellens opplysninger som forespørreren har tilgang til. Dette er alle interfacene, kontrakt template, formål og statestikk som flowmeldinger inn og ut pr sek. set/get forespørsler, hvilke flater den er brukt i, kanskje etterhvert minne forbruk og antall aktive tråder.  Vi starter med syntetiske data men på sikt er ambisjonen live data. Vi kan f.eks hente fra INTR: loggmeldinger.  Cellene bør se litt ut som avlange gjennomsiktige celler med en svak glød fra kjernen - som kan bli litt sterkere når den jobber. koblingene bør også vise pakker med svakt lys som beveger seg igjennom nerve tråden. Bruk gjerne både rådgivere for å diskutere ulike sider av prosjektet og Blender til  å lage fete modeller. (Har masse modeller du kan bruke eller la deg inspirere av her: /Volumes/Backup/3DPrint/Modeller) Sjekk at vi har installert alle relevante Blender skills, spill og 3D skills i både Claude og Codex.  Hologram fremviseren har et kontrollpanel hvor brukeren kan velge å se book 23 eller andre sider av korpus. VIs også figurer og tegninger som bibliotekaren kan forklare. Vurder om vi kan bruke https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/ for sanntids snakking med bibliotekaren - eller andre modellhjelpere.

(Vedlegg: blyanttegning av en skikkelse på en trone, innrammet av keltiske flettebånd: mørke felt med lyse linjemønstre. Tegningen er referansen for ornamentmønsteret, ikke en bestilling av figuren.)

Kjetil, 2026-12-17 15:36:37Z:

> en bruker må kunne peke på en celle eller formål og få detaljer og snu på hologrammet eller velge et tema med en klynge av celler eller formål.

| Påstand i intensjonen / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| «Bibliotekarens hus» finnes og har en vei videre til andre rom | retrieved | `ParticleGenerator/prototypes/ashen_arena/Council/house.mjs` (legger knappen «A Council of Small Wonders →» inn i husets statiske Manifold-side på bibliotekarens domene); `Council/publication.json` |
| «The Council» og «small wonders» er ett verk: «A Council of Small Wonders» (Rådssalen) | retrieved | `ashen_arena/HAVEN-A-Council-of-Small-Wonders.html`, `ashen_arena/Raadssalen.html`, `Council/HAVEN.md` (status 14.12) |
| Rådssalen og kiosken er three.js-sider i én HTML-fil, publisert statisk | retrieved | `Council/room.mjs` (`import * as T from 'three'`), `Kiosk/README.md` |
| Juleselskapet til Losen og Lille Robot er Stjerneverkstedet (Codex 01a28384, ParticleGenerator 266c54f2) | retrieved | `Losen/leveranser/julebord-2026/LOSEN-DESIGNRAAD-VERDEN.md`, `TEKNISK-KVITTERING.md` |
| Det finnes en graf over celler med tilstand instansiert / persistert / kjent på avstand, identitet og scaffold | retrieved | CellProtocol `origin/main:Sources/CellBase/Cells/CellResolver/CellAccessGraphContracts.swift` (nodetyper `identity, cell, scaffold, proof, source, entityContext`); CellScaffold `origin/main:Sources/App/Cells/EntityGraph/EntityCellGraphCell.swift` (klynger `active`, `persisted`/`registeredPersistent`, `remoteKnown`, identitet, scaffold; Mermaid-utdata) |
| Grafen har absorb- og attach-koblinger | **contradicted** | Kanttypene er `ownsCell, hasAccessToCell, sameEntityAs, runsOnScaffold, publishesProjection, referencesCell, derivedFromAgreement, observedViaFlow, authorizedByGrant, revokedBy`. Absorb og attach finnes ikke som egne kanter. Funn: må legges til i grafen før live data, se F3.5. |
| Grafen grupperer etter server, kontainer og tjeneste | **contradicted** | Bare `scaffold` finnes som gruppering. Server og kontainer finnes ikke i grafen. Funn, se F3.5. |
| Grafen er «alle cellene Bibliotekaren vet noe om» | recalled | Dagens graf er per entitet (eierens), ikke Bibliotekarens. Hva Bibliotekaren skal «vite» (dokumentkorpus, katalog, live resolver) avgjøres i F3.1. |
| INTR:-loggmeldinger finnes og har handling, kilde, mål og forespørrer | retrieved | CellProtocol `origin/main:Sources/CellBase/Cells/CellResolver/CellResolver.swift:3431`: `INTR:<action>:<param>:<sourceID>:<targetID>:<identityID>:<tidsstempel>` via `CellBase.diagnosticLog(domain: .flow)`. Inneholder identitets-UUID: må aldri vises rått (F5). |
| Book 23 og resten av korpuset finnes i maskinlesbar form | retrieved | `Book/23_Purpose_Knowledge_Base.md`, `Book/haven_purpose_knowledge_base_v0.json`, `Book/book_catalog.json` |
| En celle kan vise «alle opplysninger forespørreren har tilgang til» | recalled | Prinsippet (tilgang bare via Agreement-vilkår) er HAVENs regel; at hver celle eksponerer interfaces, kontraktmal, formål og statistikk i ett lesbart svar er ikke kontrollert. F4. |
| Blender er installert | retrieved | `/Applications/Blender.app`, `Blender 5.1.1` (målt `--version`) |
| Blender-, spill- og 3D-skills i Claude og Codex | retrieved: **ingen** | `~/.claude/skills` (43 HAVEN-skills, ingen 3D), `~/.codex/skills` (inkl. `screenshot`, `sora`, `pdf`; ingen 3D/Blender). Tredjeparts `blender-mcp` finnes, men kjører modellskrevet kode i Blender uten vern. F9. |
| Modellene i `/Volumes/Backup/3DPrint/Modeller` kan brukes | retrieved (innhold) / unavailable (lisens) | `OVERSIKT.md`: DnD-sett (69 figurer), Miniatyrfolk (1286), Dekor (hjort, verandagås, dragekonsoll, vegghylle). Lisensene er ikke lest. De brukes bare som inspirasjon og i lokale renders til lisensen er sjekket. |
| Gemini Transcribe kan gi sanntidsprat | retrieved (delvis) | Googles innlegg 10.12.2026: Gemini Transcribe Live 1 (strømming, 88 språk) og Transcribe 1 (opptak, 93 språk). Bare tale til tekst. Norsk er ikke nevnt. Ingen latenstall, pris eller databehandlingsvilkår i innlegget. Tale-til-tale er Gemini Live 1 / Live Duplex 1 (ikke lest). F7. |

## 1. Formålstre

Rotformål: Masterstudentene (Sara og Ronny, begge på Mac) får et sted de har lyst til å gå tilbake til, der de ser hvordan HAVEN henger sammen og kan spørre Bibliotekaren om det de ser. Hele året, ikke julete.

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://hologramrom-bibliotekaren.root | Hologramrommet hos Bibliotekaren | purpose://learn | service | gui | En student går fra Bibliotekarens hus inn i rommet og løser én sammenhengende oppgave: velger temaet Korrespondanse, finner en aktiv celle, følger en lyspakke, åpner kontrakten og spør Bibliotekaren hvorfor forbindelsen finnes; etterpå forklarer studenten med egne ord formål, tilstand og forbindelser for en celle hun ikke har sett før | test.rot.studentoppgave: opptak av Sara eller Ronny (eller testparet) på egen Mac fra husets inngang, forklaringen holdt mot en fasit skrevet før prøven | candidate |
| purpose://hologramrom-bibliotekaren.ankomst | Ankomst gjennom portalen | purpose://hologramrom-bibliotekaren.root | service | gui | Fra Bibliotekarens hus fører en portal til plattformen; ankomsten tar under 5 s og hologrammet tennes når studenten kommer | test.ankomst.portal, test.gui.load-time | candidate |
| purpose://hologramrom-bibliotekaren.ankomst.dor-i-huset | En dør i huset, ikke en ny adresse | purpose://hologramrom-bibliotekaren.ankomst | service | gui | Husets side får én ny inngang på samme måte som «A Council of Small Wonders →», og huset ellers er urørt | test.ankomst.hus-urort | candidate |
| purpose://hologramrom-bibliotekaren.plattform | Plattformen av svart marmor | purpose://hologramrom-bibliotekaren.root | service | gui | En stor rund plattform av svart marmor med rekkverk, og ornamenter i hvit marmor med flettebånd etter blyanttegningen; stil etter Moebius og Juan Giménez (klare linjer, store rom, varme/kalde flater), ikke julete | test.plattform.bilde (G1-GUI), test.plattform.ikke-julete | candidate |
| purpose://hologramrom-bibliotekaren.hologram | Hologrammet viser cellegrafen | purpose://hologramrom-bibliotekaren.root | service | gui | Midt på plattformen står en fremviser som viser cellene i 3D, gruppert etter server, kontainer og tjeneste | test.hologram.klynger | candidate |
| purpose://hologramrom-bibliotekaren.hologram.celler | Cellene ser ut som celler | purpose://hologramrom-bibliotekaren.hologram | service | gui | Avlange gjennomsiktige, organiske celler (myk form, svak pulsering) i et rom med dybde (tåke, parallakse, lys som faller av med avstand) med kjerne som gløder svakt; gløden øker med aktivitet (flowmeldinger/s): ved tre kjente nivåer er kjernen målbart lysere for hvert nivå. Instansierte og persisterte-men-ikke-instansierte celler skilles uten å lese tekst | test.hologram.tilstand-skilles, test.hologram.glod-niva | candidate |
| purpose://hologramrom-bibliotekaren.hologram.nervetraader | Koblingene er nervetråder med lyspakker | purpose://hologramrom-bibliotekaren.hologram | service | gui | Absorb, attach og identitetskoblinger er gjennomsiktige tråder med hver sin tegning; svake lyspakker går i flytretningen, i takt med meldingene. Fem personer kjenner igjen minst 9 av 10 koblingstyper og flytretninger uten etiketter. Tilkobling og frakobling (absorb/attach) animeres: når en celle starter flow, vokser tråden raskt og buktende fram til abonnenten (under 1 s), og trekker seg tilbake ved frakobling | test.hologram.koblingstyper, test.hologram.pakker-folger-data, test.hologram.vekst-animasjon | candidate |
| purpose://hologramrom-bibliotekaren.hologram.skjult-entitet | Entiteten er skjult | purpose://hologramrom-bibliotekaren.hologram | service | gui | En identitetskobling ender i et anonymt merke; ingen entitet, navn eller UUID vises. Robotpersonene (Losen, Lille Robot, Kallimachos, Iris, Xenia) vises med navn bare når de selv har sagt ja | test.hologram.ingen-uuid, test.hologram.robot-samtykke | candidate |
| purpose://hologramrom-bibliotekaren.utforske | Peke, snu og velge tema | purpose://hologramrom-bibliotekaren.root | service | gui | Studenten kan snu og zoome hologrammet, peke på en celle eller et formål og få detaljer (for et formål: tittel, mål, forelder og tilknyttede celler, holdt mot fasit, også etter rotasjon), og velge et tema som samler en klynge celler eller formål romlig; mus, tastatur og styreflate på Mac; merkelappene kan slås av og på | test.utforske.snu, test.utforske.pek, test.utforske.tema, test.utforske.merkelapper | candidate |
| purpose://hologramrom-bibliotekaren.celleflate | Flaten for én celle | purpose://hologramrom-bibliotekaren.root | service | gui | Å peke på en celle åpner en flate med interfaces (keypaths), kontraktmal, formål, flowmeldinger inn/ut per sekund, set/get-forespørsler og hvilke flater cellen brukes i; senere minne og tråder | test.celleflate.felter | candidate |
| purpose://hologramrom-bibliotekaren.celleflate.bare-tilgang | Bare det forespørreren har tilgang til | purpose://hologramrom-bibliotekaren.celleflate | service | gui | Bare felt forespørrerens avtale gir lesetilgang til når klienten, skjermen, mellomlageret og Bibliotekarens svar; «ikke tilgang» vises bare der det er tillatt å vite at feltet finnes, ellers vises ingenting (og det sies at noe kan være skjult). I skive 1 er dette simulerte roller; ekte tilgangskontroll prøves når data kommer fra cellene | test.celleflate.roller | candidate |
| purpose://hologramrom-bibliotekaren.kontrollpanel | Kontrollpanelet på fremviseren | purpose://hologramrom-bibliotekaren.root | service | gui | Et panel på fremviseren lar studenten bytte mellom cellegrafen, Book 23 (formålstreet) og andre deler av korpuset | test.kontrollpanel.bytt | candidate |
| purpose://hologramrom-bibliotekaren.kontrollpanel.figurer | Figurer og tegninger Bibliotekaren kan forklare | purpose://hologramrom-bibliotekaren.kontrollpanel | service | gui | Figurer og tegninger fra korpuset kan vises i hologrammet, og Bibliotekaren forklarer dem riktig, med riktig kildeavsnitt | test.kontrollpanel.figur-med-kilde | candidate |
| purpose://hologramrom-bibliotekaren.samtale | Snakke med Bibliotekaren | purpose://hologramrom-bibliotekaren.root | service | gui | Studenten kan spørre Bibliotekaren om det som er pekt ut og få svar med kilde. Skive 1: skrevet. Skive 2: tale | test.samtale.svar-med-kilde | candidate |
| purpose://hologramrom-bibliotekaren.samtale.tale | Tale i sanntid | purpose://hologramrom-bibliotekaren.samtale | service | gui | Tale inn og ut på norsk: under 1,5 s fra avsluttet ytring til første hørbare svar i minst 27 av 30 forsøk, svarene er riktige, og studenten vet og har sagt ja til hvilken leverandør som hører (tallene er forslag til godkjenning) | test.samtale.tale-maaling | candidate |
| purpose://hologramrom-bibliotekaren.data | Syntetiske data først, live senere | purpose://hologramrom-bibliotekaren.root | service | gui | Grafen leses fra én fil i samme form som CellAccessGraphContract (pluss feltene som mangler), slik at live data senere bytter kilde, ikke flate | test.data.skjema | candidate |
| purpose://hologramrom-bibliotekaren.data.live-intr | Live data fra INTR: | purpose://hologramrom-bibliotekaren.data | service | gui | Senere: hendelser driver gløden og lyspakkene, over Flow (aldri polling), uten identitets-UUID ut av tjeneren. En kjent hendelsesrekke spilles av og gir riktig antall, retning, celle og tidsvindu | test.data.ingen-polling, test.hologram.ingen-uuid, test.data.avspilling |
| purpose://hologramrom-bibliotekaren.data.meldingsrate | Pålitelig kilde for meldingsrate | purpose://hologramrom-bibliotekaren.data | service | gui | Det finnes en kilde som teller hver flowmelding og set/get per celle. INTR: logger at et abonnement startes, ikke hver melding, så den holder ikke alene | test.data.rate-mot-fasit |
| purpose://hologramrom-bibliotekaren.data.snapshot | Øyeblikksbilde fra scaffold-administratoren uten personopplysninger | purpose://hologramrom-bibliotekaren.data | service | gui | Bibliotekaren leser et forskningsuttrekk av AdminScaffolds nodesnapshot (`admin.node.snapshot.v1`) gjennom en avtalebetingelse administratoren gir: celletyper, antall, tjeneste og koblingstyper, med celle-ID-er erstattet av salt som byttes per uttrekk, tider grovere enn én time, grupper under k=5 slått sammen, og ingen identitet, eier eller innhold. Dette er samme spørsmål som forskningsspørsmål 2 (Tema B) i MasterHAVEN26 | test.data.snapshot-uten-pii, test.data.snapshot-avtale | candidate |
| purpose://hologramrom-bibliotekaren.verktoy | 3D-verktøy og modeller er klare | purpose://hologramrom-bibliotekaren.root | service | gui | Claude og Codex har en egen HAVEN-skill for hodeløs Blender (skript vi har lest, ingen åpen kodekjøring), med ideer hentet fra tredjeparts blender-mcp men ikke dens kode (GPLv3) eller skytjenester; modellene på Backup-disken er gjennomgått for lisens og hva som kan brukes eller inspirere | test.verktoy.skills-begge, test.verktoy.modell-lisens | candidate |
| purpose://hologramrom-bibliotekaren.butler | Butler er tilgjengelig | purpose://hologramrom-bibliotekaren.root | service | gui | Én tydelig vei til Butler fra rommet (krav 2026-11-06) | test.gui.butler-access | candidate |
| purpose://hologramrom-bibliotekaren.butler.samme-vindu | Butler i samme vindu, innlogget | purpose://hologramrom-bibliotekaren.butler | service | gui | Butler-komponenten åpner som panel i rommet (ikke ny fane), studenten logger inn uten å forlate rommet, ser sin egen Butler og kan spørre Kallimachos; valgt celle og kamera er uendret etterpå | test.butler.samme-vindu | candidate |
| purpose://hologramrom-bibliotekaren.forklaring | Forklaring av det du ser | purpose://hologramrom-bibliotekaren.root | service | gui | Øverst står en tittel på det studenten ser på (cellegrafen, en celle, et tema, Book 23, en figur, kikkerten) og en kort forklaring på én til to setninger som kan utdypes. Etter fem visninger, eller når studenten har pekt, snudd og valgt tema, er den korte forklaringen kollapset til tittelen, men kan alltid åpnes igjen. Kikkerten har bare nøytral tittel og betjening, ingen tekst om hva slaget betyr | test.forklaring.tittel, test.forklaring.kollaps, test.forklaring.kikkert-noytral | candidate |
| purpose://hologramrom-bibliotekaren.celleflate.flater | Forhåndsvisning av flater cellen brukes i | purpose://hologramrom-bibliotekaren.celleflate | service | gui | Når en celle refererer flater, kan studenten åpne en forhåndsvisning av flaten i rommet, og derfra åpne flaten i en ny fane. Uten tilgang eller uten kjent adresse står det hvorfor | test.celleflate.flater | candidate |

### 1b. Hvert bladformål forklart kort

- **F1 ankomst:** rommet er en ny dør fra huset, som Rådssalen. Ingen ny adresse studentene må huske.
- **F2 plattform:** en ren tredimensjonal modell laget i Blender og eksportert som glTF til three.js. Ornamentet er et flettebånd tegnet etter blyanttegningen, felt inn som hvit marmor i den svarte. Ingen tronfigur.
- **F3 hologram:** det er her rommet lærer bort noe. **F3.1 hva Bibliotekaren vet:** skive 1 viser et syntetisk, men realistisk utvalg (cellene i CellScaffold- og Palazzo-tjenestene på staging, slik de er beskrevet i korpuset). **F3.5 funn:** absorb, attach, server og kontainer finnes ikke i dagens graf og må legges til for live data.
- **F4 celleflate:** én flate per celle. I skive 1 tegnes den av rommet fra syntetiske data; senere er den cellens egen skjelettflate via Porthole, slik at tilgangen avgjøres av cellen.
- **F5 skjult entitet:** gjelder også loggene. INTR: har identitets-UUID i klartekst; tjeneren må bytte den mot et kortlivet alias før noe sendes til rommet.
- **F6 kontrollpanel:** korpuset er Book (00–39) og `book_catalog.json`. Book 23 vises som formålstreet i 3D, med samme pek/snu/tema som cellene.
- **F7 samtale:** se §6, spørsmål 3, og vurderingen nedenfor.
- **F8 data:** samme skjema for syntetisk og live.
- **F9 verktøy:** kontroll av Blender-, spill- og 3D-skills i begge assistentene, og gjennomgang av modellene. Om vi skriver vår egen Blender-skill eller installerer en fra andre, er valg 4 i §6.
- **Merk om §1–§3:** plattform (three.js-dør i huset), utvalget av celler, tale først skrevet og egen skill er anbefalinger, ikke avgjort. De står som valg i §6 og endres om Kjetil velger annerledes.

### 1c. Vurdering: Gemini Transcribe og andre modellhjelpere for tale

- **Gemini Transcribe Live 1** (10.12.2026) er bare tale til tekst. Den løser «å høre» studenten, ikke å svare med stemme. Norsk er ikke nevnt i innlegget, og det er ikke oppgitt latens, pris eller hva Google gjør med lyden. Integrasjoner finnes for LiveKit og Pipecat.
- **Gemini Live 1 / Live Duplex 1** (tale til tale) er nevnt som eget innlegg, ikke lest. Live API-dokumentasjonen lister norske stemmer (nb, nn), men ikke om samtalen fungerer godt på norsk.
- **Apple på Mac (på enheten):** HAVENs møteopptaker tillater i dag bare `apple-speech-on-device` (CellProtocol `Sources/CellBase/Cells/Meeting/`). Det holder lyden på Mac-en. Norsk kvalitet er ikke målt.
- **Målt 17.12 på Kjetils Mac (macOS 27.0.1):** `SFSpeechRecognizer` har nb-NO, med gjenkjenning på enheten. Den nye `DictationTranscriber` har nb-NO. Den nye `SpeechTranscriber` har ikke norsk. Altså finnes sanntids norsk tale til tekst på Mac-en uten at lyden forlater maskinen. Kvaliteten er ikke målt.
- **I skyen (leverandørenes egne sider, ikke målt):** Azure Speech oppgir nb-NO i sanntid; Deepgram, Soniox og Speechmatics oppgir norsk strømming; Gemini Live API har norske stemmer.
- **Anbefaling (Kjetil spurte 18:04Z om norsk sanntid finnes):** skive 1 er skrevet samtale gjennom Kallimachos via AIGateway. Skive 2 er trykk-for-å-snakke med Apple på enheten som første kandidat, fordi lyden blir på Mac-en, og måles mot Azure og én tale-til-tale-modell med de samme 30 setningene. Målingene legges i Codex' modelltestprosjekt (`/Volumes/Backup/Model testing`). Lyd til en ekstern leverandør krever at studenten får vite det og sier ja, og en tillitspakke for leverandøren.

## 2. Avgrensning og avhengigheter

Hva dette IKKE er:
- Ikke julete: ingen nisser, snø, juletre eller rødt/grønt.
- Ikke live data i skive 1. Ikke en ny celle i CellProtocol i skive 1.
- Ikke publisering av nedlastede 3D-modeller før lisensen er lest.
- Ikke en erstatning for Rådssalen eller Stjerneverkstedet; et nytt rom i samme hus.
- Ingen polling noe sted (lyspakker og glød drives av animasjonsløkka på syntetiske data, senere av Flow-hendelser).

| Kapabilitet | Kilde (fil) | Avgrensning | Må virke før test? |
|---|---|---|---|
| Bibliotekarens hus med inngang til Rådssalen | `ashen_arena/Council/house.mjs`, `Council/publication.json` | Statisk side på bibliotekarens domene; publisering gjøres av vertens eier (backup-sti `/root/...` viser at det skjedde på verten). Ikke målt i dag. | ja |
| three.js i én HTML-fil | `ashen_arena/Council/room.mjs`, `Kiosk/build.mjs` | Ingen innlogging, ingen HAVEN-identitet i dag (`Council/HAVEN.md`) | ja |
| Cellegrafens skjema | `CellAccessGraphContracts.swift`, `EntityCellGraphCell.swift` | Mangler absorb/attach, server/kontainer, statistikk | nei (skive 1 syntetisk) |
| Kallimachos / Bibliotekaren svarer med kilde | `Kallimachos/README.md`, skill `kallimachos-dialogue-testing` | Ikke målt fra rommet | ja for F7 |
| Blender 5.1.1 hodeløs | `/Applications/Blender.app` | Bygg av glTF og bilder lagres på `/Volumes/HavenBygg`, ikke interndisken | ja for bilder |
| Butler-inngang | krav 2026-11-06 | Rommet er utenfor CellScaffold-mellomvaren; egen inngang må lages | ja |
| Butler-panelet godtar rommets opprinnelse | CellScaffold-miljøet `HAVEN_BUTLER_PANEL_ORIGINS` (prod), `Public/js/butler-widget.js` (`credentials: 'include'`) | Målt 17.12: panelet tegnes, men kallet avvises («Load failed» i Safari, 401 uten pålogging). Endring på prod går gjennom Deploy og krever Kjetils ja | ja for butler.samme-vindu |
| Pålogging på tvers av nettsteder | informasjonskapselen til haven.digipomps.org sendt fra librarian.haven.nexus | Ikke målt. Safari blokkerer ofte tredjeparts informasjonskapsler; da må rommet serveres fra en digipomps.org-adresse | ja for butler.samme-vindu |
| Adresser til flatene en celle brukes i | ikke funnet i syntetiske data (bare navn) | Hver flate trenger adresse og et forhåndsbilde; mangler den, sier rommet det | ja for celleflate.flater |

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| Ankomst: portalen fra huset og plattformen sett fra porten | bilde (Blender-render) | `images/` | `images/ankomst-v1.png` | ja 2026-12-17 (G1-GUI) |
| Plattformen med ornamentet nær (rekkverk og gulvmønster) | bilde | `images/` | `images/ornament-v1.png` | ja 2026-12-17 (G1-GUI) |
| Hologrammet med cellegrafen, klynger, tråder og lyspakker | bilde | `images/` | `images/hologram-v1.png` | ja 2026-12-17 (G1-GUI) |
| Celleflaten åpen etter pek, to roller side om side | bilde | `images/` | `images/celleflate-v1.png` | ja 2026-12-17 (G1-GUI) |
| Kontrollpanelet med Book 23 som formålstre | bilde | `images/` | `images/book23-v1.png` | ja 2026-12-17 (G1-GUI) |
| Rommet kjørende fra husets dør på en Mac | kjørende flate | bibliotekarens domene (etter G2) | — | nei |
| Talemåling: tre kandidater på norsk | testutdata | `/Volumes/Backup/Model testing/hologramrom/` | — | nei |
| HAVEN-skill for Blender i Claude og Codex | fil | `CellScaffold/.claude/skills/haven-3d-blender/` | — | nei |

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
- **lesson.unresolvable-condition-is-invisible** (2026-09-05, blocker): Relasjoner-flaten viste tittel og ingen vei inn: ingen filopplasting, ingen knapper. Alle tester gronne.
    - forebygging: SkeletonReachabilityAudit kjores over hver flate; test.skeleton.no-unreachable-elements feiler med elementene som aldri kan sees og handlingene som gaar tapt med dem. Betingelser hoerer hjemme inne i List/Grid/Reference-rader, der radens verdi sendes videre; ellers skal cellen avgjore og innhold bindes.
- **lesson.scaffold-without-porthole-host-has-no-preview** (2026-09-07, minor): G1-GUI måtte bruke mockups rendret fra skeleton-JSON; ekte Porthole-preview var umulig.
    - forebygging: For scaffolds uten Porthole-vert: (1) images/README.md må si eksplisitt at bildene er mockups og hva skeleton ikke kan rendre, (2) paritet (test.gui.parity) planlegges som egen slice med kjørende scaffold + Binding/Porthole via bridge, ikke som del av implementeringsjobben.
- **lesson.a-conditional-artifact-must-still-cost-something** (2026-09-18, minor): purpose_dev.py validate ble rød på PDD_entitetsdata-egen-kontroll fordi artefaktet 'skeleton/' manglet, selv om G1-GUI var godkjent på bilder Kjetil faktisk hadde sett. Pakken beskrev artefaktet som påkrevd «når Porthole-preview er brukt»; validatoren krevde det alltid.
    - forebygging: Et betinget krav oppfylles av et *annet krav*, aldri av et fravær. Feltet 'satisfiedByDeclaration' peker på en fil og en overskrift og krever minst ett punkt under den: enten viser du skjelett-JSON-en bildet er rendret fra, eller du skriver ned hva skjelettet ikke kan rendre. Begge tvinger frem spørsmålet «kan flaten dette?». Feilmeldingen navngir begge veier ut. Sjekket begge veier: rød uten erklæring, grønn med.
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
- **lesson.explore-requiredkeys-match-codable** (2026-10-12, major): Schema-gyldig konfigurasjon kunne mangle felt som Codable krever.
    - forebygging: Sammenlign requiredKeys med avvisning ved fjerning av hvert required felt; ta med nested visibility/privacy og recursive kind/all/any.
- **lesson.context-startup-independent-task-cycle** (2026-10-12, major): TaskLocal vernet samme kallkjede, men kildekontroll fant mulig motsatt gate-rekkefølge for to oppstarts-Tasks.
    - forebygging: Serialiser uavhengige røtter før lokale gates og bevar nested scope; test to samtidige røtter i en allerede syklisk fixture.
- **lesson.shared-cellresolver-fixture-unique-names** (2026-10-12, minor): Integrasjon kunne treffe en tidligere emitter selv om nytt registerkall ikke kastet.
    - forebygging: Bruk unike registreringsnavn i sharedInstance-fixtures, og mål actual loadCell/flow mot den nye cellen.
- **lesson.gui-image-number-from-another-source** (2026-11-17, minor): G1-GUI-bildet for dekningsvisningen sa «21 elementer»; den bygde flaten sa 19. Oppdaget i ACCEPT (parity), ikke før.
    - forebygging: Hvert tall i et G1-GUI-bilde regnes av samme kode og samme data som flaten kommer til å bruke, eller merkes som plassholder i §3 med kilden oppgitt. Sammenlign tallene i bildet mot datakilden før bildet sendes til godkjenning.
- **lesson.placeholder-text-in-approved-image** (2026-11-17, minor): Dialogen i det godkjente bildet viste rapportnavnet «coverage/spillverksted-2026-11-09.json»; den bygde flaten viser kjørerens ekte reportRef «playwright/purpose-driver». Avviket måtte godkjennes i ettertid.
    - forebygging: Ingen oppdiktede strenger i et G1-GUI-bilde: bruk den verdien kjøreren faktisk skriver, eller sett «eksempel» synlig i bildet og list strengen i §3 som noe som vil endre seg.
- **lesson.denied-is-thrown-not-returned** (2026-11-17, minor): Negativ test ventet `{"error": "not_authorized"}` fra cellen når en fremmed identitet skrev; testen falt med «caught error: denied(...)» fra GeneralCell.
    - forebygging: Negative tilgangstester bruker do/catch, godtar både kastet `denied` og svarobjekt, og leser tilstanden etterpå for å vise at ingenting endret seg.

## Book 23-noder som kan være forelder/gjenbruk (leksikalsk forslag, verifiser)
- purpose://access.audit.privacy.database-key-custody [candidate] — Eierstyrt kryptering og nøkkellagring for celledata
- purpose://capability.construct-cellconfiguration [active] — Construct CellConfiguration
- purpose://capability.publish-runtime-configuration [candidate] — Publisere en offisiell runtime-konfigurasjon
- purpose://capability.reuse-visible-configuration [active] — Reuse visible CellConfiguration
- purpose://copilot.guided-onboarding.haven-basics [candidate] — Forstå hva HAVEN er og hva jeg eier
- purpose://grounding.cell-intent-manifest [candidate] — Cellen forteller hva den er til for
- purpose://grounding.configuration-declares-purpose [candidate] — Konfigurasjonen sier hvilket formål den tjener
- purpose://gui.quality.functional-accessible [active] — Functional accessible GUI
- purpose://gui.surface.author [candidate] — Lag eller endre en flate selv
- purpose://sdg.quality-learning [candidate] — Quality Learning
- purpose://self-determination.data.locality.persist-via-storage-cell [candidate] — Filer lagres gjennom lagringscellen, ikke på verten
- purpose://self-determination.data.recipients.correspondence-grant [candidate] — Korrespondanseavtalen gir bare fire meldingsoperasjoner
- purpose://workbench-assistant.select-tools-by-purpose [candidate] — Velger verktøy og GUI-elementer ut fra formål

## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.ankomst.portal | ankomst | Playwright på Mac: åpne huset, trykk døren, mål tid til plattformen er tegnet | TESTRESULT.md#ankomst | ikke kjørt |
| test.ankomst.hus-urort | ankomst.dor-i-huset | Diff av husets HTML før/etter: bare én knapp og ett skript lagt til (samme sjekk som `house.mjs` gjør) | TESTRESULT.md#hus | ikke kjørt |
| test.plattform.bilde | plattform | Kjetil godkjenner `images/ankomst-v1.png` og `images/ornament-v1.png` | STATUS.md G1-GUI | ikke kjørt |
| test.plattform.ikke-julete | plattform | Inspeksjon: ingen julesymboler, palett uten rødt/grønt som hovedfarger | ACCEPT.md#stil | ikke kjørt |
| test.hologram.klynger | hologram | Fra datafilen: hver node ligger innenfor sin server/kontainer/tjeneste-klynge (beregnet), og klyngene er merket | TESTRESULT.md#klynger | ikke kjørt |
| test.hologram.tilstand-skilles | hologram.celler | Fem personer (eller rådgiverpanelet på bildet) sorterer 10 celler i instansiert/persistert uten tekst; ≥ 9 av 10 riktig | ACCEPT.md#tilstand | ikke kjørt |
| test.hologram.koblingstyper | hologram.nervetraader | Hver kanttype i datafilen har egen tegning i forklaringen, og bildet viser alle tre | ACCEPT.md#koblinger | ikke kjørt |
| test.hologram.pakker-folger-data | hologram.nervetraader | Sett flowrate til 0 på én kant: ingen pakker der; øk den: flere pakker (telles i scenen) | TESTRESULT.md#pakker | ikke kjørt |
| test.hologram.vekst-animasjon | hologram.nervetraader | Start flow på en kjent kant i avspillingen: tråden vokser fra kilde til abonnent på under 1 s og ligger ikke rett (avvik fra rett linje > 0); stopp: tråden trekkes tilbake. Filmes og måles i scenen | TESTRESULT.md#vekst | ikke kjørt |
| test.utforske.merkelapper | utforske | Én knapp (og tast L) slår alle merkelapper av og på; valget huskes når rommet åpnes igjen | TESTRESULT.md#merkelapper | ikke kjørt |
| test.hologram.ingen-uuid | skjult-entitet, data.live-intr | Søk i alt rommet laster (HTML, JSON, nettverkstrafikk) etter UUID-mønster og identitetsnavn: 0 treff | TESTRESULT.md#uuid | ikke kjørt |
| test.hologram.robot-samtykke | skjult-entitet | Robotpersona uten samtykkeflagg vises som anonym; med flagg vises navnet | TESTRESULT.md#robot | ikke kjørt |
| test.utforske.snu | utforske | Playwright: dra med mus og bruk piltaster, kameravinkel endres; nullstill-knapp virker | TESTRESULT.md#snu | ikke kjørt |
| test.utforske.pek | utforske | Playwright: klikk på en kjent celle og et kjent formål, riktig flate åpnes | TESTRESULT.md#pek | ikke kjørt |
| test.utforske.tema | utforske | Velg temaet «Korrespondanse»: nøyaktig de cellene/formålene datafilen merker med temaet lyser | TESTRESULT.md#tema | ikke kjørt |
| test.celleflate.felter | celleflate | For tre celler: hvert felt i §1 vises med verdien fra datafilen | TESTRESULT.md#felter | ikke kjørt |
| test.celleflate.roller | celleflate.bare-tilgang | Fasit per forespørrer, celle, felt, relasjon og statistikk; prøv gjest, student, uvedkommende og tilbakekalt avtale (og tilbakekalt robotsamtykke); kontroller nettverkssvar, skjerm, mellomlager og Bibliotekarens svar: 0 forbudte verdier | TESTRESULT.md#roller | ikke kjørt |
| test.kontrollpanel.bytt | kontrollpanel | Bytt mellom celler, Book 23 og ett annet kapittel; hologrammet bytter innhold | TESTRESULT.md#panel | ikke kjørt |
| test.kontrollpanel.figur-med-kilde | kontrollpanel.figurer | Vis én figur, spør Bibliotekaren: svaret har kildehenvisning til korpuset | TESTRESULT.md#figur | ikke kjørt |
| test.samtale.svar-med-kilde | samtale | Tre spørsmål om utpekt celle; hvert svar har kilde (kallimachos-dialogue-testing) | TESTRESULT.md#samtale | ikke kjørt |
| test.samtale.tale-maaling | samtale.tale | 30 norske setninger, tre kandidater: ordfeilrate, forsinkelse, hva leverandøren beholder | Model testing/hologramrom | ikke kjørt |
| test.data.skjema | data | Datafilen validerer mot CellAccessGraphContract + tilleggsfeltene (skjema i `contract/`) | TESTRESULT.md#skjema | ikke kjørt |
| test.data.ingen-polling | data.live-intr | 0 oppvåkninger uten hendelse: med rommet åpent og ingen hendelser, tell nettverkskall over 10 min (forventet 0); diff-sjekken for sleep/setInterval/Timer | TESTRESULT.md#polling | ikke kjørt |
| test.gui.butler-access | butler | Én Butler-inngang nås fra rommet og tilbake uten å miste valgt celle | TESTRESULT.md#butler | ikke kjørt |
| test.gui.load-time | ankomst | Synlig innen 5 s, tre forsøk, på Sara/Ronnys type Mac | TESTRESULT.md#load-time | ikke kjørt |
| test.rot.studentoppgave | root | Hele oppgaven i rotformålet, på egen Mac, med fasit for forklaringen skrevet før prøven | ACCEPT.md#studentoppgave | ikke kjørt |
| test.hologram.glod-niva | hologram.celler | Tre kjente aktivitetsnivåer: målt lysstyrke i kjernen stiger for hvert nivå | TESTRESULT.md#glod | ikke kjørt |
| test.data.avspilling | data.live-intr | Spill av en kjent hendelsesrekke; tell pakker per kant, retning og tidsvindu mot fasit | TESTRESULT.md#avspilling | ikke kjørt |
| test.data.rate-mot-fasit | data.meldingsrate | Send N kjente meldinger og M get/set til en celle; vist rate stemmer med fasit | TESTRESULT.md#rate | ikke kjørt |
| test.data.snapshot-uten-pii | data.snapshot | Et uttrekk fra en scaffold med kjente fiktive personer: søk etter UUID-er fra kilden, identitetsnavn, e-post og eier-ID (forventet 0 treff); to uttrekk etter hverandre kan ikke kobles på celle-ID; en gruppe med under 5 celler vises ikke for seg | TESTRESULT.md#snapshot | ikke kjørt |
| test.data.snapshot-avtale | data.snapshot | Uten administratorens avtale svarer uttrekket `denied`; med avtalen gir det uttrekket; når avtalen trekkes, gir neste lesing `denied` | TESTRESULT.md#snapshot-avtale | ikke kjørt |
| test.verktoy.skills-begge | verktoy | Liste over Blender-, spill- og 3D-skills i `~/.claude/skills` og `~/.codex/skills`, hver lest og prøvd med én render | TESTRESULT.md#skills | ikke kjørt |
| test.verktoy.modell-lisens | verktoy | Tabell over modellene i /Volumes/Backup/3DPrint/Modeller med lisens og om de kan publiseres | TESTRESULT.md#modeller | ikke kjørt |
| test.butler.samme-vindu | butler.samme-vindu | Testparet hos Deploy i Safari og Chrome på Mac: åpne rommet, trykk Butler, logg inn i panelet, spør Kallimachos om valgt celle, lukk; panelet var i rommet hele tiden og valgt celle står fortsatt | ACCEPT.md#butler | ikke kjørt |
| test.forklaring.tittel | forklaring | Playwright: for hver visning (graf, celle, tema, bok, figur, kikkert) står riktig tittel og en kort forklaring på høyst 2 setninger; «Mer» utdyper | TESTRESULT.md#forklaring | ikke kjørt |
| test.forklaring.kollaps | forklaring | Playwright: forklaringen er åpen de fem første visningene, kollapset ved den sjette og etter pek+snu+tema; knappen åpner den igjen; telleren ligger bare i nettleseren | TESTRESULT.md#forklaring | ikke kjørt |
| test.forklaring.kikkert-noytral | forklaring | Tekstsjekk: kikkertens tekst har ingen av ordene i fasitlisten fra romslag-tråden (kunnskap, galakse, redde, tilstand osv.) | TESTRESULT.md#forklaring | ikke kjørt |
| test.celleflate.flater | celleflate.flater | Playwright: trykk en flate i celleflaten, forhåndsvisningen vises i rommet, «Åpne i ny fane» åpner flatens adresse; flate uten adresse viser grunnen | TESTRESULT.md#flater | ikke kjørt |

## 6. Valg (besvart av Kjetil 2026-12-17 18:04Z og 18:30Z)

1. **Plattform:** nett, en ny dør i Bibliotekarens hus. HAVEN-appen står på neste-lista.
2. **Hva Bibliotekaren vet:** «Få tilgang fra administratoren til resolver data. Ikke noe mer enn det som er nødvendig og ikke noe som kan lekke om person, data eller funksjon (utover det som blir åpent annonsert av cellen).» Bladet `data.snapshot` leser derfor bare det cellen selv annonserer åpent (type, åpne grensesnitt, formål), pluss telling og koblingstyper, gjennom en avtale administratoren gir. Dagens `admin.node.snapshot.v1` har UUID og tider per celle; de skal ikke ut. Skive 1 bruker syntetiske data i samme form.
3. **Tale:** tale inn, tekst ut i skive 1. Genererte stemmer kommer senere (se §1c for hva normal samtalefart krever).
4. **3D-verktøy:** vi skriver vår egen Blender-skill, med formålsmatching.

Ønsker fra G1-GUI (18:30Z), tatt inn i målene: merkelapper av/på, mer romfølelse, mer organisk utseende, animert absorb/attach, og flow som vokser raskt og buktende fram til abonnenten. Romslaget på himmelen lages i en egen tråd og kobles inn som et lag.

## 7. Iterasjoner

| Iterasjon | Dato | Endring |
|---|---|---|
| 1 | 2026-12-17 | Første tre, med Kjetils tillegg 15:36Z (peke, snu, tema med klynge) |
| 2 | 2026-12-17 | Etter Codex' rådgivergjennomgang (`panel/CODEX-R1.md`): rotformålet er nå én studentoppgave med læringsprøve; skarpere mål for glød, koblingstyper, formålsdetaljer, figurer, tale og live avspilling; tilgang prøves med fasit og fire roller, og «ikke tilgang» bare der eksistens er tillatt kjent; nye blad for meldingsrate og 3D-verktøy/modeller; anbefalinger merket som valg |
| 3 | 2026-12-17 | Kjetils svar 18:04Z: døren i huset, nytt blad for øyeblikksbilde uten personopplysninger (knyttet til forskningsspørsmål 2), målt norsk tale på Mac-en, blender-mcp integreres som ideer i egen skill |
| 4 | 2026-12-17 | G1 og G1-GUI godkjent 18:30Z. Valgene besvart; nye mål for merkelapper av/på, romfølelse, organisk form og vekstanimasjon for flow; to nye tester |
| 5 | 2026-12-17 | Kjetil 21:18Z (i romslag-tråden): Butler i samme vindu med pålogging; forklaring med tittel, kort tekst som kan utdypes og kollapses etter fem ganger; forhåndsvisning av flater med åpne i ny fane. Tre nye blader, fem nye tester. Avhengighet: opprinnelsen i HAVEN_BUTLER_PANEL_ORIGINS og pålogging på tvers av nettsteder (Safari ikke målt) |


## Iterasjon 6: lyd (Kjetil 2026-12-17 21:32Z)

> «scenen trenger litt diskre lav scifi musikk som stemningsskaper - kanskje litt fjerne drønn og skudd innimellom men det må kunne slåes av - begge deler.»

| Formål | Mål | Test |
|---|---|---|
| purpose://hologramrom-bibliotekaren.lyd.musikk | Lav, langsom musikk laget i nettleseren (ingen lydfiler), starter først etter en handling fra brukeren | test.lyd.start-etter-handling |
| purpose://hologramrom-bibliotekaren.lyd.slag | Fjerne drønn og skudd utløst av hendelsene i romslaget (`slag.lytt`, 0055c602), forsinket og dempet etter avstand, panorert etter retning; bare en del av småskuddene høres; stille ved redusert bevegelse | test.lyd.drønn-fra-slaget |
| purpose://hologramrom-bibliotekaren.lyd.av | To brytere (Musikk, Drønn og skudd; tast M og N), valget huskes; av gir stillhet | test.lyd.kan-slaas-av, test.lyd.taster |

Ingen tidtakere: musikken er faste oscillatorer, effektene planlegges på lydklokka når slaget melder en hendelse.
