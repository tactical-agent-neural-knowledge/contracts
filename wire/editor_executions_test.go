package wire

import (
	"testing"

	agentctlv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1/agentctlv1connect"
	"google.golang.org/protobuf/types/known/timestamppb"
)

// A recorded debugger stop keeps its frame, arguments and the locals at each line on the wire,
// so the time-travel slider can scrub a past session.
func TestEditorExecutionsSurviveTheWire(t *testing.T) {
	if agentctlv1connect.ControlServiceListEditorExecutionsProcedure == "" {
		t.Fatal("ListEditorExecutions is missing")
	}
	got := roundTrip(t, &agentctlv1.ListEditorExecutionsResponse{Status: "ok", Executions: []*agentctlv1.EditorExecution{{
		SessionId: "dap-1", SandboxId: "sb-1", PersonId: "7", Branch: "main", CommitSha: "abc",
		At: timestamppb.Now(), Symbol: "Total", Line: 12, ArgsJson: `{"n":3}`,
		Locals: map[int32]string{12: `{"sum":0}`, 13: `{"sum":3}`}, Error: "",
	}}}, &agentctlv1.ListEditorExecutionsResponse{})
	e := got.GetExecutions()[0]
	if e.GetSymbol() != "Total" || e.GetArgsJson() != `{"n":3}` || e.GetLocals()[13] != `{"sum":3}` || e.GetAt() == nil || got.GetStatus() != "ok" {
		t.Fatalf("execution lost on the wire: %v", got)
	}
}

// A push TANK git accepted reaches the control plane with the branch's old and new heads, so its
// checks start from the push itself.
func TestNotifyGitPushSurvivesTheWire(t *testing.T) {
	if agentctlv1connect.ControlServiceNotifyGitPushProcedure == "" {
		t.Fatal("NotifyGitPush is missing")
	}
	got := roundTrip(t, &agentctlv1.NotifyGitPushRequest{WorkspaceId: "1", Repository: "acme/web", Ref: "refs/heads/main",
		Before: "0000000000000000000000000000000000000000", After: "abc", Pusher: "tank", RunId: "9"}, &agentctlv1.NotifyGitPushRequest{})
	if got.GetRef() != "refs/heads/main" || got.GetAfter() != "abc" || got.GetRunId() != "9" {
		t.Fatalf("push lost on the wire: %v", got)
	}
}
