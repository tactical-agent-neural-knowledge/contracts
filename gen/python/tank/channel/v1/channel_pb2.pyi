from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ChannelType(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHANNEL_TYPE_UNSPECIFIED: _ClassVar[ChannelType]
    CHANNEL_TYPE_PUBLIC: _ClassVar[ChannelType]
    CHANNEL_TYPE_PRIVATE: _ClassVar[ChannelType]
    CHANNEL_TYPE_DM: _ClassVar[ChannelType]
    CHANNEL_TYPE_MPDM: _ClassVar[ChannelType]
    CHANNEL_TYPE_MONITOR: _ClassVar[ChannelType]

class ChannelView(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CHANNEL_VIEW_UNSPECIFIED: _ClassVar[ChannelView]
    CHANNEL_VIEW_BUILDER: _ClassVar[ChannelView]
    CHANNEL_VIEW_SIMPLE: _ClassVar[ChannelView]

class NotifyPref(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    NOTIFY_PREF_UNSPECIFIED: _ClassVar[NotifyPref]
    NOTIFY_PREF_ALL: _ClassVar[NotifyPref]
    NOTIFY_PREF_MENTIONS: _ClassVar[NotifyPref]
    NOTIFY_PREF_NOTHING: _ClassVar[NotifyPref]

class MuteScope(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MUTE_SCOPE_UNSPECIFIED: _ClassVar[MuteScope]
    MUTE_SCOPE_AGENTS: _ClassVar[MuteScope]
    MUTE_SCOPE_PEOPLE: _ClassVar[MuteScope]
    MUTE_SCOPE_ALL: _ClassVar[MuteScope]
CHANNEL_TYPE_UNSPECIFIED: ChannelType
CHANNEL_TYPE_PUBLIC: ChannelType
CHANNEL_TYPE_PRIVATE: ChannelType
CHANNEL_TYPE_DM: ChannelType
CHANNEL_TYPE_MPDM: ChannelType
CHANNEL_TYPE_MONITOR: ChannelType
CHANNEL_VIEW_UNSPECIFIED: ChannelView
CHANNEL_VIEW_BUILDER: ChannelView
CHANNEL_VIEW_SIMPLE: ChannelView
NOTIFY_PREF_UNSPECIFIED: NotifyPref
NOTIFY_PREF_ALL: NotifyPref
NOTIFY_PREF_MENTIONS: NotifyPref
NOTIFY_PREF_NOTHING: NotifyPref
MUTE_SCOPE_UNSPECIFIED: MuteScope
MUTE_SCOPE_AGENTS: MuteScope
MUTE_SCOPE_PEOPLE: MuteScope
MUTE_SCOPE_ALL: MuteScope

class TreadGoal(_message.Message):
    __slots__ = ("goal", "assignee_ids", "pipeline_status", "updated_at", "updated_by")
    GOAL_FIELD_NUMBER: _ClassVar[int]
    ASSIGNEE_IDS_FIELD_NUMBER: _ClassVar[int]
    PIPELINE_STATUS_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_BY_FIELD_NUMBER: _ClassVar[int]
    goal: str
    assignee_ids: _containers.RepeatedScalarFieldContainer[str]
    pipeline_status: str
    updated_at: _timestamp_pb2.Timestamp
    updated_by: str
    def __init__(self, goal: _Optional[str] = ..., assignee_ids: _Optional[_Iterable[str]] = ..., pipeline_status: _Optional[str] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_by: _Optional[str] = ...) -> None: ...

class Channel(_message.Message):
    __slots__ = ("id", "workspace_id", "type", "name", "topic", "purpose", "last_seq", "member_count", "last_message_at", "archived_at", "created_at", "goal", "member_ids", "joined", "icon_file_id", "read_receipts", "system", "default_view", "neural_involvement_override", "neural_involvement")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TOPIC_FIELD_NUMBER: _ClassVar[int]
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    LAST_SEQ_FIELD_NUMBER: _ClassVar[int]
    MEMBER_COUNT_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_AT_FIELD_NUMBER: _ClassVar[int]
    ARCHIVED_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    GOAL_FIELD_NUMBER: _ClassVar[int]
    MEMBER_IDS_FIELD_NUMBER: _ClassVar[int]
    JOINED_FIELD_NUMBER: _ClassVar[int]
    ICON_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    READ_RECEIPTS_FIELD_NUMBER: _ClassVar[int]
    SYSTEM_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_VIEW_FIELD_NUMBER: _ClassVar[int]
    NEURAL_INVOLVEMENT_OVERRIDE_FIELD_NUMBER: _ClassVar[int]
    NEURAL_INVOLVEMENT_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    type: ChannelType
    name: str
    topic: str
    purpose: str
    last_seq: int
    member_count: int
    last_message_at: _timestamp_pb2.Timestamp
    archived_at: _timestamp_pb2.Timestamp
    created_at: _timestamp_pb2.Timestamp
    goal: TreadGoal
    member_ids: _containers.RepeatedScalarFieldContainer[str]
    joined: bool
    icon_file_id: str
    read_receipts: bool
    system: str
    default_view: ChannelView
    neural_involvement_override: int
    neural_involvement: int
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., type: _Optional[_Union[ChannelType, str]] = ..., name: _Optional[str] = ..., topic: _Optional[str] = ..., purpose: _Optional[str] = ..., last_seq: _Optional[int] = ..., member_count: _Optional[int] = ..., last_message_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., archived_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., goal: _Optional[_Union[TreadGoal, _Mapping]] = ..., member_ids: _Optional[_Iterable[str]] = ..., joined: bool = ..., icon_file_id: _Optional[str] = ..., read_receipts: bool = ..., system: _Optional[str] = ..., default_view: _Optional[_Union[ChannelView, str]] = ..., neural_involvement_override: _Optional[int] = ..., neural_involvement: _Optional[int] = ...) -> None: ...

class ThreadReadState(_message.Message):
    __slots__ = ("thread_root_id", "last_read_thread_seq")
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    LAST_READ_THREAD_SEQ_FIELD_NUMBER: _ClassVar[int]
    thread_root_id: str
    last_read_thread_seq: int
    def __init__(self, thread_root_id: _Optional[str] = ..., last_read_thread_seq: _Optional[int] = ...) -> None: ...

class ChannelReadState(_message.Message):
    __slots__ = ("channel_id", "last_read_seq", "mention_count", "muted", "starred", "notify_pref", "unread_count", "view", "mute")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    LAST_READ_SEQ_FIELD_NUMBER: _ClassVar[int]
    MENTION_COUNT_FIELD_NUMBER: _ClassVar[int]
    MUTED_FIELD_NUMBER: _ClassVar[int]
    STARRED_FIELD_NUMBER: _ClassVar[int]
    NOTIFY_PREF_FIELD_NUMBER: _ClassVar[int]
    UNREAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    VIEW_FIELD_NUMBER: _ClassVar[int]
    MUTE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    last_read_seq: int
    mention_count: int
    muted: bool
    starred: bool
    notify_pref: NotifyPref
    unread_count: int
    view: ChannelView
    mute: MuteScope
    def __init__(self, channel_id: _Optional[str] = ..., last_read_seq: _Optional[int] = ..., mention_count: _Optional[int] = ..., muted: bool = ..., starred: bool = ..., notify_pref: _Optional[_Union[NotifyPref, str]] = ..., unread_count: _Optional[int] = ..., view: _Optional[_Union[ChannelView, str]] = ..., mute: _Optional[_Union[MuteScope, str]] = ...) -> None: ...

class CreateChannelRequest(_message.Message):
    __slots__ = ("workspace_id", "type", "name", "purpose", "member_ids")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    MEMBER_IDS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    type: ChannelType
    name: str
    purpose: str
    member_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, workspace_id: _Optional[str] = ..., type: _Optional[_Union[ChannelType, str]] = ..., name: _Optional[str] = ..., purpose: _Optional[str] = ..., member_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class CreateChannelResponse(_message.Message):
    __slots__ = ("channel",)
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    channel: Channel
    def __init__(self, channel: _Optional[_Union[Channel, _Mapping]] = ...) -> None: ...

class ListChannelsRequest(_message.Message):
    __slots__ = ("workspace_id", "include_unjoined_public", "cursor", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_UNJOINED_PUBLIC_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    include_unjoined_public: bool
    cursor: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., include_unjoined_public: bool = ..., cursor: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListChannelsResponse(_message.Message):
    __slots__ = ("channels", "next_cursor")
    CHANNELS_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    channels: _containers.RepeatedCompositeFieldContainer[Channel]
    next_cursor: str
    def __init__(self, channels: _Optional[_Iterable[_Union[Channel, _Mapping]]] = ..., next_cursor: _Optional[str] = ...) -> None: ...

class GetChannelRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class GetChannelResponse(_message.Message):
    __slots__ = ("channel", "read_state")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    READ_STATE_FIELD_NUMBER: _ClassVar[int]
    channel: Channel
    read_state: ChannelReadState
    def __init__(self, channel: _Optional[_Union[Channel, _Mapping]] = ..., read_state: _Optional[_Union[ChannelReadState, _Mapping]] = ...) -> None: ...

class JoinChannelRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class JoinChannelResponse(_message.Message):
    __slots__ = ("channel",)
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    channel: Channel
    def __init__(self, channel: _Optional[_Union[Channel, _Mapping]] = ...) -> None: ...

class LeaveChannelRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class LeaveChannelResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class InviteToChannelRequest(_message.Message):
    __slots__ = ("channel_id", "member_ids")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    MEMBER_IDS_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    member_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, channel_id: _Optional[str] = ..., member_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class InviteToChannelResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetGoalRequest(_message.Message):
    __slots__ = ("channel_id", "goal")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    GOAL_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    goal: TreadGoal
    def __init__(self, channel_id: _Optional[str] = ..., goal: _Optional[_Union[TreadGoal, _Mapping]] = ...) -> None: ...

class SetGoalResponse(_message.Message):
    __slots__ = ("channel",)
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    channel: Channel
    def __init__(self, channel: _Optional[_Union[Channel, _Mapping]] = ...) -> None: ...

class SetChannelIconRequest(_message.Message):
    __slots__ = ("channel_id", "file_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    file_id: str
    def __init__(self, channel_id: _Optional[str] = ..., file_id: _Optional[str] = ...) -> None: ...

class SetChannelIconResponse(_message.Message):
    __slots__ = ("channel",)
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    channel: Channel
    def __init__(self, channel: _Optional[_Union[Channel, _Mapping]] = ...) -> None: ...

class TreadPlan(_message.Message):
    __slots__ = ("name", "purpose", "goal", "pins", "radar", "radar_metrics", "description")
    NAME_FIELD_NUMBER: _ClassVar[int]
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    GOAL_FIELD_NUMBER: _ClassVar[int]
    PINS_FIELD_NUMBER: _ClassVar[int]
    RADAR_FIELD_NUMBER: _ClassVar[int]
    RADAR_METRICS_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    name: str
    purpose: str
    goal: str
    pins: _containers.RepeatedCompositeFieldContainer[PlannedPost]
    radar: bool
    radar_metrics: _containers.RepeatedScalarFieldContainer[str]
    description: str
    def __init__(self, name: _Optional[str] = ..., purpose: _Optional[str] = ..., goal: _Optional[str] = ..., pins: _Optional[_Iterable[_Union[PlannedPost, _Mapping]]] = ..., radar: bool = ..., radar_metrics: _Optional[_Iterable[str]] = ..., description: _Optional[str] = ...) -> None: ...

class PlannedPost(_message.Message):
    __slots__ = ("title", "body")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    title: str
    body: str
    def __init__(self, title: _Optional[str] = ..., body: _Optional[str] = ...) -> None: ...

class DescribeTreadRequest(_message.Message):
    __slots__ = ("workspace_id", "description")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    description: str
    def __init__(self, workspace_id: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class DescribeTreadResponse(_message.Message):
    __slots__ = ("plan",)
    PLAN_FIELD_NUMBER: _ClassVar[int]
    plan: TreadPlan
    def __init__(self, plan: _Optional[_Union[TreadPlan, _Mapping]] = ...) -> None: ...

class CreateTreadFromPlanRequest(_message.Message):
    __slots__ = ("workspace_id", "plan", "private")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    PLAN_FIELD_NUMBER: _ClassVar[int]
    PRIVATE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    plan: TreadPlan
    private: bool
    def __init__(self, workspace_id: _Optional[str] = ..., plan: _Optional[_Union[TreadPlan, _Mapping]] = ..., private: bool = ...) -> None: ...

class CreateTreadFromPlanResponse(_message.Message):
    __slots__ = ("channel", "radar")
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    RADAR_FIELD_NUMBER: _ClassVar[int]
    channel: Channel
    radar: Channel
    def __init__(self, channel: _Optional[_Union[Channel, _Mapping]] = ..., radar: _Optional[_Union[Channel, _Mapping]] = ...) -> None: ...

class ListChannelMembersRequest(_message.Message):
    __slots__ = ("channel_id", "cursor", "limit")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    cursor: str
    limit: int
    def __init__(self, channel_id: _Optional[str] = ..., cursor: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListChannelMembersResponse(_message.Message):
    __slots__ = ("member_ids", "next_cursor")
    MEMBER_IDS_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    member_ids: _containers.RepeatedScalarFieldContainer[str]
    next_cursor: str
    def __init__(self, member_ids: _Optional[_Iterable[str]] = ..., next_cursor: _Optional[str] = ...) -> None: ...

class UpdateChannelRequest(_message.Message):
    __slots__ = ("channel_id", "name", "topic", "purpose", "read_receipts", "default_view", "neural_involvement_override", "reset_neural_involvement")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TOPIC_FIELD_NUMBER: _ClassVar[int]
    PURPOSE_FIELD_NUMBER: _ClassVar[int]
    READ_RECEIPTS_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_VIEW_FIELD_NUMBER: _ClassVar[int]
    NEURAL_INVOLVEMENT_OVERRIDE_FIELD_NUMBER: _ClassVar[int]
    RESET_NEURAL_INVOLVEMENT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    name: str
    topic: str
    purpose: str
    read_receipts: bool
    default_view: ChannelView
    neural_involvement_override: int
    reset_neural_involvement: bool
    def __init__(self, channel_id: _Optional[str] = ..., name: _Optional[str] = ..., topic: _Optional[str] = ..., purpose: _Optional[str] = ..., read_receipts: bool = ..., default_view: _Optional[_Union[ChannelView, str]] = ..., neural_involvement_override: _Optional[int] = ..., reset_neural_involvement: bool = ...) -> None: ...

class UpdateChannelResponse(_message.Message):
    __slots__ = ("channel",)
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    channel: Channel
    def __init__(self, channel: _Optional[_Union[Channel, _Mapping]] = ...) -> None: ...

class ArchiveChannelRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class ArchiveChannelResponse(_message.Message):
    __slots__ = ("channel",)
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    channel: Channel
    def __init__(self, channel: _Optional[_Union[Channel, _Mapping]] = ...) -> None: ...

class DeleteChannelRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class DeleteChannelResponse(_message.Message):
    __slots__ = ("cancelled_runs",)
    CANCELLED_RUNS_FIELD_NUMBER: _ClassVar[int]
    cancelled_runs: int
    def __init__(self, cancelled_runs: _Optional[int] = ...) -> None: ...

class UnarchiveChannelRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class UnarchiveChannelResponse(_message.Message):
    __slots__ = ("channel",)
    CHANNEL_FIELD_NUMBER: _ClassVar[int]
    channel: Channel
    def __init__(self, channel: _Optional[_Union[Channel, _Mapping]] = ...) -> None: ...

class SetChannelPreferenceRequest(_message.Message):
    __slots__ = ("channel_id", "notify_pref", "muted", "starred", "view", "mute")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    NOTIFY_PREF_FIELD_NUMBER: _ClassVar[int]
    MUTED_FIELD_NUMBER: _ClassVar[int]
    STARRED_FIELD_NUMBER: _ClassVar[int]
    VIEW_FIELD_NUMBER: _ClassVar[int]
    MUTE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    notify_pref: NotifyPref
    muted: bool
    starred: bool
    view: ChannelView
    mute: MuteScope
    def __init__(self, channel_id: _Optional[str] = ..., notify_pref: _Optional[_Union[NotifyPref, str]] = ..., muted: bool = ..., starred: bool = ..., view: _Optional[_Union[ChannelView, str]] = ..., mute: _Optional[_Union[MuteScope, str]] = ...) -> None: ...

class SetChannelPreferenceResponse(_message.Message):
    __slots__ = ("read_state",)
    READ_STATE_FIELD_NUMBER: _ClassVar[int]
    read_state: ChannelReadState
    def __init__(self, read_state: _Optional[_Union[ChannelReadState, _Mapping]] = ...) -> None: ...
