# Formålsspesifikasjon — korrespondanse oppe under deploy

Oppgavemappe: `PDD_korrespondanse-oppe-under-deploy_2026-12-17` · Opprettet 2026-12-17 · Iterasjon 1 (G1 og G1-GUI godkjent 2026-12-17)

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

Kjetil, 25.11.2026 (regelen saken bygger på, slik den er gjengitt i oppdraget fra prosjektsamtalen; originalmeldingen er ikke lest i denne økten):

> Correspondence må ikke gå ned, og gjenoppkobling skal aldri slå ut tjenesten

Kjetil, 17.12.2026 11:27 Oslo, valg på beslutningskort (ordrett fra serveren):

> Chose "Ta med relay-ryddingen (5)" on the decision card asking "Skal jeg starte PDD for rettingene 1–3 og sende 4 til Deploy?" Beside it, the card said: "Som over, men relay-ryddingen kommer med i samme PDD."

Kjetil, 17.12.2026 08:35:46Z, spørsmålet som startet saken: «Hvorfor får ikke den ene posten lest fra correspondence?» (skjermbilde av menyen med raden «Får ikke lest correspondence»).

Punktene 1–5 er forslagene i rotårsaksrapporten samme dag: (1) tjeneren varsler før stopp, (2) agenten abonnerer igjen når tjenesten faktisk er oppe, (3) én innboks-henting etter oppkomst, (4) utsettingen starter containeren én gang (Deploy), (5) relay-opprydding ved hendelse.

### Brief-audit

| Påstand / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| Bruddet 17.12 startet i samme sekund som staging-tjeneren ble stoppet | retrieved | Agentlogg `~/Library/Application Support/HAVENAgent/Logs/agentd-stderr.log` linje 2413983–2413990 («08:32:20Z stream dropped» ×5) mot `HAVEN-Deploy/_handoff/RELEASE/evidens-2026.12.17-1/staging-deploy.md` («2026-12-17T08:32:20Z STOPPED cellscaffold-app-1») |
| Samme mønster 16.12 | retrieved | Agentlogg linje 2278083–2278091 (23:39:10Z) mot `HAVEN-Deploy/_handoff/RELEASE/evidens-2026.12.16-3/staging-deploy.md` (23:39:10Z STOPPED) |
| Tjeneren var klar 08:34:25Z, agenten lyttet igjen 08:36:04Z | retrieved | Samme to filer (READY_OK (restart) 08:34:25Z; agentlogg linje 2414746 «listening again») |
| Utsettingen starter containeren to ganger | retrieved | `staging-deploy.md`: READY_OK (foerste-start) 08:33:23Z og READY_OK (restart) 08:34:25Z, 65 s hver |
| Agenten prøver igjen etter 10, 30, 60, 120, 300, 600, 900, 1800 s og deretter hvert 1800 s | retrieved | HavenAgentD `a02b1d8` `Sources/HavenAgentRuntime/MCPCorrespondenceSource.swift:184` og `startResubscribeSeriesIfStillDown` (:1292–1313) |
| Tjeneren lukker broforbindelsene ved nedstenging, uten grunn | retrieved (kode), ikke målt på verten | CellScaffold `origin/main` `Sources/ScaffoldKit/AuthenticatedBridgeIngress.swift` `registerShutdown`/`shutdown()` (lukker alle porter, ingen lukkekode eller grunn) |
| Klienten sender `notifications/resources/updated` med `connectionState: disconnected` og bare `reason: channelExpired` som kjent grunn | retrieved (agentsiden) | `MCPCorrespondenceSource.swift` `received` (:1149–1195). Klientsiden: HavenAgentD `f94e0e3` («strømmen sier når kanalen utløp»); at den installerte klienten (21.11 19:11) er bygd fra denne linjen er **utledet** fra backupnavnet `haven-correspondence-mcp.pre-f94e0e3-20261121T181143Z`, ikke målt |
| 16.12 ga fallet en byge med signingRateLimited | retrieved | Agentlogg 2026-12-16T23:39:11Z: 50 linjer «channel not loaded» i samme sekund (10 innbokslesinger × 5 relasjoner), 49 med `signingRateLimited` |
| 22–25 relay-prosesser henger, uten egne strømmer mot staging | retrieved | `ps`/`lsof` 17.12 ca. 10:25Z: 25 `haven-correspondence-relay serve` (241 MiB RSS samlet), hver med én TCP til 127.0.0.1:43110 (lyttes av `haven-agentd` pid 2614); foreldre Codex app-server pid 3715 (10 stk) og Claude.app pid 43149 (2 stk) |
| Relayen avslutter når stdin lukkes eller forelderen dør | retrieved | HavenAgentD `a02b1d8` `Sources/HavenCorrespondenceRelay/main.swift:93` og `:116–126` |
| Codex/Claude lukker ikke stdin for avsluttede økter | utledet fra prosesslista (foreldrene lever, barna står i opptil 29 t), ikke lest i deres kode | — |
| Menyraden heter «Får ikke lest correspondence» og kommer fra agentens utfallssak | retrieved | `a02b1d8` `Sources/HavenAgentRuntime/ChallengeInboxService.swift:164` (`attentionChallenge`) |
| Abonnementet fornyes hvert 5. minutt per relasjon (kanalens levetid 300 s) | retrieved | CellProtocol `origin/main` `Sources/CellBase/Cells/Bridging/BridgeChannelAuthentication.swift:13`; agentlogg «channel renewed after its lifetime … renewals=2301» 16.12 23:37:32Z |
| Tjenerens egen logg for 08:25–08:40Z | unavailable | Ikke hentet; containerloggen følger containeren (`lesson.container-log-dies-with-the-container`). Bevisene over er utsettingsloggen og agentloggen |

