from google.protobuf import struct_pb2 as _struct_pb2
from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.agent.v1 import agent_pb2 as _agent_pb2
from tank.apps.v1 import apps_pb2 as _apps_pb2
from tank.assets.v1 import assets_pb2 as _assets_pb2
from tank.blocks.v1 import blocks_pb2 as _blocks_pb2
from tank.board.v1 import board_pb2 as _board_pb2
from tank.books.v1 import books_pb2 as _books_pb2
from tank.canvas.v1 import canvas_pb2 as _canvas_pb2
from tank.gallery.v1 import gallery_pb2 as _gallery_pb2
from tank.guardrails.v1 import guardrails_pb2 as _guardrails_pb2
from tank.infra.v1 import infra_pb2 as _infra_pb2
from tank.neural.v1 import neural_pb2 as _neural_pb2
from tank.social.v1 import social_pb2 as _social_pb2
from tank.vision.v1 import vision_pb2 as _vision_pb2
from tank.workspace.v1 import workspace_pb2 as _workspace_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RunPhase(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RUN_PHASE_UNSPECIFIED: _ClassVar[RunPhase]
    RUN_PHASE_PLANNING: _ClassVar[RunPhase]
    RUN_PHASE_IMPLEMENTING: _ClassVar[RunPhase]

class RunEventKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RUN_EVENT_KIND_UNSPECIFIED: _ClassVar[RunEventKind]
    RUN_EVENT_KIND_ASSISTANT_DELTA: _ClassVar[RunEventKind]
    RUN_EVENT_KIND_TOOL_CALL: _ClassVar[RunEventKind]
    RUN_EVENT_KIND_TOOL_RESULT: _ClassVar[RunEventKind]
    RUN_EVENT_KIND_PERMISSION_REQUEST: _ClassVar[RunEventKind]
    RUN_EVENT_KIND_RESULT: _ClassVar[RunEventKind]
    RUN_EVENT_KIND_USAGE: _ClassVar[RunEventKind]
    RUN_EVENT_KIND_STATUS: _ClassVar[RunEventKind]
    RUN_EVENT_KIND_LOG: _ClassVar[RunEventKind]

class InboxKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INBOX_KIND_UNSPECIFIED: _ClassVar[InboxKind]
    INBOX_KIND_STEER: _ClassVar[InboxKind]
    INBOX_KIND_APPROVAL: _ClassVar[InboxKind]
    INBOX_KIND_ANSWER: _ClassVar[InboxKind]
    INBOX_KIND_CANCEL: _ClassVar[InboxKind]
    INBOX_KIND_HANDOFF: _ClassVar[InboxKind]

class WarmState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    WARM_STATE_UNSPECIFIED: _ClassVar[WarmState]
    WARM_STATE_WAITING: _ClassVar[WarmState]
    WARM_STATE_CLAIMED: _ClassVar[WarmState]
    WARM_STATE_OVER: _ClassVar[WarmState]

class ActivityKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ACTIVITY_KIND_UNSPECIFIED: _ClassVar[ActivityKind]
    ACTIVITY_KIND_WORKSPACE_OPENED: _ClassVar[ActivityKind]
    ACTIVITY_KIND_TREAD_OPENED: _ClassVar[ActivityKind]
    ACTIVITY_KIND_PRESENT: _ClassVar[ActivityKind]
    ACTIVITY_KIND_TYPING: _ClassVar[ActivityKind]
    ACTIVITY_KIND_TASK_QUEUED: _ClassVar[ActivityKind]
RUN_PHASE_UNSPECIFIED: RunPhase
RUN_PHASE_PLANNING: RunPhase
RUN_PHASE_IMPLEMENTING: RunPhase
RUN_EVENT_KIND_UNSPECIFIED: RunEventKind
RUN_EVENT_KIND_ASSISTANT_DELTA: RunEventKind
RUN_EVENT_KIND_TOOL_CALL: RunEventKind
RUN_EVENT_KIND_TOOL_RESULT: RunEventKind
RUN_EVENT_KIND_PERMISSION_REQUEST: RunEventKind
RUN_EVENT_KIND_RESULT: RunEventKind
RUN_EVENT_KIND_USAGE: RunEventKind
RUN_EVENT_KIND_STATUS: RunEventKind
RUN_EVENT_KIND_LOG: RunEventKind
INBOX_KIND_UNSPECIFIED: InboxKind
INBOX_KIND_STEER: InboxKind
INBOX_KIND_APPROVAL: InboxKind
INBOX_KIND_ANSWER: InboxKind
INBOX_KIND_CANCEL: InboxKind
INBOX_KIND_HANDOFF: InboxKind
WARM_STATE_UNSPECIFIED: WarmState
WARM_STATE_WAITING: WarmState
WARM_STATE_CLAIMED: WarmState
WARM_STATE_OVER: WarmState
ACTIVITY_KIND_UNSPECIFIED: ActivityKind
ACTIVITY_KIND_WORKSPACE_OPENED: ActivityKind
ACTIVITY_KIND_TREAD_OPENED: ActivityKind
ACTIVITY_KIND_PRESENT: ActivityKind
ACTIVITY_KIND_TYPING: ActivityKind
ACTIVITY_KIND_TASK_QUEUED: ActivityKind

class Attachment(_message.Message):
    __slots__ = ("file_id", "name", "mime", "size", "message_id")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MIME_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    name: str
    mime: str
    size: int
    message_id: str
    def __init__(self, file_id: _Optional[str] = ..., name: _Optional[str] = ..., mime: _Optional[str] = ..., size: _Optional[int] = ..., message_id: _Optional[str] = ...) -> None: ...

class ThreadMessage(_message.Message):
    __slots__ = ("message_id", "author_id", "author_name", "author_kind", "text", "created_at", "attachments")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    author_id: str
    author_name: str
    author_kind: str
    text: str
    created_at: _timestamp_pb2.Timestamp
    attachments: _containers.RepeatedCompositeFieldContainer[Attachment]
    def __init__(self, message_id: _Optional[str] = ..., author_id: _Optional[str] = ..., author_name: _Optional[str] = ..., author_kind: _Optional[str] = ..., text: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., attachments: _Optional[_Iterable[_Union[Attachment, _Mapping]]] = ...) -> None: ...

class PolicySummary(_message.Message):
    __slots__ = ("mode", "tools_deny", "network_allowed_hosts", "default_model", "subagent_model", "max_turns", "max_budget_usd", "rules", "tools_gate_destructive", "model_locked")
    MODE_FIELD_NUMBER: _ClassVar[int]
    TOOLS_DENY_FIELD_NUMBER: _ClassVar[int]
    NETWORK_ALLOWED_HOSTS_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_MODEL_FIELD_NUMBER: _ClassVar[int]
    SUBAGENT_MODEL_FIELD_NUMBER: _ClassVar[int]
    MAX_TURNS_FIELD_NUMBER: _ClassVar[int]
    MAX_BUDGET_USD_FIELD_NUMBER: _ClassVar[int]
    RULES_FIELD_NUMBER: _ClassVar[int]
    TOOLS_GATE_DESTRUCTIVE_FIELD_NUMBER: _ClassVar[int]
    MODEL_LOCKED_FIELD_NUMBER: _ClassVar[int]
    mode: str
    tools_deny: _containers.RepeatedScalarFieldContainer[str]
    network_allowed_hosts: _containers.RepeatedScalarFieldContainer[str]
    default_model: str
    subagent_model: str
    max_turns: int
    max_budget_usd: float
    rules: _containers.RepeatedScalarFieldContainer[str]
    tools_gate_destructive: _containers.RepeatedScalarFieldContainer[str]
    model_locked: bool
    def __init__(self, mode: _Optional[str] = ..., tools_deny: _Optional[_Iterable[str]] = ..., network_allowed_hosts: _Optional[_Iterable[str]] = ..., default_model: _Optional[str] = ..., subagent_model: _Optional[str] = ..., max_turns: _Optional[int] = ..., max_budget_usd: _Optional[float] = ..., rules: _Optional[_Iterable[str]] = ..., tools_gate_destructive: _Optional[_Iterable[str]] = ..., model_locked: bool = ...) -> None: ...

class ApprovedPlan(_message.Message):
    __slots__ = ("plan_hash", "summary", "steps", "risks", "approved_by", "approved_at", "feedback")
    PLAN_HASH_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    RISKS_FIELD_NUMBER: _ClassVar[int]
    APPROVED_BY_FIELD_NUMBER: _ClassVar[int]
    APPROVED_AT_FIELD_NUMBER: _ClassVar[int]
    FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    plan_hash: str
    summary: str
    steps: _containers.RepeatedCompositeFieldContainer[_blocks_pb2.PlanStep]
    risks: _containers.RepeatedScalarFieldContainer[str]
    approved_by: str
    approved_at: _timestamp_pb2.Timestamp
    feedback: str
    def __init__(self, plan_hash: _Optional[str] = ..., summary: _Optional[str] = ..., steps: _Optional[_Iterable[_Union[_blocks_pb2.PlanStep, _Mapping]]] = ..., risks: _Optional[_Iterable[str]] = ..., approved_by: _Optional[str] = ..., approved_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., feedback: _Optional[str] = ...) -> None: ...

class RunContext(_message.Message):
    __slots__ = ("run_id", "workspace_id", "channel_id", "thread_root_id", "agent_id", "agent_name", "requested_by", "phase", "instructions", "thread_excerpt", "repo", "base_branch", "branch", "toolchain", "policy", "operating_rules", "approved_plan", "sdk_session_id", "workspace_dir", "git_remote_url", "attachments", "repo_access", "product_run", "channel_purpose", "channel_goal", "agent_title", "agent_skill", "skip_neural_knowledge", "task_class", "workbench_board_id", "tread_brief", "tread_plan", "mode", "team", "parent_run_id", "handoff", "envelope_left", "git_proxy_url", "guardrails", "infra_connections", "test_logins", "standby", "preview_env", "preview_ca_pem", "bug_fix", "reproduce_first", "thread_memory", "acceptance_first", "router_project")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_NAME_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    PHASE_FIELD_NUMBER: _ClassVar[int]
    INSTRUCTIONS_FIELD_NUMBER: _ClassVar[int]
    THREAD_EXCERPT_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BASE_BRANCH_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    TOOLCHAIN_FIELD_NUMBER: _ClassVar[int]
    POLICY_FIELD_NUMBER: _ClassVar[int]
    OPERATING_RULES_FIELD_NUMBER: _ClassVar[int]
    APPROVED_PLAN_FIELD_NUMBER: _ClassVar[int]
    SDK_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_DIR_FIELD_NUMBER: _ClassVar[int]
    GIT_REMOTE_URL_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    REPO_ACCESS_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_RUN_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_PURPOSE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_GOAL_FIELD_NUMBER: _ClassVar[int]
    AGENT_TITLE_FIELD_NUMBER: _ClassVar[int]
    AGENT_SKILL_FIELD_NUMBER: _ClassVar[int]
    SKIP_NEURAL_KNOWLEDGE_FIELD_NUMBER: _ClassVar[int]
    TASK_CLASS_FIELD_NUMBER: _ClassVar[int]
    WORKBENCH_BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    TREAD_BRIEF_FIELD_NUMBER: _ClassVar[int]
    TREAD_PLAN_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    TEAM_FIELD_NUMBER: _ClassVar[int]
    PARENT_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    HANDOFF_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_LEFT_FIELD_NUMBER: _ClassVar[int]
    GIT_PROXY_URL_FIELD_NUMBER: _ClassVar[int]
    GUARDRAILS_FIELD_NUMBER: _ClassVar[int]
    INFRA_CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    TEST_LOGINS_FIELD_NUMBER: _ClassVar[int]
    STANDBY_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_ENV_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_CA_PEM_FIELD_NUMBER: _ClassVar[int]
    BUG_FIX_FIELD_NUMBER: _ClassVar[int]
    REPRODUCE_FIRST_FIELD_NUMBER: _ClassVar[int]
    THREAD_MEMORY_FIELD_NUMBER: _ClassVar[int]
    ACCEPTANCE_FIRST_FIELD_NUMBER: _ClassVar[int]
    ROUTER_PROJECT_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    workspace_id: str
    channel_id: str
    thread_root_id: str
    agent_id: str
    agent_name: str
    requested_by: str
    phase: RunPhase
    instructions: str
    thread_excerpt: _containers.RepeatedCompositeFieldContainer[ThreadMessage]
    repo: str
    base_branch: str
    branch: str
    toolchain: str
    policy: PolicySummary
    operating_rules: str
    approved_plan: ApprovedPlan
    sdk_session_id: str
    workspace_dir: str
    git_remote_url: str
    attachments: _containers.RepeatedCompositeFieldContainer[Attachment]
    repo_access: _containers.RepeatedCompositeFieldContainer[RepoAccess]
    product_run: bool
    channel_purpose: str
    channel_goal: str
    agent_title: str
    agent_skill: str
    skip_neural_knowledge: bool
    task_class: str
    workbench_board_id: str
    tread_brief: str
    tread_plan: _agent_pb2.TreadPlan
    mode: str
    team: TeamContext
    parent_run_id: str
    handoff: Handoff
    envelope_left: Envelope
    git_proxy_url: str
    guardrails: _containers.RepeatedCompositeFieldContainer[_guardrails_pb2.Guardrail]
    infra_connections: _containers.RepeatedCompositeFieldContainer[InfraConnectionBrief]
    test_logins: _containers.RepeatedCompositeFieldContainer[TestLoginBrief]
    standby: bool
    preview_env: _containers.RepeatedCompositeFieldContainer[PreviewSecretEnv]
    preview_ca_pem: str
    bug_fix: bool
    reproduce_first: str
    thread_memory: str
    acceptance_first: str
    router_project: str
    def __init__(self, run_id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., agent_name: _Optional[str] = ..., requested_by: _Optional[str] = ..., phase: _Optional[_Union[RunPhase, str]] = ..., instructions: _Optional[str] = ..., thread_excerpt: _Optional[_Iterable[_Union[ThreadMessage, _Mapping]]] = ..., repo: _Optional[str] = ..., base_branch: _Optional[str] = ..., branch: _Optional[str] = ..., toolchain: _Optional[str] = ..., policy: _Optional[_Union[PolicySummary, _Mapping]] = ..., operating_rules: _Optional[str] = ..., approved_plan: _Optional[_Union[ApprovedPlan, _Mapping]] = ..., sdk_session_id: _Optional[str] = ..., workspace_dir: _Optional[str] = ..., git_remote_url: _Optional[str] = ..., attachments: _Optional[_Iterable[_Union[Attachment, _Mapping]]] = ..., repo_access: _Optional[_Iterable[_Union[RepoAccess, _Mapping]]] = ..., product_run: bool = ..., channel_purpose: _Optional[str] = ..., channel_goal: _Optional[str] = ..., agent_title: _Optional[str] = ..., agent_skill: _Optional[str] = ..., skip_neural_knowledge: bool = ..., task_class: _Optional[str] = ..., workbench_board_id: _Optional[str] = ..., tread_brief: _Optional[str] = ..., tread_plan: _Optional[_Union[_agent_pb2.TreadPlan, _Mapping]] = ..., mode: _Optional[str] = ..., team: _Optional[_Union[TeamContext, _Mapping]] = ..., parent_run_id: _Optional[str] = ..., handoff: _Optional[_Union[Handoff, _Mapping]] = ..., envelope_left: _Optional[_Union[Envelope, _Mapping]] = ..., git_proxy_url: _Optional[str] = ..., guardrails: _Optional[_Iterable[_Union[_guardrails_pb2.Guardrail, _Mapping]]] = ..., infra_connections: _Optional[_Iterable[_Union[InfraConnectionBrief, _Mapping]]] = ..., test_logins: _Optional[_Iterable[_Union[TestLoginBrief, _Mapping]]] = ..., standby: bool = ..., preview_env: _Optional[_Iterable[_Union[PreviewSecretEnv, _Mapping]]] = ..., preview_ca_pem: _Optional[str] = ..., bug_fix: bool = ..., reproduce_first: _Optional[str] = ..., thread_memory: _Optional[str] = ..., acceptance_first: _Optional[str] = ..., router_project: _Optional[str] = ...) -> None: ...

class PreviewSecretEnv(_message.Message):
    __slots__ = ("name", "value", "kind", "hosts")
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    HOSTS_FIELD_NUMBER: _ClassVar[int]
    name: str
    value: str
    kind: str
    hosts: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, name: _Optional[str] = ..., value: _Optional[str] = ..., kind: _Optional[str] = ..., hosts: _Optional[_Iterable[str]] = ...) -> None: ...

class PreviewSecret(_message.Message):
    __slots__ = ("name", "kind", "hosts", "in_body", "is_set", "updated_at")
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    HOSTS_FIELD_NUMBER: _ClassVar[int]
    IN_BODY_FIELD_NUMBER: _ClassVar[int]
    IS_SET_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    name: str
    kind: str
    hosts: _containers.RepeatedScalarFieldContainer[str]
    in_body: bool
    is_set: bool
    updated_at: _timestamp_pb2.Timestamp
    def __init__(self, name: _Optional[str] = ..., kind: _Optional[str] = ..., hosts: _Optional[_Iterable[str]] = ..., in_body: bool = ..., is_set: bool = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListPreviewSecretsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListPreviewSecretsResponse(_message.Message):
    __slots__ = ("secrets",)
    SECRETS_FIELD_NUMBER: _ClassVar[int]
    secrets: _containers.RepeatedCompositeFieldContainer[PreviewSecret]
    def __init__(self, secrets: _Optional[_Iterable[_Union[PreviewSecret, _Mapping]]] = ...) -> None: ...

class PutPreviewSecretRequest(_message.Message):
    __slots__ = ("workspace_id", "secret", "value", "requested_by")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SECRET_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    secret: PreviewSecret
    value: str
    requested_by: str
    def __init__(self, workspace_id: _Optional[str] = ..., secret: _Optional[_Union[PreviewSecret, _Mapping]] = ..., value: _Optional[str] = ..., requested_by: _Optional[str] = ...) -> None: ...

class PutPreviewSecretResponse(_message.Message):
    __slots__ = ("secret",)
    SECRET_FIELD_NUMBER: _ClassVar[int]
    secret: PreviewSecret
    def __init__(self, secret: _Optional[_Union[PreviewSecret, _Mapping]] = ...) -> None: ...

class DeletePreviewSecretRequest(_message.Message):
    __slots__ = ("workspace_id", "name", "requested_by")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    name: str
    requested_by: str
    def __init__(self, workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., requested_by: _Optional[str] = ...) -> None: ...

class DeletePreviewSecretResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TeamContext(_message.Message):
    __slots__ = ("team_id", "name", "handle", "purpose", "members", "member_id", "coordinator", "board_id", "paused", "cap_note", "memory")
    TEAM_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
    COORDINATOR_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    PAUSED_FIELD_NUMBER: _ClassVar[int]
    CAP_NOTE_FIELD_NUMBER: _ClassVar[int]
    MEMORY_FIELD_NUMBER: _ClassVar[int]
    team_id: str
    name: str
    handle: str
    purpose: str
    members: _containers.RepeatedCompositeFieldContainer[TeamMember]
    member_id: str
    coordinator: bool
    board_id: str
    paused: bool
    cap_note: str
    memory: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, team_id: _Optional[str] = ..., name: _Optional[str] = ..., handle: _Optional[str] = ..., purpose: _Optional[str] = ..., members: _Optional[_Iterable[_Union[TeamMember, _Mapping]]] = ..., member_id: _Optional[str] = ..., coordinator: bool = ..., board_id: _Optional[str] = ..., paused: bool = ..., cap_note: _Optional[str] = ..., memory: _Optional[_Iterable[str]] = ...) -> None: ...

class ClaimItem(_message.Message):
    __slots__ = ("kind", "key")
    KIND_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    kind: str
    key: str
    def __init__(self, kind: _Optional[str] = ..., key: _Optional[str] = ...) -> None: ...

