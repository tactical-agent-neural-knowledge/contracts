from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.gallery.v1 import gallery_pb2 as _gallery_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AgentureRow(_message.Message):
    __slots__ = ("workspace_id", "slug", "name", "description", "enabled", "weight", "next_due_at", "last_run_at", "runs", "last_error", "agent_minutes", "live_run_id", "live_state", "spend_usd", "price_cents", "claimed", "auto_approve")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    NEXT_DUE_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_RUN_AT_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    LAST_ERROR_FIELD_NUMBER: _ClassVar[int]
    AGENT_MINUTES_FIELD_NUMBER: _ClassVar[int]
    LIVE_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    LIVE_STATE_FIELD_NUMBER: _ClassVar[int]
    SPEND_USD_FIELD_NUMBER: _ClassVar[int]
    PRICE_CENTS_FIELD_NUMBER: _ClassVar[int]
    CLAIMED_FIELD_NUMBER: _ClassVar[int]
    AUTO_APPROVE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    name: str
    description: str
    enabled: bool
    weight: int
    next_due_at: _timestamp_pb2.Timestamp
    last_run_at: _timestamp_pb2.Timestamp
    runs: int
    last_error: str
    agent_minutes: int
    live_run_id: str
    live_state: str
    spend_usd: float
    price_cents: int
    claimed: bool
    auto_approve: bool
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., enabled: bool = ..., weight: _Optional[int] = ..., next_due_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_run_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., runs: _Optional[int] = ..., last_error: _Optional[str] = ..., agent_minutes: _Optional[int] = ..., live_run_id: _Optional[str] = ..., live_state: _Optional[str] = ..., spend_usd: _Optional[float] = ..., price_cents: _Optional[int] = ..., claimed: bool = ..., auto_approve: bool = ...) -> None: ...

class ListAgenturesRequest(_message.Message):
    __slots__ = ("query", "limit", "offset")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    query: str
    limit: int
    offset: int
    def __init__(self, query: _Optional[str] = ..., limit: _Optional[int] = ..., offset: _Optional[int] = ...) -> None: ...

class ListAgenturesResponse(_message.Message):
    __slots__ = ("agentures", "total", "summary")
    AGENTURES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    agentures: _containers.RepeatedCompositeFieldContainer[AgentureRow]
    total: int
    summary: BoardSummary
    def __init__(self, agentures: _Optional[_Iterable[_Union[AgentureRow, _Mapping]]] = ..., total: _Optional[int] = ..., summary: _Optional[_Union[BoardSummary, _Mapping]] = ...) -> None: ...

class BoardSummary(_message.Message):
    __slots__ = ("in_flight", "max_concurrent", "enabled", "killed", "auto_default", "hours_from", "hours_to", "hours_zone", "hours_days", "unclaimed", "agent_minutes_24h", "spend_usd_24h", "spend_usd_total", "spend_usd_1h", "spend_usd_3h")
    IN_FLIGHT_FIELD_NUMBER: _ClassVar[int]
    MAX_CONCURRENT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    KILLED_FIELD_NUMBER: _ClassVar[int]
    AUTO_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    HOURS_FROM_FIELD_NUMBER: _ClassVar[int]
    HOURS_TO_FIELD_NUMBER: _ClassVar[int]
    HOURS_ZONE_FIELD_NUMBER: _ClassVar[int]
    HOURS_DAYS_FIELD_NUMBER: _ClassVar[int]
    UNCLAIMED_FIELD_NUMBER: _ClassVar[int]
    AGENT_MINUTES_24H_FIELD_NUMBER: _ClassVar[int]
    SPEND_USD_24H_FIELD_NUMBER: _ClassVar[int]
    SPEND_USD_TOTAL_FIELD_NUMBER: _ClassVar[int]
    SPEND_USD_1H_FIELD_NUMBER: _ClassVar[int]
    SPEND_USD_3H_FIELD_NUMBER: _ClassVar[int]
    in_flight: int
    max_concurrent: int
    enabled: bool
    killed: bool
    auto_default: bool
    hours_from: int
    hours_to: int
    hours_zone: str
    hours_days: _containers.RepeatedScalarFieldContainer[int]
    unclaimed: int
    agent_minutes_24h: int
    spend_usd_24h: float
    spend_usd_total: float
    spend_usd_1h: float
    spend_usd_3h: float
    def __init__(self, in_flight: _Optional[int] = ..., max_concurrent: _Optional[int] = ..., enabled: bool = ..., killed: bool = ..., auto_default: bool = ..., hours_from: _Optional[int] = ..., hours_to: _Optional[int] = ..., hours_zone: _Optional[str] = ..., hours_days: _Optional[_Iterable[int]] = ..., unclaimed: _Optional[int] = ..., agent_minutes_24h: _Optional[int] = ..., spend_usd_24h: _Optional[float] = ..., spend_usd_total: _Optional[float] = ..., spend_usd_1h: _Optional[float] = ..., spend_usd_3h: _Optional[float] = ...) -> None: ...

class SetAllocationRequest(_message.Message):
    __slots__ = ("workspace_id", "enabled", "weight", "run_now", "auto_approve")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    RUN_NOW_FIELD_NUMBER: _ClassVar[int]
    AUTO_APPROVE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    enabled: bool
    weight: int
    run_now: bool
    auto_approve: bool
    def __init__(self, workspace_id: _Optional[str] = ..., enabled: bool = ..., weight: _Optional[int] = ..., run_now: bool = ..., auto_approve: bool = ...) -> None: ...

class SetAllocationResponse(_message.Message):
    __slots__ = ("agenture",)
    AGENTURE_FIELD_NUMBER: _ClassVar[int]
    agenture: AgentureRow
    def __init__(self, agenture: _Optional[_Union[AgentureRow, _Mapping]] = ...) -> None: ...

class SetBoardSettingsRequest(_message.Message):
    __slots__ = ("max_concurrent", "killed", "auto_default", "hours_from", "hours_to", "hours_zone", "hours_days")
    MAX_CONCURRENT_FIELD_NUMBER: _ClassVar[int]
    KILLED_FIELD_NUMBER: _ClassVar[int]
    AUTO_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    HOURS_FROM_FIELD_NUMBER: _ClassVar[int]
    HOURS_TO_FIELD_NUMBER: _ClassVar[int]
    HOURS_ZONE_FIELD_NUMBER: _ClassVar[int]
    HOURS_DAYS_FIELD_NUMBER: _ClassVar[int]
    max_concurrent: int
    killed: bool
    auto_default: bool
    hours_from: int
    hours_to: int
    hours_zone: str
    hours_days: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, max_concurrent: _Optional[int] = ..., killed: bool = ..., auto_default: bool = ..., hours_from: _Optional[int] = ..., hours_to: _Optional[int] = ..., hours_zone: _Optional[str] = ..., hours_days: _Optional[_Iterable[int]] = ...) -> None: ...

class SetBoardSettingsResponse(_message.Message):
    __slots__ = ("summary",)
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    summary: BoardSummary
    def __init__(self, summary: _Optional[_Union[BoardSummary, _Mapping]] = ...) -> None: ...

class StopRunRequest(_message.Message):
    __slots__ = ("run_id", "reason")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    reason: str
    def __init__(self, run_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class StopRunResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MergeProposal(_message.Message):
    __slots__ = ("id", "absorbed_slug", "absorbed_name", "absorbed_summary", "survivor_slug", "survivor_name", "survivor_summary", "similarity", "status", "auto", "proposed_at", "done_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    ABSORBED_SLUG_FIELD_NUMBER: _ClassVar[int]
    ABSORBED_NAME_FIELD_NUMBER: _ClassVar[int]
    ABSORBED_SUMMARY_FIELD_NUMBER: _ClassVar[int]
    SURVIVOR_SLUG_FIELD_NUMBER: _ClassVar[int]
    SURVIVOR_NAME_FIELD_NUMBER: _ClassVar[int]
    SURVIVOR_SUMMARY_FIELD_NUMBER: _ClassVar[int]
    SIMILARITY_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    AUTO_FIELD_NUMBER: _ClassVar[int]
    PROPOSED_AT_FIELD_NUMBER: _ClassVar[int]
    DONE_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    absorbed_slug: str
    absorbed_name: str
    absorbed_summary: str
    survivor_slug: str
    survivor_name: str
    survivor_summary: str
    similarity: float
    status: str
    auto: bool
    proposed_at: _timestamp_pb2.Timestamp
    done_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., absorbed_slug: _Optional[str] = ..., absorbed_name: _Optional[str] = ..., absorbed_summary: _Optional[str] = ..., survivor_slug: _Optional[str] = ..., survivor_name: _Optional[str] = ..., survivor_summary: _Optional[str] = ..., similarity: _Optional[float] = ..., status: _Optional[str] = ..., auto: bool = ..., proposed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., done_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListMergesRequest(_message.Message):
    __slots__ = ("include_decided",)
    INCLUDE_DECIDED_FIELD_NUMBER: _ClassVar[int]
    include_decided: bool
    def __init__(self, include_decided: bool = ...) -> None: ...

class ListMergesResponse(_message.Message):
    __slots__ = ("merges",)
    MERGES_FIELD_NUMBER: _ClassVar[int]
    merges: _containers.RepeatedCompositeFieldContainer[MergeProposal]
    def __init__(self, merges: _Optional[_Iterable[_Union[MergeProposal, _Mapping]]] = ...) -> None: ...

class DecideMergeRequest(_message.Message):
    __slots__ = ("id", "approve")
    ID_FIELD_NUMBER: _ClassVar[int]
    APPROVE_FIELD_NUMBER: _ClassVar[int]
    id: str
    approve: bool
    def __init__(self, id: _Optional[str] = ..., approve: bool = ...) -> None: ...

class DecideMergeResponse(_message.Message):
    __slots__ = ("merge",)
    MERGE_FIELD_NUMBER: _ClassVar[int]
    merge: MergeProposal
    def __init__(self, merge: _Optional[_Union[MergeProposal, _Mapping]] = ...) -> None: ...

class DropCandidate(_message.Message):
    __slots__ = ("workspace_id", "slug", "name", "industry", "score", "reasons")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    INDUSTRY_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    REASONS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    name: str
    industry: str
    score: int
    reasons: str
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., name: _Optional[str] = ..., industry: _Optional[str] = ..., score: _Optional[int] = ..., reasons: _Optional[str] = ...) -> None: ...

class ListDropCandidatesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListDropCandidatesResponse(_message.Message):
    __slots__ = ("candidates", "day")
    CANDIDATES_FIELD_NUMBER: _ClassVar[int]
    DAY_FIELD_NUMBER: _ClassVar[int]
    candidates: _containers.RepeatedCompositeFieldContainer[DropCandidate]
    day: str
    def __init__(self, candidates: _Optional[_Iterable[_Union[DropCandidate, _Mapping]]] = ..., day: _Optional[str] = ...) -> None: ...

class UserRow(_message.Message):
    __slots__ = ("id", "display_name", "email", "kind", "created_at", "last_login_at", "last_active_at", "workspaces", "super_admin", "suspended_at", "suspended_reason")
    ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_LOGIN_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_ACTIVE_AT_FIELD_NUMBER: _ClassVar[int]
    WORKSPACES_FIELD_NUMBER: _ClassVar[int]
    SUPER_ADMIN_FIELD_NUMBER: _ClassVar[int]
    SUSPENDED_AT_FIELD_NUMBER: _ClassVar[int]
    SUSPENDED_REASON_FIELD_NUMBER: _ClassVar[int]
    id: str
    display_name: str
    email: str
    kind: str
    created_at: _timestamp_pb2.Timestamp
    last_login_at: _timestamp_pb2.Timestamp
    last_active_at: _timestamp_pb2.Timestamp
    workspaces: int
    super_admin: bool
    suspended_at: _timestamp_pb2.Timestamp
    suspended_reason: str
    def __init__(self, id: _Optional[str] = ..., display_name: _Optional[str] = ..., email: _Optional[str] = ..., kind: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_login_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_active_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., workspaces: _Optional[int] = ..., super_admin: bool = ..., suspended_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., suspended_reason: _Optional[str] = ...) -> None: ...

class SearchUsersRequest(_message.Message):
    __slots__ = ("query", "limit", "offset", "include_machines", "sort")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_MACHINES_FIELD_NUMBER: _ClassVar[int]
    SORT_FIELD_NUMBER: _ClassVar[int]
    query: str
    limit: int
    offset: int
    include_machines: bool
    sort: str
    def __init__(self, query: _Optional[str] = ..., limit: _Optional[int] = ..., offset: _Optional[int] = ..., include_machines: bool = ..., sort: _Optional[str] = ...) -> None: ...

class SearchUsersResponse(_message.Message):
    __slots__ = ("users", "total")
    USERS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    users: _containers.RepeatedCompositeFieldContainer[UserRow]
    total: int
    def __init__(self, users: _Optional[_Iterable[_Union[UserRow, _Mapping]]] = ..., total: _Optional[int] = ...) -> None: ...

class Membership(_message.Message):
    __slots__ = ("workspace_id", "slug", "name", "role", "joined_at", "last_active_at", "deactivated", "plan")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    JOINED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_ACTIVE_AT_FIELD_NUMBER: _ClassVar[int]
    DEACTIVATED_FIELD_NUMBER: _ClassVar[int]
    PLAN_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    name: str
    role: str
    joined_at: _timestamp_pb2.Timestamp
    last_active_at: _timestamp_pb2.Timestamp
    deactivated: bool
    plan: str
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., name: _Optional[str] = ..., role: _Optional[str] = ..., joined_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_active_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., deactivated: bool = ..., plan: _Optional[str] = ...) -> None: ...

