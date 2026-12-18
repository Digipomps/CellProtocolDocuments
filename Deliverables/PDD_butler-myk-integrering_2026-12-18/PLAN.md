# PLAN — Butler på andres nettsider (iterasjon 2: ramme fra HAVEN i div-en)

Grunnlag: FORMAALSSPEC.md (G1, G1-GUI, iterasjon 2 godkjent 2026-12-18), UNDERSOKELSE_butler-i-div_codex-astra.md (Codex gpt-6.3-astra), SIKKERHETSVURDERING.md (uavhengig leser, CellScaffold origin/main adfa4a4e7). Kjetil 12:24Z: «Ja - vurder konsekvenser - spesielt med sikkerhet.»

## Dette skal du gjøre
| Når | Hva | Hvorfor |
|---|---|---|
| nå (G2) | ja til planen, valget av adresse for rammen og listen over ja under | så arbeidet kan gå til staging uten nye spørsmål |
| etter staging | se prøvekvitteringen og si ja til prod | prod krever ditt ja |

## Sikkerhetskrav som er tatt inn (fra SIKKERHETSVURDERING.md)
- **F1 (blokkerte):** panelets tilgang er et ugjennomsiktig token lagret på serveren, ikke JWT. Den vanlige autentisereren (`JWTAccessAuthenticator`) kjenner det ikke; bare de nye innbyggingsrutene godtar det. Negativ test: 401 på `/butler/api/state`, top-up og mikrobetaling.
- **F2 (blokkerte):** butler.digipomps.org er samme nettsted som haven.digipomps.org. HAVEN-kapslene får prefikset `__Host-` (kan ikke settes fra et annet underdomene), og rammens adresse kommer aldri inn i HAVEN_BUTLER_PANEL_ORIGINS. Konsekvens: alle logges ut én gang ved utrulling.
- **F3 (blokkerte):** på butler-verten svarer bare `/embed/*`, innbyggings-API-et og klientpakken (positivliste i nginx og Host-sjekk i serveren). Den gamle Butler-knappen skytes ikke inn der.
- **F4–F6:** rammen nekter å vises på toppnivå (`Sec-Fetch-Dest: iframe` og `window.top`); koden lever høyst 60 s, er PKCE-bundet og sendes til hardkodet opprinnelse; DPoP med ES256, `ath`, server-nonce, ±60 s og replay-cache; aldri token i URL (engangsbillett for hendelser).
- **F7:** tekst fra vertssiden merkes som eksternt innhold for modellen, usynlige tegn fjernes, lenker fra modellen til andre steder krever bekreftelse, takstbegrensning.
- **F8–F12:** én meldingskanal per ramme, versjonert skript med SRI, `X-Frame-Options` fjernes bare på `/embed/*`, sjekk mot register per kall, `no-store`, ingen utkast i logger, Porthole holdes utenfor rammen.
- **Polling:** venteløkken i `porthole-webo.js:1505–1510` rettes til hendelse; ping hvert 25 s vurderes opp mot regelen og meldes.
- **Gjenværende risiko som står i samtykketeksten og dokumentasjonen:** et kompromittert eller tapt godkjent nettsted kan skjule, etterligne eller klikkkapre panelet og legge inn tekst, men ikke lese samtalen. XSS i selve rammen kan bruke tilgangen i høyst én time. Verten ser om besøkende er innlogget.

## Arbeidspakker
| AP | Formål | Hva | Utfører | Test |
|---|---|---|---|---|
| AP0 | ingen-polling | Rett venteløkken i porthole-webo.js; mål ping-en | Claude | test.myk.ingen-polling |
| AP1 | avgrenset-tilgang | Innbyggingsregister (nettsted, tillatt operasjonsliste, aktiv), ugjennomsiktig DPoP-bundet token, egen autentisering på `/embed/api/*`, tilbakekalling og utløp | Claude | test.myk.avgrensning (inkl. F1-negativtester) |
| AP2 | innlogging, samtykke, godkjente-sider | `/butler/koble` på haven.digipomps.org: transaksjon fra rammen, passkey, samtykke med navn og varighet, 60 s PKCE-kode via postMessage til rammen | Claude | test.myk.innlogging, .samtykke, .godkjente-sider |
| AP3 | innbygging | `/embed/v1.js` (lite objekt: open, close, setTheme, offerSelection) + rammen `/embed/frame` med Butler-klienten, MessageChannel, minne-lagring | Claude | test.myk.innbygging |
| AP4 | oversikt | Min Butler: aktive tilkoblinger, «Trekk tilbake» | Claude | test.myk.tilbaketrekking |
| AP5 | (F2) | `__Host-`-prefiks på HAVEN-kapslene, med test at gamle kapsler slettes rent | Claude | test i gate |
| AP6 | (F3) | nginx-vhost for butler.digipomps.org med positivliste, DNS og sertifikat | Deploy | curl-sjekk av at andre stier gir 404 |
| AP7 | root | Hologramrommet bruker `/embed/v1.js`; prøve med testparet i Safari (Mac og iPhone) og Chrome med tredjepartskapsler blokkert | Claude + testparet | test.myk.ende-til-ende |

Bygging: én kandidat-SHA på CellScaffold, lokal `swift build --build-tests` og `swift test --filter` for de berørte suitene før køen, så full gate (regel A–B). START/FRIGITT i KOORDINERING.

## Ja som trengs frem til prod
1. Bygge og teste i kø, gren og PR mot CellScaffold main.
2. Deploy setter opp butler.digipomps.org (DNS, sertifikat, nginx med positivliste) på staging og prod.
3. Image og staging når full gate er grønn.
4. `librarian.haven.nexus` inn i det nye innbyggingsregisteret (staging og prod).
5. Prod når AP7 er grønn på staging for de navngitte SHA-ene; alle logges ut én gang (F2).