class HeldClaim(_message.Message):
    __slots__ = ("item", "run_id", "title", "ask", "since")
    ITEM_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ASK_FIELD_NUMBER: _ClassVar[int]
    SINCE_FIELD_NUMBER: _ClassVar[int]
    item: ClaimItem
    run_id: str
    title: str
    ask: str
    since: _timestamp_pb2.Timestamp
    def __init__(self, item: _Optional[_Union[ClaimItem, _Mapping]] = ..., run_id: _Optional[str] = ..., title: _Optional[str] = ..., ask: _Optional[str] = ..., since: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ClaimRequest(_message.Message):
    __slots__ = ("items", "note")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[ClaimItem]
    note: str
    def __init__(self, items: _Optional[_Iterable[_Union[ClaimItem, _Mapping]]] = ..., note: _Optional[str] = ...) -> None: ...

class ClaimResponse(_message.Message):
    __slots__ = ("granted", "held")
    GRANTED_FIELD_NUMBER: _ClassVar[int]
    HELD_FIELD_NUMBER: _ClassVar[int]
    granted: _containers.RepeatedCompositeFieldContainer[ClaimItem]
    held: _containers.RepeatedCompositeFieldContainer[HeldClaim]
    def __init__(self, granted: _Optional[_Iterable[_Union[ClaimItem, _Mapping]]] = ..., held: _Optional[_Iterable[_Union[HeldClaim, _Mapping]]] = ...) -> None: ...

class ReleaseClaimsRequest(_message.Message):
    __slots__ = ("items",)
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[ClaimItem]
    def __init__(self, items: _Optional[_Iterable[_Union[ClaimItem, _Mapping]]] = ...) -> None: ...

class ReleaseClaimsResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CheckClaimRequest(_message.Message):
    __slots__ = ("item",)
    ITEM_FIELD_NUMBER: _ClassVar[int]
    item: ClaimItem
    def __init__(self, item: _Optional[_Union[ClaimItem, _Mapping]] = ...) -> None: ...

class CheckClaimResponse(_message.Message):
    __slots__ = ("ok", "held")
    OK_FIELD_NUMBER: _ClassVar[int]
    HELD_FIELD_NUMBER: _ClassVar[int]
    ok: bool
    held: HeldClaim
    def __init__(self, ok: bool = ..., held: _Optional[_Union[HeldClaim, _Mapping]] = ...) -> None: ...

class ListClaimsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListClaimsResponse(_message.Message):
    __slots__ = ("mine", "others")
    MINE_FIELD_NUMBER: _ClassVar[int]
    OTHERS_FIELD_NUMBER: _ClassVar[int]
    mine: _containers.RepeatedCompositeFieldContainer[HeldClaim]
    others: _containers.RepeatedCompositeFieldContainer[HeldClaim]
    def __init__(self, mine: _Optional[_Iterable[_Union[HeldClaim, _Mapping]]] = ..., others: _Optional[_Iterable[_Union[HeldClaim, _Mapping]]] = ...) -> None: ...

class TeamMember(_message.Message):
    __slots__ = ("member_id", "agent_id", "title", "handle", "coordinator", "triggers", "delegate", "delegate_to", "envelope", "enabled", "is_me", "person", "user_id", "record")
    MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    COORDINATOR_FIELD_NUMBER: _ClassVar[int]
    TRIGGERS_FIELD_NUMBER: _ClassVar[int]
    DELEGATE_FIELD_NUMBER: _ClassVar[int]
    DELEGATE_TO_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    IS_ME_FIELD_NUMBER: _ClassVar[int]
    PERSON_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    RECORD_FIELD_NUMBER: _ClassVar[int]
    member_id: str
    agent_id: str
    title: str
    handle: str
    coordinator: bool
    triggers: _containers.RepeatedScalarFieldContainer[str]
    delegate: bool
    delegate_to: _containers.RepeatedScalarFieldContainer[str]
    envelope: Envelope
    enabled: bool
    is_me: bool
    person: bool
    user_id: str
    record: str
    def __init__(self, member_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., title: _Optional[str] = ..., handle: _Optional[str] = ..., coordinator: bool = ..., triggers: _Optional[_Iterable[str]] = ..., delegate: bool = ..., delegate_to: _Optional[_Iterable[str]] = ..., envelope: _Optional[_Union[Envelope, _Mapping]] = ..., enabled: bool = ..., is_me: bool = ..., person: bool = ..., user_id: _Optional[str] = ..., record: _Optional[str] = ...) -> None: ...

class Envelope(_message.Message):
    __slots__ = ("usd", "turns", "minutes")
    USD_FIELD_NUMBER: _ClassVar[int]
    TURNS_FIELD_NUMBER: _ClassVar[int]
    MINUTES_FIELD_NUMBER: _ClassVar[int]
    usd: float
    turns: int
    minutes: int
    def __init__(self, usd: _Optional[float] = ..., turns: _Optional[int] = ..., minutes: _Optional[int] = ...) -> None: ...

class Handoff(_message.Message):
    __slots__ = ("ask", "return_shape", "acceptance_check", "envelope", "from_title", "to_title")
    ASK_FIELD_NUMBER: _ClassVar[int]
    RETURN_SHAPE_FIELD_NUMBER: _ClassVar[int]
    ACCEPTANCE_CHECK_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    FROM_TITLE_FIELD_NUMBER: _ClassVar[int]
    TO_TITLE_FIELD_NUMBER: _ClassVar[int]
    ask: str
    return_shape: str
    acceptance_check: str
    envelope: Envelope
    from_title: str
    to_title: str
    def __init__(self, ask: _Optional[str] = ..., return_shape: _Optional[str] = ..., acceptance_check: _Optional[str] = ..., envelope: _Optional[_Union[Envelope, _Mapping]] = ..., from_title: _Optional[str] = ..., to_title: _Optional[str] = ...) -> None: ...

class HandoffStatus(_message.Message):
    __slots__ = ("child_run_id", "member_id", "title", "handle", "state", "cost_usd", "envelope", "handoff", "result", "thread_root_id", "verdict", "verdict_note", "quorum_with", "person_user_id", "deadline")
    CHILD_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    MEMBER_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    HANDOFF_FIELD_NUMBER: _ClassVar[int]
    RESULT_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    VERDICT_FIELD_NUMBER: _ClassVar[int]
    VERDICT_NOTE_FIELD_NUMBER: _ClassVar[int]
    QUORUM_WITH_FIELD_NUMBER: _ClassVar[int]
    PERSON_USER_ID_FIELD_NUMBER: _ClassVar[int]
    DEADLINE_FIELD_NUMBER: _ClassVar[int]
    child_run_id: str
    member_id: str
    title: str
    handle: str
    state: str
    cost_usd: float
    envelope: Envelope
    handoff: Handoff
    result: str
    thread_root_id: str
    verdict: str
    verdict_note: str
    quorum_with: str
    person_user_id: str
    deadline: _timestamp_pb2.Timestamp
    def __init__(self, child_run_id: _Optional[str] = ..., member_id: _Optional[str] = ..., title: _Optional[str] = ..., handle: _Optional[str] = ..., state: _Optional[str] = ..., cost_usd: _Optional[float] = ..., envelope: _Optional[_Union[Envelope, _Mapping]] = ..., handoff: _Optional[_Union[Handoff, _Mapping]] = ..., result: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., verdict: _Optional[str] = ..., verdict_note: _Optional[str] = ..., quorum_with: _Optional[str] = ..., person_user_id: _Optional[str] = ..., deadline: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class DelegateRequest(_message.Message):
    __slots__ = ("member_handle", "ask", "return_shape", "acceptance_check", "envelope", "quorum_handle", "deadline_minutes")
    MEMBER_HANDLE_FIELD_NUMBER: _ClassVar[int]
    ASK_FIELD_NUMBER: _ClassVar[int]
    RETURN_SHAPE_FIELD_NUMBER: _ClassVar[int]
    ACCEPTANCE_CHECK_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    QUORUM_HANDLE_FIELD_NUMBER: _ClassVar[int]
    DEADLINE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    member_handle: str
    ask: str
    return_shape: str
    acceptance_check: str
    envelope: Envelope
    quorum_handle: str
    deadline_minutes: int
    def __init__(self, member_handle: _Optional[str] = ..., ask: _Optional[str] = ..., return_shape: _Optional[str] = ..., acceptance_check: _Optional[str] = ..., envelope: _Optional[_Union[Envelope, _Mapping]] = ..., quorum_handle: _Optional[str] = ..., deadline_minutes: _Optional[int] = ...) -> None: ...

class DelegateResponse(_message.Message):
    __slots__ = ("child_run_id", "thread_root_id", "envelope", "envelope_left", "quorum_child_run_id", "already")
    CHILD_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_LEFT_FIELD_NUMBER: _ClassVar[int]
    QUORUM_CHILD_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    ALREADY_FIELD_NUMBER: _ClassVar[int]
    child_run_id: str
    thread_root_id: str
    envelope: Envelope
    envelope_left: Envelope
    quorum_child_run_id: str
    already: str
    def __init__(self, child_run_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., envelope: _Optional[_Union[Envelope, _Mapping]] = ..., envelope_left: _Optional[_Union[Envelope, _Mapping]] = ..., quorum_child_run_id: _Optional[str] = ..., already: _Optional[str] = ...) -> None: ...

class AcceptHandoffRequest(_message.Message):
    __slots__ = ("child_run_id", "accepted", "note")
    CHILD_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    child_run_id: str
    accepted: bool
    note: str
    def __init__(self, child_run_id: _Optional[str] = ..., accepted: bool = ..., note: _Optional[str] = ...) -> None: ...

class AcceptHandoffResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListHandoffsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListHandoffsResponse(_message.Message):
    __slots__ = ("handoffs", "envelope_left")
    HANDOFFS_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_LEFT_FIELD_NUMBER: _ClassVar[int]
    handoffs: _containers.RepeatedCompositeFieldContainer[HandoffStatus]
    envelope_left: Envelope
    def __init__(self, handoffs: _Optional[_Iterable[_Union[HandoffStatus, _Mapping]]] = ..., envelope_left: _Optional[_Union[Envelope, _Mapping]] = ...) -> None: ...

class GetRunContextRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetRunContextResponse(_message.Message):
    __slots__ = ("context",)
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    context: RunContext
    def __init__(self, context: _Optional[_Union[RunContext, _Mapping]] = ...) -> None: ...

class RepoAccess(_message.Message):
    __slots__ = ("repo", "access")
    REPO_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    repo: str
    access: str
    def __init__(self, repo: _Optional[str] = ..., access: _Optional[str] = ...) -> None: ...

class GetGitCredentialRequest(_message.Message):
    __slots__ = ("scope", "repo")
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    scope: str
    repo: str
    def __init__(self, scope: _Optional[str] = ..., repo: _Optional[str] = ...) -> None: ...

class GetGitCredentialResponse(_message.Message):
    __slots__ = ("username", "password", "expires_at", "remote_url")
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    REMOTE_URL_FIELD_NUMBER: _ClassVar[int]
    username: str
    password: str
    expires_at: _timestamp_pb2.Timestamp
    remote_url: str
    def __init__(self, username: _Optional[str] = ..., password: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., remote_url: _Optional[str] = ...) -> None: ...

class PushBranchRequest(_message.Message):
    __slots__ = ("branch", "wip", "repo", "head_sha", "chunk")
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    WIP_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    CHUNK_FIELD_NUMBER: _ClassVar[int]
    branch: str
    wip: bool
    repo: str
    head_sha: str
    chunk: bytes
    def __init__(self, branch: _Optional[str] = ..., wip: bool = ..., repo: _Optional[str] = ..., head_sha: _Optional[str] = ..., chunk: _Optional[bytes] = ...) -> None: ...

class PushBranchResponse(_message.Message):
    __slots__ = ("head_sha", "ref", "refused", "changed_files")
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    CHANGED_FILES_FIELD_NUMBER: _ClassVar[int]
    head_sha: str
    ref: str
    refused: str
    changed_files: int
    def __init__(self, head_sha: _Optional[str] = ..., ref: _Optional[str] = ..., refused: _Optional[str] = ..., changed_files: _Optional[int] = ...) -> None: ...

class PostToThreadRequest(_message.Message):
    __slots__ = ("text", "client_msg_id", "also_send_to_tread")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    CLIENT_MSG_ID_FIELD_NUMBER: _ClassVar[int]
    ALSO_SEND_TO_TREAD_FIELD_NUMBER: _ClassVar[int]
    text: str
    client_msg_id: str
    also_send_to_tread: bool
    def __init__(self, text: _Optional[str] = ..., client_msg_id: _Optional[str] = ..., also_send_to_tread: bool = ...) -> None: ...

class PostToThreadResponse(_message.Message):
    __slots__ = ("message_id",)
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    def __init__(self, message_id: _Optional[str] = ...) -> None: ...

class RequestAgentTaskRequest(_message.Message):
    __slots__ = ("agent", "task")
    AGENT_FIELD_NUMBER: _ClassVar[int]
    TASK_FIELD_NUMBER: _ClassVar[int]
    agent: str
    task: str
    def __init__(self, agent: _Optional[str] = ..., task: _Optional[str] = ...) -> None: ...

class RequestAgentTaskResponse(_message.Message):
    __slots__ = ("message_id", "agent_name")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_NAME_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    agent_name: str
    def __init__(self, message_id: _Optional[str] = ..., agent_name: _Optional[str] = ...) -> None: ...

class PostPlanRequest(_message.Message):
    __slots__ = ("summary", "steps", "risks", "questions", "preview_file_ids")
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    RISKS_FIELD_NUMBER: _ClassVar[int]
    QUESTIONS_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    summary: str
    steps: _containers.RepeatedCompositeFieldContainer[_blocks_pb2.PlanStep]
    risks: _containers.RepeatedScalarFieldContainer[str]
    questions: _containers.RepeatedScalarFieldContainer[str]
    preview_file_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, summary: _Optional[str] = ..., steps: _Optional[_Iterable[_Union[_blocks_pb2.PlanStep, _Mapping]]] = ..., risks: _Optional[_Iterable[str]] = ..., questions: _Optional[_Iterable[str]] = ..., preview_file_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class PostPlanResponse(_message.Message):
    __slots__ = ("card_id", "gate_id", "plan_hash")
    CARD_ID_FIELD_NUMBER: _ClassVar[int]
    GATE_ID_FIELD_NUMBER: _ClassVar[int]
    PLAN_HASH_FIELD_NUMBER: _ClassVar[int]
    card_id: str
    gate_id: str
    plan_hash: str
    def __init__(self, card_id: _Optional[str] = ..., gate_id: _Optional[str] = ..., plan_hash: _Optional[str] = ...) -> None: ...

class AttachArtifactRequest(_message.Message):
    __slots__ = ("name", "mime", "content", "caption", "deliver")
    NAME_FIELD_NUMBER: _ClassVar[int]
    MIME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    DELIVER_FIELD_NUMBER: _ClassVar[int]
    name: str
    mime: str
    content: bytes
    caption: str
    deliver: bool
    def __init__(self, name: _Optional[str] = ..., mime: _Optional[str] = ..., content: _Optional[bytes] = ..., caption: _Optional[str] = ..., deliver: bool = ...) -> None: ...

class AttachArtifactResponse(_message.Message):
    __slots__ = ("file_id",)
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    def __init__(self, file_id: _Optional[str] = ...) -> None: ...

class GetAttachmentRequest(_message.Message):
    __slots__ = ("file_id",)
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    def __init__(self, file_id: _Optional[str] = ...) -> None: ...

class GetAttachmentResponse(_message.Message):
    __slots__ = ("attachment", "chunk")
    ATTACHMENT_FIELD_NUMBER: _ClassVar[int]
    CHUNK_FIELD_NUMBER: _ClassVar[int]
    attachment: Attachment
    chunk: bytes
    def __init__(self, attachment: _Optional[_Union[Attachment, _Mapping]] = ..., chunk: _Optional[bytes] = ...) -> None: ...

class UpdateCardRequest(_message.Message):
    __slots__ = ("card_id", "blocks", "text")
    CARD_ID_FIELD_NUMBER: _ClassVar[int]
    BLOCKS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    card_id: str
    blocks: _blocks_pb2.Blocks
    text: str
    def __init__(self, card_id: _Optional[str] = ..., blocks: _Optional[_Union[_blocks_pb2.Blocks, _Mapping]] = ..., text: _Optional[str] = ...) -> None: ...

class UpdateCardResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AskForApprovalRequest(_message.Message):
    __slots__ = ("kind", "subject", "reason", "guardrail_id")
    KIND_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    GUARDRAIL_ID_FIELD_NUMBER: _ClassVar[int]
    kind: _blocks_pb2.GateKind
    subject: str
    reason: str
    guardrail_id: str
    def __init__(self, kind: _Optional[_Union[_blocks_pb2.GateKind, str]] = ..., subject: _Optional[str] = ..., reason: _Optional[str] = ..., guardrail_id: _Optional[str] = ...) -> None: ...

class AskForApprovalResponse(_message.Message):
    __slots__ = ("gate_id", "decision", "feedback")
    GATE_ID_FIELD_NUMBER: _ClassVar[int]
    DECISION_FIELD_NUMBER: _ClassVar[int]
    FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    gate_id: str
    decision: str
    feedback: str
    def __init__(self, gate_id: _Optional[str] = ..., decision: _Optional[str] = ..., feedback: _Optional[str] = ...) -> None: ...

class AskQuestionRequest(_message.Message):
    __slots__ = ("question", "options", "multi_select")
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    OPTIONS_FIELD_NUMBER: _ClassVar[int]
    MULTI_SELECT_FIELD_NUMBER: _ClassVar[int]
    question: str
    options: _containers.RepeatedScalarFieldContainer[str]
    multi_select: bool
    def __init__(self, question: _Optional[str] = ..., options: _Optional[_Iterable[str]] = ..., multi_select: bool = ...) -> None: ...

class AskQuestionResponse(_message.Message):
    __slots__ = ("card_id", "answer")
    CARD_ID_FIELD_NUMBER: _ClassVar[int]
    ANSWER_FIELD_NUMBER: _ClassVar[int]
    card_id: str
    answer: str
    def __init__(self, card_id: _Optional[str] = ..., answer: _Optional[str] = ...) -> None: ...

class ReportStatusRequest(_message.Message):
    __slots__ = ("status", "detail")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    status: str
    detail: str
    def __init__(self, status: _Optional[str] = ..., detail: _Optional[str] = ...) -> None: ...

class ReportStatusResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateTreadPlanRequest(_message.Message):
    __slots__ = ("title", "source", "items", "replace_all")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    REPLACE_ALL_FIELD_NUMBER: _ClassVar[int]
    title: str
    source: str
    items: _containers.RepeatedCompositeFieldContainer[_agent_pb2.TreadPlanItem]
    replace_all: bool
    def __init__(self, title: _Optional[str] = ..., source: _Optional[str] = ..., items: _Optional[_Iterable[_Union[_agent_pb2.TreadPlanItem, _Mapping]]] = ..., replace_all: bool = ...) -> None: ...

class UpdateTreadPlanResponse(_message.Message):
    __slots__ = ("plan",)
    PLAN_FIELD_NUMBER: _ClassVar[int]
    plan: _agent_pb2.TreadPlan
    def __init__(self, plan: _Optional[_Union[_agent_pb2.TreadPlan, _Mapping]] = ...) -> None: ...

class UpdatePlanStepsRequest(_message.Message):
    __slots__ = ("steps",)
    STEPS_FIELD_NUMBER: _ClassVar[int]
    steps: _containers.RepeatedCompositeFieldContainer[PlanStepUpdate]
    def __init__(self, steps: _Optional[_Iterable[_Union[PlanStepUpdate, _Mapping]]] = ...) -> None: ...

class PlanStepUpdate(_message.Message):
    __slots__ = ("id", "status")
    ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    id: str
    status: _blocks_pb2.StepStatus
    def __init__(self, id: _Optional[str] = ..., status: _Optional[_Union[_blocks_pb2.StepStatus, str]] = ...) -> None: ...

class UpdatePlanStepsResponse(_message.Message):
    __slots__ = ("unknown_ids",)
    UNKNOWN_IDS_FIELD_NUMBER: _ClassVar[int]
    unknown_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, unknown_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ReportCompletionRequest(_message.Message):
    __slots__ = ("done", "remaining", "blocked")
    DONE_FIELD_NUMBER: _ClassVar[int]
    REMAINING_FIELD_NUMBER: _ClassVar[int]
    BLOCKED_FIELD_NUMBER: _ClassVar[int]
    done: _containers.RepeatedScalarFieldContainer[str]
    remaining: _containers.RepeatedScalarFieldContainer[str]
    blocked: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, done: _Optional[_Iterable[str]] = ..., remaining: _Optional[_Iterable[str]] = ..., blocked: _Optional[_Iterable[str]] = ...) -> None: ...

class ReportCompletionResponse(_message.Message):
    __slots__ = ("unmet",)
    UNMET_FIELD_NUMBER: _ClassVar[int]
    unmet: _containers.RepeatedCompositeFieldContainer[GuardrailRefusal]
    def __init__(self, unmet: _Optional[_Iterable[_Union[GuardrailRefusal, _Mapping]]] = ...) -> None: ...

class ReadProductRequest(_message.Message):
    __slots__ = ("tail_lines", "pull_request")
    TAIL_LINES_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    tail_lines: int
    pull_request: int
    def __init__(self, tail_lines: _Optional[int] = ..., pull_request: _Optional[int] = ...) -> None: ...

class ReadProductResponse(_message.Message):
    __slots__ = ("slug", "state", "logs", "note")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    LOGS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    slug: str
    state: ProductState
    logs: str
    note: str
    def __init__(self, slug: _Optional[str] = ..., state: _Optional[_Union[ProductState, _Mapping]] = ..., logs: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class CheckLiveRequest(_message.Message):
    __slots__ = ("path", "viewport_width", "viewport_height", "expect_sha", "pull_request")
    PATH_FIELD_NUMBER: _ClassVar[int]
    VIEWPORT_WIDTH_FIELD_NUMBER: _ClassVar[int]
    VIEWPORT_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    EXPECT_SHA_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    path: str
    viewport_width: int
    viewport_height: int
    expect_sha: str
    pull_request: int
    def __init__(self, path: _Optional[str] = ..., viewport_width: _Optional[int] = ..., viewport_height: _Optional[int] = ..., expect_sha: _Optional[str] = ..., pull_request: _Optional[int] = ...) -> None: ...

class CheckLiveResponse(_message.Message):
    __slots__ = ("url", "status", "build_sha", "deployed", "title", "text_length", "errors", "screenshot_png", "note")
    URL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    BUILD_SHA_FIELD_NUMBER: _ClassVar[int]
    DEPLOYED_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    TEXT_LENGTH_FIELD_NUMBER: _ClassVar[int]
    ERRORS_FIELD_NUMBER: _ClassVar[int]
    SCREENSHOT_PNG_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    url: str
    status: int
    build_sha: str
    deployed: bool
    title: str
    text_length: int
    errors: _containers.RepeatedScalarFieldContainer[str]
    screenshot_png: bytes
    note: str
    def __init__(self, url: _Optional[str] = ..., status: _Optional[int] = ..., build_sha: _Optional[str] = ..., deployed: bool = ..., title: _Optional[str] = ..., text_length: _Optional[int] = ..., errors: _Optional[_Iterable[str]] = ..., screenshot_png: _Optional[bytes] = ..., note: _Optional[str] = ...) -> None: ...

class ReadThreadRequest(_message.Message):
    __slots__ = ("after_thread_seq", "limit")
    AFTER_THREAD_SEQ_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    after_thread_seq: int
    limit: int
    def __init__(self, after_thread_seq: _Optional[int] = ..., limit: _Optional[int] = ...) -> None: ...

class ReadThreadResponse(_message.Message):
    __slots__ = ("messages",)
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    messages: _containers.RepeatedCompositeFieldContainer[ThreadMessage]
    def __init__(self, messages: _Optional[_Iterable[_Union[ThreadMessage, _Mapping]]] = ...) -> None: ...

class BoardResearchRequest(_message.Message):
    __slots__ = ("query", "limit")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    query: str
    limit: int
    def __init__(self, query: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ResearchHit(_message.Message):
    __slots__ = ("product", "slug", "url", "industry", "stage", "excerpt")
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    INDUSTRY_FIELD_NUMBER: _ClassVar[int]
    STAGE_FIELD_NUMBER: _ClassVar[int]
    EXCERPT_FIELD_NUMBER: _ClassVar[int]
    product: str
    slug: str
    url: str
    industry: str
    stage: str
    excerpt: str
    def __init__(self, product: _Optional[str] = ..., slug: _Optional[str] = ..., url: _Optional[str] = ..., industry: _Optional[str] = ..., stage: _Optional[str] = ..., excerpt: _Optional[str] = ...) -> None: ...

class BoardResearchResponse(_message.Message):
    __slots__ = ("hits",)
    HITS_FIELD_NUMBER: _ClassVar[int]
    hits: _containers.RepeatedCompositeFieldContainer[ResearchHit]
    def __init__(self, hits: _Optional[_Iterable[_Union[ResearchHit, _Mapping]]] = ...) -> None: ...

class RepoFile(_message.Message):
    __slots__ = ("path", "content")
    PATH_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    path: str
    content: str
    def __init__(self, path: _Optional[str] = ..., content: _Optional[str] = ...) -> None: ...

class CommitFilesRequest(_message.Message):
    __slots__ = ("files", "message", "build")
    FILES_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    BUILD_FIELD_NUMBER: _ClassVar[int]
    files: _containers.RepeatedCompositeFieldContainer[RepoFile]
    message: str
    build: bool
    def __init__(self, files: _Optional[_Iterable[_Union[RepoFile, _Mapping]]] = ..., message: _Optional[str] = ..., build: bool = ...) -> None: ...

class CommitFilesResponse(_message.Message):
    __slots__ = ("committed",)
    COMMITTED_FIELD_NUMBER: _ClassVar[int]
    committed: int
    def __init__(self, committed: _Optional[int] = ...) -> None: ...

class SetBrandRequest(_message.Message):
    __slots__ = ("icon_svg", "primary", "secondary", "background", "accent", "tagline")
    ICON_SVG_FIELD_NUMBER: _ClassVar[int]
    PRIMARY_FIELD_NUMBER: _ClassVar[int]
    SECONDARY_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_FIELD_NUMBER: _ClassVar[int]
    ACCENT_FIELD_NUMBER: _ClassVar[int]
    TAGLINE_FIELD_NUMBER: _ClassVar[int]
    icon_svg: str
    primary: str
    secondary: str
    background: str
    accent: str
    tagline: str
    def __init__(self, icon_svg: _Optional[str] = ..., primary: _Optional[str] = ..., secondary: _Optional[str] = ..., background: _Optional[str] = ..., accent: _Optional[str] = ..., tagline: _Optional[str] = ...) -> None: ...

class SetBrandResponse(_message.Message):
    __slots__ = ("icon_url",)
    ICON_URL_FIELD_NUMBER: _ClassVar[int]
    icon_url: str
    def __init__(self, icon_url: _Optional[str] = ...) -> None: ...

class SetLandingRequest(_message.Message):
    __slots__ = ("html",)
    HTML_FIELD_NUMBER: _ClassVar[int]
    html: str
    def __init__(self, html: _Optional[str] = ...) -> None: ...

class SetLandingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RecordFindingRequest(_message.Message):
    __slots__ = ("tool", "kind", "value", "amount", "unit", "quote", "url")
    TOOL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    QUOTE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    tool: str
    kind: str
    value: str
    amount: float
    unit: str
    quote: str
    url: str
    def __init__(self, tool: _Optional[str] = ..., kind: _Optional[str] = ..., value: _Optional[str] = ..., amount: _Optional[float] = ..., unit: _Optional[str] = ..., quote: _Optional[str] = ..., url: _Optional[str] = ...) -> None: ...

class RecordFindingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BooksSummaryRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BooksSummaryResponse(_message.Message):
    __slots__ = ("enabled", "summary", "open_invoices", "customers")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    OPEN_INVOICES_FIELD_NUMBER: _ClassVar[int]
    CUSTOMERS_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    summary: _books_pb2.CashSummary
    open_invoices: _containers.RepeatedCompositeFieldContainer[_books_pb2.Invoice]
    customers: _containers.RepeatedCompositeFieldContainer[_books_pb2.Customer]
    def __init__(self, enabled: bool = ..., summary: _Optional[_Union[_books_pb2.CashSummary, _Mapping]] = ..., open_invoices: _Optional[_Iterable[_Union[_books_pb2.Invoice, _Mapping]]] = ..., customers: _Optional[_Iterable[_Union[_books_pb2.Customer, _Mapping]]] = ...) -> None: ...

class BooksCreateInvoiceRequest(_message.Message):
    __slots__ = ("customer_name", "lines", "tax_cents", "due_days", "notes", "send")
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    LINES_FIELD_NUMBER: _ClassVar[int]
    TAX_CENTS_FIELD_NUMBER: _ClassVar[int]
    DUE_DAYS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    SEND_FIELD_NUMBER: _ClassVar[int]
    customer_name: str
    lines: _containers.RepeatedCompositeFieldContainer[_books_pb2.InvoiceLine]
    tax_cents: int
    due_days: int
    notes: str
    send: bool
    def __init__(self, customer_name: _Optional[str] = ..., lines: _Optional[_Iterable[_Union[_books_pb2.InvoiceLine, _Mapping]]] = ..., tax_cents: _Optional[int] = ..., due_days: _Optional[int] = ..., notes: _Optional[str] = ..., send: bool = ...) -> None: ...

class BooksCreateInvoiceResponse(_message.Message):
    __slots__ = ("invoice",)
    INVOICE_FIELD_NUMBER: _ClassVar[int]
    invoice: _books_pb2.Invoice
    def __init__(self, invoice: _Optional[_Union[_books_pb2.Invoice, _Mapping]] = ...) -> None: ...

class BooksRecordExpenseRequest(_message.Message):
    __slots__ = ("vendor", "category", "amount_cents", "notes", "receipt_file_id", "date", "period_start", "period_end", "source")
    VENDOR_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_CENTS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    RECEIPT_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    PERIOD_START_FIELD_NUMBER: _ClassVar[int]
    PERIOD_END_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    vendor: str
    category: str
    amount_cents: int
    notes: str
    receipt_file_id: str
    date: str
    period_start: str
    period_end: str
    source: str
    def __init__(self, vendor: _Optional[str] = ..., category: _Optional[str] = ..., amount_cents: _Optional[int] = ..., notes: _Optional[str] = ..., receipt_file_id: _Optional[str] = ..., date: _Optional[str] = ..., period_start: _Optional[str] = ..., period_end: _Optional[str] = ..., source: _Optional[str] = ...) -> None: ...

class BooksRecordExpenseResponse(_message.Message):
    __slots__ = ("expense", "outcome")
    EXPENSE_FIELD_NUMBER: _ClassVar[int]
    OUTCOME_FIELD_NUMBER: _ClassVar[int]
    expense: _books_pb2.Expense
    outcome: str
    def __init__(self, expense: _Optional[_Union[_books_pb2.Expense, _Mapping]] = ..., outcome: _Optional[str] = ...) -> None: ...

class BooksListExpensesRequest(_message.Message):
    __slots__ = ("days",)
    DAYS_FIELD_NUMBER: _ClassVar[int]
    days: int
    def __init__(self, days: _Optional[int] = ...) -> None: ...

class BooksListExpensesResponse(_message.Message):
    __slots__ = ("expenses",)
    EXPENSES_FIELD_NUMBER: _ClassVar[int]
    expenses: _containers.RepeatedCompositeFieldContainer[_books_pb2.Expense]
    def __init__(self, expenses: _Optional[_Iterable[_Union[_books_pb2.Expense, _Mapping]]] = ...) -> None: ...

class BooksListRecurringRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BooksListRecurringResponse(_message.Message):
    __slots__ = ("rules", "proposals", "tank")
    RULES_FIELD_NUMBER: _ClassVar[int]
    PROPOSALS_FIELD_NUMBER: _ClassVar[int]
    TANK_FIELD_NUMBER: _ClassVar[int]
    rules: _containers.RepeatedCompositeFieldContainer[_books_pb2.Recurring]
    proposals: _containers.RepeatedCompositeFieldContainer[_books_pb2.Recurring]
    tank: _containers.RepeatedCompositeFieldContainer[_books_pb2.Recurring]
    def __init__(self, rules: _Optional[_Iterable[_Union[_books_pb2.Recurring, _Mapping]]] = ..., proposals: _Optional[_Iterable[_Union[_books_pb2.Recurring, _Mapping]]] = ..., tank: _Optional[_Iterable[_Union[_books_pb2.Recurring, _Mapping]]] = ...) -> None: ...

class BooksProposeRecurringRequest(_message.Message):
    __slots__ = ("kind", "name", "vendor", "customer_name", "category", "amount_cents", "cadence", "anchor_day", "starts_on", "ends_on", "basis_offset_days")
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    VENDOR_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_CENTS_FIELD_NUMBER: _ClassVar[int]
    CADENCE_FIELD_NUMBER: _ClassVar[int]
    ANCHOR_DAY_FIELD_NUMBER: _ClassVar[int]
    STARTS_ON_FIELD_NUMBER: _ClassVar[int]
    ENDS_ON_FIELD_NUMBER: _ClassVar[int]
    BASIS_OFFSET_DAYS_FIELD_NUMBER: _ClassVar[int]
    kind: str
    name: str
    vendor: str
    customer_name: str
    category: str
    amount_cents: int
    cadence: str
    anchor_day: int
    starts_on: str
    ends_on: str
    basis_offset_days: int
    def __init__(self, kind: _Optional[str] = ..., name: _Optional[str] = ..., vendor: _Optional[str] = ..., customer_name: _Optional[str] = ..., category: _Optional[str] = ..., amount_cents: _Optional[int] = ..., cadence: _Optional[str] = ..., anchor_day: _Optional[int] = ..., starts_on: _Optional[str] = ..., ends_on: _Optional[str] = ..., basis_offset_days: _Optional[int] = ...) -> None: ...

class BooksProposeRecurringResponse(_message.Message):
    __slots__ = ("rule", "outcome")
    RULE_FIELD_NUMBER: _ClassVar[int]
    OUTCOME_FIELD_NUMBER: _ClassVar[int]
    rule: _books_pb2.Recurring
    outcome: str
    def __init__(self, rule: _Optional[_Union[_books_pb2.Recurring, _Mapping]] = ..., outcome: _Optional[str] = ...) -> None: ...

class BooksListGoalsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BooksListGoalsResponse(_message.Message):
    __slots__ = ("goals", "archived")
    GOALS_FIELD_NUMBER: _ClassVar[int]
    ARCHIVED_FIELD_NUMBER: _ClassVar[int]
    goals: _containers.RepeatedCompositeFieldContainer[_books_pb2.Goal]
    archived: _containers.RepeatedCompositeFieldContainer[_books_pb2.Goal]
    def __init__(self, goals: _Optional[_Iterable[_Union[_books_pb2.Goal, _Mapping]]] = ..., archived: _Optional[_Iterable[_Union[_books_pb2.Goal, _Mapping]]] = ...) -> None: ...

class BooksSetGoalRequest(_message.Message):
    __slots__ = ("name", "metric", "target_cents", "starts_on", "ends_on", "customer_name", "note")
    NAME_FIELD_NUMBER: _ClassVar[int]
    METRIC_FIELD_NUMBER: _ClassVar[int]
    TARGET_CENTS_FIELD_NUMBER: _ClassVar[int]
    STARTS_ON_FIELD_NUMBER: _ClassVar[int]
    ENDS_ON_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    name: str
    metric: str
    target_cents: int
    starts_on: str
    ends_on: str
    customer_name: str
    note: str
    def __init__(self, name: _Optional[str] = ..., metric: _Optional[str] = ..., target_cents: _Optional[int] = ..., starts_on: _Optional[str] = ..., ends_on: _Optional[str] = ..., customer_name: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class BooksSetGoalResponse(_message.Message):
    __slots__ = ("goal", "outcome")
    GOAL_FIELD_NUMBER: _ClassVar[int]
    OUTCOME_FIELD_NUMBER: _ClassVar[int]
    goal: _books_pb2.Goal
    outcome: str
    def __init__(self, goal: _Optional[_Union[_books_pb2.Goal, _Mapping]] = ..., outcome: _Optional[str] = ...) -> None: ...

class BooksRecordPaymentRequest(_message.Message):
    __slots__ = ("invoice_number", "amount_cents", "method", "reference", "evidence_message_id")
    INVOICE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_CENTS_FIELD_NUMBER: _ClassVar[int]
    METHOD_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    invoice_number: str
    amount_cents: int
    method: str
    reference: str
    evidence_message_id: str
    def __init__(self, invoice_number: _Optional[str] = ..., amount_cents: _Optional[int] = ..., method: _Optional[str] = ..., reference: _Optional[str] = ..., evidence_message_id: _Optional[str] = ...) -> None: ...

class BooksRecordPaymentResponse(_message.Message):
    __slots__ = ("invoice",)
    INVOICE_FIELD_NUMBER: _ClassVar[int]
    invoice: _books_pb2.Invoice
    def __init__(self, invoice: _Optional[_Union[_books_pb2.Invoice, _Mapping]] = ...) -> None: ...

class BooksReportRequest(_message.Message):
    __slots__ = ("period",)
    PERIOD_FIELD_NUMBER: _ClassVar[int]
    period: str
    def __init__(self, period: _Optional[str] = ...) -> None: ...

class SocialAccountsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SocialAccountsResponse(_message.Message):
    __slots__ = ("enabled", "review_required", "accounts", "voice")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    REVIEW_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    VOICE_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    review_required: bool
    accounts: _containers.RepeatedCompositeFieldContainer[_social_pb2.Account]
    voice: str
    def __init__(self, enabled: bool = ..., review_required: bool = ..., accounts: _Optional[_Iterable[_Union[_social_pb2.Account, _Mapping]]] = ..., voice: _Optional[str] = ...) -> None: ...

class SocialCreatePostRequest(_message.Message):
    __slots__ = ("platform", "text", "file_ids")
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    platform: _social_pb2.Platform
    text: str
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, platform: _Optional[_Union[_social_pb2.Platform, str]] = ..., text: _Optional[str] = ..., file_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class SocialCreatePostResponse(_message.Message):
    __slots__ = ("post", "needs_review")
    POST_FIELD_NUMBER: _ClassVar[int]
    NEEDS_REVIEW_FIELD_NUMBER: _ClassVar[int]
    post: _social_pb2.Post
    needs_review: bool
    def __init__(self, post: _Optional[_Union[_social_pb2.Post, _Mapping]] = ..., needs_review: bool = ...) -> None: ...

class SocialPublishPostRequest(_message.Message):
    __slots__ = ("post_id",)
    POST_ID_FIELD_NUMBER: _ClassVar[int]
    post_id: str
    def __init__(self, post_id: _Optional[str] = ...) -> None: ...

class SocialPublishPostResponse(_message.Message):
    __slots__ = ("post",)
    POST_FIELD_NUMBER: _ClassVar[int]
    post: _social_pb2.Post
    def __init__(self, post: _Optional[_Union[_social_pb2.Post, _Mapping]] = ...) -> None: ...

class WriteUpThreadRequest(_message.Message):
    __slots__ = ("title",)
    TITLE_FIELD_NUMBER: _ClassVar[int]
    title: str
    def __init__(self, title: _Optional[str] = ...) -> None: ...

class WriteUpThreadResponse(_message.Message):
    __slots__ = ("canvas_id", "title", "blocks", "decisions")
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BLOCKS_FIELD_NUMBER: _ClassVar[int]
    DECISIONS_FIELD_NUMBER: _ClassVar[int]
    canvas_id: str
    title: str
    blocks: int
    decisions: int
    def __init__(self, canvas_id: _Optional[str] = ..., title: _Optional[str] = ..., blocks: _Optional[int] = ..., decisions: _Optional[int] = ...) -> None: ...

class ReadCanvasRequest(_message.Message):
    __slots__ = ("canvas_id",)
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    canvas_id: str
    def __init__(self, canvas_id: _Optional[str] = ...) -> None: ...

class ListApiKeysRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListApiKeysResponse(_message.Message):
    __slots__ = ("keys",)
    KEYS_FIELD_NUMBER: _ClassVar[int]
    keys: _containers.RepeatedCompositeFieldContainer[_neural_pb2.ApiKey]
    def __init__(self, keys: _Optional[_Iterable[_Union[_neural_pb2.ApiKey, _Mapping]]] = ...) -> None: ...

class CreateApiKeyRequest(_message.Message):
    __slots__ = ("name",)
    NAME_FIELD_NUMBER: _ClassVar[int]
    name: str
    def __init__(self, name: _Optional[str] = ...) -> None: ...

class CreateApiKeyResponse(_message.Message):
    __slots__ = ("created",)
    CREATED_FIELD_NUMBER: _ClassVar[int]
    created: _neural_pb2.ApiKey
    def __init__(self, created: _Optional[_Union[_neural_pb2.ApiKey, _Mapping]] = ...) -> None: ...

class RevokeApiKeyRequest(_message.Message):
    __slots__ = ("key_id", "name")
    KEY_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    key_id: str
    name: str
    def __init__(self, key_id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class RevokeApiKeyResponse(_message.Message):
    __slots__ = ("gate_id", "revoking")
    GATE_ID_FIELD_NUMBER: _ClassVar[int]
    REVOKING_FIELD_NUMBER: _ClassVar[int]
    gate_id: str
    revoking: _neural_pb2.ApiKey
    def __init__(self, gate_id: _Optional[str] = ..., revoking: _Optional[_Union[_neural_pb2.ApiKey, _Mapping]] = ...) -> None: ...

class ApiUsageRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ApiUsageResponse(_message.Message):
    __slots__ = ("usage", "keys")
    USAGE_FIELD_NUMBER: _ClassVar[int]
    KEYS_FIELD_NUMBER: _ClassVar[int]
    usage: _neural_pb2.GetApiUsageResponse
    keys: _containers.RepeatedCompositeFieldContainer[_neural_pb2.ApiKey]
    def __init__(self, usage: _Optional[_Union[_neural_pb2.GetApiUsageResponse, _Mapping]] = ..., keys: _Optional[_Iterable[_Union[_neural_pb2.ApiKey, _Mapping]]] = ...) -> None: ...

class WriteOnCanvasRequest(_message.Message):
    __slots__ = ("canvas_id", "markdown", "after_block_id")
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    MARKDOWN_FIELD_NUMBER: _ClassVar[int]
    AFTER_BLOCK_ID_FIELD_NUMBER: _ClassVar[int]
    canvas_id: str
    markdown: str
    after_block_id: str
    def __init__(self, canvas_id: _Optional[str] = ..., markdown: _Optional[str] = ..., after_block_id: _Optional[str] = ...) -> None: ...

class WriteOnCanvasResponse(_message.Message):
    __slots__ = ("title", "blocks")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BLOCKS_FIELD_NUMBER: _ClassVar[int]
    title: str
    blocks: int
    def __init__(self, title: _Optional[str] = ..., blocks: _Optional[int] = ...) -> None: ...

class ReadCanvasResponse(_message.Message):
    __slots__ = ("canvas",)
    CANVAS_FIELD_NUMBER: _ClassVar[int]
    canvas: _canvas_pb2.Canvas
    def __init__(self, canvas: _Optional[_Union[_canvas_pb2.Canvas, _Mapping]] = ...) -> None: ...

class CreatePageRequest(_message.Message):
    __slots__ = ("title", "markdown")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    MARKDOWN_FIELD_NUMBER: _ClassVar[int]
    title: str
    markdown: str
    def __init__(self, title: _Optional[str] = ..., markdown: _Optional[str] = ...) -> None: ...

class CreatePageResponse(_message.Message):
    __slots__ = ("canvas_id", "title", "blocks", "url")
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BLOCKS_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    canvas_id: str
    title: str
    blocks: int
    url: str
    def __init__(self, canvas_id: _Optional[str] = ..., title: _Optional[str] = ..., blocks: _Optional[int] = ..., url: _Optional[str] = ...) -> None: ...

class AskCanvasRequest(_message.Message):
    __slots__ = ("question", "limit")
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    question: str
    limit: int
    def __init__(self, question: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class AskCanvasResponse(_message.Message):
    __slots__ = ("summary", "answers")
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    ANSWERS_FIELD_NUMBER: _ClassVar[int]
    summary: str
    answers: _containers.RepeatedCompositeFieldContainer[_canvas_pb2.Answer]
    def __init__(self, summary: _Optional[str] = ..., answers: _Optional[_Iterable[_Union[_canvas_pb2.Answer, _Mapping]]] = ...) -> None: ...

class BooksReportResponse(_message.Message):
    __slots__ = ("enabled", "report")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    REPORT_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    report: _books_pb2.Report
    def __init__(self, enabled: bool = ..., report: _Optional[_Union[_books_pb2.Report, _Mapping]] = ...) -> None: ...

class ListBoardsRequest(_message.Message):
    __slots__ = ("limit", "workspace_id")
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    limit: int
    workspace_id: str
    def __init__(self, limit: _Optional[int] = ..., workspace_id: _Optional[str] = ...) -> None: ...

class BoardListing(_message.Message):
    __slots__ = ("board_id", "title", "objects", "app_frames", "channel_id")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    APP_FRAMES_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    title: str
    objects: int
    app_frames: int
    channel_id: str
    def __init__(self, board_id: _Optional[str] = ..., title: _Optional[str] = ..., objects: _Optional[int] = ..., app_frames: _Optional[int] = ..., channel_id: _Optional[str] = ...) -> None: ...

class ListBoardsResponse(_message.Message):
    __slots__ = ("boards",)
    BOARDS_FIELD_NUMBER: _ClassVar[int]
    boards: _containers.RepeatedCompositeFieldContainer[BoardListing]
    def __init__(self, boards: _Optional[_Iterable[_Union[BoardListing, _Mapping]]] = ...) -> None: ...

class DesignSearchRequest(_message.Message):
    __slots__ = ("query", "limit", "images")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    query: str
    limit: int
    images: bool
    def __init__(self, query: _Optional[str] = ..., limit: _Optional[int] = ..., images: bool = ...) -> None: ...

class DesignSearchResponse(_message.Message):
    __slots__ = ("result",)
    RESULT_FIELD_NUMBER: _ClassVar[int]
    result: _gallery_pb2.SearchResponse
    def __init__(self, result: _Optional[_Union[_gallery_pb2.SearchResponse, _Mapping]] = ...) -> None: ...

class DesignRulesRequest(_message.Message):
    __slots__ = ("category", "query")
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    category: str
    query: str
    def __init__(self, category: _Optional[str] = ..., query: _Optional[str] = ...) -> None: ...

class DesignRulesResponse(_message.Message):
    __slots__ = ("rules",)
    RULES_FIELD_NUMBER: _ClassVar[int]
    rules: _containers.RepeatedCompositeFieldContainer[_gallery_pb2.Rule]
    def __init__(self, rules: _Optional[_Iterable[_Union[_gallery_pb2.Rule, _Mapping]]] = ...) -> None: ...

class DesignCritiqueRequest(_message.Message):
    __slots__ = ("board_id", "frame_id", "workspace_id")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    frame_id: str
    workspace_id: str
    def __init__(self, board_id: _Optional[str] = ..., frame_id: _Optional[str] = ..., workspace_id: _Optional[str] = ...) -> None: ...

class DesignCritiqueResponse(_message.Message):
    __slots__ = ("result",)
    RESULT_FIELD_NUMBER: _ClassVar[int]
    result: _gallery_pb2.CritiqueResponse
    def __init__(self, result: _Optional[_Union[_gallery_pb2.CritiqueResponse, _Mapping]] = ...) -> None: ...

class ReadBoardRequest(_message.Message):
    __slots__ = ("board_id", "workspace_id")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    workspace_id: str
    def __init__(self, board_id: _Optional[str] = ..., workspace_id: _Optional[str] = ...) -> None: ...

class ReadBoardResponse(_message.Message):
    __slots__ = ("board",)
    BOARD_FIELD_NUMBER: _ClassVar[int]
    board: _board_pb2.Board
    def __init__(self, board: _Optional[_Union[_board_pb2.Board, _Mapping]] = ...) -> None: ...

class BoardShape(_message.Message):
    __slots__ = ("id", "kind", "x", "y", "w", "h", "text", "fill", "parent_id", "from_id", "to_id", "file_id", "status", "app", "stroke", "stroke_width", "opacity", "corner_radius", "dash", "font_size", "font_weight", "align", "shadow", "blur", "rotation", "z", "points", "gradient", "clear_gradient", "blend", "tags", "credit", "caption")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FILL_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_ID_FIELD_NUMBER: _ClassVar[int]
    TO_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    APP_FIELD_NUMBER: _ClassVar[int]
    STROKE_FIELD_NUMBER: _ClassVar[int]
    STROKE_WIDTH_FIELD_NUMBER: _ClassVar[int]
    OPACITY_FIELD_NUMBER: _ClassVar[int]
    CORNER_RADIUS_FIELD_NUMBER: _ClassVar[int]
    DASH_FIELD_NUMBER: _ClassVar[int]
    FONT_SIZE_FIELD_NUMBER: _ClassVar[int]
    FONT_WEIGHT_FIELD_NUMBER: _ClassVar[int]
    ALIGN_FIELD_NUMBER: _ClassVar[int]
    SHADOW_FIELD_NUMBER: _ClassVar[int]
    BLUR_FIELD_NUMBER: _ClassVar[int]
    ROTATION_FIELD_NUMBER: _ClassVar[int]
    Z_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    GRADIENT_FIELD_NUMBER: _ClassVar[int]
    CLEAR_GRADIENT_FIELD_NUMBER: _ClassVar[int]
    BLEND_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    CREDIT_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: str
    x: float
    y: float
    w: float
    h: float
    text: str
    fill: str
    parent_id: str
    from_id: str
    to_id: str
    file_id: str
    status: str
    app: AppFrameSpec
    stroke: str
    stroke_width: float
    opacity: float
    corner_radius: float
    dash: str
    font_size: int
    font_weight: str
    align: str
    shadow: str
    blur: float
    rotation: float
    z: int
    points: _containers.RepeatedScalarFieldContainer[float]
    gradient: BoardGradient
    clear_gradient: bool
    blend: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    credit: str
    caption: str
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ..., w: _Optional[float] = ..., h: _Optional[float] = ..., text: _Optional[str] = ..., fill: _Optional[str] = ..., parent_id: _Optional[str] = ..., from_id: _Optional[str] = ..., to_id: _Optional[str] = ..., file_id: _Optional[str] = ..., status: _Optional[str] = ..., app: _Optional[_Union[AppFrameSpec, _Mapping]] = ..., stroke: _Optional[str] = ..., stroke_width: _Optional[float] = ..., opacity: _Optional[float] = ..., corner_radius: _Optional[float] = ..., dash: _Optional[str] = ..., font_size: _Optional[int] = ..., font_weight: _Optional[str] = ..., align: _Optional[str] = ..., shadow: _Optional[str] = ..., blur: _Optional[float] = ..., rotation: _Optional[float] = ..., z: _Optional[int] = ..., points: _Optional[_Iterable[float]] = ..., gradient: _Optional[_Union[BoardGradient, _Mapping]] = ..., clear_gradient: bool = ..., blend: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., credit: _Optional[str] = ..., caption: _Optional[str] = ...) -> None: ...

class BoardGradient(_message.Message):
    __slots__ = ("kind", "angle", "cx", "cy", "r", "stops", "points")
    KIND_FIELD_NUMBER: _ClassVar[int]
    ANGLE_FIELD_NUMBER: _ClassVar[int]
    CX_FIELD_NUMBER: _ClassVar[int]
    CY_FIELD_NUMBER: _ClassVar[int]
    R_FIELD_NUMBER: _ClassVar[int]
    STOPS_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    kind: str
    angle: float
    cx: float
    cy: float
    r: float
    stops: _containers.RepeatedCompositeFieldContainer[GradientStop]
    points: _containers.RepeatedCompositeFieldContainer[GradientPoint]
    def __init__(self, kind: _Optional[str] = ..., angle: _Optional[float] = ..., cx: _Optional[float] = ..., cy: _Optional[float] = ..., r: _Optional[float] = ..., stops: _Optional[_Iterable[_Union[GradientStop, _Mapping]]] = ..., points: _Optional[_Iterable[_Union[GradientPoint, _Mapping]]] = ...) -> None: ...

class GradientStop(_message.Message):
    __slots__ = ("at", "color")
    AT_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    at: float
    color: str
    def __init__(self, at: _Optional[float] = ..., color: _Optional[str] = ...) -> None: ...

class GradientPoint(_message.Message):
    __slots__ = ("x", "y", "color")
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    x: float
    y: float
    color: str
    def __init__(self, x: _Optional[float] = ..., y: _Optional[float] = ..., color: _Optional[str] = ...) -> None: ...

class AppFrameSpec(_message.Message):
    __slots__ = ("repo", "ref", "path", "viewport_width", "viewport_height")
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    VIEWPORT_WIDTH_FIELD_NUMBER: _ClassVar[int]
    VIEWPORT_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    repo: str
    ref: str
    path: str
    viewport_width: int
    viewport_height: int
    def __init__(self, repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., viewport_width: _Optional[int] = ..., viewport_height: _Optional[int] = ...) -> None: ...

class WorkbenchStep(_message.Message):
    __slots__ = ("id", "title", "status", "lane")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LANE_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    status: str
    lane: str
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., status: _Optional[str] = ..., lane: _Optional[str] = ...) -> None: ...

class WorkbenchStepsRequest(_message.Message):
    __slots__ = ("steps",)
    STEPS_FIELD_NUMBER: _ClassVar[int]
    steps: _containers.RepeatedCompositeFieldContainer[WorkbenchStep]
    def __init__(self, steps: _Optional[_Iterable[_Union[WorkbenchStep, _Mapping]]] = ...) -> None: ...

class WorkbenchStepsResponse(_message.Message):
    __slots__ = ("board_id",)
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    def __init__(self, board_id: _Optional[str] = ...) -> None: ...

class WorkbenchShowRequest(_message.Message):
    __slots__ = ("kind", "file_ids", "app", "text", "diagram", "title", "explain")
    KIND_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    APP_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    DIAGRAM_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    EXPLAIN_FIELD_NUMBER: _ClassVar[int]
    kind: str
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    app: AppFrameSpec
    text: str
    diagram: str
    title: str
    explain: Explanation
    def __init__(self, kind: _Optional[str] = ..., file_ids: _Optional[_Iterable[str]] = ..., app: _Optional[_Union[AppFrameSpec, _Mapping]] = ..., text: _Optional[str] = ..., diagram: _Optional[str] = ..., title: _Optional[str] = ..., explain: _Optional[_Union[Explanation, _Mapping]] = ...) -> None: ...

class Explanation(_message.Message):
    __slots__ = ("flow", "tables", "replay", "narration")
    FLOW_FIELD_NUMBER: _ClassVar[int]
    TABLES_FIELD_NUMBER: _ClassVar[int]
    REPLAY_FIELD_NUMBER: _ClassVar[int]
    NARRATION_FIELD_NUMBER: _ClassVar[int]
    flow: _containers.RepeatedCompositeFieldContainer[ExplainHop]
    tables: _containers.RepeatedCompositeFieldContainer[ExplainTable]
    replay: ExplainReplay
    narration: str
    def __init__(self, flow: _Optional[_Iterable[_Union[ExplainHop, _Mapping]]] = ..., tables: _Optional[_Iterable[_Union[ExplainTable, _Mapping]]] = ..., replay: _Optional[_Union[ExplainReplay, _Mapping]] = ..., narration: _Optional[str] = ...) -> None: ...

class ExplainHop(_message.Message):
    __slots__ = ("id", "label", "kind", "detail", "changed")
    ID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    CHANGED_FIELD_NUMBER: _ClassVar[int]
    id: str
    label: str
    kind: str
    detail: str
    changed: bool
    def __init__(self, id: _Optional[str] = ..., label: _Optional[str] = ..., kind: _Optional[str] = ..., detail: _Optional[str] = ..., changed: bool = ...) -> None: ...

class ExplainTable(_message.Message):
    __slots__ = ("name", "change", "columns")
    NAME_FIELD_NUMBER: _ClassVar[int]
    CHANGE_FIELD_NUMBER: _ClassVar[int]
    COLUMNS_FIELD_NUMBER: _ClassVar[int]
    name: str
    change: str
    columns: _containers.RepeatedCompositeFieldContainer[ExplainColumn]
    def __init__(self, name: _Optional[str] = ..., change: _Optional[str] = ..., columns: _Optional[_Iterable[_Union[ExplainColumn, _Mapping]]] = ...) -> None: ...

class ExplainColumn(_message.Message):
    __slots__ = ("name", "type", "change", "was")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    CHANGE_FIELD_NUMBER: _ClassVar[int]
    WAS_FIELD_NUMBER: _ClassVar[int]
    name: str
    type: str
    change: str
    was: str
    def __init__(self, name: _Optional[str] = ..., type: _Optional[str] = ..., change: _Optional[str] = ..., was: _Optional[str] = ...) -> None: ...

class ExplainReplay(_message.Message):
    __slots__ = ("method", "path", "request_body", "old_status", "old_body", "new_status", "new_body")
    METHOD_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    REQUEST_BODY_FIELD_NUMBER: _ClassVar[int]
    OLD_STATUS_FIELD_NUMBER: _ClassVar[int]
    OLD_BODY_FIELD_NUMBER: _ClassVar[int]
    NEW_STATUS_FIELD_NUMBER: _ClassVar[int]
    NEW_BODY_FIELD_NUMBER: _ClassVar[int]
    method: str
    path: str
    request_body: str
    old_status: int
    old_body: str
    new_status: int
    new_body: str
    def __init__(self, method: _Optional[str] = ..., path: _Optional[str] = ..., request_body: _Optional[str] = ..., old_status: _Optional[int] = ..., old_body: _Optional[str] = ..., new_status: _Optional[int] = ..., new_body: _Optional[str] = ...) -> None: ...

class WorkbenchShowResponse(_message.Message):
    __slots__ = ("board_id", "object_ids")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_IDS_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    object_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, board_id: _Optional[str] = ..., object_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class DrawOnBoardRequest(_message.Message):
    __slots__ = ("board_id", "shapes", "delete_ids", "base_revs", "workspace_id")
    class BaseRevsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    SHAPES_FIELD_NUMBER: _ClassVar[int]
    DELETE_IDS_FIELD_NUMBER: _ClassVar[int]
    BASE_REVS_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    shapes: _containers.RepeatedCompositeFieldContainer[BoardShape]
    delete_ids: _containers.RepeatedScalarFieldContainer[str]
    base_revs: _containers.ScalarMap[str, int]
    workspace_id: str
    def __init__(self, board_id: _Optional[str] = ..., shapes: _Optional[_Iterable[_Union[BoardShape, _Mapping]]] = ..., delete_ids: _Optional[_Iterable[str]] = ..., base_revs: _Optional[_Mapping[str, int]] = ..., workspace_id: _Optional[str] = ...) -> None: ...

class DrawOnBoardResponse(_message.Message):
    __slots__ = ("object_ids", "objects", "conflict_ids", "conflict_note")
    OBJECT_IDS_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    CONFLICT_IDS_FIELD_NUMBER: _ClassVar[int]
    CONFLICT_NOTE_FIELD_NUMBER: _ClassVar[int]
    object_ids: _containers.RepeatedScalarFieldContainer[str]
    objects: int
    conflict_ids: _containers.RepeatedScalarFieldContainer[str]
    conflict_note: str
    def __init__(self, object_ids: _Optional[_Iterable[str]] = ..., objects: _Optional[int] = ..., conflict_ids: _Optional[_Iterable[str]] = ..., conflict_note: _Optional[str] = ...) -> None: ...

class PlaceMediaRequest(_message.Message):
    __slots__ = ("board_id", "kind", "x", "y", "w", "h", "parent_id", "name", "file_id", "document_json", "render_file_id", "target_id")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_JSON_FIELD_NUMBER: _ClassVar[int]
    RENDER_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_ID_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    kind: str
    x: float
    y: float
    w: float
    h: float
    parent_id: str
    name: str
    file_id: str
    document_json: str
    render_file_id: str
    target_id: str
    def __init__(self, board_id: _Optional[str] = ..., kind: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ..., w: _Optional[float] = ..., h: _Optional[float] = ..., parent_id: _Optional[str] = ..., name: _Optional[str] = ..., file_id: _Optional[str] = ..., document_json: _Optional[str] = ..., render_file_id: _Optional[str] = ..., target_id: _Optional[str] = ...) -> None: ...

class PlaceMediaResponse(_message.Message):
    __slots__ = ("object_ids", "document_file_id", "note")
    OBJECT_IDS_FIELD_NUMBER: _ClassVar[int]
    DOCUMENT_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    object_ids: _containers.RepeatedScalarFieldContainer[str]
    document_file_id: str
    note: str
    def __init__(self, object_ids: _Optional[_Iterable[str]] = ..., document_file_id: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class ExportFrameWebRequest(_message.Message):
    __slots__ = ("board_id", "frame_id", "title")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    frame_id: str
    title: str
    def __init__(self, board_id: _Optional[str] = ..., frame_id: _Optional[str] = ..., title: _Optional[str] = ...) -> None: ...

class ExportFrameWebResponse(_message.Message):
    __slots__ = ("html", "css", "standalone_html", "assets")
    HTML_FIELD_NUMBER: _ClassVar[int]
    CSS_FIELD_NUMBER: _ClassVar[int]
    STANDALONE_HTML_FIELD_NUMBER: _ClassVar[int]
    ASSETS_FIELD_NUMBER: _ClassVar[int]
    html: str
    css: str
    standalone_html: str
    assets: _containers.RepeatedCompositeFieldContainer[WebExportAsset]
    def __init__(self, html: _Optional[str] = ..., css: _Optional[str] = ..., standalone_html: _Optional[str] = ..., assets: _Optional[_Iterable[_Union[WebExportAsset, _Mapping]]] = ...) -> None: ...

class WebExportAsset(_message.Message):
    __slots__ = ("path", "file_id", "url")
    PATH_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    path: str
    file_id: str
    url: str
    def __init__(self, path: _Optional[str] = ..., file_id: _Optional[str] = ..., url: _Optional[str] = ...) -> None: ...

class SearchLibraryRequest(_message.Message):
    __slots__ = ("filter", "limit", "cursor")
    FILTER_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    filter: _assets_pb2.AssetFilter
    limit: int
    cursor: str
    def __init__(self, filter: _Optional[_Union[_assets_pb2.AssetFilter, _Mapping]] = ..., limit: _Optional[int] = ..., cursor: _Optional[str] = ...) -> None: ...

class SearchLibraryResponse(_message.Message):
    __slots__ = ("assets", "next_cursor", "total", "tag_counts")
    class TagCountsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    ASSETS_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    TAG_COUNTS_FIELD_NUMBER: _ClassVar[int]
    assets: _containers.RepeatedCompositeFieldContainer[_assets_pb2.Asset]
    next_cursor: str
    total: int
    tag_counts: _containers.ScalarMap[str, int]
    def __init__(self, assets: _Optional[_Iterable[_Union[_assets_pb2.Asset, _Mapping]]] = ..., next_cursor: _Optional[str] = ..., total: _Optional[int] = ..., tag_counts: _Optional[_Mapping[str, int]] = ...) -> None: ...

class TagLibraryAssetsRequest(_message.Message):
    __slots__ = ("asset_ids", "add", "remove", "dismiss_suggested")
    ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    ADD_FIELD_NUMBER: _ClassVar[int]
    REMOVE_FIELD_NUMBER: _ClassVar[int]
    DISMISS_SUGGESTED_FIELD_NUMBER: _ClassVar[int]
    asset_ids: _containers.RepeatedScalarFieldContainer[str]
    add: _containers.RepeatedScalarFieldContainer[str]
    remove: _containers.RepeatedScalarFieldContainer[str]
    dismiss_suggested: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, asset_ids: _Optional[_Iterable[str]] = ..., add: _Optional[_Iterable[str]] = ..., remove: _Optional[_Iterable[str]] = ..., dismiss_suggested: _Optional[_Iterable[str]] = ...) -> None: ...

class TagLibraryAssetsResponse(_message.Message):
    __slots__ = ("assets",)
    ASSETS_FIELD_NUMBER: _ClassVar[int]
    assets: _containers.RepeatedCompositeFieldContainer[_assets_pb2.Asset]
    def __init__(self, assets: _Optional[_Iterable[_Union[_assets_pb2.Asset, _Mapping]]] = ...) -> None: ...

class RunReconstruct3DRequest(_message.Message):
    __slots__ = ("file_ids", "mode", "hint", "workspace_id")
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    HINT_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    mode: _vision_pb2.ReconstructMode
    hint: str
    workspace_id: str
    def __init__(self, file_ids: _Optional[_Iterable[str]] = ..., mode: _Optional[_Union[_vision_pb2.ReconstructMode, str]] = ..., hint: _Optional[str] = ..., workspace_id: _Optional[str] = ...) -> None: ...

class RunReconstruct3DResponse(_message.Message):
    __slots__ = ("reconstruction",)
    RECONSTRUCTION_FIELD_NUMBER: _ClassVar[int]
    reconstruction: _vision_pb2.Reconstruction
    def __init__(self, reconstruction: _Optional[_Union[_vision_pb2.Reconstruction, _Mapping]] = ...) -> None: ...

class RunGetReconstructionRequest(_message.Message):
    __slots__ = ("id", "board_id", "x", "y", "workspace_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    board_id: str
    x: float
    y: float
    workspace_id: str
    def __init__(self, id: _Optional[str] = ..., board_id: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ..., workspace_id: _Optional[str] = ...) -> None: ...

class RunGetReconstructionResponse(_message.Message):
    __slots__ = ("reconstruction", "frame_id", "object_id")
    RECONSTRUCTION_FIELD_NUMBER: _ClassVar[int]
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    reconstruction: _vision_pb2.Reconstruction
    frame_id: str
    object_id: str
    def __init__(self, reconstruction: _Optional[_Union[_vision_pb2.Reconstruction, _Mapping]] = ..., frame_id: _Optional[str] = ..., object_id: _Optional[str] = ...) -> None: ...

class SearchAssetsRequest(_message.Message):
    __slots__ = ("query", "kind", "limit")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    query: str
    kind: str
    limit: int
    def __init__(self, query: _Optional[str] = ..., kind: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class SearchAssetsResponse(_message.Message):
    __slots__ = ("assets",)
    ASSETS_FIELD_NUMBER: _ClassVar[int]
    assets: _containers.RepeatedCompositeFieldContainer[BoardAsset]
    def __init__(self, assets: _Optional[_Iterable[_Union[BoardAsset, _Mapping]]] = ...) -> None: ...

class BoardAsset(_message.Message):
    __slots__ = ("board_id", "board_name", "object_id", "kind", "name", "file_id", "tags", "credit", "caption", "w", "h")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_NAME_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    CREDIT_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    board_name: str
    object_id: str
    kind: str
    name: str
    file_id: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    credit: str
    caption: str
    w: float
    h: float
    def __init__(self, board_id: _Optional[str] = ..., board_name: _Optional[str] = ..., object_id: _Optional[str] = ..., kind: _Optional[str] = ..., name: _Optional[str] = ..., file_id: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., credit: _Optional[str] = ..., caption: _Optional[str] = ..., w: _Optional[float] = ..., h: _Optional[float] = ...) -> None: ...

class AgentListLibraryItemsRequest(_message.Message):
    __slots__ = ("query", "tag", "limit")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    TAG_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    query: str
    tag: str
    limit: int
    def __init__(self, query: _Optional[str] = ..., tag: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class AgentListLibraryItemsResponse(_message.Message):
    __slots__ = ("items",)
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[AgentLibraryItem]
    def __init__(self, items: _Optional[_Iterable[_Union[AgentLibraryItem, _Mapping]]] = ...) -> None: ...

class AgentLibraryItem(_message.Message):
    __slots__ = ("id", "name", "about", "credit", "tags", "w", "h", "objects", "uses")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    CREDIT_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    USES_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    about: str
    credit: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    w: float
    h: float
    objects: int
    uses: int
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., about: _Optional[str] = ..., credit: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., w: _Optional[float] = ..., h: _Optional[float] = ..., objects: _Optional[int] = ..., uses: _Optional[int] = ...) -> None: ...

class AgentUseLibraryItemRequest(_message.Message):
    __slots__ = ("board_id", "id", "x", "y", "parent_id")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    id: str
    x: float
    y: float
    parent_id: str
    def __init__(self, board_id: _Optional[str] = ..., id: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ..., parent_id: _Optional[str] = ...) -> None: ...

class AgentUseLibraryItemResponse(_message.Message):
    __slots__ = ("object_ids", "note")
    OBJECT_IDS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    object_ids: _containers.RepeatedScalarFieldContainer[str]
    note: str
    def __init__(self, object_ids: _Optional[_Iterable[str]] = ..., note: _Optional[str] = ...) -> None: ...

class ArrangeBoardRequest(_message.Message):
    __slots__ = ("board_id", "object_ids", "layout", "gap", "columns", "base_revs", "workspace_id")
    class BaseRevsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_IDS_FIELD_NUMBER: _ClassVar[int]
    LAYOUT_FIELD_NUMBER: _ClassVar[int]
    GAP_FIELD_NUMBER: _ClassVar[int]
    COLUMNS_FIELD_NUMBER: _ClassVar[int]
    BASE_REVS_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    object_ids: _containers.RepeatedScalarFieldContainer[str]
    layout: str
    gap: float
    columns: int
    base_revs: _containers.ScalarMap[str, int]
    workspace_id: str
    def __init__(self, board_id: _Optional[str] = ..., object_ids: _Optional[_Iterable[str]] = ..., layout: _Optional[str] = ..., gap: _Optional[float] = ..., columns: _Optional[int] = ..., base_revs: _Optional[_Mapping[str, int]] = ..., workspace_id: _Optional[str] = ...) -> None: ...

class RunCreateWorkspaceRequest(_message.Message):
    __slots__ = ("name", "slug")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    name: str
    slug: str
    def __init__(self, name: _Optional[str] = ..., slug: _Optional[str] = ...) -> None: ...

class RunCreateWorkspaceResponse(_message.Message):
    __slots__ = ("workspace_id", "slug", "general_channel_id", "created", "note")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    GENERAL_CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    general_channel_id: str
    created: bool
    note: str
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., general_channel_id: _Optional[str] = ..., created: bool = ..., note: _Optional[str] = ...) -> None: ...

class RunCreateChannelRequest(_message.Message):
    __slots__ = ("workspace_id", "name", "purpose", "with_board", "board_title")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    WITH_BOARD_FIELD_NUMBER: _ClassVar[int]
    BOARD_TITLE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    name: str
    purpose: str
    with_board: bool
    board_title: str
    def __init__(self, workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., purpose: _Optional[str] = ..., with_board: bool = ..., board_title: _Optional[str] = ...) -> None: ...

class RunCreateChannelResponse(_message.Message):
    __slots__ = ("channel_id", "created", "board_id", "note")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    created: bool
    board_id: str
    note: str
    def __init__(self, channel_id: _Optional[str] = ..., created: bool = ..., board_id: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class ArrangeBoardResponse(_message.Message):
    __slots__ = ("moved", "note", "conflict_ids", "conflict_note")
    MOVED_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    CONFLICT_IDS_FIELD_NUMBER: _ClassVar[int]
    CONFLICT_NOTE_FIELD_NUMBER: _ClassVar[int]
    moved: int
    note: str
    conflict_ids: _containers.RepeatedScalarFieldContainer[str]
    conflict_note: str
    def __init__(self, moved: _Optional[int] = ..., note: _Optional[str] = ..., conflict_ids: _Optional[_Iterable[str]] = ..., conflict_note: _Optional[str] = ...) -> None: ...

class OpenPullRequestRequest(_message.Message):
    __slots__ = ("title", "body", "head_sha", "draft", "repo", "branch", "base_branch")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    DRAFT_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    BASE_BRANCH_FIELD_NUMBER: _ClassVar[int]
    title: str
    body: str
    head_sha: str
    draft: bool
    repo: str
    branch: str
    base_branch: str
    def __init__(self, title: _Optional[str] = ..., body: _Optional[str] = ..., head_sha: _Optional[str] = ..., draft: bool = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ..., base_branch: _Optional[str] = ...) -> None: ...

class OpenPullRequestResponse(_message.Message):
    __slots__ = ("pr_url", "pr_number", "refused")
    PR_URL_FIELD_NUMBER: _ClassVar[int]
    PR_NUMBER_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    pr_url: str
    pr_number: int
    refused: GuardrailRefusal
    def __init__(self, pr_url: _Optional[str] = ..., pr_number: _Optional[int] = ..., refused: _Optional[_Union[GuardrailRefusal, _Mapping]] = ...) -> None: ...

class ClosePullRequestRequest(_message.Message):
    __slots__ = ("repo", "pr_number", "comment")
    REPO_FIELD_NUMBER: _ClassVar[int]
    PR_NUMBER_FIELD_NUMBER: _ClassVar[int]
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    repo: str
    pr_number: int
    comment: str
    def __init__(self, repo: _Optional[str] = ..., pr_number: _Optional[int] = ..., comment: _Optional[str] = ...) -> None: ...

class ClosePullRequestResponse(_message.Message):
    __slots__ = ("pr_url", "state", "refused")
    PR_URL_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    pr_url: str
    state: str
    refused: GuardrailRefusal
    def __init__(self, pr_url: _Optional[str] = ..., state: _Optional[str] = ..., refused: _Optional[_Union[GuardrailRefusal, _Mapping]] = ...) -> None: ...

class GuardrailRefusal(_message.Message):
    __slots__ = ("guardrail_id", "text", "reason")
    GUARDRAIL_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    guardrail_id: str
    text: str
    reason: str
    def __init__(self, guardrail_id: _Optional[str] = ..., text: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class RequestCiWatchRequest(_message.Message):
    __slots__ = ("head_sha", "workflows")
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    WORKFLOWS_FIELD_NUMBER: _ClassVar[int]
    head_sha: str
    workflows: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, head_sha: _Optional[str] = ..., workflows: _Optional[_Iterable[str]] = ...) -> None: ...

class RequestCiWatchResponse(_message.Message):
    __slots__ = ("watch_id",)
    WATCH_ID_FIELD_NUMBER: _ClassVar[int]
    watch_id: str
    def __init__(self, watch_id: _Optional[str] = ...) -> None: ...

class GetCiFailureRequest(_message.Message):
    __slots__ = ("head_sha",)
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    head_sha: str
    def __init__(self, head_sha: _Optional[str] = ...) -> None: ...

class GetCiFailureResponse(_message.Message):
    __slots__ = ("complete", "green", "checks", "failed_log_excerpt")
    COMPLETE_FIELD_NUMBER: _ClassVar[int]
    GREEN_FIELD_NUMBER: _ClassVar[int]
    CHECKS_FIELD_NUMBER: _ClassVar[int]
    FAILED_LOG_EXCERPT_FIELD_NUMBER: _ClassVar[int]
    complete: bool
    green: bool
    checks: _containers.RepeatedCompositeFieldContainer[_blocks_pb2.Check]
    failed_log_excerpt: str
    def __init__(self, complete: bool = ..., green: bool = ..., checks: _Optional[_Iterable[_Union[_blocks_pb2.Check, _Mapping]]] = ..., failed_log_excerpt: _Optional[str] = ...) -> None: ...

class ReleaseStatusRequest(_message.Message):
    __slots__ = ("repo", "pr_number", "sha")
    REPO_FIELD_NUMBER: _ClassVar[int]
    PR_NUMBER_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    repo: str
    pr_number: int
    sha: str
    def __init__(self, repo: _Optional[str] = ..., pr_number: _Optional[int] = ..., sha: _Optional[str] = ...) -> None: ...

class ReleaseStatusResponse(_message.Message):
    __slots__ = ("repo", "pr_number", "sha", "merged", "merged_at", "summary", "workflows", "platforms", "facts", "unread")
    REPO_FIELD_NUMBER: _ClassVar[int]
    PR_NUMBER_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    MERGED_FIELD_NUMBER: _ClassVar[int]
    MERGED_AT_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    WORKFLOWS_FIELD_NUMBER: _ClassVar[int]
    PLATFORMS_FIELD_NUMBER: _ClassVar[int]
    FACTS_FIELD_NUMBER: _ClassVar[int]
    UNREAD_FIELD_NUMBER: _ClassVar[int]
    repo: str
    pr_number: int
    sha: str
    merged: bool
    merged_at: _timestamp_pb2.Timestamp
    summary: str
    workflows: _containers.RepeatedCompositeFieldContainer[ReleaseWorkflow]
    platforms: _containers.RepeatedCompositeFieldContainer[ReleasePlatform]
    facts: _containers.RepeatedScalarFieldContainer[str]
    unread: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, repo: _Optional[str] = ..., pr_number: _Optional[int] = ..., sha: _Optional[str] = ..., merged: bool = ..., merged_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., summary: _Optional[str] = ..., workflows: _Optional[_Iterable[_Union[ReleaseWorkflow, _Mapping]]] = ..., platforms: _Optional[_Iterable[_Union[ReleasePlatform, _Mapping]]] = ..., facts: _Optional[_Iterable[str]] = ..., unread: _Optional[_Iterable[str]] = ...) -> None: ...

class ReleaseWorkflow(_message.Message):
    __slots__ = ("name", "status", "conclusion", "url", "started_at", "completed_at", "jobs")
    NAME_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CONCLUSION_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_AT_FIELD_NUMBER: _ClassVar[int]
    JOBS_FIELD_NUMBER: _ClassVar[int]
    name: str
    status: str
    conclusion: str
    url: str
    started_at: _timestamp_pb2.Timestamp
    completed_at: _timestamp_pb2.Timestamp
    jobs: _containers.RepeatedCompositeFieldContainer[ReleaseJob]
    def __init__(self, name: _Optional[str] = ..., status: _Optional[str] = ..., conclusion: _Optional[str] = ..., url: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., completed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., jobs: _Optional[_Iterable[_Union[ReleaseJob, _Mapping]]] = ...) -> None: ...

class ReleaseJob(_message.Message):
    __slots__ = ("name", "conclusion", "completed_at")
    NAME_FIELD_NUMBER: _ClassVar[int]
    CONCLUSION_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_AT_FIELD_NUMBER: _ClassVar[int]
    name: str
    conclusion: str
    completed_at: _timestamp_pb2.Timestamp
    def __init__(self, name: _Optional[str] = ..., conclusion: _Optional[str] = ..., completed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ReleasePlatform(_message.Message):
    __slots__ = ("platform", "delivery", "build_number", "runtime_version", "update_id", "update_group_id", "published_at", "note", "serving_update_id", "newer_serving")
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    BUILD_NUMBER_FIELD_NUMBER: _ClassVar[int]
    RUNTIME_VERSION_FIELD_NUMBER: _ClassVar[int]
    UPDATE_ID_FIELD_NUMBER: _ClassVar[int]
    UPDATE_GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    PUBLISHED_AT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    SERVING_UPDATE_ID_FIELD_NUMBER: _ClassVar[int]
    NEWER_SERVING_FIELD_NUMBER: _ClassVar[int]
    platform: str
    delivery: str
    build_number: str
    runtime_version: str
    update_id: str
    update_group_id: str
    published_at: _timestamp_pb2.Timestamp
    note: str
    serving_update_id: str
    newer_serving: bool
    def __init__(self, platform: _Optional[str] = ..., delivery: _Optional[str] = ..., build_number: _Optional[str] = ..., runtime_version: _Optional[str] = ..., update_id: _Optional[str] = ..., update_group_id: _Optional[str] = ..., published_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., note: _Optional[str] = ..., serving_update_id: _Optional[str] = ..., newer_serving: bool = ...) -> None: ...

class RecordDecisionRequest(_message.Message):
    __slots__ = ("title", "body", "tags")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    title: str
    body: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, title: _Optional[str] = ..., body: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ...) -> None: ...

class RecordDecisionResponse(_message.Message):
    __slots__ = ("decision_id",)
    DECISION_ID_FIELD_NUMBER: _ClassVar[int]
    decision_id: str
    def __init__(self, decision_id: _Optional[str] = ...) -> None: ...

class RememberRequest(_message.Message):
    __slots__ = ("key", "value")
    KEY_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    key: str
    value: str
    def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...

class RememberResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ReportMigrationProofRequest(_message.Message):
    __slots__ = ("tier", "ok", "duration_ms", "tool", "detail")
    TIER_FIELD_NUMBER: _ClassVar[int]
    OK_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    TOOL_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    tier: str
    ok: bool
    duration_ms: int
    tool: str
    detail: str
    def __init__(self, tier: _Optional[str] = ..., ok: bool = ..., duration_ms: _Optional[int] = ..., tool: _Optional[str] = ..., detail: _Optional[str] = ...) -> None: ...

class ReportMigrationProofResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AskProductDatabaseRequest(_message.Message):
    __slots__ = ("query", "database")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    DATABASE_FIELD_NUMBER: _ClassVar[int]
    query: str
    database: str
    def __init__(self, query: _Optional[str] = ..., database: _Optional[str] = ...) -> None: ...

class ColumnSummary(_message.Message):
    __slots__ = ("name", "nulls", "distinct", "min", "max")
    NAME_FIELD_NUMBER: _ClassVar[int]
    NULLS_FIELD_NUMBER: _ClassVar[int]
    DISTINCT_FIELD_NUMBER: _ClassVar[int]
    MIN_FIELD_NUMBER: _ClassVar[int]
    MAX_FIELD_NUMBER: _ClassVar[int]
    name: str
    nulls: int
    distinct: int
    min: str
    max: str
    def __init__(self, name: _Optional[str] = ..., nulls: _Optional[int] = ..., distinct: _Optional[int] = ..., min: _Optional[str] = ..., max: _Optional[str] = ...) -> None: ...

class AskProductDatabaseResponse(_message.Message):
    __slots__ = ("rows", "capped", "columns", "duration_ms", "error")
    ROWS_FIELD_NUMBER: _ClassVar[int]
    CAPPED_FIELD_NUMBER: _ClassVar[int]
    COLUMNS_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    rows: int
    capped: bool
    columns: _containers.RepeatedCompositeFieldContainer[ColumnSummary]
    duration_ms: int
    error: str
    def __init__(self, rows: _Optional[int] = ..., capped: bool = ..., columns: _Optional[_Iterable[_Union[ColumnSummary, _Mapping]]] = ..., duration_ms: _Optional[int] = ..., error: _Optional[str] = ...) -> None: ...

class MigrationFile(_message.Message):
    __slots__ = ("name", "sql")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SQL_FIELD_NUMBER: _ClassVar[int]
    name: str
    sql: str
    def __init__(self, name: _Optional[str] = ..., sql: _Optional[str] = ...) -> None: ...

class ProveMigrationOnCloneRequest(_message.Message):
    __slots__ = ("files", "database")
    FILES_FIELD_NUMBER: _ClassVar[int]
    DATABASE_FIELD_NUMBER: _ClassVar[int]
    files: _containers.RepeatedCompositeFieldContainer[MigrationFile]
    database: str
    def __init__(self, files: _Optional[_Iterable[_Union[MigrationFile, _Mapping]]] = ..., database: _Optional[str] = ...) -> None: ...

class ProveMigrationOnCloneResponse(_message.Message):
    __slots__ = ("ok", "duration_ms", "clone_ms", "detail", "cost_usd")
    OK_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    CLONE_MS_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    ok: bool
    duration_ms: int
    clone_ms: int
    detail: str
    cost_usd: float
    def __init__(self, ok: bool = ..., duration_ms: _Optional[int] = ..., clone_ms: _Optional[int] = ..., detail: _Optional[str] = ..., cost_usd: _Optional[float] = ...) -> None: ...

class Usage(_message.Message):
    __slots__ = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens", "cost_usd", "model")
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    CACHE_READ_INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    CACHE_CREATION_INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    COST_USD_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    input_tokens: int
    output_tokens: int
    cache_read_input_tokens: int
    cache_creation_input_tokens: int
    cost_usd: float
    model: str
    def __init__(self, input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., cache_read_input_tokens: _Optional[int] = ..., cache_creation_input_tokens: _Optional[int] = ..., cost_usd: _Optional[float] = ..., model: _Optional[str] = ...) -> None: ...

class RunEvent(_message.Message):
    __slots__ = ("seq", "at", "kind", "sdk_session_id", "text", "tool_name", "tool_use_id", "tool_input", "tool_output", "tool_output_sha256", "is_error", "usage", "result_subtype", "num_turns", "duration_ms")
    SEQ_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SDK_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    TOOL_NAME_FIELD_NUMBER: _ClassVar[int]
    TOOL_USE_ID_FIELD_NUMBER: _ClassVar[int]
    TOOL_INPUT_FIELD_NUMBER: _ClassVar[int]
    TOOL_OUTPUT_FIELD_NUMBER: _ClassVar[int]
    TOOL_OUTPUT_SHA256_FIELD_NUMBER: _ClassVar[int]
    IS_ERROR_FIELD_NUMBER: _ClassVar[int]
    USAGE_FIELD_NUMBER: _ClassVar[int]
    RESULT_SUBTYPE_FIELD_NUMBER: _ClassVar[int]
    NUM_TURNS_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    seq: int
    at: _timestamp_pb2.Timestamp
    kind: RunEventKind
    sdk_session_id: str
    text: str
    tool_name: str
    tool_use_id: str
    tool_input: _struct_pb2.Struct
    tool_output: str
    tool_output_sha256: str
    is_error: bool
    usage: Usage
    result_subtype: str
    num_turns: int
    duration_ms: int
    def __init__(self, seq: _Optional[int] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., kind: _Optional[_Union[RunEventKind, str]] = ..., sdk_session_id: _Optional[str] = ..., text: _Optional[str] = ..., tool_name: _Optional[str] = ..., tool_use_id: _Optional[str] = ..., tool_input: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ..., tool_output: _Optional[str] = ..., tool_output_sha256: _Optional[str] = ..., is_error: bool = ..., usage: _Optional[_Union[Usage, _Mapping]] = ..., result_subtype: _Optional[str] = ..., num_turns: _Optional[int] = ..., duration_ms: _Optional[int] = ...) -> None: ...

class StreamEventsRequest(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: RunEvent
    def __init__(self, event: _Optional[_Union[RunEvent, _Mapping]] = ...) -> None: ...

class StreamEventsResponse(_message.Message):
    __slots__ = ("accepted",)
    ACCEPTED_FIELD_NUMBER: _ClassVar[int]
    accepted: int
    def __init__(self, accepted: _Optional[int] = ...) -> None: ...

class SessionEntry(_message.Message):
    __slots__ = ("session_id", "project_key", "subpath", "seq", "entry_uuid", "payload", "created_at")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    PROJECT_KEY_FIELD_NUMBER: _ClassVar[int]
    SUBPATH_FIELD_NUMBER: _ClassVar[int]
    SEQ_FIELD_NUMBER: _ClassVar[int]
    ENTRY_UUID_FIELD_NUMBER: _ClassVar[int]
    PAYLOAD_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    project_key: str
    subpath: str
    seq: int
    entry_uuid: str
    payload: bytes
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, session_id: _Optional[str] = ..., project_key: _Optional[str] = ..., subpath: _Optional[str] = ..., seq: _Optional[int] = ..., entry_uuid: _Optional[str] = ..., payload: _Optional[bytes] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SessionSummary(_message.Message):
    __slots__ = ("session_id", "mtime_ms", "data")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    MTIME_MS_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    mtime_ms: int
    data: _struct_pb2.Struct
    def __init__(self, session_id: _Optional[str] = ..., mtime_ms: _Optional[int] = ..., data: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ...) -> None: ...

class SessionStorePutRequest(_message.Message):
    __slots__ = ("entries", "summary")
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[SessionEntry]
    summary: SessionSummary
    def __init__(self, entries: _Optional[_Iterable[_Union[SessionEntry, _Mapping]]] = ..., summary: _Optional[_Union[SessionSummary, _Mapping]] = ...) -> None: ...

class SessionStorePutResponse(_message.Message):
    __slots__ = ("written",)
    WRITTEN_FIELD_NUMBER: _ClassVar[int]
    written: int
    def __init__(self, written: _Optional[int] = ...) -> None: ...

class SessionStoreListRequest(_message.Message):
    __slots__ = ("session_id", "project_key", "subpath", "after_seq", "limit")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    PROJECT_KEY_FIELD_NUMBER: _ClassVar[int]
    SUBPATH_FIELD_NUMBER: _ClassVar[int]
    AFTER_SEQ_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    project_key: str
    subpath: str
    after_seq: int
    limit: int
    def __init__(self, session_id: _Optional[str] = ..., project_key: _Optional[str] = ..., subpath: _Optional[str] = ..., after_seq: _Optional[int] = ..., limit: _Optional[int] = ...) -> None: ...

class SessionStoreListResponse(_message.Message):
    __slots__ = ("entries", "has_more", "found")
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    HAS_MORE_FIELD_NUMBER: _ClassVar[int]
    FOUND_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[SessionEntry]
    has_more: bool
    found: bool
    def __init__(self, entries: _Optional[_Iterable[_Union[SessionEntry, _Mapping]]] = ..., has_more: bool = ..., found: bool = ...) -> None: ...

class SessionStoreListSessionsRequest(_message.Message):
    __slots__ = ("project_key",)
    PROJECT_KEY_FIELD_NUMBER: _ClassVar[int]
    project_key: str
    def __init__(self, project_key: _Optional[str] = ...) -> None: ...

class SessionStoreListSessionsResponse(_message.Message):
    __slots__ = ("sessions",)
    SESSIONS_FIELD_NUMBER: _ClassVar[int]
    sessions: _containers.RepeatedCompositeFieldContainer[SessionSummary]
    def __init__(self, sessions: _Optional[_Iterable[_Union[SessionSummary, _Mapping]]] = ...) -> None: ...

class SessionStoreListSubkeysRequest(_message.Message):
    __slots__ = ("session_id", "project_key")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    PROJECT_KEY_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    project_key: str
    def __init__(self, session_id: _Optional[str] = ..., project_key: _Optional[str] = ...) -> None: ...

class SessionStoreListSubkeysResponse(_message.Message):
    __slots__ = ("subpaths",)
    SUBPATHS_FIELD_NUMBER: _ClassVar[int]
    subpaths: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, subpaths: _Optional[_Iterable[str]] = ...) -> None: ...

class SessionStoreDeleteRequest(_message.Message):
    __slots__ = ("session_id", "project_key", "subpath")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    PROJECT_KEY_FIELD_NUMBER: _ClassVar[int]
    SUBPATH_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    project_key: str
    subpath: str
    def __init__(self, session_id: _Optional[str] = ..., project_key: _Optional[str] = ..., subpath: _Optional[str] = ...) -> None: ...

class SessionStoreDeleteResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class InboxItem(_message.Message):
    __slots__ = ("seq", "kind", "user_id", "user_name", "text", "gate_id", "decision", "card_id", "at", "handoff")
    SEQ_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_NAME_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    GATE_ID_FIELD_NUMBER: _ClassVar[int]
    DECISION_FIELD_NUMBER: _ClassVar[int]
    CARD_ID_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    HANDOFF_FIELD_NUMBER: _ClassVar[int]
    seq: int
    kind: InboxKind
    user_id: str
    user_name: str
    text: str
    gate_id: str
    decision: str
    card_id: str
    at: _timestamp_pb2.Timestamp
    handoff: HandoffStatus
    def __init__(self, seq: _Optional[int] = ..., kind: _Optional[_Union[InboxKind, str]] = ..., user_id: _Optional[str] = ..., user_name: _Optional[str] = ..., text: _Optional[str] = ..., gate_id: _Optional[str] = ..., decision: _Optional[str] = ..., card_id: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., handoff: _Optional[_Union[HandoffStatus, _Mapping]] = ...) -> None: ...

class PollInboxRequest(_message.Message):
    __slots__ = ("after_seq", "wait_ms")
    AFTER_SEQ_FIELD_NUMBER: _ClassVar[int]
    WAIT_MS_FIELD_NUMBER: _ClassVar[int]
    after_seq: int
    wait_ms: int
    def __init__(self, after_seq: _Optional[int] = ..., wait_ms: _Optional[int] = ...) -> None: ...

class PollInboxResponse(_message.Message):
    __slots__ = ("items",)
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[InboxItem]
    def __init__(self, items: _Optional[_Iterable[_Union[InboxItem, _Mapping]]] = ...) -> None: ...

class AwaitStartRequest(_message.Message):
    __slots__ = ("wait_ms",)
    WAIT_MS_FIELD_NUMBER: _ClassVar[int]
    wait_ms: int
    def __init__(self, wait_ms: _Optional[int] = ...) -> None: ...

class AwaitStartResponse(_message.Message):
    __slots__ = ("state", "context")
    STATE_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    state: _workspace_pb2.PreparationState
    context: RunContext
    def __init__(self, state: _Optional[_Union[_workspace_pb2.PreparationState, str]] = ..., context: _Optional[_Union[RunContext, _Mapping]] = ...) -> None: ...

class StartRunRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "thread_root_id", "agent_id", "requested_by", "instructions", "mode", "repo", "skip_neural_knowledge", "envelope_usd", "task_id", "continue_run_id", "note", "preparation_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    INSTRUCTIONS_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    SKIP_NEURAL_KNOWLEDGE_FIELD_NUMBER: _ClassVar[int]
    ENVELOPE_USD_FIELD_NUMBER: _ClassVar[int]
    TASK_ID_FIELD_NUMBER: _ClassVar[int]
    CONTINUE_RUN_ID_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    PREPARATION_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    thread_root_id: str
    agent_id: str
    requested_by: str
    instructions: str
    mode: str
    repo: str
    skip_neural_knowledge: bool
    envelope_usd: float
    task_id: str
    continue_run_id: str
    note: str
    preparation_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., requested_by: _Optional[str] = ..., instructions: _Optional[str] = ..., mode: _Optional[str] = ..., repo: _Optional[str] = ..., skip_neural_knowledge: bool = ..., envelope_usd: _Optional[float] = ..., task_id: _Optional[str] = ..., continue_run_id: _Optional[str] = ..., note: _Optional[str] = ..., preparation_id: _Optional[str] = ...) -> None: ...

class StartRunResponse(_message.Message):
    __slots__ = ("run", "ack_message_id")
    RUN_FIELD_NUMBER: _ClassVar[int]
    ACK_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    run: _agent_pb2.Run
    ack_message_id: str
    def __init__(self, run: _Optional[_Union[_agent_pb2.Run, _Mapping]] = ..., ack_message_id: _Optional[str] = ...) -> None: ...

class PrepareRunRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "thread_root_id", "agent_id", "requested_by", "ttl_seconds")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    TTL_SECONDS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    thread_root_id: str
    agent_id: str
    requested_by: str
    ttl_seconds: int
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., requested_by: _Optional[str] = ..., ttl_seconds: _Optional[int] = ...) -> None: ...

class PrepareRunResponse(_message.Message):
    __slots__ = ("preparation_id", "state", "expires_at")
    PREPARATION_ID_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    preparation_id: str
    state: _workspace_pb2.PreparationState
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, preparation_id: _Optional[str] = ..., state: _Optional[_Union[_workspace_pb2.PreparationState, str]] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CancelPreparationRequest(_message.Message):
    __slots__ = ("preparation_id", "reason")
    PREPARATION_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    preparation_id: str
    reason: _workspace_pb2.PreparationState
    def __init__(self, preparation_id: _Optional[str] = ..., reason: _Optional[_Union[_workspace_pb2.PreparationState, str]] = ...) -> None: ...

class CancelPreparationResponse(_message.Message):
    __slots__ = ("state",)
    STATE_FIELD_NUMBER: _ClassVar[int]
    state: _workspace_pb2.PreparationState
    def __init__(self, state: _Optional[_Union[_workspace_pb2.PreparationState, str]] = ...) -> None: ...

class StageReplyRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "thread_root_id", "agent_id", "requested_by", "text")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    thread_root_id: str
    agent_id: str
    requested_by: str
    text: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., agent_id: _Optional[str] = ..., requested_by: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class StageReplyResponse(_message.Message):
    __slots__ = ("staged",)
    STAGED_FIELD_NUMBER: _ClassVar[int]
    staged: bool
    def __init__(self, staged: bool = ...) -> None: ...

class GetRunRequest(_message.Message):
    __slots__ = ("run_id",)
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    def __init__(self, run_id: _Optional[str] = ...) -> None: ...

class GetRunReplayRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "run_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    run_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., run_id: _Optional[str] = ...) -> None: ...

class GetRunReplayResponse(_message.Message):
    __slots__ = ("replay",)
    REPLAY_FIELD_NUMBER: _ClassVar[int]
    replay: _board_pb2.RunReplay
    def __init__(self, replay: _Optional[_Union[_board_pb2.RunReplay, _Mapping]] = ...) -> None: ...

class GetRunResponse(_message.Message):
    __slots__ = ("run", "sdk_session_id", "head_sha", "gates")
    RUN_FIELD_NUMBER: _ClassVar[int]
    SDK_SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    GATES_FIELD_NUMBER: _ClassVar[int]
    run: _agent_pb2.Run
    sdk_session_id: str
    head_sha: str
    gates: _containers.RepeatedCompositeFieldContainer[Gate]
    def __init__(self, run: _Optional[_Union[_agent_pb2.Run, _Mapping]] = ..., sdk_session_id: _Optional[str] = ..., head_sha: _Optional[str] = ..., gates: _Optional[_Iterable[_Union[Gate, _Mapping]]] = ...) -> None: ...

class Gate(_message.Message):
    __slots__ = ("id", "kind", "subject_hash", "required_approvers", "min_approvals", "expires_at", "decision", "decisions")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SUBJECT_HASH_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_APPROVERS_FIELD_NUMBER: _ClassVar[int]
    MIN_APPROVALS_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    DECISION_FIELD_NUMBER: _ClassVar[int]
    DECISIONS_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: _blocks_pb2.GateKind
    subject_hash: str
    required_approvers: _containers.RepeatedScalarFieldContainer[str]
    min_approvals: int
    expires_at: _timestamp_pb2.Timestamp
    decision: str
    decisions: _containers.RepeatedCompositeFieldContainer[GateDecision]
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[_Union[_blocks_pb2.GateKind, str]] = ..., subject_hash: _Optional[str] = ..., required_approvers: _Optional[_Iterable[str]] = ..., min_approvals: _Optional[int] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., decision: _Optional[str] = ..., decisions: _Optional[_Iterable[_Union[GateDecision, _Mapping]]] = ...) -> None: ...

