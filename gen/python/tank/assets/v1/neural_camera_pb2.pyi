from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class LiveNote(_message.Message):
    __slots__ = ("at_ms", "kind", "text")
    AT_MS_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    at_ms: int
    kind: str
    text: str
    def __init__(self, at_ms: _Optional[int] = ..., kind: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class LiveCommand(_message.Message):
    __slots__ = ("at_ms", "kind", "value")
    AT_MS_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    at_ms: int
    kind: str
    value: str
    def __init__(self, at_ms: _Optional[int] = ..., kind: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...

class ShotListItem(_message.Message):
    __slots__ = ("text", "seen", "seen_at_ms")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    SEEN_FIELD_NUMBER: _ClassVar[int]
    SEEN_AT_MS_FIELD_NUMBER: _ClassVar[int]
    text: str
    seen: bool
    seen_at_ms: int
    def __init__(self, text: _Optional[str] = ..., seen: bool = ..., seen_at_ms: _Optional[int] = ...) -> None: ...

class ScriptLine(_message.Message):
    __slots__ = ("index", "covered", "fluffed")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    COVERED_FIELD_NUMBER: _ClassVar[int]
    FLUFFED_FIELD_NUMBER: _ClassVar[int]
    index: int
    covered: bool
    fluffed: bool
    def __init__(self, index: _Optional[int] = ..., covered: bool = ..., fluffed: bool = ...) -> None: ...

class StartTakeRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "shot_list", "script", "previous_asset_id", "mode", "shoot_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SHOT_LIST_FIELD_NUMBER: _ClassVar[int]
    SCRIPT_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    SHOOT_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    shot_list: _containers.RepeatedScalarFieldContainer[str]
    script: str
    previous_asset_id: str
    mode: str
    shoot_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., shot_list: _Optional[_Iterable[str]] = ..., script: _Optional[str] = ..., previous_asset_id: _Optional[str] = ..., mode: _Optional[str] = ..., shoot_id: _Optional[str] = ...) -> None: ...

class StartTakeResponse(_message.Message):
    __slots__ = ("take_id", "shots", "ghost_url", "shoot_id")
    TAKE_ID_FIELD_NUMBER: _ClassVar[int]
    SHOTS_FIELD_NUMBER: _ClassVar[int]
    GHOST_URL_FIELD_NUMBER: _ClassVar[int]
    SHOOT_ID_FIELD_NUMBER: _ClassVar[int]
    take_id: str
    shots: _containers.RepeatedCompositeFieldContainer[ShotListItem]
    ghost_url: str
    shoot_id: str
    def __init__(self, take_id: _Optional[str] = ..., shots: _Optional[_Iterable[_Union[ShotListItem, _Mapping]]] = ..., ghost_url: _Optional[str] = ..., shoot_id: _Optional[str] = ...) -> None: ...

class TakeTickRequest(_message.Message):
    __slots__ = ("take_id", "at_ms", "text", "frame_jpeg")
    TAKE_ID_FIELD_NUMBER: _ClassVar[int]
    AT_MS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FRAME_JPEG_FIELD_NUMBER: _ClassVar[int]
    take_id: str
    at_ms: int
    text: str
    frame_jpeg: bytes
    def __init__(self, take_id: _Optional[str] = ..., at_ms: _Optional[int] = ..., text: _Optional[str] = ..., frame_jpeg: _Optional[bytes] = ...) -> None: ...

class TakeTickResponse(_message.Message):
    __slots__ = ("notes", "commands", "shots", "lines", "follow_up", "whisper", "missing_angle", "other_cameras")
    NOTES_FIELD_NUMBER: _ClassVar[int]
    COMMANDS_FIELD_NUMBER: _ClassVar[int]
    SHOTS_FIELD_NUMBER: _ClassVar[int]
    LINES_FIELD_NUMBER: _ClassVar[int]
    FOLLOW_UP_FIELD_NUMBER: _ClassVar[int]
    WHISPER_FIELD_NUMBER: _ClassVar[int]
    MISSING_ANGLE_FIELD_NUMBER: _ClassVar[int]
    OTHER_CAMERAS_FIELD_NUMBER: _ClassVar[int]
    notes: _containers.RepeatedCompositeFieldContainer[LiveNote]
    commands: _containers.RepeatedCompositeFieldContainer[LiveCommand]
    shots: _containers.RepeatedCompositeFieldContainer[ShotListItem]
    lines: _containers.RepeatedCompositeFieldContainer[ScriptLine]
    follow_up: str
    whisper: str
    missing_angle: str
    other_cameras: int
    def __init__(self, notes: _Optional[_Iterable[_Union[LiveNote, _Mapping]]] = ..., commands: _Optional[_Iterable[_Union[LiveCommand, _Mapping]]] = ..., shots: _Optional[_Iterable[_Union[ShotListItem, _Mapping]]] = ..., lines: _Optional[_Iterable[_Union[ScriptLine, _Mapping]]] = ..., follow_up: _Optional[str] = ..., whisper: _Optional[str] = ..., missing_angle: _Optional[str] = ..., other_cameras: _Optional[int] = ...) -> None: ...

class ScoutSpot(_message.Message):
    __slots__ = ("at_ms", "place", "light", "noise", "power", "best_angle")
    AT_MS_FIELD_NUMBER: _ClassVar[int]
    PLACE_FIELD_NUMBER: _ClassVar[int]
    LIGHT_FIELD_NUMBER: _ClassVar[int]
    NOISE_FIELD_NUMBER: _ClassVar[int]
    POWER_FIELD_NUMBER: _ClassVar[int]
    BEST_ANGLE_FIELD_NUMBER: _ClassVar[int]
    at_ms: int
    place: str
    light: str
    noise: str
    power: _containers.RepeatedScalarFieldContainer[str]
    best_angle: str
    def __init__(self, at_ms: _Optional[int] = ..., place: _Optional[str] = ..., light: _Optional[str] = ..., noise: _Optional[str] = ..., power: _Optional[_Iterable[str]] = ..., best_angle: _Optional[str] = ...) -> None: ...

class ScoutPlan(_message.Message):
    __slots__ = ("spots", "shot_list", "summary")
    SPOTS_FIELD_NUMBER: _ClassVar[int]
    SHOT_LIST_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    spots: _containers.RepeatedCompositeFieldContainer[ScoutSpot]
    shot_list: _containers.RepeatedScalarFieldContainer[str]
    summary: str
    def __init__(self, spots: _Optional[_Iterable[_Union[ScoutSpot, _Mapping]]] = ..., shot_list: _Optional[_Iterable[str]] = ..., summary: _Optional[str] = ...) -> None: ...

class TakeScore(_message.Message):
    __slots__ = ("energy", "delivery", "filler_words", "eyes_on_lens", "overall", "summary")
    ENERGY_FIELD_NUMBER: _ClassVar[int]
    DELIVERY_FIELD_NUMBER: _ClassVar[int]
    FILLER_WORDS_FIELD_NUMBER: _ClassVar[int]
    EYES_ON_LENS_FIELD_NUMBER: _ClassVar[int]
    OVERALL_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    energy: float
    delivery: float
    filler_words: int
    eyes_on_lens: float
    overall: float
    summary: str
    def __init__(self, energy: _Optional[float] = ..., delivery: _Optional[float] = ..., filler_words: _Optional[int] = ..., eyes_on_lens: _Optional[float] = ..., overall: _Optional[float] = ..., summary: _Optional[str] = ...) -> None: ...

class FinishTakeRequest(_message.Message):
    __slots__ = ("take_id", "asset_id")
    TAKE_ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    take_id: str
    asset_id: str
    def __init__(self, take_id: _Optional[str] = ..., asset_id: _Optional[str] = ...) -> None: ...

class FinishTakeResponse(_message.Message):
    __slots__ = ("score", "notes", "best_take", "scout")
    SCORE_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    BEST_TAKE_FIELD_NUMBER: _ClassVar[int]
    SCOUT_FIELD_NUMBER: _ClassVar[int]
    score: TakeScore
    notes: _containers.RepeatedCompositeFieldContainer[LiveNote]
    best_take: bool
    scout: ScoutPlan
    def __init__(self, score: _Optional[_Union[TakeScore, _Mapping]] = ..., notes: _Optional[_Iterable[_Union[LiveNote, _Mapping]]] = ..., best_take: bool = ..., scout: _Optional[_Union[ScoutPlan, _Mapping]] = ...) -> None: ...
