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

// A guest from the outside link sees the clip on the stage: its playhead and its own signed
// playback, since a guest cannot read the Library.
func TestGuestSharedAssetSurvivesTheWire(t *testing.T) {
	if thinktankv1connect.GuestServiceGetGuestSharedAssetProcedure == "" {
		t.Fatal("no guest shared asset call")
	}
	at := timestamppb.New(timestamppb.Now().AsTime().Truncate(1e9))
	got := roundTrip(t, &thinktankv1.GetGuestSharedAssetResponse{
		SharedAsset: &thinktankv1.SharedAsset{AssetId: "a1", Title: "Harbour week", PositionMs: 102000, Playing: true, MovedAt: at, DurationMs: 180000},
		PlaybackUrl: "https://cdn.example/a1/index.m3u8?sig=x", ThumbnailUrl: "https://cdn.example/a1/poster.jpg",
		ExpiresAt: at, ServerTime: at,
	}, &thinktankv1.GetGuestSharedAssetResponse{})
	if got.GetSharedAsset().GetPositionMs() != 102000 || !got.GetSharedAsset().GetPlaying() || got.GetPlaybackUrl() == "" || got.GetThumbnailUrl() == "" || !got.GetServerTime().AsTime().Equal(at.AsTime()) || !got.GetExpiresAt().AsTime().Equal(at.AsTime()) {
		t.Fatalf("guest shared asset lost: %v", got)
	}
	req := roundTrip(t, &thinktankv1.GetGuestSharedAssetRequest{Token: "tok"}, &thinktankv1.GetGuestSharedAssetRequest{})
	if req.GetToken() != "tok" {
		t.Fatalf("token lost: %v", req)
	}
}
