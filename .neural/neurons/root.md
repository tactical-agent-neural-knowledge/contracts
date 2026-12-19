# Neurons · .

refreshed 2026-12-14 · 54f5f6a47657

- `Makefile:1` sets `BUF ?= npx --yes @bufbuild/buf`: buf is not vendored, so every target shells out to npx and needs the network on a cold cache. Pass `BUF=buf` when a buf binary is on PATH.
- `make check` runs `lint gen build`, then `git diff --exit-code --stat gen/`; that stale-generated-code gate is the one TANK's check enforces too (`.tank/checks.yaml`, which runs `npx --yes @bufbuild/buf generate` in place of `make gen`).
- `make gen` depends on `tools`, which installs the pinned generators into `.tools/bin/` and `.tools/node_modules/.bin/`. Run `make tools` before calling `buf generate` directly, or the local plugins are missing.
- `make` is often absent in agent sandboxes. Run the underlying commands directly: `npx --yes @bufbuild/buf lint|generate|breaking --against '.git#branch=main'`, `go build ./...`, `go test ./wire/`.
- Pins: protoc-gen-go v1.36.4, protoc-gen-connect-go v1.18.1, protoc-gen-es v2.2.3, protoc 29.3 for the Python and pyi builtins (`Makefile`). `buf.gen.yaml` runs every plugin from `.tools/`, not from buf.build.
- Output: `gen/go` (`paths=source_relative`), `gen/ts/src` (`target=ts`, `import_extension=js`), `gen/python` (python and pyi builtins). Generated sources are tracked on purpose; `.gitignore` excludes only `node_modules/`, `gen/ts/dist/`, `gen/ts/*.tgz`, `__pycache__/` and `.tools/`.
- `buf.gen.yaml` turns on managed mode and overrides `go_package_prefix` to `github.com/tactical-agent-neural-knowledge/contracts/gen/go`; `go.mod` declares the same module path, go 1.26.
- `buf.yaml` is v2 with one module at `proto`; lint is `STANDARD` except `PACKAGE_VERSION_SUFFIX`; breaking is `FILE`, so moving a message to another file is breaking even when field numbers are unchanged.
- `make breaking` runs `buf breaking --against '.git#branch=main'`, which needs a local `main`. TANK's check fetches `origin main:main` first, because PR checkouts have no local main.
- `wire/` is a Go test package, not generated code: its tests import `gen/go` and round-trip messages through `proto.Marshal`, so `go test ./wire/` fails whenever the Go bindings drift from the `.proto` files.
- Consumers vendor this repo: api and agent-control run `go build -mod=vendor` (GOFLAGS=-mod=mod in a sandbox ignores vendor/); sdk-ts and agent-runner sync with `scripts/sync-contracts.sh`, which needs the full 40-character sha (`CONTRACTS_REPO=<local clone>` works). (learned 2026-11-30, run 385865649083916002)

## Verified

- `npx --yes @bufbuild/buf lint` — passed (exit 0)
- `go build ./...` — passed
- `go test ./wire/` — passed

## Learned in runs
- The sandbox has no terraform and is aarch64: fetch https://releases.hashicorp.com/terraform/1.9.8/terraform_1.9.8_linux_arm64.zip and run `terraform fmt -recursive` before pushing infra (modules/platform-iam/main.tf), since aligning `=` by hand keeps failing TANK's terraform fmt check. (learned 2026-12-17, run 391848180770407931)
- open_pull_request's `make test` runs `go test -race`, which needs cgo, and the sandbox has no C compiler and read-only PATH dirs: extract zig (aarch64; unpack with /opt/py/bin/python tarfile since xz is missing) into $HOME, write $HOME/bin/cc and c++ wrappers, then `go env -w CC=... CXX=... CGO_ENABLED=1`. (learned 2026-12-19, run 392690480729825265)
