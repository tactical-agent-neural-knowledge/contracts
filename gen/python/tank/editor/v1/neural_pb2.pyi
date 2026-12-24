from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class InsightKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INSIGHT_KIND_UNSPECIFIED: _ClassVar[InsightKind]
    INSIGHT_KIND_KNOWLEDGE: _ClassVar[InsightKind]
    INSIGHT_KIND_BROKE_PROD: _ClassVar[InsightKind]
    INSIGHT_KIND_REGRET: _ClassVar[InsightKind]
    INSIGHT_KIND_PROD_ERRORS: _ClassVar[InsightKind]
    INSIGHT_KIND_COST: _ClassVar[InsightKind]
    INSIGHT_KIND_BOOKS: _ClassVar[InsightKind]
    INSIGHT_KIND_SHIELD: _ClassVar[InsightKind]
    INSIGHT_KIND_SPEND: _ClassVar[InsightKind]
    INSIGHT_KIND_FORGETTING: _ClassVar[InsightKind]
    INSIGHT_KIND_CONSIDERED: _ClassVar[InsightKind]
    INSIGHT_KIND_GUARDRAIL: _ClassVar[InsightKind]
    INSIGHT_KIND_FAILURE_PATTERN: _ClassVar[InsightKind]
    INSIGHT_KIND_DEPENDENCY: _ClassVar[InsightKind]

class InsightSeverity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INSIGHT_SEVERITY_UNSPECIFIED: _ClassVar[InsightSeverity]
    INSIGHT_SEVERITY_INFO: _ClassVar[InsightSeverity]
    INSIGHT_SEVERITY_WARNING: _ClassVar[InsightSeverity]
    INSIGHT_SEVERITY_ERROR: _ClassVar[InsightSeverity]

class BranchSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BRANCH_SOURCE_UNSPECIFIED: _ClassVar[BranchSource]
    BRANCH_SOURCE_ATLAS_DECISION: _ClassVar[BranchSource]
    BRANCH_SOURCE_BLUEPRINT_FRAME: _ClassVar[BranchSource]

class ReviewerKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REVIEWER_KIND_UNSPECIFIED: _ClassVar[ReviewerKind]
    REVIEWER_KIND_HISTORY: _ClassVar[ReviewerKind]
    REVIEWER_KIND_DREAM_TEAM: _ClassVar[ReviewerKind]
    REVIEWER_KIND_DEVILS_ADVOCATE: _ClassVar[ReviewerKind]
    REVIEWER_KIND_GHOST_PAIRER: _ClassVar[ReviewerKind]
    REVIEWER_KIND_BOOKS: _ClassVar[ReviewerKind]
    REVIEWER_KIND_SHIELD: _ClassVar[ReviewerKind]
    REVIEWER_KIND_SPEND: _ClassVar[ReviewerKind]

class ChangeDocKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHANGE_DOC_KIND_UNSPECIFIED: _ClassVar[ChangeDocKind]
    CHANGE_DOC_KIND_COMMIT_MESSAGE: _ClassVar[ChangeDocKind]
    CHANGE_DOC_KIND_PR_FOR_REVIEWER: _ClassVar[ChangeDocKind]
    CHANGE_DOC_KIND_PR_FOR_FUTURE: _ClassVar[ChangeDocKind]
    CHANGE_DOC_KIND_PR_FOR_NAMED_REVIEWER: _ClassVar[ChangeDocKind]
    CHANGE_DOC_KIND_ROLLBACK_PLAN: _ClassVar[ChangeDocKind]
    CHANGE_DOC_KIND_RUNBOOK_ENTRY: _ClassVar[ChangeDocKind]

