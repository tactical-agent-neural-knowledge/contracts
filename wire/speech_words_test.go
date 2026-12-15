package wire

import (
	"testing"

	"google.golang.org/protobuf/reflect/protoreflect"
	"google.golang.org/protobuf/reflect/protoregistry"

	_ "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/ai/v1"
)

// What TANK heard comes with how sure it was of each word, so the apps can underline the unsure
// ones, and a person's fix is kept as before and after (transcription, second list 4; Robby,
// 2026-12-15).
func TestTranscriptsCarryWordsAndFixes(t *testing.T) {
	for svc, rpc := range map[string]protoreflect.Name{
		"tank.thinktank.v1.ThinkTankService": "FixTranscript",
		"tank.ai.v1.AiService":               "RecordTranscriptFix",
	} {
		d, err := protoregistry.GlobalFiles.FindDescriptorByName(protoreflect.FullName(svc))
		if err != nil {
			t.Fatal(err)
		}
		if d.(protoreflect.ServiceDescriptor).Methods().ByName(rpc) == nil {
			t.Fatalf("no %s.%s: a person's fix cannot be kept", svc, rpc)
		}
	}
	for msg, fields := range map[string][]protoreflect.Name{
		"tank.thinktank.v1.TranscriptSegment":    {"words", "fixed"},
		"tank.thinktank.v1.TranscriptWord":       {"text", "start_ms", "end_ms", "confidence", "unsure"},
		"tank.thinktank.v1.FixTranscriptRequest": {"think_tank_id", "segment_id", "text"},
		"tank.ai.v1.TranscribeResponse":          {"words", "transcript_id"},
		"tank.ai.v1.TranscribedWord":             {"text", "confidence", "unsure"},
		"tank.ai.v1.RecordTranscriptFixRequest":  {"transcript_id", "fixed"},
	} {
		m := message(t, msg)
		for _, f := range fields {
			if m.Fields().ByName(f) == nil {
				t.Errorf("%s has no %s", msg, f)
			}
		}
	}
}

// The person sharing their screen sends a still now and then, read for the words the call will
// hear (transcription, second list 3).
func TestAShareSendsItsScreenToBeRead(t *testing.T) {
	d, err := protoregistry.GlobalFiles.FindDescriptorByName("tank.thinktank.v1.ThinkTankService")
	if err != nil {
		t.Fatal(err)
	}
	if d.(protoreflect.ServiceDescriptor).Methods().ByName("SendScreenFrame") == nil {
		t.Fatal("no ThinkTankService.SendScreenFrame")
	}
	for _, f := range []protoreflect.Name{"think_tank_id", "image", "mime_type"} {
		if message(t, "tank.thinktank.v1.SendScreenFrameRequest").Fields().ByName(f) == nil {
			t.Errorf("SendScreenFrameRequest has no %s", f)
		}
	}
	if message(t, "tank.thinktank.v1.SendScreenFrameResponse").Fields().ByName("read") == nil {
		t.Error("SendScreenFrameResponse has no read")
	}
}
