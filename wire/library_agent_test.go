package wire

import (
	"testing"

	"google.golang.org/protobuf/proto"

	agentctlv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1/agentctlv1connect"
	assetsv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/assets/v1"
)

// An agent searches the content library with the same filter people use, and tags what it
// finds; both reach the runner service and keep the library's own Asset on the wire.
func TestAgentLibraryToolsSurviveTheWire(t *testing.T) {
	if agentctlv1connect.RunnerServiceSearchLibraryProcedure == "" || agentctlv1connect.RunnerServiceTagLibraryAssetsProcedure == "" {
		t.Fatal("the runner service has no library tools")
	}
	in := &agentctlv1.SearchLibraryRequest{Filter: &assetsv1.AssetFilter{Query: "drone shot", Tags: []string{"client:acme"}, Kind: "video"}, Limit: 20}
	raw, err := proto.Marshal(in)
	if err != nil {
		t.Fatal(err)
	}
	out := &agentctlv1.SearchLibraryRequest{}
	if err := proto.Unmarshal(raw, out); err != nil {
		t.Fatal(err)
	}
	if out.GetFilter().GetQuery() != "drone shot" || out.GetFilter().GetTags()[0] != "client:acme" || out.GetLimit() != 20 {
		t.Fatalf("filter lost on the wire: %v", out)
	}
	resp := &agentctlv1.TagLibraryAssetsResponse{Assets: []*assetsv1.Asset{{Id: "a1", Tags: []string{"aerial", "client:acme"}, SuggestedTags: []string{"sunset"}}}}
	raw, err = proto.Marshal(resp)
	if err != nil {
		t.Fatal(err)
	}
	back := &agentctlv1.TagLibraryAssetsResponse{}
	if err := proto.Unmarshal(raw, back); err != nil {
		t.Fatal(err)
	}
	if len(back.GetAssets()) != 1 || len(back.GetAssets()[0].GetTags()) != 2 || back.GetAssets()[0].GetSuggestedTags()[0] != "sunset" {
		t.Fatalf("assets lost on the wire: %v", back)
	}
}
