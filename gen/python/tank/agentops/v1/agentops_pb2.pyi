from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.agent.v1 import agent_pb2 as _agent_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Seat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SEAT_UNSPECIFIED: _ClassVar[Seat]
    SEAT_COORDINATOR: _ClassVar[Seat]
    SEAT_SPECIALIST: _ClassVar[Seat]
    SEAT_PERSON: _ClassVar[Seat]

class Cadence(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CADENCE_UNSPECIFIED: _ClassVar[Cadence]
    CADENCE_DAILY: _ClassVar[Cadence]
    CADENCE_HOURS: _ClassVar[Cadence]
    CADENCE_HALF_HOUR: _ClassVar[Cadence]

class AgentStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AGENT_STATUS_UNSPECIFIED: _ClassVar[AgentStatus]
    AGENT_STATUS_IDLE: _ClassVar[AgentStatus]
    AGENT_STATUS_ACTIVE: _ClassVar[AgentStatus]
    AGENT_STATUS_BLOCKED: _ClassVar[AgentStatus]
    AGENT_STATUS_WAITING: _ClassVar[AgentStatus]
    AGENT_STATUS_TRAINING: _ClassVar[AgentStatus]
    AGENT_STATUS_OFF: _ClassVar[AgentStatus]

class AmendmentStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AMENDMENT_STATUS_UNSPECIFIED: _ClassVar[AmendmentStatus]
    AMENDMENT_STATUS_PROPOSED: _ClassVar[AmendmentStatus]
    AMENDMENT_STATUS_ACCEPTED: _ClassVar[AmendmentStatus]
    AMENDMENT_STATUS_ROLLED_BACK: _ClassVar[AmendmentStatus]
    AMENDMENT_STATUS_DECLINED: _ClassVar[AmendmentStatus]
SEAT_UNSPECIFIED: Seat
SEAT_COORDINATOR: Seat
SEAT_SPECIALIST: Seat
SEAT_PERSON: Seat
CADENCE_UNSPECIFIED: Cadence
CADENCE_DAILY: Cadence
CADENCE_HOURS: Cadence
CADENCE_HALF_HOUR: Cadence
AGENT_STATUS_UNSPECIFIED: AgentStatus
AGENT_STATUS_IDLE: AgentStatus
AGENT_STATUS_ACTIVE: AgentStatus
AGENT_STATUS_BLOCKED: AgentStatus
AGENT_STATUS_WAITING: AgentStatus
AGENT_STATUS_TRAINING: AgentStatus
AGENT_STATUS_OFF: AgentStatus
AMENDMENT_STATUS_UNSPECIFIED: AmendmentStatus
AMENDMENT_STATUS_PROPOSED: AmendmentStatus
AMENDMENT_STATUS_ACCEPTED: AmendmentStatus
AMENDMENT_STATUS_ROLLED_BACK: AmendmentStatus
AMENDMENT_STATUS_DECLINED: AmendmentStatus

class ToolPolicy(_message.Message):
    __slots__ = ("allow", "deny")
    ALLOW_FIELD_NUMBER: _ClassVar[int]
    DENY_FIELD_NUMBER: _ClassVar[int]
    allow: _containers.RepeatedScalarFieldContainer[str]
    deny: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, allow: _Optional[_Iterable[str]] = ..., deny: _Optional[_Iterable[str]] = ...) -> None: ...

class Envelope(_message.Message):
    __slots__ = ("usd", "turns", "minutes")
    USD_FIELD_NUMBER: _ClassVar[int]
    TURNS_FIELD_NUMBER: _ClassVar[int]
    MINUTES_FIELD_NUMBER: _ClassVar[int]
    usd: float
    turns: int
    minutes: int
    def __init__(self, usd: _Optional[float] = ..., turns: _Optional[int] = ..., minutes: _Optional[int] = ...) -> None: ...

