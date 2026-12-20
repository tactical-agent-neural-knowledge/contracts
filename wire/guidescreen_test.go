package wire

import (
	"testing"

	"google.golang.org/protobuf/proto"

	workspacev1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/workspace/v1"
)

// A new workspace opens straight into the Guide screen: create-workspace and bootstrap carry the flag
// and the channel the conversation runs in.
func TestGuideScreenRoundTrip(t *testing.T) {
	in := &workspacev1.CreateWorkspaceResponse{
		Workspace: &workspacev1.Workspace{Id: "1"},
		Setup:     &workspacev1.WorkspaceSetup{State: "asking", GuideScreen: true, ChannelId: "42"},
	}
	b, err := proto.Marshal(in)
	if err != nil {
		t.Fatal(err)
	}
	var out workspacev1.CreateWorkspaceResponse
	if err := proto.Unmarshal(b, &out); err != nil {
		t.Fatal(err)
	}
	if s := out.GetSetup(); !s.GetGuideScreen() || s.GetChannelId() != "42" || s.GetState() != "asking" {
		t.Fatalf("setup after the round trip: %v", s)
	}
}
