package wire

import (
	"testing"

	"google.golang.org/protobuf/proto"

	appsv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/apps/v1"
)

// A published app carries its look to the clients; an app with none stays unthemed.
func TestAppThemeSurvivesTheWire(t *testing.T) {
	in := &appsv1.App{Id: "datum", Name: "Datum", Theme: &appsv1.Theme{Accent: "#0b6e4f", AccentDark: "#5fd3a6", Tagline: "Tides, wind and swell"}}
	raw, err := proto.Marshal(in)
	if err != nil {
		t.Fatal(err)
	}
	out := &appsv1.App{}
	if err := proto.Unmarshal(raw, out); err != nil {
		t.Fatal(err)
	}
	if out.GetTheme().GetAccent() != "#0b6e4f" || out.GetTheme().GetAccentDark() != "#5fd3a6" || out.GetTheme().GetTagline() != "Tides, wind and swell" {
		t.Fatalf("theme lost on the wire: %v", out.GetTheme())
	}
	if (&appsv1.App{Id: "plain"}).GetTheme() != nil {
		t.Fatal("an app with no theme must have none")
	}
}
