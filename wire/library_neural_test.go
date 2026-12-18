package wire

import (
	"testing"

	"google.golang.org/protobuf/proto"

	assetsv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/assets/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/assets/v1/assetsv1connect"
)

// Neural in the Library: an asset carries what Neural wrote about it and where a search matched
// by meaning, so the player opens at that second; the workspace's vocabulary and a re-read of
// an asset are calls of the library's own service.
func TestNeuralLibrarySurvivesTheWire(t *testing.T) {
	if assetsv1connect.AssetsServiceGetVocabularyProcedure == "" || assetsv1connect.AssetsServiceSetVocabularyProcedure == "" ||
		assetsv1connect.AssetsServiceAnalyzeAssetProcedure == "" {
		t.Fatal("the asset service has no vocabulary or analyze calls")
	}
	in := &assetsv1.Asset{
		Id: "a1", Description: "Drone shot over the lake at sunset", DescriptionLong: "A slow pass over the lake.",
		ShotLog:     []*assetsv1.ShotLogEntry{{StartMs: 0, Text: "wide of the lake"}, {StartMs: 12000, Text: "the jetty"}},
		NeuralState: "ready", MatchStartMs: 12000, MatchKind: "meaning", SimilarAssetIds: []string{"a7"},
	}
	raw, err := proto.Marshal(in)
	if err != nil {
		t.Fatal(err)
	}
	out := &assetsv1.Asset{}
	if err := proto.Unmarshal(raw, out); err != nil {
		t.Fatal(err)
	}
	if out.GetDescription() != in.Description || len(out.GetShotLog()) != 2 || out.GetShotLog()[1].GetStartMs() != 12000 ||
		out.GetMatchKind() != "meaning" || out.GetMatchStartMs() != 12000 || out.GetSimilarAssetIds()[0] != "a7" {
		t.Fatalf("Neural fields lost on the wire: %v", out)
	}
	up := &assetsv1.UpdateAssetRequest{AssetId: "a1", Description: "Lake at dusk", Update: []string{"description"}}
	raw, _ = proto.Marshal(up)
	back := &assetsv1.UpdateAssetRequest{}
	if err := proto.Unmarshal(raw, back); err != nil || back.GetDescription() != "Lake at dusk" {
		t.Fatalf("description edit lost on the wire: %v %v", back, err)
	}
	voc := &assetsv1.SetVocabularyResponse{Terms: []*assetsv1.VocabularyTerm{{Term: "Unit 4", Source: "added"}}}
	raw, _ = proto.Marshal(voc)
	vb := &assetsv1.SetVocabularyResponse{}
	if err := proto.Unmarshal(raw, vb); err != nil || vb.GetTerms()[0].GetTerm() != "Unit 4" {
		t.Fatalf("vocabulary lost on the wire: %v %v", vb, err)
	}
}