class GateDecision(_message.Message):
    __slots__ = ("user_id", "decision", "feedback", "at")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    DECISION_FIELD_NUMBER: _ClassVar[int]
    FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    decision: str
    feedback: str
    at: _timestamp_pb2.Timestamp
    def __init__(self, user_id: _Optional[str] = ..., decision: _Optional[str] = ..., feedback: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListRunsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "thread_root_id", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    thread_root_id: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListRunsResponse(_message.Message):
    __slots__ = ("runs",)
    RUNS_FIELD_NUMBER: _ClassVar[int]
    runs: _containers.RepeatedCompositeFieldContainer[_agent_pb2.Run]
    def __init__(self, runs: _Optional[_Iterable[_Union[_agent_pb2.Run, _Mapping]]] = ...) -> None: ...

class DecideGateRequest(_message.Message):
    __slots__ = ("run_id", "gate_id", "user_id", "decision", "feedback")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    GATE_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    DECISION_FIELD_NUMBER: _ClassVar[int]
    FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    gate_id: str
    user_id: str
    decision: str
    feedback: str
    def __init__(self, run_id: _Optional[str] = ..., gate_id: _Optional[str] = ..., user_id: _Optional[str] = ..., decision: _Optional[str] = ..., feedback: _Optional[str] = ...) -> None: ...

class DecideGateResponse(_message.Message):
    __slots__ = ("gate",)
    GATE_FIELD_NUMBER: _ClassVar[int]
    gate: Gate
    def __init__(self, gate: _Optional[_Union[Gate, _Mapping]] = ...) -> None: ...

class SteerRunRequest(_message.Message):
    __slots__ = ("run_id", "user_id", "text")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    user_id: str
    text: str
    def __init__(self, run_id: _Optional[str] = ..., user_id: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class SteerRunResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CancelRunRequest(_message.Message):
    __slots__ = ("run_id", "user_id", "reason")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    user_id: str
    reason: str
    def __init__(self, run_id: _Optional[str] = ..., user_id: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CancelRunResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListRunEventsRequest(_message.Message):
    __slots__ = ("run_id", "after_seq", "limit")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    AFTER_SEQ_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    after_seq: int
    limit: int
    def __init__(self, run_id: _Optional[str] = ..., after_seq: _Optional[int] = ..., limit: _Optional[int] = ...) -> None: ...

class ListRunEventsResponse(_message.Message):
    __slots__ = ("events", "has_more")
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    HAS_MORE_FIELD_NUMBER: _ClassVar[int]
    events: _containers.RepeatedCompositeFieldContainer[RunEvent]
    has_more: bool
    def __init__(self, events: _Optional[_Iterable[_Union[RunEvent, _Mapping]]] = ..., has_more: bool = ...) -> None: ...

class RefreshNeuralKnowledgeRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "requested_by")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    requested_by: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., requested_by: _Optional[str] = ...) -> None: ...

class RefreshNeuralKnowledgeResponse(_message.Message):
    __slots__ = ("channel_id", "thread_root_id", "started")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    STARTED_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    thread_root_id: str
    started: bool
    def __init__(self, channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., started: bool = ...) -> None: ...

class OpenThreadRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "text")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    text: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class OpenThreadResponse(_message.Message):
    __slots__ = ("thread_root_id",)
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    thread_root_id: str
    def __init__(self, thread_root_id: _Optional[str] = ...) -> None: ...

