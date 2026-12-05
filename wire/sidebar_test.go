package wire

import (
	"testing"

	"google.golang.org/protobuf/proto"

	workspacev1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/workspace/v1"
)

// A person's channel groups and folded sections travel with their preferences, so every device
// shows the same sidebar; a person who never arranged it has none.
func TestSidebarLayoutSurvivesTheWire(t *testing.T) {
	in := &workspacev1.Preferences{Sidebar: &workspacev1.SidebarLayout{
		Groups:    []*workspacev1.ChannelGroup{{Id: "g1", Name: "Launch", ChannelIds: []string{"c1", "c2"}}},
		Collapsed: []string{"dms", "g1"},
	}}
	raw, err := proto.Marshal(in)
	if err != nil {
		t.Fatal(err)
	}
	out := &workspacev1.Preferences{}
	if err := proto.Unmarshal(raw, out); err != nil {
		t.Fatal(err)
	}
	g := out.GetSidebar().GetGroups()
	if len(g) != 1 || g[0].GetName() != "Launch" || len(g[0].GetChannelIds()) != 2 || g[0].GetChannelIds()[1] != "c2" {
		t.Fatalf("groups lost on the wire: %v", out.GetSidebar())
	}
	if c := out.GetSidebar().GetCollapsed(); len(c) != 2 || c[0] != "dms" || c[1] != "g1" {
		t.Fatalf("collapsed sections lost on the wire: %v", c)
	}
	if (&workspacev1.Preferences{}).GetSidebar() != nil {
		t.Fatal("preferences with no layout must have none")
	}
}
