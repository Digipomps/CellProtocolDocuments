# Foreslått dataflyt for første skive

```text
Lokale kilder → K1 → Privat overlevering → K2 → Kontrollert etterfølger
                                                      ↓ K3
                                         Eierjournal og lokal utboks
                                                ↙ K4       ↘ K5
                                     Jobber på staging    Agentens adminvindu
```

| Kant | Avsender, mottaker og hendelse | Kontrakt | Kontroll |
|---|---|---|---|
| K1 | Lokal eier lager privat pakke når siste relevante endring er kjent | contract/overlevering.v1.schema.json | Kontroll av eier, valgt formål og kilderevisjon. Ukjent eller foreldet sperre gir utsettelse. |
| K2 | Kontrollør gir ny prøvetråd bare pakken til lesing | contract/overlevering.v1.schema.json | Sammenlign fem svar med skjermet fasit, modell, id og historikk. Ingen arvet fullmakt. |
| K3 | Kontrollør attesterer ett utfall til eierens journal via agenten | contract/hendelse.v1.schema.json | Sammenlign forventet generasjon og revisjon på nytt ved bytte. Avvis gjentatt start, avvik og gammel skriver. Ved brudd behold lokal utboks og utsett overføring uten bekreftet eier. |
| K4 | Journal leverer endringer til Jobber via Flow | contract/hendelse.v1.schema.json | Kun eier. Én innhenting ved oppstart og tilkobling. Dedupliser på hendelses-ID. |
| K5 | Samme journal leverer endringer til adminvindu via Flow | contract/hendelse.v1.schema.json | Samme revisjon. Ved brudd vis «ikke koblet». |

Dette er grensesnittforslag. AP2 og AP5 må også kontrollere semantikk, tilgang, utløp og sporbarhet utover JSON-form. Feltverdier skal valideres mot kildene og ukjent normaliseres før kontroll. Bruk kun ugjennomsiktige ID-er i journalen. Ingen navn, fritekst, logg, prompt, hemmeligheter eller lokale filbaner. Bevis og fem svar åpnes bare via egen eierkontrollert lesing fra radens bevisreferanse. I første skive brukes utelukkende syntetisk innhold der. Ingen nye handlingsrettigheter følger av formålsreferansen.
