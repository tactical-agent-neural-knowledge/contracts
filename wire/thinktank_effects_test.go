package wire

import (
	_ "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/calendar/v1"

	"testing"

	"google.golang.org/protobuf/reflect/protoreflect"
	"google.golang.org/protobuf/reflect/protoregistry"
)

// Backgrounds, Neural's live layers, a shared board and the end-of-call recap are on the wire
// (Robby, 2026-12-15: "Do all of it", on better backgrounds, gestures and Neural in the call).
func TestThinkTankEffectsAndLayersAreOnTheWire(t *testing.T) {
	d, err := protoregistry.GlobalFiles.FindDescriptorByName("tank.thinktank.v1.ThinkTankService")
	if err != nil {
		t.Fatal(err)
	}
	svc := d.(protoreflect.ServiceDescriptor)
	for _, m := range []protoreflect.Name{
		"GetBackgroundSettings", "SetBackgroundSettings", "ListBackgrounds", "UploadBackground",
		"DeleteBackground", "GenerateBackground", "GetLiveLayers", "SetAgenda",
		"SetSubtitlesLanguage", "SendWhiteboardSnapshot", "ShareBoard", "StopSharingBoard", "GetRecap",
	} {
		if svc.Methods().ByName(m) == nil {
			t.Errorf("no ThinkTankService.%s", m)
		}
	}
	settings := message(t, "tank.thinktank.v1.BackgroundSettings")
	for _, f := range []protoreflect.Name{"mode", "blur_strength", "background_id", "studio_light", "skin_smoothing", "auto_tidy", "privacy_guard", "whiteboard_keeper", "gestures", "mood_lighting"} {
		if settings.Fields().ByName(f) == nil {
			t.Errorf("BackgroundSettings has no %s", f)
		}
	}
	tt := message(t, "tank.thinktank.v1.ThinkTank")
	for _, f := range []protoreflect.Name{"neural_listening", "shared_board", "agenda", "client_safe"} {
		if tt.Fields().ByName(f) == nil {
			t.Errorf("ThinkTank has no %s", f)
		}
	}
	for _, name := range []protoreflect.FullName{"tank.events.v1.ThinkTankLayersChanged", "tank.events.v1.ThinkTankContext", "tank.events.v1.ThinkTankTranslated"} {
		message(t, string(name))
	}
	if message(t, "tank.thinktank.v1.Recording").Fields().ByName("highlights") == nil {
		t.Error("Recording has no highlights: the reel cannot reach the notes page")
	}
	g, err := protoregistry.GlobalFiles.FindDescriptorByName("tank.thinktank.v1.GuestService")
	if err != nil {
		t.Fatal(err)
	}
	if g.(protoreflect.ServiceDescriptor).Methods().ByName("GetGuestSharedBoard") == nil {
		t.Error("no GuestService.GetGuestSharedBoard: a guest cannot see the board on the stage")
	}
	if message(t, "tank.calendar.v1.CalendarEvent").Fields().ByName("agenda") == nil {
		t.Error("CalendarEvent has no agenda")
	}
}