class Member(_message.Message):
    __slots__ = ("id", "agent_id", "principal_id", "seat", "title", "handle", "prompt", "models", "tools", "delegate", "delegate_to", "triggers", "envelope", "enabled", "spend_today_usd", "spend_month_usd", "runs_today", "running_now", "user_id", "record", "ops_agent_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    PRINCIPAL_ID_FIELD_NUMBER: _ClassVar[int]
    SEAT_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    MODELS_FIELD_NUMBER: _ClassVar[int]
    TOOLS_FIELD_NUMBER: _ClassVar[int]
    DELEGATE_FIELD_NUMBER: _ClassVar[int]
    DELEGATE_TO_FIELD_NUMBER: _ClassVar[int]
    TRIGGERS_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    SPEND_TODAY_USD_FIELD_NUMBER: _ClassVar[int]
    SPEND_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    RUNS_TODAY_FIELD_NUMBER: _ClassVar[int]
    RUNNING_NOW_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    RECORD_FIELD_NUMBER: _ClassVar[int]
    OPS_AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    agent_id: str
    principal_id: str
    seat: Seat
    title: str
    handle: str
    prompt: str
    models: _containers.RepeatedScalarFieldContainer[str]
    tools: ToolPolicy
    delegate: bool
    delegate_to: _containers.RepeatedScalarFieldContainer[str]
    triggers: _containers.RepeatedScalarFieldContainer[str]
    envelope: Envelope
    enabled: bool
    spend_today_usd: float
    spend_month_usd: float
    runs_today: int
    running_now: int
    user_id: str
    record: MemberRecord
    ops_agent_id: str
    def __init__(self, id: _Optional[str] = ..., agent_id: _Optional[str] = ..., principal_id: _Optional[str] = ..., seat: _Optional[_Union[Seat, str]] = ..., title: _Optional[str] = ..., handle: _Optional[str] = ..., prompt: _Optional[str] = ..., models: _Optional[_Iterable[str]] = ..., tools: _Optional[_Union[ToolPolicy, _Mapping]] = ..., delegate: bool = ..., delegate_to: _Optional[_Iterable[str]] = ..., triggers: _Optional[_Iterable[str]] = ..., envelope: _Optional[_Union[Envelope, _Mapping]] = ..., enabled: bool = ..., spend_today_usd: _Optional[float] = ..., spend_month_usd: _Optional[float] = ..., runs_today: _Optional[int] = ..., running_now: _Optional[int] = ..., user_id: _Optional[str] = ..., record: _Optional[_Union[MemberRecord, _Mapping]] = ..., ops_agent_id: _Optional[str] = ...) -> None: ...

class MemberRecord(_message.Message):
    __slots__ = ("finished", "failed", "accepted", "rejected", "avg_cost_usd", "avg_minutes", "kinds")
    FINISHED_FIELD_NUMBER: _ClassVar[int]
    FAILED_FIELD_NUMBER: _ClassVar[int]
    ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    REJECTED_FIELD_NUMBER: _ClassVar[int]
    AVG_COST_USD_FIELD_NUMBER: _ClassVar[int]
    AVG_MINUTES_FIELD_NUMBER: _ClassVar[int]
    KINDS_FIELD_NUMBER: _ClassVar[int]
    finished: int
    failed: int
    accepted: int
    rejected: int
    avg_cost_usd: float
    avg_minutes: float
    kinds: _containers.RepeatedCompositeFieldContainer[KindRecord]
    def __init__(self, finished: _Optional[int] = ..., failed: _Optional[int] = ..., accepted: _Optional[int] = ..., rejected: _Optional[int] = ..., avg_cost_usd: _Optional[float] = ..., avg_minutes: _Optional[float] = ..., kinds: _Optional[_Iterable[_Union[KindRecord, _Mapping]]] = ...) -> None: ...

class KindRecord(_message.Message):
    __slots__ = ("kind", "finished", "failed", "accepted", "rejected")
    KIND_FIELD_NUMBER: _ClassVar[int]
    FINISHED_FIELD_NUMBER: _ClassVar[int]
    FAILED_FIELD_NUMBER: _ClassVar[int]
    ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    REJECTED_FIELD_NUMBER: _ClassVar[int]
    kind: str
    finished: int
    failed: int
    accepted: int
    rejected: int
    def __init__(self, kind: _Optional[str] = ..., finished: _Optional[int] = ..., failed: _Optional[int] = ..., accepted: _Optional[int] = ..., rejected: _Optional[int] = ...) -> None: ...

class Team(_message.Message):
    __slots__ = ("id", "workspace_id", "name", "handle", "purpose", "members", "channel_ids", "daily_cap_usd", "concurrent_cap", "envelope", "spend_today_usd", "spend_month_usd", "runs_today", "running_now", "created_at", "updated_at", "created_by", "board_id", "paused", "claims", "slo", "shift", "memory", "goal", "starts_at", "ends_at", "pace", "model_policy", "private", "agent_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_IDS_FIELD_NUMBER: _ClassVar[int]
    DAILY_CAP_USD_FIELD_NUMBER: _ClassVar[int]
    CONCURRENT_CAP_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    SPEND_TODAY_USD_FIELD_NUMBER: _ClassVar[int]
    SPEND_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    RUNS_TODAY_FIELD_NUMBER: _ClassVar[int]
    RUNNING_NOW_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    PAUSED_FIELD_NUMBER: _ClassVar[int]
    CLAIMS_FIELD_NUMBER: _ClassVar[int]
    SLO_FIELD_NUMBER: _ClassVar[int]
    SHIFT_FIELD_NUMBER: _ClassVar[int]
    MEMORY_FIELD_NUMBER: _ClassVar[int]
    GOAL_FIELD_NUMBER: _ClassVar[int]
    STARTS_AT_FIELD_NUMBER: _ClassVar[int]
    ENDS_AT_FIELD_NUMBER: _ClassVar[int]
    PACE_FIELD_NUMBER: _ClassVar[int]
    MODEL_POLICY_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_FIELD_NUMBER: _ClassVar[int]
    AGENT_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    name: str
    handle: str
    purpose: str
    members: _containers.RepeatedCompositeFieldContainer[Member]
    channel_ids: _containers.RepeatedScalarFieldContainer[str]
    daily_cap_usd: float
    concurrent_cap: int
    envelope: Envelope
    spend_today_usd: float
    spend_month_usd: float
    runs_today: int
    running_now: int
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    created_by: str
    board_id: str
    paused: bool
    claims: _containers.RepeatedCompositeFieldContainer[Claim]
    slo: TeamSlo
    shift: Shift
    memory: _containers.RepeatedScalarFieldContainer[str]
    goal: str
    starts_at: _timestamp_pb2.Timestamp
    ends_at: _timestamp_pb2.Timestamp
    pace: Participation
    model_policy: ModelPolicy
    private: bool
    agent_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., handle: _Optional[str] = ..., purpose: _Optional[str] = ..., members: _Optional[_Iterable[_Union[Member, _Mapping]]] = ..., channel_ids: _Optional[_Iterable[str]] = ..., daily_cap_usd: _Optional[float] = ..., concurrent_cap: _Optional[int] = ..., envelope: _Optional[_Union[Envelope, _Mapping]] = ..., spend_today_usd: _Optional[float] = ..., spend_month_usd: _Optional[float] = ..., runs_today: _Optional[int] = ..., running_now: _Optional[int] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., created_by: _Optional[str] = ..., board_id: _Optional[str] = ..., paused: bool = ..., claims: _Optional[_Iterable[_Union[Claim, _Mapping]]] = ..., slo: _Optional[_Union[TeamSlo, _Mapping]] = ..., shift: _Optional[_Union[Shift, _Mapping]] = ..., memory: _Optional[_Iterable[str]] = ..., goal: _Optional[str] = ..., starts_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ends_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., pace: _Optional[_Union[Participation, _Mapping]] = ..., model_policy: _Optional[_Union[ModelPolicy, _Mapping]] = ..., private: bool = ..., agent_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class Shift(_message.Message):
    __slots__ = ("enabled", "start_hour_utc", "hours", "usd", "ask", "channel_id", "last_started_at", "last_brief_at")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    START_HOUR_UTC_FIELD_NUMBER: _ClassVar[int]
    HOURS_FIELD_NUMBER: _ClassVar[int]
    USD_FIELD_NUMBER: _ClassVar[int]
    ASK_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    LAST_STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_BRIEF_AT_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    start_hour_utc: int
    hours: int
    usd: float
    ask: str
    channel_id: str
    last_started_at: _timestamp_pb2.Timestamp
    last_brief_at: _timestamp_pb2.Timestamp
    def __init__(self, enabled: bool = ..., start_hour_utc: _Optional[int] = ..., hours: _Optional[int] = ..., usd: _Optional[float] = ..., ask: _Optional[str] = ..., channel_id: _Optional[str] = ..., last_started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_brief_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SetTeamShiftRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id", "shift")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    SHIFT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    shift: Shift
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ..., shift: _Optional[_Union[Shift, _Mapping]] = ...) -> None: ...

class SetTeamShiftResponse(_message.Message):
    __slots__ = ("team",)
    TEAM_FIELD_NUMBER: _ClassVar[int]
    team: Team
    def __init__(self, team: _Optional[_Union[Team, _Mapping]] = ...) -> None: ...

class ReplayRun(_message.Message):
    __slots__ = ("run_id", "parent_run_id", "member_id", "title", "handle", "ask", "state", "started_at", "ended_at", "cost_usd", "tree_cost_usd", "verdict", "channel_id", "thread_root_id", "pr_url", "depth", "person", "requested_by")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    PARENT_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    ASK_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    ENDED_AT_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    TREE_COST_USD_FIELD_NUMBER: _ClassVar[int]
    VERDICT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    PR_URL_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    PERSON_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    parent_run_id: str
    member_id: str
    title: str
    handle: str
    ask: str
    state: str
    started_at: _timestamp_pb2.Timestamp
    ended_at: _timestamp_pb2.Timestamp
    cost_usd: float
    tree_cost_usd: float
    verdict: str
    channel_id: str
    thread_root_id: str
    pr_url: str
    depth: int
    person: bool
    requested_by: str
    def __init__(self, run_id: _Optional[str] = ..., parent_run_id: _Optional[str] = ..., member_id: _Optional[str] = ..., title: _Optional[str] = ..., handle: _Optional[str] = ..., ask: _Optional[str] = ..., state: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ended_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., cost_usd: _Optional[float] = ..., tree_cost_usd: _Optional[float] = ..., verdict: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., pr_url: _Optional[str] = ..., depth: _Optional[int] = ..., person: bool = ..., requested_by: _Optional[str] = ...) -> None: ...

class GetTeamReplayRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id", "since", "until")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    SINCE_FIELD_NUMBER: _ClassVar[int]
    UNTIL_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    since: _timestamp_pb2.Timestamp
    until: _timestamp_pb2.Timestamp
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ..., since: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., until: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetTeamReplayResponse(_message.Message):
    __slots__ = ("runs", "total_usd")
    RUNS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_USD_FIELD_NUMBER: _ClassVar[int]
    runs: _containers.RepeatedCompositeFieldContainer[ReplayRun]
    total_usd: float
    def __init__(self, runs: _Optional[_Iterable[_Union[ReplayRun, _Mapping]]] = ..., total_usd: _Optional[float] = ...) -> None: ...

class PublishTemplateRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id", "name", "summary", "everyone")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    EVERYONE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    name: str
    summary: str
    everyone: bool
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ..., name: _Optional[str] = ..., summary: _Optional[str] = ..., everyone: bool = ...) -> None: ...

class PublishTemplateResponse(_message.Message):
    __slots__ = ("template",)
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    template: Template
    def __init__(self, template: _Optional[_Union[Template, _Mapping]] = ...) -> None: ...

class Claim(_message.Message):
    __slots__ = ("kind", "key", "run_id", "title", "ask", "since")
    KIND_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ASK_FIELD_NUMBER: _ClassVar[int]
    SINCE_FIELD_NUMBER: _ClassVar[int]
    kind: str
    key: str
    run_id: str
    title: str
    ask: str
    since: _timestamp_pb2.Timestamp
    def __init__(self, kind: _Optional[str] = ..., key: _Optional[str] = ..., run_id: _Optional[str] = ..., title: _Optional[str] = ..., ask: _Optional[str] = ..., since: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class TeamSlo(_message.Message):
    __slots__ = ("first_result_minutes_p50", "run_minutes_p95", "finished_30d", "failed_30d", "stalled_now", "accepted_rate_30d", "near_cap")
    FIRST_RESULT_MINUTES_P50_FIELD_NUMBER: _ClassVar[int]
    RUN_MINUTES_P95_FIELD_NUMBER: _ClassVar[int]
    FINISHED_30D_FIELD_NUMBER: _ClassVar[int]
    FAILED_30D_FIELD_NUMBER: _ClassVar[int]
    STALLED_NOW_FIELD_NUMBER: _ClassVar[int]
    ACCEPTED_RATE_30D_FIELD_NUMBER: _ClassVar[int]
    NEAR_CAP_FIELD_NUMBER: _ClassVar[int]
    first_result_minutes_p50: float
    run_minutes_p95: float
    finished_30d: int
    failed_30d: int
    stalled_now: int
    accepted_rate_30d: float
    near_cap: bool
    def __init__(self, first_result_minutes_p50: _Optional[float] = ..., run_minutes_p95: _Optional[float] = ..., finished_30d: _Optional[int] = ..., failed_30d: _Optional[int] = ..., stalled_now: _Optional[int] = ..., accepted_rate_30d: _Optional[float] = ..., near_cap: bool = ...) -> None: ...

class SetTeamPauseRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id", "paused")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    PAUSED_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    paused: bool
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ..., paused: bool = ...) -> None: ...

class SetTeamPauseResponse(_message.Message):
    __slots__ = ("team",)
    TEAM_FIELD_NUMBER: _ClassVar[int]
    team: Team
    def __init__(self, team: _Optional[_Union[Team, _Mapping]] = ...) -> None: ...

class StopTeamRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id", "reason")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    reason: str
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class StopTeamResponse(_message.Message):
    __slots__ = ("team", "stopped")
    TEAM_FIELD_NUMBER: _ClassVar[int]
    STOPPED_FIELD_NUMBER: _ClassVar[int]
    team: Team
    stopped: int
    def __init__(self, team: _Optional[_Union[Team, _Mapping]] = ..., stopped: _Optional[int] = ...) -> None: ...

class Template(_message.Message):
    __slots__ = ("key", "name", "summary", "team", "shared_by", "mine")
    KEY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    TEAM_FIELD_NUMBER: _ClassVar[int]
    SHARED_BY_FIELD_NUMBER: _ClassVar[int]
    MINE_FIELD_NUMBER: _ClassVar[int]
    key: str
    name: str
    summary: str
    team: Team
    shared_by: str
    mine: bool
    def __init__(self, key: _Optional[str] = ..., name: _Optional[str] = ..., summary: _Optional[str] = ..., team: _Optional[_Union[Team, _Mapping]] = ..., shared_by: _Optional[str] = ..., mine: bool = ...) -> None: ...

class ListTeamsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class ListTeamsResponse(_message.Message):
    __slots__ = ("teams", "templates", "can_manage")
    TEAMS_FIELD_NUMBER: _ClassVar[int]
    TEMPLATES_FIELD_NUMBER: _ClassVar[int]
    CAN_MANAGE_FIELD_NUMBER: _ClassVar[int]
    teams: _containers.RepeatedCompositeFieldContainer[Team]
    templates: _containers.RepeatedCompositeFieldContainer[Template]
    can_manage: bool
    def __init__(self, teams: _Optional[_Iterable[_Union[Team, _Mapping]]] = ..., templates: _Optional[_Iterable[_Union[Template, _Mapping]]] = ..., can_manage: bool = ...) -> None: ...

class GetTeamRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ...) -> None: ...

