# WP0 — målinger før koden (2026-12-12)

## (2) Skrivevei fra Mac-en til cellen på staging

Spørsmål: kan `purpose_dev.py publish` legge spesifikasjoner inn i `cell:///PurposeReview` på staging, og kan `purpose_dev.py decisions` hente beslutningene tilbake, langs en vei som allerede er etablert og autorisert?

Målt:

1. **Agentbroen (HAVENAgentD, MCP `agent_workbench_targets`), 2026-12-12 ca. 14:00Z:**
   - Den oppgir målene `kjetil2-staging-work` (workItems: state, query, capture, setStatus) og `kjetil2-staging-projects` (projects: state, query), med `remoteAccessVerified: false`.
   - `agent_workbench_call` godtar bare operasjonene state, query, capture, setStatus, setPriority, addEvidence, addRelation, addComment og graph.artifacts.*.
   - Ingen av dem gjelder PurposeReview, og kallet signeres med agentens egen identitet.
2. **PurposeReviewCell på CellScaffold origin/main `f31b109be`:**
   - Hver skrivehandling krever `requester.uuid == owner.uuid` (rundt linje 222, med kommentaren «Deling til andre godkjennere er ikke bygget»).
   - En annen identitet enn Kjetils, også agentens, får dermed `not_authorized`, selv med en avtale.
3. **`purpose_dev.py` (origin/main)** har ingen kommando som snakker med en server. Trær kommer inn i Workbench i dag ved at eieren limer inn JSON (`review.setDraftImport` og `review.importDraft`).
4. **Broen HAVEN.app ↔ agent (HD-0527)** er lokal: agenten ↔ appen på Mac-en. Den kaller ikke celler på staging med Kjetils identitet, og den venter fortsatt på paring (`_tilstand/haven-app-bro.json`).

**Konklusjon:** det finnes ingen etablert, autorisert vei der et verktøy på Mac-en skriver til eller leser fra Kjetils PurposeReview på staging eller prod. Den eneste veien i dag går gjennom Kjetil selv, innlogget i Workbench, ved at han limer inn.

To veier videre (avgjørelsen er Kjetils):

- **A. Kjetil gjør ett steg selv:**
  - `purpose_dev.py publish --bundle` lager én fil på Mac-en, og Kjetil limer den inn eller laster den opp i fanen. Det er samme mønster som for trær i dag.
  - Beslutningene lastes ned fra fanen, og `purpose_dev.py decisions --from-file` fører dem inn.
  - Ingen ny tilgang trengs.
- **B. Agenten får delegert tilgang:**
  - Kjetil signerer én gang en avgrenset delegasjon til agentens identitet: skrive `review.spec.import` og lese beslutningene, ikke godta eller avvise.
  - PurposeReviewCell godtar delegasjonen i stedet for den harde eiersjekken, men bare for disse to stiene.
  - HavenAgentD får et nytt mål av typen `purposeReview` med de to operasjonene.
  - Etter det går publisering og henting av seg selv.
  - Dette er en endring i identitet og tilgang (skill `cellprotocol-identity-capability-security`), og den berører HavenAgentD.

## (1) Workbench lokalt

Ikke målt ennå. Det krever at CellScaffold kjører lokalt, altså bygg. Det legges i køen sammen med første kodekandidat (WP2), ikke som egen runde.