class LoginRow(_message.Message):
    __slots__ = ("at", "kind", "client", "live")
    AT_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    CLIENT_FIELD_NUMBER: _ClassVar[int]
    LIVE_FIELD_NUMBER: _ClassVar[int]
    at: _timestamp_pb2.Timestamp
    kind: str
    client: str
    live: bool
    def __init__(self, at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., kind: _Optional[str] = ..., client: _Optional[str] = ..., live: bool = ...) -> None: ...

class GetUserRequest(_message.Message):
    __slots__ = ("user_id",)
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    def __init__(self, user_id: _Optional[str] = ...) -> None: ...

class GetUserResponse(_message.Message):
    __slots__ = ("user", "memberships", "logins")
    USER_FIELD_NUMBER: _ClassVar[int]
    MEMBERSHIPS_FIELD_NUMBER: _ClassVar[int]
    LOGINS_FIELD_NUMBER: _ClassVar[int]
    user: UserRow
    memberships: _containers.RepeatedCompositeFieldContainer[Membership]
    logins: _containers.RepeatedCompositeFieldContainer[LoginRow]
    def __init__(self, user: _Optional[_Union[UserRow, _Mapping]] = ..., memberships: _Optional[_Iterable[_Union[Membership, _Mapping]]] = ..., logins: _Optional[_Iterable[_Union[LoginRow, _Mapping]]] = ...) -> None: ...

class WorkspaceRow(_message.Message):
    __slots__ = ("id", "slug", "name", "kind", "plan", "addons", "people", "created_at", "last_active_at", "owner_email", "agent_runs_30d", "agent_cost_usd_30d", "agent_billed_cents_month", "suspended_at", "suspended_reason", "no_charge", "markup", "markup_effective_from", "effective_markup", "fee_waived", "agent_time_prepaid", "agent_time_available_cents", "segment", "segment_source")
    ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    PLAN_FIELD_NUMBER: _ClassVar[int]
    ADDONS_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_ACTIVE_AT_FIELD_NUMBER: _ClassVar[int]
    OWNER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    AGENT_RUNS_30D_FIELD_NUMBER: _ClassVar[int]
    AGENT_COST_USD_30D_FIELD_NUMBER: _ClassVar[int]
    AGENT_BILLED_CENTS_MONTH_FIELD_NUMBER: _ClassVar[int]
    SUSPENDED_AT_FIELD_NUMBER: _ClassVar[int]
    SUSPENDED_REASON_FIELD_NUMBER: _ClassVar[int]
    NO_CHARGE_FIELD_NUMBER: _ClassVar[int]
    MARKUP_FIELD_NUMBER: _ClassVar[int]
    MARKUP_EFFECTIVE_FROM_FIELD_NUMBER: _ClassVar[int]
    EFFECTIVE_MARKUP_FIELD_NUMBER: _ClassVar[int]
    FEE_WAIVED_FIELD_NUMBER: _ClassVar[int]
    AGENT_TIME_PREPAID_FIELD_NUMBER: _ClassVar[int]
    AGENT_TIME_AVAILABLE_CENTS_FIELD_NUMBER: _ClassVar[int]
    SEGMENT_FIELD_NUMBER: _ClassVar[int]
    SEGMENT_SOURCE_FIELD_NUMBER: _ClassVar[int]
    id: str
    slug: str
    name: str
    kind: str
    plan: str
    addons: _containers.RepeatedScalarFieldContainer[str]
    people: int
    created_at: _timestamp_pb2.Timestamp
    last_active_at: _timestamp_pb2.Timestamp
    owner_email: str
    agent_runs_30d: int
    agent_cost_usd_30d: float
    agent_billed_cents_month: int
    suspended_at: _timestamp_pb2.Timestamp
    suspended_reason: str
    no_charge: bool
    markup: float
    markup_effective_from: _timestamp_pb2.Timestamp
    effective_markup: float
    fee_waived: bool
    agent_time_prepaid: bool
    agent_time_available_cents: int
    segment: str
    segment_source: str
    def __init__(self, id: _Optional[str] = ..., slug: _Optional[str] = ..., name: _Optional[str] = ..., kind: _Optional[str] = ..., plan: _Optional[str] = ..., addons: _Optional[_Iterable[str]] = ..., people: _Optional[int] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_active_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., owner_email: _Optional[str] = ..., agent_runs_30d: _Optional[int] = ..., agent_cost_usd_30d: _Optional[float] = ..., agent_billed_cents_month: _Optional[int] = ..., suspended_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., suspended_reason: _Optional[str] = ..., no_charge: bool = ..., markup: _Optional[float] = ..., markup_effective_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., effective_markup: _Optional[float] = ..., fee_waived: bool = ..., agent_time_prepaid: bool = ..., agent_time_available_cents: _Optional[int] = ..., segment: _Optional[str] = ..., segment_source: _Optional[str] = ...) -> None: ...

class MarkupChange(_message.Message):
    __slots__ = ("markup", "effective_from", "reason", "set_by_email")
    MARKUP_FIELD_NUMBER: _ClassVar[int]
    EFFECTIVE_FROM_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    SET_BY_EMAIL_FIELD_NUMBER: _ClassVar[int]
    markup: float
    effective_from: _timestamp_pb2.Timestamp
    reason: str
    set_by_email: str
    def __init__(self, markup: _Optional[float] = ..., effective_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., reason: _Optional[str] = ..., set_by_email: _Optional[str] = ...) -> None: ...

class SearchWorkspacesRequest(_message.Message):
    __slots__ = ("query", "limit", "offset", "sort", "kind", "plan")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    OFFSET_FIELD_NUMBER: _ClassVar[int]
    SORT_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    PLAN_FIELD_NUMBER: _ClassVar[int]
    query: str
    limit: int
    offset: int
    sort: str
    kind: str
    plan: str
    def __init__(self, query: _Optional[str] = ..., limit: _Optional[int] = ..., offset: _Optional[int] = ..., sort: _Optional[str] = ..., kind: _Optional[str] = ..., plan: _Optional[str] = ...) -> None: ...

class SearchWorkspacesResponse(_message.Message):
    __slots__ = ("workspaces", "total")
    WORKSPACES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    workspaces: _containers.RepeatedCompositeFieldContainer[WorkspaceRow]
    total: int
    def __init__(self, workspaces: _Optional[_Iterable[_Union[WorkspaceRow, _Mapping]]] = ..., total: _Optional[int] = ...) -> None: ...

class MemberRow(_message.Message):
    __slots__ = ("user_id", "display_name", "email", "kind", "role", "joined_at", "last_login_at", "last_active_at", "deactivated")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    JOINED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_LOGIN_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_ACTIVE_AT_FIELD_NUMBER: _ClassVar[int]
    DEACTIVATED_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    display_name: str
    email: str
    kind: str
    role: str
    joined_at: _timestamp_pb2.Timestamp
    last_login_at: _timestamp_pb2.Timestamp
    last_active_at: _timestamp_pb2.Timestamp
    deactivated: bool
    def __init__(self, user_id: _Optional[str] = ..., display_name: _Optional[str] = ..., email: _Optional[str] = ..., kind: _Optional[str] = ..., role: _Optional[str] = ..., joined_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_login_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_active_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., deactivated: bool = ...) -> None: ...

class Feature(_message.Message):
    __slots__ = ("key", "label", "on", "since")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    ON_FIELD_NUMBER: _ClassVar[int]
    SINCE_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    on: bool
    since: _timestamp_pb2.Timestamp
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., on: bool = ..., since: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class Subscription(_message.Message):
    __slots__ = ("product", "provider", "status", "seats", "period_end")
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    SEATS_FIELD_NUMBER: _ClassVar[int]
    PERIOD_END_FIELD_NUMBER: _ClassVar[int]
    product: str
    provider: str
    status: str
    seats: int
    period_end: str
    def __init__(self, product: _Optional[str] = ..., provider: _Optional[str] = ..., status: _Optional[str] = ..., seats: _Optional[int] = ..., period_end: _Optional[str] = ...) -> None: ...

class DailyCount(_message.Message):
    __slots__ = ("day", "messages", "active_people", "agent_runs", "agent_cost_usd", "new_people", "new_workspaces")
    DAY_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_PEOPLE_FIELD_NUMBER: _ClassVar[int]
    AGENT_RUNS_FIELD_NUMBER: _ClassVar[int]
    AGENT_COST_USD_FIELD_NUMBER: _ClassVar[int]
    NEW_PEOPLE_FIELD_NUMBER: _ClassVar[int]
    NEW_WORKSPACES_FIELD_NUMBER: _ClassVar[int]
    day: str
    messages: int
    active_people: int
    agent_runs: int
    agent_cost_usd: float
    new_people: int
    new_workspaces: int
    def __init__(self, day: _Optional[str] = ..., messages: _Optional[int] = ..., active_people: _Optional[int] = ..., agent_runs: _Optional[int] = ..., agent_cost_usd: _Optional[float] = ..., new_people: _Optional[int] = ..., new_workspaces: _Optional[int] = ...) -> None: ...

class AgentRunRow(_message.Message):
    __slots__ = ("id", "agent_name", "state", "started_at", "ended_at", "minutes", "cost_usd", "models")
    ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_NAME_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    ENDED_AT_FIELD_NUMBER: _ClassVar[int]
    MINUTES_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    MODELS_FIELD_NUMBER: _ClassVar[int]
    id: str
    agent_name: str
    state: str
    started_at: _timestamp_pb2.Timestamp
    ended_at: _timestamp_pb2.Timestamp
    minutes: int
    cost_usd: float
    models: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., agent_name: _Optional[str] = ..., state: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ended_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., minutes: _Optional[int] = ..., cost_usd: _Optional[float] = ..., models: _Optional[_Iterable[str]] = ...) -> None: ...

class AgentUsage(_message.Message):
    __slots__ = ("runs_30d", "failed_30d", "minutes_30d", "cost_usd_30d", "cost_usd_month", "billed_cents_month", "cap_cents", "recent", "agents", "neural_saved_raw_usd_month", "neural_saved_customer_usd_month", "rate", "rate_history", "prepaid", "balance_cents", "available_cents", "included_left_cents")
    RUNS_30D_FIELD_NUMBER: _ClassVar[int]
    FAILED_30D_FIELD_NUMBER: _ClassVar[int]
    MINUTES_30D_FIELD_NUMBER: _ClassVar[int]
    COST_USD_30D_FIELD_NUMBER: _ClassVar[int]
    COST_USD_MONTH_FIELD_NUMBER: _ClassVar[int]
    BILLED_CENTS_MONTH_FIELD_NUMBER: _ClassVar[int]
    CAP_CENTS_FIELD_NUMBER: _ClassVar[int]
    RECENT_FIELD_NUMBER: _ClassVar[int]
    AGENTS_FIELD_NUMBER: _ClassVar[int]
    NEURAL_SAVED_RAW_USD_MONTH_FIELD_NUMBER: _ClassVar[int]
    NEURAL_SAVED_CUSTOMER_USD_MONTH_FIELD_NUMBER: _ClassVar[int]
    RATE_FIELD_NUMBER: _ClassVar[int]
    RATE_HISTORY_FIELD_NUMBER: _ClassVar[int]
    PREPAID_FIELD_NUMBER: _ClassVar[int]
    BALANCE_CENTS_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_CENTS_FIELD_NUMBER: _ClassVar[int]
    INCLUDED_LEFT_CENTS_FIELD_NUMBER: _ClassVar[int]
    runs_30d: int
    failed_30d: int
    minutes_30d: int
    cost_usd_30d: float
    cost_usd_month: float
    billed_cents_month: int
    cap_cents: int
    recent: _containers.RepeatedCompositeFieldContainer[AgentRunRow]
    agents: _containers.RepeatedScalarFieldContainer[str]
    neural_saved_raw_usd_month: float
    neural_saved_customer_usd_month: float
    rate: float
    rate_history: _containers.RepeatedCompositeFieldContainer[RateMonth]
    prepaid: bool
    balance_cents: int
    available_cents: int
    included_left_cents: int
    def __init__(self, runs_30d: _Optional[int] = ..., failed_30d: _Optional[int] = ..., minutes_30d: _Optional[int] = ..., cost_usd_30d: _Optional[float] = ..., cost_usd_month: _Optional[float] = ..., billed_cents_month: _Optional[int] = ..., cap_cents: _Optional[int] = ..., recent: _Optional[_Iterable[_Union[AgentRunRow, _Mapping]]] = ..., agents: _Optional[_Iterable[str]] = ..., neural_saved_raw_usd_month: _Optional[float] = ..., neural_saved_customer_usd_month: _Optional[float] = ..., rate: _Optional[float] = ..., rate_history: _Optional[_Iterable[_Union[RateMonth, _Mapping]]] = ..., prepaid: bool = ..., balance_cents: _Optional[int] = ..., available_cents: _Optional[int] = ..., included_left_cents: _Optional[int] = ...) -> None: ...