Funn om koden (ikke premiss): i dag kan verken tjeneren si «jeg starter på nytt», klienten videreføre det eller agenten skille det fra et ekte fall. Formålet krever at alle tre kan det; det er arbeidspakker, ikke grunner til å bygge rundt.

## 1. Formålstre

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://korrespondanse-oppe-under-deploy.root | Korrespondansen står når tjeneren byttes | purpose://contact.communication | service | correspondence | En planlagt utsetting av staging gjør ikke at Kjetil mister post eller får en «venter på deg»-sak. Signal: menyen lager ingen sak, og ny post er synlig ≤ 10 s etter at tjeneren er klar. | test.e2e.staging-deploy | candidate |
| purpose://korrespondanse-oppe-under-deploy.server-announces-restart | Tjeneren sier fra før den stopper | purpose://korrespondanse-oppe-under-deploy.root | service | correspondence | Før containeren stoppes lukker CellScaffold hver broforbindelse med lukkekode 1012 (Service Restart) og en grunn med forventet nedetid. Signal: klienten mottar 1012 + `serverRestarting` + `expectedSeconds`. | test.server.close-reason | candidate |
| purpose://korrespondanse-oppe-under-deploy.client-forwards-reason | Klienten gir grunnen videre til agenten | purpose://korrespondanse-oppe-under-deploy.server-announces-restart | service | correspondence | Korrespondanseklienten sender `connectionState: disconnected` med `reason: serverRestarting` og `expectedSeconds` når broen lukkes slik. Signal: notifikasjonen i klientens utdata. | test.client.forwards-reason | candidate |
| purpose://korrespondanse-oppe-under-deploy.agent-shows-restart | Agenten og menyen viser «tjeneren oppdateres», ikke en feil | purpose://korrespondanse-oppe-under-deploy.server-announces-restart | service | correspondence | Agenten setter status «tjeneren oppdateres (fra kl. …)» og lager ingen utfallssak før den varslede nedetiden er overskredet; da kommer «Får ikke lest correspondence» som før. Én engangsfrist til den tiden, ingen gjentakende tidtaker. Signal: menybildet i §3 og ingen sak i `/challenges` under en utsetting. | test.agent.restart-status, test.gui.parity | candidate |
| purpose://korrespondanse-oppe-under-deploy.resubscribe-when-up | Agenten er oppe igjen når tjenesten er oppe | purpose://korrespondanse-oppe-under-deploy.root | service | correspondence | Mens forbindelsen er nede prøver klienten å koble til med økende ventetid: 1, 2, 4, 8, 15 s under varslet omstart, ellers økende til høyst 300 s (Kjetil 17.12; unntaket 19.11); når forbindelsen er oppe, abonnerer agenten med en gang. Ingen trapp til 1800 s. Signal: ≤ 10 s fra READY_OK til «listening again». | test.agent.resubscribe-latency | candidate |
| purpose://korrespondanse-oppe-under-deploy.one-fetch-after-reconnect | Én innboks-henting etter oppkomst | purpose://korrespondanse-oppe-under-deploy.root | service | correspondence | Etter oppkomst hentes lista én gang per relasjon; samtidige lesere venter på den samme hentingen. Signal: 5 signerte `list_inbox` (én per relasjon) og 0 `signingRateLimited` rundt et fall. | test.agent.single-fetch | candidate |
| purpose://korrespondanse-oppe-under-deploy.relay-cleanup | Relayer for avsluttede økter forsvinner ved en hendelse | purpose://korrespondanse-oppe-under-deploy.root | service | correspondence | En relay som tilhører en økt som er ferdig, lukkes eller avvises uten tidtaker. Signal: antall relayer = antall levende assistentøkter (± de som ikke har avsluttet). | test.relay.cleanup | candidate |
| purpose://korrespondanse-oppe-under-deploy.relay-cleanup.event-found | Det finnes en pålitelig hendelse for «økta er ferdig» | purpose://korrespondanse-oppe-under-deploy.relay-cleanup | service | correspondence | Målt, ikke antatt: hvilken hendelse (stdin-EOF, foreldre-exit, øktslutt fra Codex/Claude, agentens egen tilkoblingsliste) som faktisk kommer når en Codex- eller Claude-økt avsluttes. Signal: måletabell med Codex app-server og Claude.app. | test.relay.event-measured | candidate |
| purpose://korrespondanse-oppe-under-deploy.relay-cleanup.report-if-no-event | Uten pålitelig hendelse: grundig logg og notis i arbeidsbenken | purpose://korrespondanse-oppe-under-deploy.relay-cleanup | service | correspondence | Finnes ingen pålitelig hendelse for en vertstype, logger agenten hver relay den ikke kan rydde (pid, forelder, starttid, siste kall) og legger én notis til Kjetil i arbeidsbenken per vertstype, ikke én per relay. Signal: notisen i arbeidsbenken og loggeinnslagene. | test.relay.notice | candidate |
| purpose://korrespondanse-oppe-under-deploy.no-wakeups-without-event | Ingen oppvåkninger uten hendelse | purpose://korrespondanse-oppe-under-deploy.root | service | correspondence | Koden som venter (på tjeneren, på fristen, på relayer) våkner bare av en hendelse eller én kjent frist. Signal: 0 oppvåkninger når ingenting skjer; diff-sjekken uten polling-treff. | test.no-polling.wakeups, test.no-polling.diff | candidate |

