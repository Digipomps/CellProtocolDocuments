# Formålsspesifikasjon — daglig omstart av tråder med bevart tilstand

Oppgavemappe: `PDD_daglig-omstart-traadtilstand_2026-12-14` · Opprettet 2026-12-14 · Iterasjon 1 (G1 godkjent 2026-12-14) · HD-0677

> Regel: ingen plan før G1 er godkjent av Kjetil. For GUI: ingen implementering før G1-GUI (rendret bilde) er godkjent.
> Et dokument om leveransen teller aldri som leveransen.

## 0. Intensjon (ordrett) og brief-audit

Kjetil, 12.12.2026:

> Vi må egentlig pensjonere alle tråder - både her og i codex hver morgen før jeg står opp.  Men da må vi være sikre på at nok kontekst blir lagret så vi ikke mister viten. Da vil jeg også ha en liste på alle tråder som er "føniks-et". Både i utvikler arbeidsmenken ig i HAVEN agent admin flaten. Vurder hva som må til og struktur i perpektiv av hva vi gjør med kontekst styring, besktivelser av mening med formål og interesser og kontroll fra skyscaffold. Engasjer astra 6.3

Kjetil, 13.12.2026:

> Alle tråder må skrive tilstanden sin - som jeg har bedt om. Dette skal representeres i arbeidsbenken slik at vi kan ta tilstanden fra hvilken som helst tråd og skifte språkmodell. Jeg vil at alle tråder skal starte på nytt hver dag.

Dette er en fortsettelse, ikke et nytt påfunn. Kjetil ba om det samme 30.11.2026: «Vi trenger å ivareta kontekst, slik at vi hver morgen kan starte nye tråder som har nok kontekst til å fortsette der den forrige slapp», med tillegget «Dette må gjenspeiles i arbeidsbenkene også» (G1 og G2 den dagen, mål M1–M7 i `HAVEN-Deploy/_handoff/KONTEKST-20261130/`). Regelen står i rot-`CLAUDE.md` og `AGENTS.md`. Den blir ikke fulgt: se målingene under.

**Hvem har lest hva.** Astra 6.3 (Codex, køjobb `hd0677-foniks-astra-motlesning-r1`) leste kildene uavhengig og angrep forslaget. Rapporten ligger i `HAVEN-Deploy/_handoff/HD-0677/ASTRA-MOTLESNING.md` med fil og linje per funn. Claude (Fable 5.2) leste `_tilstand/INDEKS.md`, `_tilstand/REGLER.md`, fem strømmer, STATUS i fem PDD-er, §1 i vekker-PDD-en og toppen av `PLAN-TILSTAND-G2-20261130.md`. En leseagent (Claude Opus 5.5, bare lesing) kartla de samme områdene 12.–13.12 og fant det samme; tillegget derfra er Codex-bestillingskøen i §2. Ingen av oss har sett flatene innlogget, og ingen har lest skyøkter eller Cowork.

| Påstand i intensjonen / antatt kapabilitet | Audit | Kilde |
|---|---|---|
| «som jeg har bedt om»: trådene skal skrive tilstand | retrieved | rot-`CLAUDE.md` «start og slutt med tilstandsfila» (30.11); `_tilstand/REGLER.md` regel 17 og 18 |
| Trådene skriver tilstanden sin | contradicted | 5 av 34 strømmer skrevet siste døgn (Astra, 13.12 22:55Z); 3 av 34 målt av Claude 13.12 18:50Z |
| Skrivingen håndheves | contradicted | `~/.claude/settings.json` har én Stop-krok, og den gjelder læringsfangst. Ingen krok for tilstand hos Claude eller Codex |
| Tilstanden vises i arbeidsbenken | contradicted | Speiljobben 13.12 stoppet med HTTP 400 (`_losen-queue/done/speil-tilstand-20261213.svar.md`). Strømmen `agent-bro` (09.12, ikke kontrollert på nytt): lesing fra staging feiler |
| Det finnes en liste over agenter i utviklerbenken | retrieved, ikke i drift | Kode for «Jobber → Agenter» på CellScaffold-gren `claude/jobbkort-20261202` (0996e83dd), ikke på main, ingen åpen PR |
| HAVEN Agent har en adminflate | retrieved | Menyappen har adminvindu med Trenger deg, Post og Køer (HavenAgentD a02b1d8, installert 13.12 ifølge `koekontroll-installert-r19.svar.md`). Ingen liste over tråder |
| En tråd kan startes og stoppes av et skript | delvis retrieved | Målt 08.12 i vekker-PDD-en: melding til en levende Claude-økt gir ny tur; `codex exec resume` fortsetter samme tråd. Begge er ny tur i samme tråd, ikke ny tråd. Ny tråd med overtakelse er ikke prøvd |
| En annen modell kan fortsette fra tilstanden | unavailable | Aldri prøvd. Dagens strøm har ikke modell, sjelden formålsref (1 av 34), og ikke ulagrede endringer |
| Skyscaffold kan styre tråder på Mac-en | unavailable | Signert fjernhandling finnes i agentkoden, men ingen handling for å starte eller pensjonere en tråd, og ikke påvist i drift |
| Agenten kan kjøre noe til fast tid | retrieved, ikke i drift for dette | `ScheduledEventService` i HavenAgentD; siste kjøring i tilstandsfilen er fra 10.07 |

## 1. Formålstre