class RateMonth(_message.Message):
    __slots__ = ("month", "rate", "baseline_usd", "actual_usd", "measured_runs", "saved_usd")
    MONTH_FIELD_NUMBER: _ClassVar[int]
    RATE_FIELD_NUMBER: _ClassVar[int]
    BASELINE_USD_FIELD_NUMBER: _ClassVar[int]
    ACTUAL_USD_FIELD_NUMBER: _ClassVar[int]
    MEASURED_RUNS_FIELD_NUMBER: _ClassVar[int]
    SAVED_USD_FIELD_NUMBER: _ClassVar[int]
    month: str
    rate: float
    baseline_usd: float
    actual_usd: float
    measured_runs: int
    saved_usd: float
    def __init__(self, month: _Optional[str] = ..., rate: _Optional[float] = ..., baseline_usd: _Optional[float] = ..., actual_usd: _Optional[float] = ..., measured_runs: _Optional[int] = ..., saved_usd: _Optional[float] = ...) -> None: ...

class WorkspaceCounts(_message.Message):
    __slots__ = ("treads", "messages", "files", "boards", "pages")
    TREADS_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    BOARDS_FIELD_NUMBER: _ClassVar[int]
    PAGES_FIELD_NUMBER: _ClassVar[int]
    treads: int
    messages: int
    files: int
    boards: int
    pages: int
    def __init__(self, treads: _Optional[int] = ..., messages: _Optional[int] = ..., files: _Optional[int] = ..., boards: _Optional[int] = ..., pages: _Optional[int] = ...) -> None: ...

class GetWorkspaceRequest(_message.Message):
    __slots__ = ("workspace_id", "slug")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ...) -> None: ...

class GetWorkspaceResponse(_message.Message):
    __slots__ = ("workspace", "members", "features", "subscriptions", "agent_usage", "days", "counts", "claude5", "markup_history", "agent_time")
    WORKSPACE_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    FEATURES_FIELD_NUMBER: _ClassVar[int]
    SUBSCRIPTIONS_FIELD_NUMBER: _ClassVar[int]
    AGENT_USAGE_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    COUNTS_FIELD_NUMBER: _ClassVar[int]
    CLAUDE5_FIELD_NUMBER: _ClassVar[int]
    MARKUP_HISTORY_FIELD_NUMBER: _ClassVar[int]
    AGENT_TIME_FIELD_NUMBER: _ClassVar[int]
    workspace: WorkspaceRow
    members: _containers.RepeatedCompositeFieldContainer[MemberRow]
    features: _containers.RepeatedCompositeFieldContainer[Feature]
    subscriptions: _containers.RepeatedCompositeFieldContainer[Subscription]
    agent_usage: AgentUsage
    days: _containers.RepeatedCompositeFieldContainer[DailyCount]
    counts: WorkspaceCounts
    claude5: Claude5Spend
    markup_history: _containers.RepeatedCompositeFieldContainer[MarkupChange]
    agent_time: WorkspaceAgentTime
    def __init__(self, workspace: _Optional[_Union[WorkspaceRow, _Mapping]] = ..., members: _Optional[_Iterable[_Union[MemberRow, _Mapping]]] = ..., features: _Optional[_Iterable[_Union[Feature, _Mapping]]] = ..., subscriptions: _Optional[_Iterable[_Union[Subscription, _Mapping]]] = ..., agent_usage: _Optional[_Union[AgentUsage, _Mapping]] = ..., days: _Optional[_Iterable[_Union[DailyCount, _Mapping]]] = ..., counts: _Optional[_Union[WorkspaceCounts, _Mapping]] = ..., claude5: _Optional[_Union[Claude5Spend, _Mapping]] = ..., markup_history: _Optional[_Iterable[_Union[MarkupChange, _Mapping]]] = ..., agent_time: _Optional[_Union[WorkspaceAgentTime, _Mapping]] = ...) -> None: ...

class WorkspaceAgentTime(_message.Message):
    __slots__ = ("prepaid", "no_charge", "fee_waived", "included_cents", "included_left_cents", "balance_cents", "available_cents", "used_this_month_cents", "blocked", "history")
    PREPAID_FIELD_NUMBER: _ClassVar[int]
    NO_CHARGE_FIELD_NUMBER: _ClassVar[int]
    FEE_WAIVED_FIELD_NUMBER: _ClassVar[int]
    INCLUDED_CENTS_FIELD_NUMBER: _ClassVar[int]
    INCLUDED_LEFT_CENTS_FIELD_NUMBER: _ClassVar[int]
    BALANCE_CENTS_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_CENTS_FIELD_NUMBER: _ClassVar[int]
    USED_THIS_MONTH_CENTS_FIELD_NUMBER: _ClassVar[int]
    BLOCKED_FIELD_NUMBER: _ClassVar[int]
    HISTORY_FIELD_NUMBER: _ClassVar[int]
    prepaid: bool
    no_charge: bool
    fee_waived: bool
    included_cents: int
    included_left_cents: int
    balance_cents: int
    available_cents: int
    used_this_month_cents: int
    blocked: bool
    history: _containers.RepeatedCompositeFieldContainer[AgentTimeGift]
    def __init__(self, prepaid: bool = ..., no_charge: bool = ..., fee_waived: bool = ..., included_cents: _Optional[int] = ..., included_left_cents: _Optional[int] = ..., balance_cents: _Optional[int] = ..., available_cents: _Optional[int] = ..., used_this_month_cents: _Optional[int] = ..., blocked: bool = ..., history: _Optional[_Iterable[_Union[AgentTimeGift, _Mapping]]] = ...) -> None: ...

class AgentTimeGift(_message.Message):
    __slots__ = ("kind", "cents", "at", "note")
    KIND_FIELD_NUMBER: _ClassVar[int]
    CENTS_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    kind: str
    cents: int
    at: _timestamp_pb2.Timestamp
    note: str
    def __init__(self, kind: _Optional[str] = ..., cents: _Optional[int] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., note: _Optional[str] = ...) -> None: ...

class Claude5Spend(_message.Message):
    __slots__ = ("capped", "cap_cents", "month_cents", "over_cap")
    CAPPED_FIELD_NUMBER: _ClassVar[int]
    CAP_CENTS_FIELD_NUMBER: _ClassVar[int]
    MONTH_CENTS_FIELD_NUMBER: _ClassVar[int]
    OVER_CAP_FIELD_NUMBER: _ClassVar[int]
    capped: bool
    cap_cents: int
    month_cents: int
    over_cap: bool
    def __init__(self, capped: bool = ..., cap_cents: _Optional[int] = ..., month_cents: _Optional[int] = ..., over_cap: bool = ...) -> None: ...

class GetOverviewRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetOverviewResponse(_message.Message):
    __slots__ = ("people", "people_new_7d", "people_active_1d", "people_active_7d", "workspaces", "workspaces_new_7d", "premium", "agent_cost_usd_month", "agent_runs_30d", "days", "caller_is_root", "most_active", "agent_billed_usd_month", "effective_markup")
    PEOPLE_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_NEW_7D_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_ACTIVE_1D_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_ACTIVE_7D_FIELD_NUMBER: _ClassVar[int]
    WORKSPACES_FIELD_NUMBER: _ClassVar[int]
    WORKSPACES_NEW_7D_FIELD_NUMBER: _ClassVar[int]
    PREMIUM_FIELD_NUMBER: _ClassVar[int]
    AGENT_COST_USD_MONTH_FIELD_NUMBER: _ClassVar[int]
    AGENT_RUNS_30D_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    CALLER_IS_ROOT_FIELD_NUMBER: _ClassVar[int]
    MOST_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    AGENT_BILLED_USD_MONTH_FIELD_NUMBER: _ClassVar[int]
    EFFECTIVE_MARKUP_FIELD_NUMBER: _ClassVar[int]
    people: int
    people_new_7d: int
    people_active_1d: int
    people_active_7d: int
    workspaces: int
    workspaces_new_7d: int
    premium: int
    agent_cost_usd_month: float
    agent_runs_30d: int
    days: _containers.RepeatedCompositeFieldContainer[DailyCount]
    caller_is_root: bool
    most_active: _containers.RepeatedCompositeFieldContainer[WorkspaceRow]
    agent_billed_usd_month: float
    effective_markup: float
    def __init__(self, people: _Optional[int] = ..., people_new_7d: _Optional[int] = ..., people_active_1d: _Optional[int] = ..., people_active_7d: _Optional[int] = ..., workspaces: _Optional[int] = ..., workspaces_new_7d: _Optional[int] = ..., premium: _Optional[int] = ..., agent_cost_usd_month: _Optional[float] = ..., agent_runs_30d: _Optional[int] = ..., days: _Optional[_Iterable[_Union[DailyCount, _Mapping]]] = ..., caller_is_root: bool = ..., most_active: _Optional[_Iterable[_Union[WorkspaceRow, _Mapping]]] = ..., agent_billed_usd_month: _Optional[float] = ..., effective_markup: _Optional[float] = ...) -> None: ...