class Audience(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AUDIENCE_UNSPECIFIED: _ClassVar[Audience]
    AUDIENCE_NEWCOMER: _ClassVar[Audience]
    AUDIENCE_SENIOR: _ClassVar[Audience]

class TestSource(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TEST_SOURCE_UNSPECIFIED: _ClassVar[TestSource]
    TEST_SOURCE_CALLERS: _ClassVar[TestSource]
    TEST_SOURCE_TRAFFIC: _ClassVar[TestSource]

class VariantKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    VARIANT_KIND_UNSPECIFIED: _ClassVar[VariantKind]
    VARIANT_KIND_SECOND_OPINION: _ClassVar[VariantKind]
    VARIANT_KIND_LOAD_GHOST: _ClassVar[VariantKind]
    VARIANT_KIND_WHAT_IF: _ClassVar[VariantKind]

class AcceptanceState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ACCEPTANCE_STATE_UNSPECIFIED: _ClassVar[AcceptanceState]
    ACCEPTANCE_STATE_RUNNING: _ClassVar[AcceptanceState]
    ACCEPTANCE_STATE_PASSED: _ClassVar[AcceptanceState]
    ACCEPTANCE_STATE_FAILED: _ClassVar[AcceptanceState]
    ACCEPTANCE_STATE_TIMED_OUT: _ClassVar[AcceptanceState]
INSIGHT_KIND_UNSPECIFIED: InsightKind
INSIGHT_KIND_KNOWLEDGE: InsightKind
INSIGHT_KIND_BROKE_PROD: InsightKind
INSIGHT_KIND_REGRET: InsightKind
INSIGHT_KIND_PROD_ERRORS: InsightKind
INSIGHT_KIND_COST: InsightKind
INSIGHT_KIND_BOOKS: InsightKind
INSIGHT_KIND_SHIELD: InsightKind
INSIGHT_KIND_SPEND: InsightKind
INSIGHT_KIND_FORGETTING: InsightKind
INSIGHT_KIND_CONSIDERED: InsightKind
INSIGHT_KIND_GUARDRAIL: InsightKind
INSIGHT_KIND_FAILURE_PATTERN: InsightKind
INSIGHT_KIND_DEPENDENCY: InsightKind
INSIGHT_SEVERITY_UNSPECIFIED: InsightSeverity
INSIGHT_SEVERITY_INFO: InsightSeverity
INSIGHT_SEVERITY_WARNING: InsightSeverity
INSIGHT_SEVERITY_ERROR: InsightSeverity
BRANCH_SOURCE_UNSPECIFIED: BranchSource
BRANCH_SOURCE_ATLAS_DECISION: BranchSource
BRANCH_SOURCE_BLUEPRINT_FRAME: BranchSource
REVIEWER_KIND_UNSPECIFIED: ReviewerKind
REVIEWER_KIND_HISTORY: ReviewerKind
REVIEWER_KIND_DREAM_TEAM: ReviewerKind
REVIEWER_KIND_DEVILS_ADVOCATE: ReviewerKind
REVIEWER_KIND_GHOST_PAIRER: ReviewerKind
REVIEWER_KIND_BOOKS: ReviewerKind
REVIEWER_KIND_SHIELD: ReviewerKind
REVIEWER_KIND_SPEND: ReviewerKind
CHANGE_DOC_KIND_UNSPECIFIED: ChangeDocKind
CHANGE_DOC_KIND_COMMIT_MESSAGE: ChangeDocKind
CHANGE_DOC_KIND_PR_FOR_REVIEWER: ChangeDocKind
CHANGE_DOC_KIND_PR_FOR_FUTURE: ChangeDocKind
CHANGE_DOC_KIND_PR_FOR_NAMED_REVIEWER: ChangeDocKind
CHANGE_DOC_KIND_ROLLBACK_PLAN: ChangeDocKind
CHANGE_DOC_KIND_RUNBOOK_ENTRY: ChangeDocKind
AUDIENCE_UNSPECIFIED: Audience
AUDIENCE_NEWCOMER: Audience
AUDIENCE_SENIOR: Audience
TEST_SOURCE_UNSPECIFIED: TestSource
TEST_SOURCE_CALLERS: TestSource
TEST_SOURCE_TRAFFIC: TestSource
VARIANT_KIND_UNSPECIFIED: VariantKind
VARIANT_KIND_SECOND_OPINION: VariantKind
VARIANT_KIND_LOAD_GHOST: VariantKind
VARIANT_KIND_WHAT_IF: VariantKind
ACCEPTANCE_STATE_UNSPECIFIED: AcceptanceState
ACCEPTANCE_STATE_RUNNING: AcceptanceState
ACCEPTANCE_STATE_PASSED: AcceptanceState
ACCEPTANCE_STATE_FAILED: AcceptanceState
ACCEPTANCE_STATE_TIMED_OUT: AcceptanceState

class InsightSource(_message.Message):
    __slots__ = ("kind", "ref", "title", "url")
    KIND_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    kind: str
    ref: str
    title: str
    url: str
    def __init__(self, kind: _Optional[str] = ..., ref: _Optional[str] = ..., title: _Optional[str] = ..., url: _Optional[str] = ...) -> None: ...

class LineInsight(_message.Message):
    __slots__ = ("kind", "severity", "start_line", "end_line", "title", "body", "score", "value", "unit", "sources")
    KIND_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    kind: InsightKind
    severity: InsightSeverity
    start_line: int
    end_line: int
    title: str
    body: str
    score: float
    value: float
    unit: str
    sources: _containers.RepeatedCompositeFieldContainer[InsightSource]
    def __init__(self, kind: _Optional[_Union[InsightKind, str]] = ..., severity: _Optional[_Union[InsightSeverity, str]] = ..., start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., title: _Optional[str] = ..., body: _Optional[str] = ..., score: _Optional[float] = ..., value: _Optional[float] = ..., unit: _Optional[str] = ..., sources: _Optional[_Iterable[_Union[InsightSource, _Mapping]]] = ...) -> None: ...

class GetLineInsightsRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path", "kinds", "content")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    KINDS_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    kinds: _containers.RepeatedScalarFieldContainer[InsightKind]
    content: bytes
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., kinds: _Optional[_Iterable[_Union[InsightKind, str]]] = ..., content: _Optional[bytes] = ...) -> None: ...

class GetLineInsightsResponse(_message.Message):
    __slots__ = ("insights", "sha", "status", "reason")
    INSIGHTS_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    insights: _containers.RepeatedCompositeFieldContainer[LineInsight]
    sha: str
    status: str
    reason: str
    def __init__(self, insights: _Optional[_Iterable[_Union[LineInsight, _Mapping]]] = ..., sha: _Optional[str] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class HoverKnowledgeRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path", "line", "column", "symbol")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    COLUMN_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    line: int
    column: int
    symbol: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., column: _Optional[int] = ..., symbol: _Optional[str] = ...) -> None: ...

class HoverKnowledgeResponse(_message.Message):
    __slots__ = ("markdown", "last_changed_by", "last_change_sha", "last_change_why", "pull_request", "sources")
    MARKDOWN_FIELD_NUMBER: _ClassVar[int]
    LAST_CHANGED_BY_FIELD_NUMBER: _ClassVar[int]
    LAST_CHANGE_SHA_FIELD_NUMBER: _ClassVar[int]
    LAST_CHANGE_WHY_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    markdown: str
    last_changed_by: str
    last_change_sha: str
    last_change_why: str
    pull_request: int
    sources: _containers.RepeatedCompositeFieldContainer[InsightSource]
    def __init__(self, markdown: _Optional[str] = ..., last_changed_by: _Optional[str] = ..., last_change_sha: _Optional[str] = ..., last_change_why: _Optional[str] = ..., pull_request: _Optional[int] = ..., sources: _Optional[_Iterable[_Union[InsightSource, _Mapping]]] = ...) -> None: ...

class BiographyEntry(_message.Message):
    __slots__ = ("at", "who", "agent", "what", "why", "broke", "sources")
    AT_FIELD_NUMBER: _ClassVar[int]
    WHO_FIELD_NUMBER: _ClassVar[int]
    AGENT_FIELD_NUMBER: _ClassVar[int]
    WHAT_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    BROKE_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    at: _timestamp_pb2.Timestamp
    who: str
    agent: bool
    what: str
    why: str
    broke: str
    sources: _containers.RepeatedCompositeFieldContainer[InsightSource]
    def __init__(self, at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., who: _Optional[str] = ..., agent: bool = ..., what: _Optional[str] = ..., why: _Optional[str] = ..., broke: _Optional[str] = ..., sources: _Optional[_Iterable[_Union[InsightSource, _Mapping]]] = ...) -> None: ...

class GetFileBiographyRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path", "limit")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    limit: int
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class GetFileBiographyResponse(_message.Message):
    __slots__ = ("summary", "entries")
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    summary: str
    entries: _containers.RepeatedCompositeFieldContainer[BiographyEntry]
    def __init__(self, summary: _Optional[str] = ..., entries: _Optional[_Iterable[_Union[BiographyEntry, _Mapping]]] = ...) -> None: ...

class GuardrailFinding(_message.Message):
    __slots__ = ("guardrail_id", "rule", "start_line", "end_line", "start_column", "end_column", "message", "severity")
    GUARDRAIL_ID_FIELD_NUMBER: _ClassVar[int]
    RULE_FIELD_NUMBER: _ClassVar[int]
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    START_COLUMN_FIELD_NUMBER: _ClassVar[int]
    END_COLUMN_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    guardrail_id: str
    rule: str
    start_line: int
    end_line: int
    start_column: int
    end_column: int
    message: str
    severity: InsightSeverity
    def __init__(self, guardrail_id: _Optional[str] = ..., rule: _Optional[str] = ..., start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., start_column: _Optional[int] = ..., end_column: _Optional[int] = ..., message: _Optional[str] = ..., severity: _Optional[_Union[InsightSeverity, str]] = ...) -> None: ...

class LintGuardrailsRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "path", "content")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    path: str
    content: bytes
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., path: _Optional[str] = ..., content: _Optional[bytes] = ...) -> None: ...

