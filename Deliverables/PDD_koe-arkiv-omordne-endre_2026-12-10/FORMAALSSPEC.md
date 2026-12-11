# PDD: Arkivere, omordne og endre jobber i alle køene — FORMAALSSPEC (utkast v1, 10.12.2026)

Mappe nå: `/mnt/project-files/Losen/formaal/koe-arkiv-omordne-endre/` (prosjektfiler).
Flyttes til `/Users/kjetil/Build/Digipomps/HAVEN/CellProtocolDocuments/Deliverables/PDD_koe-arkiv-omordne-endre_2026-12-10/` når G1 er gitt.
Status: G1 godkjent 2026-12-11 · G1-GUI godkjent 2026-12-11 (bilder i `images/koer-*-v1.png`) · G2 godkjent 2026-12-11.

## §0 Intensjon (Kjetils ord, ordrett)

> «I alle køene må vi ha mulighet for å arkivere jobber. Vi må kunne endre rekkefølge. Og endre» (10.12 11:29Z)
> «Vi trenger mulighet til å endre jobbene. Vis et overlay med redigerbare detaljer.» (10.12 11:31Z)

### Revisjon av forutsetninger (lest på Macen 10.12 ~11:35–11:45Z, bare lesing)

| Påstand | Status | Kilde |
|---|---|---|
| Det finnes seks køer med jobber: byggekøen `_losen-queue`, Deploy-oppgaver (hd), `.agent-spool`, AgentJobs i HavenAgentD, AdminFundingQueue og WorkItem i CellScaffold | retrieved | runner.sh, HAVEN-Deploy/tools/hdlib, .agent-tools/agent_job_runner.py, HavenAgentCells/AgentJobsCell.swift, CellScaffold main 732e477b4 |
| Ingen kø har arkiv. `_losen-queue` bruker frie suffikser (`.hold.TRUKKET-…`, `.ERSTATTET-AV-…`, 47 stk. nå); `done/` har 18 448 filer som aldri ryddes | retrieved | inbox-*/, done/ |
| Byggekøen er FIFO etter jobbfilas mtime (runner.sh:322-334). Omordning bare via `FORAN` (Deploy-eier). Redigering av en ventende `.job` flytter den bakerst | retrieved | runner.sh, LES_MEG.md:399-404, KOORDINERING.md:11266 |
| hd: FIFO etter `created`; `hd task set` endrer status/eier/note, ikke tittel/formål; ingen arkivstatus (HANDOFF_REQUIRED brukes som «forkastet») | retrieved | hdlib/core.py:20-60, status.py:20-30, cli.py:244, dispatch.py:125 |
| `.agent-spool` tas i alfabetisk filnavnrekkefølge | retrieved | agent_job_runner.py:351 |
| AgentJobs har ingen cancel/archive/reorder/edit | retrieved | AgentJobsCell.swift:40-60, AgentJobModels.swift:320 |
| WorkItem har allerede omordning (`rank`, `board.moveCard`) og redigering (`update`) | retrieved | WorkItemCell.swift:975, 1104-1109, 1515-1530 |
| Et eget kødesign fra en tidligere tråd finnes | **unavailable**: ikke funnet på disk; Deploy skrev 09.12 at den ikke kjente det | KOORDINERING.md:11273, DEPLOY-VIKAR-CODEX-20261209.md:47-48 |
| Jobbkortet i Utviklerbenken (PDD_jobber-i-utviklerbenken, G2 02.12) har «Endre/Trekk tilbake», men de gjelder tillatelsen (JobGrant), ikke køen. Grenen `claude/jobbkort-20261202` er ikke pushet. Ingen skrivevei fra Utviklerbenken til Macens kø | retrieved | den PDD-ens §1, AVVIK-faktisk-v1.md, CellScaffold/_wt-jobbkort-20261202 |

## §1 Formålstre

Rot: `purpose://candidate.koe-styring` — *Den som eier en kø kan rydde, prioritere og rette ventende jobber selv, uten å redigere filer for hånd, og ingen jobb går tapt eller mister plassen ved en feil.*

