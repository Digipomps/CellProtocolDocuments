# PLAN — korrespondanse oppe under deploy

G1 og G1-GUI godkjent 2026-12-17 10:40:22Z. Denne planen ber om G2.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå (G2) | Si ja eller nei til de fire punktene i «Ja-er denne leveransen trenger» under | Da spør jeg ikke om noe mer før G3 |
| Etter AP10 | Ingenting: jeg måler på neste ordinære staging-utsetting | Ingen egen utsetting for testen |
| G3 | Se på menyen og måletallene i ACCEPT.md | Aksept |

## Ja-er denne leveransen trenger (spør én gang)

1. **Landing på main** i CellProtocol, CellScaffold og HavenAgentD (din regel «få alt inn i main»). Én push til main per repo, etter grønn full testmengde lokalt (`land-cellprotocol.sh` for CellProtocol; samme gate for de andre). En push til main i CellProtocol og HavenAgentD starter CI der (GitHub-minutter; HavenAgentD på macOS). Ingen PR-er underveis.
2. **CellScaffold-endringen (AP2) i neste staging-image** via Deploys vanlige tog (samlet med det som står der og venter, regelen 16.12). Prod følger toget når du sier ja der; endringen gjør bare noe ved nedstenging.
3. **Installere ny agent, klient og meny på Mac-en** når AP10 er grønn (i et Deploy-vindu, ingen omstart av noe annet).
4. **Ende-til-ende-målingen tas på neste ordinære staging-utsetting**, ikke på en egen.

## Rekkefølge og avhengigheter

- **HD-0669** (installert post- og korrespondanselinje inn i HavenAgentD main) og samlet polling-kandidat `4cbcaa1` (tråden «Fjern all gjenværende polling») må lande først. Installert agent `a02b1d8` ligger 222 commits foran og 40 bak `origin/main`; klientlinjen `f94e0e3` 26 foran og 98 bak. Jeg bygger ikke en tredje linje ved siden av.
- AP1 (CellProtocol) før AP2–AP3. AP4–AP6 kan skrives parallelt med AP1–AP3 mot falsk klient.
- AP7 (måling) før AP8.

## Arbeidspakker (1:1 mot bladformål)

