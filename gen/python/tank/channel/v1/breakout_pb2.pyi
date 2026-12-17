from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class BreakoutMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BREAKOUT_MODE_UNSPECIFIED: _ClassVar[BreakoutMode]
    BREAKOUT_MODE_MOVE: _ClassVar[BreakoutMode]
    BREAKOUT_MODE_FORK: _ClassVar[BreakoutMode]

class BreakoutState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BREAKOUT_STATE_UNSPECIFIED: _ClassVar[BreakoutState]
    BREAKOUT_STATE_REQUESTED: _ClassVar[BreakoutState]
    BREAKOUT_STATE_APPROVED: _ClassVar[BreakoutState]
    BREAKOUT_STATE_RUNNING: _ClassVar[BreakoutState]
    BREAKOUT_STATE_DONE: _ClassVar[BreakoutState]
    BREAKOUT_STATE_FAILED: _ClassVar[BreakoutState]
    BREAKOUT_STATE_CANCELLED: _ClassVar[BreakoutState]
    BREAKOUT_STATE_DECLINED: _ClassVar[BreakoutState]
BREAKOUT_MODE_UNSPECIFIED: BreakoutMode
BREAKOUT_MODE_MOVE: BreakoutMode
BREAKOUT_MODE_FORK: BreakoutMode
BREAKOUT_STATE_UNSPECIFIED: BreakoutState
BREAKOUT_STATE_REQUESTED: BreakoutState
BREAKOUT_STATE_APPROVED: BreakoutState
BREAKOUT_STATE_RUNNING: BreakoutState
BREAKOUT_STATE_DONE: BreakoutState
BREAKOUT_STATE_FAILED: BreakoutState
BREAKOUT_STATE_CANCELLED: BreakoutState
BREAKOUT_STATE_DECLINED: BreakoutState

class BreakoutPart(_message.Message):
    __slots__ = ("kind", "total", "done")
    KIND_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    DONE_FIELD_NUMBER: _ClassVar[int]
    kind: str
    total: int
    done: int
    def __init__(self, kind: _Optional[str] = ..., total: _Optional[int] = ..., done: _Optional[int] = ...) -> None: ...

