# Neurons · .

refreshed 2026-11-30 · 0a1e99adecc5

- `Makefile:1` sets `BUF ?= npx --yes @bufbuild/buf`: buf is not vendored, so every target shells out to npx and needs the network on a cold cache. Pass `BUF=buf` when a buf binary is on PATH.
- `make check` (`Makefile:41`) runs `lint gen build`, then `git diff --exit-code --stat gen/` (`Makefile:42`). TANK's check job (`.tank/checks.yaml`) runs the same gates as separate steps, with `npx --yes @bufbuild/buf generate` in place of `make gen`.
- `make gen` depends on `tools` (`Makefile:23`), which installs the pinned generators into `.tools/bin/` and `.tools/node_modules/.bin/` (`Makefile:10–20`). Run `make tools` before calling `buf generate` directly, or the local plugins are missing.
- Pins: protoc-gen-go v1.36.4 (`Makefile:12`), protoc-gen-connect-go v1.18.1 (`Makefile:14`), protoc-gen-es v2.2.3 (`Makefile:16`), protoc 29.3 for the Python and pyi builtins (`Makefile:3`). `buf.gen.yaml` runs every plugin from `.tools/`, not on buf.build.
- Output: `gen/go` (`paths=source_relative`), `gen/ts/src` (`target=ts`, `import_extension=js`), `gen/python` (python and pyi builtins). Generated sources are tracked on purpose; `.gitignore` excludes only `node_modules/`, `gen/ts/dist/`, `gen/ts/*.tgz`, `__pycache__/` and `.tools/`.
- `buf.gen.yaml:3–7` turns on managed mode and overrides `go_package_prefix` to `github.com/tactical-agent-neural-knowledge/contracts/gen/go`.
- `buf.yaml` is v2 with one module at `proto`; lint is `STANDARD` except `PACKAGE_VERSION_SUFFIX`; breaking is `FILE`, so moving a message to another file is breaking even when field numbers are unchanged.
- `make breaking` (`Makefile:31`) runs `buf breaking --against '.git#branch=main'`, which needs a local `main`. TANK's check fetches `origin main:main` first (`.tank/checks.yaml`), because PR checkouts have no local main.
- `.tank/checks.yaml` decides the "TANK checks" check run: generators, buf lint, breaking, generated code current, go build, TypeScript build, and a secrets scan. Editing `.github/` in a pull request is refused by TANK's guardrails.
- Where `make` is missing, run its underlying commands directly. `.neural/map.yaml`'s `commands:` block still lists `make` targets, and that file is generated.
- `README.md` states the compatibility rule: additive first (add fields, ship every client, then remove). `buf breaking` enforces the wire half; the stale-gen gate enforces the generated half.

## Verified

- `npx --yes @bufbuild/buf lint` — passed (exit 0)
- `go build ./...` — passed
- `go vet ./...` — passed

## Learned in runs
- Consumers of contracts (api, agent-control) vendor it: GOFLAGS=-mod=mod in the sandbox ignores vendor/, so use `go build -mod=vendor`; sdk-ts and agent-runner sync with scripts/sync-contracts.sh needing the full 40-char sha (CONTRACTS_REPO=<local clone> works). (learned 2026-11-30, run 385865649083916002)
- To run api DB-backed tests without pgvector, copy api to /tmp, strip vector(1024), CREATE EXTENSION vector and hnsw lines from internal/store/migrations, start initdb Postgres 17 from /usr/lib/postgresql/17/bin on a port, and set TANK_TEST_DATABASE_URL. (learned 2026-11-30, run 385865649083916002)
