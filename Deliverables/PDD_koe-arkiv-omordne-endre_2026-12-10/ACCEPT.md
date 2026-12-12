# ACCEPT — kø-arkiv, omordning og endring (HD-0663)

Bygget fra bevisfilene i `evidence/`, 11.12.2026 ca. 20:10Z. HavenAgentD `claude/queue-control-20261211` @ 16685f8 (hele suiten sist kjørt på 5255076; 16685f8 endrer bare Endre-arket, Køer-testene kjørt)
(lokal, ikke pushet, ikke installert). ko.py i `_losen-queue/verktoy` (sha256 3d02a6d3…, kopi i `kode/verktoy/`).
Utfører: Claude (Losen-tråden på Mac-en). Dette er grunnlaget for G3. Om formålet er oppnådd, avgjør Kjetil.

**Hvordan rendringene er laget:** `QueuesPage` i `NSHostingView`, 1280×800, lyst tema, med eksempeljobbene fra bildene
(`QueuesPageSnapshotTests`, køjobb r9). Rendringene viser siden uten vinduets tittellinje; den kommer fra adminvinduet.
Rendringene viser at siden tegnes riktig. Klikk i en installert app er ikke prøvd, fordi ingenting er installert ennå.

## §3 rad for rad

### 1. Liste med plass, ↑ ↓, dra, Endre, Arkiver

| Godkjent bilde | Rendring |
|---|---|
| ![](images/koer-liste-v1.png) | ![](evidence/skjermbilder/koer-liste-v1-render.png) |

| Forventet | Faktisk | Bevis |
|---|---|---|
| Kølista KØER/FELLES med antall | lik | rendring |
| «maks 2 samtidig», «eller dra i ⋮⋮» | lik | rendring |
| Fanene Venter, Kjører, Holdt, **Ferdig**, Arkivert | lik; Ferdig uten antall som i bildet | rendring, `finishedTabIsNewestFirstAndReadOnly` |
| ↑ grå på første, ↓ grå på siste | lik | rendring |
| **Dra flytter** | dra og slipp sender samme `move` som ↑ ↓, til plassen der du slipper | `dragAndDropSendsMoveToTargetPlace` |
| Runneren følger rekkefølgen | ende-til-ende i ekte kø: startet 0, **3**, 1, 2 etter at nr. 3 ble flyttet | `e2e-koetest-r7.txt` (runner.log) |
| Avvik | dra-håndtaket er svakere tegnet enn i bildet; tallene i sidelista er ekte fra eksempeldata (bildet viser 7/2/12/31) | |

### 2. Overlay «Endre jobb»

| Godkjent bilde | Rendring |
|---|---|
| ![](images/koer-endre-v1.png) | ![](evidence/skjermbilder/koer-endre-v1-render.png) |

| Forventet | Faktisk | Bevis |
|---|---|---|
| Alle feltene redigerbare, plass og ankomst beholdes | lik; bare endrede felt sendes, plass uendret | `editSendsOnlyChangedFields`, ko.py `test_endre_ti_ganger_og_touch_tre_ganger` |
| Endringslinje nederst | «Ingen felt endret» / antall og hvilke | rendring |
| Endring virker i ekte kø | `arg` 5→3 via cellen; jobben sov 4 s | `e2e-koetest-r7.txt` |
| Bane + «Plass i køen», Modus + «Frist (min)» på samme rad | lik (rettet 11.12 ca. 21:05 lokal tid, HavenAgentD 16685f8, køjobb r10: 10 Køer-tester grønne) | rendring, `editRowsPairModeWithDeadline`, `evidence/agentd-r10.txt` |
| Avvik | Skript og Argument er to felt (bildet: ett), fordi køen lagrer dem hver for seg; etiketten «Eier» står tett inntil «Oppdrag (prompt)» | |

### 3. Arkiver-dialog med påkrevd grunn og TTL

| Godkjent bilde | Rendring |
|---|---|
| ![](images/koer-arkiver-v1.png) | ![](evidence/skjermbilder/koer-arkiver-v1-render.png) |

| Forventet | Faktisk | Bevis |
|---|---|---|
| Grunn påkrevd, Arkiver grå uten grunn | lik | rendring, `archiveNeedsReasonAndCarriesReplacement` |
| «Erstattet av» (valgfritt) | lik; føyes til grunnen | samme test |
| Slettes etter 30 d, varsel 3 d før | lik; TTL testet med simulert klokke | TESTRESULT#ttl |
| Arkiver og gjenopprett i ekte kø | samme rang tilbake | `e2e-koetest-r7.txt` |
| Avvik | bildet viser feltene utfylt; rendringen viser dem tomme | |

### 4. Kjørende jobb: låst, bare Stopp

| Godkjent bilde | Rendring |
|---|---|
| ![](images/koer-kjorer-v1.png) | ![](evidence/skjermbilder/koer-kjorer-v1-render.png) |

| Forventet | Faktisk | Bevis |
|---|---|---|
| «Kjører siden HH:MM i inbox-x · pid N» | lik | rendring, `runningLineShowsStartLaneAndPid` |
| Endre og flytt avvist | `running` fra tjenesten | TESTRESULT#tilgang |
| «Se logg · stderr» | stiene til stdout- og stderr-loggen | rendring |
| **Stopp jobben … virker** | knappen ber om grunn, så «Stopp nå». I ekte kø: 2 prosesser stoppet, jobben tilbake som `.job.hold.STOPPET`, én logglinje | `e2e-koetest-r7.txt` (stopp) |
| Funn | stopp fant 0 prosesser i launchd-startede jobber før rettingen; rettet i ko.py | TESTRESULT#tilgang |

### 5. Felles arkiv med Gjenopprett og slettedato

| Godkjent bilde | Rendring |
|---|---|
| ![](images/koer-arkiv-v1.png) | ![](evidence/skjermbilder/koer-arkiv-v1-render.png) |

| Forventet | Faktisk | Bevis |
|---|---|---|
| Arkivet på tvers, filter per kø, Vis og Gjenopprett, «varsel sendt» | lik | rendring, `waitingRowsFollowPlaceAndArchiveSpansQueues` |
| Sak i «Trenger deg» 3 d før sletting | `QueueArchiveNoticeProvider` | `archiveNoticeBecomesANeedsYouChallenge` |

### Ferdig (fanen i bildet, uten eget bilde)

![](evidence/skjermbilder/koer-ferdig-v1-render.png)

Siste ferdige jobber fra `done/`, nyeste først, med EXIT («exit 0» / «feilet · exit 1»), ferdigtid og Vis (bare lesing:
svar- og loggsti). En ferdig jobb kan ikke arkiveres, flyttes eller endres. Bevis: `finishedTabIsNewestFirstAndReadOnly`,
`buildQueueListsFinishedReadOnlyAndRunningWithStartTime`, ko.py `FerdigOgKjorerTest`.

### 6. Samsvarstester for hver adapter

TESTRESULT#kontrakt: samme fixture mot byggekø, hd, agent-spool og AgentJobs, grønt i alle fire. WorkItem: ikke
tilgjengelig, med grunn.

### 7. Migreringsrapport

TESTRESULT#migrering: utført 12.12 11:15Z etter Kjetils «ja, migrer»; 57 inn = 57 arkivert. Runnerens egne hold (25) ligger igjen med vilje.

## Ikke prøvd

- Klikk i en installert meny-app (krever bygg og installasjon av agent og meny).
- Stopp av en Codex- eller Claude-jobb (bare skriptjobb).
- Hele suiten har én ustabil test utenfor denne endringen (HD-0667).