class LintGuardrailsResponse(_message.Message):
    __slots__ = ("findings",)
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    findings: _containers.RepeatedCompositeFieldContainer[GuardrailFinding]
    def __init__(self, findings: _Optional[_Iterable[_Union[GuardrailFinding, _Mapping]]] = ...) -> None: ...

class InfraLogLine(_message.Message):
    __slots__ = ("at", "level", "text")
    AT_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    at: _timestamp_pb2.Timestamp
    level: str
    text: str
    def __init__(self, at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., level: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class GetInfraLensRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path", "symbol", "line")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    symbol: str
    line: int
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., symbol: _Optional[str] = ..., line: _Optional[int] = ...) -> None: ...

class GetInfraLensResponse(_message.Message):
    __slots__ = ("connection", "resource", "requests_per_minute", "error_rate", "cost_usd_per_day", "logs", "status", "reason")
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    REQUESTS_PER_MINUTE_FIELD_NUMBER: _ClassVar[int]
    ERROR_RATE_FIELD_NUMBER: _ClassVar[int]
    COST_USD_PER_DAY_FIELD_NUMBER: _ClassVar[int]
    LOGS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    connection: str
    resource: str
    requests_per_minute: float
    error_rate: float
    cost_usd_per_day: float
    logs: _containers.RepeatedCompositeFieldContainer[InfraLogLine]
    status: str
    reason: str
    def __init__(self, connection: _Optional[str] = ..., resource: _Optional[str] = ..., requests_per_minute: _Optional[float] = ..., error_rate: _Optional[float] = ..., cost_usd_per_day: _Optional[float] = ..., logs: _Optional[_Iterable[_Union[InfraLogLine, _Mapping]]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class RecordConsideredChangeRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "path", "start_line", "end_line", "why", "run_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    path: str
    start_line: int
    end_line: int
    why: str
    run_id: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., path: _Optional[str] = ..., start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., why: _Optional[str] = ..., run_id: _Optional[str] = ...) -> None: ...

class RecordConsideredChangeResponse(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class CoEditCursor(_message.Message):
    __slots__ = ("who", "agent", "run_id", "line", "column", "selection_end_line", "selection_end_column")
    WHO_FIELD_NUMBER: _ClassVar[int]
    AGENT_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    COLUMN_FIELD_NUMBER: _ClassVar[int]
    SELECTION_END_LINE_FIELD_NUMBER: _ClassVar[int]
    SELECTION_END_COLUMN_FIELD_NUMBER: _ClassVar[int]
    who: str
    agent: bool
    run_id: str
    line: int
    column: int
    selection_end_line: int
    selection_end_column: int
    def __init__(self, who: _Optional[str] = ..., agent: bool = ..., run_id: _Optional[str] = ..., line: _Optional[int] = ..., column: _Optional[int] = ..., selection_end_line: _Optional[int] = ..., selection_end_column: _Optional[int] = ...) -> None: ...

class AgentHunk(_message.Message):
    __slots__ = ("id", "run_id", "path", "start_line", "end_line", "patch", "why", "state")
    ID_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    id: str
    run_id: str
    path: str
    start_line: int
    end_line: int
    patch: str
    why: str
    state: str
    def __init__(self, id: _Optional[str] = ..., run_id: _Optional[str] = ..., path: _Optional[str] = ..., start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., patch: _Optional[str] = ..., why: _Optional[str] = ..., state: _Optional[str] = ...) -> None: ...

class WatchCoEditRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ...) -> None: ...

class WatchCoEditResponse(_message.Message):
    __slots__ = ("cursor", "hunk", "commentary", "left")
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    HUNK_FIELD_NUMBER: _ClassVar[int]
    COMMENTARY_FIELD_NUMBER: _ClassVar[int]
    LEFT_FIELD_NUMBER: _ClassVar[int]
    cursor: CoEditCursor
    hunk: AgentHunk
    commentary: str
    left: str
    def __init__(self, cursor: _Optional[_Union[CoEditCursor, _Mapping]] = ..., hunk: _Optional[_Union[AgentHunk, _Mapping]] = ..., commentary: _Optional[str] = ..., left: _Optional[str] = ...) -> None: ...

class UpdateCoEditCursorRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path", "cursor")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    cursor: CoEditCursor
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., cursor: _Optional[_Union[CoEditCursor, _Mapping]] = ...) -> None: ...

class UpdateCoEditCursorResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DecideAgentHunkRequest(_message.Message):
    __slots__ = ("channel_id", "hunk_id", "accept", "reason")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    HUNK_ID_FIELD_NUMBER: _ClassVar[int]
    ACCEPT_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    hunk_id: str
    accept: bool
    reason: str
    def __init__(self, channel_id: _Optional[str] = ..., hunk_id: _Optional[str] = ..., accept: bool = ..., reason: _Optional[str] = ...) -> None: ...

class DecideAgentHunkResponse(_message.Message):
    __slots__ = ("hunk",)
    HUNK_FIELD_NUMBER: _ClassVar[int]
    hunk: AgentHunk
    def __init__(self, hunk: _Optional[_Union[AgentHunk, _Mapping]] = ...) -> None: ...

class TimelineEdit(_message.Message):
    __slots__ = ("at", "seq", "patch", "reasoning", "tool")
    AT_FIELD_NUMBER: _ClassVar[int]
    SEQ_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    REASONING_FIELD_NUMBER: _ClassVar[int]
    TOOL_FIELD_NUMBER: _ClassVar[int]
    at: _timestamp_pb2.Timestamp
    seq: int
    patch: str
    reasoning: str
    tool: str
    def __init__(self, at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., seq: _Optional[int] = ..., patch: _Optional[str] = ..., reasoning: _Optional[str] = ..., tool: _Optional[str] = ...) -> None: ...

class GetRunTimelineRequest(_message.Message):
    __slots__ = ("channel_id", "run_id", "path")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    run_id: str
    path: str
    def __init__(self, channel_id: _Optional[str] = ..., run_id: _Optional[str] = ..., path: _Optional[str] = ...) -> None: ...

class GetRunTimelineResponse(_message.Message):
    __slots__ = ("edits", "paths")
    EDITS_FIELD_NUMBER: _ClassVar[int]
    PATHS_FIELD_NUMBER: _ClassVar[int]
    edits: _containers.RepeatedCompositeFieldContainer[TimelineEdit]
    paths: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, edits: _Optional[_Iterable[_Union[TimelineEdit, _Mapping]]] = ..., paths: _Optional[_Iterable[str]] = ...) -> None: ...

class AskAboutCodeRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path", "start_line", "end_line", "question")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    start_line: int
    end_line: int
    question: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., question: _Optional[str] = ...) -> None: ...

class AskAboutCodeResponse(_message.Message):
    __slots__ = ("message_id", "thread_id")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ID_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    thread_id: str
    def __init__(self, message_id: _Optional[str] = ..., thread_id: _Optional[str] = ...) -> None: ...

class PaletteToPlanRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "command", "open_paths")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    OPEN_PATHS_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    command: str
    open_paths: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., command: _Optional[str] = ..., open_paths: _Optional[_Iterable[str]] = ...) -> None: ...

class PaletteToPlanResponse(_message.Message):
    __slots__ = ("run_id", "thread_id")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ID_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    thread_id: str
    def __init__(self, run_id: _Optional[str] = ..., thread_id: _Optional[str] = ...) -> None: ...

class BranchFromSourceRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "source", "source_id", "board_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    source: BranchSource
    source_id: str
    board_id: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., source: _Optional[_Union[BranchSource, str]] = ..., source_id: _Optional[str] = ..., board_id: _Optional[str] = ...) -> None: ...

class BranchFromSourceResponse(_message.Message):
    __slots__ = ("branch", "open_paths", "sha")
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    OPEN_PATHS_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    branch: str
    open_paths: _containers.RepeatedScalarFieldContainer[str]
    sha: str
    def __init__(self, branch: _Optional[str] = ..., open_paths: _Optional[_Iterable[str]] = ..., sha: _Optional[str] = ...) -> None: ...

class VoiceRefactorRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path", "session_id", "transcript", "content")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    TRANSCRIPT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    session_id: str
    transcript: str
    content: bytes
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., session_id: _Optional[str] = ..., transcript: _Optional[str] = ..., content: _Optional[bytes] = ...) -> None: ...

class VoiceRefactorResponse(_message.Message):
    __slots__ = ("session_id", "patch", "summary")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    patch: str
    summary: str
    def __init__(self, session_id: _Optional[str] = ..., patch: _Optional[str] = ..., summary: _Optional[str] = ...) -> None: ...

class ReviewFinding(_message.Message):
    __slots__ = ("reviewer", "severity", "path", "start_line", "end_line", "title", "body", "suggestion", "sources")
    REVIEWER_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    SUGGESTION_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    reviewer: ReviewerKind
    severity: InsightSeverity
    path: str
    start_line: int
    end_line: int
    title: str
    body: str
    suggestion: str
    sources: _containers.RepeatedCompositeFieldContainer[InsightSource]
    def __init__(self, reviewer: _Optional[_Union[ReviewerKind, str]] = ..., severity: _Optional[_Union[InsightSeverity, str]] = ..., path: _Optional[str] = ..., start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., title: _Optional[str] = ..., body: _Optional[str] = ..., suggestion: _Optional[str] = ..., sources: _Optional[_Iterable[_Union[InsightSource, _Mapping]]] = ...) -> None: ...

class ReviewChangeRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "base", "head", "patch", "reviewers", "contributor")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    HEAD_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    REVIEWERS_FIELD_NUMBER: _ClassVar[int]
    CONTRIBUTOR_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    base: str
    head: str
    patch: str
    reviewers: _containers.RepeatedScalarFieldContainer[ReviewerKind]
    contributor: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., base: _Optional[str] = ..., head: _Optional[str] = ..., patch: _Optional[str] = ..., reviewers: _Optional[_Iterable[_Union[ReviewerKind, str]]] = ..., contributor: _Optional[str] = ...) -> None: ...

class ReviewChangeResponse(_message.Message):
    __slots__ = ("findings", "summary")
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    findings: _containers.RepeatedCompositeFieldContainer[ReviewFinding]
    summary: str
    def __init__(self, findings: _Optional[_Iterable[_Union[ReviewFinding, _Mapping]]] = ..., summary: _Optional[str] = ...) -> None: ...

