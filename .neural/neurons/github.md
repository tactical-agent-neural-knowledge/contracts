# Neurons · .github

refreshed 2026-11-30 · 0a1e99adecc5

- One workflow remains: `.github/workflows/ci.yml`, triggered on push to `main` and `v*` tags. `security.yml` is gone; secret scanning runs in TANK (`.tank/checks.yaml`, `neuralsecurity: {scanners: [secrets]}`).
- The only job, `publish-ts`, runs `if: github.event_name == 'push'` and does not wait for the checks; TANK runs them beside it.
- `publish-ts` sets the version in `gen/ts`: `0.0.0-canary.<12-char sha>` with dist-tag `canary` on main pushes, and the tag's own version with dist-tag `latest` on `v*` tags.
- Publishing goes to `https://npm.pkg.github.com` under the `@tactical-agent-neural-knowledge` scope, authenticated with `github.token` (`packages: write`).
- The checks that used to live in this workflow (buf lint, breaking, stale-gen gate, go build, tsc) are the "check" job in `.tank/checks.yaml`, which posts the "TANK checks" check run; they are not GitHub Actions jobs.
- A pull request from a fork runs TANK's checks only when its author is an organization member (`.tank/checks.yaml` header).
- Guardrail [platform:2] refuses any pull request that changes a workflow file or anything under `.github/`, so a change here cannot ship through an agent pull request.
- `ci.yml`'s `concurrency` group is per ref with `cancel-in-progress: true`, so a newer push to main cancels a publish still running.

## Verified

- `npx --yes @bufbuild/buf lint` — passed (exit 0), run from the repository root; it lints `proto/`, not the workflow YAML, which no command here parses.