| purposeRef | Tittel | parentRef | scope | scopeName | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|---|---|
| purpose://daglig-omstart-traadtilstand.root | Arbeidet fortsetter hver morgen i nye tråder, uansett modell, uten tapt viten | purpose://benk.agent-runs.mirror | scaffold | digipomps-workbench | Hver morgen er hver registrert tråd enten overtatt av en ny tråd etter kontroll, utsatt med grunn, eller avsluttet. Ingen tråd mangler i regnskapet. | Dagslista i begge flater holdt mot øktfilene på Mac-en samme morgen, tre morgener på rad. | candidate |
| purpose://daglig-omstart-traadtilstand.fortegnelse | Alle tråder er kjent, også de som aldri skrev tilstand | purpose://daglig-omstart-traadtilstand.root | scaffold | digipomps-workbench | Et register over tråder fra kildene (Claude lokalt, Codex-app og -CLI, Codex-automatiseringer, køjobber). En kilde som ikke kan leses (sky, Cowork) står som «ukjent dekning», ikke som null. | Registeret holdt mot `~/.claude/projects` og `~/.codex/sessions` samme minutt: 0 økter med aktivitet siste døgn mangler. | candidate |
| purpose://daglig-omstart-traadtilstand.overlevering-per-traad | Hver tråd har en overlevering en annen modell kan fortsette fra | purpose://daglig-omstart-traadtilstand.root | scaffold | digipomps-workbench | Én versjonert overlevering per tråd og revisjon: identitet, hvorfor (formål, åpne mål), hva som ble avgjort, porter og sperrer, arbeid i gang (repo, gren, SHA, ulagrede endringer, køjobber, prosesser), første trygge handling. «Ukjent» i et felt som kan endre handlingen, blokkerer. | Skjemakontroll av hver overlevering; en overlevering med tomt mål eller uten første handling avvises. | candidate |
| purpose://daglig-omstart-traadtilstand.formaal-og-interesser-foelger-med | Den nye tråden vet hvorfor den finnes | purpose://daglig-omstart-traadtilstand.overlevering-per-traad | scaffold | digipomps-workbench | Hver overlevering har formålsref fra HD-oppgaven eller PDD-en, Kjetils egne ord for oppdraget, og uttrykkelig valgte interesser. Målt 13.12: 1 av 34 strømmer har `purpose://` i formålsfeltet. | Opptelling: andel overleveringer med formålsref som finnes i registeret (Book 23) eller i en PDD. | candidate |
| purpose://daglig-omstart-traadtilstand.skriving-haandheves | Tilstanden blir skrevet uten at Kjetil må be om det | purpose://daglig-omstart-traadtilstand.root | scaffold | digipomps-workbench | En kontroll ved slutten av hvert svar (Claude og Codex) ber tråden skrive når noe er endret, og en lokal utleder uten AI finner trådene som likevel mangler. Minst 9 av 10 aktive tråder har en overlevering som dekker siste relevante hendelse ved døgnskiftet. | Utlederens rapport tre morgener på rad, holdt mot øktfilene. Målt før: 5 av 34 strømmer skrevet siste døgn (13.12 22:55Z). | candidate |
| purpose://daglig-omstart-traadtilstand.kontrollert-overtakelse | En tråd pensjoneres først når etterfølgeren har vist at den kan fortsette | purpose://daglig-omstart-traadtilstand.root | scaffold | digipomps-workbench | En ny tråd med tom historikk og uten samtaleloggen gjengir formål, siste rettelse, hva som blokkerer, første lovlige steg og hva den ikke har lov til. Stemmer det med fasit fra kildene, skifter ansvaret. Ellers beholder den gamle tråden ansvaret og står som «utsatt» med grunn. | To prøvetråder: én med fullstendig overlevering (skal overtas), én med en nyere rettelse enn overleveringen (skal avvises). Fasit bestemt før forsøket. | candidate |
| purpose://daglig-omstart-traadtilstand.en-eier-om-gangen | Gammel og ny tråd arbeider aldri samtidig på samme oppdrag | purpose://daglig-omstart-traadtilstand.kontrollert-overtakelse | scaffold | digipomps-workbench | Etter overtakelse avvises skriving fra den gamle tråden, og automatiseringer som pekte på den, er flyttet eller stanset med kvittering. Et gjentatt startforsøk gir ingen ekstra etterfølger. | Skriveforsøk fra gammel tråd og dobbel startordre i prøven: begge avvist, vist i journalen. | candidate |
| purpose://daglig-omstart-traadtilstand.modellbytte | Overtakelsen virker når modellen byttes | purpose://daglig-omstart-traadtilstand.kontrollert-overtakelse | scaffold | digipomps-workbench | Kjetil velger en annen modell for etterfølgeren. Første skive beviser ett par (lokal Claude Code til Codex med Astra). Hvert nytt par må klare samme kontroll før det tas i bruk. | Kvittering med modell-id før og etter, og etterfølgerens svar mot fasit. | candidate |
| purpose://daglig-omstart-traadtilstand.daglig-omstart | Alle tråder starter på nytt hver dag før Kjetil står opp | purpose://daglig-omstart-traadtilstand.root | scaffold | digipomps-workbench | Til avtalt tid går hver registrert tråd gjennom overtakelsen. Sover Mac-en, står tråden som «utsatt», og det gjøres én innhenting når Mac-en er tilbake. Det som bare Kjetil kan gjøre i en klient, står som én samlet liste til ham. | Journalen for tre døgn: antall registrert, overtatt, utsatt og avsluttet summerer til nevneren hver dag. | candidate |
| purpose://daglig-omstart-traadtilstand.ingenting-slettes | Den gamle tråden og loggen bevares | purpose://daglig-omstart-traadtilstand.daglig-omstart | scaffold | digipomps-workbench | En pensjonert tråd arkiveres med loggen. Den slettes ikke og kan åpnes for gjenoppretting, uten rett til nye handlinger. | Etter prøven: øktfilen finnes og er kopiert til loggarkivet (`HAVEN-Deploy/tools/loggarkiv`). | candidate |
| purpose://daglig-omstart-traadtilstand.journal-en-kilde | Én journal over fønikse­de tråder, som begge flater leser | purpose://daglig-omstart-traadtilstand.root | scaffold | digipomps-workbench | En hendelsesjournal i eierens område i skyscaffold (bak AgentRun) med gammel og ny tråd, modell, formål, tidspunkt, status, grunn og bevisref. Agenten på Mac-en attesterer lokale hendelser og holder en utboks når den er frakoblet. Bare metadata, ingen samtaletekst og ingen navn på personer. | Samme hendelses-id-er og samme revisjon i begge flater etter et brudd og ny tilkobling. | candidate |
| purpose://daglig-omstart-traadtilstand.liste-i-utviklerbenken | Kjetil ser lista over fønikse­de tråder i utviklerarbeidsbenken | purpose://daglig-omstart-traadtilstand.journal-en-kilde | scaffold | digipomps-workbench | I Developer Workbench står hver tråd med gammel og ny tråd, modell, formål, tid og status (overtatt, utsatt med grunn, avsluttet, ukjent dekning). Avsluttede vises grå i sju dager. | Kjetil eller testparet innlogget på staging; skjermbilde side om side med godkjent bilde (G1-GUI). | candidate |
| purpose://daglig-omstart-traadtilstand.liste-i-agentens-adminflate | Kjetil ser samme liste i HAVEN Agent sin adminflate | purpose://daglig-omstart-traadtilstand.journal-en-kilde | scaffold | digipomps-workbench | Adminvinduet i menyappen viser samme liste med samme revisjon som utviklerbenken, og sier «ikke koblet» når journalen ikke kan leses. | Installert menyapp på Kjetils Mac (bygg og commit oppgitt); skjermbilde side om side med godkjent bilde (G1-GUI). | candidate |
| purpose://daglig-omstart-traadtilstand.ta-tilstanden-og-bytt-modell | Kjetil kan ta tilstanden fra en tråd i benken og starte den i en annen modell | purpose://daglig-omstart-traadtilstand.journal-en-kilde | scaffold | digipomps-workbench | Fra en rad i lista åpner Kjetil overleveringen og bestiller en etterfølger i en modell han velger. Bestillingen er en signert, avgrenset handling som agenten på Mac-en kontrollerer og kvitterer. | Kjetil gjør det fra staging for én prøvetråd; kvitteringen står i journalen med modell før og etter. | candidate |
| purpose://daglig-omstart-traadtilstand.ingen-polling | Flatene oppdateres av hendelser, ikke av en løkke | purpose://daglig-omstart-traadtilstand.journal-en-kilde | scaffold | digipomps-workbench | Begge flater abonnerer på Flow og gjør én innhentingslesing ved start og ny tilkobling. Ingen timer leser journalen på nytt. | Kodegjennomgang av diffen (ingen Timer eller sleep), og prøven med brudd uten manuell oppfrisking. | candidate |
| purpose://gui.butler-access-on-every-surface | Butleren kan nås fra begge listene | purpose://daglig-omstart-traadtilstand.journal-en-kilde | scaffold | digipomps-workbench | Én virkende inngang til Butleren per flate; åpning sender ikke innhold og velger ikke modell. | `BUTLER_ACCESS.md` med bevis per flate. | active |

