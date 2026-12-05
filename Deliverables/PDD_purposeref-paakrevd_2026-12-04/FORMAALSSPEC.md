# FORMAALSSPEC: purposeRef lest og påkrevd overalt

PDD: `purposeref-paakrevd` · 4. desember 2026 · Status: G1 og G2 godkjent 2026-12-04
Mappe: `CellProtocolDocuments/Deliverables/PDD_purposeref-paakrevd_2026-12-04/`.

## 0. Intensjon

Kjetil 04.12, ordrett: «"De nye formålene har bare tittel og utfall. De mangler uttrykkene som ga matcheren løftet i oktober. 20,5 % er derfor et gulv, ikke et tak." fiks det og mål igjen. Anbefalingene godkjent. Vi skal ha en skrivemåte. Formål handler mye om normalisering.»

Denne PDD-en dekker anbefaling 1 og 2 i `Losen/formaal/scope-test-20261204/RAPPORT_formaal_og_scope_2026-12-04.md`:
1. Les formålene som finnes. Katalogen, Co-Pilot-lageret og Binding skal bruke `CellConfiguration.purposeRefs`, ikke fritekst. Butler-evner og skjelettelementer skal få en `purposeRef` som matcheren leser. Pseudo-refs skal avvises.
2. Gjør formål påkrevd og validert der arbeid starter: hd-poster, agentjobber, planlagte jobber og arbeidsposter, med arv fra PDD-ens rot. `purpose_dev.py new/validate` skal kreve forelder og scope.

Ikke her: uttrykk for de 170 nye formålene og ny T2-måling (tråden «Kartlegge bruk av formål»), selve skrivemåten og migrering av registeret (tråden «Innføre én skrivemåte»), formålsbetingelse i Agreement og commons-koblingen (egne tråder).

### Kontroll av påstandene (lest på origin/main 04.12 ca. 10:30 UTC)

CellScaffold fdee6785 · CellProtocol 256ea625 · CellProtocolDocuments 34a7774e · HavenAgentD 8a482c9c · Binding ad570966 · HAVEN-Deploy 4c2a8de (lokal main, ingen remote).

| Påstand | Status | Kilde |
|---|---|---|
| Katalogen leser ikke `discovery.purposeRefs`, lager refs av ord i tittelen | lest | CellScaffold `ConfigurationCatalogCell.swift:27, :804, :812` |
| Co-Pilot-lageret lager pseudo-ref `purpose:<tekst>` | lest | `PersonalCopilotCloudStore.swift:11671–11677`, fallback `:4980` |
| Ruteren leser feltet, men legger til pseudo-ref som går inn i planen | lest | `ChatPurposeResourceRouter.swift:2042–2054`; testene bruker refs uten `purpose://` |
| Butler-evner har ikke formålsfelt | lest | `ButlerCapabilityCatalog.swift:18` |
| Binding rangerer bare på ord | lest | Binding `Cells/HavenSurfaceRelevance.swift:21, :106–121` |
| Skjelettets `purposeRef` sjekker prefiks, ikke register | lest | CellProtocol `SkeletonDescription.swift:1410, :1656–1661` |
| `CellConfigurationDiscovery.purposeRefs` valideres ikke | lest | CellProtocol `CellConfiguration.swift:12, :33` |
| hd-poster har `purpose` som påkrevd fritekst; 533 poster, 4 med `purpose://`, 31 nevner en PDD | lest | HAVEN-Deploy `schema/task.schema.json`, `queue/tasks/` |
| Agentjobber har valgfri fritekst `purpose` | lest | HavenAgentD `Contracts/agent-job-v1.schema.json:44`, `AgentJobModels.swift:214` |
| To inntak setter samme faste kandidat-ref | lest | `PDDGateIntake.swift:201`, `LosenQueueIntake.swift:253` |
| Planlagte jobber og arbeidsposter har ikke formålsfelt | lest | `ScheduledEventService.swift:17`; `WorkItemCell.swift` (bare cellenivå `:2655–2703`) |
| `purpose_dev.py new` tar ikke forelder eller scope, `validate_taskdir` sjekker ikke refs | lest | `purpose_dev.py:585, :250` |
| Swift-kopien av Book 23 har driftet (82 mot 106 noder) | lest | `PurposeKnowledgeBase.swift:56`; `PurposeKnowledgeCell.swift:89` leser JSON fra disk |
| Skrivemåten er bestemt | **utkast** | `Book/haven_purpose_notation_v1.json`, `purpose_notation.py` på grenen `claude/project-thread-qs586y`, status draft-until-G1 |

## 1. Formålstre

Rot: `purpose://purpose-refs.read-and-required` · parentRef `purpose://purpose-taxonomy.capture-and-place` · scope `service` · status candidate.
Utfall: Et formål som er skrevet ned som ref, er det som blir lest, og arbeid kan ikke starte uten en gyldig ref.

