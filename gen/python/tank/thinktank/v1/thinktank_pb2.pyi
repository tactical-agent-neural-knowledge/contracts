from google.protobuf import timestamp_pb2 as _timestamp_pb2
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
THINK_TANK_STATE_UNSPECIFIED: ThinkTankState
THINK_TANK_STATE_LIVE: ThinkTankState
THINK_TANK_STATE_ENDED: ThinkTankState

class ThinkTankParticipant(_message.Message):
    __slots__ = ("user_id", "joined_at", "muted", "video_on", "sharing", "hand_raised", "is_host")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    JOINED_AT_FIELD_NUMBER: _ClassVar[int]
    MUTED_FIELD_NUMBER: _ClassVar[int]
    VIDEO_ON_FIELD_NUMBER: _ClassVar[int]
    SHARING_FIELD_NUMBER: _ClassVar[int]
    HAND_RAISED_FIELD_NUMBER: _ClassVar[int]
    IS_HOST_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    joined_at: _timestamp_pb2.Timestamp
    muted: bool
    video_on: bool
    sharing: bool
    hand_raised: bool
    is_host: bool
    def __init__(self, user_id: _Optional[str] = ..., joined_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., muted: bool = ..., video_on: bool = ..., sharing: bool = ..., hand_raised: bool = ..., is_host: bool = ...) -> None: ...

class ThinkTank(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "title", "room_name", "started_by", "state", "started_at", "ended_at", "participants", "locked")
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
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., room_name: _Optional[str] = ..., started_by: _Optional[str] = ..., state: _Optional[_Union[ThinkTankState, str]] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ended_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., participants: _Optional[_Iterable[_Union[ThinkTankParticipant, _Mapping]]] = ..., locked: bool = ...) -> None: ...

class StartThinkTankRequest(_message.Message):
    __slots__ = ("channel_id", "title", "audio_only")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AUDIO_ONLY_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    title: str
    audio_only: bool
    def __init__(self, channel_id: _Optional[str] = ..., title: _Optional[str] = ..., audio_only: bool = ...) -> None: ...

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
