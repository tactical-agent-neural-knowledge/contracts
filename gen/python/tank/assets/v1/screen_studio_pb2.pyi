from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.assets.v1 import assets_pb2 as _assets_pb2
from tank.assets.v1 import neural_edit_pb2 as _neural_edit_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class RecordingInput(_message.Message):
    __slots__ = ("kind", "file_id", "source_label", "width", "height", "fps", "offset_ms")
    KIND_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_LABEL_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    FPS_FIELD_NUMBER: _ClassVar[int]
    OFFSET_MS_FIELD_NUMBER: _ClassVar[int]
    kind: str
    file_id: str
    source_label: str
    width: int
    height: int
    fps: int
    offset_ms: int
    def __init__(self, kind: _Optional[str] = ..., file_id: _Optional[str] = ..., source_label: _Optional[str] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., fps: _Optional[int] = ..., offset_ms: _Optional[int] = ...) -> None: ...

class CursorEvent(_message.Message):
    __slots__ = ("t_ms", "kind", "x", "y", "key", "cursor")
    T_MS_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    t_ms: int
    kind: str
    x: float
    y: float
    key: str
    cursor: str
    def __init__(self, t_ms: _Optional[int] = ..., kind: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ..., key: _Optional[str] = ..., cursor: _Optional[str] = ...) -> None: ...

class Region(_message.Message):
    __slots__ = ("x", "y", "w", "h")
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    x: float
    y: float
    w: float
    h: float
    def __init__(self, x: _Optional[float] = ..., y: _Optional[float] = ..., w: _Optional[float] = ..., h: _Optional[float] = ...) -> None: ...

class RecordingSession(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "title", "state", "inputs", "duration_ms", "region", "asset_id", "cursor_event_count", "created_at", "error")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    INPUTS_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    CURSOR_EVENT_COUNT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    title: str
    state: str
    inputs: _containers.RepeatedCompositeFieldContainer[RecordingInput]
    duration_ms: int
    region: Region
    asset_id: str
    cursor_event_count: int
    created_at: _timestamp_pb2.Timestamp
    error: str
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., state: _Optional[str] = ..., inputs: _Optional[_Iterable[_Union[RecordingInput, _Mapping]]] = ..., duration_ms: _Optional[int] = ..., region: _Optional[_Union[Region, _Mapping]] = ..., asset_id: _Optional[str] = ..., cursor_event_count: _Optional[int] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., error: _Optional[str] = ...) -> None: ...

class StartRecordingRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "title", "region")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    title: str
    region: Region
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., region: _Optional[_Union[Region, _Mapping]] = ...) -> None: ...

class StartRecordingResponse(_message.Message):
    __slots__ = ("session",)
    SESSION_FIELD_NUMBER: _ClassVar[int]
    session: RecordingSession
    def __init__(self, session: _Optional[_Union[RecordingSession, _Mapping]] = ...) -> None: ...

class FinishRecordingRequest(_message.Message):
    __slots__ = ("session_id", "inputs", "duration_ms", "cursor")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    INPUTS_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    inputs: _containers.RepeatedCompositeFieldContainer[RecordingInput]
    duration_ms: int
    cursor: _containers.RepeatedCompositeFieldContainer[CursorEvent]
    def __init__(self, session_id: _Optional[str] = ..., inputs: _Optional[_Iterable[_Union[RecordingInput, _Mapping]]] = ..., duration_ms: _Optional[int] = ..., cursor: _Optional[_Iterable[_Union[CursorEvent, _Mapping]]] = ...) -> None: ...

class FinishRecordingResponse(_message.Message):
    __slots__ = ("session",)
    SESSION_FIELD_NUMBER: _ClassVar[int]
    session: RecordingSession
    def __init__(self, session: _Optional[_Union[RecordingSession, _Mapping]] = ...) -> None: ...

class GetRecordingRequest(_message.Message):
    __slots__ = ("session_id",)
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    def __init__(self, session_id: _Optional[str] = ...) -> None: ...

class GetRecordingResponse(_message.Message):
    __slots__ = ("session",)
    SESSION_FIELD_NUMBER: _ClassVar[int]
    session: RecordingSession
    def __init__(self, session: _Optional[_Union[RecordingSession, _Mapping]] = ...) -> None: ...

class GetCursorTrackRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class GetCursorTrackResponse(_message.Message):
    __slots__ = ("events",)
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    events: _containers.RepeatedCompositeFieldContainer[CursorEvent]
    def __init__(self, events: _Optional[_Iterable[_Union[CursorEvent, _Mapping]]] = ...) -> None: ...

class ImportSlidesRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "file_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    file_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., file_id: _Optional[str] = ...) -> None: ...

class ImportSlidesResponse(_message.Message):
    __slots__ = ("collection_id", "asset_ids", "notes")
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    collection_id: str
    asset_ids: _containers.RepeatedScalarFieldContainer[str]
    notes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, collection_id: _Optional[str] = ..., asset_ids: _Optional[_Iterable[str]] = ..., notes: _Optional[_Iterable[str]] = ...) -> None: ...

class Keyframe(_message.Message):
    __slots__ = ("t_ms", "value", "ease")
    T_MS_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    EASE_FIELD_NUMBER: _ClassVar[int]
    t_ms: int
    value: float
    ease: str
    def __init__(self, t_ms: _Optional[int] = ..., value: _Optional[float] = ..., ease: _Optional[str] = ...) -> None: ...

