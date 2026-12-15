# B1–B8 avstemt mot origin/main, 2026-11-30

HD-0477. Utfører: Claude. Bestiller: Kjetil. Lest mot CellScaffold `3e49e7a9` og CellProtocolDocuments `2da3caf8`. Ingen kode er endret og ingen tester er kjørt av meg. «Merget» betyr ikke «i drift».

| # | Status | Grunnlag | Gjenstår |
|---|---|---|---|
| B1 `native` som standard, fjernmodell med samtykke | Merget, CellScaffold #310 | `KallimachosAdvisorCell.swift:479`, samtykkestatus `:51` | Ikke klikket gjennom i kjørende flate. Book-teksten er feil (batch 3). |
| B2 Bokmål, nynorsk forstått | Merget: #308, #311, #328 | Selvrapportmatcher forstår begge; ordbanken har nno | Lemmatisereren er ikke koblet inn i produktkoden (se B4). |
| B3 Bølge 0 | Merget, #310 | Uparsbart svar, påstandsvalidering, injeksjonstest, kostnadsetikett | Nøkkelrotasjon (R9 P0-5): `Kallimachos/Kilder/vc/PRIVATE_kallimachos-draft-signing-key-2026-08-28.json` finnes fortsatt. |
| B4 Ordbankcelle med SQLite | Merget, #311; databasen ligger som release-asset | `Sources/App/Cells/Lexicon/`, manifestet har ekte sjekksummer | Cellen er av uten `ORDBANK_LEXICON_ENABLED=1`. Ingen linje i `Sources` setter `NorwegianText.lemmatizer` til ordbanken, bare måletesten. |
| B5 Korpus godkjennes per batch | Batch 1 (#28), 2 (#52) og 3 (#65, squash `6183f2b9`) merget | `Book/40_HAVEN_Forklart/` | CellScaffold-pinnen `bcbd1c28` mangler batch 2 og 3. |
| B6 Etterspørsel/tilbud | Rettet 2026-11-30 (Kjetil: «fiks kollisjonene») | Fire aliaser fjernet fra `Kallimachos/Formaal/kallimachos_purpose_tree_v0.json`; kopi av originalen ligger ved siden av. `b6/validering.txt` | Rotmanifestet (tilbakekalt nøkkel) har fortsatt gammel hash. Book 23 er ikke endret. Arkitektur: `PDD_formaalsregister-som-graf_2026-09-11/TILLEGG_KILDER_2026-11-30.md` venter på G1. |
| B7 Rekkefølge | Besluttet. Native er bygget. Egen nøkkel og lokal modell finnes i gatewayen | Batch 3, HF-05-06 | Egen nøkkel eller lokal rute i produktet, så kvote. På Mac-en svarer ingenting på port 8083, som er standard lokal rute. |
| B8 NLnet | Sjekket, se under | nlnet.nl | Kjetils valg. |

## B8: NLnet

- Neste frist er **3. januar 2027 kl. 12.00 CET** (åpen utlysning, Restack og CodeSupply; 5 000–50 000 euro). <https://nlnet.nl/propose/>, <https://nlnet.nl/news/2026/20261103-call.html>
- KI-policy 2.0 gjelder fra 20. oktober 2026. Den forbyr generativ KI når søknaden skrives, og i alle artefakter i prosjektet. Bare lesing er tillatt. Kodebase med vesentlig KI-generert kode må opplyses. <https://nlnet.nl/foundation/policies/generativeAI/2.0/>
- Restack tar ikke KI-prosjekter, med unntak av dem med over 1 million aktive menneskelige brukere. <https://nlnet.nl/restack/>
- NGI Zero Commons Fund er stengt. <https://nlnet.nl/commonsfund/>
- Anbefaling: ikke søk med Kallimachos eller en KI-bygget del. En mulighet er en del av protokollen der arbeidet skrives av mennesker, med åpen opplysning om kodebasen. Da må søknaden skrives av Kjetil selv; Claude kan bare lese og kontrollere.
