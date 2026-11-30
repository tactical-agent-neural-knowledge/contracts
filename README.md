# contracts

Source of truth for every TANK wire type: Connect RPC services, realtime WebSocket frames, bus events and block
(card) schemas. `proto/tank/<domain>/v1/*.proto` in, generated Go / TypeScript / Python out, committed under `gen/`.

| Package | What |
|---|---|
| `tank.auth.v1` | principals (user / bot / agent), magic link, OIDC code exchange (Google / GitHub / Microsoft / Apple), refresh, gateway token, sessions (`ListSessions` / `RevokeSession` / `AdminRevokeUserSessions`), per-workspace SSO (`Get/SetSsoConfig` oidc \| saml, `StartSso` / `CompleteSso`) |
| `tank.workspace.v1` | workspaces, members, roles, the one-call `GetBootstrap`, profile, preferences (incl. Armor Mode schedule), custom emoji, user groups, channel bookmarks, drafts, scheduled messages |
| `tank.channel.v1` | channels (presented as **Treads**) with the pinned `TreadGoal`, read state, update/archive, per-channel notification preference |
| `tank.search.v1` | Neural Vault message search: `from:/in:/has:/before:/after:` modifiers parsed server-side, plain-text highlights, cursor paging |
| `tank.richtext.v1` | portable `RichText` AST shared by messages and blocks |
| `tank.message.v1` | messages, threads, reactions, read marks, block actions, pins, saved items |
| `tank.blocks.v1` | cards agents post: plan, diff, CI status, approval, tool log, status |
| `tank.presence.v1` | presence incl. **Armor Mode** |
| `tank.files.v1` | presigned uploads, signed downloads |
| `tank.events.v1` | bus event envelope and payloads (incl. `MemberRoleChanged`, `MemberDeactivated`, `WorkspaceSettingsUpdated`, `AuditLogged`, `ExportReady`) |
| `tank.realtime.v1` | gateway `ClientFrame` / `ServerFrame` with resumable cursors |
| `tank.agent.v1` | agent runs, states, scoped session tokens |
| `tank.admin.v1` | `AdminService`: the owner / admin console — members (filters, roles, deactivate / reactivate / remove), invites, channels (archive, set members), `WorkspaceSettings` (name, icon, default channels, who-can-create / invite, per-channel-type retention, guests, `require_sso`, legal hold), audit log, eDiscovery exports, usage, SCIM tokens |

Consumers: Go module `github.com/tactical-agent-neural-knowledge/contracts/gen/go`; TypeScript
vendored from `gen/ts` into `sdk-ts` (`pnpm sync-contracts <sha>`). Nothing is published to npm.

`make check` runs what CI runs. Changes are additive-first: add fields, ship every client, wait for the mobile build to
land, then remove. `buf breaking` enforces the wire half.

## Security

Every push to main and every pull request against this repository is scanned by Neuralsecurity from inside a TANK sandbox: secrets and fixable critical or high dependency vulnerabilities. The verdict is the `neuralsecurity` check on the commit; a finding is also explained where the change is.

Scans run from inside a sandbox whose only way out is the egress proxy.
x
y
z