| AP | purposeRef | Hva | Repo / filer | Utfører | Test(er) som skal bli grønne | Artefakter (§3) |
|---|---|---|---|---|---|---|
| AP0 | (forutsetning for alle) | Sjekk at HD-0669 og `4cbcaa1` er på HavenAgentD main og at klientendringene fra `f94e0e3` er med; mangler de, lander jeg dem i samme runde (ditt svar 1) | HavenAgentD | Claude (Mac) | test.build, test.regression på main | TESTRESULT.md#build |
| AP1 | korrespondanse-oppe-under-deploy.server-announces-restart (transportdelen) | Transporten gir lukkekode og grunn videre til delegaten i stedet for å kaste dem | CellProtocol `Sources/CellBase/Cells/Bridging/LightweightBridgeTransport.swift` (`didCloseWith`), `Sources/CellApple/WebSocketConnection.swift` | Claude (Mac) | test.client.forwards-reason (CP-enhetstest: 1012 + grunn når fram; vanlig lukking gir ingen grunn) | TESTRESULT.md#client |
| AP2 | korrespondanse-oppe-under-deploy.server-announces-restart | `shutdown()` lukker hver broforbindelse med 1012 og `{"r":"serverRestarting","s":N}`; N fra Deploys svar (miljøvariabel eller fil), utelatt når ukjent | CellScaffold `Sources/ScaffoldKit/AuthenticatedBridgeIngress.swift` | Claude (Mac) | test.server.close-reason | TESTRESULT.md#server |
| AP3 | korrespondanse-oppe-under-deploy.client-forwards-reason | Klienten sender `reason: serverRestarting` og `expectedSeconds` i frakoblingsnotifikasjonen | HavenAgentD `Sources/HavenCorrespondenceMCP` (main-linjen etter AP0) | Claude (Mac) | test.client.forwards-reason | TESTRESULT.md#client |
| AP4 | korrespondanse-oppe-under-deploy.agent-shows-restart | Status `serverRestarting(since, expectedUpBy)`, én engangsfrist, ingen utfallssak før fristen; statuslinjen i menyen | HavenAgentD `MCPCorrespondenceSource.swift` (`received`, `streamDropped`), `ChallengeInboxService.swift` (kallstedet for `attentionChallenge`), menyen (statuslinje) | Claude (Mac) | test.agent.restart-status, test.gui.parity | images/ (referanse), ACCEPT.md#parity |
| AP5 | korrespondanse-oppe-under-deploy.resubscribe-when-up | Ventetider 1, 2, 4, 8, 15 s (tak 15) ved varslet omstart, ellers 10, 30, 60, 120, 300 s (tak 300); abonner straks når forbindelsen er oppe | `MCPCorrespondenceSource.swift` (`resubscribeDelaysSeconds`, `startResubscribeSeriesIfStillDown`) | Claude (Mac) | test.agent.resubscribe-latency | TESTRESULT.md#agent |
| AP6 | korrespondanse-oppe-under-deploy.one-fetch-after-reconnect | Samtidige `inbox()` deler én henting per relasjon | `MCPCorrespondenceSource.swift` (`inbox`, `fetchListing`) | Claude (Mac) | test.agent.single-fetch | TESTRESULT.md#agent |
| AP7 | korrespondanse-oppe-under-deploy.relay-cleanup.event-found | Mål hvilke hendelser relay og agent ser når en Codex-tråd og en Claude Code-økt avsluttes (stdin-EOF, foreldre-exit, TCP-lukking) | måleskript under `HAVEN-Deploy/_handoff/KORR-RELAY-MAALING-20261217/`, ingen kodeendring | Claude (Mac) | test.relay.event-measured | evidence/relay-hendelser.md |
| AP8 | korrespondanse-oppe-under-deploy.relay-cleanup, …relay-cleanup.report-if-no-event | Rydd på hendelsen AP7 fant; for vertstyper uten pålitelig hendelse: grundig logg per relay og én notis i arbeidsbenken per vertstype. Ruten agent → arbeidsbenk-notis ble ikke funnet ved søk 17.12; AP8 starter med å finne den (arbeidsbenkmålene i agentens config). Finnes den ikke, spør jeg deg før jeg lager en | HavenAgentD `Sources/HavenCorrespondenceRelay/main.swift`, `Sources/HavenAgentRuntime/CorrespondenceForwarding.swift` | Claude (Mac) | test.relay.cleanup, test.relay.notice | TESTRESULT.md#relay |
| AP9 | korrespondanse-oppe-under-deploy.no-wakeups-without-event | Teller oppvåkninger i ventekoden; diff-sjekk for polling i alle tre repoer | alle | Claude (Mac) | test.no-polling.wakeups, test.no-polling.diff | TESTRESULT.md#polling |
| AP10 | pkg.std.everything-works | `swift build --build-tests` og full testmengde i CP, CS, HavenAgentD på /Volumes/HavenBygg (kø, START/FRIGITT); land på main (ja 1); dokumentasjon (skill haven-assistant-correspondence, agentens README) | alle | Claude (Mac), Losen-køen | test.build, test.regression, test.docs-updated | TESTRESULT.md, ACCEPT.md#docs |
| AP11 | korrespondanse-oppe-under-deploy.root | Installer på Mac-en (ja 3); CS i staging-toget (ja 2); mål på neste utsetting (ja 4) | — | Claude (Mac), Deploy | test.e2e.staging-deploy, test.gui.parity | TESTRESULT.md#e2e, evidence/ |

## Kodegjennomgang

Codex leser diffen for AP1–AP8 uavhengig før landing (ingen bygg). Funn rettes før AP10.

## Ikke med

Punkt 4 (Deploy, `HAVEN-Deploy/_handoff/KORR-DEPLOY-EN-START-20261217/BESTILLING.md`), fornyelsen hvert 5. minutt (HD-0740), signeringskvoten og menyens 20 s-henting (polling-tråden), prod for korrespondansen.

## Funn etter G1

CellProtocols transport kaster lukkekoden og grunnen (`LightweightBridgeTransport.swift:410`: `didCloseWith` kaller bare `requestDisconnect(notify: true)`). Det gjør CellProtocol til et berørt repo (AP1). Formålstreet er uendret.
