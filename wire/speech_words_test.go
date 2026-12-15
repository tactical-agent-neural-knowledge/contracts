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
