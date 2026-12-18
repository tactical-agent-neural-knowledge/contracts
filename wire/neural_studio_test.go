package wire

import (
	"testing"

	"google.golang.org/protobuf/types/known/timestamppb"

	assetsv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/assets/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/assets/v1/assetsv1connect"
)

// Neural across the library: rights with their expiry, the time machine's dates, a living
// cut and the morning report survive the wire.
func TestNeuralStudioSurvivesTheWire(t *testing.T) {
	if assetsv1connect.NeuralStudioServiceMorningReportProcedure == "" || assetsv1connect.NeuralStudioServiceBestFrameProcedure == "" {
		t.Fatal("no Neural studio calls")
	}
	exp := timestamppb.New(timestamppb.Now().AsTime().Truncate(1e9))
	a := roundTrip(t, &assetsv1.ListRightsAlertsResponse{Alerts: []*assetsv1.RightsAlert{{
		Rights:         &assetsv1.AssetRights{AssetId: "a1", MusicLicence: "Artlist #9", ExpiresAt: exp},
		Expired:        true,
		UsedInAssetIds: []string{"cut1"},
		ReviewLinkIds:  []string{"rl1"},
		Replacements:   []*assetsv1.CutChoice{{Clip: &assetsv1.CutClip{AssetId: "a2", InMs: 1000, OutMs: 4000}}},
	}}}, &assetsv1.ListRightsAlertsResponse{})
	if got := a.GetAlerts()[0]; !got.GetExpired() || !got.GetRights().GetExpiresAt().AsTime().Equal(exp.AsTime()) || got.GetReplacements()[0].GetClip().GetOutMs() != 4000 {
		t.Fatalf("rights alert lost: %v", a)
	}
	tm := roundTrip(t, &assetsv1.TimeMachineResponse{Moments: []*assetsv1.TimeMachineMoment{{ShotAt: exp, Choice: &assetsv1.CutChoice{Clip: &assetsv1.CutClip{AssetId: "a3", InMs: 0, OutMs: 1500}}}}}, &assetsv1.TimeMachineResponse{})
	if tm.GetMoments()[0].GetShotAt().AsTime() != exp.AsTime() {
		t.Fatalf("time machine lost: %v", tm)
	}
	l := roundTrip(t, &assetsv1.SetLivingCutResponse{Living: &assetsv1.LivingCut{Id: "lc1", AssetId: "cut1", Prompt: "the new store", Versions: 3}}, &assetsv1.SetLivingCutResponse{})
	if l.GetLiving().GetVersions() != 3 || l.GetLiving().GetAssetId() != "cut1" {
		t.Fatalf("living cut lost: %v", l)
	}
	m := roundTrip(t, &assetsv1.MorningReportResponse{Report: &assetsv1.MorningReport{NewAssets: 12, Missing: []string{"close-up of the hands"}, Best: []*assetsv1.MorningReportItem{{Kind: "best"}}}}, &assetsv1.MorningReportResponse{})
	if m.GetReport().GetNewAssets() != 12 || m.GetReport().GetMissing()[0] != "close-up of the hands" {
		t.Fatalf("morning report lost: %v", m)
	}
}

// Second shooter and scout mode ride on the Neural camera's take calls.
func TestNeuralCameraShootAndScoutSurviveTheWire(t *testing.T) {
	s := roundTrip(t, &assetsv1.StartTakeRequest{ShootId: "s1", Mode: "scout"}, &assetsv1.StartTakeRequest{})
	if s.GetShootId() != "s1" {
		t.Fatalf("shoot id lost: %v", s)
	}
	tick := roundTrip(t, &assetsv1.TakeTickResponse{MissingAngle: "get the hands", OtherCameras: 1}, &assetsv1.TakeTickResponse{})
	if tick.GetMissingAngle() != "get the hands" || tick.GetOtherCameras() != 1 {
		t.Fatalf("second shooter lost: %v", tick)
	}
	f := roundTrip(t, &assetsv1.FinishTakeResponse{Scout: &assetsv1.ScoutPlan{Spots: []*assetsv1.ScoutSpot{{Place: "east window", Power: []string{"double socket by the door"}}}, ShotList: []string{"wide from the door"}}}, &assetsv1.FinishTakeResponse{})
	if f.GetScout().GetSpots()[0].GetPower()[0] != "double socket by the door" || f.GetScout().GetShotList()[0] != "wide from the door" {
		t.Fatalf("scout plan lost: %v", f)
	}
}
