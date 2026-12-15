# PLAN — daglig omstart av tråder med bevart tilstand

Versjon 1 · 2026-12-15 · HD-0677 (helheten, Claude) og HD-0698 (Codex-delen, Codex) · Port: **G2 til beslutning, ikke godkjent**

Felles plan. Codex-delen er tatt inn fra `HAVEN-Deploy/_handoff/HD-0698/CODEX-DEL.md`. Denne planen omfatter ingen produktendring før vilkårene er møtt. Codex har bearbeidet utkastet fra Claude og kontrollert avhengighetene 15.12.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå | Ta stilling til første skive og J1–J6 nedenfor | Du kan avgrense svaret. Bare uttrykkelig godkjente deler kan utføres |
| Når HD-0520 spør | Svar på G1 for `PDD_bro-trafikken-kommer-fram_2026-12-15`, hvis du ikke har gjort det | Broen til staging er nede. Uten den kan ikke listene vise noe fra Mac-en |
| I prøven | Velg modellen som skal overta prøvetråden. Forslag: Codex med Astra | Det ene håndgrepet i skiven |
| Til slutt | Se på de to listene og avgjør G3 | Bare du avgjør om formålet er oppnådd |

## Hva du får i første skive

To prøvetråder, vist likt i Developer Workbench på staging (under Jobber) og i adminvinduet i HAVEN Agent: **«2 registrert, 1 overtatt, 1 utsatt»**.
Den ene går fra lokal Claude Code til en ny Codex-tråd med Astra. Den andre avvises med grunnen «mangler siste endring», og den gamle tråden beholder ansvaret.

**Skiven omstarter ingen av dine ekte tråder.** Omstart kl. 05:00 er neste skive, se «Veien til kl. 05:00».

## Førmålinger 15.12

| Måling | Resultat | Hva det ikke viser |
|---|---|---|
| Ny Claude-tråd fra skript | **Grønn.** Ny id, 5 av 5 svar mot fasit skrevet på forhånd, 8 sekunder. Kvitteringen oppgir `claude-sonnet-5-5` | Ingen overtakelse av et oppdrag |
| Ny Codex-tråd fra skript (`codex exec`) | **Delvis.** Ny id, 5 av 5 svar mot fasit | Faktisk svarmodell sto ikke i kvitteringen |
| Codex App Server, `thread/start` | **Delvis.** Ny tråd med null turer, `gpt-6.3-astra` valgt | Ingen tur ble kjørt i den tråden |
| Fortegnelse over Codex-tråder | **Grønn.** 57 av 57 øktfiler siste døgn funnet. 13 av 16 hovedtråder mangler kobling til en tilstandsstrøm | Eldre åpne oppdrag, sky og andre maskiner |
| Lesing fra staging gjennom agenten | **Rød.** Begge mål svarte «Transport failure» ca. 13:00Z | Årsaken ble ikke målt i kallet, se delmål R1 |

Bevis: `evidence/forhaandsmaaling-2026-12-15.md` og `HAVEN-Deploy/_handoff/HD-0698/`.

## Røde og delvise målinger som delmål

| Delmål | Eier | Ferdig når | Stoppvilkår |
|---|---|---|---|
| R1. Broen fra agenten til staging virker. Strømmen `agent-bro` (15.12 10:19Z) sier at tillitsroten på Mac-en utløp 07.09, og at staging i tillegg svarer `ownerAuthorityUnavailable` | HD-0520. HD-0677 følger med | `state` gjennom installert agent svarer 3 av 3 ganger, også etter omstart av agenten | Etter at alle vilkår før kode er møtt, kan AP8 prøves lokalt. Ingenting meldes som vist på staging før R1 er grønn. Listene viser «ikke koblet» imens |
| R2. Én og samme Codex-tråd viser ny id, tom historikk, faktisk modell og riktig svar | HD-0698 | Alle fire står i én kvittering | Uten det kan ikke AP6 meldes grønn, og tråden blir «utsatt» |
| R3. Gammel eier avvises etter eierskiftet | HD-0677 og HD-0698 | Skriveforsøk fra gammel tråd og dobbel startordre avvises begge | Prøv i isolert test først. Uten dette pensjoneres ingen tråd |

## Vilkår før kode

Alle tre må holde. Codex kontrollerer nummer 2 og 3 uavhengig og fører bevis i `STATUS.md`. Begge er fortsatt åpne. Kontroller på nytt før oppstart.

1. Bestiller har godkjent G2.
2. HD-0663 er på staging eller stoppet med grunn. Ikke bekreftet 15.12. Lokal installasjon 13.12 og tidsavbrudd i r21 beviser ikke at hele oppgaven er stanset.
3. Jobbkort-grenen `claude/jobbkort-20261202` er på staging eller stoppet med grunn. Kontroll 15.12 kl. 14.54 Oslo viste at 0996e83dd ikke er forfar til staging ee40a2ca eller main d18fe271. Dokumentert stopp mangler.

## Arbeidspakker, første skive

