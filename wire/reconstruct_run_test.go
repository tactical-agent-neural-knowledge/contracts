package wire

import (
	"testing"

	"google.golang.org/protobuf/encoding/protowire"
	"google.golang.org/protobuf/proto"

	agentctlv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1"
	visionv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/vision/v1"
)

// An agent's camera-to-3D build carries the run's files out and the placed model back.
func TestRunReconstructionSurvivesTheWire(t *testing.T) {
	in := &agentctlv1.RunReconstruct3DRequest{FileIds: []string{"f_cyclist"}, Mode: visionv1.ReconstructMode_RECONSTRUCT_MODE_SINGLE, Hint: "the rider and the bike"}
	raw, err := proto.Marshal(in)
	if err != nil {
		t.Fatal(err)
	}
	out := &agentctlv1.RunReconstruct3DRequest{}
	if err := proto.Unmarshal(raw, out); err != nil {
		t.Fatal(err)
	}
	if len(out.GetFileIds()) != 1 || out.GetMode() != visionv1.ReconstructMode_RECONSTRUCT_MODE_SINGLE || out.GetHint() != "the rider and the bike" {
		t.Fatalf("request lost on the wire: %v", out)
	}

	got := &agentctlv1.RunGetReconstructionResponse{
		Reconstruction: &visionv1.Reconstruction{Id: "r1", State: visionv1.ReconstructState_RECONSTRUCT_STATE_DONE, ModelFileId: "f_glb", SizeM: []float32{0.6, 1.7, 1.8}},
		FrameId:        "fr1",
		ObjectId:       "o1",
	}
	raw, err = proto.Marshal(got)
	if err != nil {
		t.Fatal(err)
	}
	back := &agentctlv1.RunGetReconstructionResponse{}
	if err := proto.Unmarshal(raw, back); err != nil {
		t.Fatal(err)
	}
	if back.GetReconstruction().GetModelFileId() != "f_glb" || len(back.GetReconstruction().GetSizeM()) != 3 || back.GetObjectId() != "o1" || back.GetFrameId() != "fr1" {
		t.Fatalf("response lost on the wire: %v", back)
	}
}

// A build still baking its full texture carries the quick draft model; the field number is
// fixed at 22, so an older client skips it and a newer one shows it.
func TestDraftModelSurvivesTheWire(t *testing.T) {
	in := &visionv1.Reconstruction{Id: "r1", State: visionv1.ReconstructState_RECONSTRUCT_STATE_BUILDING, DraftModelFileId: "f_draft"}
	raw, err := proto.Marshal(in)
	if err != nil {
		t.Fatal(err)
	}
	if !containsField(raw, 22) {
		t.Fatal("draft_model_file_id is not field 22")
	}
	out := &visionv1.Reconstruction{}
	if err := proto.Unmarshal(raw, out); err != nil {
		t.Fatal(err)
	}
	if out.GetDraftModelFileId() != "f_draft" || out.GetModelFileId() != "" {
		t.Fatalf("draft lost on the wire: %v", out)
	}
}

func containsField(raw []byte, num protowire.Number) bool {
	for len(raw) > 0 {
		n, typ, l := protowire.ConsumeTag(raw)
		if l < 0 {
			return false
		}
		raw = raw[l:]
		if n == num {
			return true
		}
		m := protowire.ConsumeFieldValue(n, typ, raw)
		if m < 0 {
			return false
		}
		raw = raw[m:]
	}
	return false
}
