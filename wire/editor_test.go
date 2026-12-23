package wire

import (
	"testing"

	agentctlv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1/agentctlv1connect"
	editorv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/editor/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/editor/v1/editorv1connect"
)

// The Code tab's blame: line ranges with the commit that last changed them survive the wire,
// on the person's side and on the control plane's.
func TestEditorBlameSurvivesTheWire(t *testing.T) {
	if editorv1connect.EditorServiceBlameProcedure == "" || agentctlv1connect.ControlServiceBlameRepoFileProcedure == "" {
		t.Fatal("blame rpcs are missing")
	}
	got := roundTrip(t, &editorv1.BlameResponse{
		Status: "ok",
		Ranges: []*editorv1.BlameRange{{StartLine: 3, EndLine: 9, Age: 2, Commit: &editorv1.Commit{Sha: "abc", Author: "robby", Message: "fix"}}},
	}, &editorv1.BlameResponse{})
	r := got.GetRanges()
	if len(r) != 1 || r[0].GetStartLine() != 3 || r[0].GetEndLine() != 9 || r[0].GetAge() != 2 || r[0].GetCommit().GetSha() != "abc" {
		t.Fatalf("blame lost on the wire: %v", got)
	}
	ctl := roundTrip(t, &agentctlv1.BlameRepoFileResponse{
		Status: "ok",
		Ranges: []*agentctlv1.RepoBlameRange{{StartLine: 1, EndLine: 1, Commit: &agentctlv1.RepoCommit{Sha: "def"}}},
	}, &agentctlv1.BlameRepoFileResponse{})
	if ctl.GetRanges()[0].GetCommit().GetSha() != "def" {
		t.Fatalf("control blame lost on the wire: %v", ctl)
	}
}