class SetUpPreviewWorkflowRequest(_message.Message):
    __slots__ = ("workspace_id", "repos", "base_branch", "api_url", "secret_name", "branch")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOS_FIELD_NUMBER: _ClassVar[int]
    BASE_BRANCH_FIELD_NUMBER: _ClassVar[int]
    API_URL_FIELD_NUMBER: _ClassVar[int]
    SECRET_NAME_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repos: _containers.RepeatedScalarFieldContainer[str]
    base_branch: str
    api_url: str
    secret_name: str
    branch: str
    def __init__(self, workspace_id: _Optional[str] = ..., repos: _Optional[_Iterable[str]] = ..., base_branch: _Optional[str] = ..., api_url: _Optional[str] = ..., secret_name: _Optional[str] = ..., branch: _Optional[str] = ...) -> None: ...

class PreviewWorkflowResult(_message.Message):
    __slots__ = ("repo", "status", "pull_request_url", "branch", "base_branch", "workflow_path", "reason")
    REPO_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_URL_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    BASE_BRANCH_FIELD_NUMBER: _ClassVar[int]
    WORKFLOW_PATH_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    repo: str
    status: str
    pull_request_url: str
    branch: str
    base_branch: str
    workflow_path: str
    reason: str
    def __init__(self, repo: _Optional[str] = ..., status: _Optional[str] = ..., pull_request_url: _Optional[str] = ..., branch: _Optional[str] = ..., base_branch: _Optional[str] = ..., workflow_path: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class SetUpPreviewWorkflowResponse(_message.Message):
    __slots__ = ("results",)
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[PreviewWorkflowResult]
    def __init__(self, results: _Optional[_Iterable[_Union[PreviewWorkflowResult, _Mapping]]] = ...) -> None: ...

class RegisterDeploymentRequest(_message.Message):
    __slots__ = ("workspace_id", "slug", "repo", "description")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    repo: str
    description: str
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., repo: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class RegisterDeploymentResponse(_message.Message):
    __slots__ = ("url",)
    URL_FIELD_NUMBER: _ClassVar[int]
    url: str
    def __init__(self, url: _Optional[str] = ...) -> None: ...

class GetDeploymentRequest(_message.Message):
    __slots__ = ("slug",)
    SLUG_FIELD_NUMBER: _ClassVar[int]
    slug: str
    def __init__(self, slug: _Optional[str] = ...) -> None: ...

class ProductProcess(_message.Message):
    __slots__ = ("name", "kind", "size", "cpu", "memory", "port", "public", "min", "max", "schedule", "timeout_seconds", "command", "volume", "scratch_gi")
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    CPU_FIELD_NUMBER: _ClassVar[int]
    MEMORY_FIELD_NUMBER: _ClassVar[int]
    PORT_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_FIELD_NUMBER: _ClassVar[int]
    MIN_FIELD_NUMBER: _ClassVar[int]
    MAX_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    TIMEOUT_SECONDS_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    SCRATCH_GI_FIELD_NUMBER: _ClassVar[int]
    name: str
    kind: str
    size: str
    cpu: str
    memory: str
    port: int
    public: bool
    min: int
    max: int
    schedule: str
    timeout_seconds: int
    command: _containers.RepeatedScalarFieldContainer[str]
    volume: str
    scratch_gi: int
    def __init__(self, name: _Optional[str] = ..., kind: _Optional[str] = ..., size: _Optional[str] = ..., cpu: _Optional[str] = ..., memory: _Optional[str] = ..., port: _Optional[int] = ..., public: bool = ..., min: _Optional[int] = ..., max: _Optional[int] = ..., schedule: _Optional[str] = ..., timeout_seconds: _Optional[int] = ..., command: _Optional[_Iterable[str]] = ..., volume: _Optional[str] = ..., scratch_gi: _Optional[int] = ...) -> None: ...

class ProductParts(_message.Message):
    __slots__ = ("databases", "cache_size", "buckets", "datasets", "library")
    DATABASES_FIELD_NUMBER: _ClassVar[int]
    CACHE_SIZE_FIELD_NUMBER: _ClassVar[int]
    BUCKETS_FIELD_NUMBER: _ClassVar[int]
    DATASETS_FIELD_NUMBER: _ClassVar[int]
    LIBRARY_FIELD_NUMBER: _ClassVar[int]
    databases: _containers.RepeatedCompositeFieldContainer[ProductDatabase]
    cache_size: str
    buckets: _containers.RepeatedScalarFieldContainer[str]
    datasets: _containers.RepeatedScalarFieldContainer[str]
    library: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, databases: _Optional[_Iterable[_Union[ProductDatabase, _Mapping]]] = ..., cache_size: _Optional[str] = ..., buckets: _Optional[_Iterable[str]] = ..., datasets: _Optional[_Iterable[str]] = ..., library: _Optional[_Iterable[str]] = ...) -> None: ...

