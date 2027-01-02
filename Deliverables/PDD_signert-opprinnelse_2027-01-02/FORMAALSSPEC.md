# Signert opprinnelse: formålsspesifikasjon

Dato: 2027-01-02. Kode lest: CellProtocol main `fc07424`, CellScaffold main `a5f09be`, KotlinCellProtocol main `faee677`.
Ingen produktkode er endret. Dette dokumentet venter på G1.

## 0. Intensjon (ordrett) og kontroll av påstandene

> 2. er dette origin i FlowElement da bør origin være cellen den kom fra og eventuelt ha med seg nok til at vi både sikkert kan vite at det kom fra rikig celle og at den er eid av en Identitet som jeg har representert som entitet i mine entityrepresentations. (Kjetil, 2027-01-02 11:04Z)

> "CellProtocol har ferdige typer for signert opprinnelse (celle, identitet og signatur)," få noen til å ta denne jobben. (Kjetil, 2027-01-02 11:11Z)

| Påstand | Status | Kilde og betydning |
|---|---|---|
| `origin` er en tekst uten bevis | retrieved | `Sources/CellBase/FeedItem/FlowElement.swift:14`. `pushFlowElement` (`GeneralCell.swift:3367`) kontrollerer skriverett, men ikke at `origin` er cellen selv. Den som får skrive til feeden, kan oppgi en annen celle. |
| Ferdige typer finnes, og ingen bruker dem | retrieved | `Sources/CellBase/Flow/` har `FlowProvenance`, signering og verifisering. Ingen treff i `Sources` utenfor mappen, og ingen i CellScaffold. |
| Typene kan tas i bruk som de er | **contradicted** | Målt, se under. To feil må rettes først. |
| En eldre mottaker tåler et nytt felt | retrieved (målt i Swift) | Dagens Swift-dekoder godtar et element med et ukjent felt. Kotlin er ikke målt. |
| Kotlin må følge etter | retrieved | Kotlin har samme typer og sender allerede signerte konvolutter over sin bro (`BridgeFeedEnvelopeCodec.kt`), i et annet format enn Swift-broen, som sender elementet usignert. |

### Målt 2. januar (Swift 6.1 på Linux, CellBase `fc07424`)

Testen er `evidence/OriginWireTests.swift`, utdata er `evidence/maaling-20270102.txt`.

1. **Signaturen ville blitt avvist uten at noen har tuklet.** 21 innholdsformer ble sendt gjennom broens koding og lest igjen. 14 fikk samme hash, 7 fikk en annen. Et tall kommer fram som heltall, og data kommer fram som tekst. Hashen tar med typen, og da stemmer den ikke.
2. **Det finnes en løsning som er målt.** Regnes hashen av JSON-formen som går over nettet, er 18 av 21 like. De tre siste er tall, liste og tekst uten oppgitt innholdstype. De mister innholdet allerede i dag og blir til teksten «Decoding error».
3. **Verifiseringen sier ikke hvem som eier cellen.** En fremmed identitet signerte for en celle den ikke eide, mens elementet selv oppga en tredje celle som opprinnelse. Verifiseringen svarte «gyldig».

## 1. Formålstre

Forelder i Book 23: `purpose://access.audit.privacy`. Nye noder er kandidater.

