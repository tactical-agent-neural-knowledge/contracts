from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RepoBackend(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REPO_BACKEND_UNSPECIFIED: _ClassVar[RepoBackend]
    REPO_BACKEND_GITHUB: _ClassVar[RepoBackend]
    REPO_BACKEND_TANK: _ClassVar[RepoBackend]

class MirrorState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MIRROR_STATE_UNSPECIFIED: _ClassVar[MirrorState]
    MIRROR_STATE_NONE: _ClassVar[MirrorState]
    MIRROR_STATE_ACTIVE: _ClassVar[MirrorState]
    MIRROR_STATE_LAGGING: _ClassVar[MirrorState]
    MIRROR_STATE_ENDED: _ClassVar[MirrorState]

class PullRequestState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PULL_REQUEST_STATE_UNSPECIFIED: _ClassVar[PullRequestState]
    PULL_REQUEST_STATE_DRAFT: _ClassVar[PullRequestState]
    PULL_REQUEST_STATE_OPEN: _ClassVar[PullRequestState]
    PULL_REQUEST_STATE_MERGED: _ClassVar[PullRequestState]
    PULL_REQUEST_STATE_CLOSED: _ClassVar[PullRequestState]

class CheckConclusion(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHECK_CONCLUSION_UNSPECIFIED: _ClassVar[CheckConclusion]
    CHECK_CONCLUSION_PENDING: _ClassVar[CheckConclusion]
    CHECK_CONCLUSION_RUNNING: _ClassVar[CheckConclusion]
    CHECK_CONCLUSION_SUCCESS: _ClassVar[CheckConclusion]
    CHECK_CONCLUSION_FAILURE: _ClassVar[CheckConclusion]
    CHECK_CONCLUSION_CANCELLED: _ClassVar[CheckConclusion]

class ReviewDecision(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REVIEW_DECISION_UNSPECIFIED: _ClassVar[ReviewDecision]
    REVIEW_DECISION_APPROVE: _ClassVar[ReviewDecision]
    REVIEW_DECISION_REQUEST_CHANGES: _ClassVar[ReviewDecision]
    REVIEW_DECISION_COMMENT: _ClassVar[ReviewDecision]
REPO_BACKEND_UNSPECIFIED: RepoBackend
REPO_BACKEND_GITHUB: RepoBackend
REPO_BACKEND_TANK: RepoBackend
MIRROR_STATE_UNSPECIFIED: MirrorState
MIRROR_STATE_NONE: MirrorState
MIRROR_STATE_ACTIVE: MirrorState
MIRROR_STATE_LAGGING: MirrorState
MIRROR_STATE_ENDED: MirrorState
PULL_REQUEST_STATE_UNSPECIFIED: PullRequestState
PULL_REQUEST_STATE_DRAFT: PullRequestState
PULL_REQUEST_STATE_OPEN: PullRequestState
PULL_REQUEST_STATE_MERGED: PullRequestState
PULL_REQUEST_STATE_CLOSED: PullRequestState
CHECK_CONCLUSION_UNSPECIFIED: CheckConclusion
CHECK_CONCLUSION_PENDING: CheckConclusion
CHECK_CONCLUSION_RUNNING: CheckConclusion
CHECK_CONCLUSION_SUCCESS: CheckConclusion
CHECK_CONCLUSION_FAILURE: CheckConclusion
CHECK_CONCLUSION_CANCELLED: CheckConclusion
REVIEW_DECISION_UNSPECIFIED: ReviewDecision
REVIEW_DECISION_APPROVE: ReviewDecision
REVIEW_DECISION_REQUEST_CHANGES: ReviewDecision
REVIEW_DECISION_COMMENT: ReviewDecision

class Repository(_message.Message):
    __slots__ = ("id", "workspace_id", "name", "backend", "default_branch", "kms_key_arn", "internal_url", "clone_url", "mirror", "mirror_url", "mirror_synced_at", "last_backup_at", "created_at", "private")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    BACKEND_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_BRANCH_FIELD_NUMBER: _ClassVar[int]
    KMS_KEY_ARN_FIELD_NUMBER: _ClassVar[int]
    INTERNAL_URL_FIELD_NUMBER: _ClassVar[int]
    CLONE_URL_FIELD_NUMBER: _ClassVar[int]
    MIRROR_FIELD_NUMBER: _ClassVar[int]
    MIRROR_URL_FIELD_NUMBER: _ClassVar[int]
    MIRROR_SYNCED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_BACKUP_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    name: str
    backend: RepoBackend
    default_branch: str
    kms_key_arn: str
    internal_url: str
    clone_url: str
    mirror: MirrorState
    mirror_url: str
    mirror_synced_at: _timestamp_pb2.Timestamp
    last_backup_at: _timestamp_pb2.Timestamp
    created_at: _timestamp_pb2.Timestamp
    private: bool
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., backend: _Optional[_Union[RepoBackend, str]] = ..., default_branch: _Optional[str] = ..., kms_key_arn: _Optional[str] = ..., internal_url: _Optional[str] = ..., clone_url: _Optional[str] = ..., mirror: _Optional[_Union[MirrorState, str]] = ..., mirror_url: _Optional[str] = ..., mirror_synced_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_backup_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., private: bool = ...) -> None: ...

class CreateRepositoryRequest(_message.Message):
    __slots__ = ("workspace_id", "name", "backend", "private", "default_branch")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    BACKEND_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_BRANCH_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    name: str
    backend: RepoBackend
    private: bool
    default_branch: str
    def __init__(self, workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., backend: _Optional[_Union[RepoBackend, str]] = ..., private: bool = ..., default_branch: _Optional[str] = ...) -> None: ...

class CreateRepositoryResponse(_message.Message):
    __slots__ = ("repository",)
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    repository: Repository
    def __init__(self, repository: _Optional[_Union[Repository, _Mapping]] = ...) -> None: ...

class GetRepositoryRequest(_message.Message):
    __slots__ = ("workspace_id", "name")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    name: str
    def __init__(self, workspace_id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class GetRepositoryResponse(_message.Message):
    __slots__ = ("repository",)
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    repository: Repository
    def __init__(self, repository: _Optional[_Union[Repository, _Mapping]] = ...) -> None: ...

class ListRepositoriesRequest(_message.Message):
    __slots__ = ("workspace_id", "backend")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BACKEND_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    backend: RepoBackend
    def __init__(self, workspace_id: _Optional[str] = ..., backend: _Optional[_Union[RepoBackend, str]] = ...) -> None: ...

class ListRepositoriesResponse(_message.Message):
    __slots__ = ("repositories",)
    REPOSITORIES_FIELD_NUMBER: _ClassVar[int]
    repositories: _containers.RepeatedCompositeFieldContainer[Repository]
    def __init__(self, repositories: _Optional[_Iterable[_Union[Repository, _Mapping]]] = ...) -> None: ...

class BranchRule(_message.Message):
    __slots__ = ("id", "pattern", "require_pull_request", "required_reviews", "required_checks", "block_force_push", "block_deletion", "agents_pull_request_only", "protected_paths")
    ID_FIELD_NUMBER: _ClassVar[int]
    PATTERN_FIELD_NUMBER: _ClassVar[int]
    REQUIRE_PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_REVIEWS_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_CHECKS_FIELD_NUMBER: _ClassVar[int]
    BLOCK_FORCE_PUSH_FIELD_NUMBER: _ClassVar[int]
    BLOCK_DELETION_FIELD_NUMBER: _ClassVar[int]
    AGENTS_PULL_REQUEST_ONLY_FIELD_NUMBER: _ClassVar[int]
    PROTECTED_PATHS_FIELD_NUMBER: _ClassVar[int]
    id: str
    pattern: str
    require_pull_request: bool
    required_reviews: int
    required_checks: _containers.RepeatedScalarFieldContainer[str]
    block_force_push: bool
    block_deletion: bool
    agents_pull_request_only: bool
    protected_paths: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., pattern: _Optional[str] = ..., require_pull_request: bool = ..., required_reviews: _Optional[int] = ..., required_checks: _Optional[_Iterable[str]] = ..., block_force_push: bool = ..., block_deletion: bool = ..., agents_pull_request_only: bool = ..., protected_paths: _Optional[_Iterable[str]] = ...) -> None: ...

class ListBranchRulesRequest(_message.Message):
    __slots__ = ("workspace_id", "repository")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ...) -> None: ...

class ListBranchRulesResponse(_message.Message):
    __slots__ = ("rules",)
    RULES_FIELD_NUMBER: _ClassVar[int]
    rules: _containers.RepeatedCompositeFieldContainer[BranchRule]
    def __init__(self, rules: _Optional[_Iterable[_Union[BranchRule, _Mapping]]] = ...) -> None: ...

class SetBranchRuleRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "rule")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    RULE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    rule: BranchRule
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., rule: _Optional[_Union[BranchRule, _Mapping]] = ...) -> None: ...

