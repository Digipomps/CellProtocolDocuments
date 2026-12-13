# PLAN — bokprosjekt-deltakercelle

G2 godkjent 2026-12-13 18:55Z (Kjetil: «1. ja 2. ja 3. ja 4. ja 5. ja - men prod invitasjoner må gå fra prod. 6. ja 7. ja»).

G1 godkjent 2026-12-12, G1-GUI godkjent 2026-12-13 (16 bilder v1). hd: HD-0675.
Kilde for kodefakta: CellScaffold `origin/main` f31b109be (12.12), CellProtocol `origin/main`. Lest 2026-12-13.

## Valg denne planen gjør (G2 godkjenner dem)

| # | Valg | Anbefaling | Grunn (kilde) |
|---|---|---|---|
| V1 | Hvor koden bor | CellScaffold, to nye celler: `cell:///ParticipantRegister` (admin, eid av kjetil2) og `cell:///ProjectRoom` (medlemsflate). Generiske navn, slik at et masterkull blir en ny instans (§6 spm. 5). | Analyserom, RichDocument, Samtaler og relasjonsposter ligger alle i CellScaffold. |
| V2 | Hvor registeret lagres | I kjetil2s egen entitet som `relations.records.<relationID>` (`EntityRelationRecordV1`, opphav `file-import`, `batchID`, kontekst «Bokprosjekt: Innovasjonsledelse»). Selve regnearket lagres ikke; bare tilordnede kolonner. | Samme adresse som `ConferenceEntityRelationBridge.syncSelfRelationRecord` bruker. |
| V3 | Lese xlsx | CSV med egen leser; xlsx gjennom `ZIPFoundation` (første ark, delte strenger, ingen formler). | ZIPFoundation er alt godkjent for argumentkart runde 2 (G1 18.11), men er ikke i CellScaffold `Package.swift` ennå. DocumentTools leser ikke xlsx. |
| V4 | Hvordan invitasjonen når fram | Personlig lenke per deltaker, bygget på dagens `prepareExternalCollaborationInvite` (token-hash, formål, avslå, tilbakekall). kjetil2 sender selv: «Kopier invitasjon», `mailto:` med ferdig tekst, eller CSV med lenkene. **Ingen e-postutsending fra HAVEN i denne skiven.** | CellScaffold har ingen e-postleverandør (søk etter smtp/mail-sender: 0 treff). |
| V5 | Levetid for lenken | Utvid fra maks 7 døgn til maks 30 døgn for prosjektinvitasjoner. | `invitationLifetime` avviser over 7 døgn i dag; deltakere i et bokprosjekt svarer ikke alltid innen en uke. |
| V6 | Grupper | Medlemsliste i `ProjectRoom`; en gruppe er en Samtaler-tråd med valgte deltakere. Gruppeentiteten (CP-gren `claude/cellbase-group-entity`, umerget) brukes ikke. | Den umergede grenen ville gjort skiven avhengig av en CellProtocol-release. |
| V7 | Logg | Hver handling i rommet blir `EntityRelationInteractionEvent` på relasjonsposten (type, tid, referanse), via `EntityRelationRecord.applying(_:chronicleRef:)`. Ikke innhold (§6 spm. 2). | Finnes i CellBase main. |
| V8 | Modelltak | Teller i `ProjectRoom` per medlem per måned (10). Analyse og skrivehjelp som startes fra rommet spør telleren før AIGateway-kallet. DiMy betaler. | PR #501/#527 er draft; å vente på dem ville stoppe skiven. Kan byttes til felles port senere. |

## Arbeidspakker (1:1 mot bladformål)

| WP | Bladformål | Hva | Test (§5) | Utfører |
|---|---|---|---|---|
| WP0 | — | Grunnlinje: bygg og testtall på CellScaffold main gjennom Deploy-køen | test.build, test.regression | Claude |
| WP1 | register.import | `ParticipantRegisterCell`: opplasting (FileUpload), CSV- og xlsx-leser, kolonnetilordning, forhåndsvisning (nye, like, feil), bekreft → relasjonsposter. Adminflate etter bildene `admin-deltakere-*`. | test.bok.import-preview, test.bok.import-count | Codex (ren Swift med syntetiske fixtures) |
| WP2 | register.privacy | Lagring bare i kjetil2s entitet; forkastede kolonner skrives aldri; slett person, slett import; markørtest mot logg, flow og repo. | test.bok.no-leak, test.bok.delete | Codex |
| WP3 | register.inform | Informasjonstekst (art. 14) i invitasjonen; «Aldri» sletter posten og legger e-posthash i sperreliste. | test.bok.inform-text, test.bok.never-deletes | Claude |
| WP4 | invite | Registerflate (`admin-register`): velg, inviter, status sendt/åpnet/ja/ikke nå/aldri; lenker via V4/V5; kopier, mailto, CSV. | test.bok.invite-batch | Claude |
| WP5 | invite.join | Ny bruker: lenke → passkey → medlem i `ProjectRoom`; relasjonsposten får identitetens uuid. | test.bok.join-staging | Claude |
| WP6 | room | `ProjectRoomCell` og skeleton etter `rommet-*`; Butler-knapp; tre veier inn. | test.bok.room-ways-in, test.skeleton.purpose-actions-reachable, test.gui.butler-access | Claude |
| WP7 | room.analysis | «Åpne analysen» åpner `TextAnalysisRoom` med rommets id som kontekst; bare medlemmer får tilgang. | test.bok.analysis-opens | Claude |
| WP8 | room.writing | «Åpne dokumentene» viser prosjektets `RichDocument`-er; nye dokumenter deles med medlemmene. | test.bok.writing-opens | Claude |
| WP9 | room.chat | «Hele bokprosjektet» opprettes ved første medlem; «Ny gruppe» etter `samtaler-ny-gruppe-*`; grupper fra kolonnen «Kapittel» ved import. Negativ test: ikke-medlem ser ikke gruppen. | test.bok.chat-groups | Claude |
| WP10 | log | Hendelser for bli med, åpne verktøy, kommentere, melding, analyse; `logg-admin` og «Min logg». | test.bok.log-events, test.bok.log-own-view | Claude |
| WP11 | model-access | Teller 10 per måned (V8), vist i rommet; kjøring 11 nektes med forklaring. | test.bok.quota | Claude |
| WP12 | root | Aksept på staging med syntetisk regneark (40 rader) og det syntetiske testparet; ACCEPT.md side om side med bildene; G3. | §3 rad 7 | Claude + Deploy |

