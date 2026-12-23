package wire

import (
	"testing"

	agentctlv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1/agentctlv1connect"
	editorv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/editor/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/editor/v1/editorv1connect"
)

// The Code tab's blame: line ranges with the commit that last changed them survive the wire,
// on the person's side and on the control plane's.
func TestEditorBlameSurvivesTheWire(t *testing.T) {
	if editorv1connect.EditorServiceBlameProcedure == "" || agentctlv1connect.ControlServiceBlameRepoFileProcedure == "" {
		t.Fatal("blame rpcs are missing")
	}
	got := roundTrip(t, &editorv1.BlameResponse{
		Status: "ok",
		Ranges: []*editorv1.BlameRange{{StartLine: 3, EndLine: 9, Age: 2, Commit: &editorv1.Commit{Sha: "abc", Author: "robby", Message: "fix"}}},
	}, &editorv1.BlameResponse{})
	r := got.GetRanges()
	if len(r) != 1 || r[0].GetStartLine() != 3 || r[0].GetEndLine() != 9 || r[0].GetAge() != 2 || r[0].GetCommit().GetSha() != "abc" {
		t.Fatalf("blame lost on the wire: %v", got)
	}
	ctl := roundTrip(t, &agentctlv1.BlameRepoFileResponse{
		Status: "ok",
		Ranges: []*agentctlv1.RepoBlameRange{{StartLine: 1, EndLine: 1, Commit: &agentctlv1.RepoCommit{Sha: "def"}}},
	}, &agentctlv1.BlameRepoFileResponse{})
	if ctl.GetRanges()[0].GetCommit().GetSha() != "def" {
		t.Fatalf("control blame lost on the wire: %v", ctl)
	}
}

// The Code tab's sandbox and terminal: raw terminal bytes (escape codes, invalid UTF-8) and the
// sandbox's state survive the wire on both sides.
func TestEditorTerminalSurvivesTheWire(t *testing.T) {
	if editorv1connect.EditorServiceOpenTerminalProcedure == "" || agentctlv1connect.ControlServiceOpenEditorTerminalProcedure == "" {
		t.Fatal("terminal rpcs are missing")
	}
	raw := []byte{0x1b, '[', '3', '2', 'm', 0xff, 'o', 'k', '\r', '\n'}
	got := roundTrip(t, &editorv1.OpenTerminalResponse{TerminalId: "t1", Data: raw}, &editorv1.OpenTerminalResponse{})
	if got.GetTerminalId() != "t1" || string(got.GetData()) != string(raw) {
		t.Fatalf("terminal output lost on the wire: %v", got)
	}
	sb := roundTrip(t, &agentctlv1.StartEditorSandboxResponse{
		Status:  "ok",
		Sandbox: &agentctlv1.EditorSandbox{Id: "s1", Repo: "acme/web", Branch: "main", State: "installing", Setup: "pnpm install"},
	}, &agentctlv1.StartEditorSandboxResponse{})
	if sb.GetSandbox().GetState() != "installing" || sb.GetSandbox().GetSetup() != "pnpm install" {
		t.Fatalf("sandbox lost on the wire: %v", sb)
	}
}

func TestEditorToolSessionSurvivesTheWire(t *testing.T) {
	if editorv1connect.EditorServiceOpenToolSessionProcedure == "" || agentctlv1connect.ControlServiceOpenEditorToolSessionProcedure == "" {
		t.Fatal("tool session rpcs are missing")
	}
	msg := `{"jsonrpc":"2.0","id":1,"result":{"contents":{"kind":"markdown","value":"func Ünïcode()"}}}`
	got := roundTrip(t, &editorv1.OpenToolSessionResponse{SessionId: "lsp-go", Message: msg, Status: "ok", RootUri: "file:///workspace/repo"}, &editorv1.OpenToolSessionResponse{})
	if got.GetMessage() != msg || got.GetRootUri() != "file:///workspace/repo" {
		t.Fatalf("tool message lost on the wire: %v", got)
	}
	tools := roundTrip(t, &agentctlv1.ListEditorSandboxToolsResponse{Tools: []*agentctlv1.EditorSandboxTool{
		{Protocol: "lsp", Language: "typescript", Command: "typescript-language-server", Languages: []string{"typescript", "javascript"}},
		{Protocol: "dap", Language: "go", Command: "dlv dap"},
	}}, &agentctlv1.ListEditorSandboxToolsResponse{})
	if len(tools.GetTools()) != 2 || tools.GetTools()[0].GetLanguages()[1] != "javascript" {
		t.Fatalf("tools lost on the wire: %v", tools)
	}
}
