# Dataflyt — medlemsbevis

```
Søker ──membership.eid.start──▶ GroupMembershipCell ──ticket──▶ EIDConsentTickets
Søker ──membership.eid.consent─▶ OIDC (ID-porten / test-IdP) ──id_token──▶ EIDAuthenticationProvider
EIDAuthenticationProvider ──(gruppepseudonym, aldri subjekt)──▶ GroupMembershipRegister
GroupMembershipRegister ──ny / flytting──▶ OrganizationVault (membership.admit) ──signert bevis──▶ Søker
Søker ──membership.moderator.request──▶ GroupMembershipCell ──kø──▶ Moderator ──moderation.admit (passkey)──▶ OrganizationVault
OrganizationVault ──statusliste──▶ CredentialStatusRegistry (speil på hver node)
Medlem ──bevis──▶ Celle med Agreement ──ProvedClaimCondition + TrustedIssuer + status──▶ tilgang / nei
Medlem ──membership.leave──▶ GroupMembershipRegister (sletter pseudonym) + OrganizationVault (membership.revoke)
```

| Kant | Endepunkt / hendelse | Kontrakt |
|---|---|---|
| start, consent, move, leave, request, withdraw | `membership.*` | `contract/membership-cell.v1.json` |
| admit, reject, revoke | `moderation.*` | `contract/membership-cell.v1.json` |
| eID-kall | `/eid/start`, `/eid/callback` | CellScaffold `Documentation/EID.md` |
| signering | `membership.admit`, `membership.revoke` | `OrganizationVault` (CellProtocol) |
| statusliste | `OrganizationRoleStatusList` | `OrganizationRoles.swift` |
| tilgang | `ProvedClaimCondition` | `org.membership.access-matrix.json` |
