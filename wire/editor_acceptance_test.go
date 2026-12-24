package wire

import (
	"testing"

	editorv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/editor/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/editor/v1/editorv1connect"
	"google.golang.org/protobuf/types/known/timestamppb"
)

// A branch's acceptance scoreboard keeps its checks and each result's state, exit code and output
// on the wire, so the Code tab can show "2 of 3 passing" after a save.
func TestAcceptanceSurvivesTheWire(t *testing.T) {
	if editorv1connect.EditorNeuralServiceRunAcceptanceProcedure == "" || editorv1connect.EditorNeuralServiceSetAcceptanceProcedure == "" {
		t.Fatal("acceptance calls are missing")
	}
	got := roundTrip(t, &editorv1.RunAcceptanceResponse{
		Result: &editorv1.AcceptanceResult{CheckId: "c2", State: editorv1.AcceptanceState_ACCEPTANCE_STATE_FAILED, ExitCode: 1,
			OutputTail: "FAIL total_test.go", FinishedAt: timestamppb.Now(), DurationMs: 1200, CommitSha: "abc"},
		Acceptance: &editorv1.Acceptance{Checks: []*editorv1.AcceptanceCheck{{Id: "c1", Name: "builds", Command: "go build ./..."},
			{Id: "c2", Name: "totals", Command: "go test ./total/"}}, Passed: 1, Total: 2, UpdatedAt: timestamppb.Now()},
	}, &editorv1.RunAcceptanceResponse{})
	r := got.GetResult()
	if r.GetState() != editorv1.AcceptanceState_ACCEPTANCE_STATE_FAILED || r.GetExitCode() != 1 || r.GetOutputTail() == "" ||
		got.GetAcceptance().GetChecks()[1].GetCommand() != "go test ./total/" || got.GetAcceptance().GetPassed() != 1 {
		t.Fatalf("acceptance lost on the wire: %v", got)
	}
}
