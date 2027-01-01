from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RunState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RUN_STATE_UNSPECIFIED: _ClassVar[RunState]
    RUN_STATE_REQUESTED: _ClassVar[RunState]
    RUN_STATE_ADMITTED: _ClassVar[RunState]
    RUN_STATE_PROVISIONING: _ClassVar[RunState]
    RUN_STATE_PLANNING: _ClassVar[RunState]
    RUN_STATE_AWAITING_PLAN_APPROVAL: _ClassVar[RunState]
    RUN_STATE_IMPLEMENTING: _ClassVar[RunState]
    RUN_STATE_PUSHED: _ClassVar[RunState]
    RUN_STATE_CI_WATCHING: _ClassVar[RunState]
    RUN_STATE_PR_OPEN: _ClassVar[RunState]
    RUN_STATE_AWAITING_MERGE_APPROVAL: _ClassVar[RunState]
    RUN_STATE_MERGED: _ClassVar[RunState]
    RUN_STATE_VERIFYING_DEPLOY: _ClassVar[RunState]
    RUN_STATE_DONE: _ClassVar[RunState]
    RUN_STATE_CANCELLED: _ClassVar[RunState]
    RUN_STATE_FAILED: _ClassVar[RunState]
    RUN_STATE_BUDGET_EXHAUSTED: _ClassVar[RunState]
    RUN_STATE_TIMED_OUT: _ClassVar[RunState]
    RUN_STATE_APPROVAL_EXPIRED: _ClassVar[RunState]
    RUN_STATE_BLOCKED: _ClassVar[RunState]
    RUN_STATE_AWAITING_ANSWER: _ClassVar[RunState]
    RUN_STATE_QUEUED: _ClassVar[RunState]

class RouterProjectType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ROUTER_PROJECT_TYPE_UNSPECIFIED: _ClassVar[RouterProjectType]
    ROUTER_PROJECT_TYPE_CODE: _ClassVar[RouterProjectType]
    ROUTER_PROJECT_TYPE_SEARCH: _ClassVar[RouterProjectType]
    ROUTER_PROJECT_TYPE_DATABASE: _ClassVar[RouterProjectType]
    ROUTER_PROJECT_TYPE_CALCULATOR: _ClassVar[RouterProjectType]
    ROUTER_PROJECT_TYPE_GENERAL: _ClassVar[RouterProjectType]

class AgentKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AGENT_KIND_UNSPECIFIED: _ClassVar[AgentKind]
    AGENT_KIND_WORKSPACE: _ClassVar[AgentKind]
    AGENT_KIND_CREW: _ClassVar[AgentKind]
    AGENT_KIND_NEURAL: _ClassVar[AgentKind]
    AGENT_KIND_ROUTER: _ClassVar[AgentKind]

class RunRefusalReason(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RUN_REFUSAL_REASON_UNSPECIFIED: _ClassVar[RunRefusalReason]
    RUN_REFUSAL_REASON_FREE_PLAN: _ClassVar[RunRefusalReason]
    RUN_REFUSAL_REASON_OUT_OF_FUNDS: _ClassVar[RunRefusalReason]
    RUN_REFUSAL_REASON_PREMIUM_ONLY_AGENT: _ClassVar[RunRefusalReason]
    RUN_REFUSAL_REASON_MODEL_UNAVAILABLE: _ClassVar[RunRefusalReason]

class RunRefusalAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RUN_REFUSAL_ACTION_UNSPECIFIED: _ClassVar[RunRefusalAction]
    RUN_REFUSAL_ACTION_UPGRADE: _ClassVar[RunRefusalAction]
    RUN_REFUSAL_ACTION_REFILL: _ClassVar[RunRefusalAction]

class RunStreamKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RUN_STREAM_KIND_UNSPECIFIED: _ClassVar[RunStreamKind]
    RUN_STREAM_KIND_TEXT: _ClassVar[RunStreamKind]
    RUN_STREAM_KIND_STATUS: _ClassVar[RunStreamKind]
    RUN_STREAM_KIND_END: _ClassVar[RunStreamKind]

class PlanItemStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PLAN_ITEM_STATUS_UNSPECIFIED: _ClassVar[PlanItemStatus]
    PLAN_ITEM_STATUS_TODO: _ClassVar[PlanItemStatus]
    PLAN_ITEM_STATUS_DOING: _ClassVar[PlanItemStatus]
    PLAN_ITEM_STATUS_DONE: _ClassVar[PlanItemStatus]
    PLAN_ITEM_STATUS_NEEDS_PERSON: _ClassVar[PlanItemStatus]
    PLAN_ITEM_STATUS_DROPPED: _ClassVar[PlanItemStatus]

class DeliveryMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DELIVERY_MODE_UNSPECIFIED: _ClassVar[DeliveryMode]
    DELIVERY_MODE_TANK_RUNNERS: _ClassVar[DeliveryMode]
    DELIVERY_MODE_OWN_CI: _ClassVar[DeliveryMode]
    DELIVERY_MODE_OTHER_CI: _ClassVar[DeliveryMode]

class ChecksMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHECKS_MODE_UNSPECIFIED: _ClassVar[ChecksMode]
    CHECKS_MODE_TANK: _ClassVar[ChecksMode]
    CHECKS_MODE_OWN_CI: _ClassVar[ChecksMode]
RUN_STATE_UNSPECIFIED: RunState
RUN_STATE_REQUESTED: RunState
RUN_STATE_ADMITTED: RunState
RUN_STATE_PROVISIONING: RunState
RUN_STATE_PLANNING: RunState
RUN_STATE_AWAITING_PLAN_APPROVAL: RunState
RUN_STATE_IMPLEMENTING: RunState
RUN_STATE_PUSHED: RunState
RUN_STATE_CI_WATCHING: RunState
RUN_STATE_PR_OPEN: RunState
RUN_STATE_AWAITING_MERGE_APPROVAL: RunState
RUN_STATE_MERGED: RunState
RUN_STATE_VERIFYING_DEPLOY: RunState
RUN_STATE_DONE: RunState
RUN_STATE_CANCELLED: RunState
RUN_STATE_FAILED: RunState
RUN_STATE_BUDGET_EXHAUSTED: RunState
RUN_STATE_TIMED_OUT: RunState
RUN_STATE_APPROVAL_EXPIRED: RunState
RUN_STATE_BLOCKED: RunState
RUN_STATE_AWAITING_ANSWER: RunState
RUN_STATE_QUEUED: RunState
ROUTER_PROJECT_TYPE_UNSPECIFIED: RouterProjectType
ROUTER_PROJECT_TYPE_CODE: RouterProjectType
ROUTER_PROJECT_TYPE_SEARCH: RouterProjectType
ROUTER_PROJECT_TYPE_DATABASE: RouterProjectType
ROUTER_PROJECT_TYPE_CALCULATOR: RouterProjectType
ROUTER_PROJECT_TYPE_GENERAL: RouterProjectType
AGENT_KIND_UNSPECIFIED: AgentKind
AGENT_KIND_WORKSPACE: AgentKind
AGENT_KIND_CREW: AgentKind
AGENT_KIND_NEURAL: AgentKind
AGENT_KIND_ROUTER: AgentKind
RUN_REFUSAL_REASON_UNSPECIFIED: RunRefusalReason
RUN_REFUSAL_REASON_FREE_PLAN: RunRefusalReason
RUN_REFUSAL_REASON_OUT_OF_FUNDS: RunRefusalReason
RUN_REFUSAL_REASON_PREMIUM_ONLY_AGENT: RunRefusalReason
RUN_REFUSAL_REASON_MODEL_UNAVAILABLE: RunRefusalReason
RUN_REFUSAL_ACTION_UNSPECIFIED: RunRefusalAction
RUN_REFUSAL_ACTION_UPGRADE: RunRefusalAction
RUN_REFUSAL_ACTION_REFILL: RunRefusalAction
RUN_STREAM_KIND_UNSPECIFIED: RunStreamKind
RUN_STREAM_KIND_TEXT: RunStreamKind
RUN_STREAM_KIND_STATUS: RunStreamKind
RUN_STREAM_KIND_END: RunStreamKind
PLAN_ITEM_STATUS_UNSPECIFIED: PlanItemStatus
PLAN_ITEM_STATUS_TODO: PlanItemStatus
PLAN_ITEM_STATUS_DOING: PlanItemStatus
PLAN_ITEM_STATUS_DONE: PlanItemStatus
PLAN_ITEM_STATUS_NEEDS_PERSON: PlanItemStatus
PLAN_ITEM_STATUS_DROPPED: PlanItemStatus
DELIVERY_MODE_UNSPECIFIED: DeliveryMode
DELIVERY_MODE_TANK_RUNNERS: DeliveryMode
DELIVERY_MODE_OWN_CI: DeliveryMode
DELIVERY_MODE_OTHER_CI: DeliveryMode
CHECKS_MODE_UNSPECIFIED: ChecksMode
CHECKS_MODE_TANK: ChecksMode
CHECKS_MODE_OWN_CI: ChecksMode

class Agent(_message.Message):
    __slots__ = ("id", "workspace_id", "principal_id", "name", "scopes", "title", "skill", "kind", "model", "model_pinned", "min_plan", "router")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    PRINCIPAL_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SCOPES_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SKILL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    MODEL_PINNED_FIELD_NUMBER: _ClassVar[int]
    MIN_PLAN_FIELD_NUMBER: _ClassVar[int]
    ROUTER_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    principal_id: str
    name: str
    scopes: _containers.RepeatedScalarFieldContainer[str]
    title: str
    skill: str
    kind: AgentKind
    model: str
    model_pinned: bool
    min_plan: str
    router: RouterConfig
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., principal_id: _Optional[str] = ..., name: _Optional[str] = ..., scopes: _Optional[_Iterable[str]] = ..., title: _Optional[str] = ..., skill: _Optional[str] = ..., kind: _Optional[_Union[AgentKind, str]] = ..., model: _Optional[str] = ..., model_pinned: bool = ..., min_plan: _Optional[str] = ..., router: _Optional[_Union[RouterConfig, _Mapping]] = ...) -> None: ...

