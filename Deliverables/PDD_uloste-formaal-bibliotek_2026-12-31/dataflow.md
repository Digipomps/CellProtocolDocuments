# Dataflyt

| Fra | Til | Endepunkt | Hva | Finnes i dag? |
|---|---|---|---|---|
| Biblioteksfilen | UnsolvedPurposes | ressurs i `Sources/App` | 130 formål | nei, WP1 |
| Flaten | UnsolvedPurposes | `uloste.state` (GET) | alt flaten viser | nei, WP2 |
| Flaten | UnsolvedPurposes | `uloste.*` (SET) | valg, søk, tekst | nei, WP2 til WP4 |
| UnsolvedPurposes | FeedbackInbox | `feedback.submit` | ønske med `purposeTree.nodes[0].ref` | mottaket finnes |
| FeedbackInbox | UnsolvedPurposes | `feedback.mine` | egne meldinger; viser hva du alt er med på | finnes |
| FeedbackInbox | WorkItem | `feedback.pending`, `feedback.take` | arbeidsoppgave med formålet som bevis | finnes |
| WorkItem | FeedbackInbox | `feedback.reply`, `feedback.setStatus` | svaret ditt | finnes |
| Butler | UnsolvedPurposes | åpne flaten på ett formål | uløst formål når ingen flate passer | i PR #675, ikke sluppet |