class BreakoutJob(_message.Message):
    __slots__ = ("id", "channel_id", "channel_name", "source_workspace_id", "target_workspace_id", "target_workspace_name", "mode", "state", "requested_by", "approved_by", "stay_connected", "parts", "bytes_total", "bytes_copied", "estimated_cost_cents", "error", "created_at", "started_at", "finished_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_NAME_FIELD_NUMBER: _ClassVar[int]
    SOURCE_WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_WORKSPACE_NAME_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_BY_FIELD_NUMBER: _ClassVar[int]
    APPROVED_BY_FIELD_NUMBER: _ClassVar[int]
    STAY_CONNECTED_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    BYTES_TOTAL_FIELD_NUMBER: _ClassVar[int]
    BYTES_COPIED_FIELD_NUMBER: _ClassVar[int]
    ESTIMATED_COST_CENTS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    FINISHED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    channel_id: str
    channel_name: str
    source_workspace_id: str
    target_workspace_id: str
    target_workspace_name: str
    mode: BreakoutMode
    state: BreakoutState
    requested_by: str
    approved_by: str
    stay_connected: bool
    parts: _containers.RepeatedCompositeFieldContainer[BreakoutPart]
    bytes_total: int
    bytes_copied: int
    estimated_cost_cents: int
    error: str
    created_at: _timestamp_pb2.Timestamp
    started_at: _timestamp_pb2.Timestamp
    finished_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., channel_id: _Optional[str] = ..., channel_name: _Optional[str] = ..., source_workspace_id: _Optional[str] = ..., target_workspace_id: _Optional[str] = ..., target_workspace_name: _Optional[str] = ..., mode: _Optional[_Union[BreakoutMode, str]] = ..., state: _Optional[_Union[BreakoutState, str]] = ..., requested_by: _Optional[str] = ..., approved_by: _Optional[str] = ..., stay_connected: bool = ..., parts: _Optional[_Iterable[_Union[BreakoutPart, _Mapping]]] = ..., bytes_total: _Optional[int] = ..., bytes_copied: _Optional[int] = ..., estimated_cost_cents: _Optional[int] = ..., error: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., finished_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class RequestBreakoutRequest(_message.Message):
    __slots__ = ("channel_id", "mode", "target_workspace_id", "target_workspace_name", "stay_connected")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    TARGET_WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TARGET_WORKSPACE_NAME_FIELD_NUMBER: _ClassVar[int]
    STAY_CONNECTED_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    mode: BreakoutMode
    target_workspace_id: str
    target_workspace_name: str
    stay_connected: bool
    def __init__(self, channel_id: _Optional[str] = ..., mode: _Optional[_Union[BreakoutMode, str]] = ..., target_workspace_id: _Optional[str] = ..., target_workspace_name: _Optional[str] = ..., stay_connected: bool = ...) -> None: ...

class RequestBreakoutResponse(_message.Message):
    __slots__ = ("job",)
    JOB_FIELD_NUMBER: _ClassVar[int]
    job: BreakoutJob
    def __init__(self, job: _Optional[_Union[BreakoutJob, _Mapping]] = ...) -> None: ...

class EstimateBreakoutRequest(_message.Message):
    __slots__ = ("channel_id", "mode")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    mode: BreakoutMode
    def __init__(self, channel_id: _Optional[str] = ..., mode: _Optional[_Union[BreakoutMode, str]] = ...) -> None: ...

class EstimateBreakoutResponse(_message.Message):
    __slots__ = ("parts", "bytes_total", "estimated_cost_cents")
    PARTS_FIELD_NUMBER: _ClassVar[int]
    BYTES_TOTAL_FIELD_NUMBER: _ClassVar[int]
    ESTIMATED_COST_CENTS_FIELD_NUMBER: _ClassVar[int]
    parts: _containers.RepeatedCompositeFieldContainer[BreakoutPart]
    bytes_total: int
    estimated_cost_cents: int
    def __init__(self, parts: _Optional[_Iterable[_Union[BreakoutPart, _Mapping]]] = ..., bytes_total: _Optional[int] = ..., estimated_cost_cents: _Optional[int] = ...) -> None: ...

class DecideBreakoutRequest(_message.Message):
    __slots__ = ("job_id", "approve")
    JOB_ID_FIELD_NUMBER: _ClassVar[int]
    APPROVE_FIELD_NUMBER: _ClassVar[int]
    job_id: str
    approve: bool
    def __init__(self, job_id: _Optional[str] = ..., approve: bool = ...) -> None: ...

class DecideBreakoutResponse(_message.Message):
    __slots__ = ("job",)
    JOB_FIELD_NUMBER: _ClassVar[int]
    job: BreakoutJob
    def __init__(self, job: _Optional[_Union[BreakoutJob, _Mapping]] = ...) -> None: ...

class CancelBreakoutRequest(_message.Message):
    __slots__ = ("job_id",)
    JOB_ID_FIELD_NUMBER: _ClassVar[int]
    job_id: str
    def __init__(self, job_id: _Optional[str] = ...) -> None: ...

class CancelBreakoutResponse(_message.Message):
    __slots__ = ("job",)
    JOB_FIELD_NUMBER: _ClassVar[int]
    job: BreakoutJob
    def __init__(self, job: _Optional[_Union[BreakoutJob, _Mapping]] = ...) -> None: ...

class GetBreakoutRequest(_message.Message):
    __slots__ = ("job_id",)
    JOB_ID_FIELD_NUMBER: _ClassVar[int]
    job_id: str
    def __init__(self, job_id: _Optional[str] = ...) -> None: ...

class GetBreakoutResponse(_message.Message):
    __slots__ = ("job",)
    JOB_FIELD_NUMBER: _ClassVar[int]
    job: BreakoutJob
    def __init__(self, job: _Optional[_Union[BreakoutJob, _Mapping]] = ...) -> None: ...

class ListBreakoutsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class ListBreakoutsResponse(_message.Message):
    __slots__ = ("jobs",)
    JOBS_FIELD_NUMBER: _ClassVar[int]
    jobs: _containers.RepeatedCompositeFieldContainer[BreakoutJob]
    def __init__(self, jobs: _Optional[_Iterable[_Union[BreakoutJob, _Mapping]]] = ...) -> None: ...