class RouterConfig(_message.Message):
    __slots__ = ("project_type", "escalate_below", "cache_ttl_seconds")
    PROJECT_TYPE_FIELD_NUMBER: _ClassVar[int]
    ESCALATE_BELOW_FIELD_NUMBER: _ClassVar[int]
    CACHE_TTL_SECONDS_FIELD_NUMBER: _ClassVar[int]
    project_type: RouterProjectType
    escalate_below: float
    cache_ttl_seconds: int
    def __init__(self, project_type: _Optional[_Union[RouterProjectType, str]] = ..., escalate_below: _Optional[float] = ..., cache_ttl_seconds: _Optional[int] = ...) -> None: ...

class Run(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "thread_root_id", "agent_id", "requested_by", "state", "branch", "pr_url", "cost_usd", "status_message_id", "started_at", "ended_at", "plan_hash", "pending_gate_id", "prepared", "acked_at", "sandbox_ready_at", "first_reply_at", "state_changed_at", "status")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    PR_URL_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    STATUS_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    ENDED_AT_FIELD_NUMBER: _ClassVar[int]
    PLAN_HASH_FIELD_NUMBER: _ClassVar[int]
    PENDING_GATE_ID_FIELD_NUMBER: _ClassVar[int]
    PREPARED_FIELD_NUMBER: _ClassVar[int]
    ACKED_AT_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_READY_AT_FIELD_NUMBER: _ClassVar[int]
    FIRST_REPLY_AT_FIELD_NUMBER: _ClassVar[int]
    STATE_CHANGED_AT_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    thread_root_id: str
    agent_id: str
    requested_by: str
    state: RunState
    branch: str
    pr_url: str
    cost_usd: float
    status_message_id: str
    started_at: _timestamp_pb2.Timestamp
    ended_at: _timestamp_pb2.Timestamp
    plan_hash: str
    pending_gate_id: str
    prepared: bool
    acked_at: _timestamp_pb2.Timestamp
    sandbox_ready_at: _timestamp_pb2.Timestamp
    first_reply_at: _timestamp_pb2.Timestamp
    state_changed_at: _timestamp_pb2.Timestamp
    status: str
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., requested_by: _Optional[str] = ..., state: _Optional[_Union[RunState, str]] = ..., branch: _Optional[str] = ..., pr_url: _Optional[str] = ..., cost_usd: _Optional[float] = ..., status_message_id: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ended_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., plan_hash: _Optional[str] = ..., pending_gate_id: _Optional[str] = ..., prepared: bool = ..., acked_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., sandbox_ready_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., first_reply_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., state_changed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., status: _Optional[str] = ...) -> None: ...

class StartRunRequest(_message.Message):
    __slots__ = ("thread_root_id", "agent_id", "instructions", "requested_by", "parent_run_id", "preparation_id")
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    INSTRUCTIONS_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    PARENT_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    PREPARATION_ID_FIELD_NUMBER: _ClassVar[int]
    thread_root_id: str
    agent_id: str
    instructions: str
    requested_by: str
    parent_run_id: str
    preparation_id: str
    def __init__(self, thread_root_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., instructions: _Optional[str] = ..., requested_by: _Optional[str] = ..., parent_run_id: _Optional[str] = ..., preparation_id: _Optional[str] = ...) -> None: ...

class StartRunResponse(_message.Message):
    __slots__ = ("run", "agent_session_token", "token_expires_at", "refusal", "ack_message_id")
    RUN_FIELD_NUMBER: _ClassVar[int]
    AGENT_SESSION_TOKEN_FIELD_NUMBER: _ClassVar[int]
    TOKEN_EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    REFUSAL_FIELD_NUMBER: _ClassVar[int]
    ACK_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    run: Run
    agent_session_token: str
    token_expires_at: _timestamp_pb2.Timestamp
    refusal: RunRefusal
    ack_message_id: str
    def __init__(self, run: _Optional[_Union[Run, _Mapping]] = ..., agent_session_token: _Optional[str] = ..., token_expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., refusal: _Optional[_Union[RunRefusal, _Mapping]] = ..., ack_message_id: _Optional[str] = ...) -> None: ...

class RunRefusal(_message.Message):
    __slots__ = ("reason", "action", "message", "action_label")
    REASON_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ACTION_LABEL_FIELD_NUMBER: _ClassVar[int]
    reason: RunRefusalReason
    action: RunRefusalAction
    message: str
    action_label: str
    def __init__(self, reason: _Optional[_Union[RunRefusalReason, str]] = ..., action: _Optional[_Union[RunRefusalAction, str]] = ..., message: _Optional[str] = ..., action_label: _Optional[str] = ...) -> None: ...

class OpenThreadRequest(_message.Message):
    __slots__ = ("channel_id", "agent_id", "requested_by", "text", "parent_run_id", "kind")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    PARENT_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    agent_id: str
    requested_by: str
    text: str
    parent_run_id: str
    kind: str
    def __init__(self, channel_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., requested_by: _Optional[str] = ..., text: _Optional[str] = ..., parent_run_id: _Optional[str] = ..., kind: _Optional[str] = ...) -> None: ...

class OpenThreadResponse(_message.Message):
    __slots__ = ("thread_root_id",)
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    thread_root_id: str
    def __init__(self, thread_root_id: _Optional[str] = ...) -> None: ...

