# Refs uten tydelig forelder — forslag til forelder (ikke registrert)

Runde 3 (T7b, HD-0638). Forslag 2026-12-13. **Kjetil godkjente forslaget 2026-12-13 19:49Z («Ja, som foreslått»).** De 12 refsene og den nye noden er registrert som candidate; testrollen er slettet; qualify_accounts og find_problem_fit er tatt ut av purposeRefs. Foreldrene finnes i Book 23 (CPD main etter #84),
unntatt der kolonnen sier «ny». Kjetil avgjør hver rad.

| Ref | Foreslått parentRef | Scope | Begrunnelse |
|---|---|---|---|
| `purpose://cell.access.graph.view` | `purpose://access.audit.privacy` | service / gui | Flaten viser hvem som eier og har tilgang til celler (ConfigurationCatalog), altså innsyn i tilgang. |
| `purpose://credential.scoped.configure` | `purpose://preference.owner-controlled` | service / data | Eieren velger hvilken nøkkel en celle får bruke (WebKnowledge); samme forelder som `personal.ai.*`. |
| `purpose://idea-task.share.review` | `purpose://project-work.share-selected-intent` | service / gui | «Idea Task Share» deler et utvalgt øyeblikksbilde av ideer og gjøremål med andre. |
| `purpose://music.workspace.collaborate` | `purpose://creative-work.music-making` | domain / publishing | Samarbeid i et musikkarbeidsrom (EntityStudio) er musikkskaping. |
| `purpose://personal.ai-assist.page-customize` | `purpose://publication.page` | domain / publishing | «KI-sidehjelper» endrer eierens egen side; forelderen er selv candidate. |
| `purpose://personal.chat.simulation.respond` | **slett** (alternativ: `purpose://copilot.chat`) | – | Står bare på simulerte kontakter i EntityStudio (`status: simulated`); en testrolle, ikke et formål for eieren. |
| `purpose://personal.data.retention.govern` | `purpose://self-determination.data.duration` | service / data | Transcript Store: hvor lenge data holdes og når de slettes er nøyaktig «duration, withdrawal and deletion». |
| `purpose://personal.entity.enrich.arendalsuka-profile` | `purpose://event.participation` | domain / conference | Veiledet innføring som fyller deltakerprofilen før Arendalsuka; søsken av de andre `arendalsuka.*`-kandidatene. |
| `purpose://personal.entity.enrich.conference-profile` | `purpose://event.participation` | domain / conference | Samme som over for konferanse-onboarding. |
| `purpose://personal.entity.extend` | `purpose://self-determination.data.entity-anchor` | service / data | «Utvid entiteten»: koble ny enhet eller scaffold til egen entitet med eierbevis. |
| `purpose://personal.entity.relations.manage` | `purpose://contact.communication` | service / data | EntityStudio: eieren holder relasjonene i sin egen entitet; Co-Pilot ruter dit for relasjonsspørsmål. |
| `purpose://personal.porthole.ui.command` | `purpose://gui` | service / gui | Co-Pilot ber Porthole endre egen flate (krever brukerens godkjenning). |
| `purpose://personal.public-directory.search` | `purpose://contact.introduction` | service / copilot | Søk i den offentlige katalogen for å finne noen å ta kontakt med. |
| `purpose.meet_relevant_people` (commons-term) | ny: `purpose://event.privacy-preserving-networking.meet-relevant-people` under `purpose://event.privacy-preserving-networking` | domain / conference | Demohistoriens «Finn folk»-steg; forelderen finnes, barnet er nytt. |
| `purpose.qualify_accounts` (commons-term) | **slett fra purposeRefs** (alternativ ny: `purpose://event.participation.exhibitor-leads` under `purpose://event.participation`) | – | Sponsor/utstiller-demo; ingen node i Book 23 dekker salgskvalifisering. Brukes ellers som interesse-term i simuleringen. |

Merk: `purpose.find_problem_fit` står på samme linjer i `ConferenceDemoStoryCell` og har samme form, men skanneren fanget den
ikke fordi den står i en returliste, ikke i et `purposeRefs:`-felt. Den bør avgjøres sammen med de to over.