class Animation(_message.Message):
    __slots__ = ("property", "keys")
    PROPERTY_FIELD_NUMBER: _ClassVar[int]
    KEYS_FIELD_NUMBER: _ClassVar[int]
    property: str
    keys: _containers.RepeatedCompositeFieldContainer[Keyframe]
    def __init__(self, property: _Optional[str] = ..., keys: _Optional[_Iterable[_Union[Keyframe, _Mapping]]] = ...) -> None: ...

class ClipEffect(_message.Message):
    __slots__ = ("kind", "params", "start_ms", "end_ms")
    class ParamsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    KIND_FIELD_NUMBER: _ClassVar[int]
    PARAMS_FIELD_NUMBER: _ClassVar[int]
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    kind: str
    params: _containers.ScalarMap[str, str]
    start_ms: int
    end_ms: int
    def __init__(self, kind: _Optional[str] = ..., params: _Optional[_Mapping[str, str]] = ..., start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ...) -> None: ...

class Overlay(_message.Message):
    __slots__ = ("id", "kind", "start_ms", "end_ms", "box", "text", "style", "fill", "stroke", "font", "font_size", "file_id", "variant", "animations", "enter", "exit")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    BOX_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    STYLE_FIELD_NUMBER: _ClassVar[int]
    FILL_FIELD_NUMBER: _ClassVar[int]
    STROKE_FIELD_NUMBER: _ClassVar[int]
    FONT_FIELD_NUMBER: _ClassVar[int]
    FONT_SIZE_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    VARIANT_FIELD_NUMBER: _ClassVar[int]
    ANIMATIONS_FIELD_NUMBER: _ClassVar[int]
    ENTER_FIELD_NUMBER: _ClassVar[int]
    EXIT_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: str
    start_ms: int
    end_ms: int
    box: Region
    text: str
    style: str
    fill: str
    stroke: str
    font: str
    font_size: float
    file_id: str
    variant: str
    animations: _containers.RepeatedCompositeFieldContainer[Animation]
    enter: str
    exit: str
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[str] = ..., start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., box: _Optional[_Union[Region, _Mapping]] = ..., text: _Optional[str] = ..., style: _Optional[str] = ..., fill: _Optional[str] = ..., stroke: _Optional[str] = ..., font: _Optional[str] = ..., font_size: _Optional[float] = ..., file_id: _Optional[str] = ..., variant: _Optional[str] = ..., animations: _Optional[_Iterable[_Union[Animation, _Mapping]]] = ..., enter: _Optional[str] = ..., exit: _Optional[str] = ...) -> None: ...

class CameraMove(_message.Message):
    __slots__ = ("start_ms", "end_ms", "to", "ease", "auto")
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    EASE_FIELD_NUMBER: _ClassVar[int]
    AUTO_FIELD_NUMBER: _ClassVar[int]
    start_ms: int
    end_ms: int
    to: Region
    ease: str
    auto: bool
    def __init__(self, start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., to: _Optional[_Union[Region, _Mapping]] = ..., ease: _Optional[str] = ..., auto: bool = ...) -> None: ...

class CursorStyle(_message.Message):
    __slots__ = ("scale", "highlight", "highlight_color", "spotlight", "magnify", "click_effect", "click_sound", "smoothing", "custom_cursor_file_id", "hide", "hide_idle_ms")
    SCALE_FIELD_NUMBER: _ClassVar[int]
    HIGHLIGHT_FIELD_NUMBER: _ClassVar[int]
    HIGHLIGHT_COLOR_FIELD_NUMBER: _ClassVar[int]
    SPOTLIGHT_FIELD_NUMBER: _ClassVar[int]
    MAGNIFY_FIELD_NUMBER: _ClassVar[int]
    CLICK_EFFECT_FIELD_NUMBER: _ClassVar[int]
    CLICK_SOUND_FIELD_NUMBER: _ClassVar[int]
    SMOOTHING_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_CURSOR_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    HIDE_FIELD_NUMBER: _ClassVar[int]
    HIDE_IDLE_MS_FIELD_NUMBER: _ClassVar[int]
    scale: float
    highlight: bool
    highlight_color: str
    spotlight: bool
    magnify: bool
    click_effect: str
    click_sound: bool
    smoothing: float
    custom_cursor_file_id: str
    hide: bool
    hide_idle_ms: int
    def __init__(self, scale: _Optional[float] = ..., highlight: bool = ..., highlight_color: _Optional[str] = ..., spotlight: bool = ..., magnify: bool = ..., click_effect: _Optional[str] = ..., click_sound: bool = ..., smoothing: _Optional[float] = ..., custom_cursor_file_id: _Optional[str] = ..., hide: bool = ..., hide_idle_ms: _Optional[int] = ...) -> None: ...

