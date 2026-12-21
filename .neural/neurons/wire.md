# Neurons · wire

refreshed 2026-12-21 · c0d879f275be

- `wire/` is a Go test package (`package wire`) with no production code: 18 `_test.go` files that check messages survive `proto.Marshal` and `proto.Unmarshal` through the committed bindings in `gen/go`.
- `wire/guidescreen_test.go` (`TestGuideScreenRoundTrip`) round-trips `CreateWorkspaceResponse.setup`: the Guide-screen flag, the channel id and the setup state.
- `wire/reconstruct_run_test.go` (`TestRunReconstructionSurvivesTheWire`) round-trips the agent's camera-to-3D request (`RunReconstruct3DRequest`: file ids, mode, hint) and the `RunGetReconstructionResponse` carrying a `vision` `Reconstruction`.
- `wire/sidebar_test.go` (`TestSidebarLayoutSurvivesTheWire`) round-trips `workspacev1.Preferences.Sidebar`; `wire/theme_test.go` (`TestAppThemeSurvivesTheWire`) round-trips `appsv1.App.Theme`.
- `wire/taskstage_test.go` (`TestWaitingOnYouIsItsOwnStageOnTheWire`) checks that `TASK_STAGE_WAITING_ON_YOU` survives as its own stage, distinct from `TASK_STAGE_STUCK`.
- Think Tank tests (`thinktank_live_test.go`, `thinktank_shared_asset_test.go`, `thinktank_effects_test.go`, `thinktank_in_call_test.go`), Neural tests (`neural_studio_test.go`, `neural_video_test.go`, `neural_embed_test.go`, `library_neural_test.go`, `library_agent_test.go`), capture and live photo (`capture_test.go`, `live_photo_test.go`) and speech (`speech_words_test.go`, `speech_dictation_test.go`) cover the other domains.
- Each test imports `gen/go/tank/<domain>/v1`, so a message or field renamed or removed in `proto/` fails to compile; regenerate `gen/go` before running them.
- Add a round-trip test here when a new field is added to a message that clients depend on for display; these tests are where the generated Go marshalling is exercised at runtime.
- The package has no build tags; `go test ./wire/` runs all 18 files.

## Verified

- `go test ./wire/` — passed
- `go build ./...` — passed (exit 0)
