"""Skriver §0–§3 og §5–§7 i FORMAALSSPEC.md. §4 (lookup) beholdes; et sitert utvalg settes øverst i §4.

Kjør fra PDD-mappa: python3 bygg/seksjoner.py
"""
from pathlib import Path

P = Path(__file__).resolve().parent.parent / "FORMAALSSPEC.md"
R = "purpose://korrespondanse-oppe-under-deploy"

S0 = """## 0. Intensjon (ordrett) og brief-audit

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
"""

def row(ref, title, parent, outcome, verifier):
    return f"| {ref} | {title} | {parent} | service | correspondence | {outcome} | {verifier} | candidate |"

T = [
    row(f"{R}.root", "Korrespondansen står når tjeneren byttes", "purpose://contact.communication",
        "En planlagt utsetting av staging gjør ikke at Kjetil mister post eller får en «venter på deg»-sak. Signal: menyen lager ingen sak, og ny post er synlig ≤ 10 s etter at tjeneren er klar.",
        "test.e2e.staging-deploy"),
    row(f"{R}.server-announces-restart", "Tjeneren sier fra før den stopper", f"{R}.root",
        "Før containeren stoppes lukker CellScaffold hver broforbindelse med lukkekode 1012 (Service Restart) og en grunn med forventet nedetid. Signal: klienten mottar 1012 + `serverRestarting` + `expectedSeconds`.",
        "test.server.close-reason"),
    row(f"{R}.client-forwards-reason", "Klienten gir grunnen videre til agenten", f"{R}.server-announces-restart",
        "Korrespondanseklienten sender `connectionState: disconnected` med `reason: serverRestarting` og `expectedSeconds` når broen lukkes slik. Signal: notifikasjonen i klientens utdata.",
        "test.client.forwards-reason"),
    row(f"{R}.agent-shows-restart", "Agenten og menyen viser «tjeneren oppdateres», ikke en feil", f"{R}.server-announces-restart",
        "Agenten setter status «tjeneren oppdateres (fra kl. …)» og lager ingen utfallssak før den varslede nedetiden er overskredet; da kommer «Får ikke lest correspondence» som før. Én engangsfrist til den tiden, ingen gjentakende tidtaker. Signal: menybildet i §3 og ingen sak i `/challenges` under en utsetting.",
        "test.agent.restart-status, test.gui.parity"),
    row(f"{R}.resubscribe-when-up", "Agenten er oppe igjen når tjenesten er oppe", f"{R}.root",
        "Mens forbindelsen er nede prøver klienten å koble til med økende ventetid og lavt tak (unntaket 19.11); når forbindelsen er oppe, abonnerer agenten med en gang. Ingen trapp til 1800 s. Signal: ≤ 10 s fra READY_OK til «listening again».",
        "test.agent.resubscribe-latency"),
    row(f"{R}.one-fetch-after-reconnect", "Én innboks-henting etter oppkomst", f"{R}.root",
        "Etter oppkomst hentes lista én gang per relasjon; samtidige lesere venter på den samme hentingen. Signal: 5 signerte `list_inbox` (én per relasjon) og 0 `signingRateLimited` rundt et fall.",
        "test.agent.single-fetch"),
    row(f"{R}.relay-cleanup", "Relayer for avsluttede økter forsvinner ved en hendelse", f"{R}.root",
        "En relay som tilhører en økt som er ferdig, lukkes eller avvises uten tidtaker. Signal: antall relayer = antall levende assistentøkter (± de som ikke har avsluttet).",
        "test.relay.cleanup"),
    row(f"{R}.relay-cleanup.event-found", "Det finnes en pålitelig hendelse for «økta er ferdig»", f"{R}.relay-cleanup",
        "Målt, ikke antatt: hvilken hendelse (stdin-EOF, foreldre-exit, øktslutt fra Codex/Claude, agentens egen tilkoblingsliste) som faktisk kommer når en Codex- eller Claude-økt avsluttes. Signal: måletabell med Codex app-server og Claude.app.",
        "test.relay.event-measured"),
    row(f"{R}.no-wakeups-without-event", "Ingen oppvåkninger uten hendelse", f"{R}.root",
        "Koden som venter (på tjeneren, på fristen, på relayer) våkner bare av en hendelse eller én kjent frist. Signal: 0 oppvåkninger når ingenting skjer; diff-sjekken uten polling-treff.",
        "test.no-polling.wakeups, test.no-polling.diff"),
]

