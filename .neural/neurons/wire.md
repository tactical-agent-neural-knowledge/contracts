# Neurons · wire

refreshed 2026-12-28 · 9824eb40e6a1

- `wire/` is a Go test package (`package wire`) with no production code: 25 `_test.go` files that check messages survive `proto.Marshal` and `proto.Unmarshal` through the committed bindings in `gen/go`. The tests share one `roundTrip` helper (used in `wire/git_test.go`).
- `wire/git_test.go` covers TANK git: `TestGitRepositorySurvivesTheWire` (backend, KMS key, mirror state), `TestPushInspectionSurvivesTheWire` (a refused push keeps its findings and actor), `TestGitDrillAndPullRequestSurviveTheWire`, `TestRunPullRequestCallsSurviveTheWire` and `TestRunGetPullRequestSurvivesTheWire`.
- `wire/editor_*_test.go` cover the editor: acceptance (`TestAcceptanceSurvivesTheWire`), executions and git-push notices (`TestEditorExecutionsSurviveTheWire`, `TestNotifyGitPushSurvivesTheWire`), infra signals, line insights, co-edit, change review, sandbox Neural, prefs, code and pull-request review, blame, terminal and tool sessions.
- `wire/reconstruct_run_test.go` (`TestRunReconstructionSurvivesTheWire`) round-trips the agent's camera-to-3D request (`RunReconstruct3DRequest`: file ids, mode, hint) and the `RunGetReconstructionResponse` carrying a `vision` `Reconstruction`; `TestDraftModelSurvivesTheWire` covers the draft model.
- `wire/guidescreen_test.go` (`TestGuideScreenRoundTrip`) round-trips `CreateWorkspaceResponse.setup`: the Guide-screen flag, the channel id and the setup state.
- `wire/sidebar_test.go` (`TestSidebarLayoutSurvivesTheWire`) round-trips `workspacev1.Preferences.Sidebar`; `wire/theme_test.go` (`TestAppThemeSurvivesTheWire`) round-trips `appsv1.App.Theme`.
- `wire/taskstage_test.go` (`TestWaitingOnYouIsItsOwnStageOnTheWire`) checks that `TASK_STAGE_WAITING_ON_YOU` survives as its own stage, distinct from `TASK_STAGE_STUCK`.
- Think Tank tests (`thinktank_live_test.go`, `thinktank_shared_asset_test.go`, `thinktank_effects_test.go`, `thinktank_in_call_test.go`) cover live transcripts, notes as an Atlas page with task blocks, shared assets and in-call events; `TestGuestSharedAssetSurvivesTheWire` covers guests.
- Neural and library tests (`neural_studio_test.go`, `neural_video_test.go`, `neural_embed_test.go`, `library_neural_test.go`, `library_agent_test.go`), capture and live photo (`capture_test.go`, `live_photo_test.go`) and speech (`speech_words_test.go`, `speech_dictation_test.go`) cover the other domains.
- Each test imports `gen/go/tank/<domain>/v1`, so a message or field renamed or removed in `proto/` fails to compile; regenerate `gen/go` before running them.
- Add a round-trip test here when a new field is added to a message that clients depend on for display; these tests are where the generated Go marshalling is exercised at runtime.
- The package has no build tags; `go test ./wire/` runs all 25 files.

## Verified

- `go test ./wire/` — passed
- `go build ./...` — passed (exit 0)
