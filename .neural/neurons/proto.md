# Neurons · proto

refreshed 2026-12-28 · 9824eb40e6a1

- 67 `.proto` files under `proto/tank/<domain>/v1/`, one package per domain; some domains split by concern (`assets/v1` has six files, `channel/v1` and `review/v1` three each, `files/v1` two). The `v1` suffix is the repo convention (`CLAUDE.md` "Decided"); `buf.yaml` excepts `PACKAGE_VERSION_SUFFIX` from lint.
- `proto/tank/agentctl/v1/agentctl.proto` is the runner ↔ control-plane contract: `RunnerService` (line 1694) is the runner-facing service, `ControlService` (line 2048) the other side, and `RunContext` (line 95) the message every sandbox receives.
- `RunContext` carries `git_proxy_url` (field 38, line 173), `guardrails` (field 39, `tank.guardrails.v1.Guardrail`, line 177), `infra_connections` (field 40, line 180) and `acceptance_first` (field 48, line 215). Check the message's highest field number before adding one; never reuse a number.
- `PushBranch` (rpc, `agentctl.proto:1698`; comment block at line 446) is the one way a commit leaves the sandbox: the runner streams a git bundle and the control plane applies it. The sandbox's no-credential rule is TANK guardrail [platform:1], not something the proto enforces.
- `RunReconstruct3D` and `RunGetReconstruction` (rpcs, `agentctl.proto:1795-1796`) are the agent's camera-to-3D calls, with `RunReconstruct3DRequest` at line 1201; the camera pipeline itself is `ReconstructService` in `proto/tank/vision/v1/vision.proto:286`.
- `WarmService` (line 3569) and `ActivityService` (line 3603) also live in `agentctl.proto`.
- `proto/tank/agent/v1/agent.proto`: `RUN_STATE_BLOCKED = 19` (line 29); the `RenewRunToken` rpc is at line 822.
- `proto/tank/task/v1/task.proto`: `TASK_STAGE_WAITING_ON_YOU = 8` (line 28) is its own stage, separate from `TASK_STAGE_STUCK`.
- `proto/tank/workspace/v1/workspace.proto`: `WorkspaceSetup.guide_screen` (field 6, line 177) carries the Guide-screen flag; `Preferences.sidebar = 15` (line 398) carries the channel-group layout. `SetSidebar`-style requests reuse `SidebarLayout` at line 520 without changing `Preferences`.
- Two `Theme` messages exist in different packages: `tank.workspace.v1` (`workspace.proto:59`) and `tank.apps.v1` (`apps/v1/apps.proto:54`, used by `App.theme = 8` at line 31). The generated Go names differ by package, so do not assume one type.
- `proto/tank/events/v1/events.proto`: `WorkspaceChannelGroupsUpdated` (line 180) is the event carrying channel-group changes.
- Trap: `buf breaking` runs at `FILE` level (`buf.yaml`), so moving a message to another file is breaking even when field numbers are unchanged.
- Every `.proto` change arrives with the regenerated `gen/go/tank`, `gen/ts/src/tank` and `gen/python/tank` in the same PR; `make check` and TANK's generated-code step both reject a PR where they are stale.
- Round-trip tests in `wire/` exercise these messages through `gen/go`, so a field that is dropped or renumbered shows up there before it reaches a client.

## Verified

- `go build ./...` — passed (exit 0)
- `go test ./wire/` — passed
