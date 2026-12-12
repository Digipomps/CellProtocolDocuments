# PLAN — Palazzo: innlegg fra huset etter et arrangement, skive 1 (til G2)

Gjelder skive 1: `.innlegg.*` og `.omtale`. Skive 2 (`.opptak.*`) får egen plan når skive 1 er på staging.
G1 og G1-GUI godkjent 2026-12-12 12:06Z. Ingen kode er skrevet.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå | Si ja eller nei til G2 og de sju punktene under «Ja-liste» | Ingenting bygges før |
| Når stagingprøven er grønn | Se innlegget på staging som vert (din konto har lik tilgang som vertskontoen) | Du er bestilleren; G3 er ditt ord |
| Valgfritt, nå | Skriv den betingede prod-tillatelsen (punkt 6) | Da settes prod ut uten nytt spørsmål når vilkåret holder |

## Ja-liste (alt skiven trenger fram til prod)

1. **G2:** planen under.
2. **Avvik fra godkjent bilde:** knappen «Hent fra kveldens meny» tas ut av skive 1. Målt 12.12: Palazzos meny finnes bare i concierge-korpuset i PalazzoScaffold (fra offentlig PDF), ikke som meny for ett arrangement, og ikke i CellScaffold der kanalen ligger. Verten skriver radene inn. Knappen står på neste-lista.
3. **Hvor cellen bor:** `EventRecapCell` i CellScaffold, fordi arrangementskanalen ligger der (målt: `PersonalCopilotConfigurationFactory.swift` linje 1425–1470 og `PersonalCopilotCloudStore.eventSurfaceObject`, CS dbbd9611). Cellen er ikke Palazzo-spesifikk; Palazzo er første bruker.
4. **Staging:** ja til at Deploy setter kandidaten på staging, og at det syntetiske testparet (vert A, gjest B, regel E) kjører akseptprøven.
5. **PDD-en til CellProtocolDocuments main:** ja til at jeg åpner PR for grenen `claude/pdd-innlegg-etter-arrangement`. Repoet har ingen Actions. hd-oppgaven kan først registreres når PDD-en er på main.
6. **Prod (regel D), skrives av deg hvis du vil:** «prod når akseptsteg 1–8 er grønne på staging for CS-SHA X». Jeg melder SHA-en når kandidaten finnes. Uten setningen spør jeg om prod-ja da.
7. **Avgrensning i omtale:** i skive 1 kan bare en som er deltaker i arrangementet (har konto) spørres om omtale. En foredragsholder uten konto må inviteres til arrangementet først, eller omtales uten navn. Ja via lenke uten konto kommer med skive 2.

Gate og image går på `haven-bygg` via Deploy-køen og bruker ingen GitHub-minutter.

## Forutsetning før første commit (regel C)

Skiven starter når Palazzos skive som kjører nå er på staging eller stoppet med grunn. Ikke sjekket 12.12 hvilken CS-kandidat som er i flyt; jeg spør Deploy i `_losen-queue/KOORDINERING.md` og bygger på den SHA-en som da står på staging. Samtale-som-celle (HD-0529) endrer samme skjelett (Samtaler); AP6 holdes liten og legges oppå den linjen Deploy peker på.

## Arbeidspakker (1:1 mot bladformål)

Alt i CellScaffold. Utfører: Claude (denne tråden) skriver kode og kjører `swift build --build-tests` og fokuserte tester lokalt på `/Volumes/HavenBygg` (regel A); Deploy-køen kjører full gate, image og staging.

