# PLAN — Mine arrangementer på Min Palazzo-side

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå | Svar på G1, G1-GUI og G2 samlet (og de to spørsmålene i FORMAALSSPEC §6) | Da kan jeg bygge i dag, som du ba om |
| Nå, valgfritt | Skriv prod-vilkåret (regel D), f.eks. «prod når steg 1–6 i prøven er grønne på staging for CS-SHA og PZ-SHA som meldes» | Da går det ut uten ny runde når prøven er grønn |
| Etter staging | Prod-ja med de to SHA-ene, hvis du ikke ga vilkåret over | Prod krever ditt ja med SHA |

## Arbeidspakker (1:1 mot bladformål)

| AP | purposeRef | Utfører | Hva | Test som skal bli grønn | Gir (§3) |
|---|---|---|---|---|---|
| AP1 | .liste, .samtaler, .bare-gjestens | Claude | CS: ny lesenøkkel `butler.conversations` på chat-huben (arrangementer gjesten har sagt ja til og ikke forlatt + grupper fra arrangement; deretter inntil 5 andre samtaler i samme rekkefølge som Samtaler) og `GET /butler/api/conversations`; adressen legges i `ButlerPanelOriginPolicy.paths` | `PalazzoMineArrangementerTests` (ja, nei, forlatt, vert, ikke-deltaker, uten økt, annen opprinnelse) | TESTRESULT#contract, #auth |
| AP2 | .aapne | Claude | CS: `POST /butler/api/conversation {ownerID, threadID}` setter `conversation.select` (bare egne samtaler); `HavenButler.openConversation(threadID)` i `butler-widget.js` kaller den og åpner Samtaler i panelet; «Alle samtaler» = `openConversation()` uten id | samme suite + node-test av widget-funksjonen | TESTRESULT#contract |
| AP3 | .liste, .samtaler, .tilstander | Claude | PZ: avsnittet i `palazzo-visitt.js` (hentes med gjestens HAVEN-økt når siden åpnes og når panelet lukkes; fire tilstander som i bildene) | node-tester i `Tests/Web/palazzo-visitt.test.cjs` | images-paritet |
| AP4 | .root | Claude + testparet | Staging: CS-runde hos Deploy (sammen med HD-0680-rettingen), PZ-image på haven-bygg og staging-skript som før; prøve med vert A som lager arrangement og gjest B | prøveskript, 6 steg (under) | ACCEPT |

Rekkefølge: AP1 → AP2 → AP3 → AP4. AP1 og AP2 bygges oppå CS `b6aca7afe` (Butler-rettingen), så begge går i samme CS-runde.

## Prøven på staging (testparet, aldri i prod)

1. Vert A lager et arrangement og en personlig lenke til gjest B; B sier ja (eksisterende `arrangementstest-staging.cjs`).
2. B åpner `/visitt`: «Mine arrangementer» viser arrangementet med navn, dato og sted.
3. A skriver en melding; B laster siden på nytt: «1 ny».
4. B trykker «Åpne chatten»: Butler-panelet viser arrangementets chat valgt, adressen er uendret, et utkast i spørsmålsfeltet står igjen.
5. B trykker «Alle samtaler»: Samtaler åpner i panelet.
6. Gjest C (`pz-utenfor-1205`) ser ikke arrangementet; utlogget viser «Fortsett med HAVEN».

## Ja som trengs fram til prod (samlet her)

1. G1 + G1-GUI + G2 (dette).
2. Staging: CS via Deploy-køen (HD-0685-runden eller neste), PZ av meg som før — dekket av ja til G2.
3. Prod: CS-SHA og PZ-SHA, enten som vilkår nå (regel D) eller som eget ja etter prøven.

## Dataflyt
Se `dataflow.md`. Kontrakt: `contract/butler-conversations.md`.