class GetTeamResponse(_message.Message):
    __slots__ = ("team",)
    TEAM_FIELD_NUMBER: _ClassVar[int]
    team: Team
    def __init__(self, team: _Optional[_Union[Team, _Mapping]] = ...) -> None: ...

class CreateTeamRequest(_message.Message):
    __slots__ = ("workspace_id", "name", "handle", "purpose", "template_key", "members", "channel_id", "goal", "starts_at", "ends_at", "pace", "model_policy", "private")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_KEY_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    GOAL_FIELD_NUMBER: _ClassVar[int]
    STARTS_AT_FIELD_NUMBER: _ClassVar[int]
    ENDS_AT_FIELD_NUMBER: _ClassVar[int]
    PACE_FIELD_NUMBER: _ClassVar[int]
    MODEL_POLICY_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    name: str
    handle: str
    purpose: str
    template_key: str
    members: _containers.RepeatedCompositeFieldContainer[Member]
    channel_id: str
    goal: str
    starts_at: _timestamp_pb2.Timestamp
    ends_at: _timestamp_pb2.Timestamp
    pace: Participation
    model_policy: ModelPolicy
    private: bool
    def __init__(self, workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., handle: _Optional[str] = ..., purpose: _Optional[str] = ..., template_key: _Optional[str] = ..., members: _Optional[_Iterable[_Union[Member, _Mapping]]] = ..., channel_id: _Optional[str] = ..., goal: _Optional[str] = ..., starts_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ends_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., pace: _Optional[_Union[Participation, _Mapping]] = ..., model_policy: _Optional[_Union[ModelPolicy, _Mapping]] = ..., private: bool = ...) -> None: ...