Én pakke per bladformål. Filvalgene er forslag og kontrolleres mot gjeldende main før første endring.

- D = `HAVEN-Deploy/tools/daglig-omstart/` (ny)
- C = `CellScaffold/Sources/App/Cells/WorkItems/`
- R = `HavenAgentD/Sources/HavenAgentRuntime/`
- M = `HavenAgentD/Sources/HavenAgentMenu/`

| Nr | purposeRef | Hva som lages | Test (§5) | Utfører | Etter | Ja |
|---|---|---|---|---|---|---|
| AP1 | purpose://daglig-omstart-traadtilstand.fortegnelse | `D/register.py`: alle lokale Claude- og Codex-tråder, og åpne tråder fra forrige register. Sky og Cowork står som «ukjent dekning» | test.fortegnelse | Codex, med Claude-kilden fra Claude | — | J2 |
| AP2 | purpose://daglig-omstart-traadtilstand.overlevering-per-traad | `D/pakke.py` etter `contract/overlevering.v1.schema.json`. Avviser tomt mål, manglende første steg og «ukjent» i et felt som kan endre handlingen | test.overlevering.skjema, test.cell.contract-fixtures | Codex | AP1 | J2 |
| AP3 | purpose://daglig-omstart-traadtilstand.formaal-og-interesser-foelger-med | `D/formaal.py`: formålsref fra hd eller PDD, dine ord for oppdraget og uttrykkelig valgte interesser | test.formaalsref | Codex | AP2 | J2 |
| AP4 | purpose://daglig-omstart-traadtilstand.kontrollert-overtakelse | `D/kontroll.py`: holder etterfølgerens fem svar mot fasit, og siste revisjon mot kilden rett før byttet | test.overtakelse.positiv-og-negativ | Codex, Claude leser fasit uavhengig | AP2, AP3, AP5, AP6, AP7, AP8 | J2, J3 |
| AP5 | purpose://daglig-omstart-traadtilstand.en-eier-om-gangen | `C/AgentRunCell.swift` og `D/eier.py`: hvert eierskifte får et nytt generasjonsnummer, og skriving med gammelt nummer avvises. Én startnøkkel per bytte | test.en-eier, test.cell.auth-negative | Claude (celle), Codex (lokalt) | AP1, AP8 | J2, J5 |
| AP6 | purpose://daglig-omstart-traadtilstand.modellbytte | `R/CodexEtterfolger.swift`: starter en ny Codex-tråd i egen instans og kvitterer id, historikk og faktisk modell | test.modellbytte | Codex | AP2, AP3 | J2, J4 |
| AP7 | purpose://daglig-omstart-traadtilstand.ingenting-slettes | `D/bevaring.py`: kopierer loggen til arkivet og sammenligner hash før pensjonering | test.bevart | Codex | AP1 | J3 |
| AP8 | purpose://daglig-omstart-traadtilstand.journal-en-kilde | `C/AgentRunCell.swift` og `R/TraadUtpost.swift`: hendelser etter `contract/hendelse.v1.schema.json`, med utboks på Mac-en når broen er nede | test.journal.samme-i-begge, test.cells.dataflow-matches-contracts | Claude | AP1. R1 for staging | J4, J5 |
| AP9 | purpose://daglig-omstart-traadtilstand.liste-i-utviklerbenken | `C/AgentRunWorkbenchConfiguration.swift`: visningen Føniks under Jobber, lik `images/utviklerbenk-*-v1.png` | test.gui.utviklerbenken, test.gui.load-time, test.skeleton.no-unreachable-elements | Claude | AP8, jobbkort | J5 |
| AP10 | purpose://daglig-omstart-traadtilstand.liste-i-agentens-adminflate | `M/AdminWindow.swift`: samme liste og revisjon, «ikke koblet» når journalen ikke kan leses. Lik `images/admin-*-v1.png` | test.gui.adminflaten | Claude | AP8, HD-0663 | J4 |
| AP11 | purpose://daglig-omstart-traadtilstand.ingen-polling | Begge lister abonnerer på Flow, med én innhenting ved start og ny tilkobling | test.ingen-polling | Claude | AP8, sammen med AP9 og AP10 | J4, J5 |
| AP12 | purpose://gui.butler-access-on-every-surface | Én Butler-inngang per flate. Finnes den i verten, brukes den. Føres i `BUTLER_ACCESS.md` | test.gui.butler-access | Claude | Sammen med AP9 og AP10 | J4, J5 |

I tillegg gjelder standardpakkene i §4: `test.build`, `test.regression`, `test.docs-updated` og `test.handoff.dry-run`.

### Rekkefølge

| Utfører | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| bestiller | G2 | — | Velger modell | G3 |
| Codex | AP1, AP2, AP3 | AP6, AP7, lokal del av AP5 | AP4: to prøvetråder | Bevis i `TESTRESULT.md` |
| Claude | AP8, celledelen av AP5 | AP9–AP12 | Uavhengig fasit, staging | `ACCEPT.md` |
| HD-0520 | R1: broen | Må være grønn før staging | — | — |

