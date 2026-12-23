package wire

import (
	"testing"

	gitv1 "github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/git/v1"
	"github.com/tactical-agent-neural-knowledge/contracts/gen/go/tank/git/v1/gitv1connect"
)

// A TANK-git repository keeps its backend, KMS key and mirror state on the wire.
func TestGitRepositorySurvivesTheWire(t *testing.T) {
	if gitv1connect.GitHostServiceMigrateRepositoryProcedure == "" || gitv1connect.GitInternalServiceInspectPushProcedure == "" {
		t.Fatal("git rpcs are missing")
	}
	got := roundTrip(t, &gitv1.GetRepositoryResponse{Repository: &gitv1.Repository{
		Name: "tank/api", Backend: gitv1.RepoBackend_REPO_BACKEND_TANK, KmsKeyArn: "arn:aws:kms:us-east-1:1:key/k",
		Mirror: gitv1.MirrorState_MIRROR_STATE_ACTIVE,
	}}, &gitv1.GetRepositoryResponse{})
	r := got.GetRepository()
	if r.GetBackend() != gitv1.RepoBackend_REPO_BACKEND_TANK || r.GetKmsKeyArn() == "" || r.GetMirror() != gitv1.MirrorState_MIRROR_STATE_ACTIVE {
		t.Fatalf("repository lost on the wire: %v", got)
	}
}

// A refused push keeps its finding and the agent that made it.
func TestPushInspectionSurvivesTheWire(t *testing.T) {
	got := roundTrip(t, &gitv1.InspectPushResponse{Accepted: false, Actor: &gitv1.Actor{Agent: true, RunId: "r1", OnBehalfOf: "u1"},
		Findings: []*gitv1.Finding{{Inspection: "protected_path", Path: ".github/workflows/ci.yml"}},
	}, &gitv1.InspectPushResponse{})
	if got.GetAccepted() || !got.GetActor().GetAgent() || got.GetFindings()[0].GetPath() != ".github/workflows/ci.yml" {
		t.Fatalf("push lost on the wire: %v", got)
	}
}

// A restore drill's result and a pull request held by a rule survive the wire.
func TestGitDrillAndPullRequestSurviveTheWire(t *testing.T) {
	d := roundTrip(t, &gitv1.GetRestoreDrillResponse{Drill: &gitv1.RestoreDrill{State: "passed", RefsChecked: 40, RefsMatched: 40, FsckClean: true}}, &gitv1.GetRestoreDrillResponse{})
	if !d.GetDrill().GetFsckClean() || d.GetDrill().GetRefsMatched() != 40 {
		t.Fatalf("drill lost on the wire: %v", d)
	}
	p := roundTrip(t, &gitv1.GetPullRequestResponse{PullRequest: &gitv1.PullRequest{Number: 7, State: gitv1.PullRequestState_PULL_REQUEST_STATE_OPEN, BlockedBy: "main",
		Checks: []*gitv1.CheckRun{{Name: "checks", Conclusion: gitv1.CheckConclusion_CHECK_CONCLUSION_FAILURE}},
	}}, &gitv1.GetPullRequestResponse{})
	if p.GetPullRequest().GetBlockedBy() != "main" || p.GetPullRequest().GetChecks()[0].GetConclusion() != gitv1.CheckConclusion_CHECK_CONCLUSION_FAILURE {
		t.Fatalf("pull request lost on the wire: %v", p)
	}
}

// The control plane opens and merges a run's pull request on TANK git, naming who it acts for.
func TestRunPullRequestCallsSurviveTheWire(t *testing.T) {
	if gitv1connect.GitInternalServiceRunCreatePullRequestProcedure == "" || gitv1connect.GitInternalServiceRunMergePullRequestProcedure == "" ||
		gitv1connect.GitInternalServiceRunGetRepositoryProcedure == "" {
		t.Fatal("run rpcs are missing")
	}
	open := roundTrip(t, &gitv1.RunCreatePullRequestRequest{WorkspaceId: "1", Repository: "api", Head: "agent/x", RunId: "r1", AuthorName: "tank", Draft: true},
		&gitv1.RunCreatePullRequestRequest{})
	if open.GetRunId() != "r1" || open.GetAuthorName() != "tank" || !open.GetDraft() {
		t.Fatalf("open lost on the wire: %v", open)
	}
	merge := roundTrip(t, &gitv1.RunMergePullRequestRequest{Number: 7, ExpectedHeadSha: "abc", MergedByName: "tank", MergedByEmail: "tank@tank.chat"},
		&gitv1.RunMergePullRequestRequest{})
	if merge.GetNumber() != 7 || merge.GetExpectedHeadSha() != "abc" || merge.GetMergedByEmail() == "" {
		t.Fatalf("merge lost on the wire: %v", merge)
	}
}

// A run's pull request read from TANK git keeps its head and state, which the control plane's
// merge path reads in place of GitHub's for a repository that has moved.
func TestRunGetPullRequestSurvivesTheWire(t *testing.T) {
	if gitv1connect.GitInternalServiceRunGetPullRequestProcedure == "" {
		t.Fatal("RunGetPullRequest is missing")
	}
	got := roundTrip(t, &gitv1.RunGetPullRequestResponse{PullRequest: &gitv1.PullRequest{Number: 4, Head: "agent/fix", HeadSha: "abc",
		State: gitv1.PullRequestState_PULL_REQUEST_STATE_MERGED, Mergeable: true}}, &gitv1.RunGetPullRequestResponse{})
	if p := got.GetPullRequest(); p.GetHeadSha() != "abc" || p.GetState() != gitv1.PullRequestState_PULL_REQUEST_STATE_MERGED || !p.GetMergeable() {
		t.Fatalf("pull request lost on the wire: %v", got)
	}
}
