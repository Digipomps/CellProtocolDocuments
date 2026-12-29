# PLAN — native dokumenteditor i Binding

> **Iterasjon 2 (G1 og G2 godkjent 2026-12-29):** se «Iterasjon 2: uten polling» nederst. Den erstatter hentingen hvert 2. s i WP5, hjerteslaget i WP7 og risikopunktet om 2 s henting.

Oppgavemappe: `PDD_native-dokumenteditor_2026-11-20` · G1 og G1-GUI godkjent 2026-11-22 · G2 godkjent 2026-11-22.

Leveres samlet (Kjetil 21.11: «alt i en levering»): **én CellProtocol-PR** (CellBase + CellApple) og **én Binding-gren** med pinløft. CellScaffold endres ikke: dokumentcellen og kontrakten er som på main 272580b, så staging trenger ingen ny utrulling for at Binding skal kunne skrive. Ingenting går i HAVEN-Deploy-køen fra denne oppgaven.

Hvor ting kjøres:
- CellBase (ren Swift): Docker `swift:6.1-noble` i skyen, og på Macen.
- CellApple (macOS + iOS), Binding, skjermbilder, staging-test: Kjetils Mac via Remote Control, i en egen worktree i `/Users/kjetil/Build/Digipomps/HAVEN/worktrees/`, aldri i delte arbeidstrær (minne `haven-long-runs-placement`).
- Fixture-paritet mot web: Playwright i skyen, med `CellScaffold/Public/vendor/quill/quill.js` (den Quill-versjonen web faktisk laster; `Quill.import("delta")`).

## Arbeidspakker (1:1 med bladformål, i rekkefølge)