class ProductDatabase(_message.Message):
    __slots__ = ("name", "size", "storage", "extensions")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    STORAGE_FIELD_NUMBER: _ClassVar[int]
    EXTENSIONS_FIELD_NUMBER: _ClassVar[int]
    name: str
    size: str
    storage: str
    extensions: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, name: _Optional[str] = ..., size: _Optional[str] = ..., storage: _Optional[str] = ..., extensions: _Optional[_Iterable[str]] = ...) -> None: ...

class ProductSpecChange(_message.Message):
    __slots__ = ("kind", "name", "remove", "size", "min", "max", "schedule", "storage", "extensions", "command", "scratch", "timeout", "value")
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    REMOVE_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    MIN_FIELD_NUMBER: _ClassVar[int]
    MAX_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    STORAGE_FIELD_NUMBER: _ClassVar[int]
    EXTENSIONS_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    SCRATCH_FIELD_NUMBER: _ClassVar[int]
    TIMEOUT_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    kind: str
    name: str
    remove: bool
    size: str
    min: int
    max: int
    schedule: str
    storage: str
    extensions: _containers.RepeatedScalarFieldContainer[str]
    command: _containers.RepeatedScalarFieldContainer[str]
    scratch: str
    timeout: str
    value: str
    def __init__(self, kind: _Optional[str] = ..., name: _Optional[str] = ..., remove: bool = ..., size: _Optional[str] = ..., min: _Optional[int] = ..., max: _Optional[int] = ..., schedule: _Optional[str] = ..., storage: _Optional[str] = ..., extensions: _Optional[_Iterable[str]] = ..., command: _Optional[_Iterable[str]] = ..., scratch: _Optional[str] = ..., timeout: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...

class PreviewProductSpecRequest(_message.Message):
    __slots__ = ("slug", "change", "text")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    CHANGE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    slug: str
    change: ProductSpecChange
    text: str
    def __init__(self, slug: _Optional[str] = ..., change: _Optional[_Union[ProductSpecChange, _Mapping]] = ..., text: _Optional[str] = ...) -> None: ...

class PreviewProductSpecResponse(_message.Message):
    __slots__ = ("text", "before", "after", "problems")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    BEFORE_FIELD_NUMBER: _ClassVar[int]
    AFTER_FIELD_NUMBER: _ClassVar[int]
    PROBLEMS_FIELD_NUMBER: _ClassVar[int]
    text: str
    before: ProductCost
    after: ProductCost
    problems: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, text: _Optional[str] = ..., before: _Optional[_Union[ProductCost, _Mapping]] = ..., after: _Optional[_Union[ProductCost, _Mapping]] = ..., problems: _Optional[_Iterable[str]] = ...) -> None: ...

class ApplyProductSpecRequest(_message.Message):
    __slots__ = ("slug", "change", "text", "author_name", "author_email", "accepted_total_cents", "accepted_by")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    CHANGE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_EMAIL_FIELD_NUMBER: _ClassVar[int]
    ACCEPTED_TOTAL_CENTS_FIELD_NUMBER: _ClassVar[int]
    ACCEPTED_BY_FIELD_NUMBER: _ClassVar[int]
    slug: str
    change: ProductSpecChange
    text: str
    author_name: str
    author_email: str
    accepted_total_cents: int
    accepted_by: str
    def __init__(self, slug: _Optional[str] = ..., change: _Optional[_Union[ProductSpecChange, _Mapping]] = ..., text: _Optional[str] = ..., author_name: _Optional[str] = ..., author_email: _Optional[str] = ..., accepted_total_cents: _Optional[int] = ..., accepted_by: _Optional[str] = ...) -> None: ...