class Background(_message.Message):
    __slots__ = ("kind", "colors", "file_id", "padding", "corner_radius", "shadow")
    KIND_FIELD_NUMBER: _ClassVar[int]
    COLORS_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    PADDING_FIELD_NUMBER: _ClassVar[int]
    CORNER_RADIUS_FIELD_NUMBER: _ClassVar[int]
    SHADOW_FIELD_NUMBER: _ClassVar[int]
    kind: str
    colors: _containers.RepeatedScalarFieldContainer[str]
    file_id: str
    padding: float
    corner_radius: float
    shadow: bool
    def __init__(self, kind: _Optional[str] = ..., colors: _Optional[_Iterable[str]] = ..., file_id: _Optional[str] = ..., padding: _Optional[float] = ..., corner_radius: _Optional[float] = ..., shadow: bool = ...) -> None: ...

class Transition(_message.Message):
    __slots__ = ("kind", "from_clip_id", "to_clip_id", "duration_ms")
    KIND_FIELD_NUMBER: _ClassVar[int]
    FROM_CLIP_ID_FIELD_NUMBER: _ClassVar[int]
    TO_CLIP_ID_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    kind: str
    from_clip_id: str
    to_clip_id: str
    duration_ms: int
    def __init__(self, kind: _Optional[str] = ..., from_clip_id: _Optional[str] = ..., to_clip_id: _Optional[str] = ..., duration_ms: _Optional[int] = ...) -> None: ...

class SequenceClip(_message.Message):
    __slots__ = ("id", "track_id", "asset_id", "in_ms", "out_ms", "start_ms", "speed", "volume", "effects", "animations", "cursor")
    ID_FIELD_NUMBER: _ClassVar[int]
    TRACK_ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    IN_MS_FIELD_NUMBER: _ClassVar[int]
    OUT_MS_FIELD_NUMBER: _ClassVar[int]
    START_MS_FIELD_NUMBER: _ClassVar[int]
    SPEED_FIELD_NUMBER: _ClassVar[int]
    VOLUME_FIELD_NUMBER: _ClassVar[int]
    EFFECTS_FIELD_NUMBER: _ClassVar[int]
    ANIMATIONS_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    id: str
    track_id: str
    asset_id: str
    in_ms: int
    out_ms: int
    start_ms: int
    speed: float
    volume: float
    effects: _containers.RepeatedCompositeFieldContainer[ClipEffect]
    animations: _containers.RepeatedCompositeFieldContainer[Animation]
    cursor: CursorStyle
    def __init__(self, id: _Optional[str] = ..., track_id: _Optional[str] = ..., asset_id: _Optional[str] = ..., in_ms: _Optional[int] = ..., out_ms: _Optional[int] = ..., start_ms: _Optional[int] = ..., speed: _Optional[float] = ..., volume: _Optional[float] = ..., effects: _Optional[_Iterable[_Union[ClipEffect, _Mapping]]] = ..., animations: _Optional[_Iterable[_Union[Animation, _Mapping]]] = ..., cursor: _Optional[_Union[CursorStyle, _Mapping]] = ...) -> None: ...

class SequenceTrack(_message.Message):
    __slots__ = ("id", "kind", "name", "mute", "effects")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MUTE_FIELD_NUMBER: _ClassVar[int]
    EFFECTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: str
    name: str
    mute: bool
    effects: _containers.RepeatedCompositeFieldContainer[ClipEffect]
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[str] = ..., name: _Optional[str] = ..., mute: bool = ..., effects: _Optional[_Iterable[_Union[ClipEffect, _Mapping]]] = ...) -> None: ...

class CaptionStyle(_message.Message):
    __slots__ = ("mode", "font", "font_size", "color", "highlight_color", "background", "position", "max_words_per_line", "language")
    MODE_FIELD_NUMBER: _ClassVar[int]
    FONT_FIELD_NUMBER: _ClassVar[int]
    FONT_SIZE_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    HIGHLIGHT_COLOR_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    MAX_WORDS_PER_LINE_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    mode: str
    font: str
    font_size: float
    color: str
    highlight_color: str
    background: str
    position: str
    max_words_per_line: int
    language: str
    def __init__(self, mode: _Optional[str] = ..., font: _Optional[str] = ..., font_size: _Optional[float] = ..., color: _Optional[str] = ..., highlight_color: _Optional[str] = ..., background: _Optional[str] = ..., position: _Optional[str] = ..., max_words_per_line: _Optional[int] = ..., language: _Optional[str] = ...) -> None: ...

class Sequence(_message.Message):
    __slots__ = ("width", "height", "fps", "tracks", "clips", "transitions", "overlays", "camera", "background", "captions", "brand_kit_id")
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    FPS_FIELD_NUMBER: _ClassVar[int]
    TRACKS_FIELD_NUMBER: _ClassVar[int]
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    TRANSITIONS_FIELD_NUMBER: _ClassVar[int]
    OVERLAYS_FIELD_NUMBER: _ClassVar[int]
    CAMERA_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_FIELD_NUMBER: _ClassVar[int]
    CAPTIONS_FIELD_NUMBER: _ClassVar[int]
    BRAND_KIT_ID_FIELD_NUMBER: _ClassVar[int]
    width: int
    height: int
    fps: int
    tracks: _containers.RepeatedCompositeFieldContainer[SequenceTrack]
    clips: _containers.RepeatedCompositeFieldContainer[SequenceClip]
    transitions: _containers.RepeatedCompositeFieldContainer[Transition]
    overlays: _containers.RepeatedCompositeFieldContainer[Overlay]
    camera: _containers.RepeatedCompositeFieldContainer[CameraMove]
    background: Background
    captions: CaptionStyle
    brand_kit_id: str
    def __init__(self, width: _Optional[int] = ..., height: _Optional[int] = ..., fps: _Optional[int] = ..., tracks: _Optional[_Iterable[_Union[SequenceTrack, _Mapping]]] = ..., clips: _Optional[_Iterable[_Union[SequenceClip, _Mapping]]] = ..., transitions: _Optional[_Iterable[_Union[Transition, _Mapping]]] = ..., overlays: _Optional[_Iterable[_Union[Overlay, _Mapping]]] = ..., camera: _Optional[_Iterable[_Union[CameraMove, _Mapping]]] = ..., background: _Optional[_Union[Background, _Mapping]] = ..., captions: _Optional[_Union[CaptionStyle, _Mapping]] = ..., brand_kit_id: _Optional[str] = ...) -> None: ...

