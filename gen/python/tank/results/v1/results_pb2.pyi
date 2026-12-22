from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.flow.v1 import flow_pb2 as _flow_pb2
from tank.vision.v1 import vision_pb2 as _vision_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class VerticalState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    VERTICAL_STATE_UNSPECIFIED: _ClassVar[VerticalState]
    VERTICAL_STATE_ACTIVE: _ClassVar[VerticalState]
    VERTICAL_STATE_NEXT: _ClassVar[VerticalState]
    VERTICAL_STATE_PLANNED: _ClassVar[VerticalState]
    VERTICAL_STATE_DONE: _ClassVar[VerticalState]

class ReviewState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REVIEW_STATE_UNSPECIFIED: _ClassVar[ReviewState]
    REVIEW_STATE_UNSCORED: _ClassVar[ReviewState]
    REVIEW_STATE_AUTO: _ClassVar[ReviewState]
    REVIEW_STATE_REVIEWED: _ClassVar[ReviewState]
VERTICAL_STATE_UNSPECIFIED: VerticalState
VERTICAL_STATE_ACTIVE: VerticalState
VERTICAL_STATE_NEXT: VerticalState
VERTICAL_STATE_PLANNED: VerticalState
VERTICAL_STATE_DONE: VerticalState
REVIEW_STATE_UNSPECIFIED: ReviewState
REVIEW_STATE_UNSCORED: ReviewState
REVIEW_STATE_AUTO: ReviewState
REVIEW_STATE_REVIEWED: ReviewState

class DefectCheck(_message.Message):
    __slots__ = ("key", "label")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ...) -> None: ...

class Vertical(_message.Message):
    __slots__ = ("key", "name", "position", "state", "checks", "pass_mark", "entries", "scored", "passing")
    KEY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    CHECKS_FIELD_NUMBER: _ClassVar[int]
    PASS_MARK_FIELD_NUMBER: _ClassVar[int]
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    SCORED_FIELD_NUMBER: _ClassVar[int]
    PASSING_FIELD_NUMBER: _ClassVar[int]
    key: str
    name: str
    position: int
    state: VerticalState
    checks: _containers.RepeatedCompositeFieldContainer[DefectCheck]
    pass_mark: float
    entries: int
    scored: int
    passing: int
    def __init__(self, key: _Optional[str] = ..., name: _Optional[str] = ..., position: _Optional[int] = ..., state: _Optional[_Union[VerticalState, str]] = ..., checks: _Optional[_Iterable[_Union[DefectCheck, _Mapping]]] = ..., pass_mark: _Optional[float] = ..., entries: _Optional[int] = ..., scored: _Optional[int] = ..., passing: _Optional[int] = ...) -> None: ...

class DefectScore(_message.Message):
    __slots__ = ("key", "note")
    KEY_FIELD_NUMBER: _ClassVar[int]
    PASS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    key: str
    note: str
    def __init__(self, key: _Optional[str] = ..., note: _Optional[str] = ..., **kwargs) -> None: ...

class FlowSummary(_message.Message):
    __slots__ = ("run_id", "fidelity", "speed_mps", "cda_m2", "cd", "drag_n", "lift_n", "side_n", "uncertainty", "poster_file_id", "surface_glb_file_id", "finished_at", "runs")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    FIDELITY_FIELD_NUMBER: _ClassVar[int]
    SPEED_MPS_FIELD_NUMBER: _ClassVar[int]
    CDA_M2_FIELD_NUMBER: _ClassVar[int]
    CD_FIELD_NUMBER: _ClassVar[int]
    DRAG_N_FIELD_NUMBER: _ClassVar[int]
    LIFT_N_FIELD_NUMBER: _ClassVar[int]
    SIDE_N_FIELD_NUMBER: _ClassVar[int]
    UNCERTAINTY_FIELD_NUMBER: _ClassVar[int]
    POSTER_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    SURFACE_GLB_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    FINISHED_AT_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    fidelity: _flow_pb2.Fidelity
    speed_mps: float
    cda_m2: float
    cd: float
    drag_n: float
    lift_n: float
    side_n: float
    uncertainty: float
    poster_file_id: str
    surface_glb_file_id: str
    finished_at: _timestamp_pb2.Timestamp
    runs: int
    def __init__(self, run_id: _Optional[str] = ..., fidelity: _Optional[_Union[_flow_pb2.Fidelity, str]] = ..., speed_mps: _Optional[float] = ..., cda_m2: _Optional[float] = ..., cd: _Optional[float] = ..., drag_n: _Optional[float] = ..., lift_n: _Optional[float] = ..., side_n: _Optional[float] = ..., uncertainty: _Optional[float] = ..., poster_file_id: _Optional[str] = ..., surface_glb_file_id: _Optional[str] = ..., finished_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., runs: _Optional[int] = ...) -> None: ...

