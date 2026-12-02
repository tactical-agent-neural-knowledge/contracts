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

class RecordingState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RECORDING_STATE_UNSPECIFIED: _ClassVar[RecordingState]
    RECORDING_STATE_NONE: _ClassVar[RecordingState]
    RECORDING_STATE_RECORDING: _ClassVar[RecordingState]
    RECORDING_STATE_PROCESSING: _ClassVar[RecordingState]
    RECORDING_STATE_READY: _ClassVar[RecordingState]
    RECORDING_STATE_FAILED: _ClassVar[RecordingState]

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
THINK_TANK_STATE_UNSPECIFIED: ThinkTankState
THINK_TANK_STATE_LIVE: ThinkTankState
THINK_TANK_STATE_ENDED: ThinkTankState
RECORDING_STATE_UNSPECIFIED: RecordingState
RECORDING_STATE_NONE: RecordingState
RECORDING_STATE_RECORDING: RecordingState
RECORDING_STATE_PROCESSING: RecordingState
RECORDING_STATE_READY: RecordingState
RECORDING_STATE_FAILED: RecordingState
TASK_CANDIDATE_STATUS_UNSPECIFIED: TaskCandidateStatus
TASK_CANDIDATE_STATUS_PROPOSED: TaskCandidateStatus
TASK_CANDIDATE_STATUS_APPROVED: TaskCandidateStatus
TASK_CANDIDATE_STATUS_DECLINED: TaskCandidateStatus
TASK_CANDIDATE_STATUS_CREATED: TaskCandidateStatus
TASK_CANDIDATE_DECISION_UNSPECIFIED: TaskCandidateDecision
TASK_CANDIDATE_DECISION_APPROVE: TaskCandidateDecision
TASK_CANDIDATE_DECISION_DECLINE: TaskCandidateDecision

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
    __slots__ = ("id", "workspace_id", "channel_id", "title", "room_name", "started_by", "state", "started_at", "ended_at", "participants", "locked", "recording", "neural_enabled", "scheduled_id")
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
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., room_name: _Optional[str] = ..., started_by: _Optional[str] = ..., state: _Optional[_Union[ThinkTankState, str]] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ended_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., participants: _Optional[_Iterable[_Union[ThinkTankParticipant, _Mapping]]] = ..., locked: bool = ..., recording: _Optional[_Union[Recording, _Mapping]] = ..., neural_enabled: bool = ..., scheduled_id: _Optional[str] = ...) -> None: ...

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
    __slots__ = ("state", "started_by", "started_at", "stopped_at", "duration_seconds", "skipped_reason", "failure_reason")
    STATE_FIELD_NUMBER: _ClassVar[int]
    STARTED_BY_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    STOPPED_AT_FIELD_NUMBER: _ClassVar[int]
    DURATION_SECONDS_FIELD_NUMBER: _ClassVar[int]
    SKIPPED_REASON_FIELD_NUMBER: _ClassVar[int]
    FAILURE_REASON_FIELD_NUMBER: _ClassVar[int]
    state: RecordingState
    started_by: str
    started_at: _timestamp_pb2.Timestamp
    stopped_at: _timestamp_pb2.Timestamp
    duration_seconds: int
    skipped_reason: str
    failure_reason: str
    def __init__(self, state: _Optional[_Union[RecordingState, str]] = ..., started_by: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., stopped_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., duration_seconds: _Optional[int] = ..., skipped_reason: _Optional[str] = ..., failure_reason: _Optional[str] = ...) -> None: ...

class TranscriptSegment(_message.Message):
    __slots__ = ("id", "speaker_user_id", "speaker_name", "start_ms", "end_ms", "text")
    ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_NAME_FIELD_NUMBER: _ClassVar[int]
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    id: str
    speaker_user_id: str
    speaker_name: str
    start_ms: int
    end_ms: int
    text: str
    def __init__(self, id: _Optional[str] = ..., speaker_user_id: _Optional[str] = ..., speaker_name: _Optional[str] = ..., start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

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
