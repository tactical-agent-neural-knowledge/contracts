package wire

import (
	"testing"

	"google.golang.org/protobuf/reflect/protoreflect"
	"google.golang.org/protobuf/reflect/protoregistry"

	_ "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/canvas/v1"
	_ "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/events/v1"
	_ "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/thinktank/v1"
)

func message(t *testing.T, name string) protoreflect.MessageDescriptor {
	t.Helper()
	d, err := protoregistry.GlobalFiles.FindDescriptorByName(protoreflect.FullName(name))
	if err != nil {
		t.Fatalf("no %s on the wire: %v", name, err)
	}
	m, ok := d.(protoreflect.MessageDescriptor)
	if !ok {
		t.Fatalf("%s is not a message", name)
	}
	return m
}

// A recorded Think Tank is transcribed while people speak, and what Neural proposes is approved
// or rejected during the call (Robby, 2026-12-09: "transcribe live while the conversation is
// happening and create the actions for them to approve or reject during the call").
func TestThinkTankLiveTranscriptReachesTheCallers(t *testing.T) {
	d, err := protoregistry.GlobalFiles.FindDescriptorByName("tank.thinktank.v1.ThinkTankService")
	if err != nil {
		t.Fatal(err)
	}
	if d.(protoreflect.ServiceDescriptor).Methods().ByName("SendLiveAudio") == nil {
		t.Fatal("no SendLiveAudio: a caller's microphone cannot be transcribed during the call")
	}
	req := message(t, "tank.thinktank.v1.SendLiveAudioRequest")
	for _, f := range []protoreflect.Name{"think_tank_id", "audio", "mime_type", "started_at"} {
		if req.Fields().ByName(f) == nil {
			t.Fatalf("SendLiveAudioRequest has no %s", f)
		}
	}
	if message(t, "tank.events.v1.ThinkTankTranscriptAppended").Fields().ByName("segment") == nil {
		t.Fatal("a live line has no segment to show")
	}
	if message(t, "tank.events.v1.ThinkTankCandidatesChanged").Fields().ByName("candidates") == nil {
		t.Fatal("proposed tasks do not reach the call")
	}
}

// After the call the notes are an Atlas page whose tasks are approved or denied on the page,
// in the Think Tank's channel or the participants' DM.
func TestThinkTankNotesAreAnAtlasPageWithTaskBlocks(t *testing.T) {
	if message(t, "tank.thinktank.v1.Recording").Fields().ByName("canvas_id") == nil {
		t.Fatal("a recording does not say which Atlas page its notes went to")
	}
	kinds, err := protoregistry.GlobalFiles.FindDescriptorByName("tank.canvas.v1.BlockKind")
	if err != nil {
		t.Fatal(err)
	}
	if kinds.(protoreflect.EnumDescriptor).Values().ByName("BLOCK_KIND_TASK") == nil {
		t.Fatal("no task block: an Atlas page cannot hold a task to approve or deny")
	}
	if message(t, "tank.canvas.v1.Block").Fields().ByName("task") == nil {
		t.Fatal("a block cannot carry its task")
	}
	p := message(t, "tank.canvas.v1.TaskProposal")
	for _, f := range []protoreflect.Name{"candidate_id", "status", "decider_user_ids", "approved_by", "declined_by"} {
		if p.Fields().ByName(f) == nil {
			t.Fatalf("TaskProposal has no %s: the page cannot say who has decided", f)
		}
	}
}