class CreateTeamResponse(_message.Message):
    __slots__ = ("team",)
    TEAM_FIELD_NUMBER: _ClassVar[int]
    team: Team
    def __init__(self, team: _Optional[_Union[Team, _Mapping]] = ...) -> None: ...

class UpdateTeamRequest(_message.Message):
    __slots__ = ("workspace_id", "team")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team: Team
    def __init__(self, workspace_id: _Optional[str] = ..., team: _Optional[_Union[Team, _Mapping]] = ...) -> None: ...

class UpdateTeamResponse(_message.Message):
    __slots__ = ("team",)
    TEAM_FIELD_NUMBER: _ClassVar[int]
    team: Team
    def __init__(self, team: _Optional[_Union[Team, _Mapping]] = ...) -> None: ...

class DeleteTeamRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ...) -> None: ...

class DeleteTeamResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AttachTeamRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class AttachTeamResponse(_message.Message):
    __slots__ = ("team",)
    TEAM_FIELD_NUMBER: _ClassVar[int]
    team: Team
    def __init__(self, team: _Optional[_Union[Team, _Mapping]] = ...) -> None: ...

class DetachTeamRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class DetachTeamResponse(_message.Message):
    __slots__ = ("team",)
    TEAM_FIELD_NUMBER: _ClassVar[int]
    team: Team
    def __init__(self, team: _Optional[_Union[Team, _Mapping]] = ...) -> None: ...

class ExportTeamRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ...) -> None: ...

class ExportTeamResponse(_message.Message):
    __slots__ = ("yaml",)
    YAML_FIELD_NUMBER: _ClassVar[int]
    yaml: str
    def __init__(self, yaml: _Optional[str] = ...) -> None: ...

class ImportTeamRequest(_message.Message):
    __slots__ = ("workspace_id", "yaml", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    YAML_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    yaml: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., yaml: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class ImportTeamResponse(_message.Message):
    __slots__ = ("team",)
    TEAM_FIELD_NUMBER: _ClassVar[int]
    team: Team
    def __init__(self, team: _Optional[_Union[Team, _Mapping]] = ...) -> None: ...

class Participation(_message.Message):
    __slots__ = ("mode", "cadence", "start_hour_utc", "hours", "weekdays", "adaptive")
    class Mode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        MODE_UNSPECIFIED: _ClassVar[Participation.Mode]
        MODE_MENTIONED: _ClassVar[Participation.Mode]
        MODE_SCHEDULED: _ClassVar[Participation.Mode]
        MODE_ALWAYS: _ClassVar[Participation.Mode]
    MODE_UNSPECIFIED: Participation.Mode
    MODE_MENTIONED: Participation.Mode
    MODE_SCHEDULED: Participation.Mode
    MODE_ALWAYS: Participation.Mode
    MODE_FIELD_NUMBER: _ClassVar[int]
    CADENCE_FIELD_NUMBER: _ClassVar[int]
    START_HOUR_UTC_FIELD_NUMBER: _ClassVar[int]
    HOURS_FIELD_NUMBER: _ClassVar[int]
    WEEKDAYS_FIELD_NUMBER: _ClassVar[int]
    ADAPTIVE_FIELD_NUMBER: _ClassVar[int]
    mode: Participation.Mode
    cadence: Cadence
    start_hour_utc: int
    hours: int
    weekdays: _containers.RepeatedScalarFieldContainer[int]
    adaptive: bool
    def __init__(self, mode: _Optional[_Union[Participation.Mode, str]] = ..., cadence: _Optional[_Union[Cadence, str]] = ..., start_hour_utc: _Optional[int] = ..., hours: _Optional[int] = ..., weekdays: _Optional[_Iterable[int]] = ..., adaptive: bool = ...) -> None: ...

class ModelPolicy(_message.Message):
    __slots__ = ("kind", "models", "routes")
    class Kind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
        __slots__ = ()
        KIND_UNSPECIFIED: _ClassVar[ModelPolicy.Kind]
        KIND_NEURAL_ONLY: _ClassVar[ModelPolicy.Kind]
        KIND_ALLOWED: _ClassVar[ModelPolicy.Kind]
        KIND_ROUTED: _ClassVar[ModelPolicy.Kind]
    KIND_UNSPECIFIED: ModelPolicy.Kind
    KIND_NEURAL_ONLY: ModelPolicy.Kind
    KIND_ALLOWED: ModelPolicy.Kind
    KIND_ROUTED: ModelPolicy.Kind
    KIND_FIELD_NUMBER: _ClassVar[int]
    MODELS_FIELD_NUMBER: _ClassVar[int]
    ROUTES_FIELD_NUMBER: _ClassVar[int]
    kind: ModelPolicy.Kind
    models: _containers.RepeatedScalarFieldContainer[str]
    routes: _containers.RepeatedCompositeFieldContainer[ModelRoute]
    def __init__(self, kind: _Optional[_Union[ModelPolicy.Kind, str]] = ..., models: _Optional[_Iterable[str]] = ..., routes: _Optional[_Iterable[_Union[ModelRoute, _Mapping]]] = ...) -> None: ...

class ModelRoute(_message.Message):
    __slots__ = ("when", "model")
    WHEN_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    when: str
    model: str
    def __init__(self, when: _Optional[str] = ..., model: _Optional[str] = ...) -> None: ...

class TrainingBudget(_message.Message):
    __slots__ = ("minutes_per_week", "usd_per_week", "modes")
    MINUTES_PER_WEEK_FIELD_NUMBER: _ClassVar[int]
    USD_PER_WEEK_FIELD_NUMBER: _ClassVar[int]
    MODES_FIELD_NUMBER: _ClassVar[int]
    minutes_per_week: int
    usd_per_week: float
    modes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, minutes_per_week: _Optional[int] = ..., usd_per_week: _Optional[float] = ..., modes: _Optional[_Iterable[str]] = ...) -> None: ...

