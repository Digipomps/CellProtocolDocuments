# AP7 — hvilke hendelser relayene ser (måling 1, 2026-12-17)

Målt med `ps -axo pid,ppid,lstart,rss,command` på Kjetils Mac. Ingen prosess er drept eller startet for målingen.

| Tid (Oslo) | Relayer | Fordeling etter forelder |
|---|---|---|
| ca. 10:20 | 25 (241 MiB) | Codex app-server pid 3715: 10; Claude.app pid 43149: 2; resten Claude Code-økter |
| 14:33 | 11 | Claude Code (`claude-code-fixed/.../claude`): 6, én per økt; Claude.app 43149: 2 (via `Helpers/disclaimer`, startet 16.12 05:39); Codex app-server pid 82785 (startet 17.12 13:33:40): 1 |

Funn:
1. Codex app-server pid 3715 er borte; de ti relayene den holdt er borte med den. Ny app-server (82785) har én. Relayene går altså ned når verten går ned (stdin-EOF / foreldre-exit, relay `main.swift:93`, `:116–126`), slik koden sier.
2. En Claude Code-økt holder én relay så lenge økt-prosessen lever, også når økta står ubrukt (pid 52718, forelder 52690, startet 16.12 11:51).
3. Claude.app (skrivebord) holder to relayer fra oppstart 16.12 05:39, uavhengig av samtaler.
4. Ikke målt ennå: om Codex app-server starter én relay per tråd og holder dem til app-serveren avsluttes (tallet 10 hos 3715 tyder på det), og om noen vert gir en hendelse når en tråd lukkes mens vertsprosessen lever. MCP-protokollen har ingen slik melding; relayen ser bare stdin-EOF.

Foreløpig slutning (til G3): relayene lekker ikke, de lever like lenge som vertsprosessen. Det som hoper seg opp er relayer for tråder/økter verten holder i live. For de vertstypene finnes ingen pålitelig hendelse i dag → `relay-cleanup.report-if-no-event` (Kjetils svar 4): grundig logg og én notis i arbeidsbenken per vertstype.
