package wire

import (
	"testing"

	"google.golang.org/protobuf/proto"

	taskv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/task/v1"
)

// A task whose run waits on a person's answer reaches the clients as Waiting on you, with what
// it waits for, not as Stuck (Robby, 2026-12-08: "it should have been … waiting on you").
func TestWaitingOnYouIsItsOwnStageOnTheWire(t *testing.T) {
	stage, ok := taskv1.TaskStage_value["TASK_STAGE_WAITING_ON_YOU"]
	if !ok {
		t.Fatal("no Waiting on you stage: a task held on a person's answer can only read as Stuck")
	}
	if taskv1.TaskStage(stage) == taskv1.TaskStage_TASK_STAGE_STUCK {
		t.Fatal("Waiting on you must not be Stuck")
	}
	if _, ok := taskv1.TaskRunEvent_value["TASK_RUN_EVENT_WAITING_ON_YOU"]; !ok {
		t.Fatal("no run event for a run held on a person's answer")
	}
	in := &taskv1.Task{Id: "t1", Stage: taskv1.TaskStage(stage), StuckReason: "Which equipment list should riders pick from?"}
	raw, err := proto.Marshal(in)
	if err != nil {
		t.Fatal(err)
	}
	out := &taskv1.Task{}
	if err := proto.Unmarshal(raw, out); err != nil {
		t.Fatal(err)
	}
	if out.GetStage() != taskv1.TaskStage(stage) || out.GetStuckReason() != in.GetStuckReason() {
		t.Fatalf("stage or reason lost on the wire: %v", out)
	}
}