class ExportPreset(_message.Message):
    __slots__ = ("id", "name", "format", "width", "height", "fps", "video_kbps", "audio_kbps", "burn_captions")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    FPS_FIELD_NUMBER: _ClassVar[int]
    VIDEO_KBPS_FIELD_NUMBER: _ClassVar[int]
    AUDIO_KBPS_FIELD_NUMBER: _ClassVar[int]
    BURN_CAPTIONS_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    format: str
    width: int
    height: int
    fps: int
    video_kbps: int
    audio_kbps: int
    burn_captions: bool
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., format: _Optional[str] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., fps: _Optional[int] = ..., video_kbps: _Optional[int] = ..., audio_kbps: _Optional[int] = ..., burn_captions: bool = ...) -> None: ...

class RenderSequenceRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "title", "sequence", "preset_id", "version_of_asset_id", "board_id", "object_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_FIELD_NUMBER: _ClassVar[int]
    PRESET_ID_FIELD_NUMBER: _ClassVar[int]
    VERSION_OF_ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    title: str
    sequence: Sequence
    preset_id: str
    version_of_asset_id: str
    board_id: str
    object_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., sequence: _Optional[_Union[Sequence, _Mapping]] = ..., preset_id: _Optional[str] = ..., version_of_asset_id: _Optional[str] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ...) -> None: ...

class RenderSequenceResponse(_message.Message):
    __slots__ = ("job",)
    JOB_FIELD_NUMBER: _ClassVar[int]
    job: _assets_pb2.RenderJob
    def __init__(self, job: _Optional[_Union[_assets_pb2.RenderJob, _Mapping]] = ...) -> None: ...

class ListExportPresetsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListExportPresetsResponse(_message.Message):
    __slots__ = ("presets",)
    PRESETS_FIELD_NUMBER: _ClassVar[int]
    presets: _containers.RepeatedCompositeFieldContainer[ExportPreset]
    def __init__(self, presets: _Optional[_Iterable[_Union[ExportPreset, _Mapping]]] = ...) -> None: ...

class TranscriptWord(_message.Message):
    __slots__ = ("start_ms", "end_ms", "text", "flag")
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FLAG_FIELD_NUMBER: _ClassVar[int]
    start_ms: int
    end_ms: int
    text: str
    flag: str
    def __init__(self, start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., text: _Optional[str] = ..., flag: _Optional[str] = ...) -> None: ...

class GetWordsRequest(_message.Message):
    __slots__ = ("asset_id", "min_pause_ms")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    MIN_PAUSE_MS_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    min_pause_ms: int
    def __init__(self, asset_id: _Optional[str] = ..., min_pause_ms: _Optional[int] = ...) -> None: ...

class GetWordsResponse(_message.Message):
    __slots__ = ("words",)
    WORDS_FIELD_NUMBER: _ClassVar[int]
    words: _containers.RepeatedCompositeFieldContainer[TranscriptWord]
    def __init__(self, words: _Optional[_Iterable[_Union[TranscriptWord, _Mapping]]] = ...) -> None: ...

class EditByTextRequest(_message.Message):
    __slots__ = ("asset_id", "cut_ranges", "remove_fillers", "remove_hesitations", "keep_pause_ms")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    CUT_RANGES_FIELD_NUMBER: _ClassVar[int]
    REMOVE_FILLERS_FIELD_NUMBER: _ClassVar[int]
    REMOVE_HESITATIONS_FIELD_NUMBER: _ClassVar[int]
    KEEP_PAUSE_MS_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    cut_ranges: _containers.RepeatedScalarFieldContainer[int]
    remove_fillers: bool
    remove_hesitations: bool
    keep_pause_ms: int
    def __init__(self, asset_id: _Optional[str] = ..., cut_ranges: _Optional[_Iterable[int]] = ..., remove_fillers: bool = ..., remove_hesitations: bool = ..., keep_pause_ms: _Optional[int] = ...) -> None: ...

class EditByTextResponse(_message.Message):
    __slots__ = ("clips", "removed_ms", "fillers_removed")
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    REMOVED_MS_FIELD_NUMBER: _ClassVar[int]
    FILLERS_REMOVED_FIELD_NUMBER: _ClassVar[int]
    clips: _containers.RepeatedCompositeFieldContainer[_assets_pb2.CutClip]
    removed_ms: int
    fillers_removed: int
    def __init__(self, clips: _Optional[_Iterable[_Union[_assets_pb2.CutClip, _Mapping]]] = ..., removed_ms: _Optional[int] = ..., fillers_removed: _Optional[int] = ...) -> None: ...