Regler: velg fra Book 23 og pakkene først; nye noder får `purpose://<slug>.<navn>` med status candidate (statusen står i kolonnen, aldri i navnet; Book/haven_purpose_notation_v1.json) og navngis her, aldri av en modell.
Hvert bladformål skal ha en test i §5. Et formål uten observerbart Goal er ikke klart til arbeid.

### 1b. Første skive (forslag)

Det minste Kjetil kan se fra sin vanlige inngang: **to prøvetråder, én overtatt og én utsatt, vist likt i begge flater.**

- Hvem: Kjetil, innlogget som eier på staging, med menyappen på samme Mac. Testparet kan gjøre stagingdelen.
- Start: to ufarlige tråder. Den ene har en fullstendig overlevering. Den andre har fått en rettelse etter at overleveringen ble skrevet.
- Inngang: Developer Workbench og adminvinduet i HAVEN Agent.
- Effekt: begge flater viser «2 registrert, 1 overtatt, 1 utsatt». Den overtatte er startet i en annen modell (Claude Code til Codex med Astra) og har gjengitt oppdraget riktig uten samtaleloggen. Den utsatte viser grunnen «mangler siste endring», og den gamle tråden har fortsatt ansvaret.

Bladformål i skiven: `.fortegnelse`, `.overlevering-per-traad`, `.formaal-og-interesser-foelger-med`, `.kontrollert-overtakelse`, `.en-eier-om-gangen`, `.modellbytte`, `.ingenting-slettes`, `.journal-en-kilde`, de to listene, `.ingen-polling` og Butler-inngangen.

Ikke i første skive (står på «neste»-lista): `.skriving-haandheves` for alle tråder, `.daglig-omstart` til fast tid, `.ta-tilstanden-og-bytt-modell` bestilt fra benken, skyøkter og Cowork, Codex-automatiseringer, andre modellpar.

## 2. Avgrensning og avhengigheter

Hva dette IKKE er:
- Ikke sletting. Ingen tråd, logg eller strøm slettes.
- Ikke omstart av køjobber, bygg eller deploy. En jobb som lever, fortsetter under samme id; bare hvem som følger med, skifter.
- Ikke innføring av kontekstgrafen som felles minne. Grafen kan foreslå kodepekere, og er egen PDD (`PDD_kontekstgraf-kodeagenter_2026-11-18`).
- Ikke vekking etter dvale. Det er `PDD_agent-vekker-traader_2026-12-02` (G2 godkjent 08.12, ikke installert). Denne PDD-en bruker hendelsen derfra når den finnes.
- Ikke en ny liste over agenter ved siden av «Jobber → Agenter». Lista bygger på den koden.
- Ikke samtaletekst eller navn på personer i journalen.
- Ikke prod. Første skive ender på staging og på Kjetils Mac.

Kapabiliteter og avhengigheter oppgaven bygger på:
| Kapabilitet | Kilde (fil) | Avgrensning | Må virke før test? |
|---|---|---|---|
| Tilstandsstrømmer med historikk og indeks | `HAVEN-Deploy/tools/tilstand/tilstand.py` | Én fil per strøm, ikke per tråd. Godtar tomme mål. To skrivere kan overskrive hverandre. Ingen modell, ingen ulagrede endringer | ja |
| Agentregister, generert hver time | `HAVEN-Deploy/tools/tilstand/agenter.py`, `_tilstand/agenter/agenter.json` | Bygger på roller og strømmer, ikke på øktfilene. En tråd som aldri skrev, er ikke med. Timejobben er en løkke | ja, erstattes for nevneren |
| Måling av økter uten AI | `HAVEN-Deploy/tools/traadvakt/traadvakt.py` | Bare lokale Claude-økter med aktivitet siste seks timer. Skriver ingen tilstand | ja |
| Speil fra Mac-en til arbeidsbenken | `HAVEN-Deploy/tools/arbeidsbenk-speil/` | HTTP 400 den 13.12. Sender bare første steg og 400 tegn. En tekstendring uten statusendring går ikke over | ja — må repareres i skiven eller erstattes av journalen |
| Bro mellom agenten og staging | HavenAgentD, strøm `_tilstand/agent-bro.json` | Ikke målt siden 09.12. Lesing feilet da med ownerAuthorityUnavailable | ja — måles før G2 |
| AgentRun-cellen | CellScaffold `Sources/App/Cells/WorkItems/AgentRunCell.swift` | Har kjøring, kilde, status og Flow. Har ikke overtakelse, eierskifte eller avvisning av gammel skriver | ja |
| Jobber → Agenter | CellScaffold-gren `claude/jobbkort-20261202` (0996e83dd) | Ikke på main. Et eldre register som kommer sent, kan erstatte et nyere | ja — må landes eller tas inn |
| Adminvindu i menyappen | HavenAgentD a02b1d8 | Køer virker; WorkItem feilet i kvitteringen 13.12 | ja |
| Ny tråd fra skript | Claude Code CLI; Codex App Server `thread/start` | Lest i leverandørens dokumentasjon 13.–14.12, ikke prøvd her | ja — måles før G2 |
| Kontroll ved svarslutt | Stop-krok i Claude Code og Codex | Claude-kroken finnes for læring. Codex-krok ikke påvist installert. Dekker ikke krasj eller tom kvote | nei (ikke i første skive) |
| Bestilling av en Codex-tur med formål og interesser | HavenAgentD `Sources/HavenAgentRuntime/CodexPromptQueue.swift` (handling `haven.agent.codex.start_prompt`, felt `purpose`, `purposeDescription`, `interests`) | Finnes på agentsiden. Ingen avsender funnet i CellScaffold. Lest av leseagenten, ikke prøvd | nei (ikke i første skive) |
| Signert handling fra sky til Mac | HavenAgentD `RemoteIntentExecutionBridge` | Ingen handling for tråder, ikke påvist i drift | nei (ikke i første skive) |
| Jobb til fast tid | HavenAgentD `ScheduledEventService` | Siste kjøring 10.07 | nei (ikke i første skive) |

