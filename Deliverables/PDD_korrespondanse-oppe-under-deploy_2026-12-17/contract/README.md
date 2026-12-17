# Kontrakter

Tre grenser denne PDD-en endrer. Hver fil er både beskrivelse og testgrunnlag: testene i FORMAALSSPEC §5 leser verdiene herfra.

| Fil | Grense | Hvem skriver / leser |
|---|---|---|
| `close-frame.serverRestarting.json` | CellScaffold broinngang → klientens WebSocket | CellScaffold `AuthenticatedBridgeIngress.shutdown()` skriver; CellProtocol `LightweightBridgeTransport` leser og gir videre (i dag kastes kode og grunn: `urlSession(_:webSocketTask:didCloseWith:reason:)` kaller bare `requestDisconnect(notify:)`) |
| `client-notification.disconnected.json` | korrespondanseklienten → agenten (MCP over stdio) | klienten skriver; `MCPCorrespondenceSource.received` leser |
| `agent-feed-status.json` | agentens kilde → utfallssaker og menyen | agenten skriver; `ChallengeInboxService` og menyen leser |
