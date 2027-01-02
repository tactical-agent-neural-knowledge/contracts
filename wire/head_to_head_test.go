package wire

import (
	"testing"

	"google.golang.org/protobuf/proto"

	platformv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/platform/v1"
)

// A head-to-head run carries each contestant's grade, time, tokens and cost per task, and for
// @tank and the neural-router which source did what.
func TestHeadToHeadRunSurvivesTheWire(t *testing.T) {
	in := &platformv1.GetHeadToHeadRunResponse{Run: &platformv1.HeadToHeadRun{
		Id: "h1", State: "done", Trigger: "manual",
		Contestants: []string{"neural", "neural-router", "tank", "claude-opus-5-5"},
		Tasks: []*platformv1.HeadToHeadTask{{
			Id: "t1", Size: "large", Kind: "code", Title: "Merge intervals",
			Entries: []*platformv1.HeadToHeadEntry{{
				Contestant: "neural-router", Score: 1, Correct: true, DurationMs: 812, InputTokens: 420, OutputTokens: 90, CostUsd: 0.0004,
				Sources: []*platformv1.BenchmarkSource{{Agent: "neural-router", Source: "tool", UsedFor: "tool · calculator", Calls: 1}},
			}},
		}},
		Totals: []*platformv1.HeadToHeadTotal{{Contestant: "tank", Tasks: 3, Correct: 2, MeanScore: 0.7, CostUsd: 0.31}},
	}}
	raw, err := proto.Marshal(in)
	if err != nil {
		t.Fatal(err)
	}
	out := &platformv1.GetHeadToHeadRunResponse{}
	if err := proto.Unmarshal(raw, out); err != nil {
		t.Fatal(err)
	}
	e := out.GetRun().GetTasks()[0].GetEntries()[0]
	if !proto.Equal(in, out) || e.GetSources()[0].GetUsedFor() != "tool · calculator" || !e.GetCorrect() || out.GetRun().GetTotals()[0].GetCorrect() != 2 {
		t.Fatalf("head-to-head run lost on the wire: %v", out)
	}
}
