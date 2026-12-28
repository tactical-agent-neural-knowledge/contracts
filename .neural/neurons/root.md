# Neurons · .

refreshed 2026-12-28 · 9824eb40e6a1

- `Makefile:1` sets `BUF ?= npx --yes @bufbuild/buf`: buf is not vendored, so every target shells out to npx and needs the network on a cold cache. Pass `BUF=buf` when a buf binary is on PATH.
- `make check` (`Makefile:59`) runs `lint gen build`, then `git diff --exit-code --stat gen/` (`Makefile:60`); that stale-generated-code gate is the same one TANK's check runs.
- `make gen` (`Makefile:41`) depends on `tools` (`Makefile:20`), which installs the pinned generators into `.tools/bin/` and `.tools/node_modules/.bin/`. Run `make tools` before `buf generate` directly, or the local plugins are missing.
- Pins: protoc 29.3 (`Makefile:3`), protoc-gen-go v1.36.4 (`Makefile:22`), protoc-gen-connect-go v1.18.1 (`Makefile:24`), protoc-gen-es 2.2.3 (`Makefile:26`). `buf.gen.yaml` says every plugin runs locally from `.tools/`, not on buf.build, so output stays byte-identical to the pinned versions.
- `make tools` fetches protoc from Maven Central first, then GitHub, and uses it only when its sha256 matches (`Makefile:27-38`); a 618 from github.com will not stop the build.
- `buf.gen.yaml:3-6` overrides `go_package_prefix` to `github.com/tactical-agent-neural-knowledge/contracts/gen/go`, matching `go.mod` (module path, `go 1.26`).
- Generated sources are tracked on purpose: `.gitignore` excludes only `node_modules/`, `gen/ts/dist/`, `gen/ts/*.tgz`, `__pycache__/` and `.tools/`. `gen/` holds `go`, `python` and `ts`.
- `buf.yaml` is v2 with one module at `proto`; lint is `STANDARD` except `PACKAGE_VERSION_SUFFIX`; breaking is `FILE`, so moving a message to another file is breaking even when field numbers are unchanged.
- `make breaking` (`Makefile:49`) runs `buf breaking --against '.git#branch=main'`, which needs a local `main`. TANK's check fetches `origin main:main` first, because PR checkouts have no local main.
- `.tank/checks.yaml` is TANK's job on every push and PR: `make tools`, `make lint`, `make breaking`, `npx --yes @bufbuild/buf generate && git diff --exit-code --stat gen/`, `go build ./...`, then `npm run build` in `gen/ts`. Secret scanning runs there too (`neuralsecurity`).
- `wire/` is a Go test package, not generated code: its tests import `gen/go` and round-trip messages through `proto.Marshal`, so `go test ./wire/` fails whenever the Go bindings drift from `proto/`.
- Consumers vendor this repo: api and agent-control run `go build -mod=vendor` (GOFLAGS=-mod=mod in a sandbox ignores vendor/); sdk-ts and agent-runner sync with `scripts/sync-contracts.sh`, which needs the full 40-character sha (`CONTRACTS_REPO=<local clone>` works). (learned 2026-11-30, run 385865649083916002)
- The first `go test ./wire/` in a cold sandbox downloads modules and can exceed a 2-minute shell timeout; rerun with a longer timeout rather than reading the failure as a code problem.
- `make` is sometimes absent in agent sandboxes. Without it, run the underlying `npx --yes @bufbuild/buf` and `go` commands directly.

## Verified

- `go build ./...` — passed (exit 0)
- `go test ./wire/` — passed