class SuperAdminRow(_message.Message):
    __slots__ = ("user_id", "email", "display_name", "root", "added_by_email", "added_at")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    ROOT_FIELD_NUMBER: _ClassVar[int]
    ADDED_BY_EMAIL_FIELD_NUMBER: _ClassVar[int]
    ADDED_AT_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    email: str
    display_name: str
    root: bool
    added_by_email: str
    added_at: _timestamp_pb2.Timestamp
    def __init__(self, user_id: _Optional[str] = ..., email: _Optional[str] = ..., display_name: _Optional[str] = ..., root: bool = ..., added_by_email: _Optional[str] = ..., added_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListSuperAdminsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListSuperAdminsResponse(_message.Message):
    __slots__ = ("admins", "caller_is_root")
    ADMINS_FIELD_NUMBER: _ClassVar[int]
    CALLER_IS_ROOT_FIELD_NUMBER: _ClassVar[int]
    admins: _containers.RepeatedCompositeFieldContainer[SuperAdminRow]
    caller_is_root: bool
    def __init__(self, admins: _Optional[_Iterable[_Union[SuperAdminRow, _Mapping]]] = ..., caller_is_root: bool = ...) -> None: ...

class AddSuperAdminRequest(_message.Message):
    __slots__ = ("email",)
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    email: str
    def __init__(self, email: _Optional[str] = ...) -> None: ...

class AddSuperAdminResponse(_message.Message):
    __slots__ = ("admins",)
    ADMINS_FIELD_NUMBER: _ClassVar[int]
    admins: _containers.RepeatedCompositeFieldContainer[SuperAdminRow]
    def __init__(self, admins: _Optional[_Iterable[_Union[SuperAdminRow, _Mapping]]] = ...) -> None: ...

class RemoveSuperAdminRequest(_message.Message):
    __slots__ = ("user_id",)
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    def __init__(self, user_id: _Optional[str] = ...) -> None: ...

class RemoveSuperAdminResponse(_message.Message):
    __slots__ = ("admins",)
    ADMINS_FIELD_NUMBER: _ClassVar[int]
    admins: _containers.RepeatedCompositeFieldContainer[SuperAdminRow]
    def __init__(self, admins: _Optional[_Iterable[_Union[SuperAdminRow, _Mapping]]] = ...) -> None: ...

class NeuronRow(_message.Message):
    __slots__ = ("name", "version", "kind", "workspace_id", "workspace_slug", "field", "state", "eval_score", "eval_note", "trained_at", "approved_at", "loaded", "answers_30d", "last_answered_at")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_SLUG_FIELD_NUMBER: _ClassVar[int]
    FIELD_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    EVAL_SCORE_FIELD_NUMBER: _ClassVar[int]
    EVAL_NOTE_FIELD_NUMBER: _ClassVar[int]
    TRAINED_AT_FIELD_NUMBER: _ClassVar[int]
    APPROVED_AT_FIELD_NUMBER: _ClassVar[int]
    LOADED_FIELD_NUMBER: _ClassVar[int]
    ANSWERS_30D_FIELD_NUMBER: _ClassVar[int]
    LAST_ANSWERED_AT_FIELD_NUMBER: _ClassVar[int]
    name: str
    version: str
    kind: str
    workspace_id: str
    workspace_slug: str
    field: str
    state: str
    eval_score: float
    eval_note: str
    trained_at: _timestamp_pb2.Timestamp
    approved_at: _timestamp_pb2.Timestamp
    loaded: bool
    answers_30d: int
    last_answered_at: _timestamp_pb2.Timestamp
    def __init__(self, name: _Optional[str] = ..., version: _Optional[str] = ..., kind: _Optional[str] = ..., workspace_id: _Optional[str] = ..., workspace_slug: _Optional[str] = ..., field: _Optional[str] = ..., state: _Optional[str] = ..., eval_score: _Optional[float] = ..., eval_note: _Optional[str] = ..., trained_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., approved_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., loaded: bool = ..., answers_30d: _Optional[int] = ..., last_answered_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class NeuronWorkspace(_message.Message):
    __slots__ = ("workspace_id", "slug", "name", "dialogs", "floor", "neuron_state")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DIALOGS_FIELD_NUMBER: _ClassVar[int]
    FLOOR_FIELD_NUMBER: _ClassVar[int]
    NEURON_STATE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    name: str
    dialogs: int
    floor: int
    neuron_state: str
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., name: _Optional[str] = ..., dialogs: _Optional[int] = ..., floor: _Optional[int] = ..., neuron_state: _Optional[str] = ...) -> None: ...

class FieldRow(_message.Message):
    __slots__ = ("field", "questions_30d", "neuron")
    FIELD_FIELD_NUMBER: _ClassVar[int]
    QUESTIONS_30D_FIELD_NUMBER: _ClassVar[int]
    NEURON_FIELD_NUMBER: _ClassVar[int]
    field: str
    questions_30d: int
    neuron: str
    def __init__(self, field: _Optional[str] = ..., questions_30d: _Optional[int] = ..., neuron: _Optional[str] = ...) -> None: ...

class FeedRow(_message.Message):
    __slots__ = ("url", "kind", "found", "last_fetched_at", "last_error")
    URL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    FOUND_FIELD_NUMBER: _ClassVar[int]
    LAST_FETCHED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_ERROR_FIELD_NUMBER: _ClassVar[int]
    url: str
    kind: str
    found: int
    last_fetched_at: _timestamp_pb2.Timestamp
    last_error: str
    def __init__(self, url: _Optional[str] = ..., kind: _Optional[str] = ..., found: _Optional[int] = ..., last_fetched_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_error: _Optional[str] = ...) -> None: ...

class HostRow(_message.Message):
    __slots__ = ("host", "fetched", "refused", "robots_status", "crawl_delay_ms")
    HOST_FIELD_NUMBER: _ClassVar[int]
    FETCHED_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    ROBOTS_STATUS_FIELD_NUMBER: _ClassVar[int]
    CRAWL_DELAY_MS_FIELD_NUMBER: _ClassVar[int]
    host: str
    fetched: int
    refused: int
    robots_status: int
    crawl_delay_ms: int
    def __init__(self, host: _Optional[str] = ..., fetched: _Optional[int] = ..., refused: _Optional[int] = ..., robots_status: _Optional[int] = ..., crawl_delay_ms: _Optional[int] = ...) -> None: ...

class SourceCount(_message.Message):
    __slots__ = ("source", "pages", "pages_24h")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    PAGES_FIELD_NUMBER: _ClassVar[int]
    PAGES_24H_FIELD_NUMBER: _ClassVar[int]
    source: str
    pages: int
    pages_24h: int
    def __init__(self, source: _Optional[str] = ..., pages: _Optional[int] = ..., pages_24h: _Optional[int] = ...) -> None: ...

class WebIndex(_message.Message):
    __slots__ = ("pages", "hosts", "feeds", "queued", "queued_due", "oldest_due", "pages_1h", "pages_24h", "sources", "feed_rows", "host_rows")
    PAGES_FIELD_NUMBER: _ClassVar[int]
    HOSTS_FIELD_NUMBER: _ClassVar[int]
    FEEDS_FIELD_NUMBER: _ClassVar[int]
    QUEUED_FIELD_NUMBER: _ClassVar[int]
    QUEUED_DUE_FIELD_NUMBER: _ClassVar[int]
    OLDEST_DUE_FIELD_NUMBER: _ClassVar[int]
    PAGES_1H_FIELD_NUMBER: _ClassVar[int]
    PAGES_24H_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    FEED_ROWS_FIELD_NUMBER: _ClassVar[int]
    HOST_ROWS_FIELD_NUMBER: _ClassVar[int]
    pages: int
    hosts: int
    feeds: int
    queued: int
    queued_due: int
    oldest_due: _timestamp_pb2.Timestamp
    pages_1h: int
    pages_24h: int
    sources: _containers.RepeatedCompositeFieldContainer[SourceCount]
    feed_rows: _containers.RepeatedCompositeFieldContainer[FeedRow]
    host_rows: _containers.RepeatedCompositeFieldContainer[HostRow]
    def __init__(self, pages: _Optional[int] = ..., hosts: _Optional[int] = ..., feeds: _Optional[int] = ..., queued: _Optional[int] = ..., queued_due: _Optional[int] = ..., oldest_due: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., pages_1h: _Optional[int] = ..., pages_24h: _Optional[int] = ..., sources: _Optional[_Iterable[_Union[SourceCount, _Mapping]]] = ..., feed_rows: _Optional[_Iterable[_Union[FeedRow, _Mapping]]] = ..., host_rows: _Optional[_Iterable[_Union[HostRow, _Mapping]]] = ...) -> None: ...

class NeuralDay(_message.Message):
    __slots__ = ("day", "answers", "people", "lookups", "lookups_with_sources", "input_tokens", "output_tokens", "cost_usd", "pages_read", "agent_tokens", "gpu_cost_usd", "charged_usd")
    DAY_FIELD_NUMBER: _ClassVar[int]
    ANSWERS_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_FIELD_NUMBER: _ClassVar[int]
    LOOKUPS_FIELD_NUMBER: _ClassVar[int]
    LOOKUPS_WITH_SOURCES_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    PAGES_READ_FIELD_NUMBER: _ClassVar[int]
    AGENT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    GPU_COST_USD_FIELD_NUMBER: _ClassVar[int]
    CHARGED_USD_FIELD_NUMBER: _ClassVar[int]
    day: str
    answers: int
    people: int
    lookups: int
    lookups_with_sources: int
    input_tokens: int
    output_tokens: int
    cost_usd: float
    pages_read: int
    agent_tokens: int
    gpu_cost_usd: float
    charged_usd: float
    def __init__(self, day: _Optional[str] = ..., answers: _Optional[int] = ..., people: _Optional[int] = ..., lookups: _Optional[int] = ..., lookups_with_sources: _Optional[int] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., cost_usd: _Optional[float] = ..., pages_read: _Optional[int] = ..., agent_tokens: _Optional[int] = ..., gpu_cost_usd: _Optional[float] = ..., charged_usd: _Optional[float] = ...) -> None: ...

class NeuralUsage(_message.Message):
    __slots__ = ("answers_30d", "people_30d", "lookups_30d", "lookups_with_sources_30d", "changed_30d", "lookup_ms_avg", "input_tokens_30d", "output_tokens_30d", "cost_usd_30d", "agent_runs_30d", "agent_tokens_30d", "thumbs_up_30d", "thumbs_down_30d", "gpu_cost_usd_30d", "gpu_cost_known", "charged_usd_30d")
    ANSWERS_30D_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_30D_FIELD_NUMBER: _ClassVar[int]
    LOOKUPS_30D_FIELD_NUMBER: _ClassVar[int]
    LOOKUPS_WITH_SOURCES_30D_FIELD_NUMBER: _ClassVar[int]
    CHANGED_30D_FIELD_NUMBER: _ClassVar[int]
    LOOKUP_MS_AVG_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_30D_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_30D_FIELD_NUMBER: _ClassVar[int]
    COST_USD_30D_FIELD_NUMBER: _ClassVar[int]
    AGENT_RUNS_30D_FIELD_NUMBER: _ClassVar[int]
    AGENT_TOKENS_30D_FIELD_NUMBER: _ClassVar[int]
    THUMBS_UP_30D_FIELD_NUMBER: _ClassVar[int]
    THUMBS_DOWN_30D_FIELD_NUMBER: _ClassVar[int]
    GPU_COST_USD_30D_FIELD_NUMBER: _ClassVar[int]
    GPU_COST_KNOWN_FIELD_NUMBER: _ClassVar[int]
    CHARGED_USD_30D_FIELD_NUMBER: _ClassVar[int]
    answers_30d: int
    people_30d: int
    lookups_30d: int
    lookups_with_sources_30d: int
    changed_30d: int
    lookup_ms_avg: int
    input_tokens_30d: int
    output_tokens_30d: int
    cost_usd_30d: float
    agent_runs_30d: int
    agent_tokens_30d: int
    thumbs_up_30d: int
    thumbs_down_30d: int
    gpu_cost_usd_30d: float
    gpu_cost_known: bool
    charged_usd_30d: float
    def __init__(self, answers_30d: _Optional[int] = ..., people_30d: _Optional[int] = ..., lookups_30d: _Optional[int] = ..., lookups_with_sources_30d: _Optional[int] = ..., changed_30d: _Optional[int] = ..., lookup_ms_avg: _Optional[int] = ..., input_tokens_30d: _Optional[int] = ..., output_tokens_30d: _Optional[int] = ..., cost_usd_30d: _Optional[float] = ..., agent_runs_30d: _Optional[int] = ..., agent_tokens_30d: _Optional[int] = ..., thumbs_up_30d: _Optional[int] = ..., thumbs_down_30d: _Optional[int] = ..., gpu_cost_usd_30d: _Optional[float] = ..., gpu_cost_known: bool = ..., charged_usd_30d: _Optional[float] = ...) -> None: ...

class GetNeuralRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetNeuralResponse(_message.Message):
    __slots__ = ("base_model", "server_up", "loaded", "neurons", "neuron_workspaces", "fields", "web", "usage", "days", "eval_series", "eval_versions")
    BASE_MODEL_FIELD_NUMBER: _ClassVar[int]
    SERVER_UP_FIELD_NUMBER: _ClassVar[int]
    LOADED_FIELD_NUMBER: _ClassVar[int]
    NEURONS_FIELD_NUMBER: _ClassVar[int]
    NEURON_WORKSPACES_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    WEB_FIELD_NUMBER: _ClassVar[int]
    USAGE_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    EVAL_SERIES_FIELD_NUMBER: _ClassVar[int]
    EVAL_VERSIONS_FIELD_NUMBER: _ClassVar[int]
    base_model: str
    server_up: bool
    loaded: _containers.RepeatedScalarFieldContainer[str]
    neurons: _containers.RepeatedCompositeFieldContainer[NeuronRow]
    neuron_workspaces: _containers.RepeatedCompositeFieldContainer[NeuronWorkspace]
    fields: _containers.RepeatedCompositeFieldContainer[FieldRow]
    web: WebIndex
    usage: NeuralUsage
    days: _containers.RepeatedCompositeFieldContainer[NeuralDay]
    eval_series: _containers.RepeatedCompositeFieldContainer[EvalSeries]
    eval_versions: _containers.RepeatedCompositeFieldContainer[EvalVersionMark]
    def __init__(self, base_model: _Optional[str] = ..., server_up: bool = ..., loaded: _Optional[_Iterable[str]] = ..., neurons: _Optional[_Iterable[_Union[NeuronRow, _Mapping]]] = ..., neuron_workspaces: _Optional[_Iterable[_Union[NeuronWorkspace, _Mapping]]] = ..., fields: _Optional[_Iterable[_Union[FieldRow, _Mapping]]] = ..., web: _Optional[_Union[WebIndex, _Mapping]] = ..., usage: _Optional[_Union[NeuralUsage, _Mapping]] = ..., days: _Optional[_Iterable[_Union[NeuralDay, _Mapping]]] = ..., eval_series: _Optional[_Iterable[_Union[EvalSeries, _Mapping]]] = ..., eval_versions: _Optional[_Iterable[_Union[EvalVersionMark, _Mapping]]] = ...) -> None: ...

class EvalRun(_message.Message):
    __slots__ = ("id", "suite", "subject", "model", "model_version", "trigger", "status", "created_at", "started_at", "finished_at", "cost_usd", "error", "harness_version", "dataset_manifest_sha", "tasks_done", "tasks_skipped", "requested_by")
    ID_FIELD_NUMBER: _ClassVar[int]
    SUITE_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    MODEL_VERSION_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    FINISHED_AT_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    HARNESS_VERSION_FIELD_NUMBER: _ClassVar[int]
    DATASET_MANIFEST_SHA_FIELD_NUMBER: _ClassVar[int]
    TASKS_DONE_FIELD_NUMBER: _ClassVar[int]
    TASKS_SKIPPED_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    id: str
    suite: str
    subject: str
    model: str
    model_version: str
    trigger: str
    status: str
    created_at: _timestamp_pb2.Timestamp
    started_at: _timestamp_pb2.Timestamp
    finished_at: _timestamp_pb2.Timestamp
    cost_usd: float
    error: str
    harness_version: str
    dataset_manifest_sha: str
    tasks_done: int
    tasks_skipped: int
    requested_by: str
    def __init__(self, id: _Optional[str] = ..., suite: _Optional[str] = ..., subject: _Optional[str] = ..., model: _Optional[str] = ..., model_version: _Optional[str] = ..., trigger: _Optional[str] = ..., status: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., finished_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., cost_usd: _Optional[float] = ..., error: _Optional[str] = ..., harness_version: _Optional[str] = ..., dataset_manifest_sha: _Optional[str] = ..., tasks_done: _Optional[int] = ..., tasks_skipped: _Optional[int] = ..., requested_by: _Optional[str] = ...) -> None: ...

class EvalResult(_message.Message):
    __slots__ = ("task", "metric", "value", "stderr", "n", "cost_usd", "served_by", "status", "note", "primary", "higher_is_better")
    class ServedByEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    TASK_FIELD_NUMBER: _ClassVar[int]
    METRIC_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    STDERR_FIELD_NUMBER: _ClassVar[int]
    N_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    SERVED_BY_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    PRIMARY_FIELD_NUMBER: _ClassVar[int]
    HIGHER_IS_BETTER_FIELD_NUMBER: _ClassVar[int]
    task: str
    metric: str
    value: float
    stderr: float
    n: int
    cost_usd: float
    served_by: _containers.ScalarMap[str, int]
    status: str
    note: str
    primary: bool
    higher_is_better: bool
    def __init__(self, task: _Optional[str] = ..., metric: _Optional[str] = ..., value: _Optional[float] = ..., stderr: _Optional[float] = ..., n: _Optional[int] = ..., cost_usd: _Optional[float] = ..., served_by: _Optional[_Mapping[str, int]] = ..., status: _Optional[str] = ..., note: _Optional[str] = ..., primary: bool = ..., higher_is_better: bool = ...) -> None: ...

class EvalPoint(_message.Message):
    __slots__ = ("run_id", "at", "value", "stderr", "model_version")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    STDERR_FIELD_NUMBER: _ClassVar[int]
    MODEL_VERSION_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    at: _timestamp_pb2.Timestamp
    value: float
    stderr: float
    model_version: str
    def __init__(self, run_id: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., value: _Optional[float] = ..., stderr: _Optional[float] = ..., model_version: _Optional[str] = ...) -> None: ...

class EvalSeries(_message.Message):
    __slots__ = ("task", "metric", "higher_is_better", "points")
    TASK_FIELD_NUMBER: _ClassVar[int]
    METRIC_FIELD_NUMBER: _ClassVar[int]
    HIGHER_IS_BETTER_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    task: str
    metric: str
    higher_is_better: bool
    points: _containers.RepeatedCompositeFieldContainer[EvalPoint]
    def __init__(self, task: _Optional[str] = ..., metric: _Optional[str] = ..., higher_is_better: bool = ..., points: _Optional[_Iterable[_Union[EvalPoint, _Mapping]]] = ...) -> None: ...

class EvalVersionMark(_message.Message):
    __slots__ = ("run_id", "at", "model_version")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    MODEL_VERSION_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    at: _timestamp_pb2.Timestamp
    model_version: str
    def __init__(self, run_id: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., model_version: _Optional[str] = ...) -> None: ...

class ListEvalRunsRequest(_message.Message):
    __slots__ = ("suite", "limit")
    SUITE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    suite: str
    limit: int
    def __init__(self, suite: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListEvalRunsResponse(_message.Message):
    __slots__ = ("runs",)
    RUNS_FIELD_NUMBER: _ClassVar[int]
    runs: _containers.RepeatedCompositeFieldContainer[EvalRun]
    def __init__(self, runs: _Optional[_Iterable[_Union[EvalRun, _Mapping]]] = ...) -> None: ...

class GetEvalRunRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetEvalRunResponse(_message.Message):
    __slots__ = ("run", "results")
    RUN_FIELD_NUMBER: _ClassVar[int]
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    run: EvalRun
    results: _containers.RepeatedCompositeFieldContainer[EvalResult]
    def __init__(self, run: _Optional[_Union[EvalRun, _Mapping]] = ..., results: _Optional[_Iterable[_Union[EvalResult, _Mapping]]] = ...) -> None: ...

class GetEvalSeriesRequest(_message.Message):
    __slots__ = ("suite", "model", "tasks", "days")
    SUITE_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    suite: str
    model: str
    tasks: _containers.RepeatedScalarFieldContainer[str]
    days: int
    def __init__(self, suite: _Optional[str] = ..., model: _Optional[str] = ..., tasks: _Optional[_Iterable[str]] = ..., days: _Optional[int] = ...) -> None: ...

class GetEvalSeriesResponse(_message.Message):
    __slots__ = ("series", "versions")
    SERIES_FIELD_NUMBER: _ClassVar[int]
    VERSIONS_FIELD_NUMBER: _ClassVar[int]
    series: _containers.RepeatedCompositeFieldContainer[EvalSeries]
    versions: _containers.RepeatedCompositeFieldContainer[EvalVersionMark]
    def __init__(self, series: _Optional[_Iterable[_Union[EvalSeries, _Mapping]]] = ..., versions: _Optional[_Iterable[_Union[EvalVersionMark, _Mapping]]] = ...) -> None: ...

class StartEvalRunRequest(_message.Message):
    __slots__ = ("suite",)
    SUITE_FIELD_NUMBER: _ClassVar[int]
    suite: str
    def __init__(self, suite: _Optional[str] = ...) -> None: ...

class StartEvalRunResponse(_message.Message):
    __slots__ = ("run",)
    RUN_FIELD_NUMBER: _ClassVar[int]
    run: EvalRun
    def __init__(self, run: _Optional[_Union[EvalRun, _Mapping]] = ...) -> None: ...

class SetWorkspacePlanRequest(_message.Message):
    __slots__ = ("workspace_id", "plan")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    PLAN_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    plan: str
    def __init__(self, workspace_id: _Optional[str] = ..., plan: _Optional[str] = ...) -> None: ...

class SetWorkspacePlanResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetWorkspaceAddonRequest(_message.Message):
    __slots__ = ("workspace_id", "addon", "on")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ADDON_FIELD_NUMBER: _ClassVar[int]
    ON_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    addon: str
    on: bool
    def __init__(self, workspace_id: _Optional[str] = ..., addon: _Optional[str] = ..., on: bool = ...) -> None: ...

class SetWorkspaceAddonResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SuspendWorkspaceRequest(_message.Message):
    __slots__ = ("workspace_id", "suspended", "reason")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SUSPENDED_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    suspended: bool
    reason: str
    def __init__(self, workspace_id: _Optional[str] = ..., suspended: bool = ..., reason: _Optional[str] = ...) -> None: ...

class SuspendWorkspaceResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SuspendUserRequest(_message.Message):
    __slots__ = ("user_id", "suspended", "reason")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    SUSPENDED_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    suspended: bool
    reason: str
    def __init__(self, user_id: _Optional[str] = ..., suspended: bool = ..., reason: _Optional[str] = ...) -> None: ...

class SuspendUserResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetWorkspaceNoChargeRequest(_message.Message):
    __slots__ = ("workspace_id", "no_charge", "reason")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NO_CHARGE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    no_charge: bool
    reason: str
    def __init__(self, workspace_id: _Optional[str] = ..., no_charge: bool = ..., reason: _Optional[str] = ...) -> None: ...

class SetWorkspaceNoChargeResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GiveAgentTimeRequest(_message.Message):
    __slots__ = ("workspace_id", "cents", "note")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CENTS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    cents: int
    note: str
    def __init__(self, workspace_id: _Optional[str] = ..., cents: _Optional[int] = ..., note: _Optional[str] = ...) -> None: ...

class GiveAgentTimeResponse(_message.Message):
    __slots__ = ("agent_time",)
    AGENT_TIME_FIELD_NUMBER: _ClassVar[int]
    agent_time: WorkspaceAgentTime
    def __init__(self, agent_time: _Optional[_Union[WorkspaceAgentTime, _Mapping]] = ...) -> None: ...

class SetWorkspaceMarkupRequest(_message.Message):
    __slots__ = ("workspace_id", "markup", "effective_from", "reason")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    MARKUP_FIELD_NUMBER: _ClassVar[int]
    EFFECTIVE_FROM_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    markup: float
    effective_from: _timestamp_pb2.Timestamp
    reason: str
    def __init__(self, workspace_id: _Optional[str] = ..., markup: _Optional[float] = ..., effective_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., reason: _Optional[str] = ...) -> None: ...

class SetWorkspaceMarkupResponse(_message.Message):
    __slots__ = ("markup_history", "markup")
    MARKUP_HISTORY_FIELD_NUMBER: _ClassVar[int]
    MARKUP_FIELD_NUMBER: _ClassVar[int]
    markup_history: _containers.RepeatedCompositeFieldContainer[MarkupChange]
    markup: float
    def __init__(self, markup_history: _Optional[_Iterable[_Union[MarkupChange, _Mapping]]] = ..., markup: _Optional[float] = ...) -> None: ...

class SetWorkspaceClaude5CapRequest(_message.Message):
    __slots__ = ("workspace_id", "capped", "cap_cents", "reason")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CAPPED_FIELD_NUMBER: _ClassVar[int]
    CAP_CENTS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    capped: bool
    cap_cents: int
    reason: str
    def __init__(self, workspace_id: _Optional[str] = ..., capped: bool = ..., cap_cents: _Optional[int] = ..., reason: _Optional[str] = ...) -> None: ...

class SetWorkspaceClaude5CapResponse(_message.Message):
    __slots__ = ("claude5",)
    CLAUDE5_FIELD_NUMBER: _ClassVar[int]
    claude5: Claude5Spend
    def __init__(self, claude5: _Optional[_Union[Claude5Spend, _Mapping]] = ...) -> None: ...

class CreateWorkspaceRequest(_message.Message):
    __slots__ = ("name", "slug", "plan", "no_charge", "agent_time_cents")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    PLAN_FIELD_NUMBER: _ClassVar[int]
    NO_CHARGE_FIELD_NUMBER: _ClassVar[int]
    AGENT_TIME_CENTS_FIELD_NUMBER: _ClassVar[int]
    name: str
    slug: str
    plan: str
    no_charge: bool
    agent_time_cents: int
    def __init__(self, name: _Optional[str] = ..., slug: _Optional[str] = ..., plan: _Optional[str] = ..., no_charge: bool = ..., agent_time_cents: _Optional[int] = ...) -> None: ...

class CreateWorkspaceResponse(_message.Message):
    __slots__ = ("workspace",)
    WORKSPACE_FIELD_NUMBER: _ClassVar[int]
    workspace: WorkspaceRow
    def __init__(self, workspace: _Optional[_Union[WorkspaceRow, _Mapping]] = ...) -> None: ...

class GetBenchmarksRequest(_message.Message):
    __slots__ = ("days", "workspace_id")
    DAYS_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    days: int
    workspace_id: str
    def __init__(self, days: _Optional[int] = ..., workspace_id: _Optional[str] = ...) -> None: ...

class BenchmarkGroup(_message.Message):
    __slots__ = ("key", "name", "method", "tasks", "finished", "not_finished", "cancelled", "open", "first_try", "success_rate", "first_try_rate", "timed", "duration_median_s", "duration_p90_s", "cost_recorded", "model_usd", "sandbox_usd", "warm_usd", "cost_usd", "priced_usd", "billed_usd", "margin_usd", "cost_median_usd", "cost_p90_usd", "billed_median_usd", "billed_p90_usd")
    KEY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    METHOD_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    FINISHED_FIELD_NUMBER: _ClassVar[int]
    NOT_FINISHED_FIELD_NUMBER: _ClassVar[int]
    CANCELLED_FIELD_NUMBER: _ClassVar[int]
    OPEN_FIELD_NUMBER: _ClassVar[int]
    FIRST_TRY_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_RATE_FIELD_NUMBER: _ClassVar[int]
    FIRST_TRY_RATE_FIELD_NUMBER: _ClassVar[int]
    TIMED_FIELD_NUMBER: _ClassVar[int]
    DURATION_MEDIAN_S_FIELD_NUMBER: _ClassVar[int]
    DURATION_P90_S_FIELD_NUMBER: _ClassVar[int]
    COST_RECORDED_FIELD_NUMBER: _ClassVar[int]
    MODEL_USD_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_USD_FIELD_NUMBER: _ClassVar[int]
    WARM_USD_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    PRICED_USD_FIELD_NUMBER: _ClassVar[int]
    BILLED_USD_FIELD_NUMBER: _ClassVar[int]
    MARGIN_USD_FIELD_NUMBER: _ClassVar[int]
    COST_MEDIAN_USD_FIELD_NUMBER: _ClassVar[int]
    COST_P90_USD_FIELD_NUMBER: _ClassVar[int]
    BILLED_MEDIAN_USD_FIELD_NUMBER: _ClassVar[int]
    BILLED_P90_USD_FIELD_NUMBER: _ClassVar[int]
    key: str
    name: str
    method: str
    tasks: int
    finished: int
    not_finished: int
    cancelled: int
    open: int
    first_try: int
    success_rate: float
    first_try_rate: float
    timed: int
    duration_median_s: float
    duration_p90_s: float
    cost_recorded: bool
    model_usd: float
    sandbox_usd: float
    warm_usd: float
    cost_usd: float
    priced_usd: float
    billed_usd: float
    margin_usd: float
    cost_median_usd: float
    cost_p90_usd: float
    billed_median_usd: float
    billed_p90_usd: float
    def __init__(self, key: _Optional[str] = ..., name: _Optional[str] = ..., method: _Optional[str] = ..., tasks: _Optional[int] = ..., finished: _Optional[int] = ..., not_finished: _Optional[int] = ..., cancelled: _Optional[int] = ..., open: _Optional[int] = ..., first_try: _Optional[int] = ..., success_rate: _Optional[float] = ..., first_try_rate: _Optional[float] = ..., timed: _Optional[int] = ..., duration_median_s: _Optional[float] = ..., duration_p90_s: _Optional[float] = ..., cost_recorded: bool = ..., model_usd: _Optional[float] = ..., sandbox_usd: _Optional[float] = ..., warm_usd: _Optional[float] = ..., cost_usd: _Optional[float] = ..., priced_usd: _Optional[float] = ..., billed_usd: _Optional[float] = ..., margin_usd: _Optional[float] = ..., cost_median_usd: _Optional[float] = ..., cost_p90_usd: _Optional[float] = ..., billed_median_usd: _Optional[float] = ..., billed_p90_usd: _Optional[float] = ...) -> None: ...

class BenchmarkStage(_message.Message):
    __slots__ = ("key", "tasks", "median_s", "p90_s", "recorded_from")
    KEY_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    MEDIAN_S_FIELD_NUMBER: _ClassVar[int]
    P90_S_FIELD_NUMBER: _ClassVar[int]
    RECORDED_FROM_FIELD_NUMBER: _ClassVar[int]
    key: str
    tasks: int
    median_s: float
    p90_s: float
    recorded_from: _timestamp_pb2.Timestamp
    def __init__(self, key: _Optional[str] = ..., tasks: _Optional[int] = ..., median_s: _Optional[float] = ..., p90_s: _Optional[float] = ..., recorded_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class BenchmarkLine(_message.Message):
    __slots__ = ("key", "usd", "recorded", "estimate", "count", "hours", "recorded_from")
    KEY_FIELD_NUMBER: _ClassVar[int]
    USD_FIELD_NUMBER: _ClassVar[int]
    RECORDED_FIELD_NUMBER: _ClassVar[int]
    ESTIMATE_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    HOURS_FIELD_NUMBER: _ClassVar[int]
    RECORDED_FROM_FIELD_NUMBER: _ClassVar[int]
    key: str
    usd: float
    recorded: bool
    estimate: bool
    count: int
    hours: float
    recorded_from: _timestamp_pb2.Timestamp
    def __init__(self, key: _Optional[str] = ..., usd: _Optional[float] = ..., recorded: bool = ..., estimate: bool = ..., count: _Optional[int] = ..., hours: _Optional[float] = ..., recorded_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class BenchmarkMethod(_message.Message):
    __slots__ = ("method", "to")
    METHOD_FIELD_NUMBER: _ClassVar[int]
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    method: str
    to: _timestamp_pb2.Timestamp
    def __init__(self, method: _Optional[str] = ..., to: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., **kwargs) -> None: ...

class BenchmarkSource(_message.Message):
    __slots__ = ("agent", "source", "used_for", "calls", "input_tokens", "output_tokens", "cost_usd")
    AGENT_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    USED_FOR_FIELD_NUMBER: _ClassVar[int]
    CALLS_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    agent: str
    source: str
    used_for: str
    calls: int
    input_tokens: int
    output_tokens: int
    cost_usd: float
    def __init__(self, agent: _Optional[str] = ..., source: _Optional[str] = ..., used_for: _Optional[str] = ..., calls: _Optional[int] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., cost_usd: _Optional[float] = ...) -> None: ...

class GetBenchmarksResponse(_message.Message):
    __slots__ = ("to", "total", "days", "sizes", "workspaces", "stages", "platform", "methods", "runs_from", "tasks_from", "cost_from", "stages_from", "warm_from", "checks_from", "sandbox_hour_usd", "charged_usd", "charged_months", "sources")
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    SIZES_FIELD_NUMBER: _ClassVar[int]
    WORKSPACES_FIELD_NUMBER: _ClassVar[int]
    STAGES_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    METHODS_FIELD_NUMBER: _ClassVar[int]
    RUNS_FROM_FIELD_NUMBER: _ClassVar[int]
    TASKS_FROM_FIELD_NUMBER: _ClassVar[int]
    COST_FROM_FIELD_NUMBER: _ClassVar[int]
    STAGES_FROM_FIELD_NUMBER: _ClassVar[int]
    WARM_FROM_FIELD_NUMBER: _ClassVar[int]
    CHECKS_FROM_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_HOUR_USD_FIELD_NUMBER: _ClassVar[int]
    CHARGED_USD_FIELD_NUMBER: _ClassVar[int]
    CHARGED_MONTHS_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    to: _timestamp_pb2.Timestamp
    total: BenchmarkGroup
    days: _containers.RepeatedCompositeFieldContainer[BenchmarkGroup]
    sizes: _containers.RepeatedCompositeFieldContainer[BenchmarkGroup]
    workspaces: _containers.RepeatedCompositeFieldContainer[BenchmarkGroup]
    stages: _containers.RepeatedCompositeFieldContainer[BenchmarkStage]
    platform: _containers.RepeatedCompositeFieldContainer[BenchmarkLine]
    methods: _containers.RepeatedCompositeFieldContainer[BenchmarkMethod]
    runs_from: _timestamp_pb2.Timestamp
    tasks_from: _timestamp_pb2.Timestamp
    cost_from: _timestamp_pb2.Timestamp
    stages_from: _timestamp_pb2.Timestamp
    warm_from: _timestamp_pb2.Timestamp
    checks_from: _timestamp_pb2.Timestamp
    sandbox_hour_usd: float
    charged_usd: float
    charged_months: _containers.RepeatedScalarFieldContainer[str]
    sources: _containers.RepeatedCompositeFieldContainer[BenchmarkSource]
    def __init__(self, to: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., total: _Optional[_Union[BenchmarkGroup, _Mapping]] = ..., days: _Optional[_Iterable[_Union[BenchmarkGroup, _Mapping]]] = ..., sizes: _Optional[_Iterable[_Union[BenchmarkGroup, _Mapping]]] = ..., workspaces: _Optional[_Iterable[_Union[BenchmarkGroup, _Mapping]]] = ..., stages: _Optional[_Iterable[_Union[BenchmarkStage, _Mapping]]] = ..., platform: _Optional[_Iterable[_Union[BenchmarkLine, _Mapping]]] = ..., methods: _Optional[_Iterable[_Union[BenchmarkMethod, _Mapping]]] = ..., runs_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., tasks_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., cost_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., stages_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., warm_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., checks_from: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., sandbox_hour_usd: _Optional[float] = ..., charged_usd: _Optional[float] = ..., charged_months: _Optional[_Iterable[str]] = ..., sources: _Optional[_Iterable[_Union[BenchmarkSource, _Mapping]]] = ..., **kwargs) -> None: ...

class HeadToHeadEntry(_message.Message):
    __slots__ = ("contestant", "score", "correct", "verdict", "duration_ms", "input_tokens", "output_tokens", "cost_usd", "sources", "answer", "error", "run_id")
    CONTESTANT_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    CORRECT_FIELD_NUMBER: _ClassVar[int]
    VERDICT_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    ANSWER_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    contestant: str
    score: float
    correct: bool
    verdict: str
    duration_ms: int
    input_tokens: int
    output_tokens: int
    cost_usd: float
    sources: _containers.RepeatedCompositeFieldContainer[BenchmarkSource]
    answer: str
    error: str
    run_id: str
    def __init__(self, contestant: _Optional[str] = ..., score: _Optional[float] = ..., correct: bool = ..., verdict: _Optional[str] = ..., duration_ms: _Optional[int] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., cost_usd: _Optional[float] = ..., sources: _Optional[_Iterable[_Union[BenchmarkSource, _Mapping]]] = ..., answer: _Optional[str] = ..., error: _Optional[str] = ..., run_id: _Optional[str] = ...) -> None: ...

class HeadToHeadTask(_message.Message):
    __slots__ = ("id", "size", "kind", "title", "prompt", "entries")
    ID_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    id: str
    size: str
    kind: str
    title: str
    prompt: str
    entries: _containers.RepeatedCompositeFieldContainer[HeadToHeadEntry]
    def __init__(self, id: _Optional[str] = ..., size: _Optional[str] = ..., kind: _Optional[str] = ..., title: _Optional[str] = ..., prompt: _Optional[str] = ..., entries: _Optional[_Iterable[_Union[HeadToHeadEntry, _Mapping]]] = ...) -> None: ...

class HeadToHeadTotal(_message.Message):
    __slots__ = ("contestant", "tasks", "correct", "mean_score", "duration_ms", "input_tokens", "output_tokens", "cost_usd")
    CONTESTANT_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    CORRECT_FIELD_NUMBER: _ClassVar[int]
    MEAN_SCORE_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    contestant: str
    tasks: int
    correct: int
    mean_score: float
    duration_ms: int
    input_tokens: int
    output_tokens: int
    cost_usd: float
    def __init__(self, contestant: _Optional[str] = ..., tasks: _Optional[int] = ..., correct: _Optional[int] = ..., mean_score: _Optional[float] = ..., duration_ms: _Optional[int] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., cost_usd: _Optional[float] = ...) -> None: ...

class HeadToHeadRun(_message.Message):
    __slots__ = ("id", "started_at", "finished_at", "state", "trigger", "error", "contestants", "tasks", "totals")
    ID_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    FINISHED_AT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    TRIGGER_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    CONTESTANTS_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    TOTALS_FIELD_NUMBER: _ClassVar[int]
    id: str
    started_at: _timestamp_pb2.Timestamp
    finished_at: _timestamp_pb2.Timestamp
    state: str
    trigger: str
    error: str
    contestants: _containers.RepeatedScalarFieldContainer[str]
    tasks: _containers.RepeatedCompositeFieldContainer[HeadToHeadTask]
    totals: _containers.RepeatedCompositeFieldContainer[HeadToHeadTotal]
    def __init__(self, id: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., finished_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., state: _Optional[str] = ..., trigger: _Optional[str] = ..., error: _Optional[str] = ..., contestants: _Optional[_Iterable[str]] = ..., tasks: _Optional[_Iterable[_Union[HeadToHeadTask, _Mapping]]] = ..., totals: _Optional[_Iterable[_Union[HeadToHeadTotal, _Mapping]]] = ...) -> None: ...

class ListHeadToHeadRunsRequest(_message.Message):
    __slots__ = ("limit",)
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    limit: int
    def __init__(self, limit: _Optional[int] = ...) -> None: ...

class ListHeadToHeadRunsResponse(_message.Message):
    __slots__ = ("runs", "totals")
    RUNS_FIELD_NUMBER: _ClassVar[int]
    TOTALS_FIELD_NUMBER: _ClassVar[int]
    runs: _containers.RepeatedCompositeFieldContainer[HeadToHeadRun]
    totals: _containers.RepeatedCompositeFieldContainer[HeadToHeadTotal]
    def __init__(self, runs: _Optional[_Iterable[_Union[HeadToHeadRun, _Mapping]]] = ..., totals: _Optional[_Iterable[_Union[HeadToHeadTotal, _Mapping]]] = ...) -> None: ...

class GetHeadToHeadRunRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetHeadToHeadRunResponse(_message.Message):
    __slots__ = ("run",)
    RUN_FIELD_NUMBER: _ClassVar[int]
    run: HeadToHeadRun
    def __init__(self, run: _Optional[_Union[HeadToHeadRun, _Mapping]] = ...) -> None: ...

class StartHeadToHeadRunRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartHeadToHeadRunResponse(_message.Message):
    __slots__ = ("run",)
    RUN_FIELD_NUMBER: _ClassVar[int]
    run: HeadToHeadRun
    def __init__(self, run: _Optional[_Union[HeadToHeadRun, _Mapping]] = ...) -> None: ...

class GetWorkspacePerformanceRequest(_message.Message):
    __slots__ = ("time_zone",)
    TIME_ZONE_FIELD_NUMBER: _ClassVar[int]
    time_zone: str
    def __init__(self, time_zone: _Optional[str] = ...) -> None: ...

class PerformanceWindow(_message.Message):
    __slots__ = ("to", "people_active", "tasks", "tasks_finished", "tasks_finished_one_run", "tasks_failed", "tasks_waiting", "tasks_under_minute", "runs", "runs_failed", "first_reply_median_s", "first_reply_p90_s", "first_reply_runs", "first_reply_asked_runs", "start_to_live_median_s", "start_to_live_runs", "pr_to_green_median_s", "pr_to_green_runs", "merged_to_live_median_s", "merged_to_live_runs", "approval_wait_median_s", "approvals_decided", "spend_usd", "failed_spend_usd", "bar_tasks", "bar_open", "bar_first_try", "bar_under_minute", "bar_met", "seen_median_s", "seen_p90_s", "seen_tasks", "bar_misses")
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    TASKS_FINISHED_FIELD_NUMBER: _ClassVar[int]
    TASKS_FINISHED_ONE_RUN_FIELD_NUMBER: _ClassVar[int]
    TASKS_FAILED_FIELD_NUMBER: _ClassVar[int]
    TASKS_WAITING_FIELD_NUMBER: _ClassVar[int]
    TASKS_UNDER_MINUTE_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    RUNS_FAILED_FIELD_NUMBER: _ClassVar[int]
    FIRST_REPLY_MEDIAN_S_FIELD_NUMBER: _ClassVar[int]
    FIRST_REPLY_P90_S_FIELD_NUMBER: _ClassVar[int]
    FIRST_REPLY_RUNS_FIELD_NUMBER: _ClassVar[int]
    FIRST_REPLY_ASKED_RUNS_FIELD_NUMBER: _ClassVar[int]
    START_TO_LIVE_MEDIAN_S_FIELD_NUMBER: _ClassVar[int]
    START_TO_LIVE_RUNS_FIELD_NUMBER: _ClassVar[int]
    PR_TO_GREEN_MEDIAN_S_FIELD_NUMBER: _ClassVar[int]
    PR_TO_GREEN_RUNS_FIELD_NUMBER: _ClassVar[int]
    MERGED_TO_LIVE_MEDIAN_S_FIELD_NUMBER: _ClassVar[int]
    MERGED_TO_LIVE_RUNS_FIELD_NUMBER: _ClassVar[int]
    APPROVAL_WAIT_MEDIAN_S_FIELD_NUMBER: _ClassVar[int]
    APPROVALS_DECIDED_FIELD_NUMBER: _ClassVar[int]
    SPEND_USD_FIELD_NUMBER: _ClassVar[int]
    FAILED_SPEND_USD_FIELD_NUMBER: _ClassVar[int]
    BAR_TASKS_FIELD_NUMBER: _ClassVar[int]
    BAR_OPEN_FIELD_NUMBER: _ClassVar[int]
    BAR_FIRST_TRY_FIELD_NUMBER: _ClassVar[int]
    BAR_UNDER_MINUTE_FIELD_NUMBER: _ClassVar[int]
    BAR_MET_FIELD_NUMBER: _ClassVar[int]
    SEEN_MEDIAN_S_FIELD_NUMBER: _ClassVar[int]
    SEEN_P90_S_FIELD_NUMBER: _ClassVar[int]
    SEEN_TASKS_FIELD_NUMBER: _ClassVar[int]
    BAR_MISSES_FIELD_NUMBER: _ClassVar[int]
    to: _timestamp_pb2.Timestamp
    people_active: int
    tasks: int
    tasks_finished: int
    tasks_finished_one_run: int
    tasks_failed: int
    tasks_waiting: int
    tasks_under_minute: int
    runs: int
    runs_failed: int
    first_reply_median_s: float
    first_reply_p90_s: float
    first_reply_runs: int
    first_reply_asked_runs: int
    start_to_live_median_s: float
    start_to_live_runs: int
    pr_to_green_median_s: float
    pr_to_green_runs: int
    merged_to_live_median_s: float
    merged_to_live_runs: int
    approval_wait_median_s: float
    approvals_decided: int
    spend_usd: float
    failed_spend_usd: float
    bar_tasks: int
    bar_open: int
    bar_first_try: int
    bar_under_minute: int
    bar_met: int
    seen_median_s: float
    seen_p90_s: float
    seen_tasks: int
    bar_misses: _containers.RepeatedCompositeFieldContainer[BarMiss]
    def __init__(self, to: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., people_active: _Optional[int] = ..., tasks: _Optional[int] = ..., tasks_finished: _Optional[int] = ..., tasks_finished_one_run: _Optional[int] = ..., tasks_failed: _Optional[int] = ..., tasks_waiting: _Optional[int] = ..., tasks_under_minute: _Optional[int] = ..., runs: _Optional[int] = ..., runs_failed: _Optional[int] = ..., first_reply_median_s: _Optional[float] = ..., first_reply_p90_s: _Optional[float] = ..., first_reply_runs: _Optional[int] = ..., first_reply_asked_runs: _Optional[int] = ..., start_to_live_median_s: _Optional[float] = ..., start_to_live_runs: _Optional[int] = ..., pr_to_green_median_s: _Optional[float] = ..., pr_to_green_runs: _Optional[int] = ..., merged_to_live_median_s: _Optional[float] = ..., merged_to_live_runs: _Optional[int] = ..., approval_wait_median_s: _Optional[float] = ..., approvals_decided: _Optional[int] = ..., spend_usd: _Optional[float] = ..., failed_spend_usd: _Optional[float] = ..., bar_tasks: _Optional[int] = ..., bar_open: _Optional[int] = ..., bar_first_try: _Optional[int] = ..., bar_under_minute: _Optional[int] = ..., bar_met: _Optional[int] = ..., seen_median_s: _Optional[float] = ..., seen_p90_s: _Optional[float] = ..., seen_tasks: _Optional[int] = ..., bar_misses: _Optional[_Iterable[_Union[BarMiss, _Mapping]]] = ..., **kwargs) -> None: ...

class BarMiss(_message.Message):
    __slots__ = ("cause", "owner", "tasks", "examples")
    CAUSE_FIELD_NUMBER: _ClassVar[int]
    OWNER_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    EXAMPLES_FIELD_NUMBER: _ClassVar[int]
    cause: str
    owner: str
    tasks: int
    examples: _containers.RepeatedCompositeFieldContainer[BarTask]
    def __init__(self, cause: _Optional[str] = ..., owner: _Optional[str] = ..., tasks: _Optional[int] = ..., examples: _Optional[_Iterable[_Union[BarTask, _Mapping]]] = ...) -> None: ...

class BarTask(_message.Message):
    __slots__ = ("ask_run_id", "workspace_id", "workspace_slug", "channel_id", "thread_root_id", "asked_at", "seen_s")
    ASK_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_SLUG_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    ASKED_AT_FIELD_NUMBER: _ClassVar[int]
    SEEN_S_FIELD_NUMBER: _ClassVar[int]
    ask_run_id: str
    workspace_id: str
    workspace_slug: str
    channel_id: str
    thread_root_id: str
    asked_at: _timestamp_pb2.Timestamp
    seen_s: float
    def __init__(self, ask_run_id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., workspace_slug: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., asked_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., seen_s: _Optional[float] = ...) -> None: ...

class WorkspacePerformance(_message.Message):
    __slots__ = ("workspace_id", "slug", "name", "kind", "plan", "today", "week", "month")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    PLAN_FIELD_NUMBER: _ClassVar[int]
    TODAY_FIELD_NUMBER: _ClassVar[int]
    WEEK_FIELD_NUMBER: _ClassVar[int]
    MONTH_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    name: str
    kind: str
    plan: str
    today: PerformanceWindow
    week: PerformanceWindow
    month: PerformanceWindow
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., name: _Optional[str] = ..., kind: _Optional[str] = ..., plan: _Optional[str] = ..., today: _Optional[_Union[PerformanceWindow, _Mapping]] = ..., week: _Optional[_Union[PerformanceWindow, _Mapping]] = ..., month: _Optional[_Union[PerformanceWindow, _Mapping]] = ...) -> None: ...

class GetWorkspacePerformanceResponse(_message.Message):
    __slots__ = ("workspaces", "totals", "time_zone", "as_of")
    WORKSPACES_FIELD_NUMBER: _ClassVar[int]
    TOTALS_FIELD_NUMBER: _ClassVar[int]
    TIME_ZONE_FIELD_NUMBER: _ClassVar[int]
    AS_OF_FIELD_NUMBER: _ClassVar[int]
    workspaces: _containers.RepeatedCompositeFieldContainer[WorkspacePerformance]
    totals: WorkspacePerformance
    time_zone: str
    as_of: _timestamp_pb2.Timestamp
    def __init__(self, workspaces: _Optional[_Iterable[_Union[WorkspacePerformance, _Mapping]]] = ..., totals: _Optional[_Union[WorkspacePerformance, _Mapping]] = ..., time_zone: _Optional[str] = ..., as_of: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetRadarRequest(_message.Message):
    __slots__ = ("segments", "window_days", "refresh")
    SEGMENTS_FIELD_NUMBER: _ClassVar[int]
    WINDOW_DAYS_FIELD_NUMBER: _ClassVar[int]
    REFRESH_FIELD_NUMBER: _ClassVar[int]
    segments: _containers.RepeatedScalarFieldContainer[str]
    window_days: int
    refresh: bool
    def __init__(self, segments: _Optional[_Iterable[str]] = ..., window_days: _Optional[int] = ..., refresh: bool = ...) -> None: ...

class RadarModelTokens(_message.Message):
    __slots__ = ("model", "input_tokens", "output_tokens", "cache_read_tokens", "cache_write_tokens", "cost_usd")
    MODEL_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    CACHE_READ_TOKENS_FIELD_NUMBER: _ClassVar[int]
    CACHE_WRITE_TOKENS_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    model: str
    input_tokens: int
    output_tokens: int
    cache_read_tokens: int
    cache_write_tokens: int
    cost_usd: float
    def __init__(self, model: _Optional[str] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., cache_read_tokens: _Optional[int] = ..., cache_write_tokens: _Optional[int] = ..., cost_usd: _Optional[float] = ...) -> None: ...

class RadarRow(_message.Message):
    __slots__ = ("workspace_id", "slug", "name", "kind", "plan", "segment", "segment_source", "owner_email", "runs", "completed_runs", "failed_runs", "tasks", "success_rate", "runs_per_task", "cost_usd", "charge_usd", "margin_usd", "margin_pct", "input_tokens", "output_tokens", "cache_read_tokens", "cache_write_tokens", "models", "cost_per_completed_run_usd", "sunk_cost_usd", "prepaid", "credit_balance_usd", "burn_per_day_usd", "runway_days", "last_run_at", "prior_cost_usd", "estimated_runs", "flags", "neural_input_tokens", "neural_output_tokens", "neural_cost_usd", "neural_charge_usd", "neural_gpu_share_usd", "router_asks", "router_frontier_asks", "router_frontier_tokens")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    PLAN_FIELD_NUMBER: _ClassVar[int]
    SEGMENT_FIELD_NUMBER: _ClassVar[int]
    SEGMENT_SOURCE_FIELD_NUMBER: _ClassVar[int]
    OWNER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_RUNS_FIELD_NUMBER: _ClassVar[int]
    FAILED_RUNS_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_RATE_FIELD_NUMBER: _ClassVar[int]
    RUNS_PER_TASK_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    CHARGE_USD_FIELD_NUMBER: _ClassVar[int]
    MARGIN_USD_FIELD_NUMBER: _ClassVar[int]
    MARGIN_PCT_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    CACHE_READ_TOKENS_FIELD_NUMBER: _ClassVar[int]
    CACHE_WRITE_TOKENS_FIELD_NUMBER: _ClassVar[int]
    MODELS_FIELD_NUMBER: _ClassVar[int]
    COST_PER_COMPLETED_RUN_USD_FIELD_NUMBER: _ClassVar[int]
    SUNK_COST_USD_FIELD_NUMBER: _ClassVar[int]
    PREPAID_FIELD_NUMBER: _ClassVar[int]
    CREDIT_BALANCE_USD_FIELD_NUMBER: _ClassVar[int]
    BURN_PER_DAY_USD_FIELD_NUMBER: _ClassVar[int]
    RUNWAY_DAYS_FIELD_NUMBER: _ClassVar[int]
    LAST_RUN_AT_FIELD_NUMBER: _ClassVar[int]
    PRIOR_COST_USD_FIELD_NUMBER: _ClassVar[int]
    ESTIMATED_RUNS_FIELD_NUMBER: _ClassVar[int]
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    NEURAL_INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    NEURAL_OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    NEURAL_COST_USD_FIELD_NUMBER: _ClassVar[int]
    NEURAL_CHARGE_USD_FIELD_NUMBER: _ClassVar[int]
    NEURAL_GPU_SHARE_USD_FIELD_NUMBER: _ClassVar[int]
    ROUTER_ASKS_FIELD_NUMBER: _ClassVar[int]
    ROUTER_FRONTIER_ASKS_FIELD_NUMBER: _ClassVar[int]
    ROUTER_FRONTIER_TOKENS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    name: str
    kind: str
    plan: str
    segment: str
    segment_source: str
    owner_email: str
    runs: int
    completed_runs: int
    failed_runs: int
    tasks: int
    success_rate: float
    runs_per_task: float
    cost_usd: float
    charge_usd: float
    margin_usd: float
    margin_pct: float
    input_tokens: int
    output_tokens: int
    cache_read_tokens: int
    cache_write_tokens: int
    models: _containers.RepeatedCompositeFieldContainer[RadarModelTokens]
    cost_per_completed_run_usd: float
    sunk_cost_usd: float
    prepaid: bool
    credit_balance_usd: float
    burn_per_day_usd: float
    runway_days: float
    last_run_at: _timestamp_pb2.Timestamp
    prior_cost_usd: float
    estimated_runs: int
    flags: _containers.RepeatedScalarFieldContainer[str]
    neural_input_tokens: int
    neural_output_tokens: int
    neural_cost_usd: float
    neural_charge_usd: float
    neural_gpu_share_usd: float
    router_asks: int
    router_frontier_asks: int
    router_frontier_tokens: int
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., name: _Optional[str] = ..., kind: _Optional[str] = ..., plan: _Optional[str] = ..., segment: _Optional[str] = ..., segment_source: _Optional[str] = ..., owner_email: _Optional[str] = ..., runs: _Optional[int] = ..., completed_runs: _Optional[int] = ..., failed_runs: _Optional[int] = ..., tasks: _Optional[int] = ..., success_rate: _Optional[float] = ..., runs_per_task: _Optional[float] = ..., cost_usd: _Optional[float] = ..., charge_usd: _Optional[float] = ..., margin_usd: _Optional[float] = ..., margin_pct: _Optional[float] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., cache_read_tokens: _Optional[int] = ..., cache_write_tokens: _Optional[int] = ..., models: _Optional[_Iterable[_Union[RadarModelTokens, _Mapping]]] = ..., cost_per_completed_run_usd: _Optional[float] = ..., sunk_cost_usd: _Optional[float] = ..., prepaid: bool = ..., credit_balance_usd: _Optional[float] = ..., burn_per_day_usd: _Optional[float] = ..., runway_days: _Optional[float] = ..., last_run_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., prior_cost_usd: _Optional[float] = ..., estimated_runs: _Optional[int] = ..., flags: _Optional[_Iterable[str]] = ..., neural_input_tokens: _Optional[int] = ..., neural_output_tokens: _Optional[int] = ..., neural_cost_usd: _Optional[float] = ..., neural_charge_usd: _Optional[float] = ..., neural_gpu_share_usd: _Optional[float] = ..., router_asks: _Optional[int] = ..., router_frontier_asks: _Optional[int] = ..., router_frontier_tokens: _Optional[int] = ...) -> None: ...

class RadarTotals(_message.Message):
    __slots__ = ("runs", "completed_runs", "failed_runs", "cost_usd", "charge_usd", "margin_usd", "margin_pct", "sunk_cost_usd", "cost_per_completed_run_usd", "input_tokens", "output_tokens", "models", "neural_tokens", "neural_cost_usd", "neural_charge_usd")
    RUNS_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_RUNS_FIELD_NUMBER: _ClassVar[int]
    FAILED_RUNS_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    CHARGE_USD_FIELD_NUMBER: _ClassVar[int]
    MARGIN_USD_FIELD_NUMBER: _ClassVar[int]
    MARGIN_PCT_FIELD_NUMBER: _ClassVar[int]
    SUNK_COST_USD_FIELD_NUMBER: _ClassVar[int]
    COST_PER_COMPLETED_RUN_USD_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    MODELS_FIELD_NUMBER: _ClassVar[int]
    NEURAL_TOKENS_FIELD_NUMBER: _ClassVar[int]
    NEURAL_COST_USD_FIELD_NUMBER: _ClassVar[int]
    NEURAL_CHARGE_USD_FIELD_NUMBER: _ClassVar[int]
    runs: int
    completed_runs: int
    failed_runs: int
    cost_usd: float
    charge_usd: float
    margin_usd: float
    margin_pct: float
    sunk_cost_usd: float
    cost_per_completed_run_usd: float
    input_tokens: int
    output_tokens: int
    models: _containers.RepeatedCompositeFieldContainer[RadarModelTokens]
    neural_tokens: int
    neural_cost_usd: float
    neural_charge_usd: float
    def __init__(self, runs: _Optional[int] = ..., completed_runs: _Optional[int] = ..., failed_runs: _Optional[int] = ..., cost_usd: _Optional[float] = ..., charge_usd: _Optional[float] = ..., margin_usd: _Optional[float] = ..., margin_pct: _Optional[float] = ..., sunk_cost_usd: _Optional[float] = ..., cost_per_completed_run_usd: _Optional[float] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., models: _Optional[_Iterable[_Union[RadarModelTokens, _Mapping]]] = ..., neural_tokens: _Optional[int] = ..., neural_cost_usd: _Optional[float] = ..., neural_charge_usd: _Optional[float] = ...) -> None: ...

class RadarWeek(_message.Message):
    __slots__ = ("week_start", "runs", "completed_runs", "cost_usd", "charge_usd", "cost_per_completed_run_usd")
    WEEK_START_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_RUNS_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    CHARGE_USD_FIELD_NUMBER: _ClassVar[int]
    COST_PER_COMPLETED_RUN_USD_FIELD_NUMBER: _ClassVar[int]
    week_start: _timestamp_pb2.Timestamp
    runs: int
    completed_runs: int
    cost_usd: float
    charge_usd: float
    cost_per_completed_run_usd: float
    def __init__(self, week_start: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., runs: _Optional[int] = ..., completed_runs: _Optional[int] = ..., cost_usd: _Optional[float] = ..., charge_usd: _Optional[float] = ..., cost_per_completed_run_usd: _Optional[float] = ...) -> None: ...

class RadarAlert(_message.Message):
    __slots__ = ("workspace_id", "slug", "kind", "message", "fired_at", "cleared_at")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    FIRED_AT_FIELD_NUMBER: _ClassVar[int]
    CLEARED_AT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    kind: str
    message: str
    fired_at: _timestamp_pb2.Timestamp
    cleared_at: _timestamp_pb2.Timestamp
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., kind: _Optional[str] = ..., message: _Optional[str] = ..., fired_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., cleared_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetRadarResponse(_message.Message):
    __slots__ = ("rows", "totals", "trend", "alerts", "window_days", "as_of", "gpu_monthly_usd", "neural_internal_per_mtok_usd")
    ROWS_FIELD_NUMBER: _ClassVar[int]
    TOTALS_FIELD_NUMBER: _ClassVar[int]
    TREND_FIELD_NUMBER: _ClassVar[int]
    ALERTS_FIELD_NUMBER: _ClassVar[int]
    WINDOW_DAYS_FIELD_NUMBER: _ClassVar[int]
    AS_OF_FIELD_NUMBER: _ClassVar[int]
    GPU_MONTHLY_USD_FIELD_NUMBER: _ClassVar[int]
    NEURAL_INTERNAL_PER_MTOK_USD_FIELD_NUMBER: _ClassVar[int]
    rows: _containers.RepeatedCompositeFieldContainer[RadarRow]
    totals: RadarTotals
    trend: _containers.RepeatedCompositeFieldContainer[RadarWeek]
    alerts: _containers.RepeatedCompositeFieldContainer[RadarAlert]
    window_days: int
    as_of: _timestamp_pb2.Timestamp
    gpu_monthly_usd: float
    neural_internal_per_mtok_usd: float
    def __init__(self, rows: _Optional[_Iterable[_Union[RadarRow, _Mapping]]] = ..., totals: _Optional[_Union[RadarTotals, _Mapping]] = ..., trend: _Optional[_Iterable[_Union[RadarWeek, _Mapping]]] = ..., alerts: _Optional[_Iterable[_Union[RadarAlert, _Mapping]]] = ..., window_days: _Optional[int] = ..., as_of: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., gpu_monthly_usd: _Optional[float] = ..., neural_internal_per_mtok_usd: _Optional[float] = ...) -> None: ...

class SetWorkspaceSegmentRequest(_message.Message):
    __slots__ = ("workspace_id", "segment", "reason")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SEGMENT_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    segment: str
    reason: str
    def __init__(self, workspace_id: _Optional[str] = ..., segment: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class SetWorkspaceSegmentResponse(_message.Message):
    __slots__ = ("segment", "segment_source")
    SEGMENT_FIELD_NUMBER: _ClassVar[int]
    SEGMENT_SOURCE_FIELD_NUMBER: _ClassVar[int]
    segment: str
    segment_source: str
    def __init__(self, segment: _Optional[str] = ..., segment_source: _Optional[str] = ...) -> None: ...

class SetRadarSettingsRequest(_message.Message):
    __slots__ = ("neural_gpu_monthly_usd", "alert_channel_id")
    NEURAL_GPU_MONTHLY_USD_FIELD_NUMBER: _ClassVar[int]
    ALERT_CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    neural_gpu_monthly_usd: float
    alert_channel_id: str
    def __init__(self, neural_gpu_monthly_usd: _Optional[float] = ..., alert_channel_id: _Optional[str] = ...) -> None: ...

class SetRadarSettingsResponse(_message.Message):
    __slots__ = ("neural_gpu_monthly_usd", "alert_channel_id")
    NEURAL_GPU_MONTHLY_USD_FIELD_NUMBER: _ClassVar[int]
    ALERT_CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    neural_gpu_monthly_usd: float
    alert_channel_id: str
    def __init__(self, neural_gpu_monthly_usd: _Optional[float] = ..., alert_channel_id: _Optional[str] = ...) -> None: ...

class GallerySource(_message.Message):
    __slots__ = ("key", "title", "author", "license", "url", "train_allowed", "documents", "passages", "images", "ingested_at", "revision", "note")
    KEY_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    LICENSE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TRAIN_ALLOWED_FIELD_NUMBER: _ClassVar[int]
    DOCUMENTS_FIELD_NUMBER: _ClassVar[int]
    PASSAGES_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    INGESTED_AT_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    key: str
    title: str
    author: str
    license: str
    url: str
    train_allowed: bool
    documents: int
    passages: int
    images: int
    ingested_at: _timestamp_pb2.Timestamp
    revision: str
    note: str
    def __init__(self, key: _Optional[str] = ..., title: _Optional[str] = ..., author: _Optional[str] = ..., license: _Optional[str] = ..., url: _Optional[str] = ..., train_allowed: bool = ..., documents: _Optional[int] = ..., passages: _Optional[int] = ..., images: _Optional[int] = ..., ingested_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., revision: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class GetGalleryRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetGalleryResponse(_message.Message):
    __slots__ = ("sources", "rules_proposed", "rules_approved", "rules_rejected", "passages", "images", "embedded")
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    RULES_PROPOSED_FIELD_NUMBER: _ClassVar[int]
    RULES_APPROVED_FIELD_NUMBER: _ClassVar[int]
    RULES_REJECTED_FIELD_NUMBER: _ClassVar[int]
    PASSAGES_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    EMBEDDED_FIELD_NUMBER: _ClassVar[int]
    sources: _containers.RepeatedCompositeFieldContainer[GallerySource]
    rules_proposed: int
    rules_approved: int
    rules_rejected: int
    passages: int
    images: int
    embedded: int
    def __init__(self, sources: _Optional[_Iterable[_Union[GallerySource, _Mapping]]] = ..., rules_proposed: _Optional[int] = ..., rules_approved: _Optional[int] = ..., rules_rejected: _Optional[int] = ..., passages: _Optional[int] = ..., images: _Optional[int] = ..., embedded: _Optional[int] = ...) -> None: ...

class ListGalleryRulesRequest(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: str
    def __init__(self, status: _Optional[str] = ...) -> None: ...

class ListGalleryRulesResponse(_message.Message):
    __slots__ = ("rules",)
    RULES_FIELD_NUMBER: _ClassVar[int]
    rules: _containers.RepeatedCompositeFieldContainer[_gallery_pb2.Rule]
    def __init__(self, rules: _Optional[_Iterable[_Union[_gallery_pb2.Rule, _Mapping]]] = ...) -> None: ...

class ReviewGalleryRulesRequest(_message.Message):
    __slots__ = ("rule_ids", "decision", "note")
    RULE_IDS_FIELD_NUMBER: _ClassVar[int]
    DECISION_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    rule_ids: _containers.RepeatedScalarFieldContainer[str]
    decision: str
    note: str
    def __init__(self, rule_ids: _Optional[_Iterable[str]] = ..., decision: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class ReviewGalleryRulesResponse(_message.Message):
    __slots__ = ("changed",)
    CHANGED_FIELD_NUMBER: _ClassVar[int]
    changed: int
    def __init__(self, changed: _Optional[int] = ...) -> None: ...

class SearchGalleryRequest(_message.Message):
    __slots__ = ("query", "limit")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    query: str
    limit: int
    def __init__(self, query: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class SearchGalleryResponse(_message.Message):
    __slots__ = ("result",)
    RESULT_FIELD_NUMBER: _ClassVar[int]
    result: _gallery_pb2.SearchResponse
    def __init__(self, result: _Optional[_Union[_gallery_pb2.SearchResponse, _Mapping]] = ...) -> None: ...