class SuggestAudioRequest(_message.Message):
    __slots__ = ("sequence",)
    SEQUENCE_FIELD_NUMBER: _ClassVar[int]
    sequence: Sequence
    def __init__(self, sequence: _Optional[_Union[Sequence, _Mapping]] = ...) -> None: ...

class AudioSuggestion(_message.Message):
    __slots__ = ("clip_id", "effects", "why")
    CLIP_ID_FIELD_NUMBER: _ClassVar[int]
    EFFECTS_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    clip_id: str
    effects: _containers.RepeatedCompositeFieldContainer[ClipEffect]
    why: str
    def __init__(self, clip_id: _Optional[str] = ..., effects: _Optional[_Iterable[_Union[ClipEffect, _Mapping]]] = ..., why: _Optional[str] = ...) -> None: ...

class SuggestAudioResponse(_message.Message):
    __slots__ = ("suggestions",)
    SUGGESTIONS_FIELD_NUMBER: _ClassVar[int]
    suggestions: _containers.RepeatedCompositeFieldContainer[AudioSuggestion]
    def __init__(self, suggestions: _Optional[_Iterable[_Union[AudioSuggestion, _Mapping]]] = ...) -> None: ...

class CaptionCue(_message.Message):
    __slots__ = ("start_ms", "end_ms", "text", "words")
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    WORDS_FIELD_NUMBER: _ClassVar[int]
    start_ms: int
    end_ms: int
    text: str
    words: _containers.RepeatedCompositeFieldContainer[TranscriptWord]
    def __init__(self, start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., text: _Optional[str] = ..., words: _Optional[_Iterable[_Union[TranscriptWord, _Mapping]]] = ...) -> None: ...

class MakeCaptionsRequest(_message.Message):
    __slots__ = ("asset_id", "language", "max_chars_per_line")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    MAX_CHARS_PER_LINE_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    language: str
    max_chars_per_line: int
    def __init__(self, asset_id: _Optional[str] = ..., language: _Optional[str] = ..., max_chars_per_line: _Optional[int] = ...) -> None: ...

class MakeCaptionsResponse(_message.Message):
    __slots__ = ("cues", "language")
    CUES_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    cues: _containers.RepeatedCompositeFieldContainer[CaptionCue]
    language: str
    def __init__(self, cues: _Optional[_Iterable[_Union[CaptionCue, _Mapping]]] = ..., language: _Optional[str] = ...) -> None: ...

class WriteScriptRequest(_message.Message):
    __slots__ = ("workspace_id", "brief", "target_seconds", "style", "slide_asset_ids")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BRIEF_FIELD_NUMBER: _ClassVar[int]
    TARGET_SECONDS_FIELD_NUMBER: _ClassVar[int]
    STYLE_FIELD_NUMBER: _ClassVar[int]
    SLIDE_ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    brief: str
    target_seconds: int
    style: str
    slide_asset_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, workspace_id: _Optional[str] = ..., brief: _Optional[str] = ..., target_seconds: _Optional[int] = ..., style: _Optional[str] = ..., slide_asset_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ScriptBeat(_message.Message):
    __slots__ = ("narration", "on_screen", "seconds", "slide_asset_id")
    NARRATION_FIELD_NUMBER: _ClassVar[int]
    ON_SCREEN_FIELD_NUMBER: _ClassVar[int]
    SECONDS_FIELD_NUMBER: _ClassVar[int]
    SLIDE_ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    narration: str
    on_screen: str
    seconds: int
    slide_asset_id: str
    def __init__(self, narration: _Optional[str] = ..., on_screen: _Optional[str] = ..., seconds: _Optional[int] = ..., slide_asset_id: _Optional[str] = ...) -> None: ...

class WriteScriptResponse(_message.Message):
    __slots__ = ("title", "beats")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BEATS_FIELD_NUMBER: _ClassVar[int]
    title: str
    beats: _containers.RepeatedCompositeFieldContainer[ScriptBeat]
    def __init__(self, title: _Optional[str] = ..., beats: _Optional[_Iterable[_Union[ScriptBeat, _Mapping]]] = ...) -> None: ...

class TranslateTextRequest(_message.Message):
    __slots__ = ("workspace_id", "texts", "language")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEXTS_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    texts: _containers.RepeatedScalarFieldContainer[str]
    language: str
    def __init__(self, workspace_id: _Optional[str] = ..., texts: _Optional[_Iterable[str]] = ..., language: _Optional[str] = ...) -> None: ...

class TranslateTextResponse(_message.Message):
    __slots__ = ("texts",)
    TEXTS_FIELD_NUMBER: _ClassVar[int]
    texts: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, texts: _Optional[_Iterable[str]] = ...) -> None: ...

class MakeChaptersRequest(_message.Message):
    __slots__ = ("asset_id", "with_title")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    WITH_TITLE_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    with_title: bool
    def __init__(self, asset_id: _Optional[str] = ..., with_title: bool = ...) -> None: ...

class MakeChaptersResponse(_message.Message):
    __slots__ = ("chapters", "title", "description")
    CHAPTERS_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    chapters: _containers.RepeatedCompositeFieldContainer[_neural_edit_pb2.Chapter]
    title: str
    description: str
    def __init__(self, chapters: _Optional[_Iterable[_Union[_neural_edit_pb2.Chapter, _Mapping]]] = ..., title: _Optional[str] = ..., description: _Optional[str] = ...) -> None: ...