| purposeRef | Tittel | Forelder | Mål | Verifier | Status | scope |
|---|---|---|---|---|---|---|
| purpose://candidate.signert-opprinnelse.root | Jeg vet hvilken celle noe kom fra, og hvem som eier den | purpose://access.audit.privacy | Som innlogget bruker ser jeg «bekreftet» på en opplysning bare når riktig celle har signert den og eieren er en entitet hos meg | test.opprinnelse.bruker | kandidat | protocol |
| purpose://candidate.signert-opprinnelse.cellen-signerer | Cellen går god for det den sender | purpose://candidate.signert-opprinnelse.root | Elementet bærer cellens uuid, eierens identitet og eierens signatur. En celle kan ikke signere for en annen celle | test.opprinnelse.signering | kandidat | protocol |
| purpose://candidate.signert-opprinnelse.taaler-broen | Beviset overlever turen | purpose://candidate.signert-opprinnelse.root | Alle innholdsformer som kommer fram uendret over broen, verifiserer. Former som mister innhold, signeres ikke, og det logges | test.opprinnelse.bro | kandidat | protocol |
| purpose://candidate.signert-opprinnelse.eier-er-kjent | Eieren er en entitet jeg har | purpose://candidate.signert-opprinnelse.root | «Bekreftet» krever gyldig signatur, ventet celle og at eierens nøkkel står på en entitet hos meg. En nøkkel som bare følger med meldingen, er ikke nok | test.opprinnelse.eier | kandidat | protocol |
| purpose://candidate.signert-opprinnelse.videresending | Videresending endrer ikke opphavet | purpose://candidate.signert-opprinnelse.root | Et uendret element beholder beviset gjennom andre celler. Endres innholdet, blir cellen som endret det, den nye opprinnelsen | test.opprinnelse.videre | kandidat | protocol |
| purpose://candidate.signert-opprinnelse.synlig | Jeg ser forskjell på bekreftet og ubekreftet | purpose://candidate.signert-opprinnelse.root | Relasjonen fra en konferanse viser «bekreftet», «ubekreftet» eller «stemmer ikke», med hvilken celle og eier | test.opprinnelse.flate | kandidat | protocol |
| purpose://candidate.signert-opprinnelse.ikke-stille-godkjent | Skal ikke: usignert vist som bekreftet | purpose://candidate.signert-opprinnelse.root | Usignerte og eldre elementer virker som før, men vises alltid som ubekreftet | test.opprinnelse.usignert | kandidat | protocol |
| purpose://candidate.signert-opprinnelse.kotlin | Swift og Kotlin er enige | purpose://candidate.signert-opprinnelse.root | Begge verifiserer de samme eksempelfilene, gyldige og forfalskede, med samme svar | test.opprinnelse.kotlin | kandidat | protocol |


## 2. Avgrensning og avhengigheter

Dette er ikke:
- kryptering. Verten ser fortsatt innhold, emne og opprinnelse.
- en tilgang. Bekreftet opprinnelse gir ingen rettigheter.
- et vern mot et kompromittert scaffold som selv holder eierens nøkkel.
- `relations.records.<id>.origin`. Vegar lager det feltet. Denne jobben leverer beviset feltet skal vise.

**Forholdet til tidligere vurderinger.** `Docs/FlowElement_Sealed_Payload_Design.md` (20.08.2026) frarådet å sende hele konvolutten (`FlowEnvelope`), fordi broen allerede har egen rekkefølgekontroll, og fordi ingen trengte opphav da. Nå finnes behovet. Forslaget her bruker bare `FlowProvenance`, som et valgfritt felt på `FlowElement`. `Celle_Autentisitet_Vurdering_2026-09-04.md` anbefalte å signere bare det som forlater scaffoldet, og advarte mot nøkler som følger med meldingen. Begge deler er fulgt.

| Avhengighet | Målt eller lest | Må virke før |
|---|---|---|
| Hash som tåler broen | Målt: 14 av 21 i dag, 18 av 21 med JSON-formen | alt annet |
| Standard for JSON-formen (JCS, Kjetils valg 23.11) | PR 111 er åpen utkast og i konflikt med main | signering |
| Eksempelfiler for Kotlin | PR 109 er åpen utkast og i konflikt med main. Filene må lages på nytt med den nye hashen | Kotlin |
| Eierens nøkkel er tilgjengelig der cellen kjører | Lest: for eiere med nøkkelen på egen enhet signerer broen bare innloggingsbevis (`BridgeIdentityVault.swift:73`). De cellene kan ikke signere flyt i dag og blir ubekreftet | bekreftet fra slike celler |
| `relations.entities.<id>.identityRefs` hos mottakeren | Lest: stien finnes i kontrakten. `EntityStudioCell` skriver tom liste. Utfyllingen hos Kjetil er ikke målt | eier-er-kjent |
| `origin`-felt på relasjonen og `entityRef` | Vegars PR-er, ikke laget ennå | synlig |
| Kostnad | Målt med testhvelv, uoptimalisert bygg: ca. 0,5 ms per signatur og 0,1 ms per hash. Ekte hvelv er ikke målt | valg av hvilke flyter |