Regler: velg fra Book 23 og pakkene først; nye noder får `purpose://<slug>.<navn>` med status candidate (statusen står i kolonnen, aldri i navnet; Book/haven_purpose_notation_v1.json) og navngis her, aldri av en modell.
Hvert bladformål skal ha en test i §5. Et formål uten observerbart Goal er ikke klart til arbeid.

Hvem gjør hva (forslag til G2): `server-announces-restart` = CellScaffold; `client-forwards-reason` = korrespondanseklienten (HavenAgentD); `agent-shows-restart`, `resubscribe-when-up`, `one-fetch-after-reconnect`, `relay-cleanup` = HavenAgentD; punkt 4 (én start) = Deploy, se §2.

## 2. Avgrensning og avhengigheter

Hva dette IKKE er:
- Ikke punkt 4: at utsettingen starter containeren bare én gang (STOPPED → READY i stedet for READY, omstart, READY). Det eies av Deploy og er bestilt i `HAVEN-Deploy/_handoff/KORR-DEPLOY-EN-START-20261217/BESTILLING.md`. Denne PDD-en virker uten det, men nedetiden er dobbel (to ganger ca. 65 s) til det er gjort.
- Ikke en lapp med tidsavbrudd eller lengre «grace» før menyen varsler. Menyen skal vite *hvorfor* forbindelsen er borte.
- Ikke endring av kanalens levetid på 300 s eller av fornyelsen hvert 5. minutt (se §6, spørsmål 3).
- Ikke prod: korrespondansen går mot staging i dag.
- Ikke endring av hvordan Codex og Claude lever med sine MCP-servere; vi kan bare måle og reagere på det de gjør.
- Ikke signeringskvoten (100/60) i seg selv, og ikke menyens 20 s-henting av `/challenges`: begge eies av tråden «Fjern all gjenværende polling».

| Kapabilitet / avhengighet | Kilde (fil) | Målt verdi i dag | Avgrensning | Må virke før test? |
|---|---|---|---|---|
| Staging-utsetting stopper og starter tjeneren | `HAVEN-Deploy/_handoff/RELEASE/evidens-2026.12.17-1/staging-deploy.md` | STOPPED 08:32:20Z, READY 08:33:23Z, omstart, READY 08:34:25Z (2 min 05 s nede) | Deploy eier skriptet | ja (e2e) |
| Agentens fall og gjenopptak | agentlogg linje 2413983–2414746 | Nede 08:32:20Z–08:36:04Z (3 min 44 s); 1 min 39 s etter READY. 16.12: 23:39:10Z–23:42:18Z, 1 min 02 s etter READY | — | måles før/etter |
| Tjenerens nedstengingskrok | CellScaffold `origin/main` `Sources/ScaffoldKit/AuthenticatedBridgeIngress.swift:114–125` | Lukker alle broporter, uten lukkekode/grunn | Om Docker sender SIGTERM med nok tid før SIGKILL er **ikke målt** | ja |
| Korrespondanseklienten som er installert | `~/Library/Application Support/HAVEN/AssistantCorrespondence/bin/haven-correspondence-mcp` (21.11 19:11) | Kildelinje utledet: HavenAgentD `f94e0e3`; `origin/main` har en annen klient (`Sources/HavenCorrespondenceMCP`, `0f2f060`, uten `connectionState`) | Hvilken linje som er kanon: §6 spørsmål 1 | ja |
| Installert agent | `haven-agentd` pid 2614, HavenAgentD `a02b1d8` (installert linje) | — | Arbeidet bygges på det som er installert, ikke på `main` (`lesson.remembered-install-state-is-not-measured`) | ja |
| Pågående endringer i samme filer | `_worktrees/havenagentd-polling-samlet-20261216` (`4cbcaa1`), `_worktrees/havenagentd-ingen-polling-20261216` (`ae0d0fa`) | Endrer `MCPCorrespondenceSource.swift` (signeringsventing `admitSigned`, `summaries` kaster), `ChallengeInboxService.swift`, `AgentMenuModel.swift`, `PostModel.swift` | Eier: tråden «Fjern all gjenværende polling». Denne PDD-en rører `streamDropped`/`quickResubscribe`/`startResubscribeSeriesIfStillDown`/`received` og `attentionChallenge`-kallstedet, og bygger oppå samlet kandidat når den er landet. `_worktrees/havenagentd-planlegger-s1-20261216` rører ikke disse filene. `_worktrees/havenagentd-paaminnelse-s2-20261217` legger til nye filer i `HavenAgentMenuCore` | ja (rekkefølge) |
| Relay-prosessene | `ps`/`lsof` 17.12 ca. 10:25Z | 25 relayer, 241 MiB RSS; 12 `haven-agentd-mcp` (51 MiB). Foreldre: Codex app-server pid 3715 (10), Claude.app pid 43149 (2), resten levende Claude Code-økter | Ingen holder egen strøm mot staging (bare 127.0.0.1:43110) | nei |
| Fornyelse hvert 5. minutt | CellProtocol `BridgeChannelAuthentication.channelLifetime = 300`; agentlogg «renewals=2301» | 5 signerte `resources/subscribe` hvert 5. min (60/t) | Det er en hendelse fra tjeneren (`channelExpired`), ikke polling, men det koster kvote | nei |
| Utfallssakens påminnelser | `a02b1d8` `ChallengeInboxService.swift` `reminderStep` | 0–15 min, 15 min–2 t, deretter hver 6. t | Uendret av denne PDD-en | nei |

