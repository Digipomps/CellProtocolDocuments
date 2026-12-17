# Dataflyt — korrespondanse oppe under deploy

```
Deploy (haven-deploy på verten)
  │ 1. før stopp: forventet nedetid (miljø/fil; avventer svar på BESTILLING.md punkt 2)
  ▼
CellScaffold cellscaffold-app-1
  AuthenticatedBridgeIngress.shutdown()
  │ 2. WebSocket close 1012, reason {"r":"serverRestarting","s":N}   (contract/close-frame…json)
  ▼
CellProtocol LightweightBridgeTransport (i korrespondanseklienten)
  │ 3. frakoblingsårsak med kode og grunn til delegaten (i dag kastes den)
  ▼
haven-correspondence-mcp (agentens barn, én prosess)
  │ 4. notifications/resources/updated, connectionState=disconnected, reason=serverRestarting, expectedSeconds=N
  │    (contract/client-notification…json)
  ▼
haven-agentd MCPCorrespondenceSource
  │ 5. status serverRestarting(since, expectedUpBy); én engangsfrist; backoff 1,2,4,8,15 s mens nede
  │ 6. ved oppkomst: abonner straks, én list_inbox per relasjon (felles henting for alle lesere)
  ▼
ChallengeInboxService ──► /challenges (ingen sak før expectedUpBy)    (contract/agent-feed-status.json)
  ▼
haven-agent-menu: statuslinje «Post: tjeneren oppdateres …»
```

Relayene (`haven-correspondence-relay serve`, én per assistentøkt) går til agenten på 127.0.0.1:43110 og er ikke en del av flyten mot tjeneren. Rydding: relay → agent (tilkobling lukkes / hendelse målt i AP7) → agent lukker/avviser, eller logger og legger én notis i arbeidsbenken per vertstype (AP8).

| Kant | Kontrakt | Test |
|---|---|---|
| 1 Deploy → CellScaffold | avventer Deploy (BESTILLING.md punkt 2) | test.e2e.staging-deploy |
| 2 CellScaffold → klient | `contract/close-frame.serverRestarting.json` | test.server.close-reason |
| 3 CP-transport → klient | samme, i CellProtocol | test.client.forwards-reason (CP-del) |
| 4 klient → agent | `contract/client-notification.disconnected.json` | test.client.forwards-reason |
| 5–6 agent intern | `contract/agent-feed-status.json` | test.agent.restart-status, test.agent.resubscribe-latency, test.agent.single-fetch, test.no-polling.wakeups |
| agent → meny | `contract/agent-feed-status.json` (statuslinje) | test.gui.parity |
