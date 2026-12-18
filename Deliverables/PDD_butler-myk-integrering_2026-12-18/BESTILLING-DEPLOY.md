# Bestilling til Deploy: butler.digipomps.org (PDD butler-myk-integrering)

Godkjent av Kjetil 2026-12-18 14:32Z («G2 godkjent»), punkt 2 og 4 i PLAN.md. Prod først når AP7 er grønn på staging for de navngitte SHA-ene (punkt 5).

## Hva

1. **DNS og sertifikat:** `butler.digipomps.org` peker til samme vert som `haven.digipomps.org`. For staging velger Deploy en egen adresse, for eksempel `butler-staging.digipomps.org`. Rammens adresse må aldri være den samme som innloggingsadressen.
2. **nginx-vert med positiv liste (F3).** Følgende sendes videre til samme CellScaffold-backend, med Host-headeren uendret (`proxy_set_header Host $host`):
   - `/embed/` (prefiks)
   - `/js/butler-embed-frame.js`, `/js/butler-widget.js`, `/js/skeleton-runtime.js`, `/js/skeleton-spec-rules.js`
   - `/css/butler-widget.css`, `/css/butler-embed.css`
   - `/configurations/butler-widget.cellconfiguration.json`

   Alt annet gir `404` fra nginx. Strip `Cookie` inn (`proxy_set_header Cookie ""`) og `Set-Cookie` ut (`proxy_hide_header Set-Cookie`). Serveren gjør det samme selv; nginx er det andre laget.
   Viktig: verten skal ikke legge på `X-Frame-Options` eller en egen `Content-Security-Policy`, fordi rammen setter `frame-ancestors` per nettsted selv. Sjekk at en global `add_header X-Frame-Options` ikke arves inn i denne verten.
3. **Miljø for CellScaffold** (både staging og prod, med adressene som gjelder der):
   ```
   HAVEN_BUTLER_EMBED_SITES=https://librarian.haven.nexus
   HAVEN_BUTLER_EMBED_ORIGIN=https://butler.digipomps.org
   HAVEN_BUTLER_EMBED_LOGIN_ORIGIN=https://haven.digipomps.org
   ```
   Rammens adresse skal **aldri** stå i `HAVEN_BUTLER_PANEL_ORIGINS` (F2). Mangler én av de tre variablene, er funksjonen av, og ingenting endres for andre.
4. **Alle logges ut én gang.** Imaget bytter til `__Host-`-kapsler over HTTPS (F2). Det er godtatt i G2.

## Rekkefølge

DNS, sertifikat og vert kan settes opp før imaget. De gir 404 til imaget har rutene. Imaget kommer fra full gate på kandidaten (CellScaffold-gren `claude/butler-embed-20261218`). SHA-en meldes i KOORDINERING når den er grønn.

## Prøve etter oppsett (testparet)

- `curl -sI https://butler.digipomps.org/login` gir 404. `curl -sI https://butler.digipomps.org/embed/v1.js` gir 200 med `Access-Control-Allow-Origin: *`.
- `curl -sI -H 'Sec-Fetch-Dest: iframe' 'https://butler.digipomps.org/embed/frame?site=https%3A%2F%2Flibrarian.haven.nexus'` gir 200 med `frame-ancestors https://librarian.haven.nexus;` og uten `X-Frame-Options`.
- Samme uten `Sec-Fetch-Dest: iframe` gir 403.
- `https://haven.digipomps.org/embed/v1.js` gir 404.
