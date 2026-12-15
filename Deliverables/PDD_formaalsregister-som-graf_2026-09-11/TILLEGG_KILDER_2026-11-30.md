# Tillegg: én kanonisk kilde, deklarerte tilleggskilder

Utkast til G1-tillegg, 2026-11-30. Utfører: Claude. Bestiller: Kjetil (ordrett: «Aha - fiks kollisjonene. Kommer forvirringen av at det er flere kilder til modellene? Vi bør slå dem sammen men det vil også være flere kilder så dette må vi fikse opp i. Dette er dårlig arkitektur.»). Lest som: kildene til formål. Det samme gjelder trolig språkmodell-listene; det er ikke undersøkt her.

Bygger på dette PDD-et: «Én taksonomi, én sannhet» (G1 12.09, G2 15.09). Ingen ny beslutning om at vi skal ha én kilde. Tillegget sier hvordan flere kilder deltar uten å drive fra hverandre, og tar med kildene som ikke var med i september.

## Årsaken (målt 2026-11-30, refs talt med mønster, grove tall)

| Kilde | Refs | I Book 23 | Utenfor |
|---|---|---|---|
| Book 23 (`haven_purpose_knowledge_base_v0.json`, 106 noder) | 106 | 106 | 0 |
| `PurposeKnowledgeBase.swift` (runtime-kopi; sist endret 14.10) | 90 | 47 | 43 |
| `PurposeDecomposition.swift` | 44 | 31 | 13 |
| `ChatPurposeResourceRouter.swift` | 6 | 0 | 6 |
| `haven_capability_index.v1.json` | 107 | 57 | 50 |
| `spillverksted.purposes.v1.json` | 39 | 14 | 25 |
| Formålspakkene | 26 | 9 | 17 |
| Kallimachos-sidefila | 20 | 0 | 20 |
| R3-kandidatene | 55 | 0 | 55 |

Rundt 296 ulike refs totalt. Utenfor-tallene er ikke nødvendigvis feil: noen er ment som kandidater eller appspesifikke, men ingen fil sier hvilken rolle den har. Det er rotårsaken. WP0 for dette PDD-et har stått blokkert siden 15.09, og jeg fant ingen registercelle, ingen `haven_purpose_knowledge_base_v1.json` og ingen PR.

Fraser som står på flere formål i Book 23, Kallimachos-sidefila og R3 til sammen: 8 etter at de fire B6-kollisjonene ble rettet. Sju er innad i Book 23 (for eksempel «spørreundersøkelse» på forelder og barn), én er mellom Book 23 og sidefila («formålsdekomponering»). Disse er ikke rettet.

## Regelen

1. **Én kanonisk kilde** for hvilke `purpose://`-noder som finnes (PDD-ets vedtak, generert).
2. **Andre filer er deklarerte tillegg** i et kilderegister: `id`, `rolle` (`canon`, `overlay`, `supply`, `demand-candidate`, `generated`), `eier`, `status`, `sha256`.
3. Et tillegg kan **legge til fraser, koblinger og facets på eksisterende noder** (`overlay`) eller **egne noder i et eget navnerom** (`supply`, `demand-candidate`). Det kan ikke omdefinere en kanonisk node.
4. **Genererte kopier** (Swift, kapabilitetsindeks) bærer `sourceSHA256` og feiler i CI når den ikke stemmer.
5. **En frase eies av én node.** Andre kobler seg med en eksplisitt kant. Kollisjon er en feil som stopper generatoren.
6. En kant gir aldri rettigheter.

## Formålstre (tillegg)

| purposeRef | Tittel | Forelder | Goal (outcome) | Verifier | Status |
|---|---|---|---|---|---|
| purpose://candidate.formaalsregister.kilder-deklarert | Hver kilde har en deklarert rolle | en-kilde | Alle filer som inneholder formål, står i kilderegisteret. En fil som ikke står der, gjør generatoren rød. | test.kilder.ingen-udeklarert | candidate |
| purpose://candidate.formaalsregister.frase-eies-av-en | En frase eies av ett formål | en-kilde | Null fraser på flere noder på tvers av kildene, med unntak som er navngitt og begrunnet. | test.kilder.frase-unik | candidate |
| purpose://candidate.formaalsregister.kopier-er-genererte | Kopier er genererte og friske | en-kilde | Runtime-kopien og kapabilitetsindeksen bærer hash av kilden, og avvik stopper CI. | test.kilder.kopi-fersk | candidate |
| purpose://candidate.formaalsregister.skal-ikke.stille-overstyring | Skal ikke: tillegg som overstyrer kanon | en-kilde | Et tillegg som endrer tittel, mål eller forelder på en kanonisk node, avvises. | test.kilder.overstyring-avvist | candidate |

Tester ved G2: hver er et program mot filene, uten språkmodell. Målene er altså (1) 0 udeklarerte kilder, (2) 0 uforklarte frasekollisjoner, (3) 0 foreldede kopier, (4) negativ prøve avvises.

## Deretter (ikke vedtatt)

WP0 må få byggevindu (Deploy). WP1–WP2 kan forberedes uten bygg. Kilderegisteret og en kontroll for fraser (tre Python-tester) kan lages uten Swift.

## Åpne spørsmål

1. Skal kilderegisteret ligge i `Book/` (anbefalt) eller i CellProtocol?
2. Er «språkmodell-listene» en egen oppgave (anbefalt) eller en del av denne?