class ApplyProductSpecResponse(_message.Message):
    __slots__ = ("commit_sha", "estimate", "live")
    COMMIT_SHA_FIELD_NUMBER: _ClassVar[int]
    ESTIMATE_FIELD_NUMBER: _ClassVar[int]
    LIVE_FIELD_NUMBER: _ClassVar[int]
    commit_sha: str
    estimate: ProductCost
    live: bool
    def __init__(self, commit_sha: _Optional[str] = ..., estimate: _Optional[_Union[ProductCost, _Mapping]] = ..., live: bool = ...) -> None: ...

class GetProductSpecTextRequest(_message.Message):
    __slots__ = ("slug",)
    SLUG_FIELD_NUMBER: _ClassVar[int]
    slug: str
    def __init__(self, slug: _Optional[str] = ...) -> None: ...

class GetProductSpecTextResponse(_message.Message):
    __slots__ = ("text",)
    TEXT_FIELD_NUMBER: _ClassVar[int]
    text: str
    def __init__(self, text: _Optional[str] = ...) -> None: ...

class ProductCost(_message.Message):
    __slots__ = ("base_cents", "overage_cents", "lines")
    BASE_CENTS_FIELD_NUMBER: _ClassVar[int]
    OVERAGE_CENTS_FIELD_NUMBER: _ClassVar[int]
    LINES_FIELD_NUMBER: _ClassVar[int]
    base_cents: int
    overage_cents: int
    lines: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, base_cents: _Optional[int] = ..., overage_cents: _Optional[int] = ..., lines: _Optional[_Iterable[str]] = ...) -> None: ...

class PendingBuild(_message.Message):
    __slots__ = ("sha", "reason", "problems", "estimate", "at", "processes")
    SHA_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    PROBLEMS_FIELD_NUMBER: _ClassVar[int]
    ESTIMATE_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    PROCESSES_FIELD_NUMBER: _ClassVar[int]
    sha: str
    reason: str
    problems: _containers.RepeatedScalarFieldContainer[str]
    estimate: ProductCost
    at: str
    processes: _containers.RepeatedCompositeFieldContainer[ProductProcess]
    def __init__(self, sha: _Optional[str] = ..., reason: _Optional[str] = ..., problems: _Optional[_Iterable[str]] = ..., estimate: _Optional[_Union[ProductCost, _Mapping]] = ..., at: _Optional[str] = ..., processes: _Optional[_Iterable[_Union[ProductProcess, _Mapping]]] = ...) -> None: ...

class ProcessState(_message.Message):
    __slots__ = ("name", "kind", "desired", "ready", "suspended", "last_run_at", "last_run_result")
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    DESIRED_FIELD_NUMBER: _ClassVar[int]
    READY_FIELD_NUMBER: _ClassVar[int]
    SUSPENDED_FIELD_NUMBER: _ClassVar[int]
    LAST_RUN_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_RUN_RESULT_FIELD_NUMBER: _ClassVar[int]
    name: str
    kind: str
    desired: int
    ready: int
    suspended: bool
    last_run_at: str
    last_run_result: str
    def __init__(self, name: _Optional[str] = ..., kind: _Optional[str] = ..., desired: _Optional[int] = ..., ready: _Optional[int] = ..., suspended: bool = ..., last_run_at: _Optional[str] = ..., last_run_result: _Optional[str] = ...) -> None: ...

class JobRun(_message.Message):
    __slots__ = ("job", "id")
    JOB_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    job: str
    id: str
    def __init__(self, job: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class ProductChange(_message.Message):
    __slots__ = ("sha", "message", "at", "image_tag")
    SHA_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    IMAGE_TAG_FIELD_NUMBER: _ClassVar[int]
    sha: str
    message: str
    at: str
    image_tag: str
    def __init__(self, sha: _Optional[str] = ..., message: _Optional[str] = ..., at: _Optional[str] = ..., image_tag: _Optional[str] = ...) -> None: ...

class ValidateSpecRequest(_message.Message):
    __slots__ = ("tank_yaml",)
    TANK_YAML_FIELD_NUMBER: _ClassVar[int]
    tank_yaml: str
    def __init__(self, tank_yaml: _Optional[str] = ...) -> None: ...

class ValidateSpecResponse(_message.Message):
    __slots__ = ("ok", "problems", "estimate", "processes")
    OK_FIELD_NUMBER: _ClassVar[int]
    PROBLEMS_FIELD_NUMBER: _ClassVar[int]
    ESTIMATE_FIELD_NUMBER: _ClassVar[int]
    PROCESSES_FIELD_NUMBER: _ClassVar[int]
    ok: bool
    problems: _containers.RepeatedScalarFieldContainer[str]
    estimate: ProductCost
    processes: _containers.RepeatedCompositeFieldContainer[ProductProcess]
    def __init__(self, ok: bool = ..., problems: _Optional[_Iterable[str]] = ..., estimate: _Optional[_Union[ProductCost, _Mapping]] = ..., processes: _Optional[_Iterable[_Union[ProductProcess, _Mapping]]] = ...) -> None: ...

class GetProductSpecRequest(_message.Message):
    __slots__ = ("slug",)
    SLUG_FIELD_NUMBER: _ClassVar[int]
    slug: str
    def __init__(self, slug: _Optional[str] = ...) -> None: ...

class GetProductSpecResponse(_message.Message):
    __slots__ = ("processes", "estimate", "pending", "restarted_at", "paused", "runs", "env_keys", "secrets", "previews", "secrets_set", "parts")
    PROCESSES_FIELD_NUMBER: _ClassVar[int]
    ESTIMATE_FIELD_NUMBER: _ClassVar[int]
    PENDING_FIELD_NUMBER: _ClassVar[int]
    RESTARTED_AT_FIELD_NUMBER: _ClassVar[int]
    PAUSED_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    ENV_KEYS_FIELD_NUMBER: _ClassVar[int]
    SECRETS_FIELD_NUMBER: _ClassVar[int]
    PREVIEWS_FIELD_NUMBER: _ClassVar[int]
    SECRETS_SET_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    processes: _containers.RepeatedCompositeFieldContainer[ProductProcess]
    estimate: ProductCost
    pending: PendingBuild
    restarted_at: str
    paused: _containers.RepeatedScalarFieldContainer[str]
    runs: _containers.RepeatedCompositeFieldContainer[JobRun]
    env_keys: _containers.RepeatedScalarFieldContainer[str]
    secrets: _containers.RepeatedScalarFieldContainer[str]
    previews: _containers.RepeatedCompositeFieldContainer[ProductPreview]
    secrets_set: _containers.RepeatedScalarFieldContainer[str]
    parts: ProductParts
    def __init__(self, processes: _Optional[_Iterable[_Union[ProductProcess, _Mapping]]] = ..., estimate: _Optional[_Union[ProductCost, _Mapping]] = ..., pending: _Optional[_Union[PendingBuild, _Mapping]] = ..., restarted_at: _Optional[str] = ..., paused: _Optional[_Iterable[str]] = ..., runs: _Optional[_Iterable[_Union[JobRun, _Mapping]]] = ..., env_keys: _Optional[_Iterable[str]] = ..., secrets: _Optional[_Iterable[str]] = ..., previews: _Optional[_Iterable[_Union[ProductPreview, _Mapping]]] = ..., secrets_set: _Optional[_Iterable[str]] = ..., parts: _Optional[_Union[ProductParts, _Mapping]] = ...) -> None: ...

class ProductPreview(_message.Message):
    __slots__ = ("pull_request", "url", "image_tag", "expires_at")
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    IMAGE_TAG_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    pull_request: int
    url: str
    image_tag: str
    expires_at: str
    def __init__(self, pull_request: _Optional[int] = ..., url: _Optional[str] = ..., image_tag: _Optional[str] = ..., expires_at: _Optional[str] = ...) -> None: ...

class ApproveProductBuildRequest(_message.Message):
    __slots__ = ("slug", "sha", "by")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    BY_FIELD_NUMBER: _ClassVar[int]
    slug: str
    sha: str
    by: str
    def __init__(self, slug: _Optional[str] = ..., sha: _Optional[str] = ..., by: _Optional[str] = ...) -> None: ...

class ApproveProductBuildResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OperateProductRequest(_message.Message):
    __slots__ = ("slug", "action", "process", "by")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    PROCESS_FIELD_NUMBER: _ClassVar[int]
    BY_FIELD_NUMBER: _ClassVar[int]
    slug: str
    action: str
    process: str
    by: str
    def __init__(self, slug: _Optional[str] = ..., action: _Optional[str] = ..., process: _Optional[str] = ..., by: _Optional[str] = ...) -> None: ...

class OperateProductResponse(_message.Message):
    __slots__ = ("run_id",)
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    def __init__(self, run_id: _Optional[str] = ...) -> None: ...

class ListProductChangesRequest(_message.Message):
    __slots__ = ("slug", "limit")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    slug: str
    limit: int
    def __init__(self, slug: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListProductChangesResponse(_message.Message):
    __slots__ = ("changes",)
    CHANGES_FIELD_NUMBER: _ClassVar[int]
    changes: _containers.RepeatedCompositeFieldContainer[ProductChange]
    def __init__(self, changes: _Optional[_Iterable[_Union[ProductChange, _Mapping]]] = ...) -> None: ...

class RollbackProductRequest(_message.Message):
    __slots__ = ("slug", "sha", "by")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    BY_FIELD_NUMBER: _ClassVar[int]
    slug: str
    sha: str
    by: str
    def __init__(self, slug: _Optional[str] = ..., sha: _Optional[str] = ..., by: _Optional[str] = ...) -> None: ...

class RollbackProductResponse(_message.Message):
    __slots__ = ("applied", "reason", "problems", "estimate")
    APPLIED_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    PROBLEMS_FIELD_NUMBER: _ClassVar[int]
    ESTIMATE_FIELD_NUMBER: _ClassVar[int]
    applied: bool
    reason: str
    problems: _containers.RepeatedScalarFieldContainer[str]
    estimate: ProductCost
    def __init__(self, applied: bool = ..., reason: _Optional[str] = ..., problems: _Optional[_Iterable[str]] = ..., estimate: _Optional[_Union[ProductCost, _Mapping]] = ...) -> None: ...

class SetProductSecretRequest(_message.Message):
    __slots__ = ("slug", "name", "value")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    slug: str
    name: str
    value: str
    def __init__(self, slug: _Optional[str] = ..., name: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...

class SetProductSecretResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ExportProductRequest(_message.Message):
    __slots__ = ("slug",)
    SLUG_FIELD_NUMBER: _ClassVar[int]
    slug: str
    def __init__(self, slug: _Optional[str] = ...) -> None: ...

class ExportProductResponse(_message.Message):
    __slots__ = ("compose_yaml", "image")
    COMPOSE_YAML_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    compose_yaml: str
    image: str
    def __init__(self, compose_yaml: _Optional[str] = ..., image: _Optional[str] = ...) -> None: ...

class UpdateProductSpecRequest(_message.Message):
    __slots__ = ("slug", "process", "size", "min", "max", "schedule", "author_name", "author_email")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    PROCESS_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    MIN_FIELD_NUMBER: _ClassVar[int]
    MAX_FIELD_NUMBER: _ClassVar[int]
    SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_EMAIL_FIELD_NUMBER: _ClassVar[int]
    slug: str
    process: str
    size: str
    min: int
    max: int
    schedule: str
    author_name: str
    author_email: str
    def __init__(self, slug: _Optional[str] = ..., process: _Optional[str] = ..., size: _Optional[str] = ..., min: _Optional[int] = ..., max: _Optional[int] = ..., schedule: _Optional[str] = ..., author_name: _Optional[str] = ..., author_email: _Optional[str] = ...) -> None: ...

class UpdateProductSpecResponse(_message.Message):
    __slots__ = ("commit_sha", "estimate")
    COMMIT_SHA_FIELD_NUMBER: _ClassVar[int]
    ESTIMATE_FIELD_NUMBER: _ClassVar[int]
    commit_sha: str
    estimate: ProductCost
    def __init__(self, commit_sha: _Optional[str] = ..., estimate: _Optional[_Union[ProductCost, _Mapping]] = ...) -> None: ...

class ProductState(_message.Message):
    __slots__ = ("phase", "image_tag", "replicas", "ready", "restarts", "last_exit_reason", "last_exit_code", "started_at", "disk_bytes", "cpu_limit", "memory_limit", "events", "processes")
    PHASE_FIELD_NUMBER: _ClassVar[int]
    IMAGE_TAG_FIELD_NUMBER: _ClassVar[int]
    REPLICAS_FIELD_NUMBER: _ClassVar[int]
    READY_FIELD_NUMBER: _ClassVar[int]
    RESTARTS_FIELD_NUMBER: _ClassVar[int]
    LAST_EXIT_REASON_FIELD_NUMBER: _ClassVar[int]
    LAST_EXIT_CODE_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    DISK_BYTES_FIELD_NUMBER: _ClassVar[int]
    CPU_LIMIT_FIELD_NUMBER: _ClassVar[int]
    MEMORY_LIMIT_FIELD_NUMBER: _ClassVar[int]
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    PROCESSES_FIELD_NUMBER: _ClassVar[int]
    phase: str
    image_tag: str
    replicas: int
    ready: int
    restarts: int
    last_exit_reason: str
    last_exit_code: int
    started_at: str
    disk_bytes: int
    cpu_limit: str
    memory_limit: str
    events: _containers.RepeatedCompositeFieldContainer[ProductEvent]
    processes: _containers.RepeatedCompositeFieldContainer[ProcessState]
    def __init__(self, phase: _Optional[str] = ..., image_tag: _Optional[str] = ..., replicas: _Optional[int] = ..., ready: _Optional[int] = ..., restarts: _Optional[int] = ..., last_exit_reason: _Optional[str] = ..., last_exit_code: _Optional[int] = ..., started_at: _Optional[str] = ..., disk_bytes: _Optional[int] = ..., cpu_limit: _Optional[str] = ..., memory_limit: _Optional[str] = ..., events: _Optional[_Iterable[_Union[ProductEvent, _Mapping]]] = ..., processes: _Optional[_Iterable[_Union[ProcessState, _Mapping]]] = ...) -> None: ...

class ProductEvent(_message.Message):
    __slots__ = ("at", "type", "reason", "message")
    AT_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    at: str
    type: str
    reason: str
    message: str
    def __init__(self, at: _Optional[str] = ..., type: _Optional[str] = ..., reason: _Optional[str] = ..., message: _Optional[str] = ...) -> None: ...

class CheckProductPageRequest(_message.Message):
    __slots__ = ("slug", "path")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    slug: str
    path: str
    def __init__(self, slug: _Optional[str] = ..., path: _Optional[str] = ...) -> None: ...

class CheckProductPageResponse(_message.Message):
    __slots__ = ("check",)
    CHECK_FIELD_NUMBER: _ClassVar[int]
    check: CheckLiveResponse
    def __init__(self, check: _Optional[_Union[CheckLiveResponse, _Mapping]] = ...) -> None: ...

class GetProductStateRequest(_message.Message):
    __slots__ = ("slug", "tail_lines")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    TAIL_LINES_FIELD_NUMBER: _ClassVar[int]
    slug: str
    tail_lines: int
    def __init__(self, slug: _Optional[str] = ..., tail_lines: _Optional[int] = ...) -> None: ...

class GetProductStateResponse(_message.Message):
    __slots__ = ("state", "logs")
    STATE_FIELD_NUMBER: _ClassVar[int]
    LOGS_FIELD_NUMBER: _ClassVar[int]
    state: ProductState
    logs: str
    def __init__(self, state: _Optional[_Union[ProductState, _Mapping]] = ..., logs: _Optional[str] = ...) -> None: ...

class GetDeploymentResponse(_message.Message):
    __slots__ = ("repo", "url", "image_tag", "replicas", "workflow_present", "managed")
    REPO_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    IMAGE_TAG_FIELD_NUMBER: _ClassVar[int]
    REPLICAS_FIELD_NUMBER: _ClassVar[int]
    WORKFLOW_PRESENT_FIELD_NUMBER: _ClassVar[int]
    MANAGED_FIELD_NUMBER: _ClassVar[int]
    repo: str
    url: str
    image_tag: str
    replicas: int
    workflow_present: bool
    managed: bool
    def __init__(self, repo: _Optional[str] = ..., url: _Optional[str] = ..., image_tag: _Optional[str] = ..., replicas: _Optional[int] = ..., workflow_present: bool = ..., managed: bool = ...) -> None: ...

class SetProductReplicasRequest(_message.Message):
    __slots__ = ("slug", "replicas", "reason")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    REPLICAS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    slug: str
    replicas: int
    reason: str
    def __init__(self, slug: _Optional[str] = ..., replicas: _Optional[int] = ..., reason: _Optional[str] = ...) -> None: ...

class SetProductReplicasResponse(_message.Message):
    __slots__ = ("url",)
    URL_FIELD_NUMBER: _ClassVar[int]
    url: str
    def __init__(self, url: _Optional[str] = ...) -> None: ...

class CreateProductRepoRequest(_message.Message):
    __slots__ = ("workspace_id", "slug", "description")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    description: str
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class CreateProductRepoResponse(_message.Message):
    __slots__ = ("repo",)
    REPO_FIELD_NUMBER: _ClassVar[int]
    repo: str
    def __init__(self, repo: _Optional[str] = ...) -> None: ...

class CommitProductFilesRequest(_message.Message):
    __slots__ = ("slug", "files", "message", "build")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    BUILD_FIELD_NUMBER: _ClassVar[int]
    slug: str
    files: _containers.RepeatedCompositeFieldContainer[RepoFile]
    message: str
    build: bool
    def __init__(self, slug: _Optional[str] = ..., files: _Optional[_Iterable[_Union[RepoFile, _Mapping]]] = ..., message: _Optional[str] = ..., build: bool = ...) -> None: ...

class CommitProductFilesResponse(_message.Message):
    __slots__ = ("committed",)
    COMMITTED_FIELD_NUMBER: _ClassVar[int]
    committed: int
    def __init__(self, committed: _Optional[int] = ...) -> None: ...

class BindChannelRepoRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "repo", "base_branch", "toolchain", "hosted", "requested_by")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BASE_BRANCH_FIELD_NUMBER: _ClassVar[int]
    TOOLCHAIN_FIELD_NUMBER: _ClassVar[int]
    HOSTED_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    repo: str
    base_branch: str
    toolchain: str
    hosted: bool
    requested_by: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., base_branch: _Optional[str] = ..., toolchain: _Optional[str] = ..., hosted: bool = ..., requested_by: _Optional[str] = ...) -> None: ...

class BindChannelRepoResponse(_message.Message):
    __slots__ = ("repo", "base_branch", "toolchain", "previous_repo")
    REPO_FIELD_NUMBER: _ClassVar[int]
    BASE_BRANCH_FIELD_NUMBER: _ClassVar[int]
    TOOLCHAIN_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_REPO_FIELD_NUMBER: _ClassVar[int]
    repo: str
    base_branch: str
    toolchain: str
    previous_repo: str
    def __init__(self, repo: _Optional[str] = ..., base_branch: _Optional[str] = ..., toolchain: _Optional[str] = ..., previous_repo: _Optional[str] = ...) -> None: ...

class UnbindChannelRepoRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "requested_by")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    requested_by: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., requested_by: _Optional[str] = ...) -> None: ...

class UnbindChannelRepoResponse(_message.Message):
    __slots__ = ("removed",)
    REMOVED_FIELD_NUMBER: _ClassVar[int]
    removed: bool
    def __init__(self, removed: bool = ...) -> None: ...

class RepoAccessEntry(_message.Message):
    __slots__ = ("repo", "access")
    REPO_FIELD_NUMBER: _ClassVar[int]
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    repo: str
    access: str
    def __init__(self, repo: _Optional[str] = ..., access: _Optional[str] = ...) -> None: ...

class SetChannelRepoAccessRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "entries", "requested_by")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    entries: _containers.RepeatedCompositeFieldContainer[RepoAccessEntry]
    requested_by: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., entries: _Optional[_Iterable[_Union[RepoAccessEntry, _Mapping]]] = ..., requested_by: _Optional[str] = ...) -> None: ...

class SetChannelRepoAccessResponse(_message.Message):
    __slots__ = ("entries", "added")
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    ADDED_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[RepoAccessEntry]
    added: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, entries: _Optional[_Iterable[_Union[RepoAccessEntry, _Mapping]]] = ..., added: _Optional[_Iterable[str]] = ...) -> None: ...

class CreateGitHubConnectStateRequest(_message.Message):
    __slots__ = ("workspace_id", "created_by", "ttl_seconds")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    TTL_SECONDS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    created_by: str
    ttl_seconds: int
    def __init__(self, workspace_id: _Optional[str] = ..., created_by: _Optional[str] = ..., ttl_seconds: _Optional[int] = ...) -> None: ...

class CreateGitHubConnectStateResponse(_message.Message):
    __slots__ = ("state_token", "expires_at")
    STATE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    state_token: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, state_token: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SetChannelAgentSettingsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "settings", "requested_by")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    settings: _agent_pb2.TreadSettings
    requested_by: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., settings: _Optional[_Union[_agent_pb2.TreadSettings, _Mapping]] = ..., requested_by: _Optional[str] = ...) -> None: ...

class SetChannelAgentSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: _agent_pb2.TreadSettings
    def __init__(self, settings: _Optional[_Union[_agent_pb2.TreadSettings, _Mapping]] = ...) -> None: ...

class SetWorkspaceAgentPolicyRequest(_message.Message):
    __slots__ = ("workspace_id", "policy", "requested_by")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    POLICY_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    policy: bytes
    requested_by: str
    def __init__(self, workspace_id: _Optional[str] = ..., policy: _Optional[bytes] = ..., requested_by: _Optional[str] = ...) -> None: ...

class SetWorkspaceAgentPolicyResponse(_message.Message):
    __slots__ = ("policy",)
    POLICY_FIELD_NUMBER: _ClassVar[int]
    policy: bytes
    def __init__(self, policy: _Optional[bytes] = ...) -> None: ...

class ListGuardrailsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class ListGuardrailsResponse(_message.Message):
    __slots__ = ("guardrails",)
    GUARDRAILS_FIELD_NUMBER: _ClassVar[int]
    guardrails: _containers.RepeatedCompositeFieldContainer[_guardrails_pb2.Guardrail]
    def __init__(self, guardrails: _Optional[_Iterable[_Union[_guardrails_pb2.Guardrail, _Mapping]]] = ...) -> None: ...

class PutGuardrailRequest(_message.Message):
    __slots__ = ("workspace_id", "guardrail", "requested_by")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    GUARDRAIL_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    guardrail: _guardrails_pb2.Guardrail
    requested_by: str
    def __init__(self, workspace_id: _Optional[str] = ..., guardrail: _Optional[_Union[_guardrails_pb2.Guardrail, _Mapping]] = ..., requested_by: _Optional[str] = ...) -> None: ...

class PutGuardrailResponse(_message.Message):
    __slots__ = ("guardrail",)
    GUARDRAIL_FIELD_NUMBER: _ClassVar[int]
    guardrail: _guardrails_pb2.Guardrail
    def __init__(self, guardrail: _Optional[_Union[_guardrails_pb2.Guardrail, _Mapping]] = ...) -> None: ...

class DeleteGuardrailRequest(_message.Message):
    __slots__ = ("workspace_id", "id", "requested_by")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    requested_by: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ..., requested_by: _Optional[str] = ...) -> None: ...

class DeleteGuardrailResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RateGuardrailRequest(_message.Message):
    __slots__ = ("workspace_id", "scope", "kind", "text", "params")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    PARAMS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    scope: _guardrails_pb2.GuardrailScope
    kind: _guardrails_pb2.GuardrailKind
    text: str
    params: _struct_pb2.Struct
    def __init__(self, workspace_id: _Optional[str] = ..., scope: _Optional[_Union[_guardrails_pb2.GuardrailScope, str]] = ..., kind: _Optional[_Union[_guardrails_pb2.GuardrailKind, str]] = ..., text: _Optional[str] = ..., params: _Optional[_Union[_struct_pb2.Struct, _Mapping]] = ...) -> None: ...

class RateGuardrailResponse(_message.Message):
    __slots__ = ("rating",)
    RATING_FIELD_NUMBER: _ClassVar[int]
    rating: _guardrails_pb2.Rating
    def __init__(self, rating: _Optional[_Union[_guardrails_pb2.Rating, _Mapping]] = ...) -> None: ...

class ListGuardrailVerdictsRequest(_message.Message):
    __slots__ = ("workspace_id", "run_id", "guardrail_id", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    GUARDRAIL_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    run_id: str
    guardrail_id: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., run_id: _Optional[str] = ..., guardrail_id: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListGuardrailVerdictsResponse(_message.Message):
    __slots__ = ("verdicts",)
    VERDICTS_FIELD_NUMBER: _ClassVar[int]
    verdicts: _containers.RepeatedCompositeFieldContainer[_guardrails_pb2.Verdict]
    def __init__(self, verdicts: _Optional[_Iterable[_Union[_guardrails_pb2.Verdict, _Mapping]]] = ...) -> None: ...

class ExtractGuardrailsRequest(_message.Message):
    __slots__ = ("workspace_id", "text", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    text: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., text: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class ExtractGuardrailsResponse(_message.Message):
    __slots__ = ("proposals", "sources")
    PROPOSALS_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    proposals: _containers.RepeatedCompositeFieldContainer[_guardrails_pb2.Guardrail]
    sources: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, proposals: _Optional[_Iterable[_Union[_guardrails_pb2.Guardrail, _Mapping]]] = ..., sources: _Optional[_Iterable[str]] = ...) -> None: ...

class ArenaTurnRequest(_message.Message):
    __slots__ = ("environment_id", "round_id", "product_workspace_id", "system", "user", "max_tokens")
    ENVIRONMENT_ID_FIELD_NUMBER: _ClassVar[int]
    ROUND_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_FIELD_NUMBER: _ClassVar[int]
    USER_FIELD_NUMBER: _ClassVar[int]
    MAX_TOKENS_FIELD_NUMBER: _ClassVar[int]
    environment_id: str
    round_id: str
    product_workspace_id: str
    system: str
    user: str
    max_tokens: int
    def __init__(self, environment_id: _Optional[str] = ..., round_id: _Optional[str] = ..., product_workspace_id: _Optional[str] = ..., system: _Optional[str] = ..., user: _Optional[str] = ..., max_tokens: _Optional[int] = ...) -> None: ...

class ArenaTurnResponse(_message.Message):
    __slots__ = ("text", "model", "prompt_hash", "input_tokens", "output_tokens")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    PROMPT_HASH_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    text: str
    model: str
    prompt_hash: str
    input_tokens: int
    output_tokens: int
    def __init__(self, text: _Optional[str] = ..., model: _Optional[str] = ..., prompt_hash: _Optional[str] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ...) -> None: ...

class ReadRepoRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "ref", "path", "tree", "max_bytes")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    TREE_FIELD_NUMBER: _ClassVar[int]
    MAX_BYTES_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    ref: str
    path: str
    tree: bool
    max_bytes: int
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., tree: bool = ..., max_bytes: _Optional[int] = ...) -> None: ...