## 3. Forventningskontrakt — «Det du kommer til å se»

Én rad per leveranse. Dette er det eneste som teller som fremdrift etter G2.
**GUI-oppgave:** hver flate og hver viktig tilstand (tom, fylt, feil) må ha et rendret bilde i `images/` som Kjetil har godkjent før G1-GUI. Menyen er en innebygd macOS-meny (AppKit), ikke skeleton; bildene er HTML-mockups i samme størrelse som skjermbildet 17.12 (se `images/README.md`, RENDERINGSERKLÆRING).

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| Menyen i dag under en utsetting | bilde (før) | menylinjen | `images/meny-utsetting-i-dag-v1.png` | nei |
| Menyen under en varslet utsetting: ingen sak, statuslinje «Post: tjeneren oppdateres» | bilde (etter) | menylinjen | `images/meny-tjeneren-oppdateres-v1.png` | nei |
| Menyen når varslet nedetid er overskredet: saken kommer som før, med grunnen | bilde (etter, feil) | menylinjen | `images/meny-oppdatering-overskredet-v1.png` | nei |
| Ende-til-ende-måling på en ekte staging-utsetting | testutdata | `TESTRESULT.md#e2e` | sekunder nede, sekunder etter READY, om menyen laget sak | nei |
| Agentlogg fra samme utsetting | fil | `evidence/` | linjene «stream dropped … reason=serverRestarting», «listening again» | nei |
| Relay-måling | fil | `evidence/relay-hendelser.md` | tabell hendelse × Codex/Claude | nei |

## 4. Tilknyttede formålspakker og lærdommer (auto fra purpose_dev.py lookup)

### Sitert og brukt i denne spesifikasjonen
- `lesson.remembered-install-state-is-not-measured`: bygg på installert agent `a02b1d8` og målt klient, ikke på `main` (§2, rad «Installert agent» og «Korrespondanseklienten»).
- `lesson.bridge-inferred-architecture-from-one-use`: nedstengingskroken og klientens notifikasjon er lest i kode med sti (§0), ikke sluttet fra loggen.
- `lesson.container-log-dies-with-the-container`: tjenerloggen fra 08:32Z er ikke hentet; beviset er utsettingsloggen og agentloggen. e2e-testen lagrer sin egen logg i `evidence/`.
- `lesson.status-reader-gave-up-at-the-first-network-error` og `lesson.failure-named-by-a-guess`: agenten skal si *hvorfor* den er nede (grunnen fra tjeneren), ikke gjette, og ikke gi opp.
- `lesson.text-ux-is-not-design`: menyendringen godkjennes på bilde (G1-GUI), ikke på tekst.
- `lesson.corr-approval-surfaces-timed-out`: hver avhengighet har egen rad med målt verdi (§2).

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
- **lesson.bridge-inferred-architecture-from-one-use** (2026-08-09, major): En kodeassistent sluttet fra én observert bruksmåte av bridge til en egenskap ved arkitekturen og konkluderte feil.
    - forebygging: Erklær hver kapabilitet oppgaven bygger på som eget formål med kilde og Avgrensning (pkg.std.cell-combination).
- **lesson.cellscaffold-two-holes** (2026-09-01, blocker): CellScaffold har tomme booking-/concierge-stubber og autorisasjon som kaster nøkkelstien og bare sjekker eierskap.
    - forebygging: Ikke porter celler fra CellScaffold til PalazzoScaffold uten å lukke begge hullene; test.cell.auth-negative og test.cell.stub-scan må være grønne.
- **lesson.corr-approval-surfaces-timed-out** (2026-08-30, major): Corr-godkjenningen (Vegar) er utestet fordi flater/godkjenninger timet ut før testing rakk å skje.
    - forebygging: FORMAALSSPEC.md §2 lister avhengigheter som egne formål med verifier; pkg.std.everything-works og gui.surface-loads-in-time må være grønne før den egentlige testen kjøres.
- **lesson.unresolvable-condition-is-invisible** (2026-09-05, blocker): Relasjoner-flaten viste tittel og ingen vei inn: ingen filopplasting, ingen knapper. Alle tester gronne.
    - forebygging: SkeletonReachabilityAudit kjores over hver flate; test.skeleton.no-unreachable-elements feiler med elementene som aldri kan sees og handlingene som gaar tapt med dem. Betingelser hoerer hjemme inne i List/Grid/Reference-rader, der radens verdi sendes videre; ellers skal cellen avgjore og innhold bindes.
- **lesson.codex-sandbox-cannot-reach-docker** (2026-09-07, major): S10 (docker compose build/up) endte i `permission denied … docker.sock` i Codex-sandkassen; deploy-slicen ble blocked.
    - forebygging: Deploy-/image-steg planlegges aldri som Codex-slice; de registreres som HAVEN-Deploy-post med eier Kjetil (eller en dispatcher-adapter med eksplisitt docker-rettighet når arbeidskø-PDD-en er levert). Se HD-0012.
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
- **lesson.corr-grant-expired-without-renewal-path** (2026-09-30, major): 30.09 fikk Vegar `recipient_not_allowed` da han sendte til `kjetil-vegar-codex-d`, Kjetils klient avviste sitt eget bevis, og meldingen til Victoria ble avvist på samme måte; korrespondansen sto stille i over ett døgn.
    - forebygging: En tilgang eller et bevis med utløpstid tas ikke i bruk før fornyelsesveien er testet ende til ende (utløpt tilgang → fersk invitasjon → eiergodkjenning → ny frist → sending virker), og fristen står i pilotens STATUS med en påminnelse minst sju dager før.