class ReplyRequest(_message.Message):
    __slots__ = ("channel_id", "thread_root_id", "agent_id", "requested_by", "text", "message_id", "client_msg_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    CLIENT_MSG_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    thread_root_id: str
    agent_id: str
    requested_by: str
    text: str
    message_id: str
    client_msg_id: str
    def __init__(self, channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., requested_by: _Optional[str] = ..., text: _Optional[str] = ..., message_id: _Optional[str] = ..., client_msg_id: _Optional[str] = ...) -> None: ...

class ReplyResponse(_message.Message):
    __slots__ = ("message_id",)
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    def __init__(self, message_id: _Optional[str] = ...) -> None: ...

class ShowWorkingRequest(_message.Message):
    __slots__ = ("channel_id", "thread_root_id", "agent_id", "status")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    thread_root_id: str
    agent_id: str
    status: str
    def __init__(self, channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., status: _Optional[str] = ...) -> None: ...

class ShowWorkingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class WorkspaceAgentSettings(_message.Message):
    __slots__ = ("org_access_everywhere",)
    ORG_ACCESS_EVERYWHERE_FIELD_NUMBER: _ClassVar[int]
    org_access_everywhere: bool
    def __init__(self, org_access_everywhere: bool = ...) -> None: ...

class GetWorkspaceAgentSettingsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetWorkspaceAgentSettingsResponse(_message.Message):
    __slots__ = ("settings", "can_manage")
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    CAN_MANAGE_FIELD_NUMBER: _ClassVar[int]
    settings: WorkspaceAgentSettings
    can_manage: bool
    def __init__(self, settings: _Optional[_Union[WorkspaceAgentSettings, _Mapping]] = ..., can_manage: bool = ...) -> None: ...

class SetWorkspaceAgentSettingsRequest(_message.Message):
    __slots__ = ("workspace_id", "settings")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    settings: WorkspaceAgentSettings
    def __init__(self, workspace_id: _Optional[str] = ..., settings: _Optional[_Union[WorkspaceAgentSettings, _Mapping]] = ...) -> None: ...

class SetWorkspaceAgentSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: WorkspaceAgentSettings
    def __init__(self, settings: _Optional[_Union[WorkspaceAgentSettings, _Mapping]] = ...) -> None: ...

class StopRunRequest(_message.Message):
    __slots__ = ("run_id", "reason")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    reason: str
    def __init__(self, run_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class StopRunResponse(_message.Message):
    __slots__ = ("run",)
    RUN_FIELD_NUMBER: _ClassVar[int]
    run: Run
    def __init__(self, run: _Optional[_Union[Run, _Mapping]] = ...) -> None: ...

class HeartbeatRequest(_message.Message):
    __slots__ = ("run_id",)
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    def __init__(self, run_id: _Optional[str] = ...) -> None: ...

class HeartbeatResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RenewRunTokenRequest(_message.Message):
    __slots__ = ("run_id",)
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    def __init__(self, run_id: _Optional[str] = ...) -> None: ...

class RenewRunTokenResponse(_message.Message):
    __slots__ = ("agent_session_token", "token_expires_at")
    AGENT_SESSION_TOKEN_FIELD_NUMBER: _ClassVar[int]
    TOKEN_EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    agent_session_token: str
    token_expires_at: _timestamp_pb2.Timestamp
    def __init__(self, agent_session_token: _Optional[str] = ..., token_expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class PublishRunStreamRequest(_message.Message):
    __slots__ = ("run_id", "seq", "kind", "text", "reset")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    SEQ_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    RESET_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    seq: int
    kind: RunStreamKind
    text: str
    reset: bool
    def __init__(self, run_id: _Optional[str] = ..., seq: _Optional[int] = ..., kind: _Optional[_Union[RunStreamKind, str]] = ..., text: _Optional[str] = ..., reset: bool = ...) -> None: ...

class PublishRunStreamResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetRunStreamTailRequest(_message.Message):
    __slots__ = ("run_id",)
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    def __init__(self, run_id: _Optional[str] = ...) -> None: ...

class GetRunStreamTailResponse(_message.Message):
    __slots__ = ("text", "status", "last_seq")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LAST_SEQ_FIELD_NUMBER: _ClassVar[int]
    text: str
    status: str
    last_seq: int
    def __init__(self, text: _Optional[str] = ..., status: _Optional[str] = ..., last_seq: _Optional[int] = ...) -> None: ...

class SetStatusRequest(_message.Message):
    __slots__ = ("run_id", "state", "status", "branch", "pr_url", "cost_usd")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    PR_URL_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    state: RunState
    status: str
    branch: str
    pr_url: str
    cost_usd: float
    def __init__(self, run_id: _Optional[str] = ..., state: _Optional[_Union[RunState, str]] = ..., status: _Optional[str] = ..., branch: _Optional[str] = ..., pr_url: _Optional[str] = ..., cost_usd: _Optional[float] = ...) -> None: ...

class SetStatusResponse(_message.Message):
    __slots__ = ("run",)
    RUN_FIELD_NUMBER: _ClassVar[int]
    run: Run
    def __init__(self, run: _Optional[_Union[Run, _Mapping]] = ...) -> None: ...

class SetProductBrandRequest(_message.Message):
    __slots__ = ("run_id", "icon_svg", "primary", "secondary", "background", "accent", "tagline")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    ICON_SVG_FIELD_NUMBER: _ClassVar[int]
    PRIMARY_FIELD_NUMBER: _ClassVar[int]
    SECONDARY_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_FIELD_NUMBER: _ClassVar[int]
    ACCENT_FIELD_NUMBER: _ClassVar[int]
    TAGLINE_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    icon_svg: str
    primary: str
    secondary: str
    background: str
    accent: str
    tagline: str
    def __init__(self, run_id: _Optional[str] = ..., icon_svg: _Optional[str] = ..., primary: _Optional[str] = ..., secondary: _Optional[str] = ..., background: _Optional[str] = ..., accent: _Optional[str] = ..., tagline: _Optional[str] = ...) -> None: ...

class SetProductBrandResponse(_message.Message):
    __slots__ = ("icon_url",)
    ICON_URL_FIELD_NUMBER: _ClassVar[int]
    icon_url: str
    def __init__(self, icon_url: _Optional[str] = ...) -> None: ...

class SetProductLandingRequest(_message.Message):
    __slots__ = ("run_id", "html")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    HTML_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    html: str
    def __init__(self, run_id: _Optional[str] = ..., html: _Optional[str] = ...) -> None: ...

class SetProductLandingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RecordProductFindingRequest(_message.Message):
    __slots__ = ("run_id", "tool", "kind", "value", "amount", "unit", "quote", "url")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    TOOL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    QUOTE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    tool: str
    kind: str
    value: str
    amount: float
    unit: str
    quote: str
    url: str
    def __init__(self, run_id: _Optional[str] = ..., tool: _Optional[str] = ..., kind: _Optional[str] = ..., value: _Optional[str] = ..., amount: _Optional[float] = ..., unit: _Optional[str] = ..., quote: _Optional[str] = ..., url: _Optional[str] = ...) -> None: ...

class RecordProductFindingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetRunRequest(_message.Message):
    __slots__ = ("run_id",)
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    def __init__(self, run_id: _Optional[str] = ...) -> None: ...

class GetRunResponse(_message.Message):
    __slots__ = ("run",)
    RUN_FIELD_NUMBER: _ClassVar[int]
    run: Run
    def __init__(self, run: _Optional[_Union[Run, _Mapping]] = ...) -> None: ...

class ListRunsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "thread_root_id", "cursor", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    thread_root_id: str
    cursor: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., cursor: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListRunsResponse(_message.Message):
    __slots__ = ("runs", "next_cursor")
    RUNS_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    runs: _containers.RepeatedCompositeFieldContainer[Run]
    next_cursor: str
    def __init__(self, runs: _Optional[_Iterable[_Union[Run, _Mapping]]] = ..., next_cursor: _Optional[str] = ...) -> None: ...

class ListAgentsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListAgentsResponse(_message.Message):
    __slots__ = ("agents",)
    AGENTS_FIELD_NUMBER: _ClassVar[int]
    agents: _containers.RepeatedCompositeFieldContainer[Agent]
    def __init__(self, agents: _Optional[_Iterable[_Union[Agent, _Mapping]]] = ...) -> None: ...

class RepoBinding(_message.Message):
    __slots__ = ("repo", "base_branch", "toolchain")
    REPO_FIELD_NUMBER: _ClassVar[int]
    BASE_BRANCH_FIELD_NUMBER: _ClassVar[int]
    TOOLCHAIN_FIELD_NUMBER: _ClassVar[int]
    repo: str
    base_branch: str
    toolchain: str
    def __init__(self, repo: _Optional[str] = ..., base_branch: _Optional[str] = ..., toolchain: _Optional[str] = ...) -> None: ...

class RepoAccess(_message.Message):
    __slots__ = ("repo", "access")
    REPO_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    repo: str
    access: str
    def __init__(self, repo: _Optional[str] = ..., access: _Optional[str] = ...) -> None: ...

class RepoConnection(_message.Message):
    __slots__ = ("connected", "account_login", "repos", "binding", "can_manage", "access", "premium", "hosting_available", "deployment")
    CONNECTED_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_LOGIN_FIELD_NUMBER: _ClassVar[int]
    REPOS_FIELD_NUMBER: _ClassVar[int]
    BINDING_FIELD_NUMBER: _ClassVar[int]
    CAN_MANAGE_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    PREMIUM_FIELD_NUMBER: _ClassVar[int]
    HOSTING_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    DEPLOYMENT_FIELD_NUMBER: _ClassVar[int]
    connected: bool
    account_login: str
    repos: _containers.RepeatedScalarFieldContainer[str]
    binding: RepoBinding
    can_manage: bool
    access: _containers.RepeatedCompositeFieldContainer[RepoAccess]
    premium: bool
    hosting_available: bool
    deployment: TreadDeployment
    def __init__(self, connected: bool = ..., account_login: _Optional[str] = ..., repos: _Optional[_Iterable[str]] = ..., binding: _Optional[_Union[RepoBinding, _Mapping]] = ..., can_manage: bool = ..., access: _Optional[_Iterable[_Union[RepoAccess, _Mapping]]] = ..., premium: bool = ..., hosting_available: bool = ..., deployment: _Optional[_Union[TreadDeployment, _Mapping]] = ...) -> None: ...

class SetRepoAccessRequest(_message.Message):
    __slots__ = ("channel_id", "access")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    access: _containers.RepeatedCompositeFieldContainer[RepoAccess]
    def __init__(self, channel_id: _Optional[str] = ..., access: _Optional[_Iterable[_Union[RepoAccess, _Mapping]]] = ...) -> None: ...

class SetRepoAccessResponse(_message.Message):
    __slots__ = ("access",)
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    access: _containers.RepeatedCompositeFieldContainer[RepoAccess]
    def __init__(self, access: _Optional[_Iterable[_Union[RepoAccess, _Mapping]]] = ...) -> None: ...

class SetUpRepoPreviewsRequest(_message.Message):
    __slots__ = ("workspace_id", "repos", "base_branch", "rotate_token")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOS_FIELD_NUMBER: _ClassVar[int]
    BASE_BRANCH_FIELD_NUMBER: _ClassVar[int]
    ROTATE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repos: _containers.RepeatedScalarFieldContainer[str]
    base_branch: str
    rotate_token: bool
    def __init__(self, workspace_id: _Optional[str] = ..., repos: _Optional[_Iterable[str]] = ..., base_branch: _Optional[str] = ..., rotate_token: bool = ...) -> None: ...

class RepoPreviewSetup(_message.Message):
    __slots__ = ("repo", "status", "pull_request_url", "branch", "workflow_path", "reason", "requested_at")
    REPO_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_URL_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    WORKFLOW_PATH_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_AT_FIELD_NUMBER: _ClassVar[int]
    repo: str
    status: str
    pull_request_url: str
    branch: str
    workflow_path: str
    reason: str
    requested_at: _timestamp_pb2.Timestamp
    def __init__(self, repo: _Optional[str] = ..., status: _Optional[str] = ..., pull_request_url: _Optional[str] = ..., branch: _Optional[str] = ..., workflow_path: _Optional[str] = ..., reason: _Optional[str] = ..., requested_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SetUpRepoPreviewsResponse(_message.Message):
    __slots__ = ("results", "token", "secret_name", "token_issued", "next_steps")
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    SECRET_NAME_FIELD_NUMBER: _ClassVar[int]
    TOKEN_ISSUED_FIELD_NUMBER: _ClassVar[int]
    NEXT_STEPS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[RepoPreviewSetup]
    token: str
    secret_name: str
    token_issued: bool
    next_steps: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, results: _Optional[_Iterable[_Union[RepoPreviewSetup, _Mapping]]] = ..., token: _Optional[str] = ..., secret_name: _Optional[str] = ..., token_issued: bool = ..., next_steps: _Optional[_Iterable[str]] = ...) -> None: ...

class ListRepoPreviewSetupsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListRepoPreviewSetupsResponse(_message.Message):
    __slots__ = ("setups", "secret_name", "token_issued")
    SETUPS_FIELD_NUMBER: _ClassVar[int]
    SECRET_NAME_FIELD_NUMBER: _ClassVar[int]
    TOKEN_ISSUED_FIELD_NUMBER: _ClassVar[int]
    setups: _containers.RepeatedCompositeFieldContainer[RepoPreviewSetup]
    secret_name: str
    token_issued: bool
    def __init__(self, setups: _Optional[_Iterable[_Union[RepoPreviewSetup, _Mapping]]] = ..., secret_name: _Optional[str] = ..., token_issued: bool = ...) -> None: ...

class TreadSettings(_message.Message):
    __slots__ = ("concurrent_runs", "auto_accept_plans", "max_run_usd", "daily_usd", "pull_requests", "pr_reviewer_ids", "read_neural_knowledge", "merge_allowed", "notify_reviewers", "strongest_model", "model", "auto_follows_workspace")
    CONCURRENT_RUNS_FIELD_NUMBER: _ClassVar[int]
    AUTO_ACCEPT_PLANS_FIELD_NUMBER: _ClassVar[int]
    MAX_RUN_USD_FIELD_NUMBER: _ClassVar[int]
    DAILY_USD_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUESTS_FIELD_NUMBER: _ClassVar[int]
    PR_REVIEWER_IDS_FIELD_NUMBER: _ClassVar[int]
    READ_NEURAL_KNOWLEDGE_FIELD_NUMBER: _ClassVar[int]
    MERGE_ALLOWED_FIELD_NUMBER: _ClassVar[int]
    NOTIFY_REVIEWERS_FIELD_NUMBER: _ClassVar[int]
    STRONGEST_MODEL_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    AUTO_FOLLOWS_WORKSPACE_FIELD_NUMBER: _ClassVar[int]
    concurrent_runs: int
    auto_accept_plans: bool
    max_run_usd: float
    daily_usd: float
    pull_requests: str
    pr_reviewer_ids: _containers.RepeatedScalarFieldContainer[str]
    read_neural_knowledge: bool
    merge_allowed: bool
    notify_reviewers: bool
    strongest_model: bool
    model: str
    auto_follows_workspace: bool
    def __init__(self, concurrent_runs: _Optional[int] = ..., auto_accept_plans: bool = ..., max_run_usd: _Optional[float] = ..., daily_usd: _Optional[float] = ..., pull_requests: _Optional[str] = ..., pr_reviewer_ids: _Optional[_Iterable[str]] = ..., read_neural_knowledge: bool = ..., merge_allowed: bool = ..., notify_reviewers: bool = ..., strongest_model: bool = ..., model: _Optional[str] = ..., auto_follows_workspace: bool = ...) -> None: ...

class HourBucket(_message.Message):
    __slots__ = ("hour", "runs", "spend_usd", "neural_saved_usd")
    HOUR_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    SPEND_USD_FIELD_NUMBER: _ClassVar[int]
    NEURAL_SAVED_USD_FIELD_NUMBER: _ClassVar[int]
    hour: _timestamp_pb2.Timestamp
    runs: int
    spend_usd: float
    neural_saved_usd: float
    def __init__(self, hour: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., runs: _Optional[int] = ..., spend_usd: _Optional[float] = ..., neural_saved_usd: _Optional[float] = ...) -> None: ...

class TreadMetrics(_message.Message):
    __slots__ = ("spend_today_usd", "spend_month_usd", "runs_today", "runs_month", "success_rate_30d", "hours", "workspace_spend_today_usd", "workspace_spend_month_usd", "running_now", "avg_run_minutes_30d", "neural_saved_month_usd", "neural_measured", "people", "treads")
    SPEND_TODAY_USD_FIELD_NUMBER: _ClassVar[int]
    SPEND_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    RUNS_TODAY_FIELD_NUMBER: _ClassVar[int]
    RUNS_MONTH_FIELD_NUMBER: _ClassVar[int]
    SUCCESS_RATE_30D_FIELD_NUMBER: _ClassVar[int]
    HOURS_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_SPEND_TODAY_USD_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_SPEND_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    RUNNING_NOW_FIELD_NUMBER: _ClassVar[int]
    AVG_RUN_MINUTES_30D_FIELD_NUMBER: _ClassVar[int]
    NEURAL_SAVED_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    NEURAL_MEASURED_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_FIELD_NUMBER: _ClassVar[int]
    TREADS_FIELD_NUMBER: _ClassVar[int]
    spend_today_usd: float
    spend_month_usd: float
    runs_today: int
    runs_month: int
    success_rate_30d: float
    hours: _containers.RepeatedCompositeFieldContainer[HourBucket]
    workspace_spend_today_usd: float
    workspace_spend_month_usd: float
    running_now: int
    avg_run_minutes_30d: float
    neural_saved_month_usd: float
    neural_measured: bool
    people: _containers.RepeatedCompositeFieldContainer[SpendByPerson]
    treads: _containers.RepeatedCompositeFieldContainer[SpendByTread]
    def __init__(self, spend_today_usd: _Optional[float] = ..., spend_month_usd: _Optional[float] = ..., runs_today: _Optional[int] = ..., runs_month: _Optional[int] = ..., success_rate_30d: _Optional[float] = ..., hours: _Optional[_Iterable[_Union[HourBucket, _Mapping]]] = ..., workspace_spend_today_usd: _Optional[float] = ..., workspace_spend_month_usd: _Optional[float] = ..., running_now: _Optional[int] = ..., avg_run_minutes_30d: _Optional[float] = ..., neural_saved_month_usd: _Optional[float] = ..., neural_measured: bool = ..., people: _Optional[_Iterable[_Union[SpendByPerson, _Mapping]]] = ..., treads: _Optional[_Iterable[_Union[SpendByTread, _Mapping]]] = ...) -> None: ...

class SpendByPerson(_message.Message):
    __slots__ = ("user_id", "display_name", "runs_month", "spend_month_usd", "runs_today", "spend_today_usd")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    RUNS_MONTH_FIELD_NUMBER: _ClassVar[int]
    SPEND_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    RUNS_TODAY_FIELD_NUMBER: _ClassVar[int]
    SPEND_TODAY_USD_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    display_name: str
    runs_month: int
    spend_month_usd: float
    runs_today: int
    spend_today_usd: float
    def __init__(self, user_id: _Optional[str] = ..., display_name: _Optional[str] = ..., runs_month: _Optional[int] = ..., spend_month_usd: _Optional[float] = ..., runs_today: _Optional[int] = ..., spend_today_usd: _Optional[float] = ...) -> None: ...

class SpendByTread(_message.Message):
    __slots__ = ("channel_id", "name", "runs_month", "spend_month_usd", "runs_today", "spend_today_usd", "people")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    RUNS_MONTH_FIELD_NUMBER: _ClassVar[int]
    SPEND_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    RUNS_TODAY_FIELD_NUMBER: _ClassVar[int]
    SPEND_TODAY_USD_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    name: str
    runs_month: int
    spend_month_usd: float
    runs_today: int
    spend_today_usd: float
    people: _containers.RepeatedCompositeFieldContainer[SpendByPerson]
    def __init__(self, channel_id: _Optional[str] = ..., name: _Optional[str] = ..., runs_month: _Optional[int] = ..., spend_month_usd: _Optional[float] = ..., runs_today: _Optional[int] = ..., spend_today_usd: _Optional[float] = ..., people: _Optional[_Iterable[_Union[SpendByPerson, _Mapping]]] = ...) -> None: ...

class SpendByTeam(_message.Message):
    __slots__ = ("team_id", "name", "runs_month", "spend_month_usd", "runs_today", "spend_today_usd", "people")
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    RUNS_MONTH_FIELD_NUMBER: _ClassVar[int]
    SPEND_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    RUNS_TODAY_FIELD_NUMBER: _ClassVar[int]
    SPEND_TODAY_USD_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_FIELD_NUMBER: _ClassVar[int]
    team_id: str
    name: str
    runs_month: int
    spend_month_usd: float
    runs_today: int
    spend_today_usd: float
    people: _containers.RepeatedCompositeFieldContainer[SpendByPerson]
    def __init__(self, team_id: _Optional[str] = ..., name: _Optional[str] = ..., runs_month: _Optional[int] = ..., spend_month_usd: _Optional[float] = ..., runs_today: _Optional[int] = ..., spend_today_usd: _Optional[float] = ..., people: _Optional[_Iterable[_Union[SpendByPerson, _Mapping]]] = ...) -> None: ...

class SpendByDay(_message.Message):
    __slots__ = ("day", "runs", "spend_usd")
    DAY_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    SPEND_USD_FIELD_NUMBER: _ClassVar[int]
    day: str
    runs: int
    spend_usd: float
    def __init__(self, day: _Optional[str] = ..., runs: _Optional[int] = ..., spend_usd: _Optional[float] = ...) -> None: ...

class SpendByKind(_message.Message):
    __slots__ = ("kind", "runs_month", "spend_month_usd", "runs_today", "spend_today_usd", "cap_month_usd", "label", "detail")
    KIND_FIELD_NUMBER: _ClassVar[int]
    RUNS_MONTH_FIELD_NUMBER: _ClassVar[int]
    SPEND_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    RUNS_TODAY_FIELD_NUMBER: _ClassVar[int]
    SPEND_TODAY_USD_FIELD_NUMBER: _ClassVar[int]
    CAP_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    kind: str
    runs_month: int
    spend_month_usd: float
    runs_today: int
    spend_today_usd: float
    cap_month_usd: float
    label: str
    detail: str
    def __init__(self, kind: _Optional[str] = ..., runs_month: _Optional[int] = ..., spend_month_usd: _Optional[float] = ..., runs_today: _Optional[int] = ..., spend_today_usd: _Optional[float] = ..., cap_month_usd: _Optional[float] = ..., label: _Optional[str] = ..., detail: _Optional[str] = ...) -> None: ...

class WorkspaceSpend(_message.Message):
    __slots__ = ("spend_today_usd", "spend_month_usd", "runs_today", "runs_month", "running_now", "cap_month_usd", "booked_month_usd", "people", "treads", "teams", "kinds", "days", "books_on", "cost_per_run", "neural_saved_month_usd", "claude5_capped", "claude5_month_usd", "claude5_cap_month_usd", "neural_api_apps")
    SPEND_TODAY_USD_FIELD_NUMBER: _ClassVar[int]
    SPEND_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    RUNS_TODAY_FIELD_NUMBER: _ClassVar[int]
    RUNS_MONTH_FIELD_NUMBER: _ClassVar[int]
    RUNNING_NOW_FIELD_NUMBER: _ClassVar[int]
    CAP_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    BOOKED_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_FIELD_NUMBER: _ClassVar[int]
    TREADS_FIELD_NUMBER: _ClassVar[int]
    TEAMS_FIELD_NUMBER: _ClassVar[int]
    KINDS_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    BOOKS_ON_FIELD_NUMBER: _ClassVar[int]
    COST_PER_RUN_FIELD_NUMBER: _ClassVar[int]
    NEURAL_SAVED_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    CLAUDE5_CAPPED_FIELD_NUMBER: _ClassVar[int]
    CLAUDE5_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    CLAUDE5_CAP_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    NEURAL_API_APPS_FIELD_NUMBER: _ClassVar[int]
    spend_today_usd: float
    spend_month_usd: float
    runs_today: int
    runs_month: int
    running_now: int
    cap_month_usd: float
    booked_month_usd: float
    people: _containers.RepeatedCompositeFieldContainer[SpendByPerson]
    treads: _containers.RepeatedCompositeFieldContainer[SpendByTread]
    teams: _containers.RepeatedCompositeFieldContainer[SpendByTeam]
    kinds: _containers.RepeatedCompositeFieldContainer[SpendByKind]
    days: _containers.RepeatedCompositeFieldContainer[SpendByDay]
    books_on: bool
    cost_per_run: _containers.RepeatedCompositeFieldContainer[CostPerRunDay]
    neural_saved_month_usd: float
    claude5_capped: bool
    claude5_month_usd: float
    claude5_cap_month_usd: float
    neural_api_apps: _containers.RepeatedCompositeFieldContainer[SpendByApplication]
    def __init__(self, spend_today_usd: _Optional[float] = ..., spend_month_usd: _Optional[float] = ..., runs_today: _Optional[int] = ..., runs_month: _Optional[int] = ..., running_now: _Optional[int] = ..., cap_month_usd: _Optional[float] = ..., booked_month_usd: _Optional[float] = ..., people: _Optional[_Iterable[_Union[SpendByPerson, _Mapping]]] = ..., treads: _Optional[_Iterable[_Union[SpendByTread, _Mapping]]] = ..., teams: _Optional[_Iterable[_Union[SpendByTeam, _Mapping]]] = ..., kinds: _Optional[_Iterable[_Union[SpendByKind, _Mapping]]] = ..., days: _Optional[_Iterable[_Union[SpendByDay, _Mapping]]] = ..., books_on: bool = ..., cost_per_run: _Optional[_Iterable[_Union[CostPerRunDay, _Mapping]]] = ..., neural_saved_month_usd: _Optional[float] = ..., claude5_capped: bool = ..., claude5_month_usd: _Optional[float] = ..., claude5_cap_month_usd: _Optional[float] = ..., neural_api_apps: _Optional[_Iterable[_Union[SpendByApplication, _Mapping]]] = ...) -> None: ...

class SpendByApplication(_message.Message):
    __slots__ = ("application", "requests", "spend_today_usd", "spend_month_usd")
    APPLICATION_FIELD_NUMBER: _ClassVar[int]
    REQUESTS_FIELD_NUMBER: _ClassVar[int]
    SPEND_TODAY_USD_FIELD_NUMBER: _ClassVar[int]
    SPEND_MONTH_USD_FIELD_NUMBER: _ClassVar[int]
    application: str
    requests: int
    spend_today_usd: float
    spend_month_usd: float
    def __init__(self, application: _Optional[str] = ..., requests: _Optional[int] = ..., spend_today_usd: _Optional[float] = ..., spend_month_usd: _Optional[float] = ...) -> None: ...

class CostPerRunDay(_message.Message):
    __slots__ = ("day", "runs", "spend_usd", "cost_per_run_usd", "trailing_7d_usd")
    DAY_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    SPEND_USD_FIELD_NUMBER: _ClassVar[int]
    COST_PER_RUN_USD_FIELD_NUMBER: _ClassVar[int]
    TRAILING_7D_USD_FIELD_NUMBER: _ClassVar[int]
    day: str
    runs: int
    spend_usd: float
    cost_per_run_usd: float
    trailing_7d_usd: float
    def __init__(self, day: _Optional[str] = ..., runs: _Optional[int] = ..., spend_usd: _Optional[float] = ..., cost_per_run_usd: _Optional[float] = ..., trailing_7d_usd: _Optional[float] = ...) -> None: ...

class GetWorkspaceSpendRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetWorkspaceSpendResponse(_message.Message):
    __slots__ = ("spend", "can_manage")
    SPEND_FIELD_NUMBER: _ClassVar[int]
    CAN_MANAGE_FIELD_NUMBER: _ClassVar[int]
    spend: WorkspaceSpend
    can_manage: bool
    def __init__(self, spend: _Optional[_Union[WorkspaceSpend, _Mapping]] = ..., can_manage: bool = ...) -> None: ...

class GetTreadSwitchboardRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class GetTreadSwitchboardResponse(_message.Message):
    __slots__ = ("metrics", "settings", "can_manage", "workspace_auto")
    METRICS_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    CAN_MANAGE_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_AUTO_FIELD_NUMBER: _ClassVar[int]
    metrics: TreadMetrics
    settings: TreadSettings
    can_manage: bool
    workspace_auto: WorkspaceAuto
    def __init__(self, metrics: _Optional[_Union[TreadMetrics, _Mapping]] = ..., settings: _Optional[_Union[TreadSettings, _Mapping]] = ..., can_manage: bool = ..., workspace_auto: _Optional[_Union[WorkspaceAuto, _Mapping]] = ...) -> None: ...

class SetTreadSettingsRequest(_message.Message):
    __slots__ = ("channel_id", "settings")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    settings: TreadSettings
    def __init__(self, channel_id: _Optional[str] = ..., settings: _Optional[_Union[TreadSettings, _Mapping]] = ...) -> None: ...

class SetTreadSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: TreadSettings
    def __init__(self, settings: _Optional[_Union[TreadSettings, _Mapping]] = ...) -> None: ...

class GetRepoConnectionRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class GetRepoConnectionResponse(_message.Message):
    __slots__ = ("connection",)
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    connection: RepoConnection
    def __init__(self, connection: _Optional[_Union[RepoConnection, _Mapping]] = ...) -> None: ...

class StartGitHubConnectRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class StartGitHubConnectResponse(_message.Message):
    __slots__ = ("install_url",)
    INSTALL_URL_FIELD_NUMBER: _ClassVar[int]
    install_url: str
    def __init__(self, install_url: _Optional[str] = ...) -> None: ...

class BindRepoRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "base_branch", "toolchain")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BASE_BRANCH_FIELD_NUMBER: _ClassVar[int]
    TOOLCHAIN_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    base_branch: str
    toolchain: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., base_branch: _Optional[str] = ..., toolchain: _Optional[str] = ...) -> None: ...

class BindRepoResponse(_message.Message):
    __slots__ = ("binding",)
    BINDING_FIELD_NUMBER: _ClassVar[int]
    binding: RepoBinding
    def __init__(self, binding: _Optional[_Union[RepoBinding, _Mapping]] = ...) -> None: ...

class UnbindRepoRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class UnbindRepoResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TreadSecurity(_message.Message):
    __slots__ = ("channel_id", "repo", "state", "secrets", "vulns_critical", "vulns_high", "sha", "scanned_at")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    SECRETS_FIELD_NUMBER: _ClassVar[int]
    VULNS_CRITICAL_FIELD_NUMBER: _ClassVar[int]
    VULNS_HIGH_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    SCANNED_AT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    state: str
    secrets: int
    vulns_critical: int
    vulns_high: int
    sha: str
    scanned_at: _timestamp_pb2.Timestamp
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., state: _Optional[str] = ..., secrets: _Optional[int] = ..., vulns_critical: _Optional[int] = ..., vulns_high: _Optional[int] = ..., sha: _Optional[str] = ..., scanned_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class WorkspaceDeployment(_message.Message):
    __slots__ = ("channel_id", "channel_name", "deployment")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_NAME_FIELD_NUMBER: _ClassVar[int]
    DEPLOYMENT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    channel_name: str
    deployment: TreadDeployment
    def __init__(self, channel_id: _Optional[str] = ..., channel_name: _Optional[str] = ..., deployment: _Optional[_Union[TreadDeployment, _Mapping]] = ...) -> None: ...

class ListWorkspaceDeploymentsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListWorkspaceDeploymentsResponse(_message.Message):
    __slots__ = ("deployments",)
    DEPLOYMENTS_FIELD_NUMBER: _ClassVar[int]
    deployments: _containers.RepeatedCompositeFieldContainer[WorkspaceDeployment]
    def __init__(self, deployments: _Optional[_Iterable[_Union[WorkspaceDeployment, _Mapping]]] = ...) -> None: ...

class ListTreadSecurityRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListTreadSecurityResponse(_message.Message):
    __slots__ = ("treads",)
    TREADS_FIELD_NUMBER: _ClassVar[int]
    treads: _containers.RepeatedCompositeFieldContainer[TreadSecurity]
    def __init__(self, treads: _Optional[_Iterable[_Union[TreadSecurity, _Mapping]]] = ...) -> None: ...

class TreadDeployment(_message.Message):
    __slots__ = ("slug", "repo", "url", "awake", "updated_at", "managed", "workflow_present", "image_tag", "workflow_snippet")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    AWAKE_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    MANAGED_FIELD_NUMBER: _ClassVar[int]
    WORKFLOW_PRESENT_FIELD_NUMBER: _ClassVar[int]
    IMAGE_TAG_FIELD_NUMBER: _ClassVar[int]
    WORKFLOW_SNIPPET_FIELD_NUMBER: _ClassVar[int]
    slug: str
    repo: str
    url: str
    awake: bool
    updated_at: _timestamp_pb2.Timestamp
    managed: bool
    workflow_present: bool
    image_tag: str
    workflow_snippet: str
    def __init__(self, slug: _Optional[str] = ..., repo: _Optional[str] = ..., url: _Optional[str] = ..., awake: bool = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., managed: bool = ..., workflow_present: bool = ..., image_tag: _Optional[str] = ..., workflow_snippet: _Optional[str] = ...) -> None: ...

class CreateTreadRepoRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class CreateTreadRepoResponse(_message.Message):
    __slots__ = ("binding", "deployment")
    BINDING_FIELD_NUMBER: _ClassVar[int]
    DEPLOYMENT_FIELD_NUMBER: _ClassVar[int]
    binding: RepoBinding
    deployment: TreadDeployment
    def __init__(self, binding: _Optional[_Union[RepoBinding, _Mapping]] = ..., deployment: _Optional[_Union[TreadDeployment, _Mapping]] = ...) -> None: ...

class SetTreadDeploymentRequest(_message.Message):
    __slots__ = ("channel_id", "awake")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    AWAKE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    awake: bool
    def __init__(self, channel_id: _Optional[str] = ..., awake: bool = ...) -> None: ...

class SetTreadDeploymentResponse(_message.Message):
    __slots__ = ("deployment",)
    DEPLOYMENT_FIELD_NUMBER: _ClassVar[int]
    deployment: TreadDeployment
    def __init__(self, deployment: _Optional[_Union[TreadDeployment, _Mapping]] = ...) -> None: ...

class TreadPlanItem(_message.Message):
    __slots__ = ("key", "title", "status", "phase", "note")
    KEY_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PHASE_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    key: str
    title: str
    status: PlanItemStatus
    phase: str
    note: str
    def __init__(self, key: _Optional[str] = ..., title: _Optional[str] = ..., status: _Optional[_Union[PlanItemStatus, str]] = ..., phase: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class TreadPlan(_message.Message):
    __slots__ = ("channel_id", "title", "source", "items", "version", "first_total", "updated_at")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    FIRST_TOTAL_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    title: str
    source: str
    items: _containers.RepeatedCompositeFieldContainer[TreadPlanItem]
    version: int
    first_total: int
    updated_at: _timestamp_pb2.Timestamp
    def __init__(self, channel_id: _Optional[str] = ..., title: _Optional[str] = ..., source: _Optional[str] = ..., items: _Optional[_Iterable[_Union[TreadPlanItem, _Mapping]]] = ..., version: _Optional[int] = ..., first_total: _Optional[int] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetTreadPlanRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class GetTreadPlanResponse(_message.Message):
    __slots__ = ("plan",)
    PLAN_FIELD_NUMBER: _ClassVar[int]
    plan: TreadPlan
    def __init__(self, plan: _Optional[_Union[TreadPlan, _Mapping]] = ...) -> None: ...

class EnsureAgentTreadRequest(_message.Message):
    __slots__ = ("workspace_id", "name")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    name: str
    def __init__(self, workspace_id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class EnsureAgentTreadResponse(_message.Message):
    __slots__ = ("channel_id", "created")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    created: bool
    def __init__(self, channel_id: _Optional[str] = ..., created: bool = ...) -> None: ...

class CreateAgentWorkspaceRequest(_message.Message):
    __slots__ = ("requested_by", "name", "slug", "source_workspace_id")
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    SOURCE_WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    requested_by: str
    name: str
    slug: str
    source_workspace_id: str
    def __init__(self, requested_by: _Optional[str] = ..., name: _Optional[str] = ..., slug: _Optional[str] = ..., source_workspace_id: _Optional[str] = ...) -> None: ...

class CreateAgentWorkspaceResponse(_message.Message):
    __slots__ = ("workspace_id", "slug", "general_channel_id", "created")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    GENERAL_CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    general_channel_id: str
    created: bool
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., general_channel_id: _Optional[str] = ..., created: bool = ...) -> None: ...

class CreateAgentChannelRequest(_message.Message):
    __slots__ = ("workspace_id", "requested_by", "name", "purpose")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    requested_by: str
    name: str
    purpose: str
    def __init__(self, workspace_id: _Optional[str] = ..., requested_by: _Optional[str] = ..., name: _Optional[str] = ..., purpose: _Optional[str] = ...) -> None: ...

class CreateAgentChannelResponse(_message.Message):
    __slots__ = ("channel_id", "created")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    created: bool
    def __init__(self, channel_id: _Optional[str] = ..., created: bool = ...) -> None: ...

class MintAgentWorkspaceTokenRequest(_message.Message):
    __slots__ = ("workspace_id", "requested_by")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    requested_by: str
    def __init__(self, workspace_id: _Optional[str] = ..., requested_by: _Optional[str] = ...) -> None: ...

class MintAgentWorkspaceTokenResponse(_message.Message):
    __slots__ = ("token", "expires_at")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    token: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, token: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class RepoDelivery(_message.Message):
    __slots__ = ("repo", "mode", "switch_pull_request_url", "switch_status", "reason", "has_report_token", "report_url", "live_check_url", "tank_runners_available", "tank_runners_reason", "updated_at", "updated_by", "follows_default", "checks_mode", "checks_follows_default", "checks_report", "release_state", "release_pull_request_url")
    REPO_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    SWITCH_PULL_REQUEST_URL_FIELD_NUMBER: _ClassVar[int]
    SWITCH_STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    HAS_REPORT_TOKEN_FIELD_NUMBER: _ClassVar[int]
    REPORT_URL_FIELD_NUMBER: _ClassVar[int]
    LIVE_CHECK_URL_FIELD_NUMBER: _ClassVar[int]
    TANK_RUNNERS_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    TANK_RUNNERS_REASON_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_BY_FIELD_NUMBER: _ClassVar[int]
    FOLLOWS_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    CHECKS_MODE_FIELD_NUMBER: _ClassVar[int]
    CHECKS_FOLLOWS_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    CHECKS_REPORT_FIELD_NUMBER: _ClassVar[int]
    RELEASE_STATE_FIELD_NUMBER: _ClassVar[int]
    RELEASE_PULL_REQUEST_URL_FIELD_NUMBER: _ClassVar[int]
    repo: str
    mode: DeliveryMode
    switch_pull_request_url: str
    switch_status: str
    reason: str
    has_report_token: bool
    report_url: str
    live_check_url: str
    tank_runners_available: bool
    tank_runners_reason: str
    updated_at: _timestamp_pb2.Timestamp
    updated_by: str
    follows_default: bool
    checks_mode: ChecksMode
    checks_follows_default: bool
    checks_report: ChecksReport
    release_state: str
    release_pull_request_url: str
    def __init__(self, repo: _Optional[str] = ..., mode: _Optional[_Union[DeliveryMode, str]] = ..., switch_pull_request_url: _Optional[str] = ..., switch_status: _Optional[str] = ..., reason: _Optional[str] = ..., has_report_token: bool = ..., report_url: _Optional[str] = ..., live_check_url: _Optional[str] = ..., tank_runners_available: bool = ..., tank_runners_reason: _Optional[str] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_by: _Optional[str] = ..., follows_default: bool = ..., checks_mode: _Optional[_Union[ChecksMode, str]] = ..., checks_follows_default: bool = ..., checks_report: _Optional[_Union[ChecksReport, _Mapping]] = ..., release_state: _Optional[str] = ..., release_pull_request_url: _Optional[str] = ...) -> None: ...

class ChecksReport(_message.Message):
    __slots__ = ("runs", "passed", "p50_ms", "p95_ms", "wait_p50_ms", "wait_p95_ms", "flaky", "image", "image_source", "compare_tank_ms", "compare_own_ci_ms", "compare_sha", "cache_hits", "cache_misses", "last_at")
    RUNS_FIELD_NUMBER: _ClassVar[int]
    PASSED_FIELD_NUMBER: _ClassVar[int]
    P50_MS_FIELD_NUMBER: _ClassVar[int]
    P95_MS_FIELD_NUMBER: _ClassVar[int]
    WAIT_P50_MS_FIELD_NUMBER: _ClassVar[int]
    WAIT_P95_MS_FIELD_NUMBER: _ClassVar[int]
    FLAKY_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_SOURCE_FIELD_NUMBER: _ClassVar[int]
    COMPARE_TANK_MS_FIELD_NUMBER: _ClassVar[int]
    COMPARE_OWN_CI_MS_FIELD_NUMBER: _ClassVar[int]
    COMPARE_SHA_FIELD_NUMBER: _ClassVar[int]
    CACHE_HITS_FIELD_NUMBER: _ClassVar[int]
    CACHE_MISSES_FIELD_NUMBER: _ClassVar[int]
    LAST_AT_FIELD_NUMBER: _ClassVar[int]
    runs: int
    passed: int
    p50_ms: int
    p95_ms: int
    wait_p50_ms: int
    wait_p95_ms: int
    flaky: _containers.RepeatedCompositeFieldContainer[FlakyStep]
    image: str
    image_source: str
    compare_tank_ms: int
    compare_own_ci_ms: int
    compare_sha: str
    cache_hits: int
    cache_misses: int
    last_at: _timestamp_pb2.Timestamp
    def __init__(self, runs: _Optional[int] = ..., passed: _Optional[int] = ..., p50_ms: _Optional[int] = ..., p95_ms: _Optional[int] = ..., wait_p50_ms: _Optional[int] = ..., wait_p95_ms: _Optional[int] = ..., flaky: _Optional[_Iterable[_Union[FlakyStep, _Mapping]]] = ..., image: _Optional[str] = ..., image_source: _Optional[str] = ..., compare_tank_ms: _Optional[int] = ..., compare_own_ci_ms: _Optional[int] = ..., compare_sha: _Optional[str] = ..., cache_hits: _Optional[int] = ..., cache_misses: _Optional[int] = ..., last_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class FlakyStep(_message.Message):
    __slots__ = ("step", "flaky", "runs")
    STEP_FIELD_NUMBER: _ClassVar[int]
    FLAKY_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    step: str
    flaky: int
    runs: int
    def __init__(self, step: _Optional[str] = ..., flaky: _Optional[int] = ..., runs: _Optional[int] = ...) -> None: ...

class ListRepoDeliveryRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListRepoDeliveryResponse(_message.Message):
    __slots__ = ("repos", "workspace_default", "workspace_reason", "tank_runners_available", "tank_runners_reason", "workspace_checks_mode")
    REPOS_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_REASON_FIELD_NUMBER: _ClassVar[int]
    TANK_RUNNERS_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    TANK_RUNNERS_REASON_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_CHECKS_MODE_FIELD_NUMBER: _ClassVar[int]
    repos: _containers.RepeatedCompositeFieldContainer[RepoDelivery]
    workspace_default: DeliveryMode
    workspace_reason: str
    tank_runners_available: bool
    tank_runners_reason: str
    workspace_checks_mode: ChecksMode
    def __init__(self, repos: _Optional[_Iterable[_Union[RepoDelivery, _Mapping]]] = ..., workspace_default: _Optional[_Union[DeliveryMode, str]] = ..., workspace_reason: _Optional[str] = ..., tank_runners_available: bool = ..., tank_runners_reason: _Optional[str] = ..., workspace_checks_mode: _Optional[_Union[ChecksMode, str]] = ...) -> None: ...

class SetRepoDeliveryRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "mode", "rotate_report_token", "use_default", "checks_mode", "checks_use_default", "set_checks_image", "checks_image")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    ROTATE_REPORT_TOKEN_FIELD_NUMBER: _ClassVar[int]
    USE_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    CHECKS_MODE_FIELD_NUMBER: _ClassVar[int]
    CHECKS_USE_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    SET_CHECKS_IMAGE_FIELD_NUMBER: _ClassVar[int]
    CHECKS_IMAGE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    mode: DeliveryMode
    rotate_report_token: bool
    use_default: bool
    checks_mode: ChecksMode
    checks_use_default: bool
    set_checks_image: bool
    checks_image: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., mode: _Optional[_Union[DeliveryMode, str]] = ..., rotate_report_token: bool = ..., use_default: bool = ..., checks_mode: _Optional[_Union[ChecksMode, str]] = ..., checks_use_default: bool = ..., set_checks_image: bool = ..., checks_image: _Optional[str] = ...) -> None: ...

class SetRepoDeliveryResponse(_message.Message):
    __slots__ = ("repo", "report_token")
    REPO_FIELD_NUMBER: _ClassVar[int]
    REPORT_TOKEN_FIELD_NUMBER: _ClassVar[int]
    repo: RepoDelivery
    report_token: str
    def __init__(self, repo: _Optional[_Union[RepoDelivery, _Mapping]] = ..., report_token: _Optional[str] = ...) -> None: ...

class SetWorkspaceDeliveryRequest(_message.Message):
    __slots__ = ("workspace_id", "mode", "checks_mode")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    CHECKS_MODE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    mode: DeliveryMode
    checks_mode: ChecksMode
    def __init__(self, workspace_id: _Optional[str] = ..., mode: _Optional[_Union[DeliveryMode, str]] = ..., checks_mode: _Optional[_Union[ChecksMode, str]] = ...) -> None: ...

class SetWorkspaceDeliveryResponse(_message.Message):
    __slots__ = ("delivery",)
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    delivery: ListRepoDeliveryResponse
    def __init__(self, delivery: _Optional[_Union[ListRepoDeliveryResponse, _Mapping]] = ...) -> None: ...

class WorkspaceAuto(_message.Message):
    __slots__ = ("approve_plans", "merge_pull_requests", "updated_at", "updated_by", "treads_following", "treads_own")
    APPROVE_PLANS_FIELD_NUMBER: _ClassVar[int]
    MERGE_PULL_REQUESTS_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_BY_FIELD_NUMBER: _ClassVar[int]
    TREADS_FOLLOWING_FIELD_NUMBER: _ClassVar[int]
    TREADS_OWN_FIELD_NUMBER: _ClassVar[int]
    approve_plans: bool
    merge_pull_requests: bool
    updated_at: _timestamp_pb2.Timestamp
    updated_by: str
    treads_following: int
    treads_own: int
    def __init__(self, approve_plans: bool = ..., merge_pull_requests: bool = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_by: _Optional[str] = ..., treads_following: _Optional[int] = ..., treads_own: _Optional[int] = ...) -> None: ...

class GetWorkspaceAutoRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetWorkspaceAutoResponse(_message.Message):
    __slots__ = ("auto", "can_manage")
    AUTO_FIELD_NUMBER: _ClassVar[int]
    CAN_MANAGE_FIELD_NUMBER: _ClassVar[int]
    auto: WorkspaceAuto
    can_manage: bool
    def __init__(self, auto: _Optional[_Union[WorkspaceAuto, _Mapping]] = ..., can_manage: bool = ...) -> None: ...

class SetWorkspaceAutoRequest(_message.Message):
    __slots__ = ("workspace_id", "approve_plans", "merge_pull_requests")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    APPROVE_PLANS_FIELD_NUMBER: _ClassVar[int]
    MERGE_PULL_REQUESTS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    approve_plans: bool
    merge_pull_requests: bool
    def __init__(self, workspace_id: _Optional[str] = ..., approve_plans: bool = ..., merge_pull_requests: bool = ...) -> None: ...

class SetWorkspaceAutoResponse(_message.Message):
    __slots__ = ("auto",)
    AUTO_FIELD_NUMBER: _ClassVar[int]
    auto: WorkspaceAuto
    def __init__(self, auto: _Optional[_Union[WorkspaceAuto, _Mapping]] = ...) -> None: ...

class PredictedWork(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "thread_root_id", "task_id", "title", "summary", "source", "state", "repo", "branch", "preview_url", "migration_proof", "migration_ms", "created_at", "ready_at", "run_id", "source_task_id", "pr_url")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    TASK_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_URL_FIELD_NUMBER: _ClassVar[int]
    MIGRATION_PROOF_FIELD_NUMBER: _ClassVar[int]
    MIGRATION_MS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    READY_AT_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_TASK_ID_FIELD_NUMBER: _ClassVar[int]
    PR_URL_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    thread_root_id: str
    task_id: str
    title: str
    summary: str
    source: str
    state: str
    repo: str
    branch: str
    preview_url: str
    migration_proof: str
    migration_ms: int
    created_at: _timestamp_pb2.Timestamp
    ready_at: _timestamp_pb2.Timestamp
    run_id: str
    source_task_id: str
    pr_url: str
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., task_id: _Optional[str] = ..., title: _Optional[str] = ..., summary: _Optional[str] = ..., source: _Optional[str] = ..., state: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ..., preview_url: _Optional[str] = ..., migration_proof: _Optional[str] = ..., migration_ms: _Optional[int] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ready_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., run_id: _Optional[str] = ..., source_task_id: _Optional[str] = ..., pr_url: _Optional[str] = ...) -> None: ...

class ListPredictedWorkRequest(_message.Message):
    __slots__ = ("workspace_id", "task_id", "thread_root_id", "include_closed")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TASK_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_CLOSED_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    task_id: str
    thread_root_id: str
    include_closed: bool
    def __init__(self, workspace_id: _Optional[str] = ..., task_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., include_closed: bool = ...) -> None: ...

class ListPredictedWorkResponse(_message.Message):
    __slots__ = ("work", "addon", "offered_30d", "taken_30d")
    WORK_FIELD_NUMBER: _ClassVar[int]
    ADDON_FIELD_NUMBER: _ClassVar[int]
    OFFERED_30D_FIELD_NUMBER: _ClassVar[int]
    TAKEN_30D_FIELD_NUMBER: _ClassVar[int]
    work: _containers.RepeatedCompositeFieldContainer[PredictedWork]
    addon: bool
    offered_30d: int
    taken_30d: int
    def __init__(self, work: _Optional[_Iterable[_Union[PredictedWork, _Mapping]]] = ..., addon: bool = ..., offered_30d: _Optional[int] = ..., taken_30d: _Optional[int] = ...) -> None: ...

class DismissPredictedWorkRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class DismissPredictedWorkResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TakePredictedWorkRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class TakePredictedWorkResponse(_message.Message):
    __slots__ = ("channel_id", "thread_root_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    thread_root_id: str
    def __init__(self, channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ...) -> None: ...