Annet arbeid i flyt for de samme produktene (regel C, én skive i flyt per produkt): HD-0663 køkontroll i adminflaten (installert r19 13.12) og jobbkort-grenen i utviklerbenken. Denne skiven starter ikke kode før de er på staging eller stoppet med grunn.

Tolv måter viten kan gå tapt på ved en daglig omstart, med sperren som trengs, står i Astras rapport under «M3». De tre som formålene over er bygget for å stoppe: (1) tråden som aldri skrev, forsvinner fra nevneren; (2) siste avklaring ligger i chatten mens filen ser fersk ut; (3) siste endring ligger ulagret i en arbeidskopi mens ny tråd bare får gren og SHA.

## 3. Forventningskontrakt — «Det du kommer til å se»

| Leveranse | Type | Hvor | Referanse | Godkjent |
|---|---|---|---|---|
| Lista «Føniks» i Developer Workbench med to rader (overtatt, utsatt) | kjørende flate | staging, innlogget som eier | `images/utviklerbenk-fylt-v1.png` (lages til G1-GUI) | ja, 2026-12-14 (v1) |
| Samme liste tom, og med «ukjent dekning» for sky | bilde | `images/` | `images/utviklerbenk-tom-v1.png`, `images/utviklerbenk-ukjent-v1.png` | ja, 2026-12-14 (v1) |
| Samme liste i adminvinduet i HAVEN Agent, også «ikke koblet» | kjørende flate | installert menyapp på Kjetils Mac | `images/admin-fylt-v1.png`, `images/admin-ikke-koblet-v1.png` | ja, 2026-12-14 (v1) |
| Overleveringen for den overtatte tråden, lesbar fra raden | fil vist i flaten | begge flater | skjema i `contract/` (G2) | nei |
| Etterfølgerens svar ved siden av fasit, med modell før og etter | kvittering | i raden, og `ACCEPT.md#overtakelse` | — | nei |
| Den utsatte raden med grunnen «mangler siste endring» | kjørende flate | begge flater | `images/…-fylt-v1.png` | ja, 2026-12-14 (v1) |
| Tallet «før»: tråder siste døgn og hvor mange som har dekkende overlevering | testutdata | `TESTRESULT.md#fortegnelse` | målt 13.12: 15 Claude-økter og 37 Codex-øktfiler endret, 5 av 34 strømmer ferske | nei |

Hvor mange håndgrep for Kjetil i første skive: ett (velge modell for den ene prøvetråden). Å se listene krever ingen handling.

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
- **pkg.std.codex-handoff** — Overlevering til Codex/terminal
    - purpose://handoff.runnable-without-guessing: README.md i _handoff-mappen har rekkefølge, forventet utfall per steg, og alle skript støtter --dry-run/--go.
        - test test.handoff.dry-run [command]: Tørrkjøring gir 0 og lister hva som ville skjedd. → TESTRESULT.md#dry-run
    - artefakt handoff/README.md (port G2): Rekkefølge og kommandoer.

## Lærdommer du må lese før dekomponering
- **lesson.text-ux-is-not-design** (2026-05-06, major): Kjetil forventet en helt annen flate enn den som ble vist; den tekstlige UX-beskrivelsen var godkjent, bildet var det ikke.
    - forebygging: Rendret bilde (Porthole-preview eller mockup) godkjennes før implementering; bildet er akseptansereferanse.
- **lesson.parity-was-correctness-not-decoration** (2026-05-06, major): Parity-audit mellom Porthole og Binding viste at problemet ikke var manglende dekorasjon, men produktkorrekthet (feil oppførsel).
    - forebygging: Akseptanse sammenligner både bilde og oppførsel (knapper trigger keypaths, felt tar input) — begge i ACCEPT.md.
- **lesson.surface-load-alias-miss** (2026-08-24, blocker): Flatelasting tok 46 541 ms (klientens 45 s-timeout) ved bom, 5 000 ms ved treff; målingen 10.08 målte en mislykket lasting.
    - forebygging: Mål lastetid tre ganger og sjekk logg for navnebom før en flate erklæres ferdig; aliaser må løses server-side eller ikke brukes.
- **lesson.bridge-inferred-architecture-from-one-use** (2026-08-09, major): En kodeassistent sluttet fra én observert bruksmåte av bridge til en egenskap ved arkitekturen og konkluderte feil.
    - forebygging: Erklær hver kapabilitet oppgaven bygger på som eget formål med kilde og Avgrensning (pkg.std.cell-combination).
- **lesson.zsh-no-inline-comments** (2026-08-25, minor): Begge kommandolinjene feilet med 'ukjent argument: #' og ingenting kjørte.
    - forebygging: Aldri forklaring på samme linje som en kommando; skript har '"#"*) break ;;' i argumentparseren.
- **lesson.mount-is-not-git** (2026-08-25, major): Hver git-kommando fra device_bash etterlot en index.lock som ikke kunne fjernes og blokkerte Kjetils commits; seks repoer låst 24.08.
    - forebygging: Aldri git mot $HOME/mnt fra device_bash; les .git/refs som filer; all git kjøres av Kjetil eller codex exec.
- **lesson.codex-mcp-60s** (2026-08-18, major): Codex-MCP-kall kuttes etter ~60 s; registerlesning og Swift-bygg sprengte taket.
    - forebygging: Bygg/test/lange jobber går via terminal codex exec eller filbasert overlevering, aldri via Codex-MCP.
