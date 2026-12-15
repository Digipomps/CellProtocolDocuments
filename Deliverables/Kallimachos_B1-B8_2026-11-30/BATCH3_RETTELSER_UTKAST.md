# Batch 3, runde 2: rettelser til «HAVEN forklart» (utkast)

Status: utkast, ikke godkjent og ikke lagt i Book. Kildegrunnlag: CellScaffold `origin/main` `3e49e7a9`, ankre kontrollert ordrett 2026-11-30.

Åtte påstander i batch 1 er ikke lenger sanne, fordi #310 ble merget samme uke som korpuset ble godkjent. Kallimachos svarer dermed feil om seg selv når den bruker korpuset.

## HF-04-02: Sendes spørsmålet mitt til en ekstern språkmodell?

**[kan sies]** Nei, ikke som standard. Standard er svar uten språkmodell, og da sendes ingenting til noen modell. Velger du en ekstern modell, sendes spørsmålet og de utvalgte offentlige utdragene først etter at du har gitt samtykke.

*Forbehold:* Gjelder koden på CellScaffold main. Instanser som var lagret før endringen, beholder det trinnet de hadde.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 479: «var modelTier = KallimachosModelTier.native.rawValue»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 684: «`native` (default; the librarian's deterministic answer is the answer and nothing is sent to any model)»

## HF-04-03: Blir jeg spurt om samtykke før noe sendes til modellen?

**[kan sies]** Ja. Uten registrert samtykke for relasjonen, trinnet og mottakeren sendes ingenting. Du får se hva som ville blitt sendt og til hvem.

*Forbehold:* Kontrollert mot koden, ikke klikket gjennom i en kjørende flate.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 818: «Nothing is sent to a model before this consent exists.»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 17: «returns `consent-required`, says what would be sent and to whom, and sends»

## HF-04-05: Blir modellsvaret kontrollert mot kildene?

**[med forbehold]** Delvis. Påstander må vise til kilder som ble sendt, og «verifisert» krever et ordrett sitat. Svar som ikke kan leses, vises ikke.

*Forbehold:* Det korte sammendraget er fortsatt modellens egen tekst når minst én påstand holder, og et ordrett sitat verifiserer sitatet, ikke at det er sant.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 1975: «Uten ordrett sitat blir påstanden aldri merket verifisert.»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 52: «static let statusContractViolation = "contract-violation"»

## HF-05-02: Hvorfor står kostnaden som 0?

**[kan sies]** Når driftsoperatøren ikke har lagt inn priser, vises «pris ikke konfigurert» og målt antall token i stedet for 0.

*Forbehold:* Gjelder nye kjøringer; eldre lagrede tall er ikke kontrollert.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 221: «static let priceNotConfiguredLabel = "pris ikke konfigurert"»

## HF-05-06: Kan jeg få modellbruk dekket av stiftelsen eller DiMy?

**[ikke ennå]** Ikke ennå som en generell ordning. Rekkefølgen er besluttet: svar uten modell, så egen nøkkel eller lokal modell, så allmenningskvote. DiMy kommer senere.

*Forbehold:* Besluttet av Kjetil 2026-11-30 («Gjør B1–B8»); beslutningsnotatet er ikke en offentlig kilde. En studentmodell med tak er merget (CellScaffold #493) og gjelder bare staging. Om den er aktivert der, er ikke kontrollert.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 1657: «Ingen inntektskilde er koblet i denne kjøringen.»

## ARG-L6: Trenger katalogsvar en språkmodell?

**[med forbehold]** Når bibliotekaren svarer rett fra katalogen, kalles ingen språkmodell. Rådgiveren svarer nå som standard uten modell.

*Forbehold:* Gjelder standardtrinnet. Andelen gode svar uten modell er lav i egen måling (se ARG-B3).

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 479: «var modelTier = KallimachosModelTier.native.rawValue»

## ARG-L5: Kan jeg velge språkmodell og se hva jeg har valgt?

**[med forbehold]** Ja, delvis. Du blir spurt før noe sendes til en modell. På flaten kan du bytte mellom tre trinn: bare bibliotekaren, lokal modell og kapabel modell. Teksten over spørsmålsfeltet sier hva det valgte trinnet innebærer.

*Forbehold:* Det finnes ikke en egen linje som sier «Valgt: …». Under Grunnlaget vises trinnet som en kode, og egen nøkkel er ikke mulig i denne flaten.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorConfigurationFactory.swift` linje 530: «label: "Bare bibliotekaren"»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorConfigurationFactory.swift` linje 537: «label: "Bytt til lokal modell"»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorConfigurationFactory.swift` linje 544: «label: "Bytt til kapabel modell"»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorConfigurationFactory.swift` linje 437: «label: "Gi samtykke og send"»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorConfigurationFactory.swift` linje 634: «labelled("Modelltrinn", "»

## HF-04-07: Finnes det en lokal modell?

**[med forbehold]** Ja, flaten har en knapp for lokal modell. Om den svarer, avhenger av at noen har startet modellen på maskinen som kjører tjenesten.

*Forbehold:* Sjekket 2026-11-30: ingen lokal modell var startet. Ellers får du bibliotekarens svar.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 82: «static let localBaseURL = "http://127.0.0.1:8083"»
