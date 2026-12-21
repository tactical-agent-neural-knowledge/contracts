from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Scenario(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SCENARIO_UNSPECIFIED: _ClassVar[Scenario]
    SCENARIO_GROUND_VEHICLE: _ClassVar[Scenario]
    SCENARIO_FREE_AIR: _ClassVar[Scenario]
    SCENARIO_STRUCTURE: _ClassVar[Scenario]

class Fluid(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FLUID_UNSPECIFIED: _ClassVar[Fluid]
    FLUID_AIR: _ClassVar[Fluid]
    FLUID_WATER: _ClassVar[Fluid]

class RunKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RUN_KIND_UNSPECIFIED: _ClassVar[RunKind]
    RUN_KIND_SOLVE: _ClassVar[RunKind]
    RUN_KIND_ESTIMATE: _ClassVar[RunKind]

class Fidelity(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FIDELITY_UNSPECIFIED: _ClassVar[Fidelity]
    FIDELITY_DRAFT: _ClassVar[Fidelity]
    FIDELITY_STANDARD: _ClassVar[Fidelity]
    FIDELITY_FINE: _ClassVar[Fidelity]

class RunState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RUN_STATE_UNSPECIFIED: _ClassVar[RunState]
    RUN_STATE_QUEUED: _ClassVar[RunState]
    RUN_STATE_PREPARING: _ClassVar[RunState]
    RUN_STATE_MESHING: _ClassVar[RunState]
    RUN_STATE_SOLVING: _ClassVar[RunState]
    RUN_STATE_FINISHING: _ClassVar[RunState]
    RUN_STATE_DONE: _ClassVar[RunState]
    RUN_STATE_FAILED: _ClassVar[RunState]
    RUN_STATE_CANCELLED: _ClassVar[RunState]
    RUN_STATE_NEEDS_APPROVAL: _ClassVar[RunState]
SCENARIO_UNSPECIFIED: Scenario
SCENARIO_GROUND_VEHICLE: Scenario
SCENARIO_FREE_AIR: Scenario
SCENARIO_STRUCTURE: Scenario
FLUID_UNSPECIFIED: Fluid
FLUID_AIR: Fluid
FLUID_WATER: Fluid
RUN_KIND_UNSPECIFIED: RunKind
RUN_KIND_SOLVE: RunKind
RUN_KIND_ESTIMATE: RunKind
FIDELITY_UNSPECIFIED: Fidelity
FIDELITY_DRAFT: Fidelity
FIDELITY_STANDARD: Fidelity
FIDELITY_FINE: Fidelity
RUN_STATE_UNSPECIFIED: RunState
RUN_STATE_QUEUED: RunState
RUN_STATE_PREPARING: RunState
RUN_STATE_MESHING: RunState
RUN_STATE_SOLVING: RunState
RUN_STATE_FINISHING: RunState
RUN_STATE_DONE: RunState
RUN_STATE_FAILED: RunState
RUN_STATE_CANCELLED: RunState
RUN_STATE_NEEDS_APPROVAL: RunState

class YawPoint(_message.Message):
    __slots__ = ("yaw_deg", "weight")
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    yaw_deg: float
    weight: float
    def __init__(self, yaw_deg: _Optional[float] = ..., weight: _Optional[float] = ...) -> None: ...

class RotatingPart(_message.Message):
    __slots__ = ("part", "axis", "origin_m", "omega_rad_s")
    PART_FIELD_NUMBER: _ClassVar[int]
    AXIS_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_M_FIELD_NUMBER: _ClassVar[int]
    OMEGA_RAD_S_FIELD_NUMBER: _ClassVar[int]
    part: str
    axis: _containers.RepeatedScalarFieldContainer[float]
    origin_m: _containers.RepeatedScalarFieldContainer[float]
    omega_rad_s: float
    def __init__(self, part: _Optional[str] = ..., axis: _Optional[_Iterable[float]] = ..., origin_m: _Optional[_Iterable[float]] = ..., omega_rad_s: _Optional[float] = ...) -> None: ...

class Geometry(_message.Message):
    __slots__ = ("reconstruction_id", "file_id", "board_id", "object_id", "unit_m", "forward", "up")
    RECONSTRUCTION_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    UNIT_M_FIELD_NUMBER: _ClassVar[int]
    FORWARD_FIELD_NUMBER: _ClassVar[int]
    UP_FIELD_NUMBER: _ClassVar[int]
    reconstruction_id: str
    file_id: str
    board_id: str
    object_id: str
    unit_m: float
    forward: str
    up: str
    def __init__(self, reconstruction_id: _Optional[str] = ..., file_id: _Optional[str] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ..., unit_m: _Optional[float] = ..., forward: _Optional[str] = ..., up: _Optional[str] = ...) -> None: ...

class FlowCase(_message.Message):
    __slots__ = ("geometry", "scenario", "fluid", "speed_mps", "yaw", "altitude_m", "temperature_c", "fixed_ground", "ground_clearance_m", "rotating", "reference_area_m2")
    GEOMETRY_FIELD_NUMBER: _ClassVar[int]
    SCENARIO_FIELD_NUMBER: _ClassVar[int]
    FLUID_FIELD_NUMBER: _ClassVar[int]
    SPEED_MPS_FIELD_NUMBER: _ClassVar[int]
    YAW_FIELD_NUMBER: _ClassVar[int]
    ALTITUDE_M_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_C_FIELD_NUMBER: _ClassVar[int]
    FIXED_GROUND_FIELD_NUMBER: _ClassVar[int]
    GROUND_CLEARANCE_M_FIELD_NUMBER: _ClassVar[int]
    ROTATING_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_AREA_M2_FIELD_NUMBER: _ClassVar[int]
    geometry: Geometry
    scenario: Scenario
    fluid: Fluid
    speed_mps: float
    yaw: _containers.RepeatedCompositeFieldContainer[YawPoint]
    altitude_m: float
    temperature_c: float
    fixed_ground: bool
    ground_clearance_m: float
    rotating: _containers.RepeatedCompositeFieldContainer[RotatingPart]
    reference_area_m2: float
    def __init__(self, geometry: _Optional[_Union[Geometry, _Mapping]] = ..., scenario: _Optional[_Union[Scenario, str]] = ..., fluid: _Optional[_Union[Fluid, str]] = ..., speed_mps: _Optional[float] = ..., yaw: _Optional[_Iterable[_Union[YawPoint, _Mapping]]] = ..., altitude_m: _Optional[float] = ..., temperature_c: _Optional[float] = ..., fixed_ground: bool = ..., ground_clearance_m: _Optional[float] = ..., rotating: _Optional[_Iterable[_Union[RotatingPart, _Mapping]]] = ..., reference_area_m2: _Optional[float] = ...) -> None: ...

class Quote(_message.Message):
    __slots__ = ("kind", "fidelity", "cells", "units", "unit", "cost_cents", "seconds_min", "seconds_max", "needs_approval", "note")
    KIND_FIELD_NUMBER: _ClassVar[int]
    FIDELITY_FIELD_NUMBER: _ClassVar[int]
    CELLS_FIELD_NUMBER: _ClassVar[int]
    UNITS_FIELD_NUMBER: _ClassVar[int]
    UNIT_FIELD_NUMBER: _ClassVar[int]
    COST_CENTS_FIELD_NUMBER: _ClassVar[int]
    SECONDS_MIN_FIELD_NUMBER: _ClassVar[int]
    SECONDS_MAX_FIELD_NUMBER: _ClassVar[int]
    NEEDS_APPROVAL_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    kind: RunKind
    fidelity: Fidelity
    cells: int
    units: float
    unit: str
    cost_cents: int
    seconds_min: int
    seconds_max: int
    needs_approval: bool
    note: str
    def __init__(self, kind: _Optional[_Union[RunKind, str]] = ..., fidelity: _Optional[_Union[Fidelity, str]] = ..., cells: _Optional[int] = ..., units: _Optional[float] = ..., unit: _Optional[str] = ..., cost_cents: _Optional[int] = ..., seconds_min: _Optional[int] = ..., seconds_max: _Optional[int] = ..., needs_approval: bool = ..., note: _Optional[str] = ...) -> None: ...

class Forces(_message.Message):
    __slots__ = ("yaw_deg", "cd", "cl", "cs", "cm_roll", "cm_pitch", "cm_yaw", "cda_m2", "drag_n", "lift_n", "side_n", "power_w", "energy_kwh_per_100km", "reference_area_m2", "uncertainty")
    YAW_DEG_FIELD_NUMBER: _ClassVar[int]
    CD_FIELD_NUMBER: _ClassVar[int]
    CL_FIELD_NUMBER: _ClassVar[int]
    CS_FIELD_NUMBER: _ClassVar[int]
    CM_ROLL_FIELD_NUMBER: _ClassVar[int]
    CM_PITCH_FIELD_NUMBER: _ClassVar[int]
    CM_YAW_FIELD_NUMBER: _ClassVar[int]
    CDA_M2_FIELD_NUMBER: _ClassVar[int]
    DRAG_N_FIELD_NUMBER: _ClassVar[int]
    LIFT_N_FIELD_NUMBER: _ClassVar[int]
    SIDE_N_FIELD_NUMBER: _ClassVar[int]
    POWER_W_FIELD_NUMBER: _ClassVar[int]
    ENERGY_KWH_PER_100KM_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_AREA_M2_FIELD_NUMBER: _ClassVar[int]
    UNCERTAINTY_FIELD_NUMBER: _ClassVar[int]
    yaw_deg: float
    cd: float
    cl: float
    cs: float
    cm_roll: float
    cm_pitch: float
    cm_yaw: float
    cda_m2: float
    drag_n: float
    lift_n: float
    side_n: float
    power_w: float
    energy_kwh_per_100km: float
    reference_area_m2: float
    uncertainty: float
    def __init__(self, yaw_deg: _Optional[float] = ..., cd: _Optional[float] = ..., cl: _Optional[float] = ..., cs: _Optional[float] = ..., cm_roll: _Optional[float] = ..., cm_pitch: _Optional[float] = ..., cm_yaw: _Optional[float] = ..., cda_m2: _Optional[float] = ..., drag_n: _Optional[float] = ..., lift_n: _Optional[float] = ..., side_n: _Optional[float] = ..., power_w: _Optional[float] = ..., energy_kwh_per_100km: _Optional[float] = ..., reference_area_m2: _Optional[float] = ..., uncertainty: _Optional[float] = ...) -> None: ...

class PartForces(_message.Message):
    __slots__ = ("part", "drag_n", "lift_n", "side_n", "drag_share")
    PART_FIELD_NUMBER: _ClassVar[int]
    DRAG_N_FIELD_NUMBER: _ClassVar[int]
    LIFT_N_FIELD_NUMBER: _ClassVar[int]
    SIDE_N_FIELD_NUMBER: _ClassVar[int]
    DRAG_SHARE_FIELD_NUMBER: _ClassVar[int]
    part: str
    drag_n: float
    lift_n: float
    side_n: float
    drag_share: float
    def __init__(self, part: _Optional[str] = ..., drag_n: _Optional[float] = ..., lift_n: _Optional[float] = ..., side_n: _Optional[float] = ..., drag_share: _Optional[float] = ...) -> None: ...

class Fields(_message.Message):
    __slots__ = ("surface_glb_file_id", "streamlines_file_id", "vtk_file_id", "cp_min", "cp_max", "poster_file_id", "speed_mps")
    SURFACE_GLB_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    STREAMLINES_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    VTK_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    CP_MIN_FIELD_NUMBER: _ClassVar[int]
    CP_MAX_FIELD_NUMBER: _ClassVar[int]
    POSTER_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    SPEED_MPS_FIELD_NUMBER: _ClassVar[int]
    surface_glb_file_id: str
    streamlines_file_id: str
    vtk_file_id: str
    cp_min: float
    cp_max: float
    poster_file_id: str
    speed_mps: float
    def __init__(self, surface_glb_file_id: _Optional[str] = ..., streamlines_file_id: _Optional[str] = ..., vtk_file_id: _Optional[str] = ..., cp_min: _Optional[float] = ..., cp_max: _Optional[float] = ..., poster_file_id: _Optional[str] = ..., speed_mps: _Optional[float] = ...) -> None: ...

class Provenance(_message.Message):
    __slots__ = ("kind", "engine", "engine_version", "method", "cells", "mesh_quality", "converged", "iterations", "notes")
    KIND_FIELD_NUMBER: _ClassVar[int]
    ENGINE_FIELD_NUMBER: _ClassVar[int]
    ENGINE_VERSION_FIELD_NUMBER: _ClassVar[int]
    METHOD_FIELD_NUMBER: _ClassVar[int]
    CELLS_FIELD_NUMBER: _ClassVar[int]
    MESH_QUALITY_FIELD_NUMBER: _ClassVar[int]
    CONVERGED_FIELD_NUMBER: _ClassVar[int]
    ITERATIONS_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    kind: RunKind
    engine: str
    engine_version: str
    method: str
    cells: int
    mesh_quality: float
    converged: bool
    iterations: int
    notes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, kind: _Optional[_Union[RunKind, str]] = ..., engine: _Optional[str] = ..., engine_version: _Optional[str] = ..., method: _Optional[str] = ..., cells: _Optional[int] = ..., mesh_quality: _Optional[float] = ..., converged: bool = ..., iterations: _Optional[int] = ..., notes: _Optional[_Iterable[str]] = ...) -> None: ...

class FlowRun(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "created_by", "title", "case", "kind", "fidelity", "state", "progress", "status", "error", "quote", "forces", "by_yaw", "parts", "fields", "provenance", "cost_cents", "units", "created_at", "finished_at", "end_user", "baseline_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CASE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    FIDELITY_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    QUOTE_FIELD_NUMBER: _ClassVar[int]
    FORCES_FIELD_NUMBER: _ClassVar[int]
    BY_YAW_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    PROVENANCE_FIELD_NUMBER: _ClassVar[int]
    COST_CENTS_FIELD_NUMBER: _ClassVar[int]
    UNITS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    FINISHED_AT_FIELD_NUMBER: _ClassVar[int]
    END_USER_FIELD_NUMBER: _ClassVar[int]
    BASELINE_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    created_by: str
    title: str
    case: FlowCase
    kind: RunKind
    fidelity: Fidelity
    state: RunState
    progress: float
    status: str
    error: str
    quote: Quote
    forces: Forces
    by_yaw: _containers.RepeatedCompositeFieldContainer[Forces]
    parts: _containers.RepeatedCompositeFieldContainer[PartForces]
    fields: Fields
    provenance: Provenance
    cost_cents: int
    units: float
    created_at: _timestamp_pb2.Timestamp
    finished_at: _timestamp_pb2.Timestamp
    end_user: str
    baseline_id: str
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., created_by: _Optional[str] = ..., title: _Optional[str] = ..., case: _Optional[_Union[FlowCase, _Mapping]] = ..., kind: _Optional[_Union[RunKind, str]] = ..., fidelity: _Optional[_Union[Fidelity, str]] = ..., state: _Optional[_Union[RunState, str]] = ..., progress: _Optional[float] = ..., status: _Optional[str] = ..., error: _Optional[str] = ..., quote: _Optional[_Union[Quote, _Mapping]] = ..., forces: _Optional[_Union[Forces, _Mapping]] = ..., by_yaw: _Optional[_Iterable[_Union[Forces, _Mapping]]] = ..., parts: _Optional[_Iterable[_Union[PartForces, _Mapping]]] = ..., fields: _Optional[_Union[Fields, _Mapping]] = ..., provenance: _Optional[_Union[Provenance, _Mapping]] = ..., cost_cents: _Optional[int] = ..., units: _Optional[float] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., finished_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., end_user: _Optional[str] = ..., baseline_id: _Optional[str] = ...) -> None: ...

class QuoteFlowRequest(_message.Message):
    __slots__ = ("workspace_id", "case", "kind", "fidelity")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CASE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    FIDELITY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    case: FlowCase
    kind: RunKind
    fidelity: Fidelity
    def __init__(self, workspace_id: _Optional[str] = ..., case: _Optional[_Union[FlowCase, _Mapping]] = ..., kind: _Optional[_Union[RunKind, str]] = ..., fidelity: _Optional[_Union[Fidelity, str]] = ...) -> None: ...

class QuoteFlowResponse(_message.Message):
    __slots__ = ("quote", "frontal_area_m2", "size_m")
    QUOTE_FIELD_NUMBER: _ClassVar[int]
    FRONTAL_AREA_M2_FIELD_NUMBER: _ClassVar[int]
    SIZE_M_FIELD_NUMBER: _ClassVar[int]
    quote: Quote
    frontal_area_m2: float
    size_m: _containers.RepeatedScalarFieldContainer[float]
    def __init__(self, quote: _Optional[_Union[Quote, _Mapping]] = ..., frontal_area_m2: _Optional[float] = ..., size_m: _Optional[_Iterable[float]] = ...) -> None: ...

class StartFlowRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "case", "kind", "fidelity", "max_cost_cents", "end_user", "baseline_id", "idempotency_key")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CASE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    FIDELITY_FIELD_NUMBER: _ClassVar[int]
    MAX_COST_CENTS_FIELD_NUMBER: _ClassVar[int]
    END_USER_FIELD_NUMBER: _ClassVar[int]
    BASELINE_ID_FIELD_NUMBER: _ClassVar[int]
    IDEMPOTENCY_KEY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    case: FlowCase
    kind: RunKind
    fidelity: Fidelity
    max_cost_cents: int
    end_user: str
    baseline_id: str
    idempotency_key: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., case: _Optional[_Union[FlowCase, _Mapping]] = ..., kind: _Optional[_Union[RunKind, str]] = ..., fidelity: _Optional[_Union[Fidelity, str]] = ..., max_cost_cents: _Optional[int] = ..., end_user: _Optional[str] = ..., baseline_id: _Optional[str] = ..., idempotency_key: _Optional[str] = ...) -> None: ...

