codex
# Panel R1 – Hologramrommet hos Bibliotekaren

**Anbefaling: Revider før G1.** Hovedideen er godt dekket. De viktigste svakhetene gjelder hva studentene faktisk lærer, hva Bibliotekaren kan forklare, og hva som får forlate tjeneren.

## 1. Bladformål uten tilstrekkelig avgjørbare mål

| Bladformål | Svakhet og forslag til bedre mål |
|---|---|
| F2 Plattform | Stil krever Kjetils skjønn. Behold G1-GUI som fasit. Ved G3 skal samme kameravinkel vise alle godkjente materialer, ornamenter og proporsjoner. |
| F3 Celler | Tilstandstesten er god, men gløden prøves ikke. Ved tre kjente aktivitetsnivåer skal kjernen bli målbart lysere for hvert nivå. |
| F3 Nervetråder | Tre tegninger i en forklaring beviser ikke forståelse. Fem personer skal hver identifisere minst 9 av 10 koblingstyper og flytretninger uten etiketter. |
| Utforske | «Riktig flate» er udefinert for formål. Pek på et kjent formål og kontroller tittel, mål, forelder og tilknyttede celler mot fasit. Gjenta etter rotasjon. |
| F6 Figurer | En kildehenvisning kan følge et galt svar. Bruk tre figurer med forhåndsbestemte faglige fasitsvar. Krev korrekt forklaring og riktig kildeavsnitt. |
| F7 Tale | «Opplevd forsinkelse» mangler målepunkter. Foreslått mål er under 1,5 sekunder fra avsluttet ytring til første hørbare svar i minst 27 av 30 forsøk. Mål også svarenes riktighet. |
| F8 Live | Fravær av polling og UUID beviser ikke riktig aktivitet. Spill av en kjent hendelsesrekke og kontroller antall, retning, celle og tidsvindu. |

Rotformålet mangler dessuten en læringsprøve. Studenten bør etter besøket kunne forklare en ukjent celles formål, tilstand og forbindelser uten hjelp.

## 2. Valg som allerede behandles som avgjort

§6 stiller relevante spørsmål, men tidligere avsnitt forskutterer svarene.

- **Plattform:** Statisk three.js, én HTML-fil, husets eksisterende knappemønster og senere Porthole er allerede bygget inn i mål og tester.
- **Bibliotekarens kunnskap:** Et utvalg fra CellScaffold og Palazzo erstatter «alle cellene Bibliotekaren vet noe om». Avklar kunnskapsgrunnlaget og hva som utelates.
- **Graf:** Manglende kanttyper i dagens graf betyr ikke nødvendigvis at selve grafkontrakten må utvides. En egen sammenstilling er også mulig.
- **Tale:** Skriftlig først, trykk-for-å-snakke senere, norsk og 1,5 sekunder er forslag som trenger godkjenning.
- **Verktøy:** Egen Blender-skill er allerede ført som leveranse. Kjetil ba om en kontroll av relevante skills.

## 3. Personvern og tilgang

**Ja, planen kan lekke identitet. To-rolletesten er utilstrekkelig.**

Kontrollert i CellProtocol, lokal `origin/main` på `5102aa3`:

- INTR inneholder forespørrerens UUID, kilde, mål, parameter og tidspunkt.
- Grafen inneholder også identitets-UUID i celledata, identitetsnoder og avledede kant-ID-er.
- Et kortlivet alias kan fortsatt kobles til en person gjennom aktivitet og forbindelser. [ICO om koblingsrisiko](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-sharing/anonymisation/how-do-we-ensure-anonymisation-is-effective/).

**Bedre akseptansekrav:** Fastsett en fasit per forespørrer, celle, felt, relasjon og statistikk. Prøv gjest, student, uvedkommende og tilbakekalt avtale. Kontroller både nettverkssvar, skjerm, mellomlager og Bibliotekarens svar. Ingen forbudte verdier skal nå klienten eller modellleverandøren. [OWASP om felttilgang](https://api-security.owasp.org/editions/2023/en/0xa3-broken-object-property-level-authorization/).

«Ikke tilgang» kan i seg selv avsløre at noe eksisterer. Vis dette bare når eksistensen er tillatt kjent. Prøv også tilbakekalt robotsamtykke.

En statisk demonstrasjon uten innlogging kan bevise simulert rolleoppførsel. Reell tilgangskontroll må prøves separat.

## 4. Manglende formål

Alle hovedmotivene er nevnt. Følgende mangler selvstendig, etterprøvbar dekning:

- Fullstendighet for «alle kjente celler» og «alle interfaces».
- Formålsdetaljer og temaklynger som faktisk samler celler eller formål romlig.
- Kontroll av relevante **spill- og 3D-skills** i begge assistentene, utover Blender.
- Vurdering av hvilke eksisterende modeller som kan brukes eller inspirere utformingen.
- Pålitelig kilde for faktisk meldingsrate. Den kontrollerte INTR-loggingen av `feed` registrerer abonnementet. Den dokumenterer ingen telling av hver enkelt melding.

## 5. Ett forslag jeg ville gjort annerledes

**Gjør én sammenhengende studentoppgave til hovedprøven.** Studenten velger temaet Korrespondanse, finner en aktiv celle, følger en lyspakke, åpner kontrakten og spør Bibliotekaren hvorfor forbindelsen finnes. Deretter forklarer studenten sammenhengen med egne ord.

Det prøver om rommet lærer bort HAVEN, samtidig som det avslører feil som separate knappetester overser.

## Ikke kontrollert

Faktiske tilgangsavtaler, live datatilgang, modellisenser, installerte 3D-skills, talekvalitet og kjørende rom. Ingen filer skrevet.
