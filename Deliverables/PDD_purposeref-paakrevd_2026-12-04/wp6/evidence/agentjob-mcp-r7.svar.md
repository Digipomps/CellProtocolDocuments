# WP6 #agentjob: agentjobb gjennom MCP (haven-agentd-mcp) 2026-12-09T12:01:00Z
Kjøremappe: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z
Register: CellProtocolDocuments dc6940a0 (CELLPROTOCOL_DOCUMENTS_ROOT=/Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/cpd)
HavenAgentD e979970 Merge pull request #56 from Digipomps/claude/havenagentd-cp-pin-main
inneholder #55 (0afcccb5): ja
BUILD_EXIT=0 sekunder=124
Config: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/agent-root/HAVENAgent/config.json (agentJobs.enabled, codexAppServer.enabled, allowedWorkspaceRoots=[kjøremappa])
Testagent: /Volumes/HavenBygg/purposeref-20261204/hagd-scratch-agentjob/out/Products/Debug/haven-agentd-mcp --root /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/agent-root (egen rot i kjøremappa, ikke ~/Library)

MCP_EXIT=0
## uten purposeRef
```
tools/call agent.jobs.submit purposeRef='<mangler>'
isError=True
Invalid agent job handover: purposeRef: missing; supply a registered purposeRef or inherit a PDD §1 root. Register: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/cpd/Book/haven_purpose_knowledge_base_v0.json; PDD roots: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/cpd/Deliverables/PDD_*/FORMAALSSPEC.md
```

## ugyldig form (purpose:fritekst)
```
tools/call agent.jobs.submit purposeRef='purpose:fritekst'
isError=True
Invalid agent job handover: purposeRef: invalid form (not-a-purpose-ref). Register: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/cpd/Book/haven_purpose_knowledge_base_v0.json; PDD roots: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/cpd/Deliverables/PDD_*/FORMAALSSPEC.md
```

## reservert første ledd (purpose://candidate.foo)
```
tools/call agent.jobs.submit purposeRef='purpose://candidate.foo'
isError=True
Invalid agent job handover: purposeRef: unknown in registry: purpose://foo. Register: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/cpd/Book/haven_purpose_knowledge_base_v0.json; PDD roots: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/cpd/Deliverables/PDD_*/FORMAALSSPEC.md
```

## ikke i registeret (purpose://finnes.ikke-her)
```
tools/call agent.jobs.submit purposeRef='purpose://finnes.ikke-her'
isError=True
Invalid agent job handover: purposeRef: unknown in registry: purpose://finnes.ikke-her. Register: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/cpd/Book/haven_purpose_knowledge_base_v0.json; PDD roots: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/cpd/Deliverables/PDD_*/FORMAALSSPEC.md
```

## gyldig og registrert (purpose://purpose-taxonomy.capture-and-place)
```
tools/call agent.jobs.submit purposeRef='purpose://purpose-taxonomy.capture-and-place'
isError=False
Accepted asynchronous job wp6-bevis-1796817814235-6ee7b903. HAVENAgentD will continue it after this MCP call returns; poll haven-agent://jobs/wp6-bevis-1796817814235-6ee7b903.

```

Rå svar: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/responses.jsonl · stderr: /Volumes/HavenBygg/purposeref-20261204/wp6-agentjob-20261209T120100Z/mcp.stderr.log
Jobbfiler skrevet i testroten:
HAVENAgent/Jobs/wp6-bevis-1796817814235-6ee7b903/handover/context.md
HAVENAgent/Jobs/wp6-bevis-1796817814235-6ee7b903/job.json
slettet HAVENAgent/Jobs/wp6-bevis-1796817814235-6ee7b903
Igjen etter sletting:
Slutt 2026-12-09T12:03:37Z
