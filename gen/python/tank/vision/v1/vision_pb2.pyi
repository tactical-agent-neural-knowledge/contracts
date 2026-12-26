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

class ModelFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MODEL_FORMAT_UNSPECIFIED: _ClassVar[ModelFormat]
    MODEL_FORMAT_STL: _ClassVar[ModelFormat]
    MODEL_FORMAT_STL_ASCII: _ClassVar[ModelFormat]
    MODEL_FORMAT_STL_WATERTIGHT: _ClassVar[ModelFormat]
    MODEL_FORMAT_OBJ: _ClassVar[ModelFormat]
    MODEL_FORMAT_PLY: _ClassVar[ModelFormat]
    MODEL_FORMAT_GLB: _ClassVar[ModelFormat]
    MODEL_FORMAT_GLTF: _ClassVar[ModelFormat]
    MODEL_FORMAT_FBX: _ClassVar[ModelFormat]
    MODEL_FORMAT_THREE_MF: _ClassVar[ModelFormat]
    MODEL_FORMAT_DXF: _ClassVar[ModelFormat]
    MODEL_FORMAT_USDZ: _ClassVar[ModelFormat]
    MODEL_FORMAT_VTK: _ClassVar[ModelFormat]
    MODEL_FORMAT_STEP: _ClassVar[ModelFormat]
    MODEL_FORMAT_IGES: _ClassVar[ModelFormat]
    MODEL_FORMAT_OFF: _ClassVar[ModelFormat]
    MODEL_FORMAT_DAE: _ClassVar[ModelFormat]

class LengthUnit(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LENGTH_UNIT_UNSPECIFIED: _ClassVar[LengthUnit]
    LENGTH_UNIT_M: _ClassVar[LengthUnit]
    LENGTH_UNIT_CM: _ClassVar[LengthUnit]
    LENGTH_UNIT_MM: _ClassVar[LengthUnit]
    LENGTH_UNIT_IN: _ClassVar[LengthUnit]
    LENGTH_UNIT_FT: _ClassVar[LengthUnit]

class ModelExportState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MODEL_EXPORT_STATE_UNSPECIFIED: _ClassVar[ModelExportState]
    MODEL_EXPORT_STATE_WORKING: _ClassVar[ModelExportState]
    MODEL_EXPORT_STATE_READY: _ClassVar[ModelExportState]
    MODEL_EXPORT_STATE_FAILED: _ClassVar[ModelExportState]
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
MODEL_FORMAT_UNSPECIFIED: ModelFormat
MODEL_FORMAT_STL: ModelFormat
MODEL_FORMAT_STL_ASCII: ModelFormat
MODEL_FORMAT_STL_WATERTIGHT: ModelFormat
MODEL_FORMAT_OBJ: ModelFormat
MODEL_FORMAT_PLY: ModelFormat
MODEL_FORMAT_GLB: ModelFormat
MODEL_FORMAT_GLTF: ModelFormat
MODEL_FORMAT_FBX: ModelFormat
MODEL_FORMAT_THREE_MF: ModelFormat
MODEL_FORMAT_DXF: ModelFormat
MODEL_FORMAT_USDZ: ModelFormat
MODEL_FORMAT_VTK: ModelFormat
MODEL_FORMAT_STEP: ModelFormat
MODEL_FORMAT_IGES: ModelFormat
MODEL_FORMAT_OFF: ModelFormat
MODEL_FORMAT_DAE: ModelFormat
LENGTH_UNIT_UNSPECIFIED: LengthUnit
LENGTH_UNIT_M: LengthUnit
LENGTH_UNIT_CM: LengthUnit
LENGTH_UNIT_MM: LengthUnit
LENGTH_UNIT_IN: LengthUnit
LENGTH_UNIT_FT: LengthUnit
MODEL_EXPORT_STATE_UNSPECIFIED: ModelExportState
MODEL_EXPORT_STATE_WORKING: ModelExportState
MODEL_EXPORT_STATE_READY: ModelExportState
MODEL_EXPORT_STATE_FAILED: ModelExportState

class SubjectPart(_message.Message):
    __slots__ = ("name", "box", "solid")
    NAME_FIELD_NUMBER: _ClassVar[int]
    BOX_FIELD_NUMBER: _ClassVar[int]
    SOLID_FIELD_NUMBER: _ClassVar[int]
    name: str
    box: _containers.RepeatedScalarFieldContainer[float]
    solid: bool
    def __init__(self, name: _Optional[str] = ..., box: _Optional[_Iterable[float]] = ..., solid: bool = ...) -> None: ...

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
    __slots__ = ("id", "workspace_id", "mode", "state", "progress", "params", "model_file_id", "splat_file_id", "preview_file_id", "size_m", "triangles", "error", "created_at", "finished_at", "board_id", "object_id", "scale_source", "asset_id", "surface_m2", "volume_m3", "watertight", "draft_model_file_id", "rough", "rough_note")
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
    SCALE_SOURCE_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    SURFACE_M2_FIELD_NUMBER: _ClassVar[int]
    VOLUME_M3_FIELD_NUMBER: _ClassVar[int]
    WATERTIGHT_FIELD_NUMBER: _ClassVar[int]
    DRAFT_MODEL_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    ROUGH_FIELD_NUMBER: _ClassVar[int]
    ROUGH_NOTE_FIELD_NUMBER: _ClassVar[int]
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
    scale_source: str
    asset_id: str
    surface_m2: float
    volume_m3: float
    watertight: bool
    draft_model_file_id: str
    rough: bool
    rough_note: str
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., mode: _Optional[_Union[ReconstructMode, str]] = ..., state: _Optional[_Union[ReconstructState, str]] = ..., progress: _Optional[float] = ..., params: _Optional[_Union[ReconstructParams, _Mapping]] = ..., model_file_id: _Optional[str] = ..., splat_file_id: _Optional[str] = ..., preview_file_id: _Optional[str] = ..., size_m: _Optional[_Iterable[float]] = ..., triangles: _Optional[int] = ..., error: _Optional[str] = ..., created_at: _Optional[str] = ..., finished_at: _Optional[str] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ..., scale_source: _Optional[str] = ..., asset_id: _Optional[str] = ..., surface_m2: _Optional[float] = ..., volume_m3: _Optional[float] = ..., watertight: bool = ..., draft_model_file_id: _Optional[str] = ..., rough: bool = ..., rough_note: _Optional[str] = ...) -> None: ...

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