class SetChaptersRequest(_message.Message):
    __slots__ = ("asset_id", "chapters")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    CHAPTERS_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    chapters: _containers.RepeatedCompositeFieldContainer[_neural_edit_pb2.Chapter]
    def __init__(self, asset_id: _Optional[str] = ..., chapters: _Optional[_Iterable[_Union[_neural_edit_pb2.Chapter, _Mapping]]] = ...) -> None: ...

class SetChaptersResponse(_message.Message):
    __slots__ = ("chapters",)
    CHAPTERS_FIELD_NUMBER: _ClassVar[int]
    chapters: _containers.RepeatedCompositeFieldContainer[_neural_edit_pb2.Chapter]
    def __init__(self, chapters: _Optional[_Iterable[_Union[_neural_edit_pb2.Chapter, _Mapping]]] = ...) -> None: ...

class QuizQuestion(_message.Message):
    __slots__ = ("id", "kind", "text", "choices", "correct", "feedback_right", "feedback_wrong")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    CHOICES_FIELD_NUMBER: _ClassVar[int]
    CORRECT_FIELD_NUMBER: _ClassVar[int]
    FEEDBACK_RIGHT_FIELD_NUMBER: _ClassVar[int]
    FEEDBACK_WRONG_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: str
    text: str
    choices: _containers.RepeatedScalarFieldContainer[str]
    correct: _containers.RepeatedScalarFieldContainer[int]
    feedback_right: str
    feedback_wrong: str
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[str] = ..., text: _Optional[str] = ..., choices: _Optional[_Iterable[str]] = ..., correct: _Optional[_Iterable[int]] = ..., feedback_right: _Optional[str] = ..., feedback_wrong: _Optional[str] = ...) -> None: ...

class Quiz(_message.Message):
    __slots__ = ("id", "asset_id", "title", "at_ms", "questions", "required", "show_answers")
    ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AT_MS_FIELD_NUMBER: _ClassVar[int]
    QUESTIONS_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_FIELD_NUMBER: _ClassVar[int]
    SHOW_ANSWERS_FIELD_NUMBER: _ClassVar[int]
    id: str
    asset_id: str
    title: str
    at_ms: int
    questions: _containers.RepeatedCompositeFieldContainer[QuizQuestion]
    required: bool
    show_answers: bool
    def __init__(self, id: _Optional[str] = ..., asset_id: _Optional[str] = ..., title: _Optional[str] = ..., at_ms: _Optional[int] = ..., questions: _Optional[_Iterable[_Union[QuizQuestion, _Mapping]]] = ..., required: bool = ..., show_answers: bool = ...) -> None: ...

class Hotspot(_message.Message):
    __slots__ = ("id", "asset_id", "start_ms", "end_ms", "box", "label", "action", "seek_ms", "url")
    ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    BOX_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    SEEK_MS_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    id: str
    asset_id: str
    start_ms: int
    end_ms: int
    box: Region
    label: str
    action: str
    seek_ms: int
    url: str
    def __init__(self, id: _Optional[str] = ..., asset_id: _Optional[str] = ..., start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., box: _Optional[_Union[Region, _Mapping]] = ..., label: _Optional[str] = ..., action: _Optional[str] = ..., seek_ms: _Optional[int] = ..., url: _Optional[str] = ...) -> None: ...

class GetInteractivityRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class GetInteractivityResponse(_message.Message):
    __slots__ = ("quizzes", "hotspots", "chapters")
    QUIZZES_FIELD_NUMBER: _ClassVar[int]
    HOTSPOTS_FIELD_NUMBER: _ClassVar[int]
    CHAPTERS_FIELD_NUMBER: _ClassVar[int]
    quizzes: _containers.RepeatedCompositeFieldContainer[Quiz]
    hotspots: _containers.RepeatedCompositeFieldContainer[Hotspot]
    chapters: _containers.RepeatedCompositeFieldContainer[_neural_edit_pb2.Chapter]
    def __init__(self, quizzes: _Optional[_Iterable[_Union[Quiz, _Mapping]]] = ..., hotspots: _Optional[_Iterable[_Union[Hotspot, _Mapping]]] = ..., chapters: _Optional[_Iterable[_Union[_neural_edit_pb2.Chapter, _Mapping]]] = ...) -> None: ...

class SetInteractivityRequest(_message.Message):
    __slots__ = ("asset_id", "quizzes", "hotspots")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    QUIZZES_FIELD_NUMBER: _ClassVar[int]
    HOTSPOTS_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    quizzes: _containers.RepeatedCompositeFieldContainer[Quiz]
    hotspots: _containers.RepeatedCompositeFieldContainer[Hotspot]
    def __init__(self, asset_id: _Optional[str] = ..., quizzes: _Optional[_Iterable[_Union[Quiz, _Mapping]]] = ..., hotspots: _Optional[_Iterable[_Union[Hotspot, _Mapping]]] = ...) -> None: ...

