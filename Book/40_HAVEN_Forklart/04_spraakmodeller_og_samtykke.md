# Språkmodeller og samtykke

Status: batch 1 · godkjent av Kjetil 2026-10-16 · kildegrunnlag: snapshot 2026-10-07, ankre kontrollert ordrett 2026-10-15 · godkjenner: Kjetil (per batch) · batch 3 (rettelser) godkjent av Kjetil 2026-11-30

## Er Kallimachos et menneske?

**[kan sies] HF-04-01.** Nei. Kallimachos er en KI-figur, bibliotekaren i HAVEN.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 972: «"kindLabel": .string("KI-figur")»

## Sendes spørsmålet mitt til en ekstern språkmodell?

**[kan sies] HF-04-02.** Nei, ikke som standard. Standard er svar uten språkmodell, og da sendes ingenting til noen modell. Velger du en ekstern modell, sendes spørsmålet og de utvalgte offentlige utdragene først etter at du har gitt samtykke.

*Begrensning:* Gjelder koden på CellScaffold main. Instanser som var lagret før endringen, beholder det trinnet de hadde.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 479: «var modelTier = KallimachosModelTier.native.rawValue»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 684: «`native` (default; the librarian's deterministic answer is the answer and nothing is sent to any model)»

## Blir jeg spurt om samtykke før noe sendes til modellen?

**[kan sies] HF-04-03.** Ja. Uten registrert samtykke for relasjonen, trinnet og mottakeren sendes ingenting. Du får se hva som ville blitt sendt og til hvem.

*Begrensning:* Kontrollert mot koden, ikke klikket gjennom i en kjørende flate.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 818: «Nothing is sent to a model before this consent exists.»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 17: «returns `consent-required`, says what would be sent and to whom, and sends»

## Hva får modellen se og gjøre?

**[kan sies] HF-04-04.** Modellen får bare formulere over det som har sluppet gjennom evidensporten, og porten slipper bare gjennom offentlig Book-materiale og den versjonerte personaressursen. Modellen kan ikke bruke verktøy.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 903: «Deterministisk bibliotekar og kapabilitetsindeks først; modellen formulerer bare over det som slapp gjennom evidensporten.»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 934: «"allowedSources": .string("Book/** og bundle://commons_librarian_persona.v1.json")»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 921: «"toolPolicy": .string("deny-all")»
- `CellScaffold/Tests/AppTests/KallimachosAdvisorCellTests.swift` linje 120: «testNonPublicLibrarianEvidenceBlocksTheProviderCall»

## Blir modellsvaret kontrollert mot kildene?

**[med forbehold] HF-04-05.** Delvis. Påstander må vise til kilder som ble sendt, og «verifisert» krever et ordrett sitat. Svar som ikke kan leses, vises ikke.

*Forbehold:* Det korte sammendraget er fortsatt modellens egen tekst når minst én påstand holder, og et ordrett sitat verifiserer sitatet, ikke at det er sant.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 1975: «Uten ordrett sitat blir påstanden aldri merket verifisert.»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 52: «static let statusContractViolation = "contract-violation"»

## Er modellleverandørene godkjent for personopplysninger?

**[kan sies] HF-04-06.** Nei. Book sier uttrykkelig at ingen leverandør er godkjent for produksjon med personopplysninger.

Kilder:
- `Book/24_Model_Providers_Credentials_And_Selection.md` linje 9: «claim that any provider is production-approved for personal data.»

## Finnes det en lokal modell?

**[med forbehold] HF-04-07.** Ja, flaten har en knapp for lokal modell. Om den svarer, avhenger av at noen har startet modellen på maskinen som kjører tjenesten.

*Forbehold:* Sjekket 2026-11-30: ingen lokal modell var startet. Ellers får du bibliotekarens svar.

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorCell.swift` linje 82: «static let localBaseURL = "http://127.0.0.1:8083"»

## Kan jeg velge språkmodell og se hva jeg har valgt?

**[med forbehold] ARG-L5.** Ja, delvis. Du blir spurt før noe sendes til en modell. På flaten kan du bytte mellom tre trinn: bare bibliotekaren, lokal modell og kapabel modell. Teksten over spørsmålsfeltet sier hva det valgte trinnet innebærer.

*Forbehold:* Det finnes ikke en egen linje som sier «Valgt: …». Under Grunnlaget vises trinnet som en kode, og egen nøkkel er ikke mulig i denne flaten.

*Skal ikke sies:* «Du kan bruke din egen API-nøkkel i Kallimachos.»

Kilder:
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorConfigurationFactory.swift` linje 530: «label: "Bare bibliotekaren"»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorConfigurationFactory.swift` linje 537: «label: "Bytt til lokal modell"»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorConfigurationFactory.swift` linje 544: «label: "Bytt til kapabel modell"»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorConfigurationFactory.swift` linje 437: «label: "Gi samtykke og send"»
- `CellScaffold/Sources/App/Cells/AI/KallimachosAdvisorConfigurationFactory.swift` linje 634: «labelled("Modelltrinn", "»