class CatalogEntry(_message.Message):
    __slots__ = ("id", "workspace_id", "vertical", "reconstruction_id", "title", "mode", "params", "photo_file_ids", "model_file_id", "splat_file_id", "preview_file_id", "size_m", "triangles", "watertight", "flow", "review", "scores", "passing", "published", "created_at", "updated_at", "file_urls")
    class FileUrlsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_FIELD_NUMBER: _ClassVar[int]
    RECONSTRUCTION_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    PARAMS_FIELD_NUMBER: _ClassVar[int]
    PHOTO_FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    MODEL_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    SPLAT_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    SIZE_M_FIELD_NUMBER: _ClassVar[int]
    TRIANGLES_FIELD_NUMBER: _ClassVar[int]
    WATERTIGHT_FIELD_NUMBER: _ClassVar[int]
    FLOW_FIELD_NUMBER: _ClassVar[int]
    REVIEW_FIELD_NUMBER: _ClassVar[int]
    SCORES_FIELD_NUMBER: _ClassVar[int]
    PASSING_FIELD_NUMBER: _ClassVar[int]
    PUBLISHED_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    FILE_URLS_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    vertical: str
    reconstruction_id: str
    title: str
    mode: _vision_pb2.ReconstructMode
    params: _vision_pb2.ReconstructParams
    photo_file_ids: _containers.RepeatedScalarFieldContainer[str]
    model_file_id: str
    splat_file_id: str
    preview_file_id: str
    size_m: _containers.RepeatedScalarFieldContainer[float]
    triangles: int
    watertight: bool
    flow: FlowSummary
    review: ReviewState
    scores: _containers.RepeatedCompositeFieldContainer[DefectScore]
    passing: bool
    published: bool
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    file_urls: _containers.ScalarMap[str, str]
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., vertical: _Optional[str] = ..., reconstruction_id: _Optional[str] = ..., title: _Optional[str] = ..., mode: _Optional[_Union[_vision_pb2.ReconstructMode, str]] = ..., params: _Optional[_Union[_vision_pb2.ReconstructParams, _Mapping]] = ..., photo_file_ids: _Optional[_Iterable[str]] = ..., model_file_id: _Optional[str] = ..., splat_file_id: _Optional[str] = ..., preview_file_id: _Optional[str] = ..., size_m: _Optional[_Iterable[float]] = ..., triangles: _Optional[int] = ..., watertight: bool = ..., flow: _Optional[_Union[FlowSummary, _Mapping]] = ..., review: _Optional[_Union[ReviewState, str]] = ..., scores: _Optional[_Iterable[_Union[DefectScore, _Mapping]]] = ..., passing: bool = ..., published: bool = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., file_urls: _Optional[_Mapping[str, str]] = ...) -> None: ...

class ListVerticalsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListVerticalsResponse(_message.Message):
    __slots__ = ("verticals",)
    VERTICALS_FIELD_NUMBER: _ClassVar[int]
    verticals: _containers.RepeatedCompositeFieldContainer[Vertical]
    def __init__(self, verticals: _Optional[_Iterable[_Union[Vertical, _Mapping]]] = ...) -> None: ...

