# Neurons · proto

refreshed 2026-12-14 · 54f5f6a47657

- 47 `.proto` files under `proto/tank/<domain>/v1/`, one package per domain. The `v1` suffix is the repo convention (`CLAUDE.md` "Decided"); `buf.yaml` excepts `PACKAGE_VERSION_SUFFIX` from lint.
- `proto/tank/agentctl/v1/agentctl.proto` is the runner ↔ control-plane contract: `RunnerService` (line 1598) is the runner-facing service, `ControlService` (line 1943) the other side, and `RunContext` (line 93) the message every sandbox receives.
- `RunContext` carries `git_proxy_url` (field 38, line 171), `guardrails` (field 39, `tank.guardrails.v1.Guardrail`, line 175) and `infra_connections` (field 40, line 178).
- `PushBranch` (rpc, line 1602) is the only path a commit leaves the sandbox. The sandbox holds no credential ([platform:1]); pushes go through TANK's git proxy.
- `WarmService` (line 3051) and `ActivityService` (line 3085) also live in `agentctl.proto`.
- `proto/tank/agent/v1/agent.proto`: `RunState` has `RUN_STATE_BLOCKED = 19` (line 29) and `RUN_STATE_AWAITING_ANSWER = 20` (line 34). `AgentService` (line 792) holds `RenewRunToken` (rpc, line 814).
- `proto/tank/task/v1/task.proto`: `TASK_STAGE_WAITING_ON_YOU = 8` (line 28) is its own stage, separate from `TASK_STAGE_STUCK`; `TASK_RUN_EVENT_WAITING_ON_YOU = 8` (line 341) is the matching run event.
- `proto/tank/workspace/v1/workspace.proto`: `Preferences` (line 291) carries `SidebarLayout sidebar = 15` (line 318); `SidebarLayout` (line 322) and `ChannelGroup` (line 330) are defined beside it. `WorkspaceChannelGroups` (line 449) and the `GetWorkspaceChannelGroups` / `SetWorkspaceChannelGroups` rpcs (lines 828–829) sit in the same file. The `Theme` message here (line 36) is separate from the one in `apps.proto`.
- `proto/tank/events/v1/events.proto`: `WorkspaceChannelGroupsUpdated` (line 180) is the event for `workspace_channel_groups.updated`.
- `proto/tank/apps/v1/apps.proto`: `App` (line 14) has `Theme theme = 8` (line 31); `Theme` is defined at line 54.
- Two `Theme` messages exist in different packages (`tank.workspace.v1` and `tank.apps.v1`); the generated Go names differ by package, so do not assume one type.
- Trap: `buf breaking` runs at `FILE` level (`buf.yaml`), so moving a message to another file is breaking even when field numbers are unchanged.
- Every `.proto` change arrives with the regenerated `gen/go/tank`, `gen/ts/src/tank` and `gen/python/tank` in the same PR; the stale-gen gate (`make check`) and TANK's generated-code step both reject a PR where they are out of date.
- Round-trip tests in `wire/` (`sidebar_test.go`, `theme_test.go`, `taskstage_test.go`, `thinktank_live_test.go`) exercise `Preferences.sidebar`, `App.theme`, `TaskStage` and Think Tank messages through `gen/go`; a field that is dropped or renumbered shows up there before it reaches a client.

## Verified

- `npx --yes @bufbuild/buf lint` — passed (exit 0)
- `go build ./...` — passed
- `go test ./wire/` — passed