| WP | purposeRef | Hva | Test som skal bli grønn | Utfører | Artefakter |
|---|---|---|---|---|---|
| WP0 | (§2-avhengigheter) | Mål fra Binding mot staging: `get document.current`, `set document.change` med svar, og om Flow `document.change` når Binding. Ren eksport av CellProtocol main og Binding main som baseline (bygg + testantall) | §2-radene får «målt» med tall | Claude via Mac RC | TESTRESULT.md#baseline, #avhengigheter |
| WP1 | delta-parity | `CellBase/RichText/RichTextDelta.swift`: ops (insert tekst/objekt, retain, delete, attributter), compose, transform(prioritet), transformPosition, UTF-16, U+FFFC. Korpus `Tests/CellBaseTests/Fixtures/rich-text-delta.v1.json` (≥ 60 tilfeller, også emoji og surrogatpar) | test.native.delta-fixtures-swift, test.native.delta-fixtures-quill | Claude (Docker + Mac) | kode, korpus, `checks/delta-fixtures.mjs` |
| WP2 | write | `CellApple/RichDocument/RichDocumentTextCodec.swift`: `NSAttributedString` ↔ delta. Tegnformat → font-trekk/understrek/gjennomstrek/lenke; linjeformat (header 1–3, list, blockquote) på avsnittets `\n`; avviser lenker som ikke er http/https/mailto | test.native.format-rundtur (+ fixture: hver delta godtas av `RichDocumentState.applyDelta`, kopiert som JSON fra CellScaffold) | Claude | kode, tester |
| WP3 | sync | `RichDocumentSession` (actor): kø, én forespørsel i lufta, samme `operationId` ved nytt forsøk, rebase ved `conflict`, `duplicate` = levert, remote events flettes inn, markør transformeres. Transport som protokoll; ny hjelper ved siden av `setValueType` som beholder `{status, current}` | test.native.konflikt-rebase, test.native.retry-samme-operasjon | Claude | kode, tester med falsk celle |
| WP4 | draft-safe | Ikke-bekreftet kø lagres per `documentId` i Application Support (samme felt som web sin `sessionStorage`-nøkkel). Sendes ved neste åpning | test.native.utkast-overlever-omstart | Claude | kode, test |
| WP5 | live | Abonner på Flow `document.change` hvis WP0 viser at den når fram; ellers og i tillegg: hent `current` hvert 2. s mens flaten er synlig og ingenting er i lufta | test.native.live-oppdatering | Claude (Mac + staging) | kode, målinger |
| WP6 | write, access-from-agreement | Editorflaten etter bildene: `UITextView` (iOS, formatlinje over tastaturet) og `NSTextView` (Mac, verktøylinje, statuslinje). `denied` eller uten `rw--` → skrivebeskyttet med forklaring. tvOS: skrivebeskyttet tekst | test.native.ui-format-iphone-mac, test.native.lesetilgang | Claude | kode, skjermbilder |
| WP7 | comments-presence | Kommentarer (sidepanel Mac, ark iPhone), «Vis i teksten», «Løs», markering i teksten; `presence` sendt som web (600 ms etter markering, hjerteslag 30 s); andres markør med navn | test.native.kommentar-rundtur | Claude | kode, skjermbilder |
| WP8 | embeds | Bilder (`NSTextAttachment`), diagram/nettverk/tabell tegnet med CellApples eksisterende visualiseringsvisninger; sett inn bilde fra Bilder/Filer (PNG/JPEG ≤ 2 MB); sett inn diagram (samme skjema som web) | test.native.embed-rundtur | Claude | kode |
| WP9 | export | Markdown fra delta (begge), PDF (begge), Word på Mac (`NSAttributedString` officeOpenXML). Systemets delingsark | test.native.eksport | Claude | kode, eksempelfiler i evidence/ |
| WP10 | legacy-kinds | `documentHelp`/`documentChat` natively: liste + tekstfelt + send (`help.ask`/`chat.post`) | test.native.legacy-kinds | Claude | kode, snapshot |
| WP11 | build-and-regression | `SkeletonView`-bryteren får `richdocument`, `documenthelp`, `documentchat`. Fullt bygg: `swift build`/`swift test` CellProtocol, `xcodebuild` CellApple macOS + iOS-simulator, Binding med CellProtocol-grenen og BindingTests. Antall tester før/etter = baseline + nye | test.build, test.regression | Claude via Mac RC | TESTRESULT.md#build, #regression |
| WP12 | gui.parity | Skjermbilder fra ekte Binding (Mac + iPhone-simulator) i de sju tilstandene, side om side med de godkjente bildene | test.gui.parity | Claude via Mac RC (computer use der skjermopptak krever det) | ACCEPT.md#parity |
| WP13 | root | Staging: Mac-Binding, iPhone-simulator og web skriver 2 min i samme dokument; sammenlign med `document.current`; video | test.native.e2e-tre-klienter | Claude via Mac RC; Kjetil svarer på macOS-dialoger for skjermopptak | video, TESTRESULT.md#e2e |
| WP14 | docs, work-is-visible | Book-kapittel om `richDocument`-visualiseringen (web + native, kontrakt, begrensninger), STATUS, ACCEPT bygget fra bevisfilene og kontrollert av en uavhengig tråd, lærdommer | test.docs-updated, test.status-current | Claude | docs-diff, ACCEPT.md |

## Det som krever Kjetil

- G2 (denne planen).
- Merge og tag av CellProtocol-PR-en, og merge av Binding-grenen (Claude merger, tagger og ruller aldri ut).
- Svar på macOS-dialoger for skjermopptak i WP12–WP13.

## Dataflyt (kant → kontrakt)

| Fra | Til | Kontrakt |
|---|---|---|
| Binding editor | RichDocumentCell `document.current` (get) | `haven.document.v1` |
| Binding editor | RichDocumentCell `document.change` (set) | `haven.document.change.v1` → `{status, current}` |
| RichDocumentCell | Binding (Flow) | topic `document.change`, title `document.<kind>` (målt i WP0) |
| Binding | enhetens disk | utkast per `documentId`, aldri sendt noe annet sted |

## Risiko

- `UITextView`/`NSTextView` gir tekstendringer som områder, ikke som delta. WP2/WP3 må lage delta fra (område, ny tekst, attributter) presist i UTF-16; fixture-korpuset fra WP1 er vernet.
- Om Flow ikke når Binding, blir live-oppdatering 2 s henting. Målet på 3 s holder fortsatt.
- Store dokumenter (cellen tillater 100 000 tegn): mål innlasting og skriving i et dokument på 50 000 tegn i WP11.