- **lesson.unresolvable-condition-is-invisible** (2026-09-05, blocker): Relasjoner-flaten viste tittel og ingen vei inn: ingen filopplasting, ingen knapper. Alle tester gronne.
    - forebygging: SkeletonReachabilityAudit kjores over hver flate; test.skeleton.no-unreachable-elements feiler med elementene som aldri kan sees og handlingene som gaar tapt med dem. Betingelser hoerer hjemme inne i List/Grid/Reference-rader, der radens verdi sendes videre; ellers skal cellen avgjore og innhold bindes.
- **lesson.paste-command-instead-of-queue** (2026-09-07, major): Kjetil fikk et innlimingsskript for å starte Codex; flagget --full-auto finnes ikke på `codex exec`, og kjøringen feilet ved første linje.
    - forebygging: Før enhver Codex-kjøring fra Cowork: `ls HAVEN/_losen-queue/inbox running; tail logs/runner.log`, legg jobben som <id>.job + <id>.prompt.md. Aldri gi Kjetil kommandoer å lime inn. Gyldige `codex exec`-flagg: --sandbox, --skip-git-repo-check, -C.
- **lesson.codex-sandbox-cannot-reach-docker** (2026-09-07, major): S10 (docker compose build/up) endte i `permission denied … docker.sock` i Codex-sandkassen; deploy-slicen ble blocked.
    - forebygging: Deploy-/image-steg planlegges aldri som Codex-slice; de registreres som HAVEN-Deploy-post med eier Kjetil (eller en dispatcher-adapter med eksplisitt docker-rettighet når arbeidskø-PDD-en er levert). Se HD-0012.
- **lesson.scaffold-without-porthole-host-has-no-preview** (2026-09-07, minor): G1-GUI måtte bruke mockups rendret fra skeleton-JSON; ekte Porthole-preview var umulig.
    - forebygging: For scaffolds uten Porthole-vert: (1) images/README.md må si eksplisitt at bildene er mockups og hva skeleton ikke kan rendre, (2) paritet (test.gui.parity) planlegges som egen slice med kjørende scaffold + Binding/Porthole via bridge, ikke som del av implementeringsjobben.
- **lesson.codex-workspace-write-cannot-build-cellscaffold** (2026-09-09, major): WP0-baselinen i køen ble blocked: `sandbox-exec: sandbox_apply: Operation not permitted`. Testkommandoen brukte 1 604 sekunder uten at én eneste test startet.
    - forebygging: Lange bygg og testkjøringer legges ikke som `workspace-write`-køjobb. De kjøres som detached skript startet via Codex med `danger-full-access` og python Popen(start_new_session=True), med logg i en montert mappe som Cowork kan polle — samme mønster som produserte den notariserte HavenAgentD-pakken 2026-09-08. Køjobber brukes til analyse, kontrakter, dokumentasjon og korte kommandoer.
- **lesson.worktree-created-from-vm-has-unusable-gitdir** (2026-09-09, major): WP1 ble blocked etter ett minutt: `fatal: not a git repository: /sessions/<sesjon>/mnt/CellScaffold/.git/worktrees/_wt-sad-20260909`, exit 128. Branch og HEAD kunne ikke bekreftes.
    - forebygging: Opprett worktrees fra macOS (Codex), ikke fra VM-en. Er det allerede gjort fra VM-en: skriv om begge pekerfilene til macOS-stien og verifiser `branch --show-current` + `rev-parse HEAD` **fra macOS** før noen jobb legges i køen. En jobb skal aldri være første stedet en sti blir prøvd.
- **lesson.syntax-check-reported-as-delivered** (2026-09-09, major): WP1 ble rapportert som «kode og 7 tester levert, syntakssjekken bestod». Et faktisk bygg ga 50 kompileringsfeil, og testene feilet 4 av 7 da de først kunne kjøre.
    - forebygging: En implementeringsslice er ikke levert før et detached bygg med `danger-full-access` er kjørt mot arbeidstreet og både bygg og de nye testene er grønne. Legg byggejobben klar FØR slicen kjøres, og skriv i prompten at slicen skal rapportere «skrevet, ikke verifisert» — ikke «levert».
- **lesson.stop-rule-too-wide-stops-the-job** (2026-09-09, minor): En commit-jobb til Codex stoppet før første `git add` fordi stoppregelen sa «finner du `.git/index.lock` eller annen låsefil: stopp». Et rekursivt søk fant 25 filer som heter `locked` under andre arbeidstrær — normale `git worktree lock`-markører som ikke blokkerer noe. Jobben gjorde ingenting, og hele runden gikk tapt.
    - forebygging: Skriv stoppregler som navn og sti, ikke som kategori: «stopp hvis `index.lock`, `HEAD.lock` eller `*.lock` finnes under `<denne stien>`». Navngi eksplisitt det som ser ut som en treffer men ikke er det, og si at det skal ignoreres. Legg alltid til «stopp hvis kommandoen faktisk avvises med denne feilen» — en filsøk-treffliste er ikke et bevis på blokkering. Samme gjelder alle vide vendinger i en prompt: «eller lignende», «eller annet», «eventuelle andre».
- **lesson.pkill-pattern-killed-the-queue-job** (2026-09-10, major): En commit-jobb i Losen-køen døde med EXIT=143 tolv sekunder etter start. Ingen feilmelding, ingen commit. Årsaken var min egen opprydding i et annet skript: `pkill -f "<appnavn>"`.
    - forebygging: Bruk aldri `pkill -f <mønster>` på en maskin der andre prosesser kan ha teksten i argv. Stopp en prosess ved PID du selv startet, eller ved `pgrep -x <prosessnavn>` kombinert med en sjekk av `ps -o comm=` mot den nøyaktige kjørbare stien. Dette gjelder særlig når en jobbkø kjører prompter som argument: alt du skriver i en prompt står på en kommandolinje et sted.
- **lesson.queue-job-file-before-prompt** (2026-09-10, minor): Køjobben `formaalskomposisjon-fullfor-commit-20260910-1020` ble avvist med «mangler promptfil» 13 sekunder etter at `.job` ble skrevet; promptfilen kom to sekunder etter avvisningen og ligger foreldreløs i `_losen-queue/inbox/`, der runneren aldri ser den igjen.
    - forebygging: Skriv `<id>.prompt.md` først og `<id>.job` sist, helst som `mv` fra en tmp-fil i samme mappe — `.job` er registreringssignalet, slik `job.json` er det i HavenAgentD::Docs/AgentJobs.md. Kan bli derivedTest: runneren eller `hd validate` rapporterer enhver `inbox/*.prompt.md` uten tilhørende `.job`, eldre enn to minutter, som foreldreløs.
