# Kontraktutkast (navn kan endres i AP1)

- Versjon: `id`, `number`, `configuration`, `author`, `createdAt`, `basedOn`, `state` (utkast eller publisert tidligere).
- Lager: `draft`, `publishedVersion`, `versions` (bare tillegg).
- Handlinger: `saveDraft(expectedVersion)`, `approve(version)`, `publish(version)`, `restore(version)`.
- Avtale: `editors`, `approvers`, `rule` (`one`, `another`, `all`, `atLeast(n)`), `conditions`.
- Vilkår: `requiresValidatedApproval(dataKind)`, `retainUntil(recordKind, rule)`.
- Avslag: `notAuthorized`, `staleVersion`, `approvalMissing`, `retained(until, reason)`, `invalidConfiguration`.

Dagens nøkler `editableCellConfigurationState`, `applyEditableCellConfiguration` og `resetEditableCellConfiguration` beholdes. `reset` blir tilbakegang til standard som ny versjon, ikke sletting.
