package wire

import (
	"testing"

	editorv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/editor/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/editor/v1/editorv1connect"
)

// Neural's gutter hints keep their kind, heat score and sources on the wire.
func TestLineInsightsSurviveTheWire(t *testing.T) {
	if editorv1connect.EditorNeuralServiceGetLineInsightsProcedure == "" || editorv1connect.EditorNeuralServiceApplyOrgUndoProcedure == "" {
		t.Fatal("neural rpcs are missing")
	}
	got := roundTrip(t, &editorv1.GetLineInsightsResponse{Status: "partial", Insights: []*editorv1.LineInsight{{
		Kind: editorv1.InsightKind_INSIGHT_KIND_BROKE_PROD, Severity: editorv1.InsightSeverity_INSIGHT_SEVERITY_ERROR,
		StartLine: 40, EndLine: 44, Score: 0.82, Value: 3.5, Unit: "errors/min",
		Sources: []*editorv1.InsightSource{{Kind: "incident", Ref: "inc-12"}},
	}}}, &editorv1.GetLineInsightsResponse{})
	i := got.GetInsights()[0]
	if i.GetKind() != editorv1.InsightKind_INSIGHT_KIND_BROKE_PROD || i.GetScore() != 0.82 || i.GetSources()[0].GetRef() != "inc-12" || got.GetStatus() != "partial" {
		t.Fatalf("insight lost on the wire: %v", got)
	}
}

// A co-editing event carries exactly one of its kinds; an agent's hunk keeps its patch.
func TestCoEditSurvivesTheWire(t *testing.T) {
	got := roundTrip(t, &editorv1.WatchCoEditResponse{Event: &editorv1.WatchCoEditResponse_Hunk{Hunk: &editorv1.AgentHunk{
		Id: "h1", RunId: "r1", Patch: "@@ -1 +1 @@\n-a\n+b\n", State: "proposed",
	}}}, &editorv1.WatchCoEditResponse{})
	if got.GetHunk().GetPatch() != "@@ -1 +1 @@\n-a\n+b\n" || got.GetCursor() != nil {
		t.Fatalf("hunk lost on the wire: %v", got)
	}
}

// A reviewer finding and a drafted rollback plan survive the wire.
func TestChangeReviewSurvivesTheWire(t *testing.T) {
	r := roundTrip(t, &editorv1.ReviewChangeResponse{Findings: []*editorv1.ReviewFinding{{
		Reviewer: editorv1.ReviewerKind_REVIEWER_KIND_GHOST_PAIRER, Path: "a.go", StartLine: 3, Suggestion: "-x\n+y\n",
	}}}, &editorv1.ReviewChangeResponse{})
	if f := r.GetFindings()[0]; f.GetReviewer() != editorv1.ReviewerKind_REVIEWER_KIND_GHOST_PAIRER || f.GetSuggestion() != "-x\n+y\n" {
		t.Fatalf("finding lost on the wire: %v", r)
	}
	d := roundTrip(t, &editorv1.DraftChangeDocsRequest{
		Kinds:    []editorv1.ChangeDocKind{editorv1.ChangeDocKind_CHANGE_DOC_KIND_ROLLBACK_PLAN, editorv1.ChangeDocKind_CHANGE_DOC_KIND_COMMIT_MESSAGE},
		Activity: &editorv1.SessionActivity{OpenedPaths: []string{"a.go"}, Keystrokes: 900},
	}, &editorv1.DraftChangeDocsRequest{})
	if len(d.GetKinds()) != 2 || d.GetActivity().GetKeystrokes() != 900 {
		t.Fatalf("draft request lost on the wire: %v", d)
	}
}

// The time-travel debugger's locals map and a what-if sandbox survive the wire.
func TestSandboxNeuralSurvivesTheWire(t *testing.T) {
	h := roundTrip(t, &editorv1.GetExecutionHistoryResponse{Samples: []*editorv1.ExecutionSample{{
		RunId: "r1", Locals: map[int32]string{12: `{"n":3}`},
	}}}, &editorv1.GetExecutionHistoryResponse{})
	if h.GetSamples()[0].GetLocals()[12] != `{"n":3}` {
		t.Fatalf("locals lost on the wire: %v", h)
	}
	v := roundTrip(t, &editorv1.StartVariantSandboxResponse{Variant: &editorv1.VariantSandbox{
		Id: "v1", Kind: editorv1.VariantKind_VARIANT_KIND_WHAT_IF, Prompt: "a queue instead of a lock",
	}}, &editorv1.StartVariantSandboxResponse{})
	if v.GetVariant().GetKind() != editorv1.VariantKind_VARIANT_KIND_WHAT_IF || v.GetVariant().GetPrompt() != "a queue instead of a lock" {
		t.Fatalf("variant lost on the wire: %v", v)
	}
}
