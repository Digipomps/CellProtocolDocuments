# Plan — felles matching (G2)

Bygger på FORMAALSSPEC iterasjon 2, G1 godkjent 2026-12-15. Oppgave: HD-0695. Ingen kode er skrevet.

## Dette skal du gjøre

| Når | Hva | Hvorfor |
|---|---|---|
| Nå | Svare ja eller nei på G2 og de fire spørsmålene nederst | Uten svar starter ikke kodingen |
| Etter målingen i AP4 | Vurdere 30 møteforslag: passer eller passer ikke | Kontrollerer modellenes vurdering |
| Etter staging | Se på forslagene og godkjenne G3 | Bare du avgjør om målet er nådd |
| Senere | Si ja til prod for navngitte versjoner | Versjonene finnes ikke ennå, så jeg ber ikke om det nå |

## Hva prøven før planen viste

Det åpne programmet på staging ble lest 2026-12-15: 2 218 møter.

| Regel | Passer, av 12 plasser | Passer, av de 3 øverste |
|---|---|---|
| Dagens regel | 62 % | 75 % |
| Bare retting av ordtreff | 69 % | 81 % |
| Enkel tekststatistikk | 77 % | 85 % |
| Tekststatistikk med samme ordregel som forslaget | mellom 70 og 87 % | ikke regnet |
| Tema og tittel | 85 % | 96 % |
| Tema, tittel og stikkord | 91 % | 98 % |
| **Tema, tittel, stikkord og beskrivelse (valgt)** | **93 %** | **96 %** |

Den valgte regelen lå 31 prosentpoeng over dagens, med usikkerhet fra 22 til 41. Mot enkel tekststatistikk var forskjellen 16 prosentpoeng, fra 8 til 24.

Forbehold:
- Profilene er 16 og skrevet av meg, som kjente reglene. Én modell vurderte 438 forslag uten å se hvilken regel de kom fra. Dette er grunnlag for valget, ikke bevis for målet. Beviset er AP4.
- Tallene er regnet i Python med en litt annen ordregel enn CellBase. Med CellBase-regelen, og uten møtene som er holdt utenfor med vilje, blir den valgte løsningen 90–93 % av 12 og 96 % av de tre øverste. 7 forslag er da ikke vurdert.
- Forskjellen mellom de to beste reglene er fire møter av 192 og er ikke sikker. Blant de tre øverste er den uten beskrivelse litt bedre.
- Vurdereren så tittel, kuttet beskrivelse og arrangør, men ikke tema og stikkord. Det kan favorisere regler som leser tittel og beskrivelse.
- For ett bredt ord alene, som «helse», står fortsatt 58 møter likt på grensen. Da avgjør møtets id rekkefølgen.
- Beskrivelsen i det åpne programmet er kuttet til 120 tegn. Cellen som lager forslagene, får opptil 720 tegn. Resultatet kan derfor bli annerledes.
- 32 forslag fra den sterkeste tekststatistikken er ikke vurdert. Derfor et spenn.

Evidens: `maaling/signalvalg/RESULTAT.txt` og skriptene ved siden av.

## Tre funn som endrer G1

1. **Grunnen må kunne være noe annet enn temaet.** G1 sier «Møtet har temaet X». Når ordet bare står i tittelen, stikkordene eller beskrivelsen, må grunnen si det: «Du har lagret KI. Ordet står i tittelen.»
2. **83 møter uten tema kan likevel foreslås.** G1 sier at møter uten tema ikke kan det. På staging mangler 263 av 2 218 møter tema. 180 av dem er holdt utenfor med vilje, for eksempel konserter og mingling. De holdes fortsatt utenfor, selv om listen også har noen debatter. De andre 83 finnes ikke i temalisten og kan foreslås ut fra tittel, stikkord og beskrivelse.
3. **Meldingen ved ingen treff krever en liten endring i flaten.** Flaten har ingen slik melding i dag. Kjetil får et bilde (G1-GUI) før den settes på staging.

Sier Kjetil ja til G2, rettes FORMAALSSPEC §1, §2, §3 og testen `test.fm.grunn` i samme endring.

## Arbeidspakker