class Agent(_message.Message):
    __slots__ = ("id", "agent_id", "principal_id", "name", "handle", "persona", "enabled", "participation", "channel_ids", "all_channels", "team_ids", "model_policy", "private", "training", "daily_cap_usd", "concurrent_cap", "template", "spend_today_usd", "spend_month_usd", "runs_today", "running_now", "record", "status", "status_note", "created_at", "updated_at", "router")
    ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    PRINCIPAL_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    PERSONA_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    PARTICIPATION_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_IDS_FIELD_NUMBER: _ClassVar[int]
    ALL_CHANNELS_FIELD_NUMBER: _ClassVar[int]
    TEAM_IDS_FIELD_NUMBER: _ClassVar[int]
    MODEL_POLICY_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_FIELD_NUMBER: _ClassVar[int]
    TRAINING_FIELD_NUMBER: _ClassVar[int]
    DAILY_CAP_USD_FIELD_NUMBER: _ClassVar[int]
    CONCURRENT_CAP_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    SPEND_TODAY_USD_FIELD_NUMBER: _ClassVar[int]
    SPEND_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    RUNS_TODAY_FIELD_NUMBER: _ClassVar[int]
    RUNNING_NOW_FIELD_NUMBER: _ClassVar[int]
    RECORD_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    STATUS_NOTE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    ROUTER_FIELD_NUMBER: _ClassVar[int]
    id: str
    agent_id: str
    principal_id: str
    name: str
    handle: str
    persona: str
    enabled: bool
    participation: Participation
    channel_ids: _containers.RepeatedScalarFieldContainer[str]
    all_channels: bool
    team_ids: _containers.RepeatedScalarFieldContainer[str]
    model_policy: ModelPolicy
    private: bool
    training: TrainingBudget
    daily_cap_usd: float
    concurrent_cap: int
    template: str
    spend_today_usd: float
    spend_month_usd: float
    runs_today: int
    running_now: int
    record: MemberRecord
    status: AgentStatus
    status_note: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    router: _agent_pb2.RouterConfig
    def __init__(self, id: _Optional[str] = ..., agent_id: _Optional[str] = ..., principal_id: _Optional[str] = ..., name: _Optional[str] = ..., handle: _Optional[str] = ..., persona: _Optional[str] = ..., enabled: bool = ..., participation: _Optional[_Union[Participation, _Mapping]] = ..., channel_ids: _Optional[_Iterable[str]] = ..., all_channels: bool = ..., team_ids: _Optional[_Iterable[str]] = ..., model_policy: _Optional[_Union[ModelPolicy, _Mapping]] = ..., private: bool = ..., training: _Optional[_Union[TrainingBudget, _Mapping]] = ..., daily_cap_usd: _Optional[float] = ..., concurrent_cap: _Optional[int] = ..., template: _Optional[str] = ..., spend_today_usd: _Optional[float] = ..., spend_month_usd: _Optional[float] = ..., runs_today: _Optional[int] = ..., running_now: _Optional[int] = ..., record: _Optional[_Union[MemberRecord, _Mapping]] = ..., status: _Optional[_Union[AgentStatus, str]] = ..., status_note: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., router: _Optional[_Union[_agent_pb2.RouterConfig, _Mapping]] = ...) -> None: ...

class AgentTemplate(_message.Message):
    __slots__ = ("key", "name", "handle", "persona", "summary")
    KEY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    PERSONA_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    key: str
    name: str
    handle: str
    persona: str
    summary: str
    def __init__(self, key: _Optional[str] = ..., name: _Optional[str] = ..., handle: _Optional[str] = ..., persona: _Optional[str] = ..., summary: _Optional[str] = ...) -> None: ...

class ListAgentsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListAgentsResponse(_message.Message):
    __slots__ = ("agents", "templates", "can_manage")
    AGENTS_FIELD_NUMBER: _ClassVar[int]
    TEMPLATES_FIELD_NUMBER: _ClassVar[int]
    CAN_MANAGE_FIELD_NUMBER: _ClassVar[int]
    agents: _containers.RepeatedCompositeFieldContainer[Agent]
    templates: _containers.RepeatedCompositeFieldContainer[AgentTemplate]
    can_manage: bool
    def __init__(self, agents: _Optional[_Iterable[_Union[Agent, _Mapping]]] = ..., templates: _Optional[_Iterable[_Union[AgentTemplate, _Mapping]]] = ..., can_manage: bool = ...) -> None: ...

class CreateAgentRequest(_message.Message):
    __slots__ = ("workspace_id", "agent", "template_key", "team_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_KEY_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    agent: Agent
    template_key: str
    team_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., agent: _Optional[_Union[Agent, _Mapping]] = ..., template_key: _Optional[str] = ..., team_id: _Optional[str] = ...) -> None: ...

class CreateAgentResponse(_message.Message):
    __slots__ = ("agent",)
    AGENT_FIELD_NUMBER: _ClassVar[int]
    agent: Agent
    def __init__(self, agent: _Optional[_Union[Agent, _Mapping]] = ...) -> None: ...

class UpdateAgentRequest(_message.Message):
    __slots__ = ("workspace_id", "agent")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    agent: Agent
    def __init__(self, workspace_id: _Optional[str] = ..., agent: _Optional[_Union[Agent, _Mapping]] = ...) -> None: ...

class UpdateAgentResponse(_message.Message):
    __slots__ = ("agent",)
    AGENT_FIELD_NUMBER: _ClassVar[int]
    agent: Agent
    def __init__(self, agent: _Optional[_Union[Agent, _Mapping]] = ...) -> None: ...

class DeleteAgentRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class DeleteAgentResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AssignAgentRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id", "id", "seat")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    SEAT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    id: str
    seat: Seat
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ..., id: _Optional[str] = ..., seat: _Optional[_Union[Seat, str]] = ...) -> None: ...

class AssignAgentResponse(_message.Message):
    __slots__ = ("team",)
    TEAM_FIELD_NUMBER: _ClassVar[int]
    team: Team
    def __init__(self, team: _Optional[_Union[Team, _Mapping]] = ...) -> None: ...

class UnassignAgentRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class UnassignAgentResponse(_message.Message):
    __slots__ = ("team",)
    TEAM_FIELD_NUMBER: _ClassVar[int]
    team: Team
    def __init__(self, team: _Optional[_Union[Team, _Mapping]] = ...) -> None: ...

class Amendment(_message.Message):
    __slots__ = ("id", "agent_id", "source", "summary", "before", "after", "evidence", "status", "decided_by", "created_at", "decided_at", "target")
    ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    BEFORE_FIELD_NUMBER: _ClassVar[int]
    AFTER_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DECIDED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    DECIDED_AT_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    id: str
    agent_id: str
    source: str
    summary: str
    before: str
    after: str
    evidence: _containers.RepeatedScalarFieldContainer[str]
    status: AmendmentStatus
    decided_by: str
    created_at: _timestamp_pb2.Timestamp
    decided_at: _timestamp_pb2.Timestamp
    target: str
    def __init__(self, id: _Optional[str] = ..., agent_id: _Optional[str] = ..., source: _Optional[str] = ..., summary: _Optional[str] = ..., before: _Optional[str] = ..., after: _Optional[str] = ..., evidence: _Optional[_Iterable[str]] = ..., status: _Optional[_Union[AmendmentStatus, str]] = ..., decided_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., decided_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., target: _Optional[str] = ...) -> None: ...

class ListAmendmentsRequest(_message.Message):
    __slots__ = ("workspace_id", "agent_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    agent_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., agent_id: _Optional[str] = ...) -> None: ...

class ListAmendmentsResponse(_message.Message):
    __slots__ = ("amendments",)
    AMENDMENTS_FIELD_NUMBER: _ClassVar[int]
    amendments: _containers.RepeatedCompositeFieldContainer[Amendment]
    def __init__(self, amendments: _Optional[_Iterable[_Union[Amendment, _Mapping]]] = ...) -> None: ...

class DecideAmendmentRequest(_message.Message):
    __slots__ = ("workspace_id", "id", "status")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    status: AmendmentStatus
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ..., status: _Optional[_Union[AmendmentStatus, str]] = ...) -> None: ...

class DecideAmendmentResponse(_message.Message):
    __slots__ = ("amendment", "agent")
    AMENDMENT_FIELD_NUMBER: _ClassVar[int]
    AGENT_FIELD_NUMBER: _ClassVar[int]
    amendment: Amendment
    agent: Agent
    def __init__(self, amendment: _Optional[_Union[Amendment, _Mapping]] = ..., agent: _Optional[_Union[Agent, _Mapping]] = ...) -> None: ...