| Id | Formål | Utfall | Suksesssignal | Verifikator |
|---|---|---|---|---|
| F0 | Én felles sjekk av en ref | Alle steder under bruker samme regel: format fra skrivemåten, og at ref-en finnes i registeret | Samme fixtures gir samme svar i Python og Swift | T0 |
| **A** | **Les formålene som finnes** | | | |
| A1 | Katalogen bruker `discovery.purposeRefs` | Kontraktens `purposeRefs` er konfigurasjonens refs, normalisert. Ingen ord fra tittelen | Co-Pilot Chat-kontrakten viser bare `purpose://…`; ingen «and», «create» | T1 |
| A2 | Co-Pilot-lageret bruker samme refs | `entityExtensionPurposeRefs` leser `discovery.purposeRefs`, ingen `purpose:<tekst>` | Pseudo-ref finnes ikke i lagret data | T2 |
| A3 | Ruteren slipper ikke pseudo-refs inn i planen | `GroundedActionPlan` har bare refs som består F0; resten blir `purpose://prompt.unknown` | Ingen plan med `purpose:` uten `//` | T3 |
| A4 | Binding rangerer på refs | Deskriptoren har `purposeRefs`; treff på ref veier tyngre enn treff på ord | En flate med riktig ref slår en flate med bare ordlikhet | T4 |
| A5 | Butler-evner har formål | `ButlerCapability.purposeRef` er påkrevd og leses av matcheren | Hver evne har en ref som består F0 | T5 |
| A6 | Skjelettets formål leses | `modifiers.purposeRef` valideres mot formatet; katalogen samler skjelettets refs inn i oppføringen | Ugyldig ref i skjelett gir dekodingsfeil; gyldig ref synes i katalogen | T6 |
| A7 | Konfigurasjonens refs har riktig form | `CellConfigurationDiscovery` avviser refs som ikke følger formatet; kallstedene med `purpose.x` og `x.y` flyttes til `purpose://` | Ingen konfigurasjon i repoene har refs uten `purpose://` | T7 |
| **B** | **Formål påkrevd der arbeid starter** | | | |
| B1 | hd-poster | `purposeRef` påkrevd og validert; dagens `purpose` blir `purposeText`. `hd new` tar `--purpose-ref` eller `--pdd` (arver §1-roten) | `hd new` uten gyldig ref avvises med forklaring | T8 |
| B2 | Agentjobber | `agent-job-v1` krever `purposeRef`; HavenAgentD avviser jobb uten gyldig ref i alle innganger (MCP register/submit, ClaudeCodeBridge, inntakene) | Jobb uten ref får feil, ikke stille godtak | T9 |
| B3 | Inntakene arver riktig formål | PDDGateIntake tar §1-roten fra PDD-mappen; LosenQueueIntake krever ref eller PDD-sti i jobbfila. Den faste kandidat-ref-en fjernes | To jobber fra to PDD-er får hver sin ref | T10 |
| B4 | Prompt-køen | `CodexPromptQueue` har `purposeRef` og filtrerer på ref, ikke tekst | Filter på ref finner jobben uavhengig av ordlyd | T11 |
| B5 | Planlagte jobber | `ScheduledEventDefinition.purposeRef` påkrevd | Definisjon uten ref avvises ved lasting | T12 |
| B6 | Arbeidsposter | Hver WorkItem har `purposeRef`, påkrevd ved opprettelse, arvet fra prosjektet når den mangler | Ny post uten ref og uten prosjekt-ref avvises | T13 |
| B7 | PDD-verktøyet | `purpose_dev.py new` krever `--parent` og `--scope`; `validate` sjekker at §1-roten har forelder i registeret og at scope ikke er bredere enn forelderens | `new` uten forelder feiler; `validate` finner manglende scope | T14 |

## 2. Grenser og avhengigheter

Ikke dette: å fylle refs i de 118 Binding- og 46 CellScaffold-konfigurasjonene (anbefaling 3), uttrykk og T2, Agreement, commons. Å bytte ut Swift-kopien av Book 23 er heller ikke her, men F0 må lese fra boka, ikke fra kopien.

| Avhengighet | Må være sant | Verifikator | Målt |
|---|---|---|---|
| Skrivemåten | `haven_purpose_notation_v1.json` og `purpose_notation.py` finnes på main | fixtures grønne | utkast, ikke på main |
| Registeret | Book 23 består `validate_registry()` | `purpose_notation.py` | 154 feil i dag; søstertråden migrerer |
| Registeret nås fra Swift uten nett | Les fra `CELLPROTOCOL_DOCUMENTS_ROOT` eller `../CellProtocolDocuments`, slik `PurposeKnowledgeCell.swift:89` gjør | test med og uten sti | finnes i CellScaffold, ikke i HavenAgentD eller Binding |
| Bygg | Alt kjøres på Macen via køen, ingen GitHub Actions | testlogg i TESTRESULT.md | |