class ReadRepoResponse(_message.Message):
    __slots__ = ("sha", "content", "paths", "status", "reason", "truncated")
    SHA_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    PATHS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_FIELD_NUMBER: _ClassVar[int]
    sha: str
    content: bytes
    paths: _containers.RepeatedScalarFieldContainer[str]
    status: str
    reason: str
    truncated: bool
    def __init__(self, sha: _Optional[str] = ..., content: _Optional[bytes] = ..., paths: _Optional[_Iterable[str]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ..., truncated: bool = ...) -> None: ...

class ListRepoBranchesRequest(_message.Message):
    __slots__ = ("workspace_id", "repo")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ...) -> None: ...

class RepoBranch(_message.Message):
    __slots__ = ("name", "sha", "is_default")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    IS_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    name: str
    sha: str
    is_default: bool
    def __init__(self, name: _Optional[str] = ..., sha: _Optional[str] = ..., is_default: bool = ...) -> None: ...

class ListRepoBranchesResponse(_message.Message):
    __slots__ = ("branches", "default_branch", "status", "reason")
    BRANCHES_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_BRANCH_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    branches: _containers.RepeatedCompositeFieldContainer[RepoBranch]
    default_branch: str
    status: str
    reason: str
    def __init__(self, branches: _Optional[_Iterable[_Union[RepoBranch, _Mapping]]] = ..., default_branch: _Optional[str] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class SearchRepoCodeRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "query")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    query: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., query: _Optional[str] = ...) -> None: ...

class RepoSearchHit(_message.Message):
    __slots__ = ("path", "fragments")
    PATH_FIELD_NUMBER: _ClassVar[int]
    FRAGMENTS_FIELD_NUMBER: _ClassVar[int]
    path: str
    fragments: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, path: _Optional[str] = ..., fragments: _Optional[_Iterable[str]] = ...) -> None: ...

class SearchRepoCodeResponse(_message.Message):
    __slots__ = ("hits", "total", "status", "reason")
    HITS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    hits: _containers.RepeatedCompositeFieldContainer[RepoSearchHit]
    total: int
    status: str
    reason: str
    def __init__(self, hits: _Optional[_Iterable[_Union[RepoSearchHit, _Mapping]]] = ..., total: _Optional[int] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class RepoFileChange(_message.Message):
    __slots__ = ("path", "content", "delete")
    PATH_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    DELETE_FIELD_NUMBER: _ClassVar[int]
    path: str
    content: bytes
    delete: bool
    def __init__(self, path: _Optional[str] = ..., content: _Optional[bytes] = ..., delete: bool = ...) -> None: ...

class WriteRepoFilesRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "branch", "message", "files", "expected_sha", "author_name", "author_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_SHA_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    branch: str
    message: str
    files: _containers.RepeatedCompositeFieldContainer[RepoFileChange]
    expected_sha: str
    author_name: str
    author_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ..., message: _Optional[str] = ..., files: _Optional[_Iterable[_Union[RepoFileChange, _Mapping]]] = ..., expected_sha: _Optional[str] = ..., author_name: _Optional[str] = ..., author_id: _Optional[str] = ...) -> None: ...

class WriteRepoFilesResponse(_message.Message):
    __slots__ = ("sha", "base_branch", "status", "reason")
    SHA_FIELD_NUMBER: _ClassVar[int]
    BASE_BRANCH_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    sha: str
    base_branch: str
    status: str
    reason: str
    def __init__(self, sha: _Optional[str] = ..., base_branch: _Optional[str] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class CompareRepoRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "base", "head")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    HEAD_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    base: str
    head: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., base: _Optional[str] = ..., head: _Optional[str] = ...) -> None: ...

class RepoChangedFile(_message.Message):
    __slots__ = ("path", "status", "additions", "deletions", "patch", "previous_path")
    PATH_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ADDITIONS_FIELD_NUMBER: _ClassVar[int]
    DELETIONS_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_PATH_FIELD_NUMBER: _ClassVar[int]
    path: str
    status: str
    additions: int
    deletions: int
    patch: str
    previous_path: str
    def __init__(self, path: _Optional[str] = ..., status: _Optional[str] = ..., additions: _Optional[int] = ..., deletions: _Optional[int] = ..., patch: _Optional[str] = ..., previous_path: _Optional[str] = ...) -> None: ...

class CompareRepoResponse(_message.Message):
    __slots__ = ("files", "ahead_by", "behind_by", "status", "reason")
    FILES_FIELD_NUMBER: _ClassVar[int]
    AHEAD_BY_FIELD_NUMBER: _ClassVar[int]
    BEHIND_BY_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    files: _containers.RepeatedCompositeFieldContainer[RepoChangedFile]
    ahead_by: int
    behind_by: int
    status: str
    reason: str
    def __init__(self, files: _Optional[_Iterable[_Union[RepoChangedFile, _Mapping]]] = ..., ahead_by: _Optional[int] = ..., behind_by: _Optional[int] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class ListRepoCommitsRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "ref", "path", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    ref: str
    path: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class RepoCommit(_message.Message):
    __slots__ = ("sha", "message", "author", "at")
    SHA_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    sha: str
    message: str
    author: str
    at: _timestamp_pb2.Timestamp
    def __init__(self, sha: _Optional[str] = ..., message: _Optional[str] = ..., author: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListRepoCommitsResponse(_message.Message):
    __slots__ = ("commits", "status", "reason")
    COMMITS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    commits: _containers.RepeatedCompositeFieldContainer[RepoCommit]
    status: str
    reason: str
    def __init__(self, commits: _Optional[_Iterable[_Union[RepoCommit, _Mapping]]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class BlameRepoFileRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "ref", "path")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    ref: str
    path: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ...) -> None: ...

class RepoBlameRange(_message.Message):
    __slots__ = ("start_line", "end_line", "commit", "age")
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    COMMIT_FIELD_NUMBER: _ClassVar[int]
    AGE_FIELD_NUMBER: _ClassVar[int]
    start_line: int
    end_line: int
    commit: RepoCommit
    age: int
    def __init__(self, start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., commit: _Optional[_Union[RepoCommit, _Mapping]] = ..., age: _Optional[int] = ...) -> None: ...

class BlameRepoFileResponse(_message.Message):
    __slots__ = ("ranges", "status", "reason")
    RANGES_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    ranges: _containers.RepeatedCompositeFieldContainer[RepoBlameRange]
    status: str
    reason: str
    def __init__(self, ranges: _Optional[_Iterable[_Union[RepoBlameRange, _Mapping]]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class EditorSandbox(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "thread_root_id", "person_id", "repo", "branch", "state", "reason", "preview_url", "setup", "started_at", "last_used_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_URL_FIELD_NUMBER: _ClassVar[int]
    SETUP_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_USED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    thread_root_id: str
    person_id: str
    repo: str
    branch: str
    state: str
    reason: str
    preview_url: str
    setup: str
    started_at: _timestamp_pb2.Timestamp
    last_used_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., person_id: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ..., state: _Optional[str] = ..., reason: _Optional[str] = ..., preview_url: _Optional[str] = ..., setup: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_used_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class StartEditorSandboxRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "thread_root_id", "person_id", "repo", "branch")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    thread_root_id: str
    person_id: str
    repo: str
    branch: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., person_id: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ...) -> None: ...

class StartEditorSandboxResponse(_message.Message):
    __slots__ = ("sandbox", "status", "reason")
    SANDBOX_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    sandbox: EditorSandbox
    status: str
    reason: str
    def __init__(self, sandbox: _Optional[_Union[EditorSandbox, _Mapping]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class GetEditorSandboxRequest(_message.Message):
    __slots__ = ("workspace_id", "sandbox_id", "person_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    sandbox_id: str
    person_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., person_id: _Optional[str] = ...) -> None: ...

class GetEditorSandboxResponse(_message.Message):
    __slots__ = ("sandbox", "status", "reason")
    SANDBOX_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    sandbox: EditorSandbox
    status: str
    reason: str
    def __init__(self, sandbox: _Optional[_Union[EditorSandbox, _Mapping]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class StopEditorSandboxRequest(_message.Message):
    __slots__ = ("workspace_id", "sandbox_id", "person_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    sandbox_id: str
    person_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., person_id: _Optional[str] = ...) -> None: ...

class StopEditorSandboxResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OpenEditorTerminalRequest(_message.Message):
    __slots__ = ("workspace_id", "sandbox_id", "person_id", "cols", "rows", "terminal_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    COLS_FIELD_NUMBER: _ClassVar[int]
    ROWS_FIELD_NUMBER: _ClassVar[int]
    TERMINAL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    sandbox_id: str
    person_id: str
    cols: int
    rows: int
    terminal_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., person_id: _Optional[str] = ..., cols: _Optional[int] = ..., rows: _Optional[int] = ..., terminal_id: _Optional[str] = ...) -> None: ...

class OpenEditorTerminalResponse(_message.Message):
    __slots__ = ("terminal_id", "data", "exited", "exit_code")
    TERMINAL_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    EXITED_FIELD_NUMBER: _ClassVar[int]
    EXIT_CODE_FIELD_NUMBER: _ClassVar[int]
    terminal_id: str
    data: bytes
    exited: bool
    exit_code: int
    def __init__(self, terminal_id: _Optional[str] = ..., data: _Optional[bytes] = ..., exited: bool = ..., exit_code: _Optional[int] = ...) -> None: ...

class WriteEditorTerminalRequest(_message.Message):
    __slots__ = ("workspace_id", "sandbox_id", "person_id", "terminal_id", "data", "cols", "rows")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    TERMINAL_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    COLS_FIELD_NUMBER: _ClassVar[int]
    ROWS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    sandbox_id: str
    person_id: str
    terminal_id: str
    data: bytes
    cols: int
    rows: int
    def __init__(self, workspace_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., person_id: _Optional[str] = ..., terminal_id: _Optional[str] = ..., data: _Optional[bytes] = ..., cols: _Optional[int] = ..., rows: _Optional[int] = ...) -> None: ...

class WriteEditorTerminalResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class EditorSandboxTool(_message.Message):
    __slots__ = ("protocol", "language", "command", "languages")
    PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    LANGUAGES_FIELD_NUMBER: _ClassVar[int]
    protocol: str
    language: str
    command: str
    languages: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, protocol: _Optional[str] = ..., language: _Optional[str] = ..., command: _Optional[str] = ..., languages: _Optional[_Iterable[str]] = ...) -> None: ...

class ListEditorSandboxToolsRequest(_message.Message):
    __slots__ = ("workspace_id", "sandbox_id", "person_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    sandbox_id: str
    person_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., person_id: _Optional[str] = ...) -> None: ...

class ListEditorSandboxToolsResponse(_message.Message):
    __slots__ = ("tools", "root_uri")
    TOOLS_FIELD_NUMBER: _ClassVar[int]
    ROOT_URI_FIELD_NUMBER: _ClassVar[int]
    tools: _containers.RepeatedCompositeFieldContainer[EditorSandboxTool]
    root_uri: str
    def __init__(self, tools: _Optional[_Iterable[_Union[EditorSandboxTool, _Mapping]]] = ..., root_uri: _Optional[str] = ...) -> None: ...

class OpenEditorToolSessionRequest(_message.Message):
    __slots__ = ("workspace_id", "sandbox_id", "person_id", "protocol", "language", "session_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    sandbox_id: str
    person_id: str
    protocol: str
    language: str
    session_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., person_id: _Optional[str] = ..., protocol: _Optional[str] = ..., language: _Optional[str] = ..., session_id: _Optional[str] = ...) -> None: ...

class OpenEditorToolSessionResponse(_message.Message):
    __slots__ = ("session_id", "message", "status", "reason", "root_uri")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    ROOT_URI_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    message: str
    status: str
    reason: str
    root_uri: str
    def __init__(self, session_id: _Optional[str] = ..., message: _Optional[str] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ..., root_uri: _Optional[str] = ...) -> None: ...

class SendEditorToolMessageRequest(_message.Message):
    __slots__ = ("workspace_id", "sandbox_id", "person_id", "session_id", "message")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    sandbox_id: str
    person_id: str
    session_id: str
    message: str
    def __init__(self, workspace_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., person_id: _Optional[str] = ..., session_id: _Optional[str] = ..., message: _Optional[str] = ...) -> None: ...

class SendEditorToolMessageResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListEditorExecutionsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "repo", "path", "symbol", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    repo: str
    path: str
    symbol: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., path: _Optional[str] = ..., symbol: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class EditorExecution(_message.Message):
    __slots__ = ("session_id", "sandbox_id", "person_id", "branch", "commit_sha", "at", "symbol", "line", "args_json", "locals", "error")
    class LocalsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: int
        value: str
        def __init__(self, key: _Optional[int] = ..., value: _Optional[str] = ...) -> None: ...
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    PERSON_ID_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    COMMIT_SHA_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    SYMBOL_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    ARGS_JSON_FIELD_NUMBER: _ClassVar[int]
    LOCALS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    sandbox_id: str
    person_id: str
    branch: str
    commit_sha: str
    at: _timestamp_pb2.Timestamp
    symbol: str
    line: int
    args_json: str
    locals: _containers.ScalarMap[int, str]
    error: str
    def __init__(self, session_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., person_id: _Optional[str] = ..., branch: _Optional[str] = ..., commit_sha: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., symbol: _Optional[str] = ..., line: _Optional[int] = ..., args_json: _Optional[str] = ..., locals: _Optional[_Mapping[int, str]] = ..., error: _Optional[str] = ...) -> None: ...

class ListEditorExecutionsResponse(_message.Message):
    __slots__ = ("executions", "status", "reason")
    EXECUTIONS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    executions: _containers.RepeatedCompositeFieldContainer[EditorExecution]
    status: str
    reason: str
    def __init__(self, executions: _Optional[_Iterable[_Union[EditorExecution, _Mapping]]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class NotifyGitPushRequest(_message.Message):
    __slots__ = ("workspace_id", "repository", "ref", "before", "after", "pusher", "run_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPOSITORY_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    BEFORE_FIELD_NUMBER: _ClassVar[int]
    AFTER_FIELD_NUMBER: _ClassVar[int]
    PUSHER_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repository: str
    ref: str
    before: str
    after: str
    pusher: str
    run_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., repository: _Optional[str] = ..., ref: _Optional[str] = ..., before: _Optional[str] = ..., after: _Optional[str] = ..., pusher: _Optional[str] = ..., run_id: _Optional[str] = ...) -> None: ...

class NotifyGitPushResponse(_message.Message):
    __slots__ = ("queued", "reason")
    QUEUED_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    queued: bool
    reason: str
    def __init__(self, queued: bool = ..., reason: _Optional[str] = ...) -> None: ...

class OpenRepoPullRequestRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "branch", "title", "body")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    branch: str
    title: str
    body: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ..., title: _Optional[str] = ..., body: _Optional[str] = ...) -> None: ...

class OpenRepoPullRequestResponse(_message.Message):
    __slots__ = ("number", "url", "existed", "status", "reason")
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    EXISTED_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    number: int
    url: str
    existed: bool
    status: str
    reason: str
    def __init__(self, number: _Optional[int] = ..., url: _Optional[str] = ..., existed: bool = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class GetRepoPullRequestRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "number")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    number: int
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., number: _Optional[int] = ...) -> None: ...

class GetRepoPullRequestResponse(_message.Message):
    __slots__ = ("title", "base", "head", "head_sha", "state", "url", "status", "reason")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    HEAD_FIELD_NUMBER: _ClassVar[int]
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    title: str
    base: str
    head: str
    head_sha: str
    state: str
    url: str
    status: str
    reason: str
    def __init__(self, title: _Optional[str] = ..., base: _Optional[str] = ..., head: _Optional[str] = ..., head_sha: _Optional[str] = ..., state: _Optional[str] = ..., url: _Optional[str] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class RepoReviewLine(_message.Message):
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

class SubmitRepoPullRequestReviewRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "number", "event", "body", "comments", "commit_sha")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    EVENT_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    COMMENTS_FIELD_NUMBER: _ClassVar[int]
    COMMIT_SHA_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    number: int
    event: str
    body: str
    comments: _containers.RepeatedCompositeFieldContainer[RepoReviewLine]
    commit_sha: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., number: _Optional[int] = ..., event: _Optional[str] = ..., body: _Optional[str] = ..., comments: _Optional[_Iterable[_Union[RepoReviewLine, _Mapping]]] = ..., commit_sha: _Optional[str] = ...) -> None: ...

class SubmitRepoPullRequestReviewResponse(_message.Message):
    __slots__ = ("url", "status", "reason")
    URL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    url: str
    status: str
    reason: str
    def __init__(self, url: _Optional[str] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class BuildPreviewRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "ref")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    ref: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ...) -> None: ...

class BuildPreviewResponse(_message.Message):
    __slots__ = ("state", "url", "sha", "reason", "framework")
    STATE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    FRAMEWORK_FIELD_NUMBER: _ClassVar[int]
    state: str
    url: str
    sha: str
    reason: str
    framework: str
    def __init__(self, state: _Optional[str] = ..., url: _Optional[str] = ..., sha: _Optional[str] = ..., reason: _Optional[str] = ..., framework: _Optional[str] = ...) -> None: ...

class OpenSetupPullRequestRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "verify_token", "bridge_tag")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    VERIFY_TOKEN_FIELD_NUMBER: _ClassVar[int]
    BRIDGE_TAG_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    verify_token: str
    bridge_tag: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., verify_token: _Optional[str] = ..., bridge_tag: _Optional[str] = ...) -> None: ...

class OpenSetupPullRequestResponse(_message.Message):
    __slots__ = ("url", "state", "framework", "files", "note")
    URL_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    FRAMEWORK_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    url: str
    state: str
    framework: str
    files: _containers.RepeatedScalarFieldContainer[str]
    note: str
    def __init__(self, url: _Optional[str] = ..., state: _Optional[str] = ..., framework: _Optional[str] = ..., files: _Optional[_Iterable[str]] = ..., note: _Optional[str] = ...) -> None: ...

class ReadElementAtRequest(_message.Message):
    __slots__ = ("url", "viewport_width", "viewport_height", "x", "y")
    URL_FIELD_NUMBER: _ClassVar[int]
    VIEWPORT_WIDTH_FIELD_NUMBER: _ClassVar[int]
    VIEWPORT_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    url: str
    viewport_width: int
    viewport_height: int
    x: float
    y: float
    def __init__(self, url: _Optional[str] = ..., viewport_width: _Optional[int] = ..., viewport_height: _Optional[int] = ..., x: _Optional[float] = ..., y: _Optional[float] = ...) -> None: ...

class ReadElementAtResponse(_message.Message):
    __slots__ = ("tag", "text", "test_id", "classes", "selector", "x", "y", "w", "h", "note")
    TAG_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    TEST_ID_FIELD_NUMBER: _ClassVar[int]
    CLASSES_FIELD_NUMBER: _ClassVar[int]
    SELECTOR_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    tag: str
    text: str
    test_id: str
    classes: _containers.RepeatedScalarFieldContainer[str]
    selector: str
    x: float
    y: float
    w: float
    h: float
    note: str
    def __init__(self, tag: _Optional[str] = ..., text: _Optional[str] = ..., test_id: _Optional[str] = ..., classes: _Optional[_Iterable[str]] = ..., selector: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ..., w: _Optional[float] = ..., h: _Optional[float] = ..., note: _Optional[str] = ...) -> None: ...

class MergeChangeRequest(_message.Message):
    __slots__ = ("workspace_id", "thread_root_id", "sha")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    thread_root_id: str
    sha: str
    def __init__(self, workspace_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., sha: _Optional[str] = ...) -> None: ...

class MergeChangeResponse(_message.Message):
    __slots__ = ("merged", "pull_request_url", "note")
    MERGED_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_URL_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    merged: bool
    pull_request_url: str
    note: str
    def __init__(self, merged: bool = ..., pull_request_url: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class InfraConnectionBrief(_message.Message):
    __slots__ = ("name", "provider", "description", "regions", "clusters", "tools", "base_url")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    REGIONS_FIELD_NUMBER: _ClassVar[int]
    CLUSTERS_FIELD_NUMBER: _ClassVar[int]
    TOOLS_FIELD_NUMBER: _ClassVar[int]
    BASE_URL_FIELD_NUMBER: _ClassVar[int]
    name: str
    provider: _infra_pb2.Provider
    description: str
    regions: _containers.RepeatedScalarFieldContainer[str]
    clusters: _containers.RepeatedScalarFieldContainer[str]
    tools: _containers.RepeatedScalarFieldContainer[str]
    base_url: str
    def __init__(self, name: _Optional[str] = ..., provider: _Optional[_Union[_infra_pb2.Provider, str]] = ..., description: _Optional[str] = ..., regions: _Optional[_Iterable[str]] = ..., clusters: _Optional[_Iterable[str]] = ..., tools: _Optional[_Iterable[str]] = ..., base_url: _Optional[str] = ...) -> None: ...

class TestLoginBrief(_message.Message):
    __slots__ = ("name", "login_url", "app_hosts", "username", "description", "has_totp")
    NAME_FIELD_NUMBER: _ClassVar[int]
    LOGIN_URL_FIELD_NUMBER: _ClassVar[int]
    APP_HOSTS_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    HAS_TOTP_FIELD_NUMBER: _ClassVar[int]
    name: str
    login_url: str
    app_hosts: _containers.RepeatedScalarFieldContainer[str]
    username: str
    description: str
    has_totp: bool
    def __init__(self, name: _Optional[str] = ..., login_url: _Optional[str] = ..., app_hosts: _Optional[_Iterable[str]] = ..., username: _Optional[str] = ..., description: _Optional[str] = ..., has_totp: bool = ...) -> None: ...

class TestLoginPage(_message.Message):
    __slots__ = ("session_id", "url", "title", "screenshot", "text", "elements", "error", "refused", "file_id", "signed_in")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SCREENSHOT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNED_IN_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    url: str
    title: str
    screenshot: bytes
    text: str
    elements: str
    error: str
    refused: str
    file_id: str
    signed_in: bool
    def __init__(self, session_id: _Optional[str] = ..., url: _Optional[str] = ..., title: _Optional[str] = ..., screenshot: _Optional[bytes] = ..., text: _Optional[str] = ..., elements: _Optional[str] = ..., error: _Optional[str] = ..., refused: _Optional[str] = ..., file_id: _Optional[str] = ..., signed_in: bool = ...) -> None: ...

class TestLoginOpenRequest(_message.Message):
    __slots__ = ("login", "url", "width", "height", "reason", "attach", "caption")
    LOGIN_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    ATTACH_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    login: str
    url: str
    width: int
    height: int
    reason: str
    attach: bool
    caption: str
    def __init__(self, login: _Optional[str] = ..., url: _Optional[str] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., reason: _Optional[str] = ..., attach: bool = ..., caption: _Optional[str] = ...) -> None: ...

class TestLoginOpenResponse(_message.Message):
    __slots__ = ("page",)
    PAGE_FIELD_NUMBER: _ClassVar[int]
    page: TestLoginPage
    def __init__(self, page: _Optional[_Union[TestLoginPage, _Mapping]] = ...) -> None: ...

class TestLoginActRequest(_message.Message):
    __slots__ = ("session_id", "action", "url", "element", "text", "key", "dy", "enter", "attach", "caption")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    DY_FIELD_NUMBER: _ClassVar[int]
    ENTER_FIELD_NUMBER: _ClassVar[int]
    ATTACH_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    action: str
    url: str
    element: int
    text: str
    key: str
    dy: int
    enter: bool
    attach: bool
    caption: str
    def __init__(self, session_id: _Optional[str] = ..., action: _Optional[str] = ..., url: _Optional[str] = ..., element: _Optional[int] = ..., text: _Optional[str] = ..., key: _Optional[str] = ..., dy: _Optional[int] = ..., enter: bool = ..., attach: bool = ..., caption: _Optional[str] = ...) -> None: ...

class TestLoginActResponse(_message.Message):
    __slots__ = ("page",)
    PAGE_FIELD_NUMBER: _ClassVar[int]
    page: TestLoginPage
    def __init__(self, page: _Optional[_Union[TestLoginPage, _Mapping]] = ...) -> None: ...

class TestLoginCloseRequest(_message.Message):
    __slots__ = ("session_id",)
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    def __init__(self, session_id: _Optional[str] = ...) -> None: ...

class TestLoginCloseResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BrowserRecordStartRequest(_message.Message):
    __slots__ = ("session_id",)
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    def __init__(self, session_id: _Optional[str] = ...) -> None: ...

class BrowserRecordStartResponse(_message.Message):
    __slots__ = ("refused", "max_seconds")
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    MAX_SECONDS_FIELD_NUMBER: _ClassVar[int]
    refused: str
    max_seconds: int
    def __init__(self, refused: _Optional[str] = ..., max_seconds: _Optional[int] = ...) -> None: ...

class BrowserRecordStopRequest(_message.Message):
    __slots__ = ("session_id", "caption")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    caption: str
    def __init__(self, session_id: _Optional[str] = ..., caption: _Optional[str] = ...) -> None: ...

class BrowserRecordStopResponse(_message.Message):
    __slots__ = ("file_id", "duration_ms", "frames", "refused", "error")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    FRAMES_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    duration_ms: int
    frames: int
    refused: str
    error: str
    def __init__(self, file_id: _Optional[str] = ..., duration_ms: _Optional[int] = ..., frames: _Optional[int] = ..., refused: _Optional[str] = ..., error: _Optional[str] = ...) -> None: ...

class InfraRunRequest(_message.Message):
    __slots__ = ("connection", "command", "cluster", "reason")
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    CLUSTER_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    connection: str
    command: str
    cluster: str
    reason: str
    def __init__(self, connection: _Optional[str] = ..., command: _Optional[str] = ..., cluster: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class InfraRunResponse(_message.Message):
    __slots__ = ("output", "exit_code", "refused", "truncated", "duration_ms")
    OUTPUT_FIELD_NUMBER: _ClassVar[int]
    EXIT_CODE_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    output: str
    exit_code: int
    refused: str
    truncated: bool
    duration_ms: int
    def __init__(self, output: _Optional[str] = ..., exit_code: _Optional[int] = ..., refused: _Optional[str] = ..., truncated: bool = ..., duration_ms: _Optional[int] = ...) -> None: ...

class InfraHttpRequest(_message.Message):
    __slots__ = ("connection", "path", "query", "reason")
    class QueryEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    connection: str
    path: str
    query: _containers.ScalarMap[str, str]
    reason: str
    def __init__(self, connection: _Optional[str] = ..., path: _Optional[str] = ..., query: _Optional[_Mapping[str, str]] = ..., reason: _Optional[str] = ...) -> None: ...

class InfraHttpResponse(_message.Message):
    __slots__ = ("status", "body", "content_type", "refused", "truncated")
    STATUS_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_FIELD_NUMBER: _ClassVar[int]
    status: int
    body: str
    content_type: str
    refused: str
    truncated: bool
    def __init__(self, status: _Optional[int] = ..., body: _Optional[str] = ..., content_type: _Optional[str] = ..., refused: _Optional[str] = ..., truncated: bool = ...) -> None: ...

class InfraCostsRequest(_message.Message):
    __slots__ = ("connection", "start", "end")
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    START_FIELD_NUMBER: _ClassVar[int]
    END_FIELD_NUMBER: _ClassVar[int]
    connection: str
    start: str
    end: str
    def __init__(self, connection: _Optional[str] = ..., start: _Optional[str] = ..., end: _Optional[str] = ...) -> None: ...

class InfraCostLine(_message.Message):
    __slots__ = ("service", "amount", "currency")
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    service: str
    amount: float
    currency: str
    def __init__(self, service: _Optional[str] = ..., amount: _Optional[float] = ..., currency: _Optional[str] = ...) -> None: ...

class InfraCostsResponse(_message.Message):
    __slots__ = ("lines", "total", "currency", "note", "refused")
    LINES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    lines: _containers.RepeatedCompositeFieldContainer[InfraCostLine]
    total: float
    currency: str
    note: str
    refused: str
    def __init__(self, lines: _Optional[_Iterable[_Union[InfraCostLine, _Mapping]]] = ..., total: _Optional[float] = ..., currency: _Optional[str] = ..., note: _Optional[str] = ..., refused: _Optional[str] = ...) -> None: ...

class ListRunbooksRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListRunbooksResponse(_message.Message):
    __slots__ = ("runbooks",)
    RUNBOOKS_FIELD_NUMBER: _ClassVar[int]
    runbooks: _containers.RepeatedCompositeFieldContainer[_infra_pb2.Runbook]
    def __init__(self, runbooks: _Optional[_Iterable[_Union[_infra_pb2.Runbook, _Mapping]]] = ...) -> None: ...

class RunRunbookRequest(_message.Message):
    __slots__ = ("runbook", "inputs", "reason")
    class InputsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    RUNBOOK_FIELD_NUMBER: _ClassVar[int]
    INPUTS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    runbook: str
    inputs: _containers.ScalarMap[str, str]
    reason: str
    def __init__(self, runbook: _Optional[str] = ..., inputs: _Optional[_Mapping[str, str]] = ..., reason: _Optional[str] = ...) -> None: ...

class RunRunbookResponse(_message.Message):
    __slots__ = ("gate_id", "refused", "note")
    GATE_ID_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    gate_id: str
    refused: str
    note: str
    def __init__(self, gate_id: _Optional[str] = ..., refused: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class ListNeuralAppsRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _apps_pb2.ListAppsRequest
    def __init__(self, request: _Optional[_Union[_apps_pb2.ListAppsRequest, _Mapping]] = ...) -> None: ...

class ListNeuralAppsResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _apps_pb2.ListAppsResponse
    def __init__(self, response: _Optional[_Union[_apps_pb2.ListAppsResponse, _Mapping]] = ...) -> None: ...

class GetNeuralAppToolsRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _apps_pb2.GetToolsRequest
    def __init__(self, request: _Optional[_Union[_apps_pb2.GetToolsRequest, _Mapping]] = ...) -> None: ...

class GetNeuralAppToolsResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _apps_pb2.GetToolsResponse
    def __init__(self, response: _Optional[_Union[_apps_pb2.GetToolsResponse, _Mapping]] = ...) -> None: ...

class CallNeuralAppToolRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _apps_pb2.CallToolRequest
    def __init__(self, request: _Optional[_Union[_apps_pb2.CallToolRequest, _Mapping]] = ...) -> None: ...

class CallNeuralAppToolResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _apps_pb2.CallToolResponse
    def __init__(self, response: _Optional[_Union[_apps_pb2.CallToolResponse, _Mapping]] = ...) -> None: ...

class StartNeuralAppLoginRequest(_message.Message):
    __slots__ = ("user_id", "app_id", "return_to")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    RETURN_TO_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    app_id: str
    return_to: str
    def __init__(self, user_id: _Optional[str] = ..., app_id: _Optional[str] = ..., return_to: _Optional[str] = ...) -> None: ...

class StartNeuralAppLoginResponse(_message.Message):
    __slots__ = ("url",)
    URL_FIELD_NUMBER: _ClassVar[int]
    url: str
    def __init__(self, url: _Optional[str] = ...) -> None: ...

class ListNeuralAppAccountsRequest(_message.Message):
    __slots__ = ("user_id",)
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    def __init__(self, user_id: _Optional[str] = ...) -> None: ...

class ListNeuralAppAccountsResponse(_message.Message):
    __slots__ = ("accounts",)
    ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    accounts: _containers.RepeatedCompositeFieldContainer[_apps_pb2.AppAccount]
    def __init__(self, accounts: _Optional[_Iterable[_Union[_apps_pb2.AppAccount, _Mapping]]] = ...) -> None: ...

class SignOutOfNeuralAppRequest(_message.Message):
    __slots__ = ("user_id", "app_id")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    app_id: str
    def __init__(self, user_id: _Optional[str] = ..., app_id: _Optional[str] = ...) -> None: ...

class SignOutOfNeuralAppResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListInfraConnectionsRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.ListConnectionsRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.ListConnectionsRequest, _Mapping]] = ...) -> None: ...

class ReadInfraSignalsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "connection", "resource", "since_minutes", "log_lines")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    SINCE_MINUTES_FIELD_NUMBER: _ClassVar[int]
    LOG_LINES_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    connection: str
    resource: str
    since_minutes: int
    log_lines: int
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., connection: _Optional[str] = ..., resource: _Optional[str] = ..., since_minutes: _Optional[int] = ..., log_lines: _Optional[int] = ...) -> None: ...