- **lesson.renewal-invite-must-carry-device-id** (2026-09-30, major): Gjennomgangen av korrespondanseklienten 30.09 viste at `setup` gjenbruker `identity.json`, men tar enhets-ID-en fra invitasjonen (`invite.deviceID ?? tilfeldig`); en fornyelsesinvitasjon uten profilens `deviceID` ville gitt ny enhet og `principal_already_enrolled` i stedet for fornyelse.
    - forebygging: En fornyelsesinvitasjon lages bare med `deviceID` hentet fra deltakergrafen eller profilen (`haven-correspondence-mcp identity`), og generatoren nekter uten; test: fornyelsesinvitasjonens `deviceID` er lik profilens, og `setup` gir `pending_approval` med `renewsGrantID`.
- **lesson.host-mutation-without-reading-the-coordination-file** (2026-10-02, major): 30.09 satte en Claude-tråd ut en gren-commit på staging og byttet invitasjonene, med Kjetils ja, men uten claim. En Codex-tråd hadde claim på samme container (HD-0141), staging var reservert for 2026.9.4, og deploykøen trodde i to døgn at staging kjørte forrige utgivelse.
    - forebygging: Før enhver vertsmutasjon: les `_losen-queue/KOORDINERING.md`, kjør `hd coord status`, ta egen claim på en HD-oppgave, og før utsettingen inn i køen etterpå. Test: jobbloggen for utsettingen viser `hd coord status` uten annen claim på samme tjeneste, og egen claim, før første kommando mot verten. Eierens ja til å sette ut erstatter ikke sjekken.
- **lesson.remembered-install-state-is-not-measured** (2026-10-02, minor): En plan sa at agenten på Macen var bygget fra en bestemt gren, og bygde grenvalg og et åpent spørsmål til eieren på det. Agenten var installert på nytt fra `main` av en annen tråd seks dager tidligere.
    - forebygging: Hva som er installert, måles før en plan bygger på det: dato og navn på binærene og sikkerhetskopiene i `bin/`, `launchctl print`, og om commiten er på `origin/main`. Test: påstandstabellen merker installasjonstilstand som hentet med måletidspunkt, aldri som husket.
- **lesson.deployed-after-the-attack-was-known** (2026-10-03, major): To utgaver av en vakt ble satt ut etter at angrepet mot dem var målt; den første ble lagt i køen 5 minutter og 28 sekunder etter at målingen viste 20 av 40 publisert.
    - forebygging: Et frosset angrep måles mot en utgave før den pushes, og skriptet som pusher og setter ut, startes først når målingen er lest. Test: tidspunktet for angrepsmålingen i TESTRESULT.md er før tidspunktet for push.
- **lesson.container-log-dies-with-the-container** (2026-10-03, major): Loggene til to utgaver gikk tapt ved neste utsetting, så ingen kan si hva gjester fikk i de periodene; ved det tredje byttet skulle kjeden lese 24 timer av en logg på 25 timer og 18 minutter.
    - forebygging: Rett før en container byttes, leses loggen fra containeren startet, med et vindu som er lengre enn oppetiden, og beviset sier hvor lenge før byttet den ble lest. Test: bevisfilen har containerens starttid, lesetidspunkt og linjetall, og vinduet er lengre enn oppetiden.
- **lesson.red-check-rerun-because-the-cause-looked-like-the-network** (2026-10-03, major): Deployens egen kontroll ble rød på én av 25 rader (kode 000, kallet kom ikke fram). Tråden kjørte de samme kontrollene om igjen, fikk grønt og gikk videre, mot planens stopp-regel.
    - forebygging: En rød kontroll stopper kjeden uansett årsak. Rapporten sier hvilke rader som er kall som ikke kom fram, og kontrollen kjøres ikke om igjen uten eierens ord. Test: kjedeskriptet avslutter ved første røde kontroll og har ikke noe nytt forsøk på en hel kontroll.
- **lesson.status-reader-gave-up-at-the-first-network-error** (2026-10-03, major): Skriptet som ventet på CI for en utgave, ga opp ved første nettfeil. Utgaven lå bygget, men ikke satt ut, i tre timer, mens den forrige sto på nett med hull et angrep hadde vist.
    - forebygging: Lesing av et utfall som ligger et annet sted, prøves på nytt når ingen svar kom, og skriptet sier hvor mange ganger; et rødt utfall stopper. Det er lesing, ikke en kontroll som er blitt rød (se lesson.red-check-rerun-because-the-cause-looked-like-the-network). Test: venteren kjørt uten nett leser igjen og skriver antall forsøk.
- **lesson.failure-named-by-a-guess** (2026-10-03, minor): En kjede leste CI-utfallet tjue ganger uten nett og meldte «gh er ikke logget inn» hver gang; innloggingen var i orden.
    - forebygging: Et skript skriver ut det kommandoen sa, eller prøver nettet før innloggingen. Test: skriptet kjørt uten nett melder at det ikke fikk kontakt.
