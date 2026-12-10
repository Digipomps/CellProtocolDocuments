# Chapter 39 — Signalmatching i Butler

Status: draft · Opprettet 2026-12-10 · Kilde: CellScaffold main `208aa91` og CellProtocol main `08f3625`, lest 10.12.2026. Første versjon var en forklaringsside fra 04.12.2026; dette kapittelet er oppdatert til det som står i koden nå.

Butler er HAVENs chat-assistent når ingen språkmodell er koblet til. Dette kapittelet forklarer hvordan Butler
går fra en melding til et forslag, et spørsmål eller «det vet jeg ikke», uten å bruke en språkmodell.
Hvordan man måler om det virker, står i [Chapter 38](38_Measuring_Purpose_Understanding_Without_A_Model.md).

To regler gjelder hele veien:

- **Matcheren bestemmer aldri at noe skal utføres.** Den rangerer og oppgir hvilke ord som traff. Hvert forslag må godkjennes av eieren, og hver handling trenger sin egen tilgang.
- **Kontekst gir aldri rettigheter og lager aldri et forslag alene.** Uten treff i teksten foreslås ingenting, uansett hva konteksten sier.

## 1. Hvor koden ligger

Butler har ingen egen matcher. Reglene ligger i CellBase, så andre flater kan bruke de samme.

| Del | Hvor | Hva den gjør |
|---|---|---|
| `TextSignalMatcher` | CellProtocol, `Sources/CellBase/PurposeAndInterest/` | Normalisering, bøyning, nekting og poeng |
| `SignalMatchRanker`, `SignalMatchPolicy`, `ContextSignal` | samme sted | Beslutningen: handle, spørre eller si fra |
| `ButlerSignalMatcher` | CellScaffold, `Sources/App/Support/` | Tynn inngang som legger Butlers ordliste til som standard |
| `ButlerCapabilityCatalog` og `ButlerLexicon` | samme sted | 16 evner med `purposeRef`, og ordlista (rundt 200 ord) |
| `ButlerPurposeDecision` | samme sted | Butlers terskler, og vekter fra formål eieren har fått oppfylt |
| `ButlerSetupState`, `ButlerContextStates` | samme sted | Tilstander som kontekst |
| `ButlerReplyComposer` | samme sted | Svar om Butler selv, og valgkortet |

## 2. Fra melding til poeng

```mermaid
flowchart LR
  M[Melding<br/>«noter ideen min om sykkelparkering»] --> N[Normalisering<br/>små bokstaver, ø→o, æ→ae, å→a]
  N --> L[Oppslag i ordlista<br/>prefiks dekker bøyning]
  L --> V[Nektingsvakt<br/>«ikke», «ingen», «allerede»]
  V --> P[Poeng per evne<br/>1 − e^(−sum / 0,85)]
```

Hvert ord i ordlista peker på én evne og har en vekt og en rolle:

| Rolle | Eksempel | Regel |
|---|---|---|
| handling | «noter», «stem» | Treffer ordet eller en bøyd form av det |
| objekt | «ide», «mote» | Som handling, og treffer også inne i sammensatte ord når ordet har minst fem bokstaver |
| frase | «skriv ned», «lagre som ide» | Må stå som sammenhengende tekst |
| mot-ord | | Trekker fra poeng for evnen |

Bøyning dekkes av prefiks: et ord på under fem bokstaver tåler inntil tre bokstaver ekstra, lengre ord inntil sju.
Står et nektingsord («ikke», «ingen», «aldri», «allerede», «bare til info» og flere) innen 34 tegn foran treffet,
teller treffet ikke, og evnen trekkes 0,35.

Summen av vektene mettes: `poeng = 1 − e^(−sum / 0,85)`, med tak på 0,99. Flere treff gir stadig mindre.
Eksemplet over treffer «noter» (handling, 0,55) og «ide» (objekt, 0,55). Summen 1,10 gir 0,73.

**Bare objekt gir aldri en handling.** Har evnen verken handling eller frase blant treffene, stopper poengene på 0,45.
«avstemning» alene gir et valgkort, ikke et forslag.

## 3. Beslutningen: handle, spørre eller si fra

`SignalMatchRanker.decide` tar tekstpoengene og konteksten og gir ett av tre utfall.