class BlastTarget(_message.Message):
    __slots__ = ("kind", "id", "name", "why")
    KIND_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    kind: str
    id: str
    name: str
    why: str
    def __init__(self, kind: _Optional[str] = ..., id: _Optional[str] = ..., name: _Optional[str] = ..., why: _Optional[str] = ...) -> None: ...

class GetBlastRadiusRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "patch")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    patch: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., patch: _Optional[str] = ...) -> None: ...

class GetBlastRadiusResponse(_message.Message):
    __slots__ = ("targets",)
    TARGETS_FIELD_NUMBER: _ClassVar[int]
    targets: _containers.RepeatedCompositeFieldContainer[BlastTarget]
    def __init__(self, targets: _Optional[_Iterable[_Union[BlastTarget, _Mapping]]] = ...) -> None: ...

class ChangeDoc(_message.Message):
    __slots__ = ("kind", "title", "body", "sources")
    KIND_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    kind: ChangeDocKind
    title: str
    body: str
    sources: _containers.RepeatedCompositeFieldContainer[InsightSource]
    def __init__(self, kind: _Optional[_Union[ChangeDocKind, str]] = ..., title: _Optional[str] = ..., body: _Optional[str] = ..., sources: _Optional[_Iterable[_Union[InsightSource, _Mapping]]] = ...) -> None: ...

class SessionActivity(_message.Message):
    __slots__ = ("opened_paths", "searches", "commands", "keystrokes", "seconds")
    OPENED_PATHS_FIELD_NUMBER: _ClassVar[int]
    SEARCHES_FIELD_NUMBER: _ClassVar[int]
    COMMANDS_FIELD_NUMBER: _ClassVar[int]
    KEYSTROKES_FIELD_NUMBER: _ClassVar[int]
    SECONDS_FIELD_NUMBER: _ClassVar[int]
    opened_paths: _containers.RepeatedScalarFieldContainer[str]
    searches: _containers.RepeatedScalarFieldContainer[str]
    commands: _containers.RepeatedScalarFieldContainer[str]
    keystrokes: int
    seconds: int
    def __init__(self, opened_paths: _Optional[_Iterable[str]] = ..., searches: _Optional[_Iterable[str]] = ..., commands: _Optional[_Iterable[str]] = ..., keystrokes: _Optional[int] = ..., seconds: _Optional[int] = ...) -> None: ...

class DraftChangeDocsRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "base", "head", "patch", "kinds", "activity", "reviewer")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    HEAD_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    KINDS_FIELD_NUMBER: _ClassVar[int]
    ACTIVITY_FIELD_NUMBER: _ClassVar[int]
    REVIEWER_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    base: str
    head: str
    patch: str
    kinds: _containers.RepeatedScalarFieldContainer[ChangeDocKind]
    activity: SessionActivity
    reviewer: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., base: _Optional[str] = ..., head: _Optional[str] = ..., patch: _Optional[str] = ..., kinds: _Optional[_Iterable[_Union[ChangeDocKind, str]]] = ..., activity: _Optional[_Union[SessionActivity, _Mapping]] = ..., reviewer: _Optional[str] = ...) -> None: ...

class DraftChangeDocsResponse(_message.Message):
    __slots__ = ("docs",)
    DOCS_FIELD_NUMBER: _ClassVar[int]
    docs: _containers.RepeatedCompositeFieldContainer[ChangeDoc]
    def __init__(self, docs: _Optional[_Iterable[_Union[ChangeDoc, _Mapping]]] = ...) -> None: ...

class ExplainCodeRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path", "start_line", "end_line", "audience")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    AUDIENCE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    start_line: int
    end_line: int
    audience: Audience
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., audience: _Optional[_Union[Audience, str]] = ...) -> None: ...

class ExplainCodeResponse(_message.Message):
    __slots__ = ("markdown", "audience", "sources")
    MARKDOWN_FIELD_NUMBER: _ClassVar[int]
    AUDIENCE_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    markdown: str
    audience: Audience
    sources: _containers.RepeatedCompositeFieldContainer[InsightSource]
    def __init__(self, markdown: _Optional[str] = ..., audience: _Optional[_Union[Audience, str]] = ..., sources: _Optional[_Iterable[_Union[InsightSource, _Mapping]]] = ...) -> None: ...

class ToneCheckRequest(_message.Message):
    __slots__ = ("channel_id", "text", "kind")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    text: str
    kind: str
    def __init__(self, channel_id: _Optional[str] = ..., text: _Optional[str] = ..., kind: _Optional[str] = ...) -> None: ...

class ToneCheckResponse(_message.Message):
    __slots__ = ("rewritten", "rushed", "note")
    REWRITTEN_FIELD_NUMBER: _ClassVar[int]
    RUSHED_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    rewritten: str
    rushed: bool
    note: str
    def __init__(self, rewritten: _Optional[str] = ..., rushed: bool = ..., note: _Optional[str] = ...) -> None: ...

class RevertBet(_message.Message):
    __slots__ = ("repo", "pull_request", "probability", "placed_at", "outcome", "why")
    REPO_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    PROBABILITY_FIELD_NUMBER: _ClassVar[int]
    PLACED_AT_FIELD_NUMBER: _ClassVar[int]
    OUTCOME_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    repo: str
    pull_request: int
    probability: float
    placed_at: _timestamp_pb2.Timestamp
    outcome: str
    why: str
    def __init__(self, repo: _Optional[str] = ..., pull_request: _Optional[int] = ..., probability: _Optional[float] = ..., placed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., outcome: _Optional[str] = ..., why: _Optional[str] = ...) -> None: ...

class GetRevertBetsRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "limit")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    limit: int
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class GetRevertBetsResponse(_message.Message):
    __slots__ = ("bets", "settled", "brier")
    BETS_FIELD_NUMBER: _ClassVar[int]
    SETTLED_FIELD_NUMBER: _ClassVar[int]
    BRIER_FIELD_NUMBER: _ClassVar[int]
    bets: _containers.RepeatedCompositeFieldContainer[RevertBet]
    settled: int
    brier: float
    def __init__(self, bets: _Optional[_Iterable[_Union[RevertBet, _Mapping]]] = ..., settled: _Optional[int] = ..., brier: _Optional[float] = ...) -> None: ...

class NarrateSandboxRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class NarrateSandboxResponse(_message.Message):
    __slots__ = ("at", "line", "terminal_id")
    AT_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    TERMINAL_ID_FIELD_NUMBER: _ClassVar[int]
    at: _timestamp_pb2.Timestamp
    line: str
    terminal_id: str
    def __init__(self, at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., line: _Optional[str] = ..., terminal_id: _Optional[str] = ...) -> None: ...

class StackFrameStory(_message.Message):
    __slots__ = ("path", "line", "function", "commit_sha", "commit_why", "explanation")
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    FUNCTION_FIELD_NUMBER: _ClassVar[int]
    COMMIT_SHA_FIELD_NUMBER: _ClassVar[int]
    COMMIT_WHY_FIELD_NUMBER: _ClassVar[int]
    EXPLANATION_FIELD_NUMBER: _ClassVar[int]
    path: str
    line: int
    function: str
    commit_sha: str
    commit_why: str
    explanation: str
    def __init__(self, path: _Optional[str] = ..., line: _Optional[int] = ..., function: _Optional[str] = ..., commit_sha: _Optional[str] = ..., commit_why: _Optional[str] = ..., explanation: _Optional[str] = ...) -> None: ...

class ExplainStackTraceRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "trace")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    TRACE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    trace: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., trace: _Optional[str] = ...) -> None: ...

class ExplainStackTraceResponse(_message.Message):
    __slots__ = ("summary", "frames", "likely_cause_sha")
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    FRAMES_FIELD_NUMBER: _ClassVar[int]
    LIKELY_CAUSE_SHA_FIELD_NUMBER: _ClassVar[int]
    summary: str
    frames: _containers.RepeatedCompositeFieldContainer[StackFrameStory]
    likely_cause_sha: str
    def __init__(self, summary: _Optional[str] = ..., frames: _Optional[_Iterable[_Union[StackFrameStory, _Mapping]]] = ..., likely_cause_sha: _Optional[str] = ...) -> None: ...

class ProposedTest(_message.Message):
    __slots__ = ("path", "name", "code", "why", "source")
    PATH_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    path: str
    name: str
    code: str
    why: str
    source: TestSource
    def __init__(self, path: _Optional[str] = ..., name: _Optional[str] = ..., code: _Optional[str] = ..., why: _Optional[str] = ..., source: _Optional[_Union[TestSource, str]] = ...) -> None: ...

class ProposeTestsRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path", "symbol", "sources")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    symbol: str
    sources: _containers.RepeatedScalarFieldContainer[TestSource]
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., symbol: _Optional[str] = ..., sources: _Optional[_Iterable[_Union[TestSource, str]]] = ...) -> None: ...

class ProposeTestsResponse(_message.Message):
    __slots__ = ("tests",)
    TESTS_FIELD_NUMBER: _ClassVar[int]
    tests: _containers.RepeatedCompositeFieldContainer[ProposedTest]
    def __init__(self, tests: _Optional[_Iterable[_Union[ProposedTest, _Mapping]]] = ...) -> None: ...

class ExecutionSample(_message.Message):
    __slots__ = ("run_id", "at", "args_json", "result_json", "error", "duration_ms", "locals")
    class LocalsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: int
        value: str
        def __init__(self, key: _Optional[int] = ..., value: _Optional[str] = ...) -> None: ...
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    ARGS_JSON_FIELD_NUMBER: _ClassVar[int]
    RESULT_JSON_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    LOCALS_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    at: _timestamp_pb2.Timestamp
    args_json: str
    result_json: str
    error: str
    duration_ms: int
    locals: _containers.ScalarMap[int, str]
    def __init__(self, run_id: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., args_json: _Optional[str] = ..., result_json: _Optional[str] = ..., error: _Optional[str] = ..., duration_ms: _Optional[int] = ..., locals: _Optional[_Mapping[int, str]] = ...) -> None: ...

class GetExecutionHistoryRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "path", "symbol", "limit")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    path: str
    symbol: str
    limit: int
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., path: _Optional[str] = ..., symbol: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class GetExecutionHistoryResponse(_message.Message):
    __slots__ = ("samples",)
    SAMPLES_FIELD_NUMBER: _ClassVar[int]
    samples: _containers.RepeatedCompositeFieldContainer[ExecutionSample]
    def __init__(self, samples: _Optional[_Iterable[_Union[ExecutionSample, _Mapping]]] = ...) -> None: ...

class VariantSandbox(_message.Message):
    __slots__ = ("id", "kind", "state", "prompt", "patch", "report", "preview_url", "reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    REPORT_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_URL_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: VariantKind
    state: str
    prompt: str
    patch: str
    report: str
    preview_url: str
    reason: str
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[_Union[VariantKind, str]] = ..., state: _Optional[str] = ..., prompt: _Optional[str] = ..., patch: _Optional[str] = ..., report: _Optional[str] = ..., preview_url: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class StartVariantSandboxRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "kind", "path", "symbol", "prompt")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    kind: VariantKind
    path: str
    symbol: str
    prompt: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., kind: _Optional[_Union[VariantKind, str]] = ..., path: _Optional[str] = ..., symbol: _Optional[str] = ..., prompt: _Optional[str] = ...) -> None: ...

class StartVariantSandboxResponse(_message.Message):
    __slots__ = ("variant",)
    VARIANT_FIELD_NUMBER: _ClassVar[int]
    variant: VariantSandbox
    def __init__(self, variant: _Optional[_Union[VariantSandbox, _Mapping]] = ...) -> None: ...

