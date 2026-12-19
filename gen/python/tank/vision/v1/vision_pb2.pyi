from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ReconstructMode(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RECONSTRUCT_MODE_UNSPECIFIED: _ClassVar[ReconstructMode]
    RECONSTRUCT_MODE_SINGLE: _ClassVar[ReconstructMode]
    RECONSTRUCT_MODE_MULTI: _ClassVar[ReconstructMode]
    RECONSTRUCT_MODE_VIDEO: _ClassVar[ReconstructMode]

class ReconstructState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RECONSTRUCT_STATE_UNSPECIFIED: _ClassVar[ReconstructState]
    RECONSTRUCT_STATE_QUEUED: _ClassVar[ReconstructState]
    RECONSTRUCT_STATE_READING: _ClassVar[ReconstructState]
    RECONSTRUCT_STATE_WAKING: _ClassVar[ReconstructState]
    RECONSTRUCT_STATE_SEGMENTING: _ClassVar[ReconstructState]
    RECONSTRUCT_STATE_BUILDING: _ClassVar[ReconstructState]
    RECONSTRUCT_STATE_FINISHING: _ClassVar[ReconstructState]
    RECONSTRUCT_STATE_DONE: _ClassVar[ReconstructState]
    RECONSTRUCT_STATE_FAILED: _ClassVar[ReconstructState]
RECONSTRUCT_MODE_UNSPECIFIED: ReconstructMode
RECONSTRUCT_MODE_SINGLE: ReconstructMode
RECONSTRUCT_MODE_MULTI: ReconstructMode
RECONSTRUCT_MODE_VIDEO: ReconstructMode
RECONSTRUCT_STATE_UNSPECIFIED: ReconstructState
RECONSTRUCT_STATE_QUEUED: ReconstructState
RECONSTRUCT_STATE_READING: ReconstructState
RECONSTRUCT_STATE_WAKING: ReconstructState
RECONSTRUCT_STATE_SEGMENTING: ReconstructState
RECONSTRUCT_STATE_BUILDING: ReconstructState
RECONSTRUCT_STATE_FINISHING: ReconstructState
RECONSTRUCT_STATE_DONE: ReconstructState
RECONSTRUCT_STATE_FAILED: ReconstructState

class SubjectPart(_message.Message):
    __slots__ = ("name", "box")
    NAME_FIELD_NUMBER: _ClassVar[int]
    BOX_FIELD_NUMBER: _ClassVar[int]
    name: str
    box: _containers.RepeatedScalarFieldContainer[float]
    def __init__(self, name: _Optional[str] = ..., box: _Optional[_Iterable[float]] = ...) -> None: ...

class ReconstructParams(_message.Message):
    __slots__ = ("subject", "category", "parts", "box", "visible_side", "size_min_m", "size_max_m", "size_axis", "colours", "materials", "confidence", "guessed", "coach")
    SUBJECT_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    BOX_FIELD_NUMBER: _ClassVar[int]
    VISIBLE_SIDE_FIELD_NUMBER: _ClassVar[int]
    SIZE_MIN_M_FIELD_NUMBER: _ClassVar[int]
    SIZE_MAX_M_FIELD_NUMBER: _ClassVar[int]
    SIZE_AXIS_FIELD_NUMBER: _ClassVar[int]
    COLOURS_FIELD_NUMBER: _ClassVar[int]
    MATERIALS_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    GUESSED_FIELD_NUMBER: _ClassVar[int]
    COACH_FIELD_NUMBER: _ClassVar[int]
    subject: str
    category: str
    parts: _containers.RepeatedCompositeFieldContainer[SubjectPart]
    box: _containers.RepeatedScalarFieldContainer[float]
    visible_side: str
    size_min_m: float
    size_max_m: float
    size_axis: str
    colours: _containers.RepeatedScalarFieldContainer[str]
    materials: _containers.RepeatedScalarFieldContainer[str]
    confidence: float
    guessed: str
    coach: str
    def __init__(self, subject: _Optional[str] = ..., category: _Optional[str] = ..., parts: _Optional[_Iterable[_Union[SubjectPart, _Mapping]]] = ..., box: _Optional[_Iterable[float]] = ..., visible_side: _Optional[str] = ..., size_min_m: _Optional[float] = ..., size_max_m: _Optional[float] = ..., size_axis: _Optional[str] = ..., colours: _Optional[_Iterable[str]] = ..., materials: _Optional[_Iterable[str]] = ..., confidence: _Optional[float] = ..., guessed: _Optional[str] = ..., coach: _Optional[str] = ...) -> None: ...

class ReadFrameRequest(_message.Message):
    __slots__ = ("workspace_id", "frame_jpeg", "hint")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    FRAME_JPEG_FIELD_NUMBER: _ClassVar[int]
    HINT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    frame_jpeg: bytes
    hint: str
    def __init__(self, workspace_id: _Optional[str] = ..., frame_jpeg: _Optional[bytes] = ..., hint: _Optional[str] = ...) -> None: ...

class ReadFrameResponse(_message.Message):
    __slots__ = ("params", "nothing_found")
    PARAMS_FIELD_NUMBER: _ClassVar[int]
    NOTHING_FOUND_FIELD_NUMBER: _ClassVar[int]
    params: ReconstructParams
    nothing_found: bool
    def __init__(self, params: _Optional[_Union[ReconstructParams, _Mapping]] = ..., nothing_found: bool = ...) -> None: ...

class StartReconstructionRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "mode", "file_ids", "frames_jpeg", "hint", "params")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    FRAMES_JPEG_FIELD_NUMBER: _ClassVar[int]
    HINT_FIELD_NUMBER: _ClassVar[int]
    PARAMS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    mode: ReconstructMode
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    frames_jpeg: _containers.RepeatedScalarFieldContainer[bytes]
    hint: str
    params: ReconstructParams
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., mode: _Optional[_Union[ReconstructMode, str]] = ..., file_ids: _Optional[_Iterable[str]] = ..., frames_jpeg: _Optional[_Iterable[bytes]] = ..., hint: _Optional[str] = ..., params: _Optional[_Union[ReconstructParams, _Mapping]] = ...) -> None: ...

