package wire

import (
	"testing"

	"google.golang.org/protobuf/proto"

	assetsv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/assets/v1"
	filesv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/files/v1"
)

// A Live Photo reaches the library as its still with the motion clip beside it: the clip's
// upload names the still it belongs to, and the still's asset carries the clip's playable link.
func TestALivePhotoKeepsItsMotionClipOnTheWire(t *testing.T) {
	raw, err := proto.Marshal(&filesv1.CreateMediaUploadRequest{Name: "IMG_0001.mov", LivePhotoOfFileId: "f-still"})
	if err != nil {
		t.Fatal(err)
	}
	up := &filesv1.CreateMediaUploadRequest{}
	if err := proto.Unmarshal(raw, up); err != nil {
		t.Fatal(err)
	}
	if up.GetLivePhotoOfFileId() != "f-still" {
		t.Fatalf("the motion clip lost its still on the wire: %v", up)
	}
	raw, err = proto.Marshal(&assetsv1.Asset{Id: "a1", Kind: "image", LiveVideoUrl: "https://cdn/live.mov"})
	if err != nil {
		t.Fatal(err)
	}
	a := &assetsv1.Asset{}
	if err := proto.Unmarshal(raw, a); err != nil {
		t.Fatal(err)
	}
	if a.GetLiveVideoUrl() != "https://cdn/live.mov" {
		t.Fatalf("the Live Photo's motion link was lost on the wire: %v", a)
	}
}
