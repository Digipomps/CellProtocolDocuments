# G3-bilder: godkjent v2 mot faktisk

Laget 2026-12-04, laget på nytt samme dag etter rettingene og igjen etter gjennomgangen av dem (CellProtocol `4b8d851`) (#g3-rettinger i `../../TESTRESULT.md`). Venstre side i hvert `*-side-om-side.png` er det godkjente v2-bildet (`../<navn>-v2.png`), høyre side er `<navn>-faktisk.png`.

## Slik er de faktiske bildene laget

1. Den ekte gruppecellen (`GroupEntityCell`, CellProtocol `4b8d851`, branch `claude/cellbase-group-entity`) er kjørt i Linux-porten (swift:6.1-noble) av testen `GroupAcceptStatesWriterTests`. Testen hoppes over uten `HAVEN_WRITE_ACCEPT_STATES=1`. Kjøring: `tilstander/test61-accept-states.log`.
2. Scenarioet (`tilstander/scenario.faktisk.json`): gruppa opprettes med Kjetil som eneste eier; Kjetil gir Sara Nilsen rollen Forsker i MasterHAVEN26 og godkjenner; Kjetil foreslår Petter Nielsen som eier (`owner.propose`). Tilstanden leses som Kjetil: `gruppe-forslag`. Så fyller Kjetil ut Gi rolle med settene (`K7QX-2M`, Student, MasterHAVEN26, `30.06.2027`); testens mottakeroppslag sier at `K7QX-2M` er Ola Student og at invitasjonen er akseptert: `gi-rolle`. Så godkjenner Kjetil Petter (policy v2), Kjetil gir Sara Student, Petter gir Ola Student og Testkonto 3 Student, og Petter trekker rollen til Testkonto 3 (`role.revoke`) og godkjenner: `gruppe-eier-fylt`. Til slutt leses `credentials.mine` som Sara (`min-rolle-gyldig`) og som Testkonto 3 (`min-rolle-trukket`).
3. Tidene er testklokkas (start 2026-12-02 12:00 UTC, Oslo-tid på skjermen), ikke datoene i v2-bildene. Passkey er testens stub-verifikator.
4. Tilstanden er dumpet som JSON (`tilstander/*.faktisk.json`) og rendret med de godkjente v2-skjelettene via `../../skeleton/render-files.js` (versjon `faktisk`), CellScaffold `5e172462` (rendreren er uendret fra `766a742c`), samme bredder (1280 og 390), høyde 900 og deviceScaleFactor 2. Mine roller er rendret med `skeleton/min-rolle.v2.json` og tilstanden under `myRole` i `tilstander/min-rolle-tilstander.faktisk.json`.
5. Cellens egne skjeletter (`skeleton-owner.faktisk.json`, `skeleton-new-role.faktisk.json`) er byte-like med `skeleton/gruppe.v2.json` og `skeleton/gi-rolle.v2.json` (`cmp`). Forskjellene under kommer derfor bare fra tilstanden cellen lager.
6. `render-files.js` stopper nå også når en synlig tekstnode går utenfor boksen til et element den ligger i, blir klippet av et element med `overflow`/ellipsis, eller går forbi sidekanten (ord for ord, så et mellomrom på linjeslutt teller ikke). Alle 10 faktiske bilder og alle 10 v2-bilder går gjennom. Den varsler også (uten å stoppe) når et tidspunkt brytes over to linjer på laptop: `gruppe-eier-fylt-laptop-faktisk.png`, «03.12 09:11» i policy-raden; ingen v2-bilder. Kontroll: v2-tilstanden med `Sara Nilsen` byttet ut med en `did:key` stopper på `gruppe-forslag-iphone` («past the page edge (583 > 390 px)»).
7. `sjekk.v2.json` er kjørt mot den faktiske teksten med `verktoy/check-text.js`. Resultat i `tilstander/sjekk-v2-mot-faktisk.json`: min-rolle gyldig og trukket er ok; tre krav mangler, alle merket «trenger ditt ja» (under). Ingen forbudt tekst funnet.

## Forskjeller per bilde

### gruppe-forslag-laptop og gruppe-forslag-iphone

Likt med v2 nå: tittelen «Legg til Petter Nielsen som eier (policy v2)», innledningen «Sammendraget hvelvet har laget, vist på norsk:», «Petter Nielsen (identitet …V7JA) får rollen «Eier» fra i dag. Policy v1 blir v2.», «Sara Nilsen» som innehaver (ingen did), journalen med «Gruppa opprettet med policy v1 (Kjetil eneste eier)» og «Rollen «Forsker» gitt til Sara Nilsen, godkjent av Kjetil». Ingen tekst kuttet.

Ulikt:
- Sammendraget har i tillegg «Endrer hvem som bestemmer: Endre policy eller eiere.» (trenger ditt ja).
- Fingeravtrykk «Ref. ccab·37.» mot det oppdiktede «Ref. 7f3a·c2.»; identitetssuffiks «…V7JA» mot «…7c41» (testidentitet; suffikset er nå de fire siste tegnene i nøkkelens `did:key`, det samme overalt).
- Journalens siste rad: «Forslag: Legg til Petter Nielsen som eier (policy v2)» mot v2 «Forslag: Petter Nielsen som eier». Raden bruker forslagets tittel.
- Datoer fra testklokka: «Policy v1 · siden 01.12.2026», «eier siden 01.12», utløp 09.12.2026. 01.12 er riktig: policy v1 gjelder fra definisjonens `sealedAt` (2026-12-01T00:00Z, 01:00 i Oslo), og opprettelsesraden i journalen har samme tid.
- Journalen: tidskolonnen brytes på to linjer på iPhone, som i v2.
- sjekk.v2: mangler «Policy v1 blir v2. Ref. 7f3a·c2.» (setningen over står mellom, og fingeravtrykket er ekte).

### gruppe-eier-fylt-laptop og gruppe-eier-fylt-iphone

Likt med v2 nå: innehaverne Sara Nilsen, Sara Nilsen, Ola Student, Testkonto 3 i den rekkefølgen (eldste først); trukket rad «trukket 03.12» og «Student · MasterHAVEN26 · trukket av Petter Nielsen»; journalen har én rad per vedtak (sju rader), med «Rollen «Student» trukket for Testkonto 3, godkjent av Petter Nielsen». «rolle(r)» står ikke lenger noe sted. Ingen tekst kuttet.

Ulikt:
- «Petter Nielsen» mot «Petter» (fullt visningsnavn) i «gitt av», «trukket av» og journalen.
- Policy-raden i journalen: «Policy v2: Petter Nielsen får rollen «Eier». Endrer hvem som bestemmer: Endre policy eller eiere. Godkjent av Kjetil.» mot v2 «Policy v2: Petter Nielsen får rollen «Eier», godkjent av Kjetil».
- Journalen viser hele historien (sju rader); v2 viser tre.
- Datoer: «Policy v2 · siden 03.12.2026» og Petter «eier siden 03.12», dagen policy v2 ble signert på testklokka (før: 02.12, dagen forslaget ble laget, en feil som er rettet). «trukket 03.12» mot «trukket 19.11».
- Statusfargen for «trukket» er grønn i begge (kjent fra v1-erklæringen).
- Laptop: tidspunktet i policy-raden brytes på to linjer («03.12» / «09:11»), og tekstkolonnen i den raden starter et annet sted enn i de andre radene; i v2 brytes aldri et tidspunkt på laptop (trenger ditt ja: skjelettendring).
- sjekk.v2: mangler «trukket 19.11» (testklokka).

### gi-rolle-laptop og gi-rolle-iphone

Likt med v2 nå: «Ola Student (identitet …VDdu), har akseptert invitasjonen», forhåndsvisningen «Informasjonssystemer bekrefter at Ola Student har rollen «Student» i kullet MasterHAVEN26, gyldig til 30.06.2027. Beviset kan trekkes tilbake. Ref. d60c·ca.» Fingeravtrykket er av sammendraget som blir signert; det skifter fra kjøring til kjøring fordi testens bevis-id er tilfeldig. Ingen tekst kuttet.

Ulikt:
- Suffiks «…VDdu» mot «…19ae» og «Ref. d60c·ca.» mot «Ref. 2b9e·41.» (testidentitet, ekte fingeravtrykk).
- sjekk.v2: mangler «Ref. 2b9e·41.».

### min-rolle-gyldig og min-rolle-trukket (laptop og iphone)

Oppdatert 2026-12-05 (punkt 9 og 10). Tilstanden kommer fra medlemskapscellens nøkkel `state` (CP `GroupMembershipCell`), lest som innehaveren selv gjennom en Agreement og bundet med navnet `myRole`. Den er lik `state` i gruppecellens `credentials.mine` (skrivertesten sjekker det). Skjelettet er det CellBase bygger for flaten (`GroupSurfaceConfiguration.make(.myRoles, for:)`, byte-likt med `skeleton/min-rolle.v2.json`), med referansen `myRole` til medlemskapscellen.

Likt med v2: «Forsker» og «Student», «gyldig», «Utstedt av Informasjonssystemer, godkjent av Kjetil», «Kull MasterHAVEN26 · gyldig til 30.06.2027»; trukket: «Utstedt av Informasjonssystemer, trukket av Petter Nielsen», «Kull MasterHAVEN26 · var gyldig til 30.06.2027», overskriften «Rollen er trukket tilbake» og merknaden «Informasjonssystemer trakk rollen «Student» dd.mm.åååå. Celler som krevde den, slipper deg ikke inn lenger. Spør en av eierne hvis dette er feil.» Ingen tekst kuttet.

Ulikt:
- Linja «Brukes av: …» / «Var brukt av: …» mangler: ingen kilde vet hvilke celler som bruker en rolle, og ingen tekst er diktet opp (anbefaling 2).
- Datoene er testklokkas (03.12 mot 19.11).
- Venstre side (godkjent v2-bilde) viser fortsatt «(Ifi, UiO)» i utstedernavnet; Kjetil har sagt nei til det (anbefaling 7).

## Filer

- `<navn>-faktisk.png` og `<navn>-side-om-side.png` for gruppe-forslag, gruppe-eier-fylt, gi-rolle, min-rolle-gyldig og min-rolle-trukket, laptop og iphone (20 filer).
- `tilstander/`: dumpet tilstand, scenario, credentials.mine, cellens skjeletter, sjekkresultat og testlogg.
- `verktoy/check-text.js` (sjekk mot `sjekk.v2.json`) og `verktoy/sbs.py` (side om side med Pillow; tredje argument er etiketten over høyre side).

8. 2026-12-04 etter Kjetils «ja til anbefalingene» (12:16Z): `sjekk.v2.json` godtar ekte fingeravtrykk (`Ref. xxxx·xx.`), datoer fra testklokka (`trukket dd.mm`) og setningen «Endrer hvem som bestemmer …» mellom «Policy v1 blir v2.» og «Ref.» (nytt felt `mustRegex` i `render-files.js` og `verktoy/check-text.js`). Kjørt på nytt mot den faktiske teksten: alle 10 tilstander og bredder uten feil (`tilstander/sjekk-v2-mot-faktisk.json`). v2-bildene går fortsatt gjennom (rendret til en midlertidig mappe, ikke overskrevet).

9. 2026-12-05 etter Kjetils «Gjør alle anbefalingene. G3 godkjent» (01:48Z): alle 10 faktiske bilder og alle side-om-side-bilder er laget på nytt fra CellProtocol `89295cb` (= `594c229` med skrivertesten endret; `138e851` har skjelettendringene, `594c229` utstedernavnet uten «(Ifi, UiO)»).
   - Skriveren (`GroupAcceptStatesWriterTests`) leser nå Mine roller fra medlemskapscellens nøkkel `state` under en Agreement, som innehaveren (navnet `myRole`), og sjekker at svaret er likt `state` i `credentials.mine`. Mottakeren i Gi rolle er en HAVEN-identitets id (`3B7E52C4-…19AE`) uten svar om invitasjon, som CellScaffolds eneste kilde. Kjøring: `tilstander/test61-accept-states.log` (1 test, 0 feil); Swift 6.4 bygger og kjører klassen (`/home/user/cpwt/ge-gate/test64-accept-writer-1205.log`, 25 tester, 1 hoppet over, 0 feil).
   - Cellens egne skjeletter er byte-like med CP-fixturene `gruppe.v2.json` og `gi-rolle.v2.json` (`cmp`). `skeleton/gruppe.v2.json`, `gi-rolle.v2.json` og `min-rolle.v2.json` i denne mappa er kopiert fra CP-fixturene: ventende forslag er en liste med ett kort per forslag (overskriften bare i det første, feltet `first`), plukkerne har `selectionActionKeypath`, tidspunktet i journalen har `width: 84` og `lineLimit: 1`, og «Brukes av» vises bare når `usedBy` finnes. `skeleton/gruppe-tilstander.v2.json` har fått `first: true` på forslaget, så v2-tilstanden rendres som før. v2-PNG-ene er ikke overskrevet; venstre side er fortsatt de godkjente bildene.
   - `render-files.js` ga ingen «warn» om tidspunkt som brytes på laptop. Journalens tidskolonne er jevn på laptop og iPhone.
   - `render-files.js` stopper på `gi-rolle-iphone` (både v2-tilstanden og den faktiske): «3B7E52C4-8D21-4F6A-9C30-5A1E7D2F19AE» (343 > 304 px) får ikke plass i mottakerfeltet ved 390 px. Bildet er laget (skjermbildet tas før sjekken), og feltet ruller, men sjekken teller det som kuttet. Ikke rettet; ny merknad i ACCEPT.md avsnitt 9.
   - `sjekk.v2.json` mot den faktiske teksten (`verktoy/check-text.js`): alle 10 tilstander og bredder uten feil (`tilstander/sjekk-v2-mot-faktisk.json`), også de nye kravene (ingen «(Ifi, UiO)» i navnet, ingen «invitasjonskode» eller «har akseptert invitasjonen»).
   - Forskjeller som står igjen mot v2: testklokkas datoer, ekte fingeravtrykk og testidentitetenes suffiks (Ola «…jaT6» mot «…19ae»), fullt navn «Petter Nielsen», journalen med hele historien, setningen om kvorum, ingen «Brukes av»-linje (ingen kilde), og at venstre side (godkjent v2) fortsatt viser «(Ifi, UiO)» i tittelen og «K7QX-2M» / «har akseptert invitasjonen», som Kjetil nå har sagt nei til.

10. 2026-12-05, etter gjennomgangen av rettingene (ACCEPT.md avsnitt 9, «Gjennomgangen av rettingene»): alle 10 faktiske bilder og side-om-side-bildene er laget på nytt fra CellProtocol `3b87710`. Kjøring: `tilstander/test61-accept-states.log` (1 test, 0 feil, Swift 6.1).
   - Gi rolle: skrivertesten slår opp Ola med Olas egen identitets-id (`00000000-0000-0000-0000-000000000002` i testen), så feltet og linja under gjelder samme identitet. Suffikset i linja («…Jddy» i denne kjøringen) er de fire siste tegnene i Olas `did:key`, ikke i id-en; testnøklene lages på nytt i hver kjøring, så suffikset og fingeravtrykket («Ref. 6688·01.») skifter fra kjøring til kjøring.
   - Mine roller: skjelettet er det CellBase bygger (`GroupSurfaceConfiguration.make(.myRoles, for:)`, `tilstander/skeleton-my-roles.faktisk.json`, byte-likt med `skeleton/min-rolle.v2.json`). Merknaden om trukket rolle er raden i `myRole.state.revokedNotes`, ikke lenger et rotvilkår; bildene er piksel for piksel som i punkt 9. `skeleton/min-rolle-tilstander.v2.json` har fått `revokedNotes`, og v2-tilstanden rendres som før.
   - `render-files.js` stopper fortsatt på `gi-rolle-iphone`: id-en (36 tegn) får ikke plass i feltet ved 390 px (353 > 304 px). Bildet er laget; merknaden i ACCEPT.md avsnitt 9 gjelder fortsatt.
   - `sjekk.v2.json` mot den faktiske teksten: alle 10 tilstander og bredder uten feil (`tilstander/sjekk-v2-mot-faktisk.json`).
