package wire

import (
	"testing"

	"google.golang.org/protobuf/types/known/timestamppb"

	thinktankv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/thinktank/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/thinktank/v1/thinktankv1connect"
)

// A Library clip on a Think Tank's stage, with the playhead Neural moved and what it said,
// survives the wire (Neural joins the edit as a voice).
func TestThinkTankSharedAssetSurvivesTheWire(t *testing.T) {
	if thinktankv1connect.ThinkTankServiceAskSharedAssetProcedure == "" || thinktankv1connect.ThinkTankServiceSeekSharedAssetProcedure == "" {
		t.Fatal("no shared asset calls")
	}
	at := timestamppb.New(timestamppb.Now().AsTime().Truncate(1e9))
	got := roundTrip(t, &thinktankv1.AskSharedAssetResponse{
		Found:  true,
		Answer: "She mentions the budget at 1:42",
		ThinkTank: &thinktankv1.ThinkTank{SharedAsset: &thinktankv1.SharedAsset{
			AssetId: "a1", Title: "Harbour week", PositionMs: 102000, Playing: true, MovedAt: at,
			NeuralNote: "She mentions the budget at 1:42", DurationMs: 180000,
		}},
	}, &thinktankv1.AskSharedAssetResponse{})
	sa := got.GetThinkTank().GetSharedAsset()
	if !got.GetFound() || sa.GetPositionMs() != 102000 || !sa.GetPlaying() || sa.GetMovedBy() != "" || !sa.GetMovedAt().AsTime().Equal(at.AsTime()) || sa.GetDurationMs() != 180000 {
		t.Fatalf("shared asset lost: %v", got)
	}
}
