package wire

import (
	"testing"

	agentctlv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/agentctl/v1/agentctlv1connect"
)

// The infra lens's figures from the control plane survive the wire, with which of them were
// read, so a figure nobody read is never shown as zero.
func TestInfraSignalsSurviveTheWire(t *testing.T) {
	if agentctlv1connect.ControlServiceReadInfraSignalsProcedure == "" || agentctlv1connect.ControlServiceListRepoProductsProcedure == "" {
		t.Fatal("editor infra rpcs are missing")
	}
	got := roundTrip(t, &agentctlv1.ReadInfraSignalsResponse{
		Connection: "AWS Production", Resource: "/ecs/api", RequestsPerMinute: 41.5, ErrorRate: 0.02,
		Logs:   []*agentctlv1.InfraSignalLog{{Time: "2026-12-23T21:00:00Z", Level: "ERROR", Text: "boom"}},
		Status: "partial", Reason: "no billing on this connection", HasRequests: true, HasErrors: true,
	}, &agentctlv1.ReadInfraSignalsResponse{})
	if got.GetRequestsPerMinute() != 41.5 || got.GetErrorRate() != 0.02 || !got.GetHasErrors() || got.GetHasCost() || got.GetLogs()[0].GetText() != "boom" || got.GetStatus() != "partial" {
		t.Fatalf("infra signals lost on the wire: %v", got)
	}
	p := roundTrip(t, &agentctlv1.ListRepoProductsResponse{
		Products: []*agentctlv1.RepoProduct{{Slug: "datum", Url: "https://datum.tank.chat", State: "running", DeployedSha: "abc"}},
	}, &agentctlv1.ListRepoProductsResponse{})
	if p.GetProducts()[0].GetSlug() != "datum" || p.GetProducts()[0].GetDeployedSha() != "abc" {
		t.Fatalf("repo products lost on the wire: %v", p)
	}
}