class SetBranchRuleResponse(_message.Message):
    __slots__ = ("rule",)
    RULE_FIELD_NUMBER: _ClassVar[int]
    rule: BranchRule
    def __init__(self, rule: _Optional[_Union[BranchRule, _Mapping]] = ...) -> None: ...

class DeleteBranchRuleRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class DeleteBranchRuleResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class Actor(_message.Message):
    __slots__ = ("user_id", "name", "agent", "run_id", "on_behalf_of")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    AGENT_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    ON_BEHALF_OF_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    name: str
    agent: bool
    run_id: str
    on_behalf_of: str
    def __init__(self, user_id: _Optional[str] = ..., name: _Optional[str] = ..., agent: bool = ..., run_id: _Optional[str] = ..., on_behalf_of: _Optional[str] = ...) -> None: ...

class Finding(_message.Message):
    __slots__ = ("inspection", "path", "line", "message", "rule_id")
    INSPECTION_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    RULE_ID_FIELD_NUMBER: _ClassVar[int]
    inspection: str
    path: str
    line: int
    message: str
    rule_id: str
    def __init__(self, inspection: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., message: _Optional[str] = ..., rule_id: _Optional[str] = ...) -> None: ...

class Push(_message.Message):
    __slots__ = ("id", "repository", "ref", "old_sha", "new_sha", "actor", "accepted", "findings", "at")
    ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    OLD_SHA_FIELD_NUMBER: _ClassVar[int]
    NEW_SHA_FIELD_NUMBER: _ClassVar[int]
    ACTOR_FIELD_NUMBER: _ClassVar[int]
    ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    repository: str
    ref: str
    old_sha: str
    new_sha: str
    actor: Actor
    accepted: bool
    findings: _containers.RepeatedCompositeFieldContainer[Finding]
    at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., repository: _Optional[str] = ..., ref: _Optional[str] = ..., old_sha: _Optional[str] = ..., new_sha: _Optional[str] = ..., actor: _Optional[_Union[Actor, _Mapping]] = ..., accepted: bool = ..., findings: _Optional[_Iterable[_Union[Finding, _Mapping]]] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListPushesRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "ref", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    ref: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., ref: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListPushesResponse(_message.Message):
    __slots__ = ("pushes",)
    PUSHES_FIELD_NUMBER: _ClassVar[int]
    pushes: _containers.RepeatedCompositeFieldContainer[Push]
    def __init__(self, pushes: _Optional[_Iterable[_Union[Push, _Mapping]]] = ...) -> None: ...

class GetCommitAttributionRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "sha")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    sha: str
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., sha: _Optional[str] = ...) -> None: ...

class GetCommitAttributionResponse(_message.Message):
    __slots__ = ("actor", "push_id", "signed")
    ACTOR_FIELD_NUMBER: _ClassVar[int]
    PUSH_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNED_FIELD_NUMBER: _ClassVar[int]
    actor: Actor
    push_id: str
    signed: bool
    def __init__(self, actor: _Optional[_Union[Actor, _Mapping]] = ..., push_id: _Optional[str] = ..., signed: bool = ...) -> None: ...

class ReviewLineComment(_message.Message):
    __slots__ = ("path", "line", "old", "body")
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    OLD_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    path: str
    line: int
    old: bool
    body: str
    def __init__(self, path: _Optional[str] = ..., line: _Optional[int] = ..., old: bool = ..., body: _Optional[str] = ...) -> None: ...

class Review(_message.Message):
    __slots__ = ("id", "reviewer", "decision", "body", "comments", "sha", "at")
    ID_FIELD_NUMBER: _ClassVar[int]
    REVIEWER_FIELD_NUMBER: _ClassVar[int]
    DECISION_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    COMMENTS_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    reviewer: Actor
    decision: ReviewDecision
    body: str
    comments: _containers.RepeatedCompositeFieldContainer[ReviewLineComment]
    sha: str
    at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., reviewer: _Optional[_Union[Actor, _Mapping]] = ..., decision: _Optional[_Union[ReviewDecision, str]] = ..., body: _Optional[str] = ..., comments: _Optional[_Iterable[_Union[ReviewLineComment, _Mapping]]] = ..., sha: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CheckRun(_message.Message):
    __slots__ = ("id", "name", "sha", "conclusion", "summary", "runner", "started_at", "finished_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    CONCLUSION_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    RUNNER_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    FINISHED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    sha: str
    conclusion: CheckConclusion
    summary: str
    runner: str
    started_at: _timestamp_pb2.Timestamp
    finished_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., sha: _Optional[str] = ..., conclusion: _Optional[_Union[CheckConclusion, str]] = ..., summary: _Optional[str] = ..., runner: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., finished_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class PullRequest(_message.Message):
    __slots__ = ("id", "repository", "number", "title", "body", "head", "base", "head_sha", "state", "author", "reviews", "checks", "mergeable", "blocked_by", "merge_sha", "created_at", "merged_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    HEAD_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    REVIEWS_FIELD_NUMBER: _ClassVar[int]
    CHECKS_FIELD_NUMBER: _ClassVar[int]
    MERGEABLE_FIELD_NUMBER: _ClassVar[int]
    BLOCKED_BY_FIELD_NUMBER: _ClassVar[int]
    MERGE_SHA_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    MERGED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    repository: str
    number: int
    title: str
    body: str
    head: str
    base: str
    head_sha: str
    state: PullRequestState
    author: Actor
    reviews: _containers.RepeatedCompositeFieldContainer[Review]
    checks: _containers.RepeatedCompositeFieldContainer[CheckRun]
    mergeable: bool
    blocked_by: str
    merge_sha: str
    created_at: _timestamp_pb2.Timestamp
    merged_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., repository: _Optional[str] = ..., number: _Optional[int] = ..., title: _Optional[str] = ..., body: _Optional[str] = ..., head: _Optional[str] = ..., base: _Optional[str] = ..., head_sha: _Optional[str] = ..., state: _Optional[_Union[PullRequestState, str]] = ..., author: _Optional[_Union[Actor, _Mapping]] = ..., reviews: _Optional[_Iterable[_Union[Review, _Mapping]]] = ..., checks: _Optional[_Iterable[_Union[CheckRun, _Mapping]]] = ..., mergeable: bool = ..., blocked_by: _Optional[str] = ..., merge_sha: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., merged_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreatePullRequestRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "head", "base", "title", "body", "draft")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    HEAD_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    DRAFT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    head: str
    base: str
    title: str
    body: str
    draft: bool
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., head: _Optional[str] = ..., base: _Optional[str] = ..., title: _Optional[str] = ..., body: _Optional[str] = ..., draft: bool = ...) -> None: ...

