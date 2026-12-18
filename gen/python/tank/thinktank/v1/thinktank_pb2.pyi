from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.board.v1 import board_pb2 as _board_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ThinkTankState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    THINK_TANK_STATE_UNSPECIFIED: _ClassVar[ThinkTankState]
    THINK_TANK_STATE_LIVE: _ClassVar[ThinkTankState]
    THINK_TANK_STATE_ENDED: _ClassVar[ThinkTankState]

class AgendaItemState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AGENDA_ITEM_STATE_UNSPECIFIED: _ClassVar[AgendaItemState]
    AGENDA_ITEM_STATE_PENDING: _ClassVar[AgendaItemState]
    AGENDA_ITEM_STATE_CURRENT: _ClassVar[AgendaItemState]
    AGENDA_ITEM_STATE_DONE: _ClassVar[AgendaItemState]

class GuestState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GUEST_STATE_UNSPECIFIED: _ClassVar[GuestState]
    GUEST_STATE_INVITED: _ClassVar[GuestState]
    GUEST_STATE_WAITING: _ClassVar[GuestState]
    GUEST_STATE_ADMITTED: _ClassVar[GuestState]
    GUEST_STATE_DENIED: _ClassVar[GuestState]

class RecordingState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RECORDING_STATE_UNSPECIFIED: _ClassVar[RecordingState]
    RECORDING_STATE_NONE: _ClassVar[RecordingState]
    RECORDING_STATE_RECORDING: _ClassVar[RecordingState]
    RECORDING_STATE_PROCESSING: _ClassVar[RecordingState]
    RECORDING_STATE_READY: _ClassVar[RecordingState]
    RECORDING_STATE_FAILED: _ClassVar[RecordingState]

class HighlightReelState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HIGHLIGHT_REEL_STATE_UNSPECIFIED: _ClassVar[HighlightReelState]
    HIGHLIGHT_REEL_STATE_PROCESSING: _ClassVar[HighlightReelState]
    HIGHLIGHT_REEL_STATE_READY: _ClassVar[HighlightReelState]
    HIGHLIGHT_REEL_STATE_FAILED: _ClassVar[HighlightReelState]
    HIGHLIGHT_REEL_STATE_NONE: _ClassVar[HighlightReelState]

class HighlightKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    HIGHLIGHT_KIND_UNSPECIFIED: _ClassVar[HighlightKind]
    HIGHLIGHT_KIND_DECISION: _ClassVar[HighlightKind]
    HIGHLIGHT_KIND_TASK: _ClassVar[HighlightKind]
    HIGHLIGHT_KIND_TODO: _ClassVar[HighlightKind]

class TaskCandidateStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TASK_CANDIDATE_STATUS_UNSPECIFIED: _ClassVar[TaskCandidateStatus]
    TASK_CANDIDATE_STATUS_PROPOSED: _ClassVar[TaskCandidateStatus]
    TASK_CANDIDATE_STATUS_APPROVED: _ClassVar[TaskCandidateStatus]
    TASK_CANDIDATE_STATUS_DECLINED: _ClassVar[TaskCandidateStatus]
    TASK_CANDIDATE_STATUS_CREATED: _ClassVar[TaskCandidateStatus]

