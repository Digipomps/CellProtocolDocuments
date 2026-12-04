# G3-bilder: godkjent v2 mot faktisk

Laget 2026-12-04. Venstre side i hvert `*-side-om-side.png` er det godkjente v2-bildet (`../<navn>-v2.png`), høyre side er `<navn>-faktisk.png`.

## Slik er de faktiske bildene laget

1. Den ekte gruppecellen (`GroupEntityCell`, CellProtocol `81c6223`) er kjørt i Linux-porten (swift:6.1-noble) av testen `GroupAcceptStatesWriterTests` (CellProtocol `a6cbdfc`, branch `claude/cellbase-group-entity`; commiten legger bare til testen). Testen hoppes over uten `HAVEN_WRITE_ACCEPT_STATES=1`. Kjøring: 1 test, 0 feil, 4,7 s (`tilstander/test61-accept-states.log`).
2. Scenarioet (`tilstander/scenario.faktisk.json`): gruppa opprettes med Kjetil som eneste eier; Kjetil gir Sara Nilsen rollen Forsker i MasterHAVEN26 og godkjenner; Kjetil foreslår Petter Nielsen som eier (`owner.propose`). Tilstanden leses som Kjetil: `gruppe-forslag`. Så fyller Kjetil ut Gi rolle med settene (`K7QX-2M`, Student, MasterHAVEN26, `30.06.2027`): `gi-rolle`. Så godkjenner Kjetil Petter (policy v2), Kjetil gir Sara Student, Petter gir Ola Student og Testkonto 3 Student, og Petter trekker rollen til Testkonto 3 (`role.revoke`) og godkjenner: `gruppe-eier-fylt`.
3. Tidene er testklokkas (start 2026-12-02 12:00 UTC), ikke datoene i v2-bildene. Passkey er testens stub-verifikator.
4. Tilstanden er dumpet som JSON (`tilstander/*.faktisk.json`) og rendret med de godkjente v2-skjelettene via `../../skeleton/render-files.js` (versjon `faktisk`), CellScaffold `a4624f42` (rendreren er uendret fra `766a742c`, `git diff --stat` tom for de tre filene), samme bredder (1280 og 390), høyde 900 og deviceScaleFactor 2.
5. Cellens egne skjeletter (`skeleton-owner.faktisk.json`, `skeleton-new-role.faktisk.json`) er byte-like med `skeleton/gruppe.v2.json` og `skeleton/gi-rolle.v2.json` (`cmp`). Forskjellene under kommer derfor bare fra tilstanden cellen lager.
6. `sjekk.v2.json` er kjørt mot den faktiske teksten med `verktoy/check-text.js` (samler alle feil, `render-files.js` stopper ved første). Resultat i `tilstander/sjekk-v2-mot-faktisk.json`. `render-files.js` sin bredde-sjekk gikk gjennom, men den måler bare nedtrekkslister og felt, ikke vanlig tekst.

## Mine roller (min-rolle-gyldig, min-rolle-trukket): ikke laget

Cellen har ingen flate for Mine roller og ingen tilstand under `myRole.*` (`grep myRole` i CellBase gir null treff). Det nærmeste er nøkkelen `credentials.mine`, som gir rå bevis (id, credentialJSON, revoked) og ingen tekst. Den er dumpet i `tilstander/credentials-mine.faktisk.json`: Sara Nilsen får 2 bevis, begge `revoked: false`; Testkonto 3 får 1 bevis, `revoked: true`. Det finnes ingen faktisk tilstand å rendre min-rolle-skjelettet med, så ingen bilder er laget, og ingen er laget med oppdiktet tekst.

## Forskjeller per bilde

### gruppe-forslag-laptop og gruppe-forslag-iphone

Likt: overskrift, beskrivelse, testnøkkel-teksten, «Venter på godkjenning», kravlinja «Krever alle eiere, det er bare deg nå. Ingen har godkjent ennå.», knappene, Eiere med Kjetil alene, eierskapsavtalen med to rader og samme krav, malvalget «Én eier gir roller, alle endrer policy», teksten under malvalget, «1 aktiv», Forsker-raden med «gitt av Kjetil».

Ulikt:
- Tittel på forslaget: v2 «Legg til Petter Nielsen som eier (policy v2)», faktisk «Endre policy (v2)».
- Sammendrag: v2 «Sammendraget hvelvet har laget, vist på norsk: Petter Nielsen (identitet …7c41) får rollen «Eier» fra i dag. Policy v1 blir v2. Ref. 7f3a·c2.» Faktisk «Policy v1 blir v2. Petter Nielsen får rollen «Eier». Endrer hvem som bestemmer: Endre policy eller eiere. Ref. ccab·37.» Innledningen «Sammendraget hvelvet har laget, vist på norsk:», identitetssuffikset og «fra i dag» mangler; setningen «Endrer hvem som bestemmer: …» er ny. Fingeravtrykket er et ekte, ikke det oppdiktede.
- Utløpsdato: 25.11.2026 mot 09.12.2026 (sju dager fra testklokka).
- Datoer: «Policy v1 · siden 18.11.2026» og «eier siden 18.11» mot «01.12.2026» og «01.12». Gruppa ble opprettet 02.12 12:00 UTC på testklokka; hvorfor policyen sier 01.12, er uten bevis (trolig datoen i testdefinisjonen).
- Utstedte roller: v2 viser navnet «Sara Nilsen», faktisk viser `did:key:z6MktQQa3BHrnHtDYkj82p16WiVQ2HHE5mrM8zV5SL2ipHLJ`. På iPhone er did-en bredere enn kortet og kuttes til høyre («…WiVQ2» synlig).
- Journal: v2 har tre korte rader («Gruppa opprettet med policy v1 (Kjetil eneste eier)», «Rollen «Forsker» gitt til Sara Nilsen, godkjent av Kjetil», «Forslag: Petter Nielsen som eier»). Faktisk har fem rader: «Tom statusliste ved opprettelsen.», så tre rader for samme rolle (hvelvets sammendrag, «Forslag: …», «Godkjent av Kjetil: …»), hver med «Informasjonssystemer (Ifi, UiO) gir rollen «Forsker» til identitet …pHLJ i kullet MasterHAVEN26, gyldig til 30.06.2027.», og «Forslag: Policy v1 blir v2. …». Mottakeren er «identitet …pHLJ», ikke navnet. Ingen rad sier at gruppa ble opprettet med policy v1.
- Journalen er nyeste sist i begge; tidskolonnen brytes på to linjer når teksten er lang, også på laptop.
- sjekk.v2: mangler «Policy v1 blir v2. Ref. 7f3a·c2.» og «Rollen «Forsker» gitt». Ingen forbudt tekst funnet.

