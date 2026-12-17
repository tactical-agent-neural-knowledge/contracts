package wire

import (
	"testing"

	"google.golang.org/protobuf/proto"

	capturev1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/capture/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/capture/v1/capturev1connect"
	reviewv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/review/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/review/v1/reviewv1connect"
)

func roundTrip[T proto.Message](t *testing.T, in T, out T) T {
	t.Helper()
	raw, err := proto.Marshal(in)
	if err != nil {
		t.Fatal(err)
	}
	if err := proto.Unmarshal(raw, out); err != nil {
		t.Fatal(err)
	}
	return out
}

// A camera pairs with a code, polls for its token, and sends a proxy then its original as
// one clip; the take's metadata and the device's status survive the wire.
func TestCapturePairingAndClipSurviveTheWire(t *testing.T) {
	if capturev1connect.CaptureDeviceServiceStartPairingProcedure == "" || capturev1connect.CaptureServiceApprovePairingProcedure == "" {
		t.Fatal("capture services are missing")
	}
	poll := roundTrip(t, &capturev1.PollPairingResponse{
		State:       capturev1.PairingState_PAIRING_STATE_APPROVED,
		DeviceToken: "cap_x",
		Device: &capturev1.CaptureDevice{
			Id: "d1", Kind: capturev1.DeviceKind_DEVICE_KIND_CAMERA, ChannelId: "c1", CollectionId: "col1",
			Status: &capturev1.DeviceStatus{Recording: true, BatteryPercent: -1, QueuedClips: 3},
		},
	}, &capturev1.PollPairingResponse{})
	if poll.GetState() != capturev1.PairingState_PAIRING_STATE_APPROVED || poll.GetDeviceToken() != "cap_x" ||
		poll.GetDevice().GetCollectionId() != "col1" || poll.GetDevice().GetStatus().GetBatteryPercent() != -1 {
		t.Fatalf("pairing lost on the wire: %v", poll)
	}
	up := roundTrip(t, &capturev1.CreateClipUploadRequest{
		Name: "A001C003.mov", Size: 5 << 30, Quality: capturev1.ClipQuality_CLIP_QUALITY_ORIGINAL, ProxyClipId: "clip1",
		Metadata: &capturev1.ClipMetadata{Reel: "A001", Scene: "12", Take: "3", StartTimecode: "01:00:00:00", FpsNum: 24000, FpsDen: 1001, Extra: map[string]string{"iso": "800"}},
	}, &capturev1.CreateClipUploadRequest{})
	if up.GetProxyClipId() != "clip1" || up.GetMetadata().GetFpsNum() != 24000 || up.GetMetadata().GetExtra()["iso"] != "800" || up.GetSize() != 5<<30 {
		t.Fatalf("clip lost on the wire: %v", up)
	}
	paused := true
	upd := roundTrip(t, &capturev1.UpdateDeviceRequest{DeviceId: "d1", Paused: &paused}, &capturev1.UpdateDeviceRequest{})
	if upd.Paused == nil || !upd.GetPaused() {
		t.Fatal("pause lost on the wire")
	}
	if (&capturev1.UpdateDeviceRequest{DeviceId: "d1"}).Paused != nil {
		t.Fatal("an update that says nothing about pause must not pause")
	}
}

// Comments leave as markers an editor reads, and markers come back as comments.
func TestMarkerExportAndImportSurviveTheWire(t *testing.T) {
	if reviewv1connect.ReviewServiceExportMarkersProcedure == "" || reviewv1connect.ReviewServiceImportMarkersProcedure == "" {
		t.Fatal("marker export and import are missing")
	}
	exp := roundTrip(t, &reviewv1.ExportMarkersResponse{Filename: "a.fcpxml", Mime: "application/xml", Content: []byte("<fcpxml/>"), MarkerCount: 2}, &reviewv1.ExportMarkersResponse{})
	if string(exp.GetContent()) != "<fcpxml/>" || exp.GetMarkerCount() != 2 {
		t.Fatalf("export lost on the wire: %v", exp)
	}
	imp := roundTrip(t, &reviewv1.ImportMarkersRequest{AssetId: "a1", Format: reviewv1.MarkerFormat_MARKER_FORMAT_RESOLVE_EDL, Content: []byte("TITLE: x"), SkipDuplicates: true}, &reviewv1.ImportMarkersRequest{})
	if imp.GetFormat() != reviewv1.MarkerFormat_MARKER_FORMAT_RESOLVE_EDL || !imp.GetSkipDuplicates() {
		t.Fatalf("import lost on the wire: %v", imp)
	}
}
