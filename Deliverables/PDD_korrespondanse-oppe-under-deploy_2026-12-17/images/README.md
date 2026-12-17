Referansebilder: `<flate>-<tilstand>-v<n>.png`. Bare bilder Kjetil har godkjent i FORMAALSSPEC.md §3 teller.

## Bildene (v1, 2026-12-17)

| Fil | Tilstand | Hva du ser |
|---|---|---|
| `meny-utsetting-i-dag-v1.png` | I dag, under staging-utsettingen 17.12 09:32–09:36 Oslo | Samme rader som skjermbildet ditt: «Får ikke lest correspondence» står blant sakene som venter på deg (6). |
| `meny-tjeneren-oppdateres-v1.png` | Forslag: tjeneren har sagt fra at den starter på nytt (09:32), med forventet nedetid 3 min | Ingen sak om korrespondansen (5 venter på deg). En grå statuslinje over «Varsler: gitt»: «Post: tjeneren oppdateres (fra 09:32, ventet oppe 09:35)». Linjen forsvinner når agenten lytter igjen. |
| `meny-oppdatering-overskredet-v1.png` | Forslag: den varslede tiden (09:35) er passert uten at tjeneren er oppe; bildet viser menyen kl. 09:40 | Saken «Får ikke lest correspondence» kommer som i dag, og statuslinjen sier hvorfor: «Post: tjeneren meldte omstart 09:32, ikke oppe igjen kl. 09:40». Påminnelsene etter 15 min, 2 t og hver 6. t er uendret. |

Et fall *uten* varsel fra tjeneren (nett borte, tjeneren krasjer) gir menyen slik den er i dag (første bilde).

Teksten på statuslinjen er et forslag; ordlyden kan du endre ved G1-GUI.

## RENDERINGSERKLÆRING

Menyen er en innebygd macOS-meny (AppKit, `HavenAgentMenu`), ikke en Skeleton-flate, så det finnes ikke noe `skeleton/` å rendre gjennom Porthole.

- Bildene er HTML-mockups rendret med Playwright/Chrome (`kilde/render.js`), i samme bredde og radhøyde som skjermbildet du sendte 17.12 08:35Z, med 2× oppløsning. Farger, skrift og gjennomsiktighet er tilnærmet; den ekte menyen tegnes av macOS.
- Radene «Jobb feilet …» og «Post fra Vegar …» er kopiert fra skjermbildet for sammenligning; de endres ikke av denne PDD-en.
- Om statuslinjen skal stå der eller under overskriften «N venter på deg» er ditt valg ved G1-GUI.
