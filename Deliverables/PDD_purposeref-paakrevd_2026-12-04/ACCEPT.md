# ACCEPT: forslag til G3 for purposeRef lest og påkrevd

PDD: `purposeref-paakrevd` · 8. desember 2026, revidert 21Z og 9. desember 13Z (bevisradene) · G3: **godkjent 2026-12-09 13:20Z** (Kjetil, beslutningskort: «G3 godkjent, T7b i runde 3»).
Dokumentet var forslaget Kjetil vurderte ved G3. Vurderingen er hans, ikke Claudes. T7b (punkt 2 under) er flyttet til runde 3. Rådata: `wp6/evidence/`.
Bygd bare fra `TESTRESULT.md` i denne mappen og fra GitHub (`gh pr view`, lest 2026-12-08 21Z).

Vurderingene betyr:
- **bevis foreligger:** verifikatoren i §5 er grønn på kode som er merget, og kilden er navngitt.
- **delvis:** noe er grønt, men koden er ikke merget eller landet, eller en del av verifikatoren mangler.
- **mangler bevis:** verifikatoren er ikke grønn, eller den finnes ikke i bevisfilene.

§3-leveransene: #hd finnes (fra kast-klone, ikke levende kø). #dekning finnes. #katalog har før og etter (etter: 35 av 35 refs gyldige, 0 pseudo-refs). #agentjob finnes (fire avvist, én godtatt og slettet).
Rød først 09.12: CS T1/T2/T3/T5/T13 er kompileringsrøde på proben e069a1d97 (API-ene kommer med #545). HAGD T9/T11/T12 er røde på proben 9f29146 (9 av 10, se TESTRESULT T9). Ingen rader står som blocked.

## Formålstreet

| Id | Formål | Test | Bevis | PR | Vurdering |
|---|---|---|---|---|---|
| F0 | Én felles sjekk av en ref | T0 | [TESTRESULT#f0](TESTRESULT.md#f0) | CP #125 merget ff67a6f5; CPD #76 merget b5a5c726; CP #128 og CPD #77 åpne | **delvis.** Swift grønn. Python bare i PR-tekst. Validatorene (#128, #77) er ikke merget. |
| A1 | Katalogen bruker `discovery.purposeRefs` | T1 | [TESTRESULT#katalog](TESTRESULT.md#katalog) | CS #545 merget eed653ab1 | **bevis foreligger** for grønn (begge gatene, lokalt 8/8). Rød først: kompileringsrød på probe. Kontrakt før: 163 kontrakter, 756 refs, 732 ugyldige, 0 med bare gyldige. Etter (CS main 672b662ca): 35 refs, 35 gyldige, 0 pseudo, 16 med bare gyldige, 147 uten ref. |
| A2 | Co-Pilot-lageret bruker samme refs | T2 | [TESTRESULT#copilot](TESTRESULT.md#copilot) | CS #545 merget | **bevis foreligger.** Rød først: kompileringsrød på probe. |
| A3 | Ruteren slipper ikke pseudo-refs inn | T3 | [TESTRESULT#ruter](TESTRESULT.md#ruter) | CS #545 merget | **bevis foreligger** for grønn. To tester. Rød først: kompileringsrød på probe. |
| A4 | Binding rangerer på refs | T4 | [TESTRESULT#binding](TESTRESULT.md#binding) | Binding #50 merget adbfb7be8 | **bevis foreligger.** Rød på 23096f03e (kompilering), `HavenSurfaceRelevanceTests` grønn på a5afdd356. Hel suite: samme tre røde som main, 0 nye (HD-0601). Ingen Binding-konfigurasjon har refs ennå (0 av 3). |
| A5 | Butler-evner har formål | T5 | [TESTRESULT#butler](TESTRESULT.md#butler) | CS #545 merget; CS #546 merget e31235cc1 | **bevis foreligger.** Rød på main-koden (gate 48017880374), grønn på #546-hodet (gate 48032289035). 16 av 16 evner har registrert ref. Før impl.: kompileringsrød på probe. |
| A6 | Skjelettets formål leses | T6 | [TESTRESULT#skjelett](TESTRESULT.md#skjelett) | CP #125 merget; CS #545 merget | **bevis foreligger.** Rød c588cd4, grønn på 4ea1a1a6 og 181f807. Katalogdelen bare gjennom T1. |
| A7 | Konfigurasjonens refs har riktig form | T7 | [TESTRESULT#form](TESTRESULT.md#form) | CP #125 merget; CS #545 merget | **delvis.** Konfigurasjonsfeltene (T7a): CS 44 av 44 gyldige etter, 0 før. Resten av koden (T7b): 1756 refs med ugyldig form i CS. Kjetil avgjør om T7b hører til A7. |
| B1 | hd-poster | T8 | [TESTRESULT#hd](TESTRESULT.md#hd) | HAVEN-Deploy main aa99f06 (Kjetils «merge hd» 08.12) | **bevis foreligger** for testene: 14 tester med 16 feil rødt, 22/22 grønt, terminalutskrift fra kast-klone. Landet i main. Prøven mot den levende `hd` står i tabellen under. |
| B2 | Agentjobber | T9 | [TESTRESULT#agentjob](TESTRESULT.md#agentjob) | HAGD #55 merget 0afcccb5; #56 merget e9799703 | **bevis foreligger.** 16 XCTest + 2 Swift Testing grønn på e979970. Rød på probe 9f29146. MCP: uten ref, `purpose:fritekst`, `candidate.foo` og uregistrert ref avvist; gyldig ref godtatt (jobben slettet). |
| B3 | Inntakene arver riktig formål | T10 | [TESTRESULT#inntak](TESTRESULT.md#inntak) | HAGD #55 merget | **bevis foreligger.** Rød først bare for cutoff-delen. |
| B4 | Prompt-køen | T11 | [TESTRESULT#prompt](TESTRESULT.md#prompt) | HAGD #55 merget | **bevis foreligger.** Rød på probe 9f29146. |
| B5 | Planlagte jobber | T12 | [TESTRESULT#planlagt](TESTRESULT.md#planlagt) | HAGD #55 merget | **bevis foreligger.** Rød på probe 9f29146. |
| B6 | Arbeidsposter | T13 | [TESTRESULT#workitem](TESTRESULT.md#workitem) | CS #545 merget | **bevis foreligger** for grønn. Tre tester. Rød først: kompileringsrød på probe. |
| B7 | PDD-verktøyet | T14 | [TESTRESULT#pdd](TESTRESULT.md#pdd) | CPD #75 merget e6772beb | **bevis foreligger.** T14 32/32 og hel suite 79/79 grønn på merget e6772bebd. Forbehold: den røde kjøringen (32 tester, 46 feil) er fra en arbeidskopi uten commit. |
| Hele suiten | Regresjon | alle | [TESTRESULT#regresjon](TESTRESULT.md#regresjon) | | **delvis.** Grønn på merget kode i CP (#125), CPD (#75), HAGD og CS-gaten på #546. HAVEN-Deploy er bare grønn i klonen (ikke landet). CP #128 og CPD #77 er ikke merget, og #77 har ingen suite i bevisfilene. Binding: 0 nye røde, tre røde fra main (HD-0601). |

## PR-er per repo

Lest med `gh pr view <n> --repo Digipomps/<repo>` 2026-12-08.

| Repo | PR | Tittel (kort) | Tilstand | Merget | Merge-commit | Hode |
|---|---|---|---|---|---|---|
| CellProtocol | [#124](https://github.com/Digipomps/CellProtocol/pull/124) | PurposeRefFormat (WP0, første variant) | OPEN | | | dcea3427 |
| CellProtocol | [#125](https://github.com/Digipomps/CellProtocol/pull/125) | purposeRefs lest med PurposeRefNotation (WP0) | MERGED | 2026-12-07 11:58Z | ff67a6f5 | b9777113 |
| CellProtocol | [#128](https://github.com/Digipomps/CellProtocol/pull/128) | F0: CellBase-validatorer følger notasjonen | OPEN | | | 181f8071 |
| CellProtocolDocuments | [#72](https://github.com/Digipomps/CellProtocolDocuments/pull/72) | PDD: FORMAALSSPEC, PLAN, STATUS | MERGED | 2026-12-07 12:55Z | 3716028e | eb03deb7 |
| CellProtocolDocuments | [#73](https://github.com/Digipomps/CellProtocolDocuments/pull/73) | purpose_dev (WP1, før rebase) | OPEN | | | ae88e699 |
| CellProtocolDocuments | [#75](https://github.com/Digipomps/CellProtocolDocuments/pull/75) | purpose_dev: ref påkrevd (WP1) | MERGED | 2026-12-07 12:32Z | e6772beb | f6598bf2 |
| CellProtocolDocuments | [#76](https://github.com/Digipomps/CellProtocolDocuments/pull/76) | Notasjon: syntax-fixtures | MERGED | 2026-12-07 12:32Z | b5a5c726 | 88082659 |
| CellProtocolDocuments | [#77](https://github.com/Digipomps/CellProtocolDocuments/pull/77) | F0: PBEA-validator og -skjemaer | OPEN | | | df8d0e7d |
| CellScaffold | [#544](https://github.com/Digipomps/CellScaffold/pull/544) | main grønn (HD-0570) | MERGED | 2026-12-08 08:20Z | e5206419 | 3df56de4 |
| CellScaffold | [#545](https://github.com/Digipomps/CellScaffold/pull/545) | WP3: purposeRef påkrevd | MERGED | 2026-12-08 08:21Z | eed653ab | 71042332 |
| CellScaffold | [#546](https://github.com/Digipomps/CellScaffold/pull/546) | T5 leser purposeRef direkte | MERGED | 2026-12-08 12:50Z | e31235cc | c313e856 |
| HavenAgentD | [#54](https://github.com/Digipomps/HavenAgentD/pull/54) | main grønn | MERGED | 2026-12-07 11:57Z | 6c0bcd58 | 0d88130e |
| HavenAgentD | [#55](https://github.com/Digipomps/HavenAgentD/pull/55) | PurposeRef påkrevd (WP5) | MERGED | 2026-12-07 12:56Z | 0afcccb5 | 31958a70 |
| HavenAgentD | [#56](https://github.com/Digipomps/HavenAgentD/pull/56) | CellProtocol-pin til main ff67a6f5 | MERGED | 2026-12-07 13:15Z | e9799703 | 9c2cbe98 |
| Binding | [#50](https://github.com/Digipomps/Binding/pull/50) | WP4: rangering på purposeRefs | MERGED | 2026-12-08 14:14Z | adbfb7be | a5afdd35 |
| HAVEN-Deploy | ingen | WP2 | lokal gren i klonen, aa99f06 + c255814, ingen remote | | | |

Merk: #545 ble merget 08:21Z. Gaten for hodet ble ferdig 09:06Z og var rød på T5 (run 48017880374). #546 rettet det. Gaten kjørte på #546-hodet, ikke på merge-commiten e31235cc.

## Åpent før G3

1. **Rødt er på prober, ikke på de opprinnelige røde commitene.** CS: e069a1d97 (main før #545 + testfila), rødt som kompileringsfeil. HAGD: 9f29146 (4a998f0 + to byggrettinger, lokal gren `claude/wp6-hagd-rodprobe`). Kjetil avgjør om det holder som rød først.
2. **A7/T7b → runde 3** (Kjetil ved G3): refs utenfor konfigurasjonsfeltene (1756 i CS, mest `Tools/ButlerParity/`) tas i en egen runde.
3. **Katalogen:** 147 av 163 kontrakter har ingen ref, og 54 gyldige refs er uregistrerte og holdes utenfor. Det er dekning, ikke feil, men det er tallet etter.
4. **Binding main** har tre røde fra før. Rettet i HD-0601, Binding #52 (åpen).
5. **Usikkert flagg.** CP #125 ble merget på b9777113, som ikke er kjørt selv (treet er likt 4ea1a1a6 utenom en README, ifølge PR-teksten).
6. F0 (CP #128, CPD #77) er merget 08.12. De erstattede #124 og #73 er lukket.

## Hva Kjetil sjekker ved G3

Etter kapittel 35: hvem handler, starttilstand, ekte inngang og effekt du kan se.

| Mål | Hvem handler | Starttilstand | Ekte inngang | Effekt du skal se |
|---|---|---|---|---|
| B1 | En agent eller Kjetil | WP2 landet i HAVEN-Deploy main | `python3 HAVEN-Deploy/tools/hd.py task new --title "prøve"` uten `--purpose-ref` og uten `--pdd` | Avvist med forklaring om ref. Ingen ny fil i `queue/tasks/`. |
| B1 | Samme | Samme | `hd.py task new --title "prøve" --pdd CellProtocolDocuments/Deliverables/PDD_purposeref-paakrevd_2026-12-04` | Ny post med `purposeRef: purpose://purpose-refs.read-and-required`. |
| B2 | En Claude- eller Codex-økt | Installert HavenAgentD bygd fra main e9799703 eller nyere | MCP `agent_jobs_register` eller `agent_jobs_submit` uten `purposeRef` | Feil som nevner `purposeRef`. Jobben står ikke i `agent_jobs_list`. |
| B2 | Samme | Samme | Samme kall med `purposeRef: purpose://prompt.unknown` | Avvist. |
| B3 | Losen-køen | Samme agent | En jobbfil i `_losen-queue/inbox-*/` uten ref og uten PDD-sti | Jobben registreres ikke som ny. Eldre jobber vises med merket `purposeRefMissing`. |
| A1 | Kjetil i Co-Pilot Chat | CellScaffold med #545 og #546 på staging | Katalogkontrakten for en konfigurasjon | Refs-listen har bare `purpose://…`. Ingen ord fra tittelen, som «and» eller «create». |
| A5 | Kjetil til Butler | Samme | «Sett opp et møte med Vegar tirsdag» | Treffet har `purpose://event.meeting.draft-request` (forventet verdi i T5). |
| A3 | Kjetil i Co-Pilot Chat | Samme | En melding med fritt formål uten ref | Planen har `purpose://prompt.unknown`, ikke `purpose:<tekst>`. |
| B6 | Kjetil eller en agent | Et prosjekt uten ref | Ny WorkItem uten ref | Avvist. I et prosjekt med ref arver posten prosjektets ref. |
| B7 | En agent | CPD main | `python3 CellProtocolDocuments/Tools/PurposePackages/purpose_dev.py new <navn>` uten `--parent` | Feil om manglende forelder. Ingen mappe lages. |
| A4 | Kjetil i Binding | Binding med #50 (adbfb7be8) | Søk der én flate har riktig ref og en annen bare ordlikhet | Flaten med ref står øverst. |

Lagre kvitteringen for hver rad: versjoner (SHA), rolle, inngang, observert effekt og hvor beviset ligger.