S1 = "## 1. Formålstre\n\n| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |\n|---|---|---|---|---|---|---|---|\n" + "\n".join(T) + """

Regler: velg fra Book 23 og pakkene først; nye noder får `purpose://<slug>.<navn>` med status candidate (statusen står i kolonnen, aldri i navnet; Book/haven_purpose_notation_v1.json) og navngis her, aldri av en modell.
Hvert bladformål skal ha en test i §5. Et formål uten observerbart Goal er ikke klart til arbeid.

Hvem gjør hva (forslag til G2): `server-announces-restart` = CellScaffold; `client-forwards-reason` = korrespondanseklienten (HavenAgentD); `agent-shows-restart`, `resubscribe-when-up`, `one-fetch-after-reconnect`, `relay-cleanup` = HavenAgentD; punkt 4 (én start) = Deploy, se §2.
"""

S2 = """## 2. Avgrensning og avhengigheter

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
"""

S3 = """## 3. Forventningskontrakt — «Det du kommer til å se»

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
"""

S4_TOP = """## 4. Tilknyttede formålspakker og lærdommer (auto fra purpose_dev.py lookup)

### Sitert og brukt i denne spesifikasjonen
- `lesson.remembered-install-state-is-not-measured`: bygg på installert agent `a02b1d8` og målt klient, ikke på `main` (§2, rad «Installert agent» og «Korrespondanseklienten»).
- `lesson.bridge-inferred-architecture-from-one-use`: nedstengingskroken og klientens notifikasjon er lest i kode med sti (§0), ikke sluttet fra loggen.
- `lesson.container-log-dies-with-the-container`: tjenerloggen fra 08:32Z er ikke hentet; beviset er utsettingsloggen og agentloggen. e2e-testen lagrer sin egen logg i `evidence/`.
- `lesson.status-reader-gave-up-at-the-first-network-error` og `lesson.failure-named-by-a-guess`: agenten skal si *hvorfor* den er nede (grunnen fra tjeneren), ikke gjette, og ikke gi opp.
- `lesson.text-ux-is-not-design`: menyendringen godkjennes på bilde (G1-GUI), ikke på tekst.
- `lesson.corr-approval-surfaces-timed-out`: hver avhengighet har egen rad med målt verdi (§2).
"""

