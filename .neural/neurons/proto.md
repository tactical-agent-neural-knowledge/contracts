# Neurons · proto

refreshed 2026-11-30 · 0a1e99adecc5

- 43 `.proto` files, one per domain directory: `proto/tank/<domain>/v1/`, one package per domain. The `v1` suffix is the repo convention (`CLAUDE.md` "Decided"); `buf.yaml` excepts `PACKAGE_VERSION_SUFFIX` from lint.
- `proto/tank/agentctl/v1/agentctl.proto` is the runner ↔ control-plane contract: `RunnerService` (line 1392) is the runner-facing service, `ControlService` (line 1718) the other side, and `RunContext` (line 92) the message every sandbox receives. The comment at lines 1390–1391 says `RunnerService` is the only network surface the sandbox may reach besides the LLM gateway.
- `RunContext` carries `git_proxy_url` (field 38, line 170), `guardrails` (39, `tank.guardrails.v1.Guardrail`, line 174) and `infra_connections` (40, `InfraConnectionBrief`, line 177).
- `PushBranch` (rpc, line 1396) is the runner's streamed push. The sandbox holds no credential ([platform:1]); pushes go through TANK's git proxy.
- `WarmService` (line 2803) and `ActivityService` (line 2837) are also in `agentctl.proto`.
- `proto/tank/agent/v1/agent.proto`: `RunState` (line 7) has `RUN_STATE_BLOCKED = 19` (line 29) and `RUN_STATE_AWAITING_ANSWER = 20` (line 34). `AgentService` (line 775) holds `RenewRunToken` (rpc line 797) and `EnsureAgentTread` (rpc line 858); `TreadSettings` (line 477) and `TreadMetrics` (line 527) are defined here, not in `workspace.proto`.
- `proto/tank/workspace/v1/workspace.proto`: `Workspace` (line 20) and `WorkspaceService` (line 756).
- `proto/tank/infra/v1/infra.proto`: `Provider` (line 17) runs from `PROVIDER_AWS = 1` (line 19) to `PROVIDER_TEST_LOGIN = 7` (line 35).
- `proto/tank/guardrails/v1/guardrails.proto`: `GuardrailKind` (line 17) runs from `GUARDRAIL_KIND_RULE = 1` to `GUARDRAIL_KIND_TOOLS = 7` (line 32). `Strength` (line 42) ends at `STRENGTH_VERY_STRONG = 4` (line 47), which its comment says is refused at push time. The rpc `ExtractGuardrails` (line 189) proposes guardrails from document text.
- `proto/tank/ai/v1/ai.proto`: `AiService` (line 546); `workspace_id` is field 3 (line 257); `AddToAtlasRequest` (line 329) turns a conversation file into an Atlas page.
- `proto/tank/board/v1/board.proto` defines `PutObjectsRequest` (line 235), `RequestChangeRequest` (line 268) and `DeriveDiagramRequest` (line 578).
- `proto/tank/platform/v1/platform.proto`: `MarkupChange` (line 249) is one row of a workspace's markup schedule; `SetWorkspaceMarkupRequest` (line 774) carries it.
- Every `.proto` change arrives with the regenerated `gen/go/tank`, `gen/ts/src/tank` and `gen/python/tank` in the same PR; the stale-gen gate at `Makefile:42` and TANK's generated-code step both reject a PR where they are out of date.
- Trap: `buf breaking` runs at `FILE` level (`buf.yaml`), so moving a message to another file is breaking even when field numbers are unchanged.

## Verified

- `npx --yes @bufbuild/buf lint` — passed (exit 0)
- `go build ./...` — passed
- `go vet ./...` — passed