## 3. Forventningskontrakt: det du kommer til å se

| Leveranse | Type | Hvor | Godkjent |
|---|---|---|---|
| Kontakten fra en konferanse viser bekreftet, ubekreftet eller stemmer ikke | Kjørende flate | staging, innlogget | nei |
| Bilde av de tre tilstandene før noe bygges | Bilde | `images/` (lages etter G1) | nei |
| Forfalsket celle, feil eier og endret innhold blir avvist | Testutdata | `TESTRESULT.md` | nei |
| Samme eksempelfiler grønne i Swift og Kotlin | Testutdata | `TESTRESULT.md#kotlin` | nei |
| Oppdatert Book kapittel 05 og 08 | Dokument | samme endring | nei |

## 4. Pakker og lærdommer

Pakker: `pkg.std.everything-works`, `pkg.std.cell-contract`, `pkg.std.cell-combination`.

- `lesson.bridge-inferred-architecture-from-one-use`: broen er målt, ikke antatt (§0).
- `lesson.location-is-not-ownership`: celler i skyen og lokalt får samme regel og samme negative tester.
- `lesson.denied-is-thrown-not-returned`: negative tester godtar både kastet avslag og svarobjekt, og leser tilstanden etterpå.

## 5. Avledede tester

| testRef | Formål | Hvordan | Evidens | Status |
|---|---|---|---|---|
| test.opprinnelse.bruker | root | Innlogget på staging: to konferansekontakter, én med eieren som entitet og én uten. Bare den første er bekreftet, også etter ny innlogging | ACCEPT.md#bruker | venter |
| test.opprinnelse.signering | cellen-signerer | En celle som sender med en annen celles uuid, får ikke signert elementet | TESTRESULT.md#signering | venter |
| test.opprinnelse.bro | taaler-broen | Alle 21 former gjennom ekte bro. Rød med dagens hash | TESTRESULT.md#bro | rød i dag (14 av 21) |
| test.opprinnelse.eier | eier-er-kjent | Fremmed identitet signerer for en celle den ikke eier. Samme uuid med annen nøkkel. Eier uten entitet hos mottaker | TESTRESULT.md#eier | rød i dag (godtas) |
| test.opprinnelse.videre | videresending | Gjennom to celler uendret, deretter med endret innhold | TESTRESULT.md#videre | venter |
| test.opprinnelse.flate | synlig | Bildet mot kjørende flate | ACCEPT.md#flate | venter |
| test.opprinnelse.usignert | ikke-stille-godkjent | Usignert element, og ny avsender mot gammel mottaker | TESTRESULT.md#usignert | venter |
| test.opprinnelse.kotlin | kotlin | Felles eksempelfiler i begge repoene | TESTRESULT.md#kotlin | venter |
| test.build, test.regression, test.docs-updated | pakke | Full testkjøring og dokumentendring | TESTRESULT.md | venter |

## 6. Valg som inngår i G1

1. **Første bruk er kontakter fra konferanser.** Der har Kjetil bedt om feltet, og Vegar lager det. Andre flyter kobles på etterpå, én type om gangen.
2. **Ukjent eier stopper ikke innholdet.** Det vises som ubekreftet. Innhold med ugyldig signatur vises som «stemmer ikke» og lagres ikke som bekreftet.
3. **Private samtaler signeres ikke på denne måten nå.** En signatur er et varig bevis som mottakeren kan vise til andre. Det bør være et eget valg for chat.

## 7. Revisjonslogg

| Iterasjon | Dato | Hva | Hvem |
|---|---|---|---|
| 1 | 2027-01-02 | Første versjon med målinger | Claude |