| AP | Formål | Hva | Test | Utfører | Avhenger av |
|---|---|---|---|---|---|
| AP0 | felles-matching.root | «Før»-prøve innlogget på staging med testbrukerne: notere interessene som er lagret, lagre «KI», ta bilde av forslagene og «For deg», sette interessene tilbake. Hente programmet slik cellen selv leser det, med opptil 720 tegn beskrivelse | test.fm.inngang (før) | Claude | Spørsmål 2 |
| AP1 | treffer-ordet | CellBase: dagens ordregel beholdes. Nytt valg gjør at korte ord også treffer med s («EU» treffer «EUs»). Valget er av som standard, så Butler er uendret. Liste med minst 40 ordpar skrives først | test.fm.ordliste, Butlers tester | Claude | G2 |
| AP2 | en-kjerne, forklart | CellBase: en liten funksjon som tar interesser og møter med felter, gir hvert felt en vekt, og sender resultatet til `InterestPurposeWeightedSum`. Den returnerer poeng, interessen som traff og feltet den traff i. Møter med 0 poeng tas bort, og «KI» og «ki» teller én gang. Vekter: tema 0,6, tittel 0,6, stikkord 0,4, beskrivelse 0,3. Flere treff gir mer, men aldri over 1 per interesse. Kjøres på Mac i køen og på Linux på byggeserveren | test.fm.en-kjerne, test.fm.grunn | Claude | AP1 |
| AP3 | en-kjerne, forklart, ingen-tilgang | CellScaffold: `ArendalsukaMatchingCell` bruker funksjonen for møter og mister sin egen poengregel. Stikkord er bare oppføringer som begynner med `tag=tag=`. Andre ord i `interests`, `searchText` og `purposeRefs` brukes ikke, fordi de er laget av regler og gir falske treff. Møter som er holdt utenfor med vilje, holdes fortsatt utenfor. Feltene `sessionId`, `title`, `reason`, `reasons` og `score` beholdes. Personforslag røres ikke | test.fm.ingen-tilgang, test.fm.en-kjerne, test.fm.grunn, og: et møte med regelordet «ai» uten KI i teksten foreslås ikke for «KI» | Claude | AP2 på en navngitt gren-SHA. Pinnen flyttes til CellProtocol main før merge |
| AP3b | felles-matching.root | Melding ved ingen treff og ved ufullstendig svar, i «Arendalsuka Matches» og «For deg». Bilde til Kjetil først | test.fm.inngang | Claude, Kjetil | G1-GUI |
| AP4 | rekkefolge | Måling gjennom Swift-funksjonen. Dagens regel og tekststatistikken fryses i målekoden før AP3. Vektene er låst før profilene skrives. 40 nye profiler skrives av en modell som ikke kjenner løsningen, to modeller vurderer blindt, og Kjetil vurderer 30 | test.fm.rekkefolge | Claude, Kjetil | AP0, AP3 |
| AP5 | alle | Dokumentasjon i samme endring, cellekontrakt, datert mot koden | test.docs-updated, test.cell.* | Claude | AP3 |
| AP6 | felles-matching.root | Staging, «etter»-prøve innlogget og ACCEPT.md med bilder før og etter | test.fm.inngang | Deploy, Claude | AP4 nådd |

Vektene ble satt én gang før vurderingen og er ikke justert etterpå.

**Stoppregel:** Når AP4 ikke målet i G1, går ikke den nye rekkefølgen til staging. Da får Kjetil rapporten og velger om bare rettingen av ordtreff skal inn.

**Hastighet:** 2 218 møter sammenlignes ord for ord hver gang forslagene leses. Ordene lagres derfor ferdig oppdelt mens programmet er uendret. Forslag til krav: høyst 300 ms ekstra per lesing, målt i AP3 på hele programmet. Dagens tid er ikke målt.

## Overlapp og rekkefølge

- HD-0534 (Codex) flytter Arendalsuka-koden til ConferenceScaffold, også `ArendalsukaMatchingCell`. AP3 og AP3b endrer matchingcellen, oppsettet for «Arendalsuka Matches» og «For deg» i programcellen, med tester. Ingenting annet i Arendalsuka røres. Eieren får beskjed i KOORDINERING før første endring, slik at den nye utgaven flyttes, ikke den gamle.
- Regelen om én skive i flyt: HD-0534 er i arbeid for samme produkt. Spørsmål 2 i G1 («prøve før koden er flyttet», svar ja) dekker at denne går samtidig.
- CellScaffold main og CellProtocol main peker i dag på samme versjon (107ff66). AP3 trenger en ny pin.

## Det planen trenger fram til staging

| Behov | Status |
|---|---|
| Innlogget prøve på staging med testbrukerne, før og etter | Spørsmål 2 |
| PR i CellProtocol (åpent repo) starter to Mac-kjøringer hos GitHub. De siste tok 27–31 og 16–21 minutter. Én PR, og ny runde bare hvis noe feiler | Spørsmål 3 |
| PR i CellScaffold (lukket repo): den tunge testen går på egen byggeserver, men bygging av image går på GitHub og bruker minutter. Antallet er ikke målt her. Mac-kjøringene der starter ikke uten en egen merkelapp | Spørsmål 3 |
| PR i CellProtocolDocuments: ingen kjøringer | Spørsmål 3 |
| Innlemming i main og utsetting på staging gjennom Deploy | Spørsmål 4 |
| Bygg og full test på Mac-en | Går gjennom Deploy-køen |
| Prod | Ikke med. Spørres når versjonene finnes |

## Spørsmål

1. Godkjenner du planen (G2)? Det betyr også at grunnen kan være tittelen, stikkordene eller beskrivelsen, og at 83 møter uten tema kan foreslås. De 180 som er holdt utenfor med vilje, holdes fortsatt utenfor. Ja (anbefalt) / nei.
2. Kan jeg logge inn med de syntetiske testbrukerne på staging.haven.digipomps.org, lagre «KI» som interesse og sette tilbake det som sto der? Det gjøres én gang før og én gang etter endringen. Ja (anbefalt) / nei.
3. Kan jeg legge koden på GitHub til gjennomgang når de lokale testene er grønne? Det starter to Mac-kjøringer på rundt 50 minutter til sammen, og et image-bygg. Ja (anbefalt) / nei: koden blir liggende lokalt.
4. Kan koden tas inn i main og settes på staging uten at jeg spør igjen, hvis målingen når målet? CellProtocol-delen tas inn først, når testene er grønne, fordi den ikke endrer noen flate alene. Resten venter på målingen, vurderingen din av de 30 og bildet. Prod er ikke med. Ja (anbefalt) / nei: jeg spør igjen først.
