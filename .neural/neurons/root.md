# Neurons · .

refreshed 2026-12-07 · fb0e6d6d2d8a

- `Makefile:1` sets `BUF ?= npx --yes @bufbuild/buf`: buf is not vendored, so every target shells out to npx and needs the network on a cold cache. Pass `BUF=buf` when a buf binary is on PATH.
- `make check` (`Makefile:59`) runs `lint gen build`, then `git diff --exit-code --stat gen/`; that stale-generated-code gate is the one TANK's check enforces too (`.tank/checks.yaml`, which runs `npx --yes @bufbuild/buf generate` in place of `make gen`).
- `make gen` (`Makefile:41`) depends on `tools`, which installs the pinned generators into `.tools/bin/` and `.tools/node_modules/.bin/` (`Makefile:20–27`). Run `make tools` before calling `buf generate` directly, or the local plugins are missing.
- `make` is often absent in agent sandboxes. Run the underlying commands directly: `npx --yes @bufbuild/buf lint|generate|breaking --against '.git#branch=main'`, `go build ./...`, `go test ./wire/`.
- Pins: protoc-gen-go v1.36.4, protoc-gen-connect-go v1.18.1, protoc-gen-es v2.2.3, protoc 29.3 for the Python and pyi builtins (`Makefile:3`). `buf.gen.yaml:16–34` runs every plugin from `.tools/`, not from buf.build.
- Output: `gen/go` (`paths=source_relative`), `gen/ts/src` (`target=ts`, `import_extension=js`), `gen/python` (python and pyi builtins). Generated sources are tracked on purpose; `.gitignore` excludes only `node_modules/`, `gen/ts/dist/`, `gen/ts/*.tgz`, `__pycache__/` and `.tools/`.
- `buf.gen.yaml:3–7` turns on managed mode and overrides `go_package_prefix` to `github.com/tactical-agent-neural-knowledge/contracts/gen/go`; `go.mod` declares the same module path, go 1.26.
- `buf.yaml` is v2 with one module at `proto`; lint is `STANDARD` except `PACKAGE_VERSION_SUFFIX`; breaking is `FILE`, so moving a message to another file is breaking even when field numbers are unchanged.
- `make breaking` (`Makefile:49`) runs `buf breaking --against '.git#branch=main'`, which needs a local `main`. TANK's check fetches `origin main:main` first, because PR checkouts have no local main.
- `wire/` is a Go test package, not generated code: its tests import `gen/go` and round-trip messages through `proto.Marshal`, so `go test ./wire/` fails whenever the Go bindings drift from the `.proto` files.
- Consumers vendor this repo: api and agent-control run `go build -mod=vendor` (GOFLAGS=-mod=mod in a sandbox ignores vendor/); sdk-ts and agent-runner sync with `scripts/sync-contracts.sh`, which needs the full 40-character sha (`CONTRACTS_REPO=<local clone>` works). (learned 2026-11-30, run 385865649083916002)

## Verified

- `npx --yes @bufbuild/buf lint` — passed (exit 0)
- `go build ./...` — passed
- `go test ./wire/` — passed