class ListEntriesRequest(_message.Message):
    __slots__ = ("workspace_id", "vertical", "with_flow", "review", "published_only", "limit", "page_token")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_FIELD_NUMBER: _ClassVar[int]
    WITH_FLOW_FIELD_NUMBER: _ClassVar[int]
    REVIEW_FIELD_NUMBER: _ClassVar[int]
    PUBLISHED_ONLY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    vertical: str
    with_flow: bool
    review: ReviewState
    published_only: bool
    limit: int
    page_token: str
    def __init__(self, workspace_id: _Optional[str] = ..., vertical: _Optional[str] = ..., with_flow: bool = ..., review: _Optional[_Union[ReviewState, str]] = ..., published_only: bool = ..., limit: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class ListEntriesResponse(_message.Message):
    __slots__ = ("entries", "next_page_token")
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[CatalogEntry]
    next_page_token: str
    def __init__(self, entries: _Optional[_Iterable[_Union[CatalogEntry, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class GetEntryRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetEntryResponse(_message.Message):
    __slots__ = ("entry",)
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    entry: CatalogEntry
    def __init__(self, entry: _Optional[_Union[CatalogEntry, _Mapping]] = ...) -> None: ...

class ScoreEntryRequest(_message.Message):
    __slots__ = ("id", "scores")
    ID_FIELD_NUMBER: _ClassVar[int]
    SCORES_FIELD_NUMBER: _ClassVar[int]
    id: str
    scores: _containers.RepeatedCompositeFieldContainer[DefectScore]
    def __init__(self, id: _Optional[str] = ..., scores: _Optional[_Iterable[_Union[DefectScore, _Mapping]]] = ...) -> None: ...

class ScoreEntryResponse(_message.Message):
    __slots__ = ("entry",)
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    entry: CatalogEntry
    def __init__(self, entry: _Optional[_Union[CatalogEntry, _Mapping]] = ...) -> None: ...

class SetEntryVerticalRequest(_message.Message):
    __slots__ = ("id", "vertical")
    ID_FIELD_NUMBER: _ClassVar[int]
    VERTICAL_FIELD_NUMBER: _ClassVar[int]
    id: str
    vertical: str
    def __init__(self, id: _Optional[str] = ..., vertical: _Optional[str] = ...) -> None: ...

class SetEntryVerticalResponse(_message.Message):
    __slots__ = ("entry",)
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    entry: CatalogEntry
    def __init__(self, entry: _Optional[_Union[CatalogEntry, _Mapping]] = ...) -> None: ...

class PublishEntryRequest(_message.Message):
    __slots__ = ("id", "published")
    ID_FIELD_NUMBER: _ClassVar[int]
    PUBLISHED_FIELD_NUMBER: _ClassVar[int]
    id: str
    published: bool
    def __init__(self, id: _Optional[str] = ..., published: bool = ...) -> None: ...

class PublishEntryResponse(_message.Message):
    __slots__ = ("entry",)
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    entry: CatalogEntry
    def __init__(self, entry: _Optional[_Union[CatalogEntry, _Mapping]] = ...) -> None: ...

class ListPublishedEntriesRequest(_message.Message):
    __slots__ = ("vertical", "limit", "page_token")
    VERTICAL_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    vertical: str
    limit: int
    page_token: str
    def __init__(self, vertical: _Optional[str] = ..., limit: _Optional[int] = ..., page_token: _Optional[str] = ...) -> None: ...

class ListPublishedEntriesResponse(_message.Message):
    __slots__ = ("entries", "next_page_token")
    ENTRIES_FIELD_NUMBER: _ClassVar[int]
    NEXT_PAGE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    entries: _containers.RepeatedCompositeFieldContainer[CatalogEntry]
    next_page_token: str
    def __init__(self, entries: _Optional[_Iterable[_Union[CatalogEntry, _Mapping]]] = ..., next_page_token: _Optional[str] = ...) -> None: ...

class GetPublishedEntryRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetPublishedEntryResponse(_message.Message):
    __slots__ = ("entry",)
    ENTRY_FIELD_NUMBER: _ClassVar[int]
    entry: CatalogEntry
    def __init__(self, entry: _Optional[_Union[CatalogEntry, _Mapping]] = ...) -> None: ...
