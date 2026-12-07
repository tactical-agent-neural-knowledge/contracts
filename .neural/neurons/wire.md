# Neurons · wire

refreshed 2026-12-07 · fb0e6d6d2d8a

- `wire/` is a Go test package (`package wire`) with no production code: it checks that messages survive `proto.Marshal` and `proto.Unmarshal` through the committed bindings in `gen/go`.
- `wire/sidebar_test.go` (`TestSidebarLayoutSurvivesTheWire`) round-trips `workspacev1.Preferences.Sidebar`: channel groups with their `ChannelIds`, and the collapsed section ids. A person with no layout must read back a nil sidebar.
- `wire/theme_test.go` (`TestAppThemeSurvivesTheWire`) round-trips `appsv1.App.Theme` (accent, accent dark, tagline). An app with no theme must read back a nil theme.
- Both tests import `gen/go/tank/<domain>/v1`; they fail to compile when a message or field is renamed or removed in `proto/`, and fail at run time when a field is dropped or renumbered, so regenerate `gen/go` before running them.
- Add a round-trip test here when a new field is added to a message that clients depend on for display; these tests are the only place that exercises the generated Go code's marshalling at runtime.
- The package has no `_test` helpers and no build tags; `go test ./wire/` runs both tests in under a second.

## Verified

- `go test ./wire/` — passed
- `go build ./...` — passed
