# Neurons · .

refreshed 2026-12-21 · c0d879f275be

- `Makefile:1` sets `BUF ?= npx --yes @bufbuild/buf`: buf is not vendored, so every target shells out to npx and needs the network on a cold cache. Pass `BUF=buf` when a buf binary is on PATH.
- `make check` (`Makefile:177`) runs `lint gen build`, then `git diff --exit-code --stat gen/`; that stale-generated-code gate is the same one TANK's check runs.
- `make gen` (`Makefile:159`) depends on `tools` (`Makefile:138`), which installs the pinned generators into `.tools/bin/` and `.tools/node_modules/.bin/` and protoc into `.tools/protoc/bin/`. Run `make tools` before `buf generate` directly, or the local plugins are missing.
- Pins live in `Makefile`: protoc 29.3 (`Makefile:121`), protoc-gen-go v1.36.4 (`Makefile:140`), protoc-gen-connect-go v1.18.1 (`Makefile:142`), protoc-gen-es v2.2.3 (`Makefile:144`). `buf.gen.yaml:206-228` runs every plugin from `.tools/`, not from buf.build.
- `buf.gen.yaml` writes `gen/go` (`paths=source_relative`), `gen/ts/src` (`target=ts`, `import_extension=js`) and `gen/python` (python and pyi builtins). Managed mode overrides `go_package_prefix` to `github.com/tactical-agent-neural-knowledge/contracts/gen/go` (`buf.gen.yaml:195-199`), matching the module path in `go.mod` (go 1.26).
- Generated sources are tracked on purpose: `.gitignore` excludes only `node_modules/`, `gen/ts/dist/`, `gen/ts/*.tgz`, `__pycache__/` and `.tools/`.
- `buf.yaml` is v2 with one module at `proto`; lint is `STANDARD` except `PACKAGE_VERSION_SUFFIX`; breaking is `FILE`, so moving a message to another file is breaking even when field numbers are unchanged.
- `make breaking` (`Makefile:167`) runs `buf breaking --against '.git#branch=main'`, which needs a local `main`. TANK's check (`.tank/checks.yaml`) fetches `origin main:main` first, because PR checkouts have no local main.
- `.tank/checks.yaml` is TANK's check on every push: `make tools`, `make lint`, `make breaking`, `npx --yes @bufbuild/buf generate && git diff --exit-code --stat gen/`, `go build ./...`, then `npm run build` in `gen/ts`. Secret scanning runs there too (`neuralsecurity`).
- `wire/` is a Go test package, not generated code: its tests import `gen/go` and round-trip messages through `proto.Marshal`, so `go test ./wire/` fails whenever the Go bindings drift from `proto/`.
- Consumers vendor this repo: api and agent-control run `go build -mod=vendor` (GOFLAGS=-mod=mod in a sandbox ignores vendor/); sdk-ts and agent-runner sync with `scripts/sync-contracts.sh`, which needs the full 40-character sha (`CONTRACTS_REPO=<local clone>` works). (learned 2026-11-30, run 385865649083916002)
- `make` is at `/usr/bin/make` in this sandbox, but older sandboxes lacked it; without it, run the underlying `npx --yes @bufbuild/buf` and `go` commands directly.

## Verified

- `npx --yes @bufbuild/buf lint` — passed (exit 0)
- `go build ./...` — passed (exit 0)
- `go test ./wire/` — passed

## Learned in runs
- The sandbox has no terraform and is aarch64: fetch https://releases.hashicorp.com/terraform/1.9.8/terraform_1.9.8_linux_arm64.zip and run `terraform fmt -recursive` before pushing infra (modules/platform-iam/main.tf), since aligning `=` by hand keeps failing TANK's terraform fmt check. (learned 2026-12-17, run 391848180770407931)
- api's `make test` runs `go test -race`, which needs cgo, and the arm64 agent sandbox has no gcc or root; fetch zig-linux-aarch64 (unpack the .tar.xz with python3's tarfile, since there is no xz) and `go env -w CC="<zig> cc" CGO_ENABLED=1` (Makefile test target). (learned 2026-12-19, run 392728617504061719)