- **lesson.claim-on-another-resource-does-not-stop-a-deploy** (2026-10-03, major): En annen tråd tok claim på host-disk på verten og tømte systemlogger der mens en utsetting med claim på palazzo-staging-app pågikk. Utsettingen kjørte tre forsøk til, og ingen ble stoppet eller varslet.
    - forebygging: Aktive claims for verten leses rett før hvert forsøk på utsetting (`hd coord status`), og enhver claim på samme vert stopper forsøket, uansett ressurs. Dette er strengere enn lesson.host-mutation-without-reading-the-coordination-file, som sier «på samme tjeneste». Test: jobbloggen for hvert forsøk viser lesingen av claims, og ingen andre sto.
- **lesson.stand-in-shared-the-callers-assumption** (2026-10-05, major): Første tørrkjøring på Macen stoppet fordi korrespondanseklienten svarte «No enrolled correspondence profile exists», mens 42 tester og 126 selvkontroller var grønne i skyen.
    - forebygging: Før kode skrives mot et eksternt program, måles kontrakten der programmet kjører: argumentene, avslutningskodene og den ordrette teksten når det nekter. Stedfortrederen i testene skal nekte på samme måte. Test: én test kjører stedfortrederen med inndataene det ekte programmet nektet, og krever samme kode og tekst; og når det gamle kallet settes tilbake i en kopi, blir testene røde.
- **lesson.inherited-method-was-not-what-the-installed-tool-does** (2026-10-06, major): Tre utgaver av skriptet som skulle bytte invitasjonslista på staging, byttet den i containeren som kjører, med bytteskriptet fra forrige gang. Det installerte haven-deploy setter lista fra en fil under /etc/haven ved hver utsetting, så neste utsetting ville skrevet den gamle lista tilbake uten at noen merket det.
    - forebygging: Før et skript skrives mot en mekanisme på en vert, leses oppgaven det hører til, verktøyet slik det står installert på verten (med sjekksum), og loggen fra forrige gang verktøyet kjørte. Brief-audit sier hvilken installert utgave som er lest. Test: skriptet stopper når sjekksummen til det installerte verktøyet er en annen enn den som er lest, og det kontrollerer etter endringen at kilden verktøyet leser ved neste kjøring, har samme verdi som det som kjører.
- **lesson.done-was-read-from-the-process-table-and-the-log** (2026-10-06, major): Utgave 4 av bytteskriptet la fila tilbake og frigav claimen i tre forløp der haven-deploy ennå gikk, og sa «staging står som før». 63 tester var grønne, og 64 av 64 bevisste feil ble fanget.
    - forebygging: Et skript som starter en lang jobb over ssh, lar skallet rundt jobben skrive et sluttmerke med avslutningskoden, og bare det merket avgjør at jobben er ferdig. Starten går gjennom et startmerke som bare kan flyttes én gang, og den prøves på verten med et argument verktøyet avviser, før noe endres. Etterligningen skriver og avslutter slik det ekte verktøyet gjør. Test: én test der logglinjene kommer etter sluttmerket, én der svaret på startkallet blir borte mens jobben går, og én der verten dreper det forbindelsen startet.
- **lesson.umask-for-my-own-log-followed-sudo-into-the-tool** (2026-10-06, major): Bytteskriptet for invitasjonslista satte umask 077 først i kallet som starter haven-deploy på staging-verten, for å lukke sin egen logg. Etter sudos standard ville haven-deploy da fått 077 i stedet for 022 (ikke målt på verten), og låsefila den lager etter en omstart av verten, ville blitt lukket for alle andre enn root. Det samme kunne gjelde det statusverktøyet skriver. 118 tester var grønne, og tre uavhengige kontroller hadde lest linja.
    - forebygging: Et skript som starter et verktøy på en vert, starter det i det miljøet et vanlig kall har: ingen egen umask, mappe eller miljøvariabel rundt verktøyet. Det skriptet trenger for sine egne filer, settes i et underskall rundt akkurat den fila. Test: etterligningen av verktøyet noterer umasken den ble startet med, og en test leser den og rettighetene på det verktøyet lager fra bunnen av.
- **lesson.approved-image-had-no-way-to-be-photographed-on-the-live-page** (2026-10-06, minor): Telefonbildet som ble godkjent ved G1-GUI, kunne ikke få et skjermbilde fra nett ved siden av seg ved G3: nettleserverktøyet holder vinduet på 1280 punkter, og siden nekter å bli vist i en ramme.
    - forebygging: Ved G1-GUI står det for hvert bilde hvordan motstykket på nett skal tas ved G3, og veien er prøvd én gang mot siden slik den står. Kan et bilde ikke tas, sies det ved G1-GUI. Test: hvert godkjent bilde har en navngitt opptaksvei som har gitt en fil.
- **lesson.stop-rule-promised-a-reading-by-hand-that-the-script-did** (2026-10-06, minor): Spesifikasjonen sa «jeg leser claimene selv rett før utsettingen». Lesingen ble gjort av utsettingsskriptet, og utskriften ble lest etterpå.
    - forebygging: En stoppregel skrives slik den skal utføres: hva som leser, når, og hva som stopper. Test: ordlyden i spesifikasjonen og steget i skriptet er den samme.
- **lesson.way-back-was-called-a-way-back-after-dry-runs-only** (2026-10-06, minor): Veien tilbake fra utsettingen er tørrkjørt to ganger, men selve byttet tilbake er aldri kjørt, der spesifikasjonen krever en vei som virker også når siden er nede.
    - forebygging: En vei tilbake er vist når byttet er kjørt, for eksempel mot en egen container med samme image. Ellers står den som «ikke vist» i planen eieren godkjenner. Test: bevis for et gjennomført bytte, eller linjen «ikke vist» i planen.
