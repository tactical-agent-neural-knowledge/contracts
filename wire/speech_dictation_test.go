package wire

import (
	"testing"

	"google.golang.org/protobuf/reflect/protoreflect"
)

// A task spoken while dictating ("make that a task for Mike") comes back with what was heard, so
// the apps can offer it (transcription, second list 6; Robby, 2026-12-15).
func TestDictationReturnsSpokenTasks(t *testing.T) {
	if message(t, "tank.ai.v1.TranscribeResponse").Fields().ByName("tasks") == nil {
		t.Fatal("TranscribeResponse has no tasks: a spoken task is lost")
	}
	m := message(t, "tank.ai.v1.DictatedTask")
	for _, f := range []string{"title", "assignee_name"} {
		if m.Fields().ByName(protoreflect.Name(f)) == nil {
			t.Errorf("DictatedTask has no %s", f)
		}
	}
}
