# Neurons · proto

refreshed 2026-12-07 · fb0e6d6d2d8a

- 46 `.proto` files under `proto/tank/<domain>/v1/`, one package per domain. The `v1` suffix is the repo convention (`CLAUDE.md` "Decided"); `buf.yaml` excepts `PACKAGE_VERSION_SUFFIX` from lint.
- `proto/tank/agentctl/v1/agentctl.proto` is the runner ↔ control-plane contract: `RunnerService` (line 1418) is the runner-facing service, `ControlService` (line 1751) the other side, and `RunContext` (line 92) the message every sandbox receives.
- `RunContext` carries `git_proxy_url` (field 38, line 170), `guardrails` (field 39, `tank.guardrails.v1.Guardrail`, line 174) and `infra_connections` (field 40, line 177).
- `PushBranch` (rpc, line 1422) is the only path a commit leaves the sandbox. The sandbox holds no credential ([platform:1]); pushes go through TANK's git proxy.
- `WarmService` (line 2845) and `ActivityService` (line 2879) also live in `agentctl.proto`.
- `proto/tank/agent/v1/agent.proto`: `RunState` (line 7) has `RUN_STATE_BLOCKED = 19` (line 29) and `RUN_STATE_AWAITING_ANSWER = 20` (line 34). `AgentService` (line 784) holds `RenewRunToken` (rpc, line 806).
- `proto/tank/workspace/v1/workspace.proto`: `Preferences` (line 291) carries `SidebarLayout sidebar = 15` (line 318); `SidebarLayout` (line 322) and `ChannelGroup` (line 330) are defined beside it. The `Theme` message here (line 36) is separate from the one in `apps.proto`.
- `proto/tank/apps/v1/apps.proto`: `App` (line 14) has `Theme theme = 8` (line 31); `Theme` is defined at line 54.
- Two `Theme` messages exist in different packages (`tank.workspace.v1` and `tank.apps.v1`); the generated Go names differ by package, so do not assume one type.
- Trap: `buf breaking` runs at `FILE` level (`buf.yaml`), so moving a message to another file is breaking even when field numbers are unchanged.
- Every `.proto` change arrives with the regenerated `gen/go/tank`, `gen/ts/src/tank` and `gen/python/tank` in the same PR; the stale-gen gate (`Makefile:59`, `check`) and TANK's generated-code step both reject a PR where they are out of date.
- Round-trip tests in `wire/` (`sidebar_test.go`, `theme_test.go`) marshal `Preferences.sidebar` and `App.theme` through `gen/go`; a field that is dropped or renumbered shows up there before it reaches a client.

## Verified

- `npx --yes @bufbuild/buf lint` — passed (exit 0)
- `go build ./...` — passed
- `go test ./wire/` — passed
