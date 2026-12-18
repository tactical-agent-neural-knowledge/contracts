package wire

import (
	"testing"

	"google.golang.org/protobuf/proto"

	neuralv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/neural/v1"
)

// An embeddings call keeps its inputs and options, and its vectors come back by index.
func TestEmbedSurvivesTheWire(t *testing.T) {
	req := &neuralv1.EmbedRequest{Inputs: []string{"tide tables", "swell forecast"}, Model: "neural-embed-1", Dimensions: 512, InputType: "query", Application: "cache7"}
	raw, err := proto.Marshal(req)
	if err != nil {
		t.Fatal(err)
	}
	gotReq := &neuralv1.EmbedRequest{}
	if err := proto.Unmarshal(raw, gotReq); err != nil {
		t.Fatal(err)
	}
	if !proto.Equal(req, gotReq) {
		t.Fatalf("request changed on the wire: %v", gotReq)
	}

	resp := &neuralv1.EmbedResponse{
		Data:        []*neuralv1.Embedding{{Index: 0, Values: []float32{0.6, 0.8}}, {Index: 1, Values: []float32{1, 0}}},
		Model:       "neural-embed-1",
		InputTokens: 7,
		ChargeUsd:   0.00000014,
	}
	raw, err = proto.Marshal(resp)
	if err != nil {
		t.Fatal(err)
	}
	gotResp := &neuralv1.EmbedResponse{}
	if err := proto.Unmarshal(raw, gotResp); err != nil {
		t.Fatal(err)
	}
	if len(gotResp.GetData()) != 2 || gotResp.GetData()[1].GetIndex() != 1 || gotResp.GetData()[0].GetValues()[1] != 0.8 || gotResp.GetInputTokens() != 7 {
		t.Fatalf("response changed on the wire: %v", gotResp)
	}

	day := &neuralv1.UsageDay{Day: "2026-12-17", Kind: "embed", InputTokens: 7}
	raw, err = proto.Marshal(day)
	if err != nil {
		t.Fatal(err)
	}
	gotDay := &neuralv1.UsageDay{}
	if err := proto.Unmarshal(raw, gotDay); err != nil {
		t.Fatal(err)
	}
	if gotDay.GetKind() != "embed" {
		t.Fatalf("usage kind lost on the wire: %v", gotDay)
	}
}