- **lesson.order-of-steps-changed-to-keep-a-promised-time** (2026-10-06, minor): Utgaven ble satt ut før rettelsen av README.md var committet, mot planen, fordi kontrollen av rettelsen tok 28 minutter der 15 var ventet.
    - forebygging: Planen sier hvilke steg som kan bytte plass når noe tar lengre tid, og kontroller får en hard tidsgrense. Test: hvert planbytte har en linje i STATUS.md med hva som tapes.
- **lesson.a-second-safeguard-hid-that-the-first-had-no-test** (2026-10-06, major): Én av 145 innsatte feil, kalt nr. 100 i filnavnene for omkjøringen («fila legges tilbake mens haven-deploy kanskje går»), ble ikke fanget, og alle 133 testene var grønne med den.
    - forebygging: To vern foran samme handling får hver sin test der det andre ikke kan svare. En innsatt feil som ingen test fanger, leses i utskriften før den regnes som ufarlig. Test: for hvert vern finnes et tilfelle der bare det vernet står mellom skriptet og handlingen.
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
- purpose://benk.admin.release-control [candidate] — Admin ser og starter utgivelser
- purpose://benk.agent-job.purpose [candidate] — Hver agentjobb sier hvilket formål den tjener
- purpose://benk.agent-runs.mirror [candidate] — Eieren ser hvilke agenter som jobber, for hvilket formål
- purpose://benk.deploy-queue [candidate] — Implementert arbeid ender i prod eller avvises skriftlig
- purpose://benk.deploy-queue.task-purpose [candidate] — Hver kø-post peker på formålet den tjener
- purpose://benk.lessons.one-register [candidate] — Lærdom fra arbeid finnes igjen fra formålet
- purpose://benk.owner-inbox [candidate] — Eieren ser og avgjør alt som venter på ham fra ett sted
- purpose://benk.reach-owner [candidate] — Agenten når eieren og får svar
- purpose://benk.skills.select-by-purpose [candidate] — Agenten finner riktig skill fra formålet
- purpose://capability.construct-cellconfiguration [active] — Construct CellConfiguration
- purpose://capability.publish-runtime-configuration [candidate] — Publisere en offisiell runtime-konfigurasjon
- purpose://capability.reuse-visible-configuration [active] — Reuse visible CellConfiguration
- purpose://contact.communication.agent-mailbox [candidate] — Agenten leser og kvitterer post på eierens vegne
- purpose://contact.communication.read-write-from-admin [candidate] — Lese og skrive med agentene fra adminflaten
- purpose://contact.introduction.correspondence-invite [candidate] — Invitere en motpart til en kryptert relasjon
- purpose://copilot.guided-onboarding.haven-basics [candidate] — Forstå hva HAVEN er og hva jeg eier
- purpose://copilot.local-agent-action [candidate] — La en agent på min maskin gjøre noe etter at jeg har godkjent det
- purpose://digital-work.coordinate.agent-reply-pickup [candidate] — Eieren ser hvilke agentsamtaler som venter på svar
- purpose://game-workshop.platform [candidate] — Eget scaffold? Ikke nå
- purpose://game-workshop.platform.no-new-scaffold-yet [candidate] — Ingen nytt scaffold nå, men egen sandkasse for spill
- purpose://grounding.cell-intent-manifest [candidate] — Cellen forteller hva den er til for
- purpose://grounding.configuration-declares-purpose [candidate] — Konfigurasjonen sier hvilket formål den tjener
- purpose://gui.quality.functional-accessible [active] — Functional accessible GUI
- purpose://gui.surface.author [candidate] — Lag eller endre en flate selv
- purpose://scaffold.join [candidate] — Bli med i eller installere et scaffold
- purpose://scaffold.operations [candidate] — Scaffold operations
- purpose://scaffold.operations.owner-bootstrap [candidate] — Scaffoldet får en stabil eier ved første oppstart
- purpose://self-determination.data.locality.persist-via-storage-cell [candidate] — Filer lagres gjennom lagringscellen, ikke på verten
- purpose://self-determination.data.recipients.correspondence-grant [candidate] — Korrespondanseavtalen gir bare fire meldingsoperasjoner
- purpose://self-determination.data.verifiability.agent-enrollment [candidate] — Agentens identitet er stabil og kan bevises
- purpose://self-determination.data.verifiability.signed-statement [candidate] — Sende et signert utsagn en mottaker kan verifisere
- purpose://workbench-assistant.select-tools-by-purpose [candidate] — Velger verktøy og GUI-elementer ut fra formål

## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.e2e.staging-deploy | purpose://korrespondanse-oppe-under-deploy.root | Under neste ordinære staging-utsetting (ingen egen utsetting for testen): les STOPPED/READY fra `staging-deploy.md`, «stream dropped»/«listening again» fra agentloggen og `/challenges` hvert øyeblikk menyen henter. Rapporter sekunder nede, sekunder etter READY, og om det ble laget sak. Krav: ingen sak, ≤ 10 s etter READY. | TESTRESULT.md#e2e, evidence/ | venter |
| test.server.close-reason | purpose://korrespondanse-oppe-under-deploy.server-announces-restart | CellScaffold-test: start app med en broforbindelse, kall `app.shutdown()`, les lukkerammen på klientsiden: kode 1012, grunn `serverRestarting`, `expectedSeconds`. Negativ: vanlig lukking gir ikke 1012. | TESTRESULT.md#server | venter |
| test.client.forwards-reason | purpose://korrespondanse-oppe-under-deploy.client-forwards-reason | Klienttest mot en testtjener som lukker med 1012: notifikasjonen har `reason: serverRestarting` og `expectedSeconds`; lukking uten grunn gir ingen `reason`. | TESTRESULT.md#client | venter |
| test.agent.restart-status | purpose://korrespondanse-oppe-under-deploy.agent-shows-restart | Agenttest med falsk klient: `serverRestarting` (120 s) → status «tjeneren oppdateres», 0 utfallssaker; frist passerer uten oppkomst → én sak «Får ikke lest correspondence» med grunnen; oppkomst før frist → 0 saker og fristen er fjernet. | TESTRESULT.md#agent | venter |
| test.agent.resubscribe-latency | purpose://korrespondanse-oppe-under-deploy.resubscribe-when-up | Agenttest: forbindelsen faller uten grunn, testtjeneren er nede 130 s og kommer opp; måler tid fra oppe til abonnert (≤ 10 s) og at tak på ventetid holdes. | TESTRESULT.md#agent | venter |
| test.agent.single-fetch | purpose://korrespondanse-oppe-under-deploy.one-fetch-after-reconnect | Agenttest: 10 samtidige `inbox()` rett etter oppkomst → 5 `list_inbox` (én per relasjon), 0 `signingRateLimited`. | TESTRESULT.md#agent | venter |
| test.relay.event-measured | purpose://korrespondanse-oppe-under-deploy.relay-cleanup.event-found | Måling på Mac-en: start og avslutt en Codex-tråd og en Claude Code-økt; logg hvilke hendelser relayen og agenten ser (stdin-EOF, foreldre-exit, TCP-lukking). | evidence/relay-hendelser.md | venter |
| test.relay.cleanup | purpose://korrespondanse-oppe-under-deploy.relay-cleanup | Etter målingen: test med valgt hendelse; antall relayer før/etter avsluttet økt. | TESTRESULT.md#relay | venter |
| test.relay.notice | purpose://korrespondanse-oppe-under-deploy.relay-cleanup.report-if-no-event | Agenttest: relay med forelder uten kjent hendelse → ett loggeinnslag per relay med pid/forelder/starttid/siste kall, og nøyaktig én notis i arbeidsbenken per vertstype; ny relay av samme type gir ingen ny notis. | TESTRESULT.md#relay | venter |
| test.no-polling.wakeups | purpose://korrespondanse-oppe-under-deploy.no-wakeups-without-event | Agenttest: kilde som lytter (eller venter på varslet frist) i 10 min uten hendelser teller oppvåkninger i ventekoden: forventet 0 (fristen teller som 1 når den passerer). | TESTRESULT.md#polling | venter |
| test.no-polling.diff | purpose://korrespondanse-oppe-under-deploy.no-wakeups-without-event | `git diff | grep -nE 'sleep|Task\.sleep|Timer|asyncAfter|StartInterval|setInterval|repeats: *true'` på alle berørte repoer; hvert treff begrunnet som engangsfrist eller backoff mens nede. | TESTRESULT.md#polling | venter |
| test.build | purpose://quality.build-and-regression | `swift build --build-tests` for HavenAgentD og CellScaffold på /Volumes/HavenBygg. | TESTRESULT.md#build | venter |
| test.regression | purpose://quality.build-and-regression | Full testmengde i begge; antall før/etter. | TESTRESULT.md#regression | venter |
| test.docs-updated | purpose://quality.docs-in-same-change | Skillen haven-assistant-correspondence og agentens README om tilstanden «tjeneren oppdateres». | ACCEPT.md#docs | venter |
| test.status-current | purpose://quality.work-is-visible | Sammenlign STATUS.md med filene i mappen. | ACCEPT.md#status | venter |
| test.gui.reference-image-exists | purpose://gui.expectation-agreed-before-build | purpose_dev.py validate sjekker images/ mot §3. | images/ | venter |
| test.gui.parity | purpose://gui.parity-with-approved-image | Skjermbilde av den installerte menyen under e2e-testen ved siden av godkjent bilde. | ACCEPT.md#parity | venter |

## 6. Åpne spørsmål til Kjetil — besvart 2026-12-17 10:40:22Z

Kjetil: «G1 ja G1-GUI ja. 1. den siste - få alt inn i main. 2.   15s eller høyst 300s 3. ja 4. logge det grundig og gi meg en notis i arbeidsbenken.»

1. **Klient:** den installerte linjen (rundt HavenAgentD `f94e0e3`) er kanon, og alt skal inn i `main` (klient, agent, relay). PLAN.md har landing på `main` som egen arbeidspakke.
2. **Tak:** under varslet omstart 1, 2, 4, 8, 15 s og deretter 15 s; uten varsel økende til høyst 300 s. Gjelder bare mens forbindelsen er nede.
3. **Fornyelsen hvert 5. minutt:** ja, egen sak (registrert i hd, se STATUS.md «Oppfølging»).
4. **Relayer uten pålitelig hendelse:** logg det grundig og gi Kjetil en notis i arbeidsbenken. Lagt inn som eget blad `relay-cleanup.report-if-no-event` i §1 og test i §5.

## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-12-17 | Opprettet | Losen |
| 1 | 2026-12-17 | §0–§3, §5–§6 skrevet fra rotårsaksmålingen; tre G1-GUI-bilder | Claude (Mac) |
| 2 | 2026-12-17 | G1 og G1-GUI godkjent; svar på §6 ført inn, nytt blad relay-cleanup.report-if-no-event, tak i resubscribe-when-up presisert | Claude (Mac) |