class StartFlowResponse(_message.Message):
    __slots__ = ("run",)
    RUN_FIELD_NUMBER: _ClassVar[int]
    run: FlowRun
    def __init__(self, run: _Optional[_Union[FlowRun, _Mapping]] = ...) -> None: ...

class GetFlowRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetFlowResponse(_message.Message):
    __slots__ = ("run",)
    RUN_FIELD_NUMBER: _ClassVar[int]
    run: FlowRun
    def __init__(self, run: _Optional[_Union[FlowRun, _Mapping]] = ...) -> None: ...

class WatchFlowRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class WatchFlowResponse(_message.Message):
    __slots__ = ("run",)
    RUN_FIELD_NUMBER: _ClassVar[int]
    run: FlowRun
    def __init__(self, run: _Optional[_Union[FlowRun, _Mapping]] = ...) -> None: ...

class ListFlowsRequest(_message.Message):
    __slots__ = ("workspace_id", "reconstruction_id", "file_id", "object_id", "limit", "cursor")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    RECONSTRUCTION_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    reconstruction_id: str
    file_id: str
    object_id: str
    limit: int
    cursor: str
    def __init__(self, workspace_id: _Optional[str] = ..., reconstruction_id: _Optional[str] = ..., file_id: _Optional[str] = ..., object_id: _Optional[str] = ..., limit: _Optional[int] = ..., cursor: _Optional[str] = ...) -> None: ...

class ListFlowsResponse(_message.Message):
    __slots__ = ("runs", "next_cursor")
    RUNS_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    runs: _containers.RepeatedCompositeFieldContainer[FlowRun]
    next_cursor: str
    def __init__(self, runs: _Optional[_Iterable[_Union[FlowRun, _Mapping]]] = ..., next_cursor: _Optional[str] = ...) -> None: ...

class CancelFlowRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class CancelFlowResponse(_message.Message):
    __slots__ = ("run",)
    RUN_FIELD_NUMBER: _ClassVar[int]
    run: FlowRun
    def __init__(self, run: _Optional[_Union[FlowRun, _Mapping]] = ...) -> None: ...

class ApproveFlowRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class ApproveFlowResponse(_message.Message):
    __slots__ = ("run",)
    RUN_FIELD_NUMBER: _ClassVar[int]
    run: FlowRun
    def __init__(self, run: _Optional[_Union[FlowRun, _Mapping]] = ...) -> None: ...