class SetModelScaleRequest(_message.Message):
    __slots__ = ("id", "axis", "meters")
    ID_FIELD_NUMBER: _ClassVar[int]
    AXIS_FIELD_NUMBER: _ClassVar[int]
    METERS_FIELD_NUMBER: _ClassVar[int]
    id: str
    axis: str
    meters: float
    def __init__(self, id: _Optional[str] = ..., axis: _Optional[str] = ..., meters: _Optional[float] = ...) -> None: ...

class SetModelScaleResponse(_message.Message):
    __slots__ = ("reconstruction",)
    RECONSTRUCTION_FIELD_NUMBER: _ClassVar[int]
    reconstruction: Reconstruction
    def __init__(self, reconstruction: _Optional[_Union[Reconstruction, _Mapping]] = ...) -> None: ...

class ModelFormatInfo(_message.Message):
    __slots__ = ("format", "label", "extension", "group", "note", "default_unit")
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    EXTENSION_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_UNIT_FIELD_NUMBER: _ClassVar[int]
    format: ModelFormat
    label: str
    extension: str
    group: str
    note: str
    default_unit: LengthUnit
    def __init__(self, format: _Optional[_Union[ModelFormat, str]] = ..., label: _Optional[str] = ..., extension: _Optional[str] = ..., group: _Optional[str] = ..., note: _Optional[str] = ..., default_unit: _Optional[_Union[LengthUnit, str]] = ...) -> None: ...

class ListModelFormatsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListModelFormatsResponse(_message.Message):
    __slots__ = ("formats",)
    FORMATS_FIELD_NUMBER: _ClassVar[int]
    formats: _containers.RepeatedCompositeFieldContainer[ModelFormatInfo]
    def __init__(self, formats: _Optional[_Iterable[_Union[ModelFormatInfo, _Mapping]]] = ...) -> None: ...

class ModelExport(_message.Message):
    __slots__ = ("id", "reconstruction_id", "format", "unit", "state", "file_id", "file_name", "bytes", "notes", "error")
    ID_FIELD_NUMBER: _ClassVar[int]
    RECONSTRUCTION_ID_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_NAME_FIELD_NUMBER: _ClassVar[int]
    BYTES_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    id: str
    reconstruction_id: str
    format: ModelFormat
    unit: LengthUnit
    state: ModelExportState
    file_id: str
    file_name: str
    bytes: int
    notes: _containers.RepeatedScalarFieldContainer[str]
    error: str
    def __init__(self, id: _Optional[str] = ..., reconstruction_id: _Optional[str] = ..., format: _Optional[_Union[ModelFormat, str]] = ..., unit: _Optional[_Union[LengthUnit, str]] = ..., state: _Optional[_Union[ModelExportState, str]] = ..., file_id: _Optional[str] = ..., file_name: _Optional[str] = ..., bytes: _Optional[int] = ..., notes: _Optional[_Iterable[str]] = ..., error: _Optional[str] = ...) -> None: ...

class ExportModelRequest(_message.Message):
    __slots__ = ("id", "format", "unit")
    ID_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    id: str
    format: ModelFormat
    unit: LengthUnit
    def __init__(self, id: _Optional[str] = ..., format: _Optional[_Union[ModelFormat, str]] = ..., unit: _Optional[_Union[LengthUnit, str]] = ...) -> None: ...

class ExportModelResponse(_message.Message):
    __slots__ = ("export",)
    EXPORT_FIELD_NUMBER: _ClassVar[int]
    export: ModelExport
    def __init__(self, export: _Optional[_Union[ModelExport, _Mapping]] = ...) -> None: ...

class GetModelExportRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetModelExportResponse(_message.Message):
    __slots__ = ("export",)
    EXPORT_FIELD_NUMBER: _ClassVar[int]
    export: ModelExport
    def __init__(self, export: _Optional[_Union[ModelExport, _Mapping]] = ...) -> None: ...
