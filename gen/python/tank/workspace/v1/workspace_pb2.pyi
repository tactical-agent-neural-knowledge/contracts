from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.auth.v1 import auth_pb2 as _auth_pb2
from tank.channel.v1 import channel_pb2 as _channel_pb2
from tank.topo.v1 import topo_pb2 as _topo_pb2
from tank.richtext.v1 import richtext_pb2 as _richtext_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Role(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ROLE_UNSPECIFIED: _ClassVar[Role]
    ROLE_OWNER: _ClassVar[Role]
    ROLE_ADMIN: _ClassVar[Role]
    ROLE_MEMBER: _ClassVar[Role]
    ROLE_GUEST: _ClassVar[Role]
    ROLE_BOT: _ClassVar[Role]

class PreparationState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PREPARATION_STATE_UNSPECIFIED: _ClassVar[PreparationState]
    PREPARATION_STATE_PREPARING: _ClassVar[PreparationState]
    PREPARATION_STATE_READY: _ClassVar[PreparationState]
    PREPARATION_STATE_EXPIRED: _ClassVar[PreparationState]
    PREPARATION_STATE_CANCELLED: _ClassVar[PreparationState]
    PREPARATION_STATE_CANCELLED_MENTION_REMOVED: _ClassVar[PreparationState]
    PREPARATION_STATE_CANCELLED_DRAFT_DELETED: _ClassVar[PreparationState]
    PREPARATION_STATE_CANCELLED_SENT_ELSEWHERE: _ClassVar[PreparationState]

class ArtKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ART_KIND_UNSPECIFIED: _ClassVar[ArtKind]
    ART_KIND_ICON: _ClassVar[ArtKind]
    ART_KIND_EMOJI: _ClassVar[ArtKind]

class ImageTask(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    IMAGE_TASK_UNSPECIFIED: _ClassVar[ImageTask]
    IMAGE_TASK_TEXT_TO_IMAGE: _ClassVar[ImageTask]
    IMAGE_TASK_FILL: _ClassVar[ImageTask]
    IMAGE_TASK_EXPAND: _ClassVar[ImageTask]
ROLE_UNSPECIFIED: Role
ROLE_OWNER: Role
ROLE_ADMIN: Role
ROLE_MEMBER: Role
ROLE_GUEST: Role
ROLE_BOT: Role
PREPARATION_STATE_UNSPECIFIED: PreparationState
PREPARATION_STATE_PREPARING: PreparationState
PREPARATION_STATE_READY: PreparationState
PREPARATION_STATE_EXPIRED: PreparationState
PREPARATION_STATE_CANCELLED: PreparationState
PREPARATION_STATE_CANCELLED_MENTION_REMOVED: PreparationState
PREPARATION_STATE_CANCELLED_DRAFT_DELETED: PreparationState
PREPARATION_STATE_CANCELLED_SENT_ELSEWHERE: PreparationState
ART_KIND_UNSPECIFIED: ArtKind
ART_KIND_ICON: ArtKind
ART_KIND_EMOJI: ArtKind
IMAGE_TASK_UNSPECIFIED: ImageTask
IMAGE_TASK_TEXT_TO_IMAGE: ImageTask
IMAGE_TASK_FILL: ImageTask
IMAGE_TASK_EXPAND: ImageTask

class Workspace(_message.Message):
    __slots__ = ("id", "slug", "name", "icon_url", "created_at", "theme", "icon_file_id", "neural_involvement", "onboarding")
    ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ICON_URL_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    THEME_FIELD_NUMBER: _ClassVar[int]
    ICON_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    NEURAL_INVOLVEMENT_FIELD_NUMBER: _ClassVar[int]
    ONBOARDING_FIELD_NUMBER: _ClassVar[int]
    id: str
    slug: str
    name: str
    icon_url: str
    created_at: _timestamp_pb2.Timestamp
    theme: Theme
    icon_file_id: str
    neural_involvement: int
    onboarding: bool
    def __init__(self, id: _Optional[str] = ..., slug: _Optional[str] = ..., name: _Optional[str] = ..., icon_url: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., theme: _Optional[_Union[Theme, _Mapping]] = ..., icon_file_id: _Optional[str] = ..., neural_involvement: _Optional[int] = ..., onboarding: bool = ...) -> None: ...

class WorkspaceTool(_message.Message):
    __slots__ = ("name", "category", "status", "source", "added_at", "offer")
    NAME_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    ADDED_AT_FIELD_NUMBER: _ClassVar[int]
    OFFER_FIELD_NUMBER: _ClassVar[int]
    name: str
    category: str
    status: str
    source: str
    added_at: _timestamp_pb2.Timestamp
    offer: str
    def __init__(self, name: _Optional[str] = ..., category: _Optional[str] = ..., status: _Optional[str] = ..., source: _Optional[str] = ..., added_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., offer: _Optional[str] = ...) -> None: ...

class Theme(_message.Message):
    __slots__ = ("description", "name", "scheme", "primary", "secondary", "background", "surface", "on_surface", "accent")
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SCHEME_FIELD_NUMBER: _ClassVar[int]
    PRIMARY_FIELD_NUMBER: _ClassVar[int]
    SECONDARY_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_FIELD_NUMBER: _ClassVar[int]
    SURFACE_FIELD_NUMBER: _ClassVar[int]
    ON_SURFACE_FIELD_NUMBER: _ClassVar[int]
    ACCENT_FIELD_NUMBER: _ClassVar[int]
    description: str
    name: str
    scheme: str
    primary: str
    secondary: str
    background: str
    surface: str
    on_surface: str
    accent: str
    def __init__(self, description: _Optional[str] = ..., name: _Optional[str] = ..., scheme: _Optional[str] = ..., primary: _Optional[str] = ..., secondary: _Optional[str] = ..., background: _Optional[str] = ..., surface: _Optional[str] = ..., on_surface: _Optional[str] = ..., accent: _Optional[str] = ...) -> None: ...

class Member(_message.Message):
    __slots__ = ("principal", "role", "title", "timezone", "joined_at", "deactivated_at")
    PRINCIPAL_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    TIMEZONE_FIELD_NUMBER: _ClassVar[int]
    JOINED_AT_FIELD_NUMBER: _ClassVar[int]
    DEACTIVATED_AT_FIELD_NUMBER: _ClassVar[int]
    principal: _auth_pb2.Principal
    role: Role
    title: str
    timezone: str
    joined_at: _timestamp_pb2.Timestamp
    deactivated_at: _timestamp_pb2.Timestamp
    def __init__(self, principal: _Optional[_Union[_auth_pb2.Principal, _Mapping]] = ..., role: _Optional[_Union[Role, str]] = ..., title: _Optional[str] = ..., timezone: _Optional[str] = ..., joined_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., deactivated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreateWorkspaceRequest(_message.Message):
    __slots__ = ("name", "slug")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    name: str
    slug: str
    def __init__(self, name: _Optional[str] = ..., slug: _Optional[str] = ...) -> None: ...

class CreateWorkspaceResponse(_message.Message):
    __slots__ = ("workspace", "setup")
    WORKSPACE_FIELD_NUMBER: _ClassVar[int]
    SETUP_FIELD_NUMBER: _ClassVar[int]
    workspace: Workspace
    setup: WorkspaceSetup
    def __init__(self, workspace: _Optional[_Union[Workspace, _Mapping]] = ..., setup: _Optional[_Union[WorkspaceSetup, _Mapping]] = ...) -> None: ...

class ListWorkspacesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListWorkspacesResponse(_message.Message):
    __slots__ = ("workspaces",)
    WORKSPACES_FIELD_NUMBER: _ClassVar[int]
    workspaces: _containers.RepeatedCompositeFieldContainer[Workspace]
    def __init__(self, workspaces: _Optional[_Iterable[_Union[Workspace, _Mapping]]] = ...) -> None: ...

class ListWorkspaceUnreadsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListWorkspaceUnreadsResponse(_message.Message):
    __slots__ = ("unreads",)
    UNREADS_FIELD_NUMBER: _ClassVar[int]
    unreads: _containers.RepeatedCompositeFieldContainer[WorkspaceUnread]
    def __init__(self, unreads: _Optional[_Iterable[_Union[WorkspaceUnread, _Mapping]]] = ...) -> None: ...

class WorkspaceUnread(_message.Message):
    __slots__ = ("workspace_id", "has_unread", "badge_count")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    HAS_UNREAD_FIELD_NUMBER: _ClassVar[int]
    BADGE_COUNT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    has_unread: bool
    badge_count: int
    def __init__(self, workspace_id: _Optional[str] = ..., has_unread: bool = ..., badge_count: _Optional[int] = ...) -> None: ...

class GetBootstrapRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetBootstrapResponse(_message.Message):
    __slots__ = ("workspace", "me", "channels", "read_states", "members", "custom_emoji_hash", "unread_notification_count", "preferences", "user_groups", "entitlements", "thread_read_states", "thread_live_streams", "thread_live_stream_default", "tools", "setup")
    WORKSPACE_FIELD_NUMBER: _ClassVar[int]
    ME_FIELD_NUMBER: _ClassVar[int]
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    READ_STATES_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_EMOJI_HASH_FIELD_NUMBER: _ClassVar[int]
    UNREAD_NOTIFICATION_COUNT_FIELD_NUMBER: _ClassVar[int]
    PREFERENCES_FIELD_NUMBER: _ClassVar[int]
    USER_GROUPS_FIELD_NUMBER: _ClassVar[int]
    ENTITLEMENTS_FIELD_NUMBER: _ClassVar[int]
    THREAD_READ_STATES_FIELD_NUMBER: _ClassVar[int]
    THREAD_LIVE_STREAMS_FIELD_NUMBER: _ClassVar[int]
    THREAD_LIVE_STREAM_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    TOOLS_FIELD_NUMBER: _ClassVar[int]
    SETUP_FIELD_NUMBER: _ClassVar[int]
    workspace: Workspace
    me: Member
    channels: _containers.RepeatedCompositeFieldContainer[_channel_pb2.Channel]
    read_states: _containers.RepeatedCompositeFieldContainer[_channel_pb2.ChannelReadState]
    members: _containers.RepeatedCompositeFieldContainer[Member]
    custom_emoji_hash: str
    unread_notification_count: int
    preferences: Preferences
    user_groups: _containers.RepeatedCompositeFieldContainer[UserGroup]
    entitlements: Entitlements
    thread_read_states: _containers.RepeatedCompositeFieldContainer[_channel_pb2.ThreadReadState]
    thread_live_streams: _containers.RepeatedCompositeFieldContainer[ThreadLiveStream]
    thread_live_stream_default: bool
    tools: _containers.RepeatedCompositeFieldContainer[WorkspaceTool]
    setup: WorkspaceSetup
    def __init__(self, workspace: _Optional[_Union[Workspace, _Mapping]] = ..., me: _Optional[_Union[Member, _Mapping]] = ..., channels: _Optional[_Iterable[_Union[_channel_pb2.Channel, _Mapping]]] = ..., read_states: _Optional[_Iterable[_Union[_channel_pb2.ChannelReadState, _Mapping]]] = ..., members: _Optional[_Iterable[_Union[Member, _Mapping]]] = ..., custom_emoji_hash: _Optional[str] = ..., unread_notification_count: _Optional[int] = ..., preferences: _Optional[_Union[Preferences, _Mapping]] = ..., user_groups: _Optional[_Iterable[_Union[UserGroup, _Mapping]]] = ..., entitlements: _Optional[_Union[Entitlements, _Mapping]] = ..., thread_read_states: _Optional[_Iterable[_Union[_channel_pb2.ThreadReadState, _Mapping]]] = ..., thread_live_streams: _Optional[_Iterable[_Union[ThreadLiveStream, _Mapping]]] = ..., thread_live_stream_default: bool = ..., tools: _Optional[_Iterable[_Union[WorkspaceTool, _Mapping]]] = ..., setup: _Optional[_Union[WorkspaceSetup, _Mapping]] = ...) -> None: ...

class WorkspaceSetup(_message.Message):
    __slots__ = ("state", "answered", "total", "pieces", "trials", "guide_screen", "channel_id")
    STATE_FIELD_NUMBER: _ClassVar[int]
    ANSWERED_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    PIECES_FIELD_NUMBER: _ClassVar[int]
    TRIALS_FIELD_NUMBER: _ClassVar[int]
    GUIDE_SCREEN_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    state: str
    answered: int
    total: int
    pieces: _containers.RepeatedCompositeFieldContainer[SetupPiece]
    trials: _containers.RepeatedCompositeFieldContainer[ProductTrial]
    guide_screen: bool
    channel_id: str
    def __init__(self, state: _Optional[str] = ..., answered: _Optional[int] = ..., total: _Optional[int] = ..., pieces: _Optional[_Iterable[_Union[SetupPiece, _Mapping]]] = ..., trials: _Optional[_Iterable[_Union[ProductTrial, _Mapping]]] = ..., guide_screen: bool = ..., channel_id: _Optional[str] = ...) -> None: ...

class SetupPiece(_message.Message):
    __slots__ = ("kind", "label", "ref_id", "added_at", "because")
    KIND_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    REF_ID_FIELD_NUMBER: _ClassVar[int]
    ADDED_AT_FIELD_NUMBER: _ClassVar[int]
    BECAUSE_FIELD_NUMBER: _ClassVar[int]
    kind: str
    label: str
    ref_id: str
    added_at: _timestamp_pb2.Timestamp
    because: str
    def __init__(self, kind: _Optional[str] = ..., label: _Optional[str] = ..., ref_id: _Optional[str] = ..., added_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., because: _Optional[str] = ...) -> None: ...

class ProductTrial(_message.Message):
    __slots__ = ("addon", "started_at", "ends_at")
    ADDON_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    ENDS_AT_FIELD_NUMBER: _ClassVar[int]
    addon: str
    started_at: _timestamp_pb2.Timestamp
    ends_at: _timestamp_pb2.Timestamp
    def __init__(self, addon: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ends_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class Entitlements(_message.Message):
    __slots__ = ("plan", "agent_runs", "neural_vault", "agent_runs_used", "agent_runs_limit", "vault_queries_used", "vault_queries_limit", "contact_email", "conditional_sends", "addons", "agent_usage_cents", "agent_cap_cents", "payment_state", "agent_time_state", "agent_time_available_cents", "agent_time_low_cents", "agent_time_auto_refill", "neural_agent")
    PLAN_FIELD_NUMBER: _ClassVar[int]
    AGENT_RUNS_FIELD_NUMBER: _ClassVar[int]
    NEURAL_VAULT_FIELD_NUMBER: _ClassVar[int]
    AGENT_RUNS_USED_FIELD_NUMBER: _ClassVar[int]
    AGENT_RUNS_LIMIT_FIELD_NUMBER: _ClassVar[int]
    VAULT_QUERIES_USED_FIELD_NUMBER: _ClassVar[int]
    VAULT_QUERIES_LIMIT_FIELD_NUMBER: _ClassVar[int]
    CONTACT_EMAIL_FIELD_NUMBER: _ClassVar[int]
    CONDITIONAL_SENDS_FIELD_NUMBER: _ClassVar[int]
    ADDONS_FIELD_NUMBER: _ClassVar[int]
    AGENT_USAGE_CENTS_FIELD_NUMBER: _ClassVar[int]
    AGENT_CAP_CENTS_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_STATE_FIELD_NUMBER: _ClassVar[int]
    AGENT_TIME_STATE_FIELD_NUMBER: _ClassVar[int]
    AGENT_TIME_AVAILABLE_CENTS_FIELD_NUMBER: _ClassVar[int]
    AGENT_TIME_LOW_CENTS_FIELD_NUMBER: _ClassVar[int]
    AGENT_TIME_AUTO_REFILL_FIELD_NUMBER: _ClassVar[int]
    NEURAL_AGENT_FIELD_NUMBER: _ClassVar[int]
    plan: str
    agent_runs: bool
    neural_vault: bool
    agent_runs_used: int
    agent_runs_limit: int
    vault_queries_used: int
    vault_queries_limit: int
    contact_email: str
    conditional_sends: bool
    addons: _containers.RepeatedScalarFieldContainer[str]
    agent_usage_cents: int
    agent_cap_cents: int
    payment_state: str
    agent_time_state: str
    agent_time_available_cents: int
    agent_time_low_cents: int
    agent_time_auto_refill: bool
    neural_agent: bool
    def __init__(self, plan: _Optional[str] = ..., agent_runs: bool = ..., neural_vault: bool = ..., agent_runs_used: _Optional[int] = ..., agent_runs_limit: _Optional[int] = ..., vault_queries_used: _Optional[int] = ..., vault_queries_limit: _Optional[int] = ..., contact_email: _Optional[str] = ..., conditional_sends: bool = ..., addons: _Optional[_Iterable[str]] = ..., agent_usage_cents: _Optional[int] = ..., agent_cap_cents: _Optional[int] = ..., payment_state: _Optional[str] = ..., agent_time_state: _Optional[str] = ..., agent_time_available_cents: _Optional[int] = ..., agent_time_low_cents: _Optional[int] = ..., agent_time_auto_refill: bool = ..., neural_agent: bool = ...) -> None: ...

class ListMembersRequest(_message.Message):
    __slots__ = ("workspace_id", "cursor", "limit", "query", "user_ids")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    USER_IDS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    cursor: str
    limit: int
    query: str
    user_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, workspace_id: _Optional[str] = ..., cursor: _Optional[str] = ..., limit: _Optional[int] = ..., query: _Optional[str] = ..., user_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ListMembersResponse(_message.Message):
    __slots__ = ("members", "next_cursor")
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    members: _containers.RepeatedCompositeFieldContainer[Member]
    next_cursor: str
    def __init__(self, members: _Optional[_Iterable[_Union[Member, _Mapping]]] = ..., next_cursor: _Optional[str] = ...) -> None: ...

class InviteMemberRequest(_message.Message):
    __slots__ = ("workspace_id", "email", "role")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    email: str
    role: Role
    def __init__(self, workspace_id: _Optional[str] = ..., email: _Optional[str] = ..., role: _Optional[_Union[Role, str]] = ...) -> None: ...

class InviteMemberResponse(_message.Message):
    __slots__ = ("invite_id",)
    INVITE_ID_FIELD_NUMBER: _ClassVar[int]
    invite_id: str
    def __init__(self, invite_id: _Optional[str] = ...) -> None: ...

class Invite(_message.Message):
    __slots__ = ("invite_id", "email", "role", "expires_at")
    INVITE_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    invite_id: str
    email: str
    role: Role
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, invite_id: _Optional[str] = ..., email: _Optional[str] = ..., role: _Optional[_Union[Role, str]] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListInvitesRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListInvitesResponse(_message.Message):
    __slots__ = ("invites",)
    INVITES_FIELD_NUMBER: _ClassVar[int]
    invites: _containers.RepeatedCompositeFieldContainer[Invite]
    def __init__(self, invites: _Optional[_Iterable[_Union[Invite, _Mapping]]] = ...) -> None: ...

class RevokeInviteRequest(_message.Message):
    __slots__ = ("workspace_id", "invite_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    INVITE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    invite_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., invite_id: _Optional[str] = ...) -> None: ...

class RevokeInviteResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PendingInvite(_message.Message):
    __slots__ = ("workspace_id", "workspace_name", "workspace_slug", "role", "expires_at")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_NAME_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_SLUG_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    workspace_name: str
    workspace_slug: str
    role: Role
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, workspace_id: _Optional[str] = ..., workspace_name: _Optional[str] = ..., workspace_slug: _Optional[str] = ..., role: _Optional[_Union[Role, str]] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListMyInvitesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListMyInvitesResponse(_message.Message):
    __slots__ = ("invites",)
    INVITES_FIELD_NUMBER: _ClassVar[int]
    invites: _containers.RepeatedCompositeFieldContainer[PendingInvite]
    def __init__(self, invites: _Optional[_Iterable[_Union[PendingInvite, _Mapping]]] = ...) -> None: ...

class AcceptInviteRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class AcceptInviteResponse(_message.Message):
    __slots__ = ("workspace", "me")
    WORKSPACE_FIELD_NUMBER: _ClassVar[int]
    ME_FIELD_NUMBER: _ClassVar[int]
    workspace: Workspace
    me: Member
    def __init__(self, workspace: _Optional[_Union[Workspace, _Mapping]] = ..., me: _Optional[_Union[Member, _Mapping]] = ...) -> None: ...

class JoinWorkspaceRequest(_message.Message):
    __slots__ = ("invite_token",)
    INVITE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    invite_token: str
    def __init__(self, invite_token: _Optional[str] = ...) -> None: ...

class JoinWorkspaceResponse(_message.Message):
    __slots__ = ("workspace", "me")
    WORKSPACE_FIELD_NUMBER: _ClassVar[int]
    ME_FIELD_NUMBER: _ClassVar[int]
    workspace: Workspace
    me: Member
    def __init__(self, workspace: _Optional[_Union[Workspace, _Mapping]] = ..., me: _Optional[_Union[Member, _Mapping]] = ...) -> None: ...

class UpdateProfileRequest(_message.Message):
    __slots__ = ("workspace_id", "display_name", "title", "timezone", "avatar_file_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    TIMEZONE_FIELD_NUMBER: _ClassVar[int]
    AVATAR_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    display_name: str
    title: str
    timezone: str
    avatar_file_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., display_name: _Optional[str] = ..., title: _Optional[str] = ..., timezone: _Optional[str] = ..., avatar_file_id: _Optional[str] = ...) -> None: ...

class UpdateProfileResponse(_message.Message):
    __slots__ = ("me",)
    ME_FIELD_NUMBER: _ClassVar[int]
    me: Member
    def __init__(self, me: _Optional[_Union[Member, _Mapping]] = ...) -> None: ...

class ArmorModeSchedule(_message.Message):
    __slots__ = ("enabled", "start", "end", "days", "timezone", "allow_critical")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    START_FIELD_NUMBER: _ClassVar[int]
    END_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    TIMEZONE_FIELD_NUMBER: _ClassVar[int]
    ALLOW_CRITICAL_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    start: str
    end: str
    days: _containers.RepeatedScalarFieldContainer[int]
    timezone: str
    allow_critical: bool
    def __init__(self, enabled: bool = ..., start: _Optional[str] = ..., end: _Optional[str] = ..., days: _Optional[_Iterable[int]] = ..., timezone: _Optional[str] = ..., allow_critical: bool = ...) -> None: ...

class Preferences(_message.Message):
    __slots__ = ("notify_default", "dm_notify_default", "theme", "armor_mode_schedule", "email_digest", "desktop_sound", "push_on_mention_only", "topo", "custom_theme", "home", "digest_voice", "sounds", "timezone_from_device", "live_agent_stream", "sidebar")
    NOTIFY_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    DM_NOTIFY_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    THEME_FIELD_NUMBER: _ClassVar[int]
    ARMOR_MODE_SCHEDULE_FIELD_NUMBER: _ClassVar[int]
    EMAIL_DIGEST_FIELD_NUMBER: _ClassVar[int]
    DESKTOP_SOUND_FIELD_NUMBER: _ClassVar[int]
    PUSH_ON_MENTION_ONLY_FIELD_NUMBER: _ClassVar[int]
    TOPO_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_THEME_FIELD_NUMBER: _ClassVar[int]
    HOME_FIELD_NUMBER: _ClassVar[int]
    DIGEST_VOICE_FIELD_NUMBER: _ClassVar[int]
    SOUNDS_FIELD_NUMBER: _ClassVar[int]
    TIMEZONE_FROM_DEVICE_FIELD_NUMBER: _ClassVar[int]
    LIVE_AGENT_STREAM_FIELD_NUMBER: _ClassVar[int]
    SIDEBAR_FIELD_NUMBER: _ClassVar[int]
    notify_default: _channel_pb2.NotifyPref
    dm_notify_default: _channel_pb2.NotifyPref
    theme: str
    armor_mode_schedule: ArmorModeSchedule
    email_digest: bool
    desktop_sound: bool
    push_on_mention_only: bool
    topo: TopoPreferences
    custom_theme: Theme
    home: HomeLayout
    digest_voice: str
    sounds: SoundChoice
    timezone_from_device: bool
    live_agent_stream: bool
    sidebar: SidebarLayout
    def __init__(self, notify_default: _Optional[_Union[_channel_pb2.NotifyPref, str]] = ..., dm_notify_default: _Optional[_Union[_channel_pb2.NotifyPref, str]] = ..., theme: _Optional[str] = ..., armor_mode_schedule: _Optional[_Union[ArmorModeSchedule, _Mapping]] = ..., email_digest: bool = ..., desktop_sound: bool = ..., push_on_mention_only: bool = ..., topo: _Optional[_Union[TopoPreferences, _Mapping]] = ..., custom_theme: _Optional[_Union[Theme, _Mapping]] = ..., home: _Optional[_Union[HomeLayout, _Mapping]] = ..., digest_voice: _Optional[str] = ..., sounds: _Optional[_Union[SoundChoice, _Mapping]] = ..., timezone_from_device: bool = ..., live_agent_stream: bool = ..., sidebar: _Optional[_Union[SidebarLayout, _Mapping]] = ...) -> None: ...

class SidebarLayout(_message.Message):
    __slots__ = ("groups", "collapsed")
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    COLLAPSED_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[ChannelGroup]
    collapsed: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, groups: _Optional[_Iterable[_Union[ChannelGroup, _Mapping]]] = ..., collapsed: _Optional[_Iterable[str]] = ...) -> None: ...

class ChannelGroup(_message.Message):
    __slots__ = ("id", "name", "channel_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    channel_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., channel_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class SoundChoice(_message.Message):
    __slots__ = ("pack", "mention", "dm", "agent", "description")
    PACK_FIELD_NUMBER: _ClassVar[int]
    MENTION_FIELD_NUMBER: _ClassVar[int]
    DM_FIELD_NUMBER: _ClassVar[int]
    AGENT_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    pack: str
    mention: str
    dm: str
    agent: str
    description: str
    def __init__(self, pack: _Optional[str] = ..., mention: _Optional[str] = ..., dm: _Optional[str] = ..., agent: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class HomeLayout(_message.Message):
    __slots__ = ("order", "hidden", "description", "setup_hidden")
    ORDER_FIELD_NUMBER: _ClassVar[int]
    HIDDEN_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    SETUP_HIDDEN_FIELD_NUMBER: _ClassVar[int]
    order: _containers.RepeatedScalarFieldContainer[str]
    hidden: _containers.RepeatedScalarFieldContainer[str]
    description: str
    setup_hidden: bool
    def __init__(self, order: _Optional[_Iterable[str]] = ..., hidden: _Optional[_Iterable[str]] = ..., description: _Optional[str] = ..., setup_hidden: bool = ...) -> None: ...

class TopoPreferences(_message.Message):
    __slots__ = ("configured", "visible", "time_axis")
    CONFIGURED_FIELD_NUMBER: _ClassVar[int]
    VISIBLE_FIELD_NUMBER: _ClassVar[int]
    TIME_AXIS_FIELD_NUMBER: _ClassVar[int]
    configured: bool
    visible: _containers.RepeatedScalarFieldContainer[_topo_pb2.MarkType]
    time_axis: bool
    def __init__(self, configured: bool = ..., visible: _Optional[_Iterable[_Union[_topo_pb2.MarkType, str]]] = ..., time_axis: bool = ...) -> None: ...

class GetPreferencesRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetPreferencesResponse(_message.Message):
    __slots__ = ("preferences",)
    PREFERENCES_FIELD_NUMBER: _ClassVar[int]
    preferences: Preferences
    def __init__(self, preferences: _Optional[_Union[Preferences, _Mapping]] = ...) -> None: ...

class SetLiveAgentStreamRequest(_message.Message):
    __slots__ = ("workspace_id", "enabled")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    enabled: bool
    def __init__(self, workspace_id: _Optional[str] = ..., enabled: bool = ...) -> None: ...

class SetLiveAgentStreamResponse(_message.Message):
    __slots__ = ("preferences",)
    PREFERENCES_FIELD_NUMBER: _ClassVar[int]
    preferences: Preferences
    def __init__(self, preferences: _Optional[_Union[Preferences, _Mapping]] = ...) -> None: ...

class ThreadLiveStream(_message.Message):
    __slots__ = ("channel_id", "thread_root_id", "enabled")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    thread_root_id: str
    enabled: bool
    def __init__(self, channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., enabled: bool = ...) -> None: ...

class SetThreadLiveStreamRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "thread_root_id", "enabled")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    thread_root_id: str
    enabled: bool
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., enabled: bool = ...) -> None: ...

class SetThreadLiveStreamResponse(_message.Message):
    __slots__ = ("setting",)
    SETTING_FIELD_NUMBER: _ClassVar[int]
    setting: ThreadLiveStream
    def __init__(self, setting: _Optional[_Union[ThreadLiveStream, _Mapping]] = ...) -> None: ...

class GetThreadLiveStreamRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "thread_root_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    thread_root_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ...) -> None: ...

class GetThreadLiveStreamResponse(_message.Message):
    __slots__ = ("setting",)
    SETTING_FIELD_NUMBER: _ClassVar[int]
    setting: ThreadLiveStream
    def __init__(self, setting: _Optional[_Union[ThreadLiveStream, _Mapping]] = ...) -> None: ...

class UpdatePreferencesRequest(_message.Message):
    __slots__ = ("workspace_id", "preferences")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    PREFERENCES_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    preferences: Preferences
    def __init__(self, workspace_id: _Optional[str] = ..., preferences: _Optional[_Union[Preferences, _Mapping]] = ...) -> None: ...

class UpdatePreferencesResponse(_message.Message):
    __slots__ = ("preferences",)
    PREFERENCES_FIELD_NUMBER: _ClassVar[int]
    preferences: Preferences
    def __init__(self, preferences: _Optional[_Union[Preferences, _Mapping]] = ...) -> None: ...

class SetSidebarLayoutRequest(_message.Message):
    __slots__ = ("workspace_id", "sidebar")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SIDEBAR_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    sidebar: SidebarLayout
    def __init__(self, workspace_id: _Optional[str] = ..., sidebar: _Optional[_Union[SidebarLayout, _Mapping]] = ...) -> None: ...

class SetSidebarLayoutResponse(_message.Message):
    __slots__ = ("preferences",)
    PREFERENCES_FIELD_NUMBER: _ClassVar[int]
    preferences: Preferences
    def __init__(self, preferences: _Optional[_Union[Preferences, _Mapping]] = ...) -> None: ...

class WorkspaceChannelGroups(_message.Message):
    __slots__ = ("groups", "updated_by", "updated_at")
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    UPDATED_BY_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[ChannelGroup]
    updated_by: str
    updated_at: _timestamp_pb2.Timestamp
    def __init__(self, groups: _Optional[_Iterable[_Union[ChannelGroup, _Mapping]]] = ..., updated_by: _Optional[str] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetWorkspaceChannelGroupsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetWorkspaceChannelGroupsResponse(_message.Message):
    __slots__ = ("groups",)
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    groups: WorkspaceChannelGroups
    def __init__(self, groups: _Optional[_Union[WorkspaceChannelGroups, _Mapping]] = ...) -> None: ...

class SetWorkspaceChannelGroupsRequest(_message.Message):
    __slots__ = ("workspace_id", "groups")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    groups: _containers.RepeatedCompositeFieldContainer[ChannelGroup]
    def __init__(self, workspace_id: _Optional[str] = ..., groups: _Optional[_Iterable[_Union[ChannelGroup, _Mapping]]] = ...) -> None: ...

class SetWorkspaceChannelGroupsResponse(_message.Message):
    __slots__ = ("groups",)
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    groups: WorkspaceChannelGroups
    def __init__(self, groups: _Optional[_Union[WorkspaceChannelGroups, _Mapping]] = ...) -> None: ...

class CustomEmoji(_message.Message):
    __slots__ = ("id", "workspace_id", "name", "file_id", "created_by", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    name: str
    file_id: str
    created_by: str
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., file_id: _Optional[str] = ..., created_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListEmojiRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListEmojiResponse(_message.Message):
    __slots__ = ("emoji", "hash")
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    HASH_FIELD_NUMBER: _ClassVar[int]
    emoji: _containers.RepeatedCompositeFieldContainer[CustomEmoji]
    hash: str
    def __init__(self, emoji: _Optional[_Iterable[_Union[CustomEmoji, _Mapping]]] = ..., hash: _Optional[str] = ...) -> None: ...

class CreateEmojiRequest(_message.Message):
    __slots__ = ("workspace_id", "name", "file_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    name: str
    file_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., file_id: _Optional[str] = ...) -> None: ...

class CreateEmojiResponse(_message.Message):
    __slots__ = ("emoji",)
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    emoji: CustomEmoji
    def __init__(self, emoji: _Optional[_Union[CustomEmoji, _Mapping]] = ...) -> None: ...

class DeleteEmojiRequest(_message.Message):
    __slots__ = ("emoji_id",)
    EMOJI_ID_FIELD_NUMBER: _ClassVar[int]
    emoji_id: str
    def __init__(self, emoji_id: _Optional[str] = ...) -> None: ...

class DeleteEmojiResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UserGroup(_message.Message):
    __slots__ = ("id", "workspace_id", "handle", "name", "description", "member_ids", "created_by", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    MEMBER_IDS_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    handle: str
    name: str
    description: str
    member_ids: _containers.RepeatedScalarFieldContainer[str]
    created_by: str
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., handle: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., member_ids: _Optional[_Iterable[str]] = ..., created_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListUserGroupsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListUserGroupsResponse(_message.Message):
    __slots__ = ("groups",)
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[UserGroup]
    def __init__(self, groups: _Optional[_Iterable[_Union[UserGroup, _Mapping]]] = ...) -> None: ...

class CreateUserGroupRequest(_message.Message):
    __slots__ = ("workspace_id", "handle", "name", "description", "member_ids")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    HANDLE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    MEMBER_IDS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    handle: str
    name: str
    description: str
    member_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, workspace_id: _Optional[str] = ..., handle: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., member_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class CreateUserGroupResponse(_message.Message):
    __slots__ = ("group",)
    GROUP_FIELD_NUMBER: _ClassVar[int]
    group: UserGroup
    def __init__(self, group: _Optional[_Union[UserGroup, _Mapping]] = ...) -> None: ...

class UpdateUserGroupMembersRequest(_message.Message):
    __slots__ = ("group_id", "member_ids")
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    MEMBER_IDS_FIELD_NUMBER: _ClassVar[int]
    group_id: str
    member_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, group_id: _Optional[str] = ..., member_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class UpdateUserGroupMembersResponse(_message.Message):
    __slots__ = ("group",)
    GROUP_FIELD_NUMBER: _ClassVar[int]
    group: UserGroup
    def __init__(self, group: _Optional[_Union[UserGroup, _Mapping]] = ...) -> None: ...

class DeleteUserGroupRequest(_message.Message):
    __slots__ = ("group_id",)
    GROUP_ID_FIELD_NUMBER: _ClassVar[int]
    group_id: str
    def __init__(self, group_id: _Optional[str] = ...) -> None: ...

class DeleteUserGroupResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ChannelBookmark(_message.Message):
    __slots__ = ("id", "channel_id", "title", "url", "emoji", "created_by", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    channel_id: str
    title: str
    url: str
    emoji: str
    created_by: str
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., url: _Optional[str] = ..., emoji: _Optional[str] = ..., created_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListBookmarksRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class ListBookmarksResponse(_message.Message):
    __slots__ = ("bookmarks",)
    BOOKMARKS_FIELD_NUMBER: _ClassVar[int]
    bookmarks: _containers.RepeatedCompositeFieldContainer[ChannelBookmark]
    def __init__(self, bookmarks: _Optional[_Iterable[_Union[ChannelBookmark, _Mapping]]] = ...) -> None: ...

class AddBookmarkRequest(_message.Message):
    __slots__ = ("channel_id", "title", "url", "emoji")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    title: str
    url: str
    emoji: str
    def __init__(self, channel_id: _Optional[str] = ..., title: _Optional[str] = ..., url: _Optional[str] = ..., emoji: _Optional[str] = ...) -> None: ...

class AddBookmarkResponse(_message.Message):
    __slots__ = ("bookmark",)
    BOOKMARK_FIELD_NUMBER: _ClassVar[int]
    bookmark: ChannelBookmark
    def __init__(self, bookmark: _Optional[_Union[ChannelBookmark, _Mapping]] = ...) -> None: ...

class RemoveBookmarkRequest(_message.Message):
    __slots__ = ("bookmark_id",)
    BOOKMARK_ID_FIELD_NUMBER: _ClassVar[int]
    bookmark_id: str
    def __init__(self, bookmark_id: _Optional[str] = ...) -> None: ...

class RemoveBookmarkResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class Draft(_message.Message):
    __slots__ = ("channel_id", "thread_root_id", "rich_text", "text", "file_ids", "updated_at", "mentioned_agent_ids", "preparation_id", "preparation_state", "preparation_expires_at", "offered_agent_id", "offered_agent_user_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    RICH_TEXT_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    MENTIONED_AGENT_IDS_FIELD_NUMBER: _ClassVar[int]
    PREPARATION_ID_FIELD_NUMBER: _ClassVar[int]
    PREPARATION_STATE_FIELD_NUMBER: _ClassVar[int]
    PREPARATION_EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    OFFERED_AGENT_ID_FIELD_NUMBER: _ClassVar[int]
    OFFERED_AGENT_USER_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    thread_root_id: str
    rich_text: _richtext_pb2.RichText
    text: str
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    updated_at: _timestamp_pb2.Timestamp
    mentioned_agent_ids: _containers.RepeatedScalarFieldContainer[str]
    preparation_id: str
    preparation_state: PreparationState
    preparation_expires_at: _timestamp_pb2.Timestamp
    offered_agent_id: str
    offered_agent_user_id: str
    def __init__(self, channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., rich_text: _Optional[_Union[_richtext_pb2.RichText, _Mapping]] = ..., text: _Optional[str] = ..., file_ids: _Optional[_Iterable[str]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., mentioned_agent_ids: _Optional[_Iterable[str]] = ..., preparation_id: _Optional[str] = ..., preparation_state: _Optional[_Union[PreparationState, str]] = ..., preparation_expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., offered_agent_id: _Optional[str] = ..., offered_agent_user_id: _Optional[str] = ...) -> None: ...

class GetDraftRequest(_message.Message):
    __slots__ = ("channel_id", "thread_root_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    thread_root_id: str
    def __init__(self, channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ...) -> None: ...

class GetDraftResponse(_message.Message):
    __slots__ = ("draft",)
    DRAFT_FIELD_NUMBER: _ClassVar[int]
    draft: Draft
    def __init__(self, draft: _Optional[_Union[Draft, _Mapping]] = ...) -> None: ...

class PutDraftRequest(_message.Message):
    __slots__ = ("draft",)
    DRAFT_FIELD_NUMBER: _ClassVar[int]
    draft: Draft
    def __init__(self, draft: _Optional[_Union[Draft, _Mapping]] = ...) -> None: ...

class PutDraftResponse(_message.Message):
    __slots__ = ("draft",)
    DRAFT_FIELD_NUMBER: _ClassVar[int]
    draft: Draft
    def __init__(self, draft: _Optional[_Union[Draft, _Mapping]] = ...) -> None: ...

class DeleteDraftRequest(_message.Message):
    __slots__ = ("channel_id", "thread_root_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    thread_root_id: str
    def __init__(self, channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ...) -> None: ...

class DeleteDraftResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListDraftsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListDraftsResponse(_message.Message):
    __slots__ = ("drafts",)
    DRAFTS_FIELD_NUMBER: _ClassVar[int]
    drafts: _containers.RepeatedCompositeFieldContainer[Draft]
    def __init__(self, drafts: _Optional[_Iterable[_Union[Draft, _Mapping]]] = ...) -> None: ...

class ScheduledMessage(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "thread_root_id", "text", "rich_text", "file_ids", "send_at", "created_at", "sent_at", "sent_message_id", "error", "quiet_for_seconds", "no_later_than", "wait_for_user_ids", "unless_replied_to_message_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    RICH_TEXT_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    SEND_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    SENT_AT_FIELD_NUMBER: _ClassVar[int]
    SENT_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    QUIET_FOR_SECONDS_FIELD_NUMBER: _ClassVar[int]
    NO_LATER_THAN_FIELD_NUMBER: _ClassVar[int]
    WAIT_FOR_USER_IDS_FIELD_NUMBER: _ClassVar[int]
    UNLESS_REPLIED_TO_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    thread_root_id: str
    text: str
    rich_text: _richtext_pb2.RichText
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    send_at: _timestamp_pb2.Timestamp
    created_at: _timestamp_pb2.Timestamp
    sent_at: _timestamp_pb2.Timestamp
    sent_message_id: str
    error: str
    quiet_for_seconds: int
    no_later_than: _timestamp_pb2.Timestamp
    wait_for_user_ids: _containers.RepeatedScalarFieldContainer[str]
    unless_replied_to_message_id: str
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., text: _Optional[str] = ..., rich_text: _Optional[_Union[_richtext_pb2.RichText, _Mapping]] = ..., file_ids: _Optional[_Iterable[str]] = ..., send_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., sent_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., sent_message_id: _Optional[str] = ..., error: _Optional[str] = ..., quiet_for_seconds: _Optional[int] = ..., no_later_than: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., wait_for_user_ids: _Optional[_Iterable[str]] = ..., unless_replied_to_message_id: _Optional[str] = ...) -> None: ...

class ScheduleMessageRequest(_message.Message):
    __slots__ = ("channel_id", "thread_root_id", "text", "rich_text", "file_ids", "send_at", "quiet_for_seconds", "no_later_than", "wait_for_user_ids", "unless_replied_to_message_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    RICH_TEXT_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    SEND_AT_FIELD_NUMBER: _ClassVar[int]
    QUIET_FOR_SECONDS_FIELD_NUMBER: _ClassVar[int]
    NO_LATER_THAN_FIELD_NUMBER: _ClassVar[int]
    WAIT_FOR_USER_IDS_FIELD_NUMBER: _ClassVar[int]
    UNLESS_REPLIED_TO_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    thread_root_id: str
    text: str
    rich_text: _richtext_pb2.RichText
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    send_at: _timestamp_pb2.Timestamp
    quiet_for_seconds: int
    no_later_than: _timestamp_pb2.Timestamp
    wait_for_user_ids: _containers.RepeatedScalarFieldContainer[str]
    unless_replied_to_message_id: str
    def __init__(self, channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., text: _Optional[str] = ..., rich_text: _Optional[_Union[_richtext_pb2.RichText, _Mapping]] = ..., file_ids: _Optional[_Iterable[str]] = ..., send_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., quiet_for_seconds: _Optional[int] = ..., no_later_than: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., wait_for_user_ids: _Optional[_Iterable[str]] = ..., unless_replied_to_message_id: _Optional[str] = ...) -> None: ...

class ScheduleMessageResponse(_message.Message):
    __slots__ = ("scheduled",)
    SCHEDULED_FIELD_NUMBER: _ClassVar[int]
    scheduled: ScheduledMessage
    def __init__(self, scheduled: _Optional[_Union[ScheduledMessage, _Mapping]] = ...) -> None: ...

class ListScheduledRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListScheduledResponse(_message.Message):
    __slots__ = ("scheduled",)
    SCHEDULED_FIELD_NUMBER: _ClassVar[int]
    scheduled: _containers.RepeatedCompositeFieldContainer[ScheduledMessage]
    def __init__(self, scheduled: _Optional[_Iterable[_Union[ScheduledMessage, _Mapping]]] = ...) -> None: ...

class CancelScheduledRequest(_message.Message):
    __slots__ = ("scheduled_id",)
    SCHEDULED_ID_FIELD_NUMBER: _ClassVar[int]
    scheduled_id: str
    def __init__(self, scheduled_id: _Optional[str] = ...) -> None: ...

class CancelScheduledResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class Agenture(_message.Message):
    __slots__ = ("workspace_id", "slug", "name", "description", "agent_active", "active_runs", "industry", "price_cents", "stage_done", "stage_total", "stage_title", "icon_url", "brand_primary", "family_id", "family_size")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    AGENT_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_RUNS_FIELD_NUMBER: _ClassVar[int]
    INDUSTRY_FIELD_NUMBER: _ClassVar[int]
    PRICE_CENTS_FIELD_NUMBER: _ClassVar[int]
    STAGE_DONE_FIELD_NUMBER: _ClassVar[int]
    STAGE_TOTAL_FIELD_NUMBER: _ClassVar[int]
    STAGE_TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_URL_FIELD_NUMBER: _ClassVar[int]
    BRAND_PRIMARY_FIELD_NUMBER: _ClassVar[int]
    FAMILY_ID_FIELD_NUMBER: _ClassVar[int]
    FAMILY_SIZE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    name: str
    description: str
    agent_active: bool
    active_runs: int
    industry: str
    price_cents: int
    stage_done: int
    stage_total: int
    stage_title: str
    icon_url: str
    brand_primary: str
    family_id: str
    family_size: int
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., agent_active: bool = ..., active_runs: _Optional[int] = ..., industry: _Optional[str] = ..., price_cents: _Optional[int] = ..., stage_done: _Optional[int] = ..., stage_total: _Optional[int] = ..., stage_title: _Optional[str] = ..., icon_url: _Optional[str] = ..., brand_primary: _Optional[str] = ..., family_id: _Optional[str] = ..., family_size: _Optional[int] = ...) -> None: ...

class ListAgenturesRequest(_message.Message):
    __slots__ = ("cursor", "limit")
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    cursor: str
    limit: int
    def __init__(self, cursor: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListAgenturesResponse(_message.Message):
    __slots__ = ("agentures", "next_cursor", "total")
    AGENTURES_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    agentures: _containers.RepeatedCompositeFieldContainer[Agenture]
    next_cursor: str
    total: int
    def __init__(self, agentures: _Optional[_Iterable[_Union[Agenture, _Mapping]]] = ..., next_cursor: _Optional[str] = ..., total: _Optional[int] = ...) -> None: ...

class AgentActivityRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AgentActivityResponse(_message.Message):
    __slots__ = ("workspace_ids", "agentures")
    WORKSPACE_IDS_FIELD_NUMBER: _ClassVar[int]
    AGENTURES_FIELD_NUMBER: _ClassVar[int]
    workspace_ids: _containers.RepeatedScalarFieldContainer[str]
    agentures: _containers.RepeatedCompositeFieldContainer[Agenture]
    def __init__(self, workspace_ids: _Optional[_Iterable[str]] = ..., agentures: _Optional[_Iterable[_Union[Agenture, _Mapping]]] = ...) -> None: ...

class AgentureWork(_message.Message):
    __slots__ = ("title", "summary", "asked_at", "delivered_at")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    ASKED_AT_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_AT_FIELD_NUMBER: _ClassVar[int]
    title: str
    summary: str
    asked_at: _timestamp_pb2.Timestamp
    delivered_at: _timestamp_pb2.Timestamp
    def __init__(self, title: _Optional[str] = ..., summary: _Optional[str] = ..., asked_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., delivered_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class AgentureDetail(_message.Message):
    __slots__ = ("workspace_id", "slug", "name", "description", "industry", "buyer", "agent_minutes", "price_cents", "available", "work", "overview", "service", "environment_slug")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    INDUSTRY_FIELD_NUMBER: _ClassVar[int]
    BUYER_FIELD_NUMBER: _ClassVar[int]
    AGENT_MINUTES_FIELD_NUMBER: _ClassVar[int]
    PRICE_CENTS_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    WORK_FIELD_NUMBER: _ClassVar[int]
    OVERVIEW_FIELD_NUMBER: _ClassVar[int]
    SERVICE_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENT_SLUG_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    name: str
    description: str
    industry: str
    buyer: str
    agent_minutes: int
    price_cents: int
    available: bool
    work: _containers.RepeatedCompositeFieldContainer[AgentureWork]
    overview: str
    service: bool
    environment_slug: str
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., industry: _Optional[str] = ..., buyer: _Optional[str] = ..., agent_minutes: _Optional[int] = ..., price_cents: _Optional[int] = ..., available: bool = ..., work: _Optional[_Iterable[_Union[AgentureWork, _Mapping]]] = ..., overview: _Optional[str] = ..., service: bool = ..., environment_slug: _Optional[str] = ...) -> None: ...

class GetAgentureRequest(_message.Message):
    __slots__ = ("slug",)
    SLUG_FIELD_NUMBER: _ClassVar[int]
    slug: str
    def __init__(self, slug: _Optional[str] = ...) -> None: ...

class GetAgentureResponse(_message.Message):
    __slots__ = ("agenture",)
    AGENTURE_FIELD_NUMBER: _ClassVar[int]
    agenture: AgentureDetail
    def __init__(self, agenture: _Optional[_Union[AgentureDetail, _Mapping]] = ...) -> None: ...

class ClaimAgentureRequest(_message.Message):
    __slots__ = ("workspace_id", "slug")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    SLUG_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    slug: str
    def __init__(self, workspace_id: _Optional[str] = ..., slug: _Optional[str] = ...) -> None: ...

class ClaimAgentureResponse(_message.Message):
    __slots__ = ("workspace",)
    WORKSPACE_FIELD_NUMBER: _ClassVar[int]
    workspace: Workspace
    def __init__(self, workspace: _Optional[_Union[Workspace, _Mapping]] = ...) -> None: ...

class GenerateThemeRequest(_message.Message):
    __slots__ = ("workspace_id", "description")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    description: str
    def __init__(self, workspace_id: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class GenerateThemeResponse(_message.Message):
    __slots__ = ("theme",)
    THEME_FIELD_NUMBER: _ClassVar[int]
    theme: Theme
    def __init__(self, theme: _Optional[_Union[Theme, _Mapping]] = ...) -> None: ...

class SetWorkspaceThemeRequest(_message.Message):
    __slots__ = ("workspace_id", "theme")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    THEME_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    theme: Theme
    def __init__(self, workspace_id: _Optional[str] = ..., theme: _Optional[_Union[Theme, _Mapping]] = ...) -> None: ...

class SetWorkspaceThemeResponse(_message.Message):
    __slots__ = ("workspace",)
    WORKSPACE_FIELD_NUMBER: _ClassVar[int]
    workspace: Workspace
    def __init__(self, workspace: _Optional[_Union[Workspace, _Mapping]] = ...) -> None: ...

class SetNeuralInvolvementRequest(_message.Message):
    __slots__ = ("workspace_id", "level")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    level: int
    def __init__(self, workspace_id: _Optional[str] = ..., level: _Optional[int] = ...) -> None: ...

class SetNeuralInvolvementResponse(_message.Message):
    __slots__ = ("workspace",)
    WORKSPACE_FIELD_NUMBER: _ClassVar[int]
    workspace: Workspace
    def __init__(self, workspace: _Optional[_Union[Workspace, _Mapping]] = ...) -> None: ...

class StartProductTrialRequest(_message.Message):
    __slots__ = ("workspace_id", "addon")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ADDON_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    addon: str
    def __init__(self, workspace_id: _Optional[str] = ..., addon: _Optional[str] = ...) -> None: ...

class StartProductTrialResponse(_message.Message):
    __slots__ = ("trial",)
    TRIAL_FIELD_NUMBER: _ClassVar[int]
    trial: ProductTrial
    def __init__(self, trial: _Optional[_Union[ProductTrial, _Mapping]] = ...) -> None: ...

class GenerateArtRequest(_message.Message):
    __slots__ = ("workspace_id", "kind", "description")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    kind: ArtKind
    description: str
    def __init__(self, workspace_id: _Optional[str] = ..., kind: _Optional[_Union[ArtKind, str]] = ..., description: _Optional[str] = ...) -> None: ...

class GenerateArtResponse(_message.Message):
    __slots__ = ("file_id", "svg")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    SVG_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    svg: str
    def __init__(self, file_id: _Optional[str] = ..., svg: _Optional[str] = ...) -> None: ...

class GenerateImageRequest(_message.Message):
    __slots__ = ("workspace_id", "task", "prompt", "negative_prompt", "width", "height", "image", "mask", "seed")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TASK_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    NEGATIVE_PROMPT_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    MASK_FIELD_NUMBER: _ClassVar[int]
    SEED_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    task: ImageTask
    prompt: str
    negative_prompt: str
    width: int
    height: int
    image: bytes
    mask: bytes
    seed: int
    def __init__(self, workspace_id: _Optional[str] = ..., task: _Optional[_Union[ImageTask, str]] = ..., prompt: _Optional[str] = ..., negative_prompt: _Optional[str] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., image: _Optional[bytes] = ..., mask: _Optional[bytes] = ..., seed: _Optional[int] = ...) -> None: ...

class GenerateImageResponse(_message.Message):
    __slots__ = ("file_id", "png", "width", "height")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    PNG_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    png: bytes
    width: int
    height: int
    def __init__(self, file_id: _Optional[str] = ..., png: _Optional[bytes] = ..., width: _Optional[int] = ..., height: _Optional[int] = ...) -> None: ...

class SetWorkspaceIconRequest(_message.Message):
    __slots__ = ("workspace_id", "file_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    file_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., file_id: _Optional[str] = ...) -> None: ...

class SetWorkspaceIconResponse(_message.Message):
    __slots__ = ("workspace",)
    WORKSPACE_FIELD_NUMBER: _ClassVar[int]
    workspace: Workspace
    def __init__(self, workspace: _Optional[_Union[Workspace, _Mapping]] = ...) -> None: ...

class DescribeHomeLayoutRequest(_message.Message):
    __slots__ = ("workspace_id", "description")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    description: str
    def __init__(self, workspace_id: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class DescribeHomeLayoutResponse(_message.Message):
    __slots__ = ("home",)
    HOME_FIELD_NUMBER: _ClassVar[int]
    home: HomeLayout
    def __init__(self, home: _Optional[_Union[HomeLayout, _Mapping]] = ...) -> None: ...

class RewriteTextRequest(_message.Message):
    __slots__ = ("workspace_id", "text", "instruction")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    INSTRUCTION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    text: str
    instruction: str
    def __init__(self, workspace_id: _Optional[str] = ..., text: _Optional[str] = ..., instruction: _Optional[str] = ...) -> None: ...

class RewriteTextResponse(_message.Message):
    __slots__ = ("text",)
    TEXT_FIELD_NUMBER: _ClassVar[int]
    text: str
    def __init__(self, text: _Optional[str] = ...) -> None: ...

class DescribeSoundPackRequest(_message.Message):
    __slots__ = ("workspace_id", "description")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    description: str
    def __init__(self, workspace_id: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class DescribeSoundPackResponse(_message.Message):
    __slots__ = ("sounds",)
    SOUNDS_FIELD_NUMBER: _ClassVar[int]
    sounds: SoundChoice
    def __init__(self, sounds: _Optional[_Union[SoundChoice, _Mapping]] = ...) -> None: ...

class SoundPack(_message.Message):
    __slots__ = ("id", "name", "description", "sound_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    SOUND_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    description: str
    sound_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., sound_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ListSoundPacksRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListSoundPacksResponse(_message.Message):
    __slots__ = ("packs",)
    PACKS_FIELD_NUMBER: _ClassVar[int]
    packs: _containers.RepeatedCompositeFieldContainer[SoundPack]
    def __init__(self, packs: _Optional[_Iterable[_Union[SoundPack, _Mapping]]] = ...) -> None: ...

class ModelNotice(_message.Message):
    __slots__ = ("model", "title", "body", "introduced_at")
    MODEL_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    INTRODUCED_AT_FIELD_NUMBER: _ClassVar[int]
    model: str
    title: str
    body: str
    introduced_at: _timestamp_pb2.Timestamp
    def __init__(self, model: _Optional[str] = ..., title: _Optional[str] = ..., body: _Optional[str] = ..., introduced_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetModelNoticeRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetModelNoticeResponse(_message.Message):
    __slots__ = ("notice", "can_decide", "training_allowed")
    NOTICE_FIELD_NUMBER: _ClassVar[int]
    CAN_DECIDE_FIELD_NUMBER: _ClassVar[int]
    TRAINING_ALLOWED_FIELD_NUMBER: _ClassVar[int]
    notice: ModelNotice
    can_decide: bool
    training_allowed: bool
    def __init__(self, notice: _Optional[_Union[ModelNotice, _Mapping]] = ..., can_decide: bool = ..., training_allowed: bool = ...) -> None: ...

class DismissModelNoticeRequest(_message.Message):
    __slots__ = ("workspace_id", "model")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    model: str
    def __init__(self, workspace_id: _Optional[str] = ..., model: _Optional[str] = ...) -> None: ...

class DismissModelNoticeResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetTrainingConsentRequest(_message.Message):
    __slots__ = ("workspace_id", "allow", "model")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ALLOW_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    allow: bool
    model: str
    def __init__(self, workspace_id: _Optional[str] = ..., allow: bool = ..., model: _Optional[str] = ...) -> None: ...

class SetTrainingConsentResponse(_message.Message):
    __slots__ = ("training_allowed",)
    TRAINING_ALLOWED_FIELD_NUMBER: _ClassVar[int]
    training_allowed: bool
    def __init__(self, training_allowed: bool = ...) -> None: ...
