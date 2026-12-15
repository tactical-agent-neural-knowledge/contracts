package wire

import (
	"testing"

	"google.golang.org/protobuf/reflect/protoreflect"
)

// Reactions, captions, polls, questions and breakouts reach everyone in the call as events
// (Robby, 2026-12-15: "Finish it all!!!").
func TestThinkTankInCallEventsAreOnTheWire(t *testing.T) {
	for name, fields := range map[string][]protoreflect.Name{
		"tank.events.v1.ThinkTankReaction":         {"think_tank_id", "user_id", "emoji", "at"},
		"tank.events.v1.ThinkTankCaption":          {"think_tank_id", "caption"},
		"tank.events.v1.ThinkTankPollsChanged":     {"think_tank_id", "polls"},
		"tank.events.v1.ThinkTankQuestionsChanged": {"think_tank_id", "questions"},
		"tank.events.v1.ThinkTankBreakoutsChanged": {"think_tank_id", "rooms"},
	} {
		m := message(t, name)
		for _, f := range fields {
			if m.Fields().ByName(f) == nil {
				t.Errorf("%s has no %s", name, f)
			}
		}
	}
}