```mermaid
flowchart TD
  T[Tekstpoeng per evne] --> R{Noe treff i teksten?}
  R -- nei --> U[vet ikke]
  R -- ja --> S[Styrke = poeng / krav<br/>Margin = avstand til nummer to]
  S --> A{Styrke ≥ 1,25 og margin ≥ 0,3?}
  A -- ja --> ACT[handle: foreslå evnen]
  A -- nei --> Q{Styrke ≥ 0,5?}
  Q -- ja --> ASK[spørre: valgkort med inntil tre]
  Q -- nei --> U
```

- **Krav** er Butlers tekstterskel, 0,62 / 1,25 = 0,496. Kontekst kan senke kravet med inntil halvparten: `krav = terskel × (1 − 0,5 × kontekstvekt)`.
- **Styrke** er evnens tekstpoeng delt på kravet. Uten kontekst handler Butler altså der den handlet før: ved tekstpoeng 0,62.
- **Margin** er `1 − nummer to / beste`, etter at konteksten har løftet. Kravet om margin er nytt og hindrer at Butler velger når to evner er omtrent like gode.
- **Rangering med kontekst:** `poeng × (1 + 3 × kontekstvekt)`. Tekstvinneren står, med mindre en evne med kontekst tar den igjen.
- For handlinger som ikke kan angres finnes en strengere regel i CellBase (`strict()`, styrke minst 2,0). Butler bruker den ikke ennå.

Tallene 1,25 og 0,3 kommer fra simuleringen i `Deliverables/PDD_perspective-i-butler-tolkning_2026-12-06` (T7): å handle bare når både styrke og margin er høye tok feil handlinger fra 27 % til 10 %.

## 4. Kontekst: hva som kan løfte en evne

En `ContextSignal` peker på en evne og har en vekt fra 0 til 1, en kilde og en kort tekst eieren kan lese i bevislinja.

| Kontekst | Kilde | Vekt | Lånte ord | Levetid |
|---|---|---|---|---|
| Formål eieren har fått oppfylt før | `fulfilledPurpose` | starter på 0,5, vokser litt per gang, falmer med tiden | ingen | følger læringsbryteren i chatten |
| Oppsettet er ikke fullført | `state` | 0,5 til evnen «onboarding» | «hvor begynner» og lignende | til delene i «Kommet i gang med HAVEN» er gjort |
| På et arrangement | `state` | 0,3 til ressurs-ruter, kart og møte | ingen | så lenge Perspective sier det |
| Åpent utkast | `state` | 0,5 til utkastets evne | «fortsett», «utkast», «gjør ferdig», «der jeg slapp» | 30 minutter, eller til utkastet lukkes |

Vektene 0,3 og 0,5 for tilstandene er valgt, ikke målt.

Noen ting å merke seg:

- **Bare utfall teller som læring.** Godkjent og utført gir vekt, avvist tar vekt bort. At et forslag ble vist, er ikke en observasjon.
- **Sammensatte formål** ([Chapter 36](36_Purpose_Composition.md)) regnes som oppfylt når delene er det, én gang per runde.
- **Tilstander er ikke læring** og følger derfor ikke læringsbryteren. De leses på nytt for hver melding og lagres ikke av Butler.
- **Lånte ord** er ord en tilstand legger til ordlista mens den varer. «fortsett» betyr ingenting alene, men peker på utkastet når et utkast er åpent.
- «På et arrangement» utledes av livsløpssegmentet i Perspective (`conference_participant`, `conference_sponsor`, `conference_organizer`) og lagres ikke.

## 5. Tre steder poengene brukes i chatten

```mermaid
flowchart LR
  M[Matcher + beslutning] --> A[A. Løfter en intensjon]
  M --> B[B. Svar om Butler selv]
  M --> C[C. Nærmeste evne som valg]
  A --> A2[Intensjonen settes til 0,70:<br/>forslaget vises, fylles aldri ut selv]
  B --> B2[Ferdig tekstsvar, ingen handling]
  C --> C2[Valgkort «mente du …?»]
```