Ved feil under installasjon på Mac-en gjenopprettes forrige signerte versjon. Ved feil på staging stanser Deploy videre utrulling og bruker sist verifiserte versjon etter gjeldende fullmakt. Det finnes ingen prod-tillatelse i denne planen.

Claude skriver i CellScaffold. I HavenAgentD eier Codex `CodexEtterfolger.swift`, og Claude resten. To tråder skriver aldri i samme fil.

## Samlet ja-liste for første skive

| Ja | Hva du sier ja til | Grense |
|---|---|---|
| J1 | Planen, og at koden starter når vilkårene over er oppfylt | Gjelder AP1–AP12 |
| J2 | Lokale prøver på Mac-en med to oppdiktede tråder, også korte turer i Claude og Codex | Høyst 12 korte modellturer totalt i prøven. Kun syntetisk innhold. Registerkontroll leser lokal metadata uten å sende den til modellen |
| J3 | Arkivkopi av de to prøveloggene til `/Volumes/Backup/haven-loggarkiv`, og pensjonering av den ene prøvetråden etter kontroll | Ingen ekte tråd. Ingenting slettes |
| J4 | Installere agent og menyapp på Mac-en når testene er grønne | Forrige versjon tas vare på. Bygg går gjennom Deploy-køen |
| J5 | Push, PR og merge til main når gaten er grønn, og deretter image og staging. Testparet kan kjøre den innloggede prøven | Gaten går på byggeserveren. Image bygges på GitHub innenfor rammen på 1800 minutter. Ingen økning av budsjettet. Sjekk gjenstående ramme og avbryt ved overskridelse |
| J6 | At prøven først regnes som vist når R1–R3 er grønne | Svikter én, får du beskjed med grunn |

**Ikke med:** prod, omstart av ekte tråder, fast jobb kl. 05:00, kroker i `~/.codex` eller `~/.claude`, flytting av automatiseringer, sky og Cowork.

## Veien til kl. 05:00: neste skive

Starter når første skive er på staging, og får sin egen G2.

| Nr | purposeRef | Hva som lages | Test (§5) | Nye ja |
|---|---|---|---|---|
| AP13 | purpose://daglig-omstart-traadtilstand.skriving-haandheves | Kontroll ved svarslutt i Claude og Codex: ber om én oppdatering, aldri i løkke. Mål: 9 av 10 aktive tråder tre morgener på rad | test.haandheving | Krok per klient |
| AP14 | purpose://daglig-omstart-traadtilstand.daglig-omstart | Kjøring kl. 05:00 Oslo med én nøkkel per dato. Sover Mac-en, gjøres én innhenting etterpå. Regnskapet skal gå opp tre døgn på rad | test.daglig.regnskap | Fast jobb, ekte tråder og flytting av automatiseringer |
| AP15 | purpose://daglig-omstart-traadtilstand.ta-tilstanden-og-bytt-modell | Du bestiller etterfølger i valgt modell fra benken | test.bytt-modell-fra-benken | Signert handling fra staging til Mac-en |

Uavklart før AP14: om Codex-appen har en støttet måte å flytte en fast oppgave fra gammel til ny tråd på. Codex fant ingen bekreftet vei 15.12. Finnes den ikke, må du gjøre flyttingen i appen, og de trådene står som «utsatt» til det er gjort.

## Aksept

Du eller testparet åpner Jobber i Developer Workbench på staging, med adminvinduet åpent på samme Mac.

1. Begge flater viser «2 registrert, 1 overtatt, 1 utsatt», med samme hendelses-id-er og revisjon.
2. Den overtatte raden viser modell før og etter, og etterfølgerens svar ved siden av fasit.
3. Den utsatte raden viser «mangler siste endring» og gammel eier.
4. Broen brytes og kobles til igjen. Begge flater viser fortsatt det samme, uten at noen oppdaterer siden.
5. Et skriveforsøk fra den pensjonerte prøvetråden avvises og står i journalen.

Bevis føres i `TESTRESULT.md`, `ACCEPT.md` og `BUTLER_ACCESS.md`.

## Stoppregler

- Feiler kontrollen av en prøvetråd, beholder den gamle tråden ansvaret. Kontrollen kjøres ikke om igjen før årsaken er skrevet ned.
- Et felt som er «ukjent» og kan endre handlingen, stopper overtakelsen.
- Endres en committet test for å få grønt, stopper arbeidet og bestiller spørres.
- Må noe utenfor ja-lista gjøres, stopper den pakken, og spørsmålet går til bestiller med kort.

<a id="dataflow"></a>

## Dataflyt

Se diagram og kontraktoversikt i [dataflow.md](dataflow.md). Prøveprosedyren står i [handoff/README.md](handoff/README.md).

| Kant | Kontrakt |
|---|---|
| K1 og K2 | `contract/overlevering.v1.schema.json` |
| K3, K4 og K5 | `contract/hendelse.v1.schema.json` |