## 3. Det du kommer til å se

| Leveranse | Type | Hvor |
|---|---|---|
| Testutskrift T0–T14, før (rød) og etter (grønn) | testutskrift | TESTRESULT.md |
| `hd new` uten ref: feilmeldingen, og med `--pdd`: posten med arvet ref | terminalutskrift | TESTRESULT.md#hd |
| Agentjobb uten ref sendt til HavenAgentD: feilen | terminalutskrift | TESTRESULT.md#agentjob |
| Co-Pilot Chat sin katalogkontrakt før og etter (refs-listen) | JSON-utdrag | TESTRESULT.md#katalog |
| Dekningstall: hvor mange konfigurasjoner, evner og skjelett som har gyldige refs etter endringen | tabell | TESTRESULT.md#dekning |
| PR-er per repo | lenker | ACCEPT.md |

## 4. Pakker og lærdommer

Pakke: `pkg.std.everything-works`. Lærdommer som styrer planen:
- `lesson.read-origin-main-before-writing-a-mechanism`: F0 bruker `purpose_notation.py`, ikke en ny regex.
- `lesson.test-asserts-abandoned-rule`: ruter-testene med refs uten `purpose://` endres i samme endring.
- `lesson.tested-a-different-path-than-production`: B2 testes gjennom MCP-inngangen og inntakene, ikke bare modellen.
- `lesson.pin-must-be-on-their-main` og `lesson.downstream-pin-must-come-from-the-consumer`: A6/A7 i CellProtocol lander først, så løftes pin i CellScaffold og Binding.
- `lesson.swift-test-exit-code-lies-in-havenagentd` og `lesson.green-gate-must-read-the-last-summary-line`: grønt leses fra sammendragslinjen.
- `lesson.local-main-is-not-main`.

## 5. Avledede tester

| Test | Type | Hvordan | Bevis |
|---|---|---|---|
| T0 | command | Fixtures fra skrivemåten kjøres i Python og i en Swift-port (CellBase `PurposeRefFormat` for format; registeroppslag i CellScaffold/HavenAgentD) | TESTRESULT#f0 |
| T1 | command | `ConfigurationCatalogCellTests`: kontrakt-refs = normaliserte discovery-refs; ingen tokens | #katalog |
| T2 | command | Ny test for `entityExtensionPurposeRefs` | #copilot |
| T3 | command | `ChatPurposeResourceRouterTests`: fritekst gir `prompt.unknown`, ikke `purpose:<tekst>` | #ruter |
| T4 | command | `HavenSurfaceRelevanceTests`: ref-treff slår ordtreff | #binding |
| T5 | command | Test som går gjennom alle Butler-evner | #butler |
| T6 | command | `SkeletonTests`: negativ test for feil form; katalogtest for innsamlet skjelett-ref | #skjelett |
| T7 | command | Skanner av repoene: refs uten `purpose://` = 0 | #form |
| T8 | command | hd: `hd new` uten ref, med ugyldig ref, med `--pdd` | #hd |
| T9 | command | HavenAgentD: register/submit uten ref via MCP | #agentjob |
| T10 | command | `PDDGateIntakeTests`/`LosenQueueIntakeTests`: arvet ref per PDD | #inntak |
| T11 | command | `CodexPromptQueue` filter på ref | #prompt |
| T12 | command | `ScheduledEventServiceTests`: definisjon uten ref | #planlagt |
| T13 | command | `WorkItemCellTests`: opprettelse med/uten ref | #workitem |
| T14 | command | `purpose_dev.py new` uten `--parent`; `validate` på mappe uten scope | #pdd |
| Hele suiten | command | Full regresjon i hvert repo på Macen | #regresjon |

## 6. Åpne spørsmål (besvart ved G1: forslagene godkjent)

1. **Gamle data.** Kravet gjelder nye poster og nye jobber. Gamle poster får `purposeRef` der en PDD kan leses (31), og resten merkes «uten formål» i en liste Kjetil ser, men skrives ikke om i bulk.
2. **Ukjent ref.** Avvises der arbeid starter (B), og blir `purpose://prompt.unknown` i matching (A). Status candidate godtas for arbeid og måling, ikke i kjøretidskontroll.
3. **Registeret utilgjengelig.** Formatet sjekkes alltid; mangler registeret, avvises jobben med beskjed om hvor det skal ligge. Ingen stille godtak.
4. **Konfigurasjoner uten refs.** Ordmatching beholdes som reserve, men rangeres under ref-treff, og dekningstallet vises i TESTRESULT.

## 7. Runder

| Runde | Dato | Endring |
|---|---|---|
| 1 | 2026-12-04 | Første utkast; G1 godkjent samme dag med forslagene i §6 |