class TrainingSession(_message.Message):
    __slots__ = ("id", "agent_id", "mode", "focus", "started_at", "ended_at", "minutes", "cost_usd", "summary", "sources", "amendment_id", "score_before", "score_after", "benchmark_id", "run_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    FOCUS_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    ENDED_AT_FIELD_NUMBER: _ClassVar[int]
    MINUTES_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    AMENDMENT_ID_FIELD_NUMBER: _ClassVar[int]
    SCORE_BEFORE_FIELD_NUMBER: _ClassVar[int]
    SCORE_AFTER_FIELD_NUMBER: _ClassVar[int]
    BENCHMARK_ID_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    agent_id: str
    mode: str
    focus: str
    started_at: _timestamp_pb2.Timestamp
    ended_at: _timestamp_pb2.Timestamp
    minutes: int
    cost_usd: float
    summary: str
    sources: _containers.RepeatedScalarFieldContainer[str]
    amendment_id: str
    score_before: float
    score_after: float
    benchmark_id: str
    run_id: str
    def __init__(self, id: _Optional[str] = ..., agent_id: _Optional[str] = ..., mode: _Optional[str] = ..., focus: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ended_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., minutes: _Optional[int] = ..., cost_usd: _Optional[float] = ..., summary: _Optional[str] = ..., sources: _Optional[_Iterable[str]] = ..., amendment_id: _Optional[str] = ..., score_before: _Optional[float] = ..., score_after: _Optional[float] = ..., benchmark_id: _Optional[str] = ..., run_id: _Optional[str] = ...) -> None: ...

class ListTrainingSessionsRequest(_message.Message):
    __slots__ = ("workspace_id", "agent_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    agent_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., agent_id: _Optional[str] = ...) -> None: ...

class ListTrainingSessionsResponse(_message.Message):
    __slots__ = ("sessions",)
    SESSIONS_FIELD_NUMBER: _ClassVar[int]
    sessions: _containers.RepeatedCompositeFieldContainer[TrainingSession]
    def __init__(self, sessions: _Optional[_Iterable[_Union[TrainingSession, _Mapping]]] = ...) -> None: ...

class BenchmarkCase(_message.Message):
    __slots__ = ("id", "situation", "expected", "source_run_id", "source_agent_id", "passed_before", "passed_after")
    ID_FIELD_NUMBER: _ClassVar[int]
    SITUATION_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_FIELD_NUMBER: _ClassVar[int]
    SOURCE_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    PASSED_BEFORE_FIELD_NUMBER: _ClassVar[int]
    PASSED_AFTER_FIELD_NUMBER: _ClassVar[int]
    id: str
    situation: str
    expected: str
    source_run_id: str
    source_agent_id: str
    passed_before: bool
    passed_after: bool
    def __init__(self, id: _Optional[str] = ..., situation: _Optional[str] = ..., expected: _Optional[str] = ..., source_run_id: _Optional[str] = ..., source_agent_id: _Optional[str] = ..., passed_before: bool = ..., passed_after: bool = ...) -> None: ...

class Benchmark(_message.Message):
    __slots__ = ("id", "agent_id", "craft", "cases", "score_before", "score_after", "created_at", "scored_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    CRAFT_FIELD_NUMBER: _ClassVar[int]
    CASES_FIELD_NUMBER: _ClassVar[int]
    SCORE_BEFORE_FIELD_NUMBER: _ClassVar[int]
    SCORE_AFTER_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    SCORED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    agent_id: str
    craft: str
    cases: _containers.RepeatedCompositeFieldContainer[BenchmarkCase]
    score_before: float
    score_after: float
    created_at: _timestamp_pb2.Timestamp
    scored_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., agent_id: _Optional[str] = ..., craft: _Optional[str] = ..., cases: _Optional[_Iterable[_Union[BenchmarkCase, _Mapping]]] = ..., score_before: _Optional[float] = ..., score_after: _Optional[float] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., scored_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListBenchmarksRequest(_message.Message):
    __slots__ = ("workspace_id", "agent_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    agent_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., agent_id: _Optional[str] = ...) -> None: ...

class ListBenchmarksResponse(_message.Message):
    __slots__ = ("benchmarks",)
    BENCHMARKS_FIELD_NUMBER: _ClassVar[int]
    benchmarks: _containers.RepeatedCompositeFieldContainer[Benchmark]
    def __init__(self, benchmarks: _Optional[_Iterable[_Union[Benchmark, _Mapping]]] = ...) -> None: ...

class ScorePoint(_message.Message):
    __slots__ = ("at", "accuracy", "cost_usd", "minutes", "override_rate", "handoff_quality", "samples")
    AT_FIELD_NUMBER: _ClassVar[int]
    ACCURACY_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    MINUTES_FIELD_NUMBER: _ClassVar[int]
    OVERRIDE_RATE_FIELD_NUMBER: _ClassVar[int]
    HANDOFF_QUALITY_FIELD_NUMBER: _ClassVar[int]
    SAMPLES_FIELD_NUMBER: _ClassVar[int]
    at: _timestamp_pb2.Timestamp
    accuracy: float
    cost_usd: float
    minutes: float
    override_rate: float
    handoff_quality: float
    samples: int
    def __init__(self, at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., accuracy: _Optional[float] = ..., cost_usd: _Optional[float] = ..., minutes: _Optional[float] = ..., override_rate: _Optional[float] = ..., handoff_quality: _Optional[float] = ..., samples: _Optional[int] = ...) -> None: ...

class Scoreboard(_message.Message):
    __slots__ = ("subject", "subject_id", "now", "history", "vs_solo", "notes")
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    NOW_FIELD_NUMBER: _ClassVar[int]
    HISTORY_FIELD_NUMBER: _ClassVar[int]
    VS_SOLO_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    subject: str
    subject_id: str
    now: ScorePoint
    history: _containers.RepeatedCompositeFieldContainer[ScorePoint]
    vs_solo: float
    notes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, subject: _Optional[str] = ..., subject_id: _Optional[str] = ..., now: _Optional[_Union[ScorePoint, _Mapping]] = ..., history: _Optional[_Iterable[_Union[ScorePoint, _Mapping]]] = ..., vs_solo: _Optional[float] = ..., notes: _Optional[_Iterable[str]] = ...) -> None: ...

class GetScoreboardRequest(_message.Message):
    __slots__ = ("workspace_id", "agent_id", "team_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    agent_id: str
    team_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., team_id: _Optional[str] = ...) -> None: ...

class GetScoreboardResponse(_message.Message):
    __slots__ = ("scoreboard",)
    SCOREBOARD_FIELD_NUMBER: _ClassVar[int]
    scoreboard: Scoreboard
    def __init__(self, scoreboard: _Optional[_Union[Scoreboard, _Mapping]] = ...) -> None: ...

class GetRouterSavingsRequest(_message.Message):
    __slots__ = ("workspace_id", "agent_id", "days")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    agent_id: str
    days: int
    def __init__(self, workspace_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., days: _Optional[int] = ...) -> None: ...

class RouterTierUse(_message.Message):
    __slots__ = ("tier", "asks", "input_tokens", "output_tokens", "accepted", "corrected")
    TIER_FIELD_NUMBER: _ClassVar[int]
    ASKS_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    CORRECTED_FIELD_NUMBER: _ClassVar[int]
    tier: str
    asks: int
    input_tokens: int
    output_tokens: int
    accepted: int
    corrected: int
    def __init__(self, tier: _Optional[str] = ..., asks: _Optional[int] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., accepted: _Optional[int] = ..., corrected: _Optional[int] = ...) -> None: ...

class RouterSavings(_message.Message):
    __slots__ = ("agent_id", "days", "asks", "tiers", "frontier_tokens_per_ask", "baseline_tokens_per_ask", "baseline_runs", "saved_share", "cache_hit_rate", "shadow_agreement", "shadow_scored")
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    ASKS_FIELD_NUMBER: _ClassVar[int]
    TIERS_FIELD_NUMBER: _ClassVar[int]
    FRONTIER_TOKENS_PER_ASK_FIELD_NUMBER: _ClassVar[int]
    BASELINE_TOKENS_PER_ASK_FIELD_NUMBER: _ClassVar[int]
    BASELINE_RUNS_FIELD_NUMBER: _ClassVar[int]
    SAVED_SHARE_FIELD_NUMBER: _ClassVar[int]
    CACHE_HIT_RATE_FIELD_NUMBER: _ClassVar[int]
    SHADOW_AGREEMENT_FIELD_NUMBER: _ClassVar[int]
    SHADOW_SCORED_FIELD_NUMBER: _ClassVar[int]
    agent_id: str
    days: int
    asks: int
    tiers: _containers.RepeatedCompositeFieldContainer[RouterTierUse]
    frontier_tokens_per_ask: float
    baseline_tokens_per_ask: float
    baseline_runs: int
    saved_share: float
    cache_hit_rate: float
    shadow_agreement: float
    shadow_scored: int
    def __init__(self, agent_id: _Optional[str] = ..., days: _Optional[int] = ..., asks: _Optional[int] = ..., tiers: _Optional[_Iterable[_Union[RouterTierUse, _Mapping]]] = ..., frontier_tokens_per_ask: _Optional[float] = ..., baseline_tokens_per_ask: _Optional[float] = ..., baseline_runs: _Optional[int] = ..., saved_share: _Optional[float] = ..., cache_hit_rate: _Optional[float] = ..., shadow_agreement: _Optional[float] = ..., shadow_scored: _Optional[int] = ...) -> None: ...

class GetRouterSavingsResponse(_message.Message):
    __slots__ = ("savings",)
    SAVINGS_FIELD_NUMBER: _ClassVar[int]
    savings: RouterSavings
    def __init__(self, savings: _Optional[_Union[RouterSavings, _Mapping]] = ...) -> None: ...

class Bid(_message.Message):
    __slots__ = ("agent_id", "fit", "load", "score", "reason")
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    FIT_FIELD_NUMBER: _ClassVar[int]
    LOAD_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    agent_id: str
    fit: float
    load: float
    score: float
    reason: str
    def __init__(self, agent_id: _Optional[str] = ..., fit: _Optional[float] = ..., load: _Optional[float] = ..., score: _Optional[float] = ..., reason: _Optional[str] = ...) -> None: ...

class Negotiation(_message.Message):
    __slots__ = ("id", "team_id", "ask", "kind", "bids", "winner_agent_id", "reason", "run_id", "channel_id", "at", "handoff", "from_agent_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    ASK_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    BIDS_FIELD_NUMBER: _ClassVar[int]
    WINNER_AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    HANDOFF_FIELD_NUMBER: _ClassVar[int]
    FROM_AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    team_id: str
    ask: str
    kind: str
    bids: _containers.RepeatedCompositeFieldContainer[Bid]
    winner_agent_id: str
    reason: str
    run_id: str
    channel_id: str
    at: _timestamp_pb2.Timestamp
    handoff: bool
    from_agent_id: str
    def __init__(self, id: _Optional[str] = ..., team_id: _Optional[str] = ..., ask: _Optional[str] = ..., kind: _Optional[str] = ..., bids: _Optional[_Iterable[_Union[Bid, _Mapping]]] = ..., winner_agent_id: _Optional[str] = ..., reason: _Optional[str] = ..., run_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., handoff: bool = ..., from_agent_id: _Optional[str] = ...) -> None: ...

class ListNegotiationsRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListNegotiationsResponse(_message.Message):
    __slots__ = ("negotiations",)
    NEGOTIATIONS_FIELD_NUMBER: _ClassVar[int]
    negotiations: _containers.RepeatedCompositeFieldContainer[Negotiation]
    def __init__(self, negotiations: _Optional[_Iterable[_Union[Negotiation, _Mapping]]] = ...) -> None: ...

class Position(_message.Message):
    __slots__ = ("agent_id", "stance", "argument")
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    STANCE_FIELD_NUMBER: _ClassVar[int]
    ARGUMENT_FIELD_NUMBER: _ClassVar[int]
    agent_id: str
    stance: str
    argument: str
    def __init__(self, agent_id: _Optional[str] = ..., stance: _Optional[str] = ..., argument: _Optional[str] = ...) -> None: ...

class Disagreement(_message.Message):
    __slots__ = ("id", "team_id", "question", "positions", "status", "resolution", "resolved_by", "channel_id", "thread_root_id", "run_id", "at")
    ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    POSITIONS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    RESOLUTION_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_BY_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    team_id: str
    question: str
    positions: _containers.RepeatedCompositeFieldContainer[Position]
    status: str
    resolution: str
    resolved_by: str
    channel_id: str
    thread_root_id: str
    run_id: str
    at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., team_id: _Optional[str] = ..., question: _Optional[str] = ..., positions: _Optional[_Iterable[_Union[Position, _Mapping]]] = ..., status: _Optional[str] = ..., resolution: _Optional[str] = ..., resolved_by: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., run_id: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListDisagreementsRequest(_message.Message):
    __slots__ = ("workspace_id", "team_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    team_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., team_id: _Optional[str] = ...) -> None: ...

class ListDisagreementsResponse(_message.Message):
    __slots__ = ("disagreements",)
    DISAGREEMENTS_FIELD_NUMBER: _ClassVar[int]
    disagreements: _containers.RepeatedCompositeFieldContainer[Disagreement]
    def __init__(self, disagreements: _Optional[_Iterable[_Union[Disagreement, _Mapping]]] = ...) -> None: ...

class ResolveDisagreementRequest(_message.Message):
    __slots__ = ("workspace_id", "id", "resolution")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    RESOLUTION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    resolution: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ..., resolution: _Optional[str] = ...) -> None: ...

class ResolveDisagreementResponse(_message.Message):
    __slots__ = ("disagreement",)
    DISAGREEMENT_FIELD_NUMBER: _ClassVar[int]
    disagreement: Disagreement
    def __init__(self, disagreement: _Optional[_Union[Disagreement, _Mapping]] = ...) -> None: ...

class Decision(_message.Message):
    __slots__ = ("id", "agent_id", "team_id", "run_id", "action", "why", "confidence", "reversibility", "at", "overturned_by", "overturned_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    REVERSIBILITY_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    OVERTURNED_BY_FIELD_NUMBER: _ClassVar[int]
    OVERTURNED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    agent_id: str
    team_id: str
    run_id: str
    action: str
    why: str
    confidence: float
    reversibility: str
    at: _timestamp_pb2.Timestamp
    overturned_by: str
    overturned_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., agent_id: _Optional[str] = ..., team_id: _Optional[str] = ..., run_id: _Optional[str] = ..., action: _Optional[str] = ..., why: _Optional[str] = ..., confidence: _Optional[float] = ..., reversibility: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., overturned_by: _Optional[str] = ..., overturned_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListDecisionsRequest(_message.Message):
    __slots__ = ("workspace_id", "agent_id", "team_id", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    agent_id: str
    team_id: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., team_id: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListDecisionsResponse(_message.Message):
    __slots__ = ("decisions",)
    DECISIONS_FIELD_NUMBER: _ClassVar[int]
    decisions: _containers.RepeatedCompositeFieldContainer[Decision]
    def __init__(self, decisions: _Optional[_Iterable[_Union[Decision, _Mapping]]] = ...) -> None: ...

class OrgTeam(_message.Message):
    __slots__ = ("team_id", "name", "goal", "agent_ids", "learned", "state", "running_now")
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    GOAL_FIELD_NUMBER: _ClassVar[int]
    AGENT_IDS_FIELD_NUMBER: _ClassVar[int]
    LEARNED_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    RUNNING_NOW_FIELD_NUMBER: _ClassVar[int]
    team_id: str
    name: str
    goal: str
    agent_ids: _containers.RepeatedScalarFieldContainer[str]
    learned: _containers.RepeatedScalarFieldContainer[str]
    state: str
    running_now: int
    def __init__(self, team_id: _Optional[str] = ..., name: _Optional[str] = ..., goal: _Optional[str] = ..., agent_ids: _Optional[_Iterable[str]] = ..., learned: _Optional[_Iterable[str]] = ..., state: _Optional[str] = ..., running_now: _Optional[int] = ...) -> None: ...

class OrgNotice(_message.Message):
    __slots__ = ("kind", "text", "agent_ids", "team_ids")
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    AGENT_IDS_FIELD_NUMBER: _ClassVar[int]
    TEAM_IDS_FIELD_NUMBER: _ClassVar[int]
    kind: str
    text: str
    agent_ids: _containers.RepeatedScalarFieldContainer[str]
    team_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, kind: _Optional[str] = ..., text: _Optional[str] = ..., agent_ids: _Optional[_Iterable[str]] = ..., team_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class GetOrgChartRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetOrgChartResponse(_message.Message):
    __slots__ = ("teams", "agents", "notices")
    TEAMS_FIELD_NUMBER: _ClassVar[int]
    AGENTS_FIELD_NUMBER: _ClassVar[int]
    NOTICES_FIELD_NUMBER: _ClassVar[int]
    teams: _containers.RepeatedCompositeFieldContainer[OrgTeam]
    agents: _containers.RepeatedCompositeFieldContainer[Agent]
    notices: _containers.RepeatedCompositeFieldContainer[OrgNotice]
    def __init__(self, teams: _Optional[_Iterable[_Union[OrgTeam, _Mapping]]] = ..., agents: _Optional[_Iterable[_Union[Agent, _Mapping]]] = ..., notices: _Optional[_Iterable[_Union[OrgNotice, _Mapping]]] = ...) -> None: ...