class StartReconstructionResponse(_message.Message):
    __slots__ = ("reconstruction",)
    RECONSTRUCTION_FIELD_NUMBER: _ClassVar[int]
    reconstruction: Reconstruction
    def __init__(self, reconstruction: _Optional[_Union[Reconstruction, _Mapping]] = ...) -> None: ...

class Reconstruction(_message.Message):
    __slots__ = ("id", "workspace_id", "mode", "state", "progress", "params", "model_file_id", "splat_file_id", "preview_file_id", "size_m", "triangles", "error", "created_at", "finished_at", "board_id", "object_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    PARAMS_FIELD_NUMBER: _ClassVar[int]
    MODEL_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    SPLAT_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    SIZE_M_FIELD_NUMBER: _ClassVar[int]
    TRIANGLES_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    FINISHED_AT_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    mode: ReconstructMode
    state: ReconstructState
    progress: float
    params: ReconstructParams
    model_file_id: str
    splat_file_id: str
    preview_file_id: str
    size_m: _containers.RepeatedScalarFieldContainer[float]
    triangles: int
    error: str
    created_at: str
    finished_at: str
    board_id: str
    object_id: str
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., mode: _Optional[_Union[ReconstructMode, str]] = ..., state: _Optional[_Union[ReconstructState, str]] = ..., progress: _Optional[float] = ..., params: _Optional[_Union[ReconstructParams, _Mapping]] = ..., model_file_id: _Optional[str] = ..., splat_file_id: _Optional[str] = ..., preview_file_id: _Optional[str] = ..., size_m: _Optional[_Iterable[float]] = ..., triangles: _Optional[int] = ..., error: _Optional[str] = ..., created_at: _Optional[str] = ..., finished_at: _Optional[str] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ...) -> None: ...

class GetReconstructionRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetReconstructionResponse(_message.Message):
    __slots__ = ("reconstruction",)
    RECONSTRUCTION_FIELD_NUMBER: _ClassVar[int]
    reconstruction: Reconstruction
    def __init__(self, reconstruction: _Optional[_Union[Reconstruction, _Mapping]] = ...) -> None: ...

class WatchReconstructionRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class WatchReconstructionResponse(_message.Message):
    __slots__ = ("reconstruction",)
    RECONSTRUCTION_FIELD_NUMBER: _ClassVar[int]
    reconstruction: Reconstruction
    def __init__(self, reconstruction: _Optional[_Union[Reconstruction, _Mapping]] = ...) -> None: ...

class ListReconstructionsRequest(_message.Message):
    __slots__ = ("workspace_id", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListReconstructionsResponse(_message.Message):
    __slots__ = ("reconstructions",)
    RECONSTRUCTIONS_FIELD_NUMBER: _ClassVar[int]
    reconstructions: _containers.RepeatedCompositeFieldContainer[Reconstruction]
    def __init__(self, reconstructions: _Optional[_Iterable[_Union[Reconstruction, _Mapping]]] = ...) -> None: ...

class PlaceOnBoardRequest(_message.Message):
    __slots__ = ("id", "board_id", "x", "y")
    ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    id: str
    board_id: str
    x: float
    y: float
    def __init__(self, id: _Optional[str] = ..., board_id: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ...) -> None: ...

class PlaceOnBoardResponse(_message.Message):
    __slots__ = ("board_id", "frame_id", "object_id")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    frame_id: str
    object_id: str
    def __init__(self, board_id: _Optional[str] = ..., frame_id: _Optional[str] = ..., object_id: _Optional[str] = ...) -> None: ...