- **lesson.a-conditional-artifact-must-still-cost-something** (2026-09-18, minor): purpose_dev.py validate ble rød på PDD_entitetsdata-egen-kontroll fordi artefaktet 'skeleton/' manglet, selv om G1-GUI var godkjent på bilder Kjetil faktisk hadde sett. Pakken beskrev artefaktet som påkrevd «når Porthole-preview er brukt»; validatoren krevde det alltid.
    - forebygging: Et betinget krav oppfylles av et *annet krav*, aldri av et fravær. Feltet 'satisfiedByDeclaration' peker på en fil og en overskrift og krever minst ett punkt under den: enten viser du skjelett-JSON-en bildet er rendret fra, eller du skriver ned hva skjelettet ikke kan rendre. Begge tvinger frem spørsmålet «kan flaten dette?». Feilmeldingen navngir begge veier ut. Sjekket begge veier: rød uten erklæring, grønn med.
- **lesson.readonly-git-is-not-all-git** (2026-09-24, minor): Et `git status` fra device_bash i CellProtocolDocuments etterlot .git/index.lock (0 byte) som ikke kunne fjernes fra VM-en, selv om git show/grep/log/rev-parse i samme økt ikke gjorde det.
    - forebygging: Fra device_bash bare objektlesende git mot en revisjon (git show/grep/log/cat-file <rev>); aldri status, diff mot arbeidstreet, add eller commit. Finnes en lås likevel: flytt den til _to_delete/ (mv virker, rm gjør ikke).
- **lesson.report-the-commit-you-pushed-not-the-one-you-planned** (2026-09-24, minor): TESTRESULT og PLAN sa «commit ebb0b7f». Branchen sto på e66b7f1 — commit.sh hadde laget en ny hash — og var ikke pushet. Push-skriptets EXPECT måtte rettes før det kunne kjøre.
    - forebygging: Etter hver commit/push: les `git rev-parse --short HEAD` og `git ls-remote --heads origin <branch>` og lim inn utdataene i STATUS/TESTRESULT. Sjekk også for remote-tracking ref før du sier «pushet» (lesson.branch-is-empty-after-eight-work-packages, samme familie).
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
- **lesson.green-gate-must-read-the-last-summary-line** (2026-09-26, major): runde2.sh committet og pushet 399f6d2 med 4 røde tester. Porten grep'et «Executed … with 0 failures» i hele loggen og traff en grønn suites linje lenger opp; siste linje sa «1262 tests, with 2 tests skipped and 8 failures».
    - forebygging: En grønn-port leser bare den siste «Executed»-linjen (tail -1) og krever « 0 failures (0 unexpected)». Sammenligningen gjøres uten pipe (POSIX case), fordi `echo | grep -q` under pipefail kan gi rødt på grønt (SIGPIPE). Porten skriver ut nøyaktig hva den sammenlignet.
- **lesson.placeholder-example-leaks-into-judgement** (2026-09-28, minor): I «Dommerbenken — chat» v2 var plassholderen i fritekstfeltet «f.eks. «status på prosjektet»». Kjetil skrev nøyaktig «status på prosjektet» som sin egen tolkning i to av tretti saker («hvor står vi nå på prosjektet», «hva står igjen»). Eksempelet var hentet fra meningen til en sak i settet.
    - forebygging: Eksempler, plassholdere og hjelpetekst i en dommerflate skal hentes fra et domene som ikke finnes i settet, og testes: ingen sak i settet skal ha gold hvis tittel eller alias overlapper eksempelteksten. Rapporter saker der dommerens fritekst er lik eksempelet som svakere.
- **lesson.remembered-install-state-is-not-measured** (2026-10-02, minor): En plan sa at agenten på Macen var bygget fra en bestemt gren, og bygde grenvalg og et åpent spørsmål til eieren på det. Agenten var installert på nytt fra `main` av en annen tråd seks dager tidligere.
    - forebygging: Hva som er installert, måles før en plan bygger på det: dato og navn på binærene og sikkerhetskopiene i `bin/`, `launchctl print`, og om commiten er på `origin/main`. Test: påstandstabellen merker installasjonstilstand som hentet med måletidspunkt, aldri som husket.
- **lesson.stand-in-shared-the-callers-assumption** (2026-10-05, major): Første tørrkjøring på Macen stoppet fordi korrespondanseklienten svarte «No enrolled correspondence profile exists», mens 42 tester og 126 selvkontroller var grønne i skyen.
    - forebygging: Før kode skrives mot et eksternt program, måles kontrakten der programmet kjører: argumentene, avslutningskodene og den ordrette teksten når det nekter. Stedfortrederen i testene skal nekte på samme måte. Test: én test kjører stedfortrederen med inndataene det ekte programmet nektet, og krever samme kode og tekst; og når det gamle kallet settes tilbake i en kopi, blir testene røde.
- **lesson.the-scripts-own-python-was-newer-in-the-tests-than-on-the-mac** (2026-10-06, minor): Testene av bytteskriptet kjørte skriptets egne Python-blokker med 3.11, mens Macen har 3.9.6, som avviser datoformer 3.11 tar.
    - forebygging: Testene bytter stien til tolken, i kopien av skriptet de kjører, til utgaven målmaskinen har, og én test krever at ingen annen tolk står igjen i kopien. Datoer tolkes uten funksjoner som oppfører seg ulikt mellom utgavene.
- **lesson.approved-image-had-no-way-to-be-photographed-on-the-live-page** (2026-10-06, minor): Telefonbildet som ble godkjent ved G1-GUI, kunne ikke få et skjermbilde fra nett ved siden av seg ved G3: nettleserverktøyet holder vinduet på 1280 punkter, og siden nekter å bli vist i en ramme.
    - forebygging: Ved G1-GUI står det for hvert bilde hvordan motstykket på nett skal tas ved G3, og veien er prøvd én gang mot siden slik den står. Kan et bilde ikke tas, sies det ved G1-GUI. Test: hvert godkjent bilde har en navngitt opptaksvei som har gitt en fil.