| Id | Mål (outcome) | Suksesssignal | Verifikator |
|---|---|---|---|
| ks.kontrakt | Én felles kø-kontrakt (`list`, `archive`, `restore`, `move`, `edit`, `stop`) som alle køer implementerer gjennom en adapter | Samme samsvarstester (§5 T1) går grønt for hver adapter | `QueueControl`-samsvarssuite |
| ks.plass | En jobbs plass er lagret eksplisitt (rang), ikke avledet av mtime/filnavn/created | Endre en ventende jobb 10 ganger → samme plass; `touch` endrer ikke rekkefølgen | T2 |
| ks.arkiv | Arkivering tar jobben ut av kjøringen med påkrevd grunn, kan gjenopprettes til gammel plass, og slettes automatisk etter TTL med varsel (TTL-prinsippet 13.11) | Arkivert jobb startes aldri; gjenopprett gir samme rang; sletting skjer etter 30 d, varsel 3 d før | T3, T4 |
| ks.arkiv.migrer | De frie hold-suffiksene og `arkiv-20261110/` flyttes én gang inn i arkivet med suffikset som grunn | 0 frie suffikser igjen i innboksene; antall inn = antall arkivert | T5 |
| ks.rekkefolge | Eier kan flytte en ventende jobb opp/ned eller til en plass; runneren følger den nye rekkefølgen ved neste runde | Etter flytt starter jobbene i vist rekkefølge (målt i runner.log) | T6 |
| ks.endre | Overlay med redigerbare detaljer: tittel, formål, bane, modus, frist, arbeidsmappe, skript/argument, leveranse, oppdrag (prompt), «venter på Kjetil». Lagre beholder plass og ankomsttid og viser hva som er endret | Lagre → filene/oppgaven har nye verdier, rang og ankomst uendret, endring logget | T7, T8 (GUI) |
| ks.kjorer | En jobb som kjører kan ikke endres eller flyttes; den kan stoppes og havner da under Holdt med logg | Endre/flytt avvises med grunn; stopp gir hold + loggrad | T9 |
| ks.tilgang | Bare kø-eier og Deploy-eier kan flytte eller arkivere andres jobber; en tråd/agent kan endre og arkivere sine egne ventende jobber, aldri flytte seg selv foran andre (ingen sniking) | Forsøk fra uautorisert avsender avvises og logges | T10 |
| ks.logg | Hver arkivering, gjenoppretting, flytting, endring og stopp logges med hvem, når, før/etter og grunn | Én linje per handling i `queue-events.log` (og hd events for hd) | T11 |
| ks.flate | Flaten «Køer» viser alle køer med samme liste, knapper og overlay (bilder `images/koer-*-v1.png`) | Skjermbilde av kjørende flate = godkjent bilde; knappene treffer ekte operasjoner | T8, G3 |

## §2 Avgrensning og avhengigheter

Ikke med:
- AdminFundingQueue (tilgangs-/påfyllsforespørsler): det er søknader som godkjennes eller avvises, ikke jobber i kø. Foreslås utenfor; se §6 Q2.
- Tillatelser (JobGrant) og «Trekk tilbake/Endre» i jobbkortet: egen PDD (jobber-i-utviklerbenken).
- Ingen sletting av `done/` i denne omgangen utover TTL på arkivet (egen opprydding kan følge).

Avhengigheter (må virke først):
| Avhengighet | Verifikator | Målt |
|---|---|---|
| Runneren (launchd `org.digipomps.losen-queue`) kjører | pid i `launchctl list` | ja, pid 30420 10.12 |
| `hd` leser rang fra oppgaven og `dispatch.py` respekterer den | T6 for hd | ikke målt (finnes ikke ennå) |
| Flaten der overlayet bor kan skrive til Macens køer | se §6 Q1 | ikke målt |

## §3 Det du kommer til å se

