package wire

import (
	"testing"

	"google.golang.org/protobuf/proto"

	agentv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agent/v1"
	agentopsv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentops/v1"
)

// A neural-router agent carries its project type and thresholds both on the agent principal
// (what the control plane routes by) and on the AgentOps agent (what people edit).
func TestRouterAgentSurvivesTheWire(t *testing.T) {
	in := &agentv1.Agent{Id: "a1", Kind: agentv1.AgentKind_AGENT_KIND_ROUTER, Router: &agentv1.RouterConfig{
		ProjectType: agentv1.RouterProjectType_ROUTER_PROJECT_TYPE_CALCULATOR, EscalateBelow: 0.8, CacheTtlSeconds: 3600,
	}}
	raw, err := proto.Marshal(in)
	if err != nil {
		t.Fatal(err)
	}
	out := &agentv1.Agent{}
	if err := proto.Unmarshal(raw, out); err != nil {
		t.Fatal(err)
	}
	if out.GetKind() != agentv1.AgentKind_AGENT_KIND_ROUTER || out.GetRouter().GetProjectType() != agentv1.RouterProjectType_ROUTER_PROJECT_TYPE_CALCULATOR ||
		out.GetRouter().GetEscalateBelow() != 0.8 || out.GetRouter().GetCacheTtlSeconds() != 3600 {
		t.Fatalf("router agent lost on the wire: %v", out)
	}
	op := &agentopsv1.Agent{Id: "o1", Handle: "router", Router: &agentv1.RouterConfig{ProjectType: agentv1.RouterProjectType_ROUTER_PROJECT_TYPE_DATABASE}}
	raw, err = proto.Marshal(&agentopsv1.CreateAgentRequest{WorkspaceId: "w1", Agent: op, TemplateKey: "neural-router"})
	if err != nil {
		t.Fatal(err)
	}
	back := &agentopsv1.CreateAgentRequest{}
	if err := proto.Unmarshal(raw, back); err != nil {
		t.Fatal(err)
	}
	if back.GetAgent().GetRouter().GetProjectType() != agentv1.RouterProjectType_ROUTER_PROJECT_TYPE_DATABASE || back.GetTemplateKey() != "neural-router" {
		t.Fatalf("ops router agent lost on the wire: %v", back)
	}
}