Rekkefølge: WP0 → WP1–WP2 (Codex) parallelt med WP6 (Claude) → WP3–WP5 → WP7–WP11 → WP12.
Codex-delen går som hd-jobb i køen (MCP-broen til Codex var nede 11.12). Xcode brukes for Binding-paritet i WP12, ikke til egen kode.

## Overlapp med annet arbeid

- `PersonalCopilotCloudStore.swift` (Samtaler, invitasjonslenker) endres også av CS PR #557, #558 og #495. WP4, WP5 og WP9 rører samme fil. Plan: bygg oppå main etter at #557/#558 er inne, eller legg ny kode i egne filer (`extension`) for å holde konflikter små.
- `Package.swift` endres av #495 og #527. WP1 legger til ZIPFoundation.
- Chat-cellen (HD-0529) står på staging; WP9 bygger på Samtaler slik den er på main, og tilpasses hvis chat-cellen kommer i prod først.

## Levering

Én CellScaffold-gren `pdd/bokprosjekt-deltakercelle` fra main, ingen PR før hele skiven er grønn lokalt (ingen Actions-minutter). Bygg og fokuserte tester lokalt på `/Volumes/HavenBygg` etter unntakene 05.12; full gate, image og staging gjennom Deploy-køen.

## Det som krever ditt ja (alle samlet her) — besvart 13.12: ja til alle sju

1. **Start nå, selv om andre CellScaffold-skiver er i flyt** (regel C). Chat-cellen er på staging; andre tråder har CS-arbeid som ikke er det.
2. **Ny avhengighet ZIPFoundation i CellScaffold** (V3). Alternativ: bare CSV i denne skiven.
3. **Lenkelevetid opp til 30 døgn** for prosjektinvitasjoner (V5).
4. **Ingen e-postutsending**: du sender invitasjonene selv fra lenkene (V4).
5. **Staging og det syntetiske testparet** for akseptprøven (regel E). *Vilkår fra Kjetil: invitasjoner til ekte deltakere går bare fra prod.*
6. **Betinget prod-tillatelse** (regel D), hvis du vil: «prod når akseptsteg 1–7 er grønne på staging for SHA-en som står i ACCEPT.md».
7. **DiMy betaler modellhjelp** for bokprosjektet med tak 10 per medlem per måned (som for kjernegruppa 18.11). Modellstatus i dag: valgt ikke bestemt · DiMy-nøkkel: ikke bekreftet i prod · siste vellykkede kall: ikke målt.

## Dataflyt (kort)

Se `dataflow.md`. Kontrakter i `contract/`.

## Regnearket (lest 13.12, bare struktur)

Kjetil la ved deltakerlista i tråden. Filen ligger i Claude-opplastingsmappen på Macen og kopieres ikke inn i noe repo. Lest: overskrifter, antall og gruppeverdier, ingen navn eller adresser i dette dokumentet.

- Ark: «Deltakerliste» (data) og «Ark1» (én løs rad uten overskrift). Importen leser første ark og varsler om andre ark med innhold.
- 186 rader. Overskrifter: Navn, Oppgave i nettverket, Firma, stilling, Nr, Gruppe, Epost, Telefon, Bosted/jobb.
- E-post: 184 utfylt, 0 duplikater, 1 ugyldig. To rader uten e-post kan ikke inviteres og vises som feilrader.
- Gruppe: 11 verdier (KI og tillit, KI, 65+, Innov.politikk og virkemidler, Medici 1, Medici 2, Krise 1, Krise 2, Kultur, Trend og Kreativ destruksjon, Bærekraft), 8 tomme. Blir Samtaler-grupper ved import (WP9), i tillegg til «Hele bokprosjektet».
- Oppgave i nettverket: 47 utfylt (forfatter, nestleder, gruppeledere, redaktør m.fl.), skrivemåte varierer («Forfatter»/«forfatter»).

Standard tilordning (kan endres på adminflaten): Navn → navn, Epost → e-post, Oppgave i nettverket → rolle, Gruppe → gruppe. Firma og stilling: valgfrie, av som standard. Telefon, Nr og Bosted/jobb: forkastes (minimering, §1 register.privacy).

Syntetiske fixtures for testene speiler denne strukturen (samme overskrifter, 186 rader, 11 grupper, 2 uten e-post, 1 ugyldig, et ekstra ark), med oppdiktede verdier.