- **lesson.render-candidate-skeleton-with-the-web-renderer-before-g1-gui** (2026-10-02, major): G1-GUI-bilder har vært mockups (butler-PDD-en) eller krevd en kjørende CellScaffold med Porthole-preview. Begge gir enten feil piksler eller en byggerunde før Kjetil får se noe.
    - forebygging: For en ny flate: eksporter de to filene fra CellScaffold origin/main (md5 i images/README.md), rendre kandidat-skjelett-JSON med eksempeldata i Playwright/Chromium (images/render.js i PDD_lister), lagre bildene som G1-GUI-referanse og mål oppførsel (onAction-payloads) i samme kjøring. Etter implementering: en test som krever at Swift-fabrikken gir kanonisk byte-lik JSON som fixturen bildet ble rendret fra, og en ny render fra cellens ekte state med pikseldiff mot referansen. PDD_lister: 0 piksler avvik på tre flater.
- **lesson.textfield-cannot-carry-instance-identity-in-a-mount** (2026-10-08, major): Inne i en ComponentSurface-montering kan Button si hvilken liste den gjelder (payload fra raden), men TextField sender bare en string til en fast targetKeypath — «Legg til …» i montering nr. 2 ville havnet i aktiv liste.
    - forebygging: Kjetil valgte A (2026-10-08): SkeletonComponentActionContext (struct + @TaskLocal) i CellBase; cellen leser mount.instanceID; CellScaffold bytter ScaffoldKit-typen til en typealias i integrasjonspakken. Regel for nye komponenter: alt som skal vite instansen går via Button-payload eller monteringskonteksten — aldri via aktiv-tilstand i cellen. Test: ListsCellTests.testMountedComponentContextTargetsTheMountedListNotTheActiveOne.
- **lesson.capability-based-layout-variant-replaces-client-checks** (2026-10-08, minor): Flytting av punkter trengte piler i appen og dra-og-slipp på web, uten to skjeletter eller klientnavn.
    - forebygging: layoutVariants: [{requiresCapability: [drag], hidden: true}] på pilene: web erklærer drag (porthole-webo.js), Binding erklærer pointer/hover/keyboard eller touch (PortholeView.swift) — pilene forsvinner av seg selv den dagen appen får drag-adapteren. Test: layoutVariant(in:) med begge kapabilitetssett (ListsConfigurationTests) + web-harness variants (render-report-wp5.json).
- **lesson.gui-image-number-from-another-source** (2026-11-17, minor): G1-GUI-bildet for dekningsvisningen sa «21 elementer»; den bygde flaten sa 19. Oppdaget i ACCEPT (parity), ikke før.
    - forebygging: Hvert tall i et G1-GUI-bilde regnes av samme kode og samme data som flaten kommer til å bruke, eller merkes som plassholder i §3 med kilden oppgitt. Sammenlign tallene i bildet mot datakilden før bildet sendes til godkjenning.
- **lesson.placeholder-text-in-approved-image** (2026-11-17, minor): Dialogen i det godkjente bildet viste rapportnavnet «coverage/spillverksted-2026-11-09.json»; den bygde flaten viser kjørerens ekte reportRef «playwright/purpose-driver». Avviket måtte godkjennes i ettertid.
    - forebygging: Ingen oppdiktede strenger i et G1-GUI-bilde: bruk den verdien kjøreren faktisk skriver, eller sett «eksempel» synlig i bildet og list strengen i §3 som noe som vil endre seg.

## Book 23-noder som kan være forelder/gjenbruk (leksikalsk forslag, verifiser)
- purpose://benk.agent-job.purpose [candidate] — Hver agentjobb sier hvilket formål den tjener
- purpose://benk.agent-runs.mirror [candidate] — Eieren ser hvilke agenter som jobber, for hvilket formål
- purpose://benk.owner-inbox [candidate] — Eieren ser og avgjør alt som venter på ham fra ett sted
- purpose://benk.reach-owner [candidate] — Agenten når eieren og får svar
- purpose://benk.skills.select-by-purpose [candidate] — Agenten finner riktig skill fra formålet
- purpose://benk.workbench-assistant [candidate] — Arbeidsbenk-assistenten (felles for alle benker)
- purpose://benk.workbench.delegated-access [candidate] — Eieren deler benken med navngitte personer, tidsbegrenset
- purpose://benk.workbench.developer [candidate] — Utvikleren fortsetter eget og delt arbeid fra ett sted
- purpose://benk.workbench.helper [candidate] — Hjelperen foreslår endringer i benken, eieren bestemmer
- purpose://benk.workbench.owner-setup [candidate] — En ny eier får sin egen arbeidsbenk
- purpose://contact.communication.agent-mailbox [candidate] — Agenten leser og kvitterer post på eierens vegne
- purpose://contact.communication.read-write-from-admin [candidate] — Lese og skrive med agentene fra adminflaten
- purpose://contact.introduction.correspondence-invite [candidate] — Invitere en motpart til en kryptert relasjon
- purpose://copilot.local-agent-action [candidate] — La en agent på min maskin gjøre noe etter at jeg har godkjent det
- purpose://digital-work.coordinate.agent-reply-pickup [candidate] — Eieren ser hvilke agentsamtaler som venter på svar
- purpose://game-workshop.documentation.dedicated-area [candidate] — Eget område for arbeidsbenk-assistenten
- purpose://game-workshop.documentation.skills [candidate] — Skills for å bygge og bruke arbeidsbenker
- purpose://gui.quality.functional-accessible [active] — Functional accessible GUI
- purpose://self-determination.data.verifiability.agent-enrollment [candidate] — Agentens identitet er stabil og kan bevises
- purpose://self-determination.data.verifiability.signed-statement [candidate] — Sende et signert utsagn en mottaker kan verifisere
- purpose://skeleton.owner-entity-access [draft] — Owner entity access affordance
- purpose://test.acceptance.skeleton-purpose-coverage [candidate] — Hvert klikkbart element tjener flatens formål
- purpose://validation.cross-runtime-parity [candidate] — Protokollen virker likt i flere språk
- purpose://workbench-assistant [retired] — Arbeidsbenk-assistenten (mønster)
- purpose://workbench-assistant.reusable-profile [candidate] — Andre arbeidsbenker kan ta det i bruk med en profil
- purpose://workbench-assistant.root [retired] — Arbeidsbenk-assistenten (mønster for alle arbeidsbenker)
- purpose://workbench-assistant.select-tools-by-purpose [candidate] — Velger verktøy og GUI-elementer ut fra formål