S5 = """## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.e2e.staging-deploy | {R}.root | Under neste ordinære staging-utsetting (ingen egen utsetting for testen): les STOPPED/READY fra `staging-deploy.md`, «stream dropped»/«listening again» fra agentloggen og `/challenges` hvert øyeblikk menyen henter. Rapporter sekunder nede, sekunder etter READY, og om det ble laget sak. Krav: ingen sak, ≤ 10 s etter READY. | TESTRESULT.md#e2e, evidence/ | venter |
| test.server.close-reason | {R}.server-announces-restart | CellScaffold-test: start app med en broforbindelse, kall `app.shutdown()`, les lukkerammen på klientsiden: kode 1012, grunn `serverRestarting`, `expectedSeconds`. Negativ: vanlig lukking gir ikke 1012. | TESTRESULT.md#server | venter |
| test.client.forwards-reason | {R}.client-forwards-reason | Klienttest mot en testtjener som lukker med 1012: notifikasjonen har `reason: serverRestarting` og `expectedSeconds`; lukking uten grunn gir ingen `reason`. | TESTRESULT.md#client | venter |
| test.agent.restart-status | {R}.agent-shows-restart | Agenttest med falsk klient: `serverRestarting` (120 s) → status «tjeneren oppdateres», 0 utfallssaker; frist passerer uten oppkomst → én sak «Får ikke lest correspondence» med grunnen; oppkomst før frist → 0 saker og fristen er fjernet. | TESTRESULT.md#agent | venter |
| test.agent.resubscribe-latency | {R}.resubscribe-when-up | Agenttest: forbindelsen faller uten grunn, testtjeneren er nede 130 s og kommer opp; måler tid fra oppe til abonnert (≤ 10 s) og at tak på ventetid holdes. | TESTRESULT.md#agent | venter |
| test.agent.single-fetch | {R}.one-fetch-after-reconnect | Agenttest: 10 samtidige `inbox()` rett etter oppkomst → 5 `list_inbox` (én per relasjon), 0 `signingRateLimited`. | TESTRESULT.md#agent | venter |
| test.relay.event-measured | {R}.relay-cleanup.event-found | Måling på Mac-en: start og avslutt en Codex-tråd og en Claude Code-økt; logg hvilke hendelser relayen og agenten ser (stdin-EOF, foreldre-exit, TCP-lukking). | evidence/relay-hendelser.md | venter |
| test.relay.cleanup | {R}.relay-cleanup | Etter målingen: test med valgt hendelse; antall relayer før/etter avsluttet økt. | TESTRESULT.md#relay | venter |
| test.no-polling.wakeups | {R}.no-wakeups-without-event | Agenttest: kilde som lytter (eller venter på varslet frist) i 10 min uten hendelser teller oppvåkninger i ventekoden: forventet 0 (fristen teller som 1 når den passerer). | TESTRESULT.md#polling | venter |
| test.no-polling.diff | {R}.no-wakeups-without-event | `git diff | grep -nE 'sleep|Task\\.sleep|Timer|asyncAfter|StartInterval|setInterval|repeats: *true'` på alle berørte repoer; hvert treff begrunnet som engangsfrist eller backoff mens nede. | TESTRESULT.md#polling | venter |
| test.build | purpose://quality.build-and-regression | `swift build --build-tests` for HavenAgentD og CellScaffold på /Volumes/HavenBygg. | TESTRESULT.md#build | venter |
| test.regression | purpose://quality.build-and-regression | Full testmengde i begge; antall før/etter. | TESTRESULT.md#regression | venter |
| test.docs-updated | purpose://quality.docs-in-same-change | Skillen haven-assistant-correspondence og agentens README om tilstanden «tjeneren oppdateres». | ACCEPT.md#docs | venter |
| test.status-current | purpose://quality.work-is-visible | Sammenlign STATUS.md med filene i mappen. | ACCEPT.md#status | venter |
| test.gui.reference-image-exists | purpose://gui.expectation-agreed-before-build | purpose_dev.py validate sjekker images/ mot §3. | images/ | venter |
| test.gui.parity | purpose://gui.parity-with-approved-image | Skjermbilde av den installerte menyen under e2e-testen ved siden av godkjent bilde. | ACCEPT.md#parity | venter |
""".replace("{R}", R)

S6 = """## 6. Åpne spørsmål til Kjetil

1. **Hvilken korrespondanseklient er kanon?** Den installerte (21.11, linjen rundt HavenAgentD `f94e0e3`) kan si `channelExpired`; klienten på `main` (`Sources/HavenCorrespondenceMCP`) har ikke `connectionState`. Anbefaling: bygg på den installerte linjen og land den på `main` i samme leveranse.
2. **Tak på ventetiden mens tjeneren er nede.** Anbefaling: 1, 2, 4, 8, 15 s og deretter 15 s så lenge en varslet omstart pågår; uten varsel 10, 30, 60 s og tak 300 s (ikke 1800 s). Det er backoff mens forbindelsen er nede, og den stopper når den er oppe (unntaket 19.11).
3. **Fornyelsen hvert 5. minutt** (60 signerte kall i timen for fem relasjoner) står utenfor denne PDD-en. Vil du ha den som egen sak?
4. **Relay-rydding hvis ingen pålitelig hendelse finnes:** skal agenten da avvise nye kall fra en relay hvis forelder er en kjent «langlevende vert» (Codex app-server, Claude.app) og la den ligge, eller skal saken stoppe der og meldes til Codex/Anthropic? Avgjøres etter målingen i `relay-cleanup.event-found`.
"""

S7 = """## 7. Revisjonslogg

| Iterasjon | Dato | Hva endret seg | Hvem |
|---|---|---|---|
| 0 | 2026-12-17 | Opprettet | Losen |
| 1 | 2026-12-17 | §0–§3, §5–§6 skrevet fra rotårsaksmålingen; tre G1-GUI-bilder | Claude (Mac) |
"""

s = P.read_text()
i0, i4, i5 = s.index("## 0."), s.index("## 4."), s.index("## 5.")
i4b = s.index("## Formålspakker som festes")
s = s[:i0] + S0 + "\n" + S1 + "\n" + S2 + "\n" + S3 + "\n" + S4_TOP + "\n" + s[i4b:i5] + S5 + "\n" + S6 + "\n" + S7
P.write_text(s)
print("skrevet", P)
