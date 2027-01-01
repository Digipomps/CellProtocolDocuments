# PLAN: «Dette kan HAVEN bli» (G2)

Bygger på G1 (godkjent 2027-01-01) og G1-GUI (godkjent 2027-01-01). Kode lest på CellScaffold `64f57e41` og CellProtocol `fc07424`. Ingenting er kjørt i Swift.

## Det du avgjør

1. At dette bygges, i denne rekkefølgen.
2. Om alt skal ut samlet, eller om biblioteket skal ut før Butler. Planen sier **samlet**, fordi du 2026-11-12 sa at delleveranser med utelatte deler ikke er godkjent for deploy.
3. At du er den som svarer. Ønskekanalen sender alt til din innboks i dag. Flaten lover ingen frist. En liten gruppe prøver først.

## Funnet etter G1

- **Ønskekanalen kan allerede ta med formålet.** `feedback.submit` godtar `purposeTree.nodes` med `ref`, og arbeidsoppgaven får det som bevis (`FeedbackInboxCell.hasOnlySubmissionFields`, `FeedbackHost.StudentFeedback.submission`). FORMAALSSPEC §2 sa det motsatte og er rettet. CellProtocol trenger ingen endring.
- **Butler har allerede et sted for dette.** Når noen spør etter noe som mangler, svarer Butler «Jeg finner ingen tydelig implementert flate» (`buildCapabilityRequestSuggestion`). Der kan det nærmeste uløste formålet vises. Rutingen til løste flater røres ikke.
- **Navnet følger med i dag.** Innboksen lagrer hvem som sender, men de godkjente bildene viser det ikke i «Dette sendes». Jeg legger til linjen «Fra: deg, med navnet ditt». Det er et avvik fra bildene, og skjelettet er uendret.

## Arbeidspakker

| WP | Formål (`purpose://unsolved-purposes.`) | Hva | Utfører | Test |
|---|---|---|---|---|
| 1 | `library`, `solved-leaves` | `uloste_formaal_v0.json` inn som ressurs i `Sources/App`. Leser som bare slipper gjennom `unsolved`. En node merket `solved` må navngi en flate som finnes i katalogen | Claude | library-valid, solved-leaves |
| 2 | `browse`, `honest-state`, `not-profile` | `UnsolvedPurposesCell` på `cell:///UnsolvedPurposes`, én per identitet. Søk, tema, nivå og åpent formål holdes i minnet og lagres aldri. Tilstand som i `contract/` | Claude | honest-state, no-profile, auth-negative |
| 3 | `join` | `send`: sender `kind: wish` med formålets ref til `cell:///FeedbackInbox`. Avtalen hentes med samme vei som Meld feil, flyttet til én felles funksjon. Ved feil beholdes valgene, og nytt forsøk bruker samme `clientId`, så det ikke blir to meldinger | Claude | join-ref |
| 4 | `own-proposal` | `foresla`: sender forslaget som ønske med navn, uten ref. Kjetil avgjør om det løftes inn i biblioteket | Claude | own-proposal |
| 5 | `browse` | Flaten fra `skeleton/` inn i katalogen, og registrering i `configure.swift`. Playwright-prøve med ekte tilstand fra cellen mot de godkjente bildene | Claude | gui.parity, load-time, no-unreachable-elements |
| 6 | `quality.build-and-regression` | Bygg og Swift-tester på Macen gjennom `scripts/run_swift_bounded.sh`. Appen prøves med frosset tilstand i Binding | Codex | build, regression, purpose-actions-reachable |
| 7 | `butler-answer` | Mål først, bygg etterpå: nytt meldingssett, skrevet uten tilgang til biblioteket. Deretter svaret i Butler, med knapp til formålet | Claude, Codex kjører | butler-no-theft |
| 8 | `not-overpromise` | Alle tekster leses mot `haven-claim-review` | Claude | no-overpromise |
| 9 | `human-reply`, `to-work` | Prøve med en liten gruppe. Du svarer fra arbeidsbenken. Ett formål blir til en egen PDD | Kjetil, Claude | human-reply, to-work, browse |

WP1 til WP5 og WP8 er én PR i CellScaffold. WP7 er neste PR. WP9 kommer etter at flaten er ute for prøvegruppen.

## Tester som må være røde først

- Skriv «Jeg hjelper naboen med brev» og trykk straks «Bli med på dette»: teksten er med i meldingen. Nettleseren venter 240 ms før den sender tekst.
- Send to ganger etter et brudd: én melding i innboksen.
- Søk og bla, last cellen på nytt fra lager: ingenting om søket finnes.
- Feil identitet får verken lese eller sende.
- Flaten bruker høyst tre nivåer med lister. Web-rendereren viser ikke det fjerde.

## Butler: når jeg stopper

Svar på løste formål skal være helt uendret før og etter. Av meldinger som ikke gjelder noe i biblioteket, skal høyst 10 % få et uløst formål som svar. Klarer vi ikke det, bygger jeg ikke svaret, og du får tallene.

## Det jeg ikke gjør

- Ingen endring i Book 23. De 130 formålene blir liggende i sin egen fil til du godkjenner dem der.
- Ingen nye elementer i skjelettformatet.
- Ingen merge eller deploy uten at du sier det.
- digipomps.org kommer etter HAVEN, som egen oppgave.

## Dataflyt

Se [dataflow.md](dataflow.md) og [contract/unsolved_purposes_contract_v0.json](contract/unsolved_purposes_contract_v0.json).