## 5. Avledede tester (samlet)

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.fortegnelse | purpose://daglig-omstart-traadtilstand.fortegnelse | [measurement] Kjør registeret og tell øktfiler med aktivitet siste døgn samme minutt. | TESTRESULT.md#fortegnelse | ikke kjørt |
| test.overlevering.skjema | purpose://daglig-omstart-traadtilstand.overlevering-per-traad | [command] Skjemakontroll mot positive og negative eksempler (tomt mål, manglende første handling, «ukjent» i sperrefelt). | TESTRESULT.md#skjema | ikke kjørt |
| test.formaalsref | purpose://daglig-omstart-traadtilstand.formaal-og-interesser-foelger-med | [measurement] Andel overleveringer med formålsref som slår opp i registeret. | TESTRESULT.md#formaalsref | ikke kjørt |
| test.haandheving | purpose://daglig-omstart-traadtilstand.skriving-haandheves | [measurement] Utlederens rapport tre morgener: andel aktive tråder med dekkende overlevering. | TESTRESULT.md#haandheving | ikke kjørt |
| test.overtakelse.positiv-og-negativ | purpose://daglig-omstart-traadtilstand.kontrollert-overtakelse | [inspection] To prøvetråder, fasit skrevet før forsøket; én overtas, én avvises med grunn. | ACCEPT.md#overtakelse | ikke kjørt |
| test.en-eier | purpose://daglig-omstart-traadtilstand.en-eier-om-gangen | [command] Skriveforsøk fra gammel tråd og dobbel startordre; begge avvist. | TESTRESULT.md#en-eier | ikke kjørt |
| test.modellbytte | purpose://daglig-omstart-traadtilstand.modellbytte | [inspection] Kvittering med modell-id før og etter og svaret mot fasit. | ACCEPT.md#modellbytte | ikke kjørt |
| test.daglig.regnskap | purpose://daglig-omstart-traadtilstand.daglig-omstart | [measurement] Journalen tre døgn: registrert = overtatt + utsatt + avsluttet. | TESTRESULT.md#regnskap | ikke kjørt |
| test.bevart | purpose://daglig-omstart-traadtilstand.ingenting-slettes | [artifact] Øktfil og arkivkopi finnes etter pensjonering. | TESTRESULT.md#bevart | ikke kjørt |
| test.journal.samme-i-begge | purpose://daglig-omstart-traadtilstand.journal-en-kilde | [inspection] Hendelses-id-er og revisjon i begge flater etter brudd og ny tilkobling. | ACCEPT.md#journal | ikke kjørt |
| test.gui.utviklerbenken | purpose://daglig-omstart-traadtilstand.liste-i-utviklerbenken | [inspection] Innlogget på staging, side om side med godkjent bilde; flatekvittering. | ACCEPT.md#parity | ikke kjørt |
| test.gui.adminflaten | purpose://daglig-omstart-traadtilstand.liste-i-agentens-adminflate | [inspection] Installert menyapp, side om side med godkjent bilde; bygg og commit oppgitt. | ACCEPT.md#parity | ikke kjørt |
| test.bytt-modell-fra-benken | purpose://daglig-omstart-traadtilstand.ta-tilstanden-og-bytt-modell | [inspection] Kjetil bestiller etterfølger i valgt modell fra staging; kvittering i journalen. | ACCEPT.md#bytt-modell | ikke kjørt |
| test.ingen-polling | purpose://daglig-omstart-traadtilstand.ingen-polling | [inspection] grep etter Timer og sleep i diffen; prøven med brudd. | TESTRESULT.md#ingen-polling | ikke kjørt |
| test.gui.butler-access | purpose://gui.butler-access-on-every-surface | [inspection] Åpne Butleren fra hver flate og kom tilbake med innholdet intakt. | BUTLER_ACCESS.md | ikke kjørt |

Standardpakkene i §4 gjelder i tillegg (bygg, regresjon, dokumentasjon, bilde før kode, kontrakt, dataflyt, overlevering).

## 6. Åpne spørsmål (endrer treet)

1. **Ubetinget stopp, eller stopp etter kontroll?** Du skrev «pensjonere alle tråder» og «være sikre på at nok kontekst blir lagret». Treet over velger: en tråd pensjoneres først når etterfølgeren har vist at den kan fortsette; ellers står den som «utsatt» med grunn, og du ser den. Astra anbefaler det samme. Alternativet er at alle stoppes til fast tid uansett, og at manglende tilstand er trådens tap.
2. **Klokkeslett.** «Før jeg står opp» er ikke et tidspunkt. Forslag: 05:00 Oslo, før fangstsveipen 05:30.
3. **Skyøkter og Cowork.** Et skript på Mac-en når dem ikke. Forslag: de står som «ukjent dekning» i lista til en vei er målt, og du starter dem på nytt selv fra overleveringen.
4. **Rekkefølge.** Skiven berører utviklerbenken og adminflaten, der HD-0663 og jobbkort-grenen er i flyt. Forslag: bilder (G1-GUI) og plan (G2) lages nå; kode venter til de to er på staging.

**Kjetils svar 14.12.2026 (beslutningskort):** 1. «Etter kontroll». 2. «05:00 Oslo». 3. «Ukjent dekning». Spørsmål 4 ble ikke stilt på kortet.

**Kjetils svar 14.12.2026 ca. 13:05Z (beslutningskort ved G1-GUI):** 4. «Vent på begge»: plan (G2) lages nå, kode starter først når HD-0663 og jobbkort-grenen er på staging eller stoppet med grunn. Plassering av lista i Developer Workbench: «Under Jobber» (tredje visning under «Vis», ved siden av Agenter).

## 7. Iterasjoner

| Nr | Dato | Hva endret seg |
|---|---|---|
| 1 | 2026-12-14 | Første utgave. Bygger på Kjetils ord 12.12 og 13.12, vedtaket 30.11 og Astras motlesning. Astras tre hovedfunn er tatt inn: fortegnelse før skriving (`.fortegnelse`), «fønikset» krever ny tråd, tom historikk, bekreftet forståelse og eierskifte (`.kontrollert-overtakelse`, `.en-eier-om-gangen`), og journalen i skyscaffold med to lesere (`.journal-en-kilde`). Ikke tatt inn som eget formål: betinget skriving mot forrige revisjon av en strøm (går til plan som del av `.overlevering-per-traad`). |
| — | 2026-12-14 | G1 godkjent av Kjetil. Treet er uendret. Svarene på spørsmål 1–3 er ført i §6. |
| — | 2026-12-14 | G1-GUI godkjent av Kjetil for de fem bildene i `images/` (v1). Treet er uendret. Svar på spørsmål 4 og plassering ført i §6. |