class InfraSignalLog(_message.Message):
    __slots__ = ("time", "level", "text")
    TIME_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    time: str
    level: str
    text: str
    def __init__(self, time: _Optional[str] = ..., level: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class ReadInfraSignalsResponse(_message.Message):
    __slots__ = ("connection", "resource", "requests_per_minute", "error_rate", "cost_usd_per_day", "logs", "status", "reason", "has_requests", "has_errors", "has_cost")
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    RESOURCE_FIELD_NUMBER: _ClassVar[int]
    REQUESTS_PER_MINUTE_FIELD_NUMBER: _ClassVar[int]
    ERROR_RATE_FIELD_NUMBER: _ClassVar[int]
    COST_USD_PER_DAY_FIELD_NUMBER: _ClassVar[int]
    LOGS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    HAS_REQUESTS_FIELD_NUMBER: _ClassVar[int]
    HAS_ERRORS_FIELD_NUMBER: _ClassVar[int]
    HAS_COST_FIELD_NUMBER: _ClassVar[int]
    connection: str
    resource: str
    requests_per_minute: float
    error_rate: float
    cost_usd_per_day: float
    logs: _containers.RepeatedCompositeFieldContainer[InfraSignalLog]
    status: str
    reason: str
    has_requests: bool
    has_errors: bool
    has_cost: bool
    def __init__(self, connection: _Optional[str] = ..., resource: _Optional[str] = ..., requests_per_minute: _Optional[float] = ..., error_rate: _Optional[float] = ..., cost_usd_per_day: _Optional[float] = ..., logs: _Optional[_Iterable[_Union[InfraSignalLog, _Mapping]]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ..., has_requests: bool = ..., has_errors: bool = ..., has_cost: bool = ...) -> None: ...

class ListRepoProductsRequest(_message.Message):
    __slots__ = ("workspace_id", "repo")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ...) -> None: ...

class RepoProduct(_message.Message):
    __slots__ = ("slug", "url", "state", "deployed_sha")
    SLUG_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    DEPLOYED_SHA_FIELD_NUMBER: _ClassVar[int]
    slug: str
    url: str
    state: str
    deployed_sha: str
    def __init__(self, slug: _Optional[str] = ..., url: _Optional[str] = ..., state: _Optional[str] = ..., deployed_sha: _Optional[str] = ...) -> None: ...

class ListRepoProductsResponse(_message.Message):
    __slots__ = ("products",)
    PRODUCTS_FIELD_NUMBER: _ClassVar[int]
    products: _containers.RepeatedCompositeFieldContainer[RepoProduct]
    def __init__(self, products: _Optional[_Iterable[_Union[RepoProduct, _Mapping]]] = ...) -> None: ...

class ListInfraConnectionsResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.ListConnectionsResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.ListConnectionsResponse, _Mapping]] = ...) -> None: ...

class GetInfraConnectionRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.GetConnectionRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.GetConnectionRequest, _Mapping]] = ...) -> None: ...

class GetInfraConnectionResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.GetConnectionResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.GetConnectionResponse, _Mapping]] = ...) -> None: ...

class CreateInfraConnectionRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.CreateConnectionRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.CreateConnectionRequest, _Mapping]] = ...) -> None: ...

class CreateInfraConnectionResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.CreateConnectionResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.CreateConnectionResponse, _Mapping]] = ...) -> None: ...

class UpdateInfraConnectionRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.UpdateConnectionRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.UpdateConnectionRequest, _Mapping]] = ...) -> None: ...

class UpdateInfraConnectionResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.UpdateConnectionResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.UpdateConnectionResponse, _Mapping]] = ...) -> None: ...

class DeleteInfraConnectionRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.DeleteConnectionRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.DeleteConnectionRequest, _Mapping]] = ...) -> None: ...

class DeleteInfraConnectionResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.DeleteConnectionResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.DeleteConnectionResponse, _Mapping]] = ...) -> None: ...

class TestInfraConnectionRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.TestConnectionRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.TestConnectionRequest, _Mapping]] = ...) -> None: ...

class TestInfraConnectionResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.TestConnectionResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.TestConnectionResponse, _Mapping]] = ...) -> None: ...

class OpenTestLoginCredentialsRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.SignInTestLoginRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.SignInTestLoginRequest, _Mapping]] = ...) -> None: ...

class OpenTestLoginCredentialsResponse(_message.Message):
    __slots__ = ("username", "password", "codes", "refused")
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    CODES_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    username: str
    password: str
    codes: _containers.RepeatedScalarFieldContainer[str]
    refused: str
    def __init__(self, username: _Optional[str] = ..., password: _Optional[str] = ..., codes: _Optional[_Iterable[str]] = ..., refused: _Optional[str] = ...) -> None: ...

class GetInfraSetupGuideRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.GetSetupGuideRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.GetSetupGuideRequest, _Mapping]] = ...) -> None: ...

class GetInfraSetupGuideResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.GetSetupGuideResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.GetSetupGuideResponse, _Mapping]] = ...) -> None: ...

class ListInfraUsesRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.ListUsesRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.ListUsesRequest, _Mapping]] = ...) -> None: ...

class ListInfraUsesResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.ListUsesResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.ListUsesResponse, _Mapping]] = ...) -> None: ...

class ListInfraRunbooksRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.ListRunbooksRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.ListRunbooksRequest, _Mapping]] = ...) -> None: ...

class ListInfraRunbooksResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.ListRunbooksResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.ListRunbooksResponse, _Mapping]] = ...) -> None: ...

class PutInfraRunbookRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.PutRunbookRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.PutRunbookRequest, _Mapping]] = ...) -> None: ...

class PutInfraRunbookResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.PutRunbookResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.PutRunbookResponse, _Mapping]] = ...) -> None: ...

class DeleteInfraRunbookRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.DeleteRunbookRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.DeleteRunbookRequest, _Mapping]] = ...) -> None: ...

class DeleteInfraRunbookResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.DeleteRunbookResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.DeleteRunbookResponse, _Mapping]] = ...) -> None: ...

class ListInfraWorkflowCandidatesRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.ListWorkflowCandidatesRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.ListWorkflowCandidatesRequest, _Mapping]] = ...) -> None: ...

class ListInfraWorkflowCandidatesResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.ListWorkflowCandidatesResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.ListWorkflowCandidatesResponse, _Mapping]] = ...) -> None: ...

class ListInfraRelaysRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.ListRelaysRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.ListRelaysRequest, _Mapping]] = ...) -> None: ...

class ListInfraRelaysResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.ListRelaysResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.ListRelaysResponse, _Mapping]] = ...) -> None: ...

class CreateInfraRelayRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.CreateRelayRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.CreateRelayRequest, _Mapping]] = ...) -> None: ...

class CreateInfraRelayResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.CreateRelayResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.CreateRelayResponse, _Mapping]] = ...) -> None: ...

class RevokeInfraRelayRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.RevokeRelayRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.RevokeRelayRequest, _Mapping]] = ...) -> None: ...

class RevokeInfraRelayResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.RevokeRelayResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.RevokeRelayResponse, _Mapping]] = ...) -> None: ...

class ListInfraReleaseSecretsRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.ListReleaseSecretsRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.ListReleaseSecretsRequest, _Mapping]] = ...) -> None: ...

class ListInfraReleaseSecretsResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.ListReleaseSecretsResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.ListReleaseSecretsResponse, _Mapping]] = ...) -> None: ...

class PutInfraReleaseSecretRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.PutReleaseSecretRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.PutReleaseSecretRequest, _Mapping]] = ...) -> None: ...

class PutInfraReleaseSecretResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.PutReleaseSecretResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.PutReleaseSecretResponse, _Mapping]] = ...) -> None: ...

class DeleteInfraReleaseSecretRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _infra_pb2.DeleteReleaseSecretRequest
    def __init__(self, request: _Optional[_Union[_infra_pb2.DeleteReleaseSecretRequest, _Mapping]] = ...) -> None: ...

class DeleteInfraReleaseSecretResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _infra_pb2.DeleteReleaseSecretResponse
    def __init__(self, response: _Optional[_Union[_infra_pb2.DeleteReleaseSecretResponse, _Mapping]] = ...) -> None: ...

class ListWorkspaceRepoDeliveryRequest(_message.Message):
    __slots__ = ("request",)
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    request: _agent_pb2.ListRepoDeliveryRequest
    def __init__(self, request: _Optional[_Union[_agent_pb2.ListRepoDeliveryRequest, _Mapping]] = ...) -> None: ...

class ListWorkspaceRepoDeliveryResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _agent_pb2.ListRepoDeliveryResponse
    def __init__(self, response: _Optional[_Union[_agent_pb2.ListRepoDeliveryResponse, _Mapping]] = ...) -> None: ...

class SetWorkspaceRepoDeliveryRequest(_message.Message):
    __slots__ = ("request", "actor_id")
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    ACTOR_ID_FIELD_NUMBER: _ClassVar[int]
    request: _agent_pb2.SetRepoDeliveryRequest
    actor_id: str
    def __init__(self, request: _Optional[_Union[_agent_pb2.SetRepoDeliveryRequest, _Mapping]] = ..., actor_id: _Optional[str] = ...) -> None: ...

class SetWorkspaceRepoDeliveryResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _agent_pb2.SetRepoDeliveryResponse
    def __init__(self, response: _Optional[_Union[_agent_pb2.SetRepoDeliveryResponse, _Mapping]] = ...) -> None: ...

class SetWorkspaceDeliveryDefaultRequest(_message.Message):
    __slots__ = ("request", "actor_id")
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    ACTOR_ID_FIELD_NUMBER: _ClassVar[int]
    request: _agent_pb2.SetWorkspaceDeliveryRequest
    actor_id: str
    def __init__(self, request: _Optional[_Union[_agent_pb2.SetWorkspaceDeliveryRequest, _Mapping]] = ..., actor_id: _Optional[str] = ...) -> None: ...

class SetWorkspaceDeliveryDefaultResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _agent_pb2.SetWorkspaceDeliveryResponse
    def __init__(self, response: _Optional[_Union[_agent_pb2.SetWorkspaceDeliveryResponse, _Mapping]] = ...) -> None: ...

class SetWorkspaceAutoDefaultRequest(_message.Message):
    __slots__ = ("request", "actor_id")
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    ACTOR_ID_FIELD_NUMBER: _ClassVar[int]
    request: _agent_pb2.SetWorkspaceAutoRequest
    actor_id: str
    def __init__(self, request: _Optional[_Union[_agent_pb2.SetWorkspaceAutoRequest, _Mapping]] = ..., actor_id: _Optional[str] = ...) -> None: ...

class SetWorkspaceAutoDefaultResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _agent_pb2.SetWorkspaceAutoResponse
    def __init__(self, response: _Optional[_Union[_agent_pb2.SetWorkspaceAutoResponse, _Mapping]] = ...) -> None: ...

class ListWorkspacePredictedWorkRequest(_message.Message):
    __slots__ = ("request", "addon")
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    ADDON_FIELD_NUMBER: _ClassVar[int]
    request: _agent_pb2.ListPredictedWorkRequest
    addon: bool
    def __init__(self, request: _Optional[_Union[_agent_pb2.ListPredictedWorkRequest, _Mapping]] = ..., addon: bool = ...) -> None: ...

class ListWorkspacePredictedWorkResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _agent_pb2.ListPredictedWorkResponse
    def __init__(self, response: _Optional[_Union[_agent_pb2.ListPredictedWorkResponse, _Mapping]] = ...) -> None: ...

class DismissWorkspacePredictedWorkRequest(_message.Message):
    __slots__ = ("request", "actor_id")
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    ACTOR_ID_FIELD_NUMBER: _ClassVar[int]
    request: _agent_pb2.DismissPredictedWorkRequest
    actor_id: str
    def __init__(self, request: _Optional[_Union[_agent_pb2.DismissPredictedWorkRequest, _Mapping]] = ..., actor_id: _Optional[str] = ...) -> None: ...

class DismissWorkspacePredictedWorkResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TakeWorkspacePredictedWorkRequest(_message.Message):
    __slots__ = ("request", "actor_id", "addon")
    REQUEST_FIELD_NUMBER: _ClassVar[int]
    ACTOR_ID_FIELD_NUMBER: _ClassVar[int]
    ADDON_FIELD_NUMBER: _ClassVar[int]
    request: _agent_pb2.TakePredictedWorkRequest
    actor_id: str
    addon: bool
    def __init__(self, request: _Optional[_Union[_agent_pb2.TakePredictedWorkRequest, _Mapping]] = ..., actor_id: _Optional[str] = ..., addon: bool = ...) -> None: ...

class TakeWorkspacePredictedWorkResponse(_message.Message):
    __slots__ = ("response",)
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    response: _agent_pb2.TakePredictedWorkResponse
    def __init__(self, response: _Optional[_Union[_agent_pb2.TakePredictedWorkResponse, _Mapping]] = ...) -> None: ...

class PublishPageRequest(_message.Message):
    __slots__ = ("entry", "title", "files")
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    entry: str
    title: str
    files: _containers.RepeatedCompositeFieldContainer[PageFile]
    def __init__(self, entry: _Optional[str] = ..., title: _Optional[str] = ..., files: _Optional[_Iterable[_Union[PageFile, _Mapping]]] = ...) -> None: ...

class PageFile(_message.Message):
    __slots__ = ("path", "content")
    PATH_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    path: str
    content: bytes
    def __init__(self, path: _Optional[str] = ..., content: _Optional[bytes] = ...) -> None: ...

class PublishPageResponse(_message.Message):
    __slots__ = ("build_id", "upload_url", "upload_fields", "key_prefix", "refused", "url")
    class UploadFieldsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    BUILD_ID_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_URL_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_FIELDS_FIELD_NUMBER: _ClassVar[int]
    KEY_PREFIX_FIELD_NUMBER: _ClassVar[int]
    REFUSED_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    build_id: str
    upload_url: str
    upload_fields: _containers.ScalarMap[str, str]
    key_prefix: str
    refused: str
    url: str
    def __init__(self, build_id: _Optional[str] = ..., upload_url: _Optional[str] = ..., upload_fields: _Optional[_Mapping[str, str]] = ..., key_prefix: _Optional[str] = ..., refused: _Optional[str] = ..., url: _Optional[str] = ...) -> None: ...

class PagePublishedRequest(_message.Message):
    __slots__ = ("build_id", "entry", "files")
    BUILD_ID_FIELD_NUMBER: _ClassVar[int]
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    build_id: str
    entry: str
    files: int
    def __init__(self, build_id: _Optional[str] = ..., entry: _Optional[str] = ..., files: _Optional[int] = ...) -> None: ...

class PagePublishedResponse(_message.Message):
    __slots__ = ("url",)
    URL_FIELD_NUMBER: _ClassVar[int]
    url: str
    def __init__(self, url: _Optional[str] = ...) -> None: ...

class AwaitClaimRequest(_message.Message):
    __slots__ = ("wait_ms", "public_key", "ready", "detail")
    WAIT_MS_FIELD_NUMBER: _ClassVar[int]
    PUBLIC_KEY_FIELD_NUMBER: _ClassVar[int]
    READY_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    wait_ms: int
    public_key: bytes
    ready: bool
    detail: str
    def __init__(self, wait_ms: _Optional[int] = ..., public_key: _Optional[bytes] = ..., ready: bool = ..., detail: _Optional[str] = ...) -> None: ...

class AwaitClaimResponse(_message.Message):
    __slots__ = ("state", "env", "sealed_tokens")
    class EnvEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    STATE_FIELD_NUMBER: _ClassVar[int]
    ENV_FIELD_NUMBER: _ClassVar[int]
    SEALED_TOKENS_FIELD_NUMBER: _ClassVar[int]
    state: WarmState
    env: _containers.ScalarMap[str, str]
    sealed_tokens: bytes
    def __init__(self, state: _Optional[_Union[WarmState, str]] = ..., env: _Optional[_Mapping[str, str]] = ..., sealed_tokens: _Optional[bytes] = ...) -> None: ...

class NoteActivityRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "user_id", "kind", "thread_root_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    user_id: str
    kind: ActivityKind
    thread_root_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., user_id: _Optional[str] = ..., kind: _Optional[_Union[ActivityKind, str]] = ..., thread_root_id: _Optional[str] = ...) -> None: ...

class NoteActivityResponse(_message.Message):
    __slots__ = ("warming",)
    WARMING_FIELD_NUMBER: _ClassVar[int]
    warming: bool
    def __init__(self, warming: bool = ...) -> None: ...

class ProveFixRequest(_message.Message):
    __slots__ = ("repo", "branch", "command", "name")
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    repo: str
    branch: str
    command: str
    name: str
    def __init__(self, repo: _Optional[str] = ..., branch: _Optional[str] = ..., command: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class ProveFixResponse(_message.Message):
    __slots__ = ("proven", "head_sha", "base_sha", "red_exit", "green_exit", "red_excerpt", "green_excerpt", "message")
    PROVEN_FIELD_NUMBER: _ClassVar[int]
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    BASE_SHA_FIELD_NUMBER: _ClassVar[int]
    RED_EXIT_FIELD_NUMBER: _ClassVar[int]
    GREEN_EXIT_FIELD_NUMBER: _ClassVar[int]
    RED_EXCERPT_FIELD_NUMBER: _ClassVar[int]
    GREEN_EXCERPT_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    proven: bool
    head_sha: str
    base_sha: str
    red_exit: int
    green_exit: int
    red_excerpt: str
    green_excerpt: str
    message: str
    def __init__(self, proven: bool = ..., head_sha: _Optional[str] = ..., base_sha: _Optional[str] = ..., red_exit: _Optional[int] = ..., green_exit: _Optional[int] = ..., red_excerpt: _Optional[str] = ..., green_excerpt: _Optional[str] = ..., message: _Optional[str] = ...) -> None: ...

class AcceptanceUrl(_message.Message):
    __slots__ = ("url", "marker")
    URL_FIELD_NUMBER: _ClassVar[int]
    MARKER_FIELD_NUMBER: _ClassVar[int]
    url: str
    marker: str
    def __init__(self, url: _Optional[str] = ..., marker: _Optional[str] = ...) -> None: ...

class SetAcceptanceCheckRequest(_message.Message):
    __slots__ = ("name", "commands", "urls", "repo")
    NAME_FIELD_NUMBER: _ClassVar[int]
    COMMANDS_FIELD_NUMBER: _ClassVar[int]
    URLS_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    name: str
    commands: _containers.RepeatedScalarFieldContainer[str]
    urls: _containers.RepeatedCompositeFieldContainer[AcceptanceUrl]
    repo: str
    def __init__(self, name: _Optional[str] = ..., commands: _Optional[_Iterable[str]] = ..., urls: _Optional[_Iterable[_Union[AcceptanceUrl, _Mapping]]] = ..., repo: _Optional[str] = ...) -> None: ...

class SetAcceptanceCheckResponse(_message.Message):
    __slots__ = ("message", "revision")
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    REVISION_FIELD_NUMBER: _ClassVar[int]
    message: str
    revision: int
    def __init__(self, message: _Optional[str] = ..., revision: _Optional[int] = ...) -> None: ...