**A. Løfter en intensjon** (`butlerSignalIntentScores` i `PersonalCopilotCloudStore`). Krever utfallet «handle», at treffet har en handling eller frase, minst tre innholdsord, og at meldingen ikke er en «la være»-setning. Da settes intensjonen til 0,70. Det ligger over grensen for å vise et forslag (0,60) og under grensen for utfylling (0,72), så forslaget vises og må godkjennes, men fylles aldri ut automatisk.

**B. Svar om Butler selv** (`ButlerReplyComposer.metaReply`). Egen ordliste for hilsen, takk, hjelp, «hvem er du», personvern og kostnad, med poeng minst 0,35. Gjelder bare når sterkeste arbeidssignal er under 0,50; ellers er meldingen arbeid.

**C. Nærmeste evne som valg** (`ButlerCapabilityCatalog.nearest`). Brukes når ingen regel nådde terskelen. Tar med treff ned til 0,10. Er beste treff minst 0,20, får eieren et valgkort med de nærmeste evnene, rangert med kontekst, og alltid med valget «Ingen av delene — meld behov». Under 0,20 sier Butler at den ikke fant et trygt verktøy.

## 6. Tersklene samlet

| Verdi | Betydning |
|---|---|
| 0,10 | Tas med i «nærmeste» |
| 0,20 | Valgkort vises |
| 0,35 | Svar om Butler selv |
| 0,45 | Tak for evne med bare objekt-treff |
| 0,496 | Tekstkrav uten kontekst (0,62 / 1,25) |
| 0,60 | Forslag vises |
| 0,62 | Tekstpoeng som gir «handle» uten kontekst |
| 0,70 | Intensjonen løftes hit |
| 0,72 | Forslag med utfylling |

## 7. Forholdet til formål

Hver av de 16 evnene har et `purposeRef` (for eksempel `purpose://event.meeting.draft-request` for møte og
`purpose://project-work.work-items` for gjøremål). Et treff kan derfor leses som et formål, og læringen føres per formål, ikke per evne.

Ordlista ligger fortsatt i Swift-koden og hentes ikke fra formålsnodene i [Chapter 23](23_Purpose_Knowledge_Base.md).
Handling, objekt og frase i ordlista har samme form som handlinger, objekter og uttrykk i formålserklæringene, så en felles ordliste er mulig, men ikke bygget.

## 8. Palazzo har en egen, enklere signalmatcher

| | Butler | Palazzo |
|---|---|---|
| Hva er et signal | Ord i brukerens melding | Et oppslag huset har publisert, for eksempel en endring i menyen, med merkelapper |
| Hva matches det mot | Ordliste med 16 evner | Gjestens egne notater: ord i tittel og merkelapper |
| Regel | Vektet sum med metning, nekting, tak og kontekst | Ett lag: minst én felles merkelapp (`PalazzoOneLayerTagMatcher`) |
| Resultat | Forslag, tekstsvar eller valgkort | Et treff som venter. Gjesten må gi innsyn før huset får vite noe. |

Palazzo-raden er lest 04.12.2026 og ikke kontrollert på nytt 10.12.

## 9. Kjente hull

- Åpne utkast føres bare i Butlers minne og skrives ikke til Perspective.
- Tilstandene i Perspective er en egen type (`PerspectiveStateInterest`), ikke CellBase-`Interest` med `InterestCondition`.
- Konferansecellene setter ikke livsløpssegmentet selv; bare onboarding gjør det.
- Kontekst-produsentene for sted, nærvær og tidsrytme ligger i CellProtocol, men Butler leser dem ikke ennå.
- Den strengere regelen for handlinger som ikke kan angres er ikke tatt i bruk i Butler.
- Ordlista og formålsregisteret er to lister som må holdes like for hånd.

## Kilder

- CellProtocol: `Sources/CellBase/PurposeAndInterest/TextSignalMatcher.swift`, `SignalMatchRanker.swift`
- CellScaffold: `Sources/App/Support/ButlerSignalMatcher.swift`, `ButlerCapabilityCatalog.swift`, `ButlerPurposeDecision.swift`, `ButlerSetupState.swift`, `ButlerContextState.swift`, `ButlerReplyComposer.swift`, og `Sources/App/Cells/PersonalCopilot/PersonalCopilotCloudStore.swift` («Butler-signaler inn i kandidatlista»)
- Måling og simulering: `Deliverables/PDD_perspective-i-butler-tolkning_2026-12-06/`