## Iterasjon 2: uten polling (godkjent 2026-12-29)

### Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Når PR-en er grønn og Flow er vist å overleve brudd | Si ja eller nei til fletting | Main er kilden til bygg |
| Når HD-0821 AP5 er i drift | Si ja eller nei til å installere ny HAVEN.app | Ellers mister skrivehjelpen markeringen etter 90 s |

### Arbeidspakker

| WP | purposeRef | Hva | Test | Utfører |
|---|---|---|---|---|
| WP15 | flow-varer | Mål først. Kontrakttest dokumentcelle → bro → Porthole → `PortholeViewModel.flowElements`: straks, etter kanalutløp og etter brudd. Ingen endring i `Sources/`. Rødt funn overleveres til eieren av `cellbridge-aldri-nede` som prøve for B2, med opplysningen om at fornyelsen i dag bare gjelder loopback | test.native.flow-etter-brudd | Claude |
| WP16 | live, stille, flow-varer | `RichDocumentEditorModel`: fjern `refreshTask`, `heartbeatTask` og `pollInterval`. Modellen husker Flow-kilden mellom lukk og åpne. Les ved åpning, Flow, gjenopprettet forbindelse og oppvåkning. Lesinger slås sammen: én i gang og høyst én til. `RichDocumentHostView` gir modellen signalet for forbindelse og for at appen blir aktiv, og hopper over gammel verdi ved abonnering | test.native.stille-null, test.native.annen-klient, test.native.lukk-aapne | Claude |
| WP17 | comments-presence | `presence` 600 ms etter flytting (engangstidtaker). Er tekst på vei, sendes siste markering når køen er tom. `presence` uten `range` når flaten forlates. En annens markør skjules lokalt med én engangstidtaker til neste utløp | test.native.presence-hendelser, test.native.markering-etter-90 | Claude. Serverdelen: HD-0821 |
| WP18 | stille, draft-safe | `RichDocumentSession.scheduleRetry`: 1, 2, 4 … høyst 60 s bare når cellen ikke nås. `persistencePending` venter på hendelse. Klokken blir en parameter, så testene styrer den | test.native.backoff, test.native.utkast-overlever-omstart | Claude |
| WP19 | build-and-regression, docs | Full CellProtocol-suite på eksakt SHA, søk i diffen etter polling, oppdatert bokkapittel, åpen PR | test.build, test.regression, test.docs-updated | Claude, byggekøen |

Rekkefølge: WP15 → WP18 → WP16 → WP17 → WP19. Brorettingen går hos sin eier samtidig.

### Berørte filer

- `Sources/CellApple/RichDocument/RichDocumentEditorModel.swift`, `RichDocumentTextView.swift`, `RichDocumentEditorView.swift`
- `Sources/CellBase/RichText/RichDocumentClient.swift`
- `RichDocumentHostView` i `SkeletonView.swift`
- Tester ved siden av `RichDocumentSessionTests` og `RichDocumentTextCodecTests`

CellScaffold og filene for bro røres ikke.

### Vilkår

- **Fletting:** alle tester over grønne på eksakt SHA, bortsett fra `markering-etter-90` og stagingdelen av `flow-etter-brudd`, som krever HD-0821 og et testbygg. Kontraktdelen av `flow-etter-brudd` må være grønn, og da må B2-rettingen for app mot server ligge i main.
- **Installasjon:** HD-0821 AP5 er i drift, og de to gjenstående prøvene er grønne i Binding mot staging.
- **Stopp:** krever Flow en endring i bro eller tilgang, stopper vi og melder til eieren. Vi lager ingen reserve med klokke.
- **Bygg:** bare på `/Volumes/HavenBygg*` med `--scratch-path` og `--cache-path`, gjennom køen, etter at gjeldende reservasjon er frigitt.

### Risiko

- Uten WP15 vet vi ikke om Flow når fram i praksis. Konklusjonen er lest ut av koden.
- Signalet `.connected` kommer trolig ikke av seg selv etter at kanalporten er lukket. Da trengs brorettingen for at editoren skal vite at forbindelsen er tilbake.
- Flow-hendelser som går tapt under et brudd, dekkes av én lesing når forbindelsen er tilbake.