class GetVariantSandboxRequest(_message.Message):
    __slots__ = ("channel_id", "id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    id: str
    def __init__(self, channel_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class GetVariantSandboxResponse(_message.Message):
    __slots__ = ("variant",)
    VARIANT_FIELD_NUMBER: _ClassVar[int]
    variant: VariantSandbox
    def __init__(self, variant: _Optional[_Union[VariantSandbox, _Mapping]] = ...) -> None: ...

class ConflictResolution(_message.Message):
    __slots__ = ("path", "merged", "reasoning", "sources")
    PATH_FIELD_NUMBER: _ClassVar[int]
    MERGED_FIELD_NUMBER: _ClassVar[int]
    REASONING_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    path: str
    merged: str
    reasoning: str
    sources: _containers.RepeatedCompositeFieldContainer[InsightSource]
    def __init__(self, path: _Optional[str] = ..., merged: _Optional[str] = ..., reasoning: _Optional[str] = ..., sources: _Optional[_Iterable[_Union[InsightSource, _Mapping]]] = ...) -> None: ...

class ResolveConflictsRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "base", "ours", "theirs")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    OURS_FIELD_NUMBER: _ClassVar[int]
    THEIRS_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    base: str
    ours: str
    theirs: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., base: _Optional[str] = ..., ours: _Optional[str] = ..., theirs: _Optional[str] = ...) -> None: ...

class ResolveConflictsResponse(_message.Message):
    __slots__ = ("resolutions", "unresolved")
    RESOLUTIONS_FIELD_NUMBER: _ClassVar[int]
    UNRESOLVED_FIELD_NUMBER: _ClassVar[int]
    resolutions: _containers.RepeatedCompositeFieldContainer[ConflictResolution]
    unresolved: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, resolutions: _Optional[_Iterable[_Union[ConflictResolution, _Mapping]]] = ..., unresolved: _Optional[_Iterable[str]] = ...) -> None: ...

class PredictedConflict(_message.Message):
    __slots__ = ("path", "start_line", "end_line", "other_who", "other_branch", "why")
    PATH_FIELD_NUMBER: _ClassVar[int]
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    OTHER_WHO_FIELD_NUMBER: _ClassVar[int]
    OTHER_BRANCH_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    path: str
    start_line: int
    end_line: int
    other_who: str
    other_branch: str
    why: str
    def __init__(self, path: _Optional[str] = ..., start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., other_who: _Optional[str] = ..., other_branch: _Optional[str] = ..., why: _Optional[str] = ...) -> None: ...

class PredictConflictsRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "patch")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    patch: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., patch: _Optional[str] = ...) -> None: ...

class PredictConflictsResponse(_message.Message):
    __slots__ = ("conflicts",)
    CONFLICTS_FIELD_NUMBER: _ClassVar[int]
    conflicts: _containers.RepeatedCompositeFieldContainer[PredictedConflict]
    def __init__(self, conflicts: _Optional[_Iterable[_Union[PredictedConflict, _Mapping]]] = ...) -> None: ...

class SimilarCode(_message.Message):
    __slots__ = ("repo", "path", "start_line", "end_line", "similarity", "note", "failure_pattern")
    REPO_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    SIMILARITY_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    FAILURE_PATTERN_FIELD_NUMBER: _ClassVar[int]
    repo: str
    path: str
    start_line: int
    end_line: int
    similarity: float
    note: str
    failure_pattern: bool
    def __init__(self, repo: _Optional[str] = ..., path: _Optional[str] = ..., start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., similarity: _Optional[float] = ..., note: _Optional[str] = ..., failure_pattern: bool = ...) -> None: ...

class FindSimilarCodeRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path", "content", "include_failure_patterns")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_FAILURE_PATTERNS_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    content: bytes
    include_failure_patterns: bool
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., content: _Optional[bytes] = ..., include_failure_patterns: bool = ...) -> None: ...

class FindSimilarCodeResponse(_message.Message):
    __slots__ = ("matches",)
    MATCHES_FIELD_NUMBER: _ClassVar[int]
    matches: _containers.RepeatedCompositeFieldContainer[SimilarCode]
    def __init__(self, matches: _Optional[_Iterable[_Union[SimilarCode, _Mapping]]] = ...) -> None: ...

class DependencyForecast(_message.Message):
    __slots__ = ("name", "current", "next", "break_probability", "why", "sources")
    NAME_FIELD_NUMBER: _ClassVar[int]
    CURRENT_FIELD_NUMBER: _ClassVar[int]
    NEXT_FIELD_NUMBER: _ClassVar[int]
    BREAK_PROBABILITY_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    name: str
    current: str
    next: str
    break_probability: float
    why: str
    sources: _containers.RepeatedCompositeFieldContainer[InsightSource]
    def __init__(self, name: _Optional[str] = ..., current: _Optional[str] = ..., next: _Optional[str] = ..., break_probability: _Optional[float] = ..., why: _Optional[str] = ..., sources: _Optional[_Iterable[_Union[InsightSource, _Mapping]]] = ...) -> None: ...

class GetDependencyWeatherRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ...) -> None: ...

class GetDependencyWeatherResponse(_message.Message):
    __slots__ = ("forecasts", "read_at")
    FORECASTS_FIELD_NUMBER: _ClassVar[int]
    READ_AT_FIELD_NUMBER: _ClassVar[int]
    forecasts: _containers.RepeatedCompositeFieldContainer[DependencyForecast]
    read_at: _timestamp_pb2.Timestamp
    def __init__(self, forecasts: _Optional[_Iterable[_Union[DependencyForecast, _Mapping]]] = ..., read_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ArchitectureNode(_message.Message):
    __slots__ = ("id", "label", "kind", "paths", "changed")
    ID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    PATHS_FIELD_NUMBER: _ClassVar[int]
    CHANGED_FIELD_NUMBER: _ClassVar[int]
    id: str
    label: str
    kind: str
    paths: _containers.RepeatedScalarFieldContainer[str]
    changed: bool
    def __init__(self, id: _Optional[str] = ..., label: _Optional[str] = ..., kind: _Optional[str] = ..., paths: _Optional[_Iterable[str]] = ..., changed: bool = ...) -> None: ...

class ArchitectureEdge(_message.Message):
    __slots__ = ("to", "label")
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    to: str
    label: str
    def __init__(self, to: _Optional[str] = ..., label: _Optional[str] = ..., **kwargs) -> None: ...

class GetArchitectureRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "patch")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    patch: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., patch: _Optional[str] = ...) -> None: ...