class CreatePullRequestResponse(_message.Message):
    __slots__ = ("pull_request",)
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    pull_request: PullRequest
    def __init__(self, pull_request: _Optional[_Union[PullRequest, _Mapping]] = ...) -> None: ...

class GetPullRequestRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "number")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    number: int
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., number: _Optional[int] = ...) -> None: ...

class GetPullRequestResponse(_message.Message):
    __slots__ = ("pull_request",)
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    pull_request: PullRequest
    def __init__(self, pull_request: _Optional[_Union[PullRequest, _Mapping]] = ...) -> None: ...

class ListPullRequestsRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "state", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    state: PullRequestState
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., state: _Optional[_Union[PullRequestState, str]] = ..., limit: _Optional[int] = ...) -> None: ...

class ListPullRequestsResponse(_message.Message):
    __slots__ = ("pull_requests",)
    PULL_REQUESTS_FIELD_NUMBER: _ClassVar[int]
    pull_requests: _containers.RepeatedCompositeFieldContainer[PullRequest]
    def __init__(self, pull_requests: _Optional[_Iterable[_Union[PullRequest, _Mapping]]] = ...) -> None: ...

class ReviewPullRequestRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "number", "decision", "body", "comments")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    DECISION_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    COMMENTS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    number: int
    decision: ReviewDecision
    body: str
    comments: _containers.RepeatedCompositeFieldContainer[ReviewLineComment]
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., number: _Optional[int] = ..., decision: _Optional[_Union[ReviewDecision, str]] = ..., body: _Optional[str] = ..., comments: _Optional[_Iterable[_Union[ReviewLineComment, _Mapping]]] = ...) -> None: ...