class SetInteractivityResponse(_message.Message):
    __slots__ = ("quizzes", "hotspots")
    QUIZZES_FIELD_NUMBER: _ClassVar[int]
    HOTSPOTS_FIELD_NUMBER: _ClassVar[int]
    quizzes: _containers.RepeatedCompositeFieldContainer[Quiz]
    hotspots: _containers.RepeatedCompositeFieldContainer[Hotspot]
    def __init__(self, quizzes: _Optional[_Iterable[_Union[Quiz, _Mapping]]] = ..., hotspots: _Optional[_Iterable[_Union[Hotspot, _Mapping]]] = ...) -> None: ...

class DraftQuizRequest(_message.Message):
    __slots__ = ("asset_id", "questions")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    QUESTIONS_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    questions: int
    def __init__(self, asset_id: _Optional[str] = ..., questions: _Optional[int] = ...) -> None: ...

class DraftQuizResponse(_message.Message):
    __slots__ = ("quizzes",)
    QUIZZES_FIELD_NUMBER: _ClassVar[int]
    quizzes: _containers.RepeatedCompositeFieldContainer[Quiz]
    def __init__(self, quizzes: _Optional[_Iterable[_Union[Quiz, _Mapping]]] = ...) -> None: ...

class QuizAnswer(_message.Message):
    __slots__ = ("question_id", "choices", "text")
    QUESTION_ID_FIELD_NUMBER: _ClassVar[int]
    CHOICES_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    question_id: str
    choices: _containers.RepeatedScalarFieldContainer[int]
    text: str
    def __init__(self, question_id: _Optional[str] = ..., choices: _Optional[_Iterable[int]] = ..., text: _Optional[str] = ...) -> None: ...

class SubmitQuizRequest(_message.Message):
    __slots__ = ("quiz_id", "review_session", "answers", "viewer_name", "viewer_email")
    QUIZ_ID_FIELD_NUMBER: _ClassVar[int]
    REVIEW_SESSION_FIELD_NUMBER: _ClassVar[int]
    ANSWERS_FIELD_NUMBER: _ClassVar[int]
    VIEWER_NAME_FIELD_NUMBER: _ClassVar[int]
    VIEWER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    quiz_id: str
    review_session: str
    answers: _containers.RepeatedCompositeFieldContainer[QuizAnswer]
    viewer_name: str
    viewer_email: str
    def __init__(self, quiz_id: _Optional[str] = ..., review_session: _Optional[str] = ..., answers: _Optional[_Iterable[_Union[QuizAnswer, _Mapping]]] = ..., viewer_name: _Optional[str] = ..., viewer_email: _Optional[str] = ...) -> None: ...

class SubmitQuizResponse(_message.Message):
    __slots__ = ("right", "total", "feedback")
    RIGHT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    FEEDBACK_FIELD_NUMBER: _ClassVar[int]
    right: int
    total: int
    feedback: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, right: _Optional[int] = ..., total: _Optional[int] = ..., feedback: _Optional[_Iterable[str]] = ...) -> None: ...

class QuizResultRow(_message.Message):
    __slots__ = ("viewer_name", "viewer_email", "quiz_id", "right", "total", "at", "watched")
    VIEWER_NAME_FIELD_NUMBER: _ClassVar[int]
    VIEWER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    QUIZ_ID_FIELD_NUMBER: _ClassVar[int]
    RIGHT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    WATCHED_FIELD_NUMBER: _ClassVar[int]
    viewer_name: str
    viewer_email: str
    quiz_id: str
    right: int
    total: int
    at: _timestamp_pb2.Timestamp
    watched: float
    def __init__(self, viewer_name: _Optional[str] = ..., viewer_email: _Optional[str] = ..., quiz_id: _Optional[str] = ..., right: _Optional[int] = ..., total: _Optional[int] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., watched: _Optional[float] = ...) -> None: ...

class ListQuizResultsRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class ListQuizResultsResponse(_message.Message):
    __slots__ = ("rows", "csv")
    ROWS_FIELD_NUMBER: _ClassVar[int]
    CSV_FIELD_NUMBER: _ClassVar[int]
    rows: _containers.RepeatedCompositeFieldContainer[QuizResultRow]
    csv: str
    def __init__(self, rows: _Optional[_Iterable[_Union[QuizResultRow, _Mapping]]] = ..., csv: _Optional[str] = ...) -> None: ...

class BrandKit(_message.Message):
    __slots__ = ("id", "workspace_id", "name", "colors", "heading_font", "body_font", "logo_file_id", "styles", "intro_template_id", "outro_template_id", "captions", "background")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    COLORS_FIELD_NUMBER: _ClassVar[int]
    HEADING_FONT_FIELD_NUMBER: _ClassVar[int]
    BODY_FONT_FIELD_NUMBER: _ClassVar[int]
    LOGO_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    STYLES_FIELD_NUMBER: _ClassVar[int]
    INTRO_TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    OUTRO_TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    CAPTIONS_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    name: str
    colors: _containers.RepeatedScalarFieldContainer[str]
    heading_font: str
    body_font: str
    logo_file_id: str
    styles: _containers.RepeatedCompositeFieldContainer[Overlay]
    intro_template_id: str
    outro_template_id: str
    captions: CaptionStyle
    background: Background
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., colors: _Optional[_Iterable[str]] = ..., heading_font: _Optional[str] = ..., body_font: _Optional[str] = ..., logo_file_id: _Optional[str] = ..., styles: _Optional[_Iterable[_Union[Overlay, _Mapping]]] = ..., intro_template_id: _Optional[str] = ..., outro_template_id: _Optional[str] = ..., captions: _Optional[_Union[CaptionStyle, _Mapping]] = ..., background: _Optional[_Union[Background, _Mapping]] = ...) -> None: ...

