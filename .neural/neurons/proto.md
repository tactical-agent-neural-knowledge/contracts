# Neurons · proto

refreshed 2026-12-21 · c0d879f275be

- 61 `.proto` files under `proto/tank/<domain>/v1/`, one package per domain; some domains split by concern (`assets/v1` has six files, `channel/v1` and `review/v1` three each, `files/v1` two). The `v1` suffix is the repo convention (`CLAUDE.md` "Decided"); `buf.yaml` excepts `PACKAGE_VERSION_SUFFIX` from lint.
- `proto/tank/agentctl/v1/agentctl.proto` is the runner ↔ control-plane contract: `RunnerService` (line 1694) is the runner-facing service, `ControlService` (line 2048) the other side, and `RunContext` (line 95) the message every sandbox receives.
- `RunContext` carries `git_proxy_url` (field 38, line 173), `guardrails` (field 39, `tank.guardrails.v1.Guardrail`, line 177), `infra_connections` (field 40, line 180) and fields up to 48 (`acceptance_first`, line 215); a new field takes the next free number.
- `PushBranch` (rpc, `agentctl.proto:1698`) is the only path a commit leaves the sandbox. The sandbox holds no credential ([platform:1]); pushes go through TANK's git proxy.
- `RunReconstruct3D` and `RunGetReconstruction` (rpcs, `agentctl.proto:1795-1796`) are the agent's camera-to-3D calls, with `RunReconstruct3DRequest` at line 1201; the camera pipeline itself is `ReconstructService` in `proto/tank/vision/v1/vision.proto:165`.
- `WarmService` (line 3156) and `ActivityService` (line 3190) also live in `agentctl.proto`.
- `proto/tank/agent/v1/agent.proto`: `RunState` has `RUN_STATE_BLOCKED = 19` (line 29) and `RUN_STATE_AWAITING_ANSWER = 20` (line 34); the `RenewRunToken` rpc is at line 822.
- `proto/tank/task/v1/task.proto`: `TASK_STAGE_WAITING_ON_YOU = 8` (line 28) is its own stage, separate from `TASK_STAGE_STUCK`; `TASK_RUN_EVENT_WAITING_ON_YOU = 8` (line 341) is the matching run event.
- `proto/tank/workspace/v1/workspace.proto`: `WorkspaceSetup.guide_screen` (line 177) and `channel_id` carry the Guide-screen flag and the channel it opens in; `CreateWorkspaceResponse` returns them as `setup`. `Preferences.sidebar = 15` (line 398) carries the channel-group layout. Its `Theme` (line 59) is a different message from the one in `apps.proto`.
- `proto/tank/apps/v1/apps.proto`: `App.theme = 8` (line 31); `Theme` is defined at line 54.
- Two `Theme` messages exist in different packages (`tank.workspace.v1` and `tank.apps.v1`); the generated Go names differ by package, so do not assume one type.
- `proto/tank/events/v1/events.proto`: `WorkspaceChannelGroupsUpdated` (line 180) is the event carrying channel-group changes.
- Trap: `buf breaking` runs at `FILE` level (`buf.yaml`), so moving a message to another file is breaking even when field numbers are unchanged.
- Every `.proto` change arrives with the regenerated `gen/go/tank`, `gen/ts/src/tank` and `gen/python/tank` in the same PR; `make check` and TANK's generated-code step both reject a PR where they are stale.
- Round-trip tests in `wire/` exercise these messages through `gen/go`, so a field that is dropped or renumbered shows up there before it reaches a client.

## Verified

- `npx --yes @bufbuild/buf lint` — passed (exit 0)
- `go build ./...` — passed (exit 0)
- `go test ./wire/` — passed