class ReviewPullRequestResponse(_message.Message):
    __slots__ = ("review",)
    REVIEW_FIELD_NUMBER: _ClassVar[int]
    review: Review
    def __init__(self, review: _Optional[_Union[Review, _Mapping]] = ...) -> None: ...

class MergePullRequestRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "number", "expected_head_sha", "method")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    METHOD_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    number: int
    expected_head_sha: str
    method: str
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., number: _Optional[int] = ..., expected_head_sha: _Optional[str] = ..., method: _Optional[str] = ...) -> None: ...

class MergePullRequestResponse(_message.Message):
    __slots__ = ("pull_request",)
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    pull_request: PullRequest
    def __init__(self, pull_request: _Optional[_Union[PullRequest, _Mapping]] = ...) -> None: ...

class ListCheckRunsRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "sha")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    sha: str
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., sha: _Optional[str] = ...) -> None: ...

class ListCheckRunsResponse(_message.Message):
    __slots__ = ("checks",)
    CHECKS_FIELD_NUMBER: _ClassVar[int]
    checks: _containers.RepeatedCompositeFieldContainer[CheckRun]
    def __init__(self, checks: _Optional[_Iterable[_Union[CheckRun, _Mapping]]] = ...) -> None: ...

class GetCheckLogRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "check_run_id", "offset")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    CHECK_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    check_run_id: str
    offset: int
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., check_run_id: _Optional[str] = ..., offset: _Optional[int] = ...) -> None: ...

class GetCheckLogResponse(_message.Message):
    __slots__ = ("log", "next_offset", "done")
    LOG_FIELD_NUMBER: _ClassVar[int]
    NEXT_OFFSET_FIELD_NUMBER: _ClassVar[int]
    DONE_FIELD_NUMBER: _ClassVar[int]
    log: bytes
    next_offset: int
    done: bool
    def __init__(self, log: _Optional[bytes] = ..., next_offset: _Optional[int] = ..., done: bool = ...) -> None: ...

class Backup(_message.Message):
    __slots__ = ("id", "repository", "s3_uri", "bytes", "head_sha", "kms_key_arn", "at")
    ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    S3_URI_FIELD_NUMBER: _ClassVar[int]
    BYTES_FIELD_NUMBER: _ClassVar[int]
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    KMS_KEY_ARN_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    repository: str
    s3_uri: str
    bytes: int
    head_sha: str
    kms_key_arn: str
    at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., repository: _Optional[str] = ..., s3_uri: _Optional[str] = ..., bytes: _Optional[int] = ..., head_sha: _Optional[str] = ..., kms_key_arn: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListBackupsRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListBackupsResponse(_message.Message):
    __slots__ = ("backups",)
    BACKUPS_FIELD_NUMBER: _ClassVar[int]
    backups: _containers.RepeatedCompositeFieldContainer[Backup]
    def __init__(self, backups: _Optional[_Iterable[_Union[Backup, _Mapping]]] = ...) -> None: ...