### gruppe-eier-fylt-laptop og gruppe-eier-fylt-iphone

Likt: Eiere med Kjetil og Petter Nielsen, «Policy v2», eierskapsavtalen, malvalget, «3 aktive, 1 trukket», fire rader i Utstedte roller med Trekk tilbake på de tre aktive og ikke på den trukne, detaljlinjene «Rolle · MasterHAVEN26 · gyldig til 30.06.2027 · gitt av …».

Ulikt:
- Innehaver vises som `did:key:…` i alle fire rader i stedet for Sara Nilsen, Sara Nilsen, Ola Student, Testkonto 3. På iPhone kuttes alle fire did-ene til høyre.
- Rekkefølge: v2 eldste først (Sara Forsker, Sara Student, Ola, Testkonto 3). Faktisk: Ola (…jBoF), Sara Student, Sara Forsker, og den trukne sist.
- «gitt av Petter» i v2 er «gitt av Petter Nielsen» i faktisk (fullt visningsnavn).
- Trukket rad: v2 status «trukket 19.11» og detalj «Student · MasterHAVEN26 · trukket av Petter». Faktisk status «trukket» uten dato, og detalj «Student · MasterHAVEN26 · gitt av Petter Nielsen»: hvem som trakk og når, vises ikke. Statusfargen er grønn i begge (kjent fra v1-erklæringen).
- Datoer: «siden 19.11.2026», «eier siden 18.11», «eier siden 19.11» mot «02.12.2026», «01.12», «02.12». Policy v2 ble godkjent 03.12 08:11 UTC på testklokka, men flaten sier «siden 02.12.2026» og Petter «eier siden 02.12»; årsaken er uten bevis.
- Journal: v2 tre rader. Faktisk 19 rader, hele historien fra opprettelsen, med tre rader per hendelse (sammendrag, «Forslag:», «Godkjent av …:»). Ingen rad sier «Rollen «Student» trukket for Testkonto 3»; faktisk sier «Informasjonssystemer (Ifi, UiO) trekker tilbake 1 rolle(r): «Student» for identitet …JCW6. Statusliste nr. 2.» «rolle(r)» står på skjermen. Policy-raden er «Policy v1 blir v2. Petter Nielsen får rollen «Eier». Endrer hvem som bestemmer: Endre policy eller eiere.», ikke «Policy v2: Petter Nielsen får rollen «Eier», godkjent av Kjetil» (godkjenneren står i egen rad).
- Høyde: laptop 3438 px mot 2158, iPhone 4448 mot 2528, nesten bare på grunn av journalen.
- sjekk.v2: mangler «trukket 19.11» og «Rollen «Student» trukket». Ingen forbudt tekst funnet.

### gi-rolle-laptop og gi-rolle-iphone

Likt: tittel, feltene med K7QX-2M, Student, MasterHAVEN26 og 30.06.2027, overskriften «Dette signerer gruppa, vist på norsk», regellinja «Gi eller trekke rolle: én eier er nok. Du godkjenner med passkey, og hvelvet signerer.», knappene. Ingen id vises. Ingen tekst kuttet.

Ulikt:
- Mottakerlinja: v2 «Ola Student (identitet …19ae), har akseptert invitasjonen», faktisk «Ola Student (identitet …0002)». «har akseptert invitasjonen» mangler. Suffikset er testidentitetens.
- Forhåndsvisning: v2 «Informasjonssystemer bekrefter at Ola Student har rollen «Student» … Beviset kan trekkes tilbake. Ref. 2b9e·41.» Faktisk «Informasjonssystemer (Ifi, UiO) bekrefter at Ola Student (identitet …0002) har rollen «Student» … Beviset kan trekkes tilbake.» Gruppenavnet har «(Ifi, UiO)», mottakeren har identitetssuffiks, og fingeravtrykket «Ref. …» mangler (tilstanden har intet fingeravtrykk-felt for utkastet).
- iPhone-bildet er 1312 px høyt mot 1344, fordi mottakerlinja er én linje kortere.
- sjekk.v2: mangler «Ref. 2b9e·41.» Ingen forbudt tekst funnet.

## Filer

- `<navn>-faktisk.png` og `<navn>-side-om-side.png` for gruppe-forslag, gruppe-eier-fylt og gi-rolle, laptop og iphone (12 filer).
- `tilstander/`: dumpet tilstand, scenario, credentials.mine, cellens skjeletter, sjekkresultat og testlogg.
- `verktoy/check-text.js` (sjekk mot `sjekk.v2.json`) og `verktoy/sbs.py` (side om side med Pillow).
