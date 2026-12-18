# PLAN — Butler på andres nettsider (UTKAST, ikke spurt om G2)

Status: utkast 2026-12-18. G2 spørres når Codex-undersøkelsen (tråden «Finn trygg måte å kjøre Butler i en div», Kjetil 12:08Z) har levert, så funnene derfra kommer inn her og ikke etterpå.

## Dette skal du gjøre
| Når | Hva | Hvorfor |
|---|---|---|
| ved G2 | si ja eller nei til planen og listen over ja nedenfor | så resten kan gå uten nye spørsmål |
| før prod | si ja til prod når testparets prøve er grønn på staging | prod krever ditt ja |

## Fakta fra koden (CellScaffold origin/main, lest 2026-12-18 av Claude)
- `Sources/App/Services/JWTAccessAuthenticator.swift` godtar allerede `Authorization: Bearer <tilgang>` for **hele** HAVEN. Den vanlige tilgangen kan derfor ikke gis til en annen side.
- `Sources/App/Controllers/ButlerPanelOriginPolicy.swift` lister de stiene en annen opprinnelse får kalle (Butler-API, webo/Porthole, tre stilark) og setter CORS med credentials.
- `Public/js/butler-widget.js` bruker bare kapsel (`credentials: 'include'`).
- Kapselen `cell_access_token` er `SameSite=Lax` (`VaporJWTAuth.swift`).

## Arbeidspakker (1:1 med bladformål)
| AP | purposeRef | Hva | Utfører | Test |
|---|---|---|---|---|
| AP1 | …avgrenset-tilgang | Ny, egen tilgangstype for panelet: kortlivet (høyst 1 t), bundet til én opprinnelse (claim), egen målgruppe (`aud=butler-panel`). Den vanlige autentisereren **avviser** den; bare panel-stiene i ButlerPanelOriginPolicy godtar den, og bare når `Origin` er lik claimen. Tilbakekallingsliste i databasen. | Claude | test.myk.avgrensning |
| AP2 | …innlogging, …samtykke, …godkjente-sider | Rute `GET /butler/koble?origin=…` på haven.digipomps.org: krever vanlig innlogging (passkey), nekter opprinnelser utenfor HAVEN_BUTLER_PANEL_ORIGINS, viser samtykke, og sender tilgangen med `postMessage` til `window.opener` med nøyaktig `targetOrigin`. Avslag sender «avslått». | Claude | test.myk.innlogging, .samtykke, .godkjente-sider |
| AP3 | …innlogging, …innbygging | butler-widget.js: på fremmed opprinnelse viser «Logg inn med HAVEN», åpner vinduet, tar imot tilgangen bare fra HAVEN-opprinnelsen, holder den i minnet (ikke kapsel, ikke localStorage), sender den som Bearer. 401 → tilbake til «Logg inn med HAVEN». Én side dokumentasjon. | Claude | test.myk.innbygging, .ingen-polling |
| AP4 | …oversikt | Min Butler: liste over aktive tilganger med «Trekk tilbake». | Claude | test.myk.tilbaketrekking |
| AP5 | …root | Hologramrommet: `librarian.haven.nexus` i PANEL_GODKJENT, panel i samme vindu. | Claude | test.myk.ende-til-ende |
| AP6 | alle | Full gate, staging, prøve med testparet i Safari og Chrome med tredjepartskapsler blokkert. | Deploy + testparet | test.myk.* |

Hvilke deler som avhenger av Codex-funnene: AP1 (tilgangens form, lagring i siden, binding til nøkkel i nettleseren) og AP3 (hvor i siden tilgangen holdes).

## Ja som trengs frem til prod (spørres samlet ved G2)
1. Bygge og teste i kø på Mac eller haven-bygg, push til gren, PR mot CellScaffold main.
2. Image og staging når full gate er grønn.
3. Legge `https://librarian.haven.nexus` til HAVEN_BUTLER_PANEL_ORIGINS på staging og prod (Deploy).
4. Prod når AP6 er grønn på staging for de navngitte SHA-ene (betinget ja, regel D).