| AP | purposeRef | Hva | Tester som skal bli grønne | Leveranse til §3 |
|---|---|---|---|---|
| AP1 | `.innlegg.celle` | `EventRecapCell` (GeneralCell), én per arrangement, eid av verten. `get recap.state`, Flow `recap.changed` ved hver endring. Registreres når verten åpner «Innlegg etter arrangementet» fra kanalen. Ingen timer, ingen polling | test.innlegg.celle-flow, test.cell.contract-fixtures, test.cell.auth-negative | `contract/`, celletester |
| AP2 | `.innlegg.servert` | `recap.served.add.food`, `recap.served.add.drink` (TextField sender `.string`), `recap.served.remove` (rad-payload) | test.innlegg.servert-rader | — |
| AP3 | `.innlegg.faglig` | `recap.summary.set` (`.string`); avsnitt deles på blank linje ved visning | test.innlegg.faglig-tekst | — |
| AP4 | `.innlegg` | `recap.publish`, `recap.edit`, `recap.withdraw`, `recap.preview`; bare vert (do/catch-tester for gjest og fremmed). Skjelettfabrikk for vert- og gjesteflaten som er kanonisk byte-lik `skeleton/vert-innlegg` og `skeleton/gjest-innlegg` (uten meny-knappen, punkt 2) | test.innlegg.utkast-til-publisert, fabrikk-lik-fikstur | flatene i §3 |
| AP5 | `.omtale` | `recap.mention.add/ask/remove`, `recap.mention.yes/no/change`. Den som nevnes må være deltaker i arrangementet i skive 1 (har identitet og kan svare innlogget); svaret lagres med hvem og når. Publisering nektes mens noen ikke har sagt ja; et senere nei tar navnet og avsnittet ut og sender `recap.changed` | test.omtale.ja-foer-navn | omtale-flaten |
| AP6 | `.innlegg.naar-gjesten` | Ny rad `eventPinnedRows` øverst i arrangementsblokken i Samtaler, fylt fra cellens publiserte tilstand; knapp «Les innlegget» åpner gjesteflaten. Bare deltakere (`isParticipant`) får raden. Oppgradering av innebygd Samtaler-konfigurasjon med ny digest og fikstur (samme vei som HD-0603) | test.innlegg.mottakere, `SamtalerBuiltInConfigurationUpgradeTests` | kort i kanalen |
| AP7 | pakkeformål (Butler, docs, status) | `BUTLER_ACCESS.md` (én inngang per flate, i hodet som i bildene), docs i samme endring, stagingprøve `HAVEN-Deploy/_handoff/ETTERINNLEGG-20261212/etterinnlegg-staging.cjs`, bilder mot referansen | test.gui.parity, test.gui.load-time, test.docs-updated | ACCEPT.md |

Avgrensning i AP5: en person som nevnes og ikke er deltaker (ingen konto) kan ikke spørres i skive 1. Verten får da beskjeden «kan ikke spørres ennå» og må skrive uten navn. Ja via lenke for en uten konto kommer med skive 2, der samme mekanisme trengs for opptak.

## Akseptsteg på staging (syntetisk testpar; brukerens vanlige inngang)

Vert A og gjest B er i et arrangement laget for prøven. Start: Samtaler, arrangementskanalen.
1. A åpner «Innlegg etter arrangementet» fra kanalen; flaten viser tomt utkast.
2. A legger inn to retter og én drikke; radene står etter ny åpning.
3. A skriver faglig tekst; den står etter ny åpning.
4. A legger til B som nevnt og trykker «Spør»; «Publiser» finnes ikke.
5. B ser spørsmålet med teksten om seg og svarer ja; hos A kommer «Publiser» uten at A laster siden på nytt.
6. A publiserer; B ser kortet øverst i kanalen uten ny lasting, og «Les innlegget» viser retter, drikke og tekst.
7. B svarer nei i ettertid («Endre svaret»); navnet og avsnittet er borte hos B og hos A.
8. En tredje testbruker som ikke er deltaker får avslag på `recap.state`, og en deltaker som trykker «Slutt å vise meg» ser ikke kortet.
Bevis: skjermbilder og nettverkslogg (ingen gjentatte hentinger på timer) i RUN_DIR, lenket fra ACCEPT.md.

## Dataflyt
Se `dataflow.md`. <a id="dataflow"></a>

| Kant | Kontrakt |
|---|---|
| vertflate → celle (`recap.served.*`, `recap.summary.set`, `recap.mention.*`, `recap.publish/edit/withdraw`) | `contract/event-recap.contract.json` actions |
| celle → abonnenter (`recap.changed`) | `contract/event-recap.contract.json` flow |
| celle → kanalflate (`eventPinnedRows`) | `contract/event-recap.contract.json` projection |
| nevnt person → celle (`recap.mention.yes/no/change`) | `contract/event-recap.contract.json` actions |

## Stoppregler
- Enhver rød fokusert test lokalt: rett årsaken før køen; én gate per kandidat-SHA.
- Må en eksisterende committet test endres (utenom Samtaler-digesten i AP6): stopp og spør Kjetil.
- Krever AP6 mer enn én ny liste i arrangementsblokken, eller kolliderer den med HD-0529: stopp, skriv i KOORDINERING og si fra til Kjetil.
- Ingen prod uten Kjetils skrevne ja (punkt 6 eller eget ja).

## Neste-liste (ikke i skive 1)
«Hent fra kveldens meny»; ja via lenke for den som ikke har konto; bilder i innlegget; innlegg til gjester utenfor kanalen; utkast fra språkmodell; skive 2 opptak.