| Leveranse | Type | Hvor |
|---|---|---|
| Liste med plass, ↑ ↓, dra, Endre, Arkiver | kjørende flate + bilde | `images/koer-liste-v1.png` |
| Overlay «Endre jobb» med redigerbare felt og endringslinje | kjørende flate + bilde | `images/koer-endre-v1.png` |
| Arkiver-dialog med påkrevd grunn og TTL | kjørende flate + bilde | `images/koer-arkiver-v1.png` |
| Kjørende jobb: låst, bare Stopp | kjørende flate + bilde | `images/koer-kjorer-v1.png` |
| Felles arkiv med Gjenopprett og slettedato | kjørende flate + bilde | `images/koer-arkiv-v1.png` |
| Samsvarstester for hver adapter | testutskrift | TESTRESULT.md#kontrakt |
| Migreringsrapport for de frie suffiksene | fil | TESTRESULT.md#migrering |

Bildene er HTML-skisser i 1280×800 (kilde `images/koer-mockup-v1.html`). Jobbene i dem er eksempler, ikke ekte køinnhold.

## §4 Lærdommer som gjelder

- lesson.paste-command-instead-of-queue: Kjetil skal aldri få kommandoer å lime inn; flaten gjør det.
- lesson.host-mutation-without-reading-the-coordination-file: endring av køen på verten skal skje gjennom én vei som logger, ikke filredigering.
- lesson.tested-a-different-path-than-production: GUI-testen kjører mot den ekte køen (en testbane), ikke en kopi.
- lesson.local-main-is-not-main / branch-is-empty: grenen sjekkes pushet før G3.
- Funn 10.12: «touch flytter bakerst» (KOORDINERING.md:11266) er rotårsaken til at redigering i dag er farlig → ks.plass.

## §5 Avledede tester

| Id | Test | Hvordan | Bevis |
|---|---|---|---|
| T1 | Samsvar per adapter | samme suite mot byggekø, hd, spool, AgentJobs (og WorkItem) | TESTRESULT#kontrakt |
| T2 | Plass bevares | endre 10×, `touch` 3× → rang uendret | #plass |
| T3 | Arkivert startes aldri | arkiver, la runneren gå 3 runder | runner.log |
| T4 | TTL | simulert klokke: varsel ved 27 d, sletting ved 30 d | #ttl |
| T5 | Migrering | tørrkjøring viser 47 → arkiv; ekte kjøring teller likt | #migrering |
| T6 | Rekkefølge følges | 3 jobber i testbane, flytt nr. 3 først, se startrekkefølge | runner.log |
| T7 | Endring lagres | felt for felt, før/etter i fila/oppgaven | #endre |
| T8 | GUI | skjermbilde av flaten i 5 tilstander mot bildene, knapper trykkes | #gui |
| T9 | Kjørende låst | endre/flytt avvist; stopp → hold + logg | #kjorer |
| T10 | Tilgang | tråd prøver å flytte seg foran → avvist og logget | #tilgang |
| T11 | Logg | hver handling gir én linje | queue-events.log |

## §6 Åpne spørsmål (som endrer treet)

- **Q1 Hvor skal flaten bo?** Anbefaling: adminsiden i menyappen (HavenAgentD) på Macen, fordi den kan skrive til køene direkte i dag; operasjonene lages som en celle (`QueueControl`) med MCP-nøkler, så Utviklerbenken kan bruke samme kontrakt når broen (WP4) finnes. Alternativ: Utviklerbenken i CellScaffold først, men den har ingen skrivevei til Macens kø ennå.
- **Q2** Skal AdminFundingQueue med? Anbefaling: nei (forespørsler, ikke jobber).
- **Q3** TTL for arkivet: 30 dager med varsel 3 dager før?

## §7 Endringslogg

- v1 10.12.2026: første utkast etter kartlegging. Q1–Q3 avgjort etter anbefaling (Kjetil 10.12 11:36Z «Gjør det som gjenstår og dine anbefalinger»).
- 11.12.2026 13:21Z: Kjetil «G1 og G1-GUI godkjent».
- 11.12.2026 16:41Z: Kjetil «G2 godkjent. Push PPD».
- 11.12.2026 17:06Z: WP1–WP3 levert og testet (HD-0663, TESTRESULT.md). Funn om rekkefølgen når en bane nettopp er blitt ledig (finnes også i runneren før 11.12) er lagt som egen oppgave HD-0664 hos Deploy-eieren.