class Template(_message.Message):
    __slots__ = ("id", "workspace_id", "name", "kind", "sequence", "poster_url", "placeholders")
    class PlaceholdersEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SEQUENCE_FIELD_NUMBER: _ClassVar[int]
    POSTER_URL_FIELD_NUMBER: _ClassVar[int]
    PLACEHOLDERS_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    name: str
    kind: str
    sequence: Sequence
    poster_url: str
    placeholders: _containers.ScalarMap[str, str]
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., kind: _Optional[str] = ..., sequence: _Optional[_Union[Sequence, _Mapping]] = ..., poster_url: _Optional[str] = ..., placeholders: _Optional[_Mapping[str, str]] = ...) -> None: ...

class ListBrandKitsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListBrandKitsResponse(_message.Message):
    __slots__ = ("kits",)
    KITS_FIELD_NUMBER: _ClassVar[int]
    kits: _containers.RepeatedCompositeFieldContainer[BrandKit]
    def __init__(self, kits: _Optional[_Iterable[_Union[BrandKit, _Mapping]]] = ...) -> None: ...

class SetBrandKitRequest(_message.Message):
    __slots__ = ("kit",)
    KIT_FIELD_NUMBER: _ClassVar[int]
    kit: BrandKit
    def __init__(self, kit: _Optional[_Union[BrandKit, _Mapping]] = ...) -> None: ...

class SetBrandKitResponse(_message.Message):
    __slots__ = ("kit",)
    KIT_FIELD_NUMBER: _ClassVar[int]
    kit: BrandKit
    def __init__(self, kit: _Optional[_Union[BrandKit, _Mapping]] = ...) -> None: ...

class DeleteBrandKitRequest(_message.Message):
    __slots__ = ("kit_id",)
    KIT_ID_FIELD_NUMBER: _ClassVar[int]
    kit_id: str
    def __init__(self, kit_id: _Optional[str] = ...) -> None: ...

class DeleteBrandKitResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListTemplatesRequest(_message.Message):
    __slots__ = ("workspace_id", "kind")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    kind: str
    def __init__(self, workspace_id: _Optional[str] = ..., kind: _Optional[str] = ...) -> None: ...

class ListTemplatesResponse(_message.Message):
    __slots__ = ("templates",)
    TEMPLATES_FIELD_NUMBER: _ClassVar[int]
    templates: _containers.RepeatedCompositeFieldContainer[Template]
    def __init__(self, templates: _Optional[_Iterable[_Union[Template, _Mapping]]] = ...) -> None: ...

class SaveTemplateRequest(_message.Message):
    __slots__ = ("template",)
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    template: Template
    def __init__(self, template: _Optional[_Union[Template, _Mapping]] = ...) -> None: ...

class SaveTemplateResponse(_message.Message):
    __slots__ = ("template",)
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    template: Template
    def __init__(self, template: _Optional[_Union[Template, _Mapping]] = ...) -> None: ...

class DeleteTemplateRequest(_message.Message):
    __slots__ = ("template_id",)
    TEMPLATE_ID_FIELD_NUMBER: _ClassVar[int]
    template_id: str
    def __init__(self, template_id: _Optional[str] = ...) -> None: ...

class DeleteTemplateResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StockItem(_message.Message):
    __slots__ = ("id", "kind", "title", "preview_url", "duration_ms", "author", "licence", "source", "tags")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_URL_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    LICENCE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: str
    title: str
    preview_url: str
    duration_ms: int
    author: str
    licence: str
    source: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[str] = ..., title: _Optional[str] = ..., preview_url: _Optional[str] = ..., duration_ms: _Optional[int] = ..., author: _Optional[str] = ..., licence: _Optional[str] = ..., source: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ...) -> None: ...

class SearchStockRequest(_message.Message):
    __slots__ = ("workspace_id", "kind", "query", "limit", "cursor")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    kind: str
    query: str
    limit: int
    cursor: str
    def __init__(self, workspace_id: _Optional[str] = ..., kind: _Optional[str] = ..., query: _Optional[str] = ..., limit: _Optional[int] = ..., cursor: _Optional[str] = ...) -> None: ...

class SearchStockResponse(_message.Message):
    __slots__ = ("items", "next_cursor")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[StockItem]
    next_cursor: str
    def __init__(self, items: _Optional[_Iterable[_Union[StockItem, _Mapping]]] = ..., next_cursor: _Optional[str] = ...) -> None: ...

class AddStockRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "stock_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    STOCK_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    stock_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., stock_id: _Optional[str] = ...) -> None: ...

class AddStockResponse(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class MakeImageRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "prompt", "aspect", "brand_kit_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    ASPECT_FIELD_NUMBER: _ClassVar[int]
    BRAND_KIT_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    prompt: str
    aspect: str
    brand_kit_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., prompt: _Optional[str] = ..., aspect: _Optional[str] = ..., brand_kit_id: _Optional[str] = ...) -> None: ...

class MakeImageResponse(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...