class RestoreDrill(_message.Message):
    __slots__ = ("id", "repository", "backup_id", "state", "refs_checked", "refs_matched", "fsck_clean", "seconds", "reason", "started_at", "finished_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    BACKUP_ID_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    REFS_CHECKED_FIELD_NUMBER: _ClassVar[int]
    REFS_MATCHED_FIELD_NUMBER: _ClassVar[int]
    FSCK_CLEAN_FIELD_NUMBER: _ClassVar[int]
    SECONDS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    FINISHED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    repository: str
    backup_id: str
    state: str
    refs_checked: int
    refs_matched: int
    fsck_clean: bool
    seconds: int
    reason: str
    started_at: _timestamp_pb2.Timestamp
    finished_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., repository: _Optional[str] = ..., backup_id: _Optional[str] = ..., state: _Optional[str] = ..., refs_checked: _Optional[int] = ..., refs_matched: _Optional[int] = ..., fsck_clean: bool = ..., seconds: _Optional[int] = ..., reason: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., finished_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class StartRestoreDrillRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "backup_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    BACKUP_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    backup_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., backup_id: _Optional[str] = ...) -> None: ...

class StartRestoreDrillResponse(_message.Message):
    __slots__ = ("drill",)
    DRILL_FIELD_NUMBER: _ClassVar[int]
    drill: RestoreDrill
    def __init__(self, drill: _Optional[_Union[RestoreDrill, _Mapping]] = ...) -> None: ...

class GetRestoreDrillRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class GetRestoreDrillResponse(_message.Message):
    __slots__ = ("drill",)
    DRILL_FIELD_NUMBER: _ClassVar[int]
    drill: RestoreDrill
    def __init__(self, drill: _Optional[_Union[RestoreDrill, _Mapping]] = ...) -> None: ...

class Migration(_message.Message):
    __slots__ = ("id", "source", "repository", "state", "refs_copied", "pull_requests_copied", "pipelines_moved", "mirror", "reason", "started_at", "finished_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    REFS_COPIED_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUESTS_COPIED_FIELD_NUMBER: _ClassVar[int]
    PIPELINES_MOVED_FIELD_NUMBER: _ClassVar[int]
    MIRROR_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    FINISHED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    source: str
    repository: str
    state: str
    refs_copied: int
    pull_requests_copied: int
    pipelines_moved: bool
    mirror: MirrorState
    reason: str
    started_at: _timestamp_pb2.Timestamp
    finished_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., source: _Optional[str] = ..., repository: _Optional[str] = ..., state: _Optional[str] = ..., refs_copied: _Optional[int] = ..., pull_requests_copied: _Optional[int] = ..., pipelines_moved: bool = ..., mirror: _Optional[_Union[MirrorState, str]] = ..., reason: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., finished_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class MigrateRepositoryRequest(_message.Message):
    __slots__ = ("workspace_id", "source", "keep_mirror", "mirror_days")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    KEEP_MIRROR_FIELD_NUMBER: _ClassVar[int]
    MIRROR_DAYS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    source: str
    keep_mirror: bool
    mirror_days: int
    def __init__(self, workspace_id: _Optional[str] = ..., source: _Optional[str] = ..., keep_mirror: bool = ..., mirror_days: _Optional[int] = ...) -> None: ...

class MigrateRepositoryResponse(_message.Message):
    __slots__ = ("migration",)
    MIGRATION_FIELD_NUMBER: _ClassVar[int]
    migration: Migration
    def __init__(self, migration: _Optional[_Union[Migration, _Mapping]] = ...) -> None: ...

class GetMigrationRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class GetMigrationResponse(_message.Message):
    __slots__ = ("migration",)
    MIGRATION_FIELD_NUMBER: _ClassVar[int]
    migration: Migration
    def __init__(self, migration: _Optional[_Union[Migration, _Mapping]] = ...) -> None: ...

class EndMirrorRequest(_message.Message):
    __slots__ = ("workspace_id", "repository")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ...) -> None: ...

class EndMirrorResponse(_message.Message):
    __slots__ = ("repository",)
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    repository: Repository
    def __init__(self, repository: _Optional[_Union[Repository, _Mapping]] = ...) -> None: ...

class RunGetRepositoryRequest(_message.Message):
    __slots__ = ("workspace_id", "name")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    name: str
    def __init__(self, workspace_id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class RunGetRepositoryResponse(_message.Message):
    __slots__ = ("repository",)
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    repository: Repository
    def __init__(self, repository: _Optional[_Union[Repository, _Mapping]] = ...) -> None: ...

class RunCreatePullRequestRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "head", "base", "title", "body", "draft", "run_id", "author_name")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    HEAD_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    DRAFT_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    head: str
    base: str
    title: str
    body: str
    draft: bool
    run_id: str
    author_name: str
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., head: _Optional[str] = ..., base: _Optional[str] = ..., title: _Optional[str] = ..., body: _Optional[str] = ..., draft: bool = ..., run_id: _Optional[str] = ..., author_name: _Optional[str] = ...) -> None: ...