class GetArchitectureResponse(_message.Message):
    __slots__ = ("nodes", "edges", "sha")
    NODES_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    nodes: _containers.RepeatedCompositeFieldContainer[ArchitectureNode]
    edges: _containers.RepeatedCompositeFieldContainer[ArchitectureEdge]
    sha: str
    def __init__(self, nodes: _Optional[_Iterable[_Union[ArchitectureNode, _Mapping]]] = ..., edges: _Optional[_Iterable[_Union[ArchitectureEdge, _Mapping]]] = ..., sha: _Optional[str] = ...) -> None: ...

class UndoStep(_message.Message):
    __slots__ = ("kind", "target", "description", "state", "reason")
    KIND_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    kind: str
    target: str
    description: str
    state: str
    reason: str
    def __init__(self, kind: _Optional[str] = ..., target: _Optional[str] = ..., description: _Optional[str] = ..., state: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class PlanOrgUndoRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "sha")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    sha: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., sha: _Optional[str] = ...) -> None: ...

class PlanOrgUndoResponse(_message.Message):
    __slots__ = ("plan_id", "steps")
    PLAN_ID_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    plan_id: str
    steps: _containers.RepeatedCompositeFieldContainer[UndoStep]
    def __init__(self, plan_id: _Optional[str] = ..., steps: _Optional[_Iterable[_Union[UndoStep, _Mapping]]] = ...) -> None: ...

class ApplyOrgUndoRequest(_message.Message):
    __slots__ = ("channel_id", "plan_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    PLAN_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    plan_id: str
    def __init__(self, channel_id: _Optional[str] = ..., plan_id: _Optional[str] = ...) -> None: ...

class ApplyOrgUndoResponse(_message.Message):
    __slots__ = ("steps", "thread_id")
    STEPS_FIELD_NUMBER: _ClassVar[int]
    THREAD_ID_FIELD_NUMBER: _ClassVar[int]
    steps: _containers.RepeatedCompositeFieldContainer[UndoStep]
    thread_id: str
    def __init__(self, steps: _Optional[_Iterable[_Union[UndoStep, _Mapping]]] = ..., thread_id: _Optional[str] = ...) -> None: ...

class AcceptanceCheck(_message.Message):
    __slots__ = ("id", "name", "command")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    command: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., command: _Optional[str] = ...) -> None: ...

class AcceptanceResult(_message.Message):
    __slots__ = ("check_id", "state", "exit_code", "output_tail", "finished_at", "duration_ms", "commit_sha")
    CHECK_ID_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    EXIT_CODE_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TAIL_FIELD_NUMBER: _ClassVar[int]
    FINISHED_AT_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    COMMIT_SHA_FIELD_NUMBER: _ClassVar[int]
    check_id: str
    state: AcceptanceState
    exit_code: int
    output_tail: str
    finished_at: _timestamp_pb2.Timestamp
    duration_ms: int
    commit_sha: str
    def __init__(self, check_id: _Optional[str] = ..., state: _Optional[_Union[AcceptanceState, str]] = ..., exit_code: _Optional[int] = ..., output_tail: _Optional[str] = ..., finished_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., duration_ms: _Optional[int] = ..., commit_sha: _Optional[str] = ...) -> None: ...

class Acceptance(_message.Message):
    __slots__ = ("checks", "last", "passed", "total", "updated_at")
    CHECKS_FIELD_NUMBER: _ClassVar[int]
    LAST_FIELD_NUMBER: _ClassVar[int]
    PASSED_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    checks: _containers.RepeatedCompositeFieldContainer[AcceptanceCheck]
    last: _containers.RepeatedCompositeFieldContainer[AcceptanceResult]
    passed: int
    total: int
    updated_at: _timestamp_pb2.Timestamp
    def __init__(self, checks: _Optional[_Iterable[_Union[AcceptanceCheck, _Mapping]]] = ..., last: _Optional[_Iterable[_Union[AcceptanceResult, _Mapping]]] = ..., passed: _Optional[int] = ..., total: _Optional[int] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SetAcceptanceRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "branch", "checks")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    CHECKS_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    branch: str
    checks: _containers.RepeatedCompositeFieldContainer[AcceptanceCheck]
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ..., checks: _Optional[_Iterable[_Union[AcceptanceCheck, _Mapping]]] = ...) -> None: ...

class SetAcceptanceResponse(_message.Message):
    __slots__ = ("acceptance",)
    ACCEPTANCE_FIELD_NUMBER: _ClassVar[int]
    acceptance: Acceptance
    def __init__(self, acceptance: _Optional[_Union[Acceptance, _Mapping]] = ...) -> None: ...

class GetAcceptanceRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "branch")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    branch: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ...) -> None: ...

class GetAcceptanceResponse(_message.Message):
    __slots__ = ("acceptance",)
    ACCEPTANCE_FIELD_NUMBER: _ClassVar[int]
    acceptance: Acceptance
    def __init__(self, acceptance: _Optional[_Union[Acceptance, _Mapping]] = ...) -> None: ...

class RunAcceptanceRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "branch", "commit_sha")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    COMMIT_SHA_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    branch: str
    commit_sha: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ..., commit_sha: _Optional[str] = ...) -> None: ...

class RunAcceptanceResponse(_message.Message):
    __slots__ = ("result", "acceptance")
    RESULT_FIELD_NUMBER: _ClassVar[int]
    ACCEPTANCE_FIELD_NUMBER: _ClassVar[int]
    result: AcceptanceResult
    acceptance: Acceptance
    def __init__(self, result: _Optional[_Union[AcceptanceResult, _Mapping]] = ..., acceptance: _Optional[_Union[Acceptance, _Mapping]] = ...) -> None: ...