class TaskCandidateDecision(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TASK_CANDIDATE_DECISION_UNSPECIFIED: _ClassVar[TaskCandidateDecision]
    TASK_CANDIDATE_DECISION_APPROVE: _ClassVar[TaskCandidateDecision]
    TASK_CANDIDATE_DECISION_DECLINE: _ClassVar[TaskCandidateDecision]

class CalendarProvider(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CALENDAR_PROVIDER_UNSPECIFIED: _ClassVar[CalendarProvider]
    CALENDAR_PROVIDER_GOOGLE: _ClassVar[CalendarProvider]
    CALENDAR_PROVIDER_OUTLOOK: _ClassVar[CalendarProvider]

class BackgroundMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BACKGROUND_MODE_UNSPECIFIED: _ClassVar[BackgroundMode]
    BACKGROUND_MODE_NONE: _ClassVar[BackgroundMode]
    BACKGROUND_MODE_BLUR: _ClassVar[BackgroundMode]
    BACKGROUND_MODE_IMAGE: _ClassVar[BackgroundMode]
    BACKGROUND_MODE_VIDEO: _ClassVar[BackgroundMode]
    BACKGROUND_MODE_CONTEXT: _ClassVar[BackgroundMode]

class BackgroundKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BACKGROUND_KIND_UNSPECIFIED: _ClassVar[BackgroundKind]
    BACKGROUND_KIND_IMAGE: _ClassVar[BackgroundKind]
    BACKGROUND_KIND_VIDEO: _ClassVar[BackgroundKind]

class ContextKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONTEXT_KIND_UNSPECIFIED: _ClassVar[ContextKind]
    CONTEXT_KIND_PAGE: _ClassVar[ContextKind]
    CONTEXT_KIND_TASK: _ClassVar[ContextKind]
    CONTEXT_KIND_CHART: _ClassVar[ContextKind]
    CONTEXT_KIND_BOARD: _ClassVar[ContextKind]
THINK_TANK_STATE_UNSPECIFIED: ThinkTankState
THINK_TANK_STATE_LIVE: ThinkTankState
THINK_TANK_STATE_ENDED: ThinkTankState
AGENDA_ITEM_STATE_UNSPECIFIED: AgendaItemState
AGENDA_ITEM_STATE_PENDING: AgendaItemState
AGENDA_ITEM_STATE_CURRENT: AgendaItemState
AGENDA_ITEM_STATE_DONE: AgendaItemState
GUEST_STATE_UNSPECIFIED: GuestState
GUEST_STATE_INVITED: GuestState
GUEST_STATE_WAITING: GuestState
GUEST_STATE_ADMITTED: GuestState
GUEST_STATE_DENIED: GuestState
RECORDING_STATE_UNSPECIFIED: RecordingState
RECORDING_STATE_NONE: RecordingState
RECORDING_STATE_RECORDING: RecordingState
RECORDING_STATE_PROCESSING: RecordingState
RECORDING_STATE_READY: RecordingState
RECORDING_STATE_FAILED: RecordingState
HIGHLIGHT_REEL_STATE_UNSPECIFIED: HighlightReelState
HIGHLIGHT_REEL_STATE_PROCESSING: HighlightReelState
HIGHLIGHT_REEL_STATE_READY: HighlightReelState
HIGHLIGHT_REEL_STATE_FAILED: HighlightReelState
HIGHLIGHT_REEL_STATE_NONE: HighlightReelState
HIGHLIGHT_KIND_UNSPECIFIED: HighlightKind
HIGHLIGHT_KIND_DECISION: HighlightKind
HIGHLIGHT_KIND_TASK: HighlightKind
HIGHLIGHT_KIND_TODO: HighlightKind
TASK_CANDIDATE_STATUS_UNSPECIFIED: TaskCandidateStatus
TASK_CANDIDATE_STATUS_PROPOSED: TaskCandidateStatus
TASK_CANDIDATE_STATUS_APPROVED: TaskCandidateStatus
TASK_CANDIDATE_STATUS_DECLINED: TaskCandidateStatus
TASK_CANDIDATE_STATUS_CREATED: TaskCandidateStatus
TASK_CANDIDATE_DECISION_UNSPECIFIED: TaskCandidateDecision
TASK_CANDIDATE_DECISION_APPROVE: TaskCandidateDecision
TASK_CANDIDATE_DECISION_DECLINE: TaskCandidateDecision
CALENDAR_PROVIDER_UNSPECIFIED: CalendarProvider
CALENDAR_PROVIDER_GOOGLE: CalendarProvider
CALENDAR_PROVIDER_OUTLOOK: CalendarProvider
BACKGROUND_MODE_UNSPECIFIED: BackgroundMode
BACKGROUND_MODE_NONE: BackgroundMode
BACKGROUND_MODE_BLUR: BackgroundMode
BACKGROUND_MODE_IMAGE: BackgroundMode
BACKGROUND_MODE_VIDEO: BackgroundMode
BACKGROUND_MODE_CONTEXT: BackgroundMode
BACKGROUND_KIND_UNSPECIFIED: BackgroundKind
BACKGROUND_KIND_IMAGE: BackgroundKind
BACKGROUND_KIND_VIDEO: BackgroundKind
CONTEXT_KIND_UNSPECIFIED: ContextKind
CONTEXT_KIND_PAGE: ContextKind
CONTEXT_KIND_TASK: ContextKind
CONTEXT_KIND_CHART: ContextKind
CONTEXT_KIND_BOARD: ContextKind

class ThinkTankParticipant(_message.Message):
    __slots__ = ("user_id", "joined_at", "muted", "video_on", "sharing", "hand_raised", "is_host", "guest_id", "name")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    JOINED_AT_FIELD_NUMBER: _ClassVar[int]
    MUTED_FIELD_NUMBER: _ClassVar[int]
    VIDEO_ON_FIELD_NUMBER: _ClassVar[int]
    SHARING_FIELD_NUMBER: _ClassVar[int]
    HAND_RAISED_FIELD_NUMBER: _ClassVar[int]
    IS_HOST_FIELD_NUMBER: _ClassVar[int]
    GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    joined_at: _timestamp_pb2.Timestamp
    muted: bool
    video_on: bool
    sharing: bool
    hand_raised: bool
    is_host: bool
    guest_id: str
    name: str
    def __init__(self, user_id: _Optional[str] = ..., joined_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., muted: bool = ..., video_on: bool = ..., sharing: bool = ..., hand_raised: bool = ..., is_host: bool = ..., guest_id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class ThinkTank(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "title", "room_name", "started_by", "state", "started_at", "ended_at", "participants", "locked", "recording", "neural_enabled", "scheduled_id", "calendar_event_id", "lobby", "neural_listening", "shared_board", "agenda", "client_safe", "shared_asset")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ROOM_NAME_FIELD_NUMBER: _ClassVar[int]
    STARTED_BY_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    ENDED_AT_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANTS_FIELD_NUMBER: _ClassVar[int]
    LOCKED_FIELD_NUMBER: _ClassVar[int]
    RECORDING_FIELD_NUMBER: _ClassVar[int]
    NEURAL_ENABLED_FIELD_NUMBER: _ClassVar[int]
    SCHEDULED_ID_FIELD_NUMBER: _ClassVar[int]
    CALENDAR_EVENT_ID_FIELD_NUMBER: _ClassVar[int]
    LOBBY_FIELD_NUMBER: _ClassVar[int]
    NEURAL_LISTENING_FIELD_NUMBER: _ClassVar[int]
    SHARED_BOARD_FIELD_NUMBER: _ClassVar[int]
    AGENDA_FIELD_NUMBER: _ClassVar[int]
    CLIENT_SAFE_FIELD_NUMBER: _ClassVar[int]
    SHARED_ASSET_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    title: str
    room_name: str
    started_by: str
    state: ThinkTankState
    started_at: _timestamp_pb2.Timestamp
    ended_at: _timestamp_pb2.Timestamp
    participants: _containers.RepeatedCompositeFieldContainer[ThinkTankParticipant]
    locked: bool
    recording: Recording
    neural_enabled: bool
    scheduled_id: str
    calendar_event_id: str
    lobby: _containers.RepeatedCompositeFieldContainer[LobbyGuest]
    neural_listening: bool
    shared_board: SharedBoard
    agenda: _containers.RepeatedCompositeFieldContainer[AgendaItem]
    client_safe: bool
    shared_asset: SharedAsset
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., room_name: _Optional[str] = ..., started_by: _Optional[str] = ..., state: _Optional[_Union[ThinkTankState, str]] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ended_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., participants: _Optional[_Iterable[_Union[ThinkTankParticipant, _Mapping]]] = ..., locked: bool = ..., recording: _Optional[_Union[Recording, _Mapping]] = ..., neural_enabled: bool = ..., scheduled_id: _Optional[str] = ..., calendar_event_id: _Optional[str] = ..., lobby: _Optional[_Iterable[_Union[LobbyGuest, _Mapping]]] = ..., neural_listening: bool = ..., shared_board: _Optional[_Union[SharedBoard, _Mapping]] = ..., agenda: _Optional[_Iterable[_Union[AgendaItem, _Mapping]]] = ..., client_safe: bool = ..., shared_asset: _Optional[_Union[SharedAsset, _Mapping]] = ...) -> None: ...

class SharedBoard(_message.Message):
    __slots__ = ("board_id", "frame_id", "shared_by", "shared_at", "title")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    SHARED_BY_FIELD_NUMBER: _ClassVar[int]
    SHARED_AT_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    frame_id: str
    shared_by: str
    shared_at: _timestamp_pb2.Timestamp
    title: str
    def __init__(self, board_id: _Optional[str] = ..., frame_id: _Optional[str] = ..., shared_by: _Optional[str] = ..., shared_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., title: _Optional[str] = ...) -> None: ...

class SharedAsset(_message.Message):
    __slots__ = ("asset_id", "title", "shared_by", "shared_at", "position_ms", "playing", "moved_at", "moved_by", "neural_note", "duration_ms")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SHARED_BY_FIELD_NUMBER: _ClassVar[int]
    SHARED_AT_FIELD_NUMBER: _ClassVar[int]
    POSITION_MS_FIELD_NUMBER: _ClassVar[int]
    PLAYING_FIELD_NUMBER: _ClassVar[int]
    MOVED_AT_FIELD_NUMBER: _ClassVar[int]
    MOVED_BY_FIELD_NUMBER: _ClassVar[int]
    NEURAL_NOTE_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    title: str
    shared_by: str
    shared_at: _timestamp_pb2.Timestamp
    position_ms: int
    playing: bool
    moved_at: _timestamp_pb2.Timestamp
    moved_by: str
    neural_note: str
    duration_ms: int
    def __init__(self, asset_id: _Optional[str] = ..., title: _Optional[str] = ..., shared_by: _Optional[str] = ..., shared_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., position_ms: _Optional[int] = ..., playing: bool = ..., moved_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., moved_by: _Optional[str] = ..., neural_note: _Optional[str] = ..., duration_ms: _Optional[int] = ...) -> None: ...

class AgendaItem(_message.Message):
    __slots__ = ("id", "title", "minutes", "state", "started_at", "done_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    MINUTES_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    DONE_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    minutes: int
    state: AgendaItemState
    started_at: _timestamp_pb2.Timestamp
    done_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., minutes: _Optional[int] = ..., state: _Optional[_Union[AgendaItemState, str]] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., done_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class LobbyGuest(_message.Message):
    __slots__ = ("guest_id", "name", "email", "state", "asked_at")
    GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    ASKED_AT_FIELD_NUMBER: _ClassVar[int]
    guest_id: str
    name: str
    email: str
    state: GuestState
    asked_at: _timestamp_pb2.Timestamp
    def __init__(self, guest_id: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ..., state: _Optional[_Union[GuestState, str]] = ..., asked_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class AdmitGuestRequest(_message.Message):
    __slots__ = ("think_tank_id", "guest_id", "admit")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    ADMIT_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    guest_id: str
    admit: bool
    def __init__(self, think_tank_id: _Optional[str] = ..., guest_id: _Optional[str] = ..., admit: bool = ...) -> None: ...

class AdmitGuestResponse(_message.Message):
    __slots__ = ("guest",)
    GUEST_FIELD_NUMBER: _ClassVar[int]
    guest: LobbyGuest
    def __init__(self, guest: _Optional[_Union[LobbyGuest, _Mapping]] = ...) -> None: ...

class StartThinkTankRequest(_message.Message):
    __slots__ = ("channel_id", "title", "audio_only", "scheduled_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AUDIO_ONLY_FIELD_NUMBER: _ClassVar[int]
    SCHEDULED_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    title: str
    audio_only: bool
    scheduled_id: str
    def __init__(self, channel_id: _Optional[str] = ..., title: _Optional[str] = ..., audio_only: bool = ..., scheduled_id: _Optional[str] = ...) -> None: ...

class StartThinkTankResponse(_message.Message):
    __slots__ = ("think_tank", "url", "token", "expires_at")
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    url: str
    token: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ..., url: _Optional[str] = ..., token: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class JoinThinkTankRequest(_message.Message):
    __slots__ = ("think_tank_id", "audio_only")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    AUDIO_ONLY_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    audio_only: bool
    def __init__(self, think_tank_id: _Optional[str] = ..., audio_only: bool = ...) -> None: ...

class JoinThinkTankResponse(_message.Message):
    __slots__ = ("url", "token", "expires_at", "think_tank")
    URL_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    url: str
    token: str
    expires_at: _timestamp_pb2.Timestamp
    think_tank: ThinkTank
    def __init__(self, url: _Optional[str] = ..., token: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class LeaveThinkTankRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class LeaveThinkTankResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class EndThinkTankRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class EndThinkTankResponse(_message.Message):
    __slots__ = ("think_tank",)
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class GetThinkTankRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class GetThinkTankResponse(_message.Message):
    __slots__ = ("think_tank",)
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class GetActiveThinkTankRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class GetActiveThinkTankResponse(_message.Message):
    __slots__ = ("think_tank",)
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class ListActiveThinkTanksRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListActiveThinkTanksResponse(_message.Message):
    __slots__ = ("think_tanks",)
    THINK_TANKS_FIELD_NUMBER: _ClassVar[int]
    think_tanks: _containers.RepeatedCompositeFieldContainer[ThinkTank]
    def __init__(self, think_tanks: _Optional[_Iterable[_Union[ThinkTank, _Mapping]]] = ...) -> None: ...

class SetParticipantStateRequest(_message.Message):
    __slots__ = ("think_tank_id", "muted", "video_on", "sharing", "hand_raised")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    MUTED_FIELD_NUMBER: _ClassVar[int]
    VIDEO_ON_FIELD_NUMBER: _ClassVar[int]
    SHARING_FIELD_NUMBER: _ClassVar[int]
    HAND_RAISED_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    muted: bool
    video_on: bool
    sharing: bool
    hand_raised: bool
    def __init__(self, think_tank_id: _Optional[str] = ..., muted: bool = ..., video_on: bool = ..., sharing: bool = ..., hand_raised: bool = ...) -> None: ...

class SetParticipantStateResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MuteParticipantRequest(_message.Message):
    __slots__ = ("think_tank_id", "user_id")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    user_id: str
    def __init__(self, think_tank_id: _Optional[str] = ..., user_id: _Optional[str] = ...) -> None: ...

class MuteParticipantResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RemoveParticipantRequest(_message.Message):
    __slots__ = ("think_tank_id", "user_id")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    user_id: str
    def __init__(self, think_tank_id: _Optional[str] = ..., user_id: _Optional[str] = ...) -> None: ...

class RemoveParticipantResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetLockedRequest(_message.Message):
    __slots__ = ("think_tank_id", "locked")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    LOCKED_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    locked: bool
    def __init__(self, think_tank_id: _Optional[str] = ..., locked: bool = ...) -> None: ...

class SetLockedResponse(_message.Message):
    __slots__ = ("think_tank",)
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class PromoteHostRequest(_message.Message):
    __slots__ = ("think_tank_id", "user_id")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    user_id: str
    def __init__(self, think_tank_id: _Optional[str] = ..., user_id: _Optional[str] = ...) -> None: ...

class PromoteHostResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetEntitlementRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetEntitlementResponse(_message.Message):
    __slots__ = ("enabled", "audio_only_free", "included_minutes", "used_minutes")
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    AUDIO_ONLY_FREE_FIELD_NUMBER: _ClassVar[int]
    INCLUDED_MINUTES_FIELD_NUMBER: _ClassVar[int]
    USED_MINUTES_FIELD_NUMBER: _ClassVar[int]
    enabled: bool
    audio_only_free: bool
    included_minutes: int
    used_minutes: int
    def __init__(self, enabled: bool = ..., audio_only_free: bool = ..., included_minutes: _Optional[int] = ..., used_minutes: _Optional[int] = ...) -> None: ...

class Recording(_message.Message):
    __slots__ = ("state", "started_by", "started_at", "stopped_at", "duration_seconds", "skipped_reason", "failure_reason", "canvas_id", "summary", "todos", "highlights")
    STATE_FIELD_NUMBER: _ClassVar[int]
    STARTED_BY_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    STOPPED_AT_FIELD_NUMBER: _ClassVar[int]
    DURATION_SECONDS_FIELD_NUMBER: _ClassVar[int]
    SKIPPED_REASON_FIELD_NUMBER: _ClassVar[int]
    FAILURE_REASON_FIELD_NUMBER: _ClassVar[int]
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    TODOS_FIELD_NUMBER: _ClassVar[int]
    HIGHLIGHTS_FIELD_NUMBER: _ClassVar[int]
    state: RecordingState
    started_by: str
    started_at: _timestamp_pb2.Timestamp
    stopped_at: _timestamp_pb2.Timestamp
    duration_seconds: int
    skipped_reason: str
    failure_reason: str
    canvas_id: str
    summary: _containers.RepeatedScalarFieldContainer[str]
    todos: _containers.RepeatedCompositeFieldContainer[MeetingTodo]
    highlights: HighlightReel
    def __init__(self, state: _Optional[_Union[RecordingState, str]] = ..., started_by: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., stopped_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., duration_seconds: _Optional[int] = ..., skipped_reason: _Optional[str] = ..., failure_reason: _Optional[str] = ..., canvas_id: _Optional[str] = ..., summary: _Optional[_Iterable[str]] = ..., todos: _Optional[_Iterable[_Union[MeetingTodo, _Mapping]]] = ..., highlights: _Optional[_Union[HighlightReel, _Mapping]] = ...) -> None: ...

class HighlightClip(_message.Message):
    __slots__ = ("id", "kind", "start_ms", "end_ms", "quote", "speaker_user_id", "speaker_guest_id", "speaker_name")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    QUOTE_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: HighlightKind
    start_ms: int
    end_ms: int
    quote: str
    speaker_user_id: str
    speaker_guest_id: str
    speaker_name: str
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[_Union[HighlightKind, str]] = ..., start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., quote: _Optional[str] = ..., speaker_user_id: _Optional[str] = ..., speaker_guest_id: _Optional[str] = ..., speaker_name: _Optional[str] = ...) -> None: ...

class HighlightReel(_message.Message):
    __slots__ = ("state", "url", "duration_ms", "clips", "failure_reason")
    STATE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    FAILURE_REASON_FIELD_NUMBER: _ClassVar[int]
    state: HighlightReelState
    url: str
    duration_ms: int
    clips: _containers.RepeatedCompositeFieldContainer[HighlightClip]
    failure_reason: str
    def __init__(self, state: _Optional[_Union[HighlightReelState, str]] = ..., url: _Optional[str] = ..., duration_ms: _Optional[int] = ..., clips: _Optional[_Iterable[_Union[HighlightClip, _Mapping]]] = ..., failure_reason: _Optional[str] = ...) -> None: ...

class MeetingTodo(_message.Message):
    __slots__ = ("text", "owner_user_id", "owner_name")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    OWNER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    OWNER_NAME_FIELD_NUMBER: _ClassVar[int]
    text: str
    owner_user_id: str
    owner_name: str
    def __init__(self, text: _Optional[str] = ..., owner_user_id: _Optional[str] = ..., owner_name: _Optional[str] = ...) -> None: ...

class TranscriptSegment(_message.Message):
    __slots__ = ("id", "speaker_user_id", "speaker_name", "start_ms", "end_ms", "text", "speaker_guest_id", "words", "fixed")
    ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_NAME_FIELD_NUMBER: _ClassVar[int]
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    WORDS_FIELD_NUMBER: _ClassVar[int]
    FIXED_FIELD_NUMBER: _ClassVar[int]
    id: str
    speaker_user_id: str
    speaker_name: str
    start_ms: int
    end_ms: int
    text: str
    speaker_guest_id: str
    words: _containers.RepeatedCompositeFieldContainer[TranscriptWord]
    fixed: bool
    def __init__(self, id: _Optional[str] = ..., speaker_user_id: _Optional[str] = ..., speaker_name: _Optional[str] = ..., start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., text: _Optional[str] = ..., speaker_guest_id: _Optional[str] = ..., words: _Optional[_Iterable[_Union[TranscriptWord, _Mapping]]] = ..., fixed: bool = ...) -> None: ...

class TranscriptWord(_message.Message):
    __slots__ = ("text", "start_ms", "end_ms", "confidence", "unsure")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    UNSURE_FIELD_NUMBER: _ClassVar[int]
    text: str
    start_ms: int
    end_ms: int
    confidence: float
    unsure: bool
    def __init__(self, text: _Optional[str] = ..., start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., confidence: _Optional[float] = ..., unsure: bool = ...) -> None: ...

class FixTranscriptRequest(_message.Message):
    __slots__ = ("think_tank_id", "segment_id", "text")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    SEGMENT_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    segment_id: str
    text: str
    def __init__(self, think_tank_id: _Optional[str] = ..., segment_id: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class FixTranscriptResponse(_message.Message):
    __slots__ = ("segment",)
    SEGMENT_FIELD_NUMBER: _ClassVar[int]
    segment: TranscriptSegment
    def __init__(self, segment: _Optional[_Union[TranscriptSegment, _Mapping]] = ...) -> None: ...

class TaskApproval(_message.Message):
    __slots__ = ("user_id", "decision", "decided_at")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    DECISION_FIELD_NUMBER: _ClassVar[int]
    DECIDED_AT_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    decision: TaskCandidateDecision
    decided_at: _timestamp_pb2.Timestamp
    def __init__(self, user_id: _Optional[str] = ..., decision: _Optional[_Union[TaskCandidateDecision, str]] = ..., decided_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class TaskCandidate(_message.Message):
    __slots__ = ("id", "think_tank_id", "title", "detail", "source_quote", "status", "approvals", "task_id", "attendee_user_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    SOURCE_QUOTE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    APPROVALS_FIELD_NUMBER: _ClassVar[int]
    TASK_ID_FIELD_NUMBER: _ClassVar[int]
    ATTENDEE_USER_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    think_tank_id: str
    title: str
    detail: str
    source_quote: str
    status: TaskCandidateStatus
    approvals: _containers.RepeatedCompositeFieldContainer[TaskApproval]
    task_id: str
    attendee_user_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., think_tank_id: _Optional[str] = ..., title: _Optional[str] = ..., detail: _Optional[str] = ..., source_quote: _Optional[str] = ..., status: _Optional[_Union[TaskCandidateStatus, str]] = ..., approvals: _Optional[_Iterable[_Union[TaskApproval, _Mapping]]] = ..., task_id: _Optional[str] = ..., attendee_user_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class StartRecordingRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class StartRecordingResponse(_message.Message):
    __slots__ = ("recording",)
    RECORDING_FIELD_NUMBER: _ClassVar[int]
    recording: Recording
    def __init__(self, recording: _Optional[_Union[Recording, _Mapping]] = ...) -> None: ...

class StopRecordingRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class StopRecordingResponse(_message.Message):
    __slots__ = ("recording",)
    RECORDING_FIELD_NUMBER: _ClassVar[int]
    recording: Recording
    def __init__(self, recording: _Optional[_Union[Recording, _Mapping]] = ...) -> None: ...

class GetRecordingRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class GetRecordingResponse(_message.Message):
    __slots__ = ("recording",)
    RECORDING_FIELD_NUMBER: _ClassVar[int]
    recording: Recording
    def __init__(self, recording: _Optional[_Union[Recording, _Mapping]] = ...) -> None: ...

class ListTranscriptRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class ListTranscriptResponse(_message.Message):
    __slots__ = ("segments",)
    SEGMENTS_FIELD_NUMBER: _ClassVar[int]
    segments: _containers.RepeatedCompositeFieldContainer[TranscriptSegment]
    def __init__(self, segments: _Optional[_Iterable[_Union[TranscriptSegment, _Mapping]]] = ...) -> None: ...

class ListTaskCandidatesRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class ListTaskCandidatesResponse(_message.Message):
    __slots__ = ("candidates",)
    CANDIDATES_FIELD_NUMBER: _ClassVar[int]
    candidates: _containers.RepeatedCompositeFieldContainer[TaskCandidate]
    def __init__(self, candidates: _Optional[_Iterable[_Union[TaskCandidate, _Mapping]]] = ...) -> None: ...

class DecideTaskCandidateRequest(_message.Message):
    __slots__ = ("task_candidate_id", "decision")
    TASK_CANDIDATE_ID_FIELD_NUMBER: _ClassVar[int]
    DECISION_FIELD_NUMBER: _ClassVar[int]
    task_candidate_id: str
    decision: TaskCandidateDecision
    def __init__(self, task_candidate_id: _Optional[str] = ..., decision: _Optional[_Union[TaskCandidateDecision, str]] = ...) -> None: ...

class DecideTaskCandidateResponse(_message.Message):
    __slots__ = ("candidate",)
    CANDIDATE_FIELD_NUMBER: _ClassVar[int]
    candidate: TaskCandidate
    def __init__(self, candidate: _Optional[_Union[TaskCandidate, _Mapping]] = ...) -> None: ...

class SetNeuralRequest(_message.Message):
    __slots__ = ("think_tank_id", "enabled")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    enabled: bool
    def __init__(self, think_tank_id: _Optional[str] = ..., enabled: bool = ...) -> None: ...

class SetNeuralResponse(_message.Message):
    __slots__ = ("think_tank",)
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class ScheduledThinkTank(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "title", "created_by", "scheduled_at", "think_tank_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    SCHEDULED_AT_FIELD_NUMBER: _ClassVar[int]
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    title: str
    created_by: str
    scheduled_at: _timestamp_pb2.Timestamp
    think_tank_id: str
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., created_by: _Optional[str] = ..., scheduled_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., think_tank_id: _Optional[str] = ...) -> None: ...

class ScheduleThinkTankRequest(_message.Message):
    __slots__ = ("channel_id", "title", "scheduled_at")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SCHEDULED_AT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    title: str
    scheduled_at: _timestamp_pb2.Timestamp
    def __init__(self, channel_id: _Optional[str] = ..., title: _Optional[str] = ..., scheduled_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ScheduleThinkTankResponse(_message.Message):
    __slots__ = ("scheduled",)
    SCHEDULED_FIELD_NUMBER: _ClassVar[int]
    scheduled: ScheduledThinkTank
    def __init__(self, scheduled: _Optional[_Union[ScheduledThinkTank, _Mapping]] = ...) -> None: ...

class ListScheduledThinkTanksRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListScheduledThinkTanksResponse(_message.Message):
    __slots__ = ("scheduled",)
    SCHEDULED_FIELD_NUMBER: _ClassVar[int]
    scheduled: _containers.RepeatedCompositeFieldContainer[ScheduledThinkTank]
    def __init__(self, scheduled: _Optional[_Iterable[_Union[ScheduledThinkTank, _Mapping]]] = ...) -> None: ...

class CancelScheduledThinkTankRequest(_message.Message):
    __slots__ = ("scheduled_id",)
    SCHEDULED_ID_FIELD_NUMBER: _ClassVar[int]
    scheduled_id: str
    def __init__(self, scheduled_id: _Optional[str] = ...) -> None: ...

class CancelScheduledThinkTankResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SendReactionRequest(_message.Message):
    __slots__ = ("think_tank_id", "emoji")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    emoji: str
    def __init__(self, think_tank_id: _Optional[str] = ..., emoji: _Optional[str] = ...) -> None: ...

class SendReactionResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class Caption(_message.Message):
    __slots__ = ("id", "speaker_user_id", "text", "final", "at")
    ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FINAL_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    speaker_user_id: str
    text: str
    final: bool
    at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., speaker_user_id: _Optional[str] = ..., text: _Optional[str] = ..., final: bool = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SendCaptionRequest(_message.Message):
    __slots__ = ("think_tank_id", "text", "final", "caption_id")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FINAL_FIELD_NUMBER: _ClassVar[int]
    CAPTION_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    text: str
    final: bool
    caption_id: str
    def __init__(self, think_tank_id: _Optional[str] = ..., text: _Optional[str] = ..., final: bool = ..., caption_id: _Optional[str] = ...) -> None: ...

class SendCaptionResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SendLiveAudioRequest(_message.Message):
    __slots__ = ("think_tank_id", "audio", "mime_type", "started_at")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    AUDIO_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    audio: bytes
    mime_type: str
    started_at: _timestamp_pb2.Timestamp
    def __init__(self, think_tank_id: _Optional[str] = ..., audio: _Optional[bytes] = ..., mime_type: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SendLiveAudioResponse(_message.Message):
    __slots__ = ("segment",)
    SEGMENT_FIELD_NUMBER: _ClassVar[int]
    segment: TranscriptSegment
    def __init__(self, segment: _Optional[_Union[TranscriptSegment, _Mapping]] = ...) -> None: ...

class PollOption(_message.Message):
    __slots__ = ("id", "text", "votes")
    ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    VOTES_FIELD_NUMBER: _ClassVar[int]
    id: str
    text: str
    votes: int
    def __init__(self, id: _Optional[str] = ..., text: _Optional[str] = ..., votes: _Optional[int] = ...) -> None: ...

class Poll(_message.Message):
    __slots__ = ("id", "think_tank_id", "question", "options", "multiple", "closed", "my_option_ids", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    OPTIONS_FIELD_NUMBER: _ClassVar[int]
    MULTIPLE_FIELD_NUMBER: _ClassVar[int]
    CLOSED_FIELD_NUMBER: _ClassVar[int]
    MY_OPTION_IDS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    think_tank_id: str
    question: str
    options: _containers.RepeatedCompositeFieldContainer[PollOption]
    multiple: bool
    closed: bool
    my_option_ids: _containers.RepeatedScalarFieldContainer[str]
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., think_tank_id: _Optional[str] = ..., question: _Optional[str] = ..., options: _Optional[_Iterable[_Union[PollOption, _Mapping]]] = ..., multiple: bool = ..., closed: bool = ..., my_option_ids: _Optional[_Iterable[str]] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreatePollRequest(_message.Message):
    __slots__ = ("think_tank_id", "question", "options", "multiple")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    OPTIONS_FIELD_NUMBER: _ClassVar[int]
    MULTIPLE_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    question: str
    options: _containers.RepeatedScalarFieldContainer[str]
    multiple: bool
    def __init__(self, think_tank_id: _Optional[str] = ..., question: _Optional[str] = ..., options: _Optional[_Iterable[str]] = ..., multiple: bool = ...) -> None: ...

class CreatePollResponse(_message.Message):
    __slots__ = ("poll",)
    POLL_FIELD_NUMBER: _ClassVar[int]
    poll: Poll
    def __init__(self, poll: _Optional[_Union[Poll, _Mapping]] = ...) -> None: ...

class VotePollRequest(_message.Message):
    __slots__ = ("poll_id", "option_ids")
    POLL_ID_FIELD_NUMBER: _ClassVar[int]
    OPTION_IDS_FIELD_NUMBER: _ClassVar[int]
    poll_id: str
    option_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, poll_id: _Optional[str] = ..., option_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class VotePollResponse(_message.Message):
    __slots__ = ("poll",)
    POLL_FIELD_NUMBER: _ClassVar[int]
    poll: Poll
    def __init__(self, poll: _Optional[_Union[Poll, _Mapping]] = ...) -> None: ...

class ClosePollRequest(_message.Message):
    __slots__ = ("poll_id",)
    POLL_ID_FIELD_NUMBER: _ClassVar[int]
    poll_id: str
    def __init__(self, poll_id: _Optional[str] = ...) -> None: ...

class ClosePollResponse(_message.Message):
    __slots__ = ("poll",)
    POLL_FIELD_NUMBER: _ClassVar[int]
    poll: Poll
    def __init__(self, poll: _Optional[_Union[Poll, _Mapping]] = ...) -> None: ...

class ListPollsRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class ListPollsResponse(_message.Message):
    __slots__ = ("polls",)
    POLLS_FIELD_NUMBER: _ClassVar[int]
    polls: _containers.RepeatedCompositeFieldContainer[Poll]
    def __init__(self, polls: _Optional[_Iterable[_Union[Poll, _Mapping]]] = ...) -> None: ...

class Question(_message.Message):
    __slots__ = ("id", "think_tank_id", "asked_by", "text", "upvotes", "upvoted_by_me", "answered", "asked_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    ASKED_BY_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    UPVOTES_FIELD_NUMBER: _ClassVar[int]
    UPVOTED_BY_ME_FIELD_NUMBER: _ClassVar[int]
    ANSWERED_FIELD_NUMBER: _ClassVar[int]
    ASKED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    think_tank_id: str
    asked_by: str
    text: str
    upvotes: int
    upvoted_by_me: bool
    answered: bool
    asked_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., think_tank_id: _Optional[str] = ..., asked_by: _Optional[str] = ..., text: _Optional[str] = ..., upvotes: _Optional[int] = ..., upvoted_by_me: bool = ..., answered: bool = ..., asked_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class AskQuestionRequest(_message.Message):
    __slots__ = ("think_tank_id", "text")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    text: str
    def __init__(self, think_tank_id: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class AskQuestionResponse(_message.Message):
    __slots__ = ("question",)
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    question: Question
    def __init__(self, question: _Optional[_Union[Question, _Mapping]] = ...) -> None: ...

class UpvoteQuestionRequest(_message.Message):
    __slots__ = ("question_id", "upvote")
    QUESTION_ID_FIELD_NUMBER: _ClassVar[int]
    UPVOTE_FIELD_NUMBER: _ClassVar[int]
    question_id: str
    upvote: bool
    def __init__(self, question_id: _Optional[str] = ..., upvote: bool = ...) -> None: ...

class UpvoteQuestionResponse(_message.Message):
    __slots__ = ("question",)
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    question: Question
    def __init__(self, question: _Optional[_Union[Question, _Mapping]] = ...) -> None: ...

class MarkQuestionAnsweredRequest(_message.Message):
    __slots__ = ("question_id", "answered")
    QUESTION_ID_FIELD_NUMBER: _ClassVar[int]
    ANSWERED_FIELD_NUMBER: _ClassVar[int]
    question_id: str
    answered: bool
    def __init__(self, question_id: _Optional[str] = ..., answered: bool = ...) -> None: ...

class MarkQuestionAnsweredResponse(_message.Message):
    __slots__ = ("question",)
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    question: Question
    def __init__(self, question: _Optional[_Union[Question, _Mapping]] = ...) -> None: ...

class ListQuestionsRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class ListQuestionsResponse(_message.Message):
    __slots__ = ("questions",)
    QUESTIONS_FIELD_NUMBER: _ClassVar[int]
    questions: _containers.RepeatedCompositeFieldContainer[Question]
    def __init__(self, questions: _Optional[_Iterable[_Union[Question, _Mapping]]] = ...) -> None: ...

class BreakoutRoom(_message.Message):
    __slots__ = ("id", "think_tank_id", "name", "room_name", "user_ids")
    ID_FIELD_NUMBER: _ClassVar[int]
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ROOM_NAME_FIELD_NUMBER: _ClassVar[int]
    USER_IDS_FIELD_NUMBER: _ClassVar[int]
    id: str
    think_tank_id: str
    name: str
    room_name: str
    user_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., think_tank_id: _Optional[str] = ..., name: _Optional[str] = ..., room_name: _Optional[str] = ..., user_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class CreateBreakoutsRequest(_message.Message):
    __slots__ = ("think_tank_id", "rooms")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    ROOMS_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    rooms: _containers.RepeatedCompositeFieldContainer[BreakoutRoom]
    def __init__(self, think_tank_id: _Optional[str] = ..., rooms: _Optional[_Iterable[_Union[BreakoutRoom, _Mapping]]] = ...) -> None: ...

class CreateBreakoutsResponse(_message.Message):
    __slots__ = ("rooms",)
    ROOMS_FIELD_NUMBER: _ClassVar[int]
    rooms: _containers.RepeatedCompositeFieldContainer[BreakoutRoom]
    def __init__(self, rooms: _Optional[_Iterable[_Union[BreakoutRoom, _Mapping]]] = ...) -> None: ...

class CloseBreakoutsRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class CloseBreakoutsResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListBreakoutsRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class ListBreakoutsResponse(_message.Message):
    __slots__ = ("rooms",)
    ROOMS_FIELD_NUMBER: _ClassVar[int]
    rooms: _containers.RepeatedCompositeFieldContainer[BreakoutRoom]
    def __init__(self, rooms: _Optional[_Iterable[_Union[BreakoutRoom, _Mapping]]] = ...) -> None: ...

class JoinBreakoutRequest(_message.Message):
    __slots__ = ("breakout_id",)
    BREAKOUT_ID_FIELD_NUMBER: _ClassVar[int]
    breakout_id: str
    def __init__(self, breakout_id: _Optional[str] = ...) -> None: ...

class JoinBreakoutResponse(_message.Message):
    __slots__ = ("url", "token", "expires_at", "room")
    URL_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    ROOM_FIELD_NUMBER: _ClassVar[int]
    url: str
    token: str
    expires_at: _timestamp_pb2.Timestamp
    room: BreakoutRoom
    def __init__(self, url: _Optional[str] = ..., token: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., room: _Optional[_Union[BreakoutRoom, _Mapping]] = ...) -> None: ...

class OpenWhiteboardRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class OpenWhiteboardResponse(_message.Message):
    __slots__ = ("board_id", "workspace_id")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    workspace_id: str
    def __init__(self, board_id: _Optional[str] = ..., workspace_id: _Optional[str] = ...) -> None: ...

class CalendarConnection(_message.Message):
    __slots__ = ("id", "provider", "account_email", "connected_at", "last_synced_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_EMAIL_FIELD_NUMBER: _ClassVar[int]
    CONNECTED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_SYNCED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    provider: CalendarProvider
    account_email: str
    connected_at: _timestamp_pb2.Timestamp
    last_synced_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., provider: _Optional[_Union[CalendarProvider, str]] = ..., account_email: _Optional[str] = ..., connected_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_synced_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class StartCalendarConnectRequest(_message.Message):
    __slots__ = ("provider", "return_to", "workspace_id")
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    RETURN_TO_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    provider: CalendarProvider
    return_to: str
    workspace_id: str
    def __init__(self, provider: _Optional[_Union[CalendarProvider, str]] = ..., return_to: _Optional[str] = ..., workspace_id: _Optional[str] = ...) -> None: ...

class StartCalendarConnectResponse(_message.Message):
    __slots__ = ("url",)
    URL_FIELD_NUMBER: _ClassVar[int]
    url: str
    def __init__(self, url: _Optional[str] = ...) -> None: ...

class GetGuestInviteRequest(_message.Message):
    __slots__ = ("token",)
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    token: str
    def __init__(self, token: _Optional[str] = ...) -> None: ...

class GetGuestInviteResponse(_message.Message):
    __slots__ = ("title", "starts_at", "ends_at", "organizer_name", "workspace_name", "started", "ended", "name", "state")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STARTS_AT_FIELD_NUMBER: _ClassVar[int]
    ENDS_AT_FIELD_NUMBER: _ClassVar[int]
    ORGANIZER_NAME_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_NAME_FIELD_NUMBER: _ClassVar[int]
    STARTED_FIELD_NUMBER: _ClassVar[int]
    ENDED_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    title: str
    starts_at: _timestamp_pb2.Timestamp
    ends_at: _timestamp_pb2.Timestamp
    organizer_name: str
    workspace_name: str
    started: bool
    ended: bool
    name: str
    state: GuestState
    def __init__(self, title: _Optional[str] = ..., starts_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ends_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., organizer_name: _Optional[str] = ..., workspace_name: _Optional[str] = ..., started: bool = ..., ended: bool = ..., name: _Optional[str] = ..., state: _Optional[_Union[GuestState, str]] = ...) -> None: ...

class AskToJoinRequest(_message.Message):
    __slots__ = ("token", "name")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    token: str
    name: str
    def __init__(self, token: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class AskToJoinResponse(_message.Message):
    __slots__ = ("state",)
    STATE_FIELD_NUMBER: _ClassVar[int]
    state: GuestState
    def __init__(self, state: _Optional[_Union[GuestState, str]] = ...) -> None: ...

class GetAdmissionRequest(_message.Message):
    __slots__ = ("token", "audio_only")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    AUDIO_ONLY_FIELD_NUMBER: _ClassVar[int]
    token: str
    audio_only: bool
    def __init__(self, token: _Optional[str] = ..., audio_only: bool = ...) -> None: ...

class GetAdmissionResponse(_message.Message):
    __slots__ = ("state", "url", "token", "expires_at", "think_tank_id", "recording")
    STATE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    RECORDING_FIELD_NUMBER: _ClassVar[int]
    state: GuestState
    url: str
    token: str
    expires_at: _timestamp_pb2.Timestamp
    think_tank_id: str
    recording: bool
    def __init__(self, state: _Optional[_Union[GuestState, str]] = ..., url: _Optional[str] = ..., token: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., think_tank_id: _Optional[str] = ..., recording: bool = ...) -> None: ...

class SendGuestLiveAudioRequest(_message.Message):
    __slots__ = ("token", "audio", "mime_type", "started_at")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    AUDIO_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    token: str
    audio: bytes
    mime_type: str
    started_at: _timestamp_pb2.Timestamp
    def __init__(self, token: _Optional[str] = ..., audio: _Optional[bytes] = ..., mime_type: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class SendGuestLiveAudioResponse(_message.Message):
    __slots__ = ("segment",)
    SEGMENT_FIELD_NUMBER: _ClassVar[int]
    segment: TranscriptSegment
    def __init__(self, segment: _Optional[_Union[TranscriptSegment, _Mapping]] = ...) -> None: ...

class GetGuestSharedBoardRequest(_message.Message):
    __slots__ = ("token", "since_version")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    SINCE_VERSION_FIELD_NUMBER: _ClassVar[int]
    token: str
    since_version: int
    def __init__(self, token: _Optional[str] = ..., since_version: _Optional[int] = ...) -> None: ...

class GetGuestSharedBoardResponse(_message.Message):
    __slots__ = ("shared_board", "version", "changed", "objects", "pointers")
    SHARED_BOARD_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    CHANGED_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    POINTERS_FIELD_NUMBER: _ClassVar[int]
    shared_board: SharedBoard
    version: int
    changed: bool
    objects: _containers.RepeatedCompositeFieldContainer[_board_pb2.BoardObject]
    pointers: _containers.RepeatedCompositeFieldContainer[BoardPresence]
    def __init__(self, shared_board: _Optional[_Union[SharedBoard, _Mapping]] = ..., version: _Optional[int] = ..., changed: bool = ..., objects: _Optional[_Iterable[_Union[_board_pb2.BoardObject, _Mapping]]] = ..., pointers: _Optional[_Iterable[_Union[BoardPresence, _Mapping]]] = ...) -> None: ...

class GetGuestSharedAssetRequest(_message.Message):
    __slots__ = ("token",)
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    token: str
    def __init__(self, token: _Optional[str] = ...) -> None: ...

class GetGuestSharedAssetResponse(_message.Message):
    __slots__ = ("shared_asset", "playback_url", "thumbnail_url", "expires_at", "server_time")
    SHARED_ASSET_FIELD_NUMBER: _ClassVar[int]
    PLAYBACK_URL_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_URL_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    SERVER_TIME_FIELD_NUMBER: _ClassVar[int]
    shared_asset: SharedAsset
    playback_url: str
    thumbnail_url: str
    expires_at: _timestamp_pb2.Timestamp
    server_time: _timestamp_pb2.Timestamp
    def __init__(self, shared_asset: _Optional[_Union[SharedAsset, _Mapping]] = ..., playback_url: _Optional[str] = ..., thumbnail_url: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., server_time: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class BoardPresence(_message.Message):
    __slots__ = ("user_id", "guest_id", "name", "x", "y")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    guest_id: str
    name: str
    x: float
    y: float
    def __init__(self, user_id: _Optional[str] = ..., guest_id: _Optional[str] = ..., name: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ...) -> None: ...

class Background(_message.Message):
    __slots__ = ("id", "workspace_id", "name", "kind", "url", "thumbnail_url", "brand", "client_safe", "created_by", "prompt", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_URL_FIELD_NUMBER: _ClassVar[int]
    BRAND_FIELD_NUMBER: _ClassVar[int]
    CLIENT_SAFE_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    name: str
    kind: BackgroundKind
    url: str
    thumbnail_url: str
    brand: bool
    client_safe: bool
    created_by: str
    prompt: str
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., kind: _Optional[_Union[BackgroundKind, str]] = ..., url: _Optional[str] = ..., thumbnail_url: _Optional[str] = ..., brand: bool = ..., client_safe: bool = ..., created_by: _Optional[str] = ..., prompt: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class BackgroundSettings(_message.Message):
    __slots__ = ("mode", "blur_strength", "background_id", "studio_light", "skin_smoothing", "auto_tidy", "privacy_guard", "whiteboard_keeper", "gestures", "mood_lighting")
    MODE_FIELD_NUMBER: _ClassVar[int]
    BLUR_STRENGTH_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_ID_FIELD_NUMBER: _ClassVar[int]
    STUDIO_LIGHT_FIELD_NUMBER: _ClassVar[int]
    SKIN_SMOOTHING_FIELD_NUMBER: _ClassVar[int]
    AUTO_TIDY_FIELD_NUMBER: _ClassVar[int]
    PRIVACY_GUARD_FIELD_NUMBER: _ClassVar[int]
    WHITEBOARD_KEEPER_FIELD_NUMBER: _ClassVar[int]
    GESTURES_FIELD_NUMBER: _ClassVar[int]
    MOOD_LIGHTING_FIELD_NUMBER: _ClassVar[int]
    mode: BackgroundMode
    blur_strength: int
    background_id: str
    studio_light: int
    skin_smoothing: int
    auto_tidy: bool
    privacy_guard: bool
    whiteboard_keeper: bool
    gestures: bool
    mood_lighting: bool
    def __init__(self, mode: _Optional[_Union[BackgroundMode, str]] = ..., blur_strength: _Optional[int] = ..., background_id: _Optional[str] = ..., studio_light: _Optional[int] = ..., skin_smoothing: _Optional[int] = ..., auto_tidy: bool = ..., privacy_guard: bool = ..., whiteboard_keeper: bool = ..., gestures: bool = ..., mood_lighting: bool = ...) -> None: ...

class GetBackgroundSettingsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetBackgroundSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: BackgroundSettings
    def __init__(self, settings: _Optional[_Union[BackgroundSettings, _Mapping]] = ...) -> None: ...

class SetBackgroundSettingsRequest(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: BackgroundSettings
    def __init__(self, settings: _Optional[_Union[BackgroundSettings, _Mapping]] = ...) -> None: ...

class SetBackgroundSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: BackgroundSettings
    def __init__(self, settings: _Optional[_Union[BackgroundSettings, _Mapping]] = ...) -> None: ...

class ListBackgroundsRequest(_message.Message):
    __slots__ = ("workspace_id", "client_safe_only")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CLIENT_SAFE_ONLY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    client_safe_only: bool
    def __init__(self, workspace_id: _Optional[str] = ..., client_safe_only: bool = ...) -> None: ...

class ListBackgroundsResponse(_message.Message):
    __slots__ = ("backgrounds",)
    BACKGROUNDS_FIELD_NUMBER: _ClassVar[int]
    backgrounds: _containers.RepeatedCompositeFieldContainer[Background]
    def __init__(self, backgrounds: _Optional[_Iterable[_Union[Background, _Mapping]]] = ...) -> None: ...

class UploadBackgroundRequest(_message.Message):
    __slots__ = ("workspace_id", "name", "data", "mime_type", "brand", "client_safe")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    BRAND_FIELD_NUMBER: _ClassVar[int]
    CLIENT_SAFE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    name: str
    data: bytes
    mime_type: str
    brand: bool
    client_safe: bool
    def __init__(self, workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., data: _Optional[bytes] = ..., mime_type: _Optional[str] = ..., brand: bool = ..., client_safe: bool = ...) -> None: ...

class UploadBackgroundResponse(_message.Message):
    __slots__ = ("background",)
    BACKGROUND_FIELD_NUMBER: _ClassVar[int]
    background: Background
    def __init__(self, background: _Optional[_Union[Background, _Mapping]] = ...) -> None: ...

class DeleteBackgroundRequest(_message.Message):
    __slots__ = ("background_id",)
    BACKGROUND_ID_FIELD_NUMBER: _ClassVar[int]
    background_id: str
    def __init__(self, background_id: _Optional[str] = ...) -> None: ...

class DeleteBackgroundResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GenerateBackgroundRequest(_message.Message):
    __slots__ = ("workspace_id", "prompt", "brand")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    BRAND_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    prompt: str
    brand: bool
    def __init__(self, workspace_id: _Optional[str] = ..., prompt: _Optional[str] = ..., brand: bool = ...) -> None: ...

class GenerateBackgroundResponse(_message.Message):
    __slots__ = ("background",)
    BACKGROUND_FIELD_NUMBER: _ClassVar[int]
    background: Background
    def __init__(self, background: _Optional[_Union[Background, _Mapping]] = ...) -> None: ...

class SpeakerPoint(_message.Message):
    __slots__ = ("user_id", "guest_id", "name", "role", "point", "at")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    POINT_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    guest_id: str
    name: str
    role: str
    point: str
    at: _timestamp_pb2.Timestamp
    def __init__(self, user_id: _Optional[str] = ..., guest_id: _Optional[str] = ..., name: _Optional[str] = ..., role: _Optional[str] = ..., point: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ContextCard(_message.Message):
    __slots__ = ("id", "kind", "ref_id", "title", "excerpt", "image_url", "speaker_user_id", "speaker_guest_id", "phrase", "at", "visible_to")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    REF_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    EXCERPT_FIELD_NUMBER: _ClassVar[int]
    IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    PHRASE_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    VISIBLE_TO_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: ContextKind
    ref_id: str
    title: str
    excerpt: str
    image_url: str
    speaker_user_id: str
    speaker_guest_id: str
    phrase: str
    at: _timestamp_pb2.Timestamp
    visible_to: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[_Union[ContextKind, str]] = ..., ref_id: _Optional[str] = ..., title: _Optional[str] = ..., excerpt: _Optional[str] = ..., image_url: _Optional[str] = ..., speaker_user_id: _Optional[str] = ..., speaker_guest_id: _Optional[str] = ..., phrase: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., visible_to: _Optional[_Iterable[str]] = ...) -> None: ...

class Mood(_message.Message):
    __slots__ = ("energy", "tone", "quiet_seconds", "nudge", "warmth")
    ENERGY_FIELD_NUMBER: _ClassVar[int]
    TONE_FIELD_NUMBER: _ClassVar[int]
    QUIET_SECONDS_FIELD_NUMBER: _ClassVar[int]
    NUDGE_FIELD_NUMBER: _ClassVar[int]
    WARMTH_FIELD_NUMBER: _ClassVar[int]
    energy: int
    tone: str
    quiet_seconds: int
    nudge: str
    warmth: int
    def __init__(self, energy: _Optional[int] = ..., tone: _Optional[str] = ..., quiet_seconds: _Optional[int] = ..., nudge: _Optional[str] = ..., warmth: _Optional[int] = ...) -> None: ...

class LiveLayers(_message.Message):
    __slots__ = ("think_tank_id", "speakers", "context", "agenda", "mood", "ribbon")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKERS_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    AGENDA_FIELD_NUMBER: _ClassVar[int]
    MOOD_FIELD_NUMBER: _ClassVar[int]
    RIBBON_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    speakers: _containers.RepeatedCompositeFieldContainer[SpeakerPoint]
    context: _containers.RepeatedCompositeFieldContainer[ContextCard]
    agenda: _containers.RepeatedCompositeFieldContainer[AgendaItem]
    mood: Mood
    ribbon: _containers.RepeatedCompositeFieldContainer[TaskCandidate]
    def __init__(self, think_tank_id: _Optional[str] = ..., speakers: _Optional[_Iterable[_Union[SpeakerPoint, _Mapping]]] = ..., context: _Optional[_Iterable[_Union[ContextCard, _Mapping]]] = ..., agenda: _Optional[_Iterable[_Union[AgendaItem, _Mapping]]] = ..., mood: _Optional[_Union[Mood, _Mapping]] = ..., ribbon: _Optional[_Iterable[_Union[TaskCandidate, _Mapping]]] = ...) -> None: ...

class GetLiveLayersRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class GetLiveLayersResponse(_message.Message):
    __slots__ = ("layers",)
    LAYERS_FIELD_NUMBER: _ClassVar[int]
    layers: LiveLayers
    def __init__(self, layers: _Optional[_Union[LiveLayers, _Mapping]] = ...) -> None: ...

class SetAgendaRequest(_message.Message):
    __slots__ = ("think_tank_id", "items")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    items: _containers.RepeatedCompositeFieldContainer[AgendaItem]
    def __init__(self, think_tank_id: _Optional[str] = ..., items: _Optional[_Iterable[_Union[AgendaItem, _Mapping]]] = ...) -> None: ...

class SetAgendaResponse(_message.Message):
    __slots__ = ("think_tank",)
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class SetSubtitlesLanguageRequest(_message.Message):
    __slots__ = ("think_tank_id", "language")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    language: str
    def __init__(self, think_tank_id: _Optional[str] = ..., language: _Optional[str] = ...) -> None: ...

class SetSubtitlesLanguageResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class TranslatedLine(_message.Message):
    __slots__ = ("segment_id", "speaker_user_id", "speaker_guest_id", "speaker_name", "language", "text")
    SEGMENT_ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_NAME_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    segment_id: str
    speaker_user_id: str
    speaker_guest_id: str
    speaker_name: str
    language: str
    text: str
    def __init__(self, segment_id: _Optional[str] = ..., speaker_user_id: _Optional[str] = ..., speaker_guest_id: _Optional[str] = ..., speaker_name: _Optional[str] = ..., language: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class SendWhiteboardSnapshotRequest(_message.Message):
    __slots__ = ("think_tank_id", "image", "mime_type")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    image: bytes
    mime_type: str
    def __init__(self, think_tank_id: _Optional[str] = ..., image: _Optional[bytes] = ..., mime_type: _Optional[str] = ...) -> None: ...

class SendWhiteboardSnapshotResponse(_message.Message):
    __slots__ = ("text",)
    TEXT_FIELD_NUMBER: _ClassVar[int]
    text: str
    def __init__(self, text: _Optional[str] = ...) -> None: ...

class SendScreenFrameRequest(_message.Message):
    __slots__ = ("think_tank_id", "image", "mime_type")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    IMAGE_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    image: bytes
    mime_type: str
    def __init__(self, think_tank_id: _Optional[str] = ..., image: _Optional[bytes] = ..., mime_type: _Optional[str] = ...) -> None: ...

class SendScreenFrameResponse(_message.Message):
    __slots__ = ("read",)
    READ_FIELD_NUMBER: _ClassVar[int]
    read: bool
    def __init__(self, read: bool = ...) -> None: ...

class ShareBoardRequest(_message.Message):
    __slots__ = ("think_tank_id", "board_id", "frame_id")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    board_id: str
    frame_id: str
    def __init__(self, think_tank_id: _Optional[str] = ..., board_id: _Optional[str] = ..., frame_id: _Optional[str] = ...) -> None: ...

class ShareBoardResponse(_message.Message):
    __slots__ = ("think_tank",)
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class StopSharingBoardRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class StopSharingBoardResponse(_message.Message):
    __slots__ = ("think_tank",)
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class ShareAssetRequest(_message.Message):
    __slots__ = ("think_tank_id", "asset_id")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    asset_id: str
    def __init__(self, think_tank_id: _Optional[str] = ..., asset_id: _Optional[str] = ...) -> None: ...

class ShareAssetResponse(_message.Message):
    __slots__ = ("think_tank",)
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class StopSharingAssetRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class StopSharingAssetResponse(_message.Message):
    __slots__ = ("think_tank",)
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class SeekSharedAssetRequest(_message.Message):
    __slots__ = ("think_tank_id", "position_ms", "playing")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    POSITION_MS_FIELD_NUMBER: _ClassVar[int]
    PLAYING_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    position_ms: int
    playing: bool
    def __init__(self, think_tank_id: _Optional[str] = ..., position_ms: _Optional[int] = ..., playing: bool = ...) -> None: ...

class SeekSharedAssetResponse(_message.Message):
    __slots__ = ("think_tank",)
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ...) -> None: ...

class AskSharedAssetRequest(_message.Message):
    __slots__ = ("think_tank_id", "question")
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    question: str
    def __init__(self, think_tank_id: _Optional[str] = ..., question: _Optional[str] = ...) -> None: ...

class AskSharedAssetResponse(_message.Message):
    __slots__ = ("think_tank", "found", "answer")
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    FOUND_FIELD_NUMBER: _ClassVar[int]
    ANSWER_FIELD_NUMBER: _ClassVar[int]
    think_tank: ThinkTank
    found: bool
    answer: str
    def __init__(self, think_tank: _Optional[_Union[ThinkTank, _Mapping]] = ..., found: bool = ..., answer: _Optional[str] = ...) -> None: ...

class RecapCard(_message.Message):
    __slots__ = ("user_id", "guest_id", "name", "said", "todos")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SAID_FIELD_NUMBER: _ClassVar[int]
    TODOS_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    guest_id: str
    name: str
    said: _containers.RepeatedScalarFieldContainer[str]
    todos: _containers.RepeatedCompositeFieldContainer[MeetingTodo]
    def __init__(self, user_id: _Optional[str] = ..., guest_id: _Optional[str] = ..., name: _Optional[str] = ..., said: _Optional[_Iterable[str]] = ..., todos: _Optional[_Iterable[_Union[MeetingTodo, _Mapping]]] = ...) -> None: ...

class GetRecapRequest(_message.Message):
    __slots__ = ("think_tank_id",)
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    think_tank_id: str
    def __init__(self, think_tank_id: _Optional[str] = ...) -> None: ...

class GetRecapResponse(_message.Message):
    __slots__ = ("cards", "summary")
    CARDS_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    cards: _containers.RepeatedCompositeFieldContainer[RecapCard]
    summary: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, cards: _Optional[_Iterable[_Union[RecapCard, _Mapping]]] = ..., summary: _Optional[_Iterable[str]] = ...) -> None: ...

class ListCalendarConnectionsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListCalendarConnectionsResponse(_message.Message):
    __slots__ = ("connections",)
    CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    connections: _containers.RepeatedCompositeFieldContainer[CalendarConnection]
    def __init__(self, connections: _Optional[_Iterable[_Union[CalendarConnection, _Mapping]]] = ...) -> None: ...

class DisconnectCalendarRequest(_message.Message):
    __slots__ = ("connection_id",)
    CONNECTION_ID_FIELD_NUMBER: _ClassVar[int]
    connection_id: str
    def __init__(self, connection_id: _Optional[str] = ...) -> None: ...

class DisconnectCalendarResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
