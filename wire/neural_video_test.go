package wire

import (
	"testing"

	assetsv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/assets/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/assets/v1/assetsv1connect"
	reviewv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/review/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/review/v1/reviewv1connect"
)

// Neural in review: its comments are marked as Neural's, and the roll-up, fix check and
// a question from a review link carry their times.
func TestNeuralReviewSurvivesTheWire(t *testing.T) {
	if reviewv1connect.NeuralReviewServiceFirstReviewProcedure == "" || reviewv1connect.PublicNeuralReviewServiceAskReviewVideoProcedure == "" {
		t.Fatal("no Neural review calls")
	}
	c := roundTrip(t, &reviewv1.FirstReviewResponse{Comments: []*reviewv1.Comment{{Id: "c1", Body: "4s of silence", TimecodeMs: 12000, EndMs: 16000, Neural: true}}}, &reviewv1.FirstReviewResponse{})
	if !c.GetComments()[0].GetNeural() || c.GetComments()[0].GetEndMs() != 16000 {
		t.Fatalf("Neural comment lost: %v", c)
	}
	r := roundTrip(t, &reviewv1.RollUpCommentsResponse{
		Groups:    []*reviewv1.ChangeGroup{{Kind: "audio", Items: []*reviewv1.ChangeItem{{Text: "Lift the music", CommentIds: []string{"c1", "c2"}}}}},
		Conflicts: []*reviewv1.ChangeItem{{Text: "Shorter vs the extra shot", CommentIds: []string{"c3", "c4"}}},
	}, &reviewv1.RollUpCommentsResponse{})
	if r.GetGroups()[0].GetItems()[0].GetCommentIds()[1] != "c2" || len(r.GetConflicts()) != 1 {
		t.Fatalf("roll-up lost: %v", r)
	}
	p := roundTrip(t, &reviewv1.PracticeAudienceResponse{Watches: []*reviewv1.PersonaWatch{{Persona: "busy CEO", LeavesAtMs: 8000, Moments: []*reviewv1.TimedNote{{StartMs: 3000, Text: "slow open"}}}}}, &reviewv1.PracticeAudienceResponse{})
	if p.GetWatches()[0].GetLeavesAtMs() != 8000 || p.GetWatches()[0].GetMoments()[0].GetStartMs() != 3000 {
		t.Fatalf("persona lost: %v", p)
	}
	a := roundTrip(t, &reviewv1.AskReviewVideoResponse{Answer: "At 0:41", Moments: []*reviewv1.TimedNote{{StartMs: 41000, EndMs: 45000}}}, &reviewv1.AskReviewVideoResponse{})
	if a.GetMoments()[0].GetEndMs() != 45000 {
		t.Fatalf("answer lost: %v", a)
	}
}

// Neural editing answers in the cut list shape Blueprint and RenderCut already use, with a
// subject position for another aspect.
func TestNeuralEditSurvivesTheWire(t *testing.T) {
	if assetsv1connect.NeuralEditServiceRoughCutProcedure == "" || assetsv1connect.NeuralEditServiceOrderCutProcedure == "" {
		t.Fatal("no Neural edit calls")
	}
	fx := float32(0.3)
	in := &assetsv1.RoughCutRequest{Prompt: "60s of the store opening", TargetSeconds: 60, Audiences: []string{"investor", "customer"},
		Curve: []*assetsv1.EnergyPoint{{AtMs: 0, Energy: 0.2}, {AtMs: 40000, Energy: 1}}, StyleAssetId: "a9"}
	out := roundTrip(t, in, &assetsv1.RoughCutRequest{})
	if out.GetCurve()[1].GetEnergy() != 1 || out.GetAudiences()[1] != "customer" || out.GetStyleAssetId() != "a9" {
		t.Fatalf("rough cut request lost: %v", out)
	}
	cut := roundTrip(t, &assetsv1.RoughCutResponse{Cuts: []*assetsv1.NeuralCut{{Audience: "investor", DurationMs: 58000,
		Choices: []*assetsv1.CutChoice{{Clip: &assetsv1.CutClip{AssetId: "a1", InMs: 1000, OutMs: 5000, FocusX: &fx}, Reason: "the ribbon"}}}}}, &assetsv1.RoughCutResponse{})
	clip := cut.GetCuts()[0].GetChoices()[0].GetClip()
	if clip.GetOutMs() != 5000 || clip.FocusX == nil || clip.GetFocusX() != fx || clip.FocusY != nil {
		t.Fatalf("cut lost: %v", cut)
	}
	rr := roundTrip(t, &assetsv1.RenderCutRequest{Aspect: "9:16"}, &assetsv1.RenderCutRequest{})
	if rr.GetAspect() != "9:16" {
		t.Fatal("aspect lost")
	}
	ch := roundTrip(t, &assetsv1.ChaptersResponse{Chapters: []*assetsv1.Chapter{{StartMs: 0, Title: "Intro"}}, Text: "0:00 Intro"}, &assetsv1.ChaptersResponse{})
	if ch.GetText() != "0:00 Intro" {
		t.Fatal("chapters lost")
	}
}

// The Neural camera: a tick carries a frame and comes back with notes, commands and the shot
// list ticked off; finishing scores the take.
func TestNeuralCameraSurvivesTheWire(t *testing.T) {
	if assetsv1connect.NeuralCameraServiceTakeTickProcedure == "" {
		t.Fatal("no Neural camera calls")
	}
	tick := roundTrip(t, &assetsv1.TakeTickRequest{TakeId: "t1", AtMs: 5000, Text: "good take", FrameJpeg: []byte{0xff, 0xd8}}, &assetsv1.TakeTickRequest{})
	if len(tick.GetFrameJpeg()) != 2 {
		t.Fatal("frame lost")
	}
	res := roundTrip(t, &assetsv1.TakeTickResponse{
		Commands: []*assetsv1.LiveCommand{{AtMs: 5000, Kind: "good_take"}},
		Shots:    []*assetsv1.ShotListItem{{Text: "wide of the storefront", Seen: true, SeenAtMs: 2000}},
		Lines:    []*assetsv1.ScriptLine{{Index: 2, Covered: true, Fluffed: true}}, Whisper: "slower",
	}, &assetsv1.TakeTickResponse{})
	if res.GetCommands()[0].GetKind() != "good_take" || !res.GetShots()[0].GetSeen() || !res.GetLines()[0].GetFluffed() || res.GetWhisper() != "slower" {
		t.Fatalf("tick lost: %v", res)
	}
	fin := roundTrip(t, &assetsv1.FinishTakeResponse{Score: &assetsv1.TakeScore{Overall: 0.8, FillerWords: 3}, BestTake: true}, &assetsv1.FinishTakeResponse{})
	if fin.GetScore().GetFillerWords() != 3 || !fin.GetBestTake() {
		t.Fatalf("score lost: %v", fin)
	}
}
