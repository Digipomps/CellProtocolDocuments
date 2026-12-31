# STATUS — hologramrom bibliotekaren

- surfaces: cell, gui, web
- tags: 3d, cell, gui, learning, web

## Porter
- G1: godkjent 2026-12-17 (Kjetil 18:30Z: «G1 og G1-GUI godkjent.»)
- G1-GUI: godkjent 2026-12-17, bilder v1 (samme melding; ønsker til neste bildeversjon står i FORMAALSSPEC iterasjon 4)
- G2: godkjent 2026-12-17 (Kjetil 19:52Z: «1. Ja til G2 2. Utlegging ja 3. testparet hos Deploy»)
- G3: venter        (akseptanse: forventning mot faktisk, alle avledede tester grønne)

Sett en port til `godkjent <dato>` kun når Kjetil har sagt det. `purpose_dev.py validate <mappe>` nekter porter uten artefakter.

## Planbytter (dato — hvorfor)
- 2026-12-17 ~21:30Z, AP9: samtalen kan ikke gå direkte fra rommet til Kallimachos. Rommet er en statisk side på librarian.haven.nexus, og Kallimachos finnes bare som en Butler-underchat (endepunkt cell:///KallimachosAdvisor) uten åpent HTTP-API. I skive 1 får rommet derfor HAVENs egen Butler-komponent (samme som Palazzo, HD-0580) med et ferdig formulert spørsmål om det som er pekt ut, og en lenke til Min Butler når panelet ikke kan åpnes. test.samtale.svar-med-kilde flyttes til skive 2. Panelet åpnes inne i rommet først når https://librarian.haven.nexus står i HAVEN_BUTLER_PANEL_ORIGINS i CellScaffold-konfigurasjonen på prod (Deploy, krever Kjetils ja).

## Logg
- 2026-12-17: opprettet. Iterasjon 1 av formålstreet, fem Blender-bilder v1, rådgivergjennomgang av Codex startet. G1 og G1-GUI spurt i prosjekttråden.
- 2026-12-17 18:30Z: G1 og G1-GUI godkjent. Valg: nett; resolverdata fra administratoren med minst mulig innsyn; tale inn, tekst ut (stemme senere); egen Blender-skill. Nye ønsker: merkelapper av/på, mer romfølelse, mer organisk, animert absorb/attach og flow som vokser fram. Romslaget går i egen tråd.
- 2026-12-17 19:52Z: G2 godkjent. Ja til utlegging på librarian.haven.nexus når AP3–AP10 er grønne lokalt (gjelder skive 1: én ny fil/mappe og én dørknapp). Rotprøven: testparet hos Deploy.
- 2026-12-17 20:30Z: utlagt https://librarian.haven.nexus/Hologramrom/ med romslaget (551e74d7) og én ny dør i huset; backup /root/hologramrom-20261217T203020Z; 17/17 tester grønne mot nettsiden (TESTRESULT.md).
- 2026-12-17 ~21:05Z: ny romslag-versjon (d004e610) lagt ut; bygg aa12ecb5; forrige mappe på verten i /root/hologramrom-*-forrige; 17/17 mot nettsiden.
- 2026-12-17 ~21:25Z: Butler-panelet feilet for Kjetil («Load failed»: opprinnelsen ikke godtatt). Knappen åpner nå Min Butler i ny fane til opprinnelsen er lagt inn; bygg ecb10a7e lagt ut, 17/17 mot nettsiden. Rollebytte venter nå på ferdig lasting (gammel rolle kunne ikke vinne).
- 2026-12-17 ~21:45Z: iterasjon 5 (Kjetil 21:18Z i romslag-tråden) skrevet inn; G1 og G1-GUI for iterasjon 5 spurt med fem bilder. Spørsmål om HAVEN_BUTLER_PANEL_ORIGINS på prod stilt.
- 2026-12-17 21:29Z: Kjetil: «G1 og G1-GUI godkjent» (iterasjon 5: forklaring, forhåndsvisning av flater, Butler i samme vindu).
- 2026-12-17 21:3xZ: Kjetil «legg den ut med en gang du kan» (G2/utlegging for iterasjon 5). Bygg 99da233f lagt ut; 4/4 nye og 17/17 gamle tester grønne mot nettsiden. AP14 venter på prod-opprinnelse.
- 2026-12-17 ~21:5xZ: iterasjon 6 (lyd) laget etter Kjetils ønske 21:32Z og lagt ut (bygg 6071fd9c, romslag 0055c602). Tester: lyd 5/5 mot nettsiden, forklaring 4/4 og funksjon 17/17 lokalt på samme bygg. Lagt ut uten egen G1 fordi lyd kan slås av og forrige mappe ligger på verten; Kjetil kan be om tilbakerulling.
- 2026-12-17 23:11Z: Kjetil «ja til at butler legger inn» → AP14 bestilt hos Deploy (KOORDINERING 23:15Z): librarian.haven.nexus i HAVEN_BUTLER_PANEL_ORIGINS på prod. Venter FRIGITT.
- 2026-12-17 23:44Z: Kjetil «ja» til at rommet vises fra haven.digipomps.org/Hologramrom/. Nginx-bestilling til Deploy (KOORDINERING 23:50Z). Bygg 0c0c2a1f utlagt på librarian (panel godkjent for haven.digipomps.org, dør hjem absolutt); 4/4 + 17/17 lokalt.
- 2026-12-18 ~12:1xZ: Kjetil 11:48Z: kontrollpanelet minimerbart (liten skjerm starter minimert, tast P), forklaringen flyttet på mobil. Bygg 0db11085 utlagt; panel 3/3 mot nettsiden, 17/17 + 5 + 5 lokalt. Butler i div på librarian: egen PDD butler-myk-integrering (G1 spurt). Nginx-bestillingen 23:50Z ubesvart av Deploy etter 12 t.
- 2026-12-18 12:2xZ: Kjetil vil gi siden som julegave. Hele testsettet mot nettsiden (bygg 0db11085): panel 2/2, forklaring 4/4, lyd 4/4, funksjon 17/17, ingen sidefeil, huset 200.
- 2026-12-21 13:56Z: Kjetil (i romslag-tråden): «Nå ser det ut som forhåndsvisning av flatene mangler. Det må fikses før vi sender det til studentene.» Målt: 4 av 6 flater hadde aldri fått bilde (test/flater.cjs mot nettsiden: 4 av 10 knapper grønne). Rettet: bilde, adresse og egen bildetekst for alle seks; bygget stopper hvis en flate mangler bilde. Kandidat = utlagt versjon (fd3e601d, e44cb3cd) + denne rettingen, bygg 34752f2c; Butler-rammen fra 88f4770e er ikke med. Lokalt: flater 10/10, forklaring 5/5, panel 3/3, funksjon 17/17. IKKE utlagt; venter Kjetils ja. Kilder: Samtaler, Studio og Butler er testkonto i prod (navn byttet ut i Samtaler), Palazzo er testbygg db2a6e38, Agentmeny er en tegning etter HavenAgentD 4e4f8de. Åpning av lenkene innlogget er prøvd av studentpakke-tråden for Samtaler og Studio, ikke for Palazzo.
- 2026-12-21 16:44Z: Kjetil «ja legg den ut nå». Utlagt 16:46Z: bygg 34752f2c, forrige mappe /root/hologramrom-20261221T164616Z-forrige. Mot nettsiden: flater 10/10, panel 3/3, forklaring 5/5, funksjon 17/17. Palazzo-lenken er ikke prøvd innlogget. Butler-rammen (88f4770e) er fortsatt ikke utlagt.
