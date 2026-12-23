package wire

import (
	"testing"

	agentctlv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1/agentctlv1connect"
	editorv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/editor/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/editor/v1/editorv1connect"
)

// The Code tab's synced settings and an extension's contributed grammar survive the wire,
// bytes and version included.
func TestEditorPrefsSurviveTheWire(t *testing.T) {
	if editorv1connect.EditorPrefsServiceSaveEditorSettingsProcedure == "" || editorv1connect.EditorPrefsServiceGetExtensionContributionsProcedure == "" {
		t.Fatal("prefs rpcs are missing")
	}
	got := roundTrip(t, &editorv1.SaveEditorSettingsResponse{Settings: &editorv1.EditorSettings{
		SettingsJson: `{"editor.fontSize":14}`, KeybindingsJson: `[{"key":"ctrl+p"}]`, Version: 7, UpdatedByDevice: "ios",
	}}, &editorv1.SaveEditorSettingsResponse{})
	if s := got.GetSettings(); s.GetVersion() != 7 || s.GetSettingsJson() != `{"editor.fontSize":14}` || s.GetUpdatedByDevice() != "ios" {
		t.Fatalf("settings lost on the wire: %v", got)
	}
	c := roundTrip(t, &editorv1.GetExtensionContributionsResponse{Contributions: []*editorv1.ExtensionContribution{{
		Kind: "grammar", LanguageId: "rust", ScopeName: "source.rust", Content: []byte{0xff, 0x00, '{'},
	}}}, &editorv1.GetExtensionContributionsResponse{})
	if g := c.GetContributions()[0]; g.GetScopeName() != "source.rust" || string(g.GetContent()) != "\xff\x00{" {
		t.Fatalf("contribution lost on the wire: %v", c)
	}
}

// Phone review: a hunk with a spoken comment and the verdict survive the wire.
func TestCodeReviewSurvivesTheWire(t *testing.T) {
	if editorv1connect.CodeReviewServiceSubmitReviewProcedure == "" {
		t.Fatal("review rpcs are missing")
	}
	got := roundTrip(t, &editorv1.ListReviewHunksResponse{Status: "ok", HeadSha: "abc", Hunks: []*editorv1.ReviewHunk{{
		Id: "h1", Path: "a.go", NewStart: 12, Mark: "changes",
		Comments: []*editorv1.ReviewComment{{Line: 13, Old: true, AudioFileId: "f1", Body: "rename this"}},
	}}}, &editorv1.ListReviewHunksResponse{})
	h := got.GetHunks()[0]
	if h.GetMark() != "changes" || h.GetComments()[0].GetAudioFileId() != "f1" || !h.GetComments()[0].GetOld() {
		t.Fatalf("hunk lost on the wire: %v", got)
	}
	v := roundTrip(t, &editorv1.SubmitReviewRequest{PullRequest: 590, Verdict: editorv1.ReviewVerdict_REVIEW_VERDICT_REQUEST_CHANGES, HeadSha: "ff1e761"}, &editorv1.SubmitReviewRequest{})
	if v.GetVerdict() != editorv1.ReviewVerdict_REVIEW_VERDICT_REQUEST_CHANGES || v.GetPullRequest() != 590 || v.GetHeadSha() != "ff1e761" {
		t.Fatalf("verdict lost on the wire: %v", v)
	}
}

// The Code tab's review mode reads a pull request and posts a review through the control plane.
func TestRepoPullRequestReviewSurvivesTheWire(t *testing.T) {
	if agentctlv1connect.ControlServiceSubmitRepoPullRequestReviewProcedure == "" {
		t.Fatal("review rpc is missing")
	}
	pr := roundTrip(t, &agentctlv1.GetRepoPullRequestResponse{Title: "t", Base: "main", Head: "agent/x", HeadSha: "abc", State: "open", Status: "ok"}, &agentctlv1.GetRepoPullRequestResponse{})
	if pr.GetHeadSha() != "abc" || pr.GetBase() != "main" {
		t.Fatalf("pull request lost on the wire: %v", pr)
	}
	got := roundTrip(t, &agentctlv1.SubmitRepoPullRequestReviewRequest{Repo: "o/r", Number: 7, Event: "REQUEST_CHANGES", CommitSha: "abc",
		Comments: []*agentctlv1.RepoReviewLine{{Path: "a.go", Line: 3, Old: true, Body: "why"}},
	}, &agentctlv1.SubmitRepoPullRequestReviewRequest{})
	if got.GetComments()[0].GetOld() != true || got.GetCommitSha() != "abc" || got.GetEvent() != "REQUEST_CHANGES" {
		t.Fatalf("review lost on the wire: %v", got)
	}
}