class RunCreatePullRequestResponse(_message.Message):
    __slots__ = ("pull_request",)
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    pull_request: PullRequest
    def __init__(self, pull_request: _Optional[_Union[PullRequest, _Mapping]] = ...) -> None: ...

class RunMergePullRequestRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "number", "expected_head_sha", "method", "run_id", "merged_by_name", "merged_by_email")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    METHOD_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    MERGED_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    MERGED_BY_EMAIL_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    number: int
    expected_head_sha: str
    method: str
    run_id: str
    merged_by_name: str
    merged_by_email: str
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., number: _Optional[int] = ..., expected_head_sha: _Optional[str] = ..., method: _Optional[str] = ..., run_id: _Optional[str] = ..., merged_by_name: _Optional[str] = ..., merged_by_email: _Optional[str] = ...) -> None: ...

class RunMergePullRequestResponse(_message.Message):
    __slots__ = ("pull_request",)
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    pull_request: PullRequest
    def __init__(self, pull_request: _Optional[_Union[PullRequest, _Mapping]] = ...) -> None: ...

class RunGetPullRequestRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "number", "run_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    number: int
    run_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., number: _Optional[int] = ..., run_id: _Optional[str] = ...) -> None: ...

class RunGetPullRequestResponse(_message.Message):
    __slots__ = ("pull_request",)
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    pull_request: PullRequest
    def __init__(self, pull_request: _Optional[_Union[PullRequest, _Mapping]] = ...) -> None: ...

class GrantSandboxCopyRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "ref", "run_id", "push")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    PUSH_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    ref: str
    run_id: str
    push: bool
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., ref: _Optional[str] = ..., run_id: _Optional[str] = ..., push: bool = ...) -> None: ...

class GrantSandboxCopyResponse(_message.Message):
    __slots__ = ("url", "grant", "expires_at")
    URL_FIELD_NUMBER: _ClassVar[int]
    GRANT_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    url: str
    grant: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, url: _Optional[str] = ..., grant: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class RefUpdate(_message.Message):
    __slots__ = ("ref", "old_sha", "new_sha")
    REF_FIELD_NUMBER: _ClassVar[int]
    OLD_SHA_FIELD_NUMBER: _ClassVar[int]
    NEW_SHA_FIELD_NUMBER: _ClassVar[int]
    ref: str
    old_sha: str
    new_sha: str
    def __init__(self, ref: _Optional[str] = ..., old_sha: _Optional[str] = ..., new_sha: _Optional[str] = ...) -> None: ...

class InspectPushRequest(_message.Message):
    __slots__ = ("repository", "updates", "grant")
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    UPDATES_FIELD_NUMBER: _ClassVar[int]
    GRANT_FIELD_NUMBER: _ClassVar[int]
    repository: str
    updates: _containers.RepeatedCompositeFieldContainer[RefUpdate]
    grant: str
    def __init__(self, repository: _Optional[str] = ..., updates: _Optional[_Iterable[_Union[RefUpdate, _Mapping]]] = ..., grant: _Optional[str] = ...) -> None: ...

class InspectPushResponse(_message.Message):
    __slots__ = ("accepted", "findings", "actor", "push_id")
    ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    ACTOR_FIELD_NUMBER: _ClassVar[int]
    PUSH_ID_FIELD_NUMBER: _ClassVar[int]
    accepted: bool
    findings: _containers.RepeatedCompositeFieldContainer[Finding]
    actor: Actor
    push_id: str
    def __init__(self, accepted: bool = ..., findings: _Optional[_Iterable[_Union[Finding, _Mapping]]] = ..., actor: _Optional[_Union[Actor, _Mapping]] = ..., push_id: _Optional[str] = ...) -> None: ...

class ReportCheckRunRequest(_message.Message):
    __slots__ = ("repository", "check", "log_chunk")
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    CHECK_FIELD_NUMBER: _ClassVar[int]
    LOG_CHUNK_FIELD_NUMBER: _ClassVar[int]
    repository: str
    check: CheckRun
    log_chunk: bytes
    def __init__(self, repository: _Optional[str] = ..., check: _Optional[_Union[CheckRun, _Mapping]] = ..., log_chunk: _Optional[bytes] = ...) -> None: ...

class ReportCheckRunResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
