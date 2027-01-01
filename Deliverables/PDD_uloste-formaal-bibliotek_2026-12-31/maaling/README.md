# Måling av Butlers tilbud (2027-01-01)

Spørsmål: kan Butler kjenne igjen et uløst formål uten språkmodell, uten å mase om det når det ikke passer?

Stoppregel fra PLAN.md: høyst 10 % av meldingene som ikke gjelder noe i biblioteket, får et tilbud.

| | Terskel 7 (låst) |
|---|---|
| Irrelevante meldinger som fikk et tilbud | 3 av 115 (2,6 %) |
| Relevante meldinger som fikk riktig formål | 25 av 85 |
| Relevante meldinger som fikk feil formål | 6 av 85 |
| Relevante meldinger uten tilbud | 54 av 85 |

Rekkefølge: ordreglene, terskelen og koden ble låst (`LAAST.sha`), så ble meldingene lest og fasiten satt, så ble det målt. Ingenting er justert etterpå.

- Meldingene er skrevet av en annen Claude uten tilgang til biblioteket. De er ikke fra ekte brukere, og de er brukt opp nå.
- Fasiten er satt av den som skrev ordreglene. En annen leser kan være uenig i enkelte rader.
- Tallene gjelder gjenkjenneren alene. Hvor ofte tilbudet vises i Butler, avhenger av om Butler har et annet svar først.

Filer: `regler2.txt` (ordene), `bakgrunn.json` (hvor vanlige ordene er i 606 eldre meldinger), `m.py` (gjenkjenneren), `maal.py` (målingen). Kjør `python3 maal.py v` med stien til meldingene rettet.
