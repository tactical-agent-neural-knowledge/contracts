from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class TaskKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TASK_KIND_UNSPECIFIED: _ClassVar[TaskKind]
    TASK_KIND_TASK: _ClassVar[TaskKind]
    TASK_KIND_PLACE: _ClassVar[TaskKind]
    TASK_KIND_FEATURE: _ClassVar[TaskKind]

class Show(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SHOW_UNSPECIFIED: _ClassVar[Show]
    SHOW_HIDDEN: _ClassVar[Show]
    SHOW_ON_ASK: _ClassVar[Show]
    SHOW_ROW: _ClassVar[Show]
    SHOW_LEAD: _ClassVar[Show]

class Signal(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    SIGNAL_UNSPECIFIED: _ClassVar[Signal]
    SIGNAL_MOVED: _ClassVar[Signal]
    SIGNAL_DONE: _ClassVar[Signal]
    SIGNAL_STUCK: _ClassVar[Signal]
    SIGNAL_BACK: _ClassVar[Signal]
    SIGNAL_SKIP: _ClassVar[Signal]
    SIGNAL_STOP: _ClassVar[Signal]

class GuideState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    GUIDE_STATE_UNSPECIFIED: _ClassVar[GuideState]
    GUIDE_STATE_THINKING: _ClassVar[GuideState]
    GUIDE_STATE_WAITING: _ClassVar[GuideState]
    GUIDE_STATE_DONE: _ClassVar[GuideState]
    GUIDE_STATE_STOPPED: _ClassVar[GuideState]
    GUIDE_STATE_LOST: _ClassVar[GuideState]

class StepAction(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STEP_ACTION_UNSPECIFIED: _ClassVar[StepAction]
    STEP_ACTION_TAP: _ClassVar[StepAction]
    STEP_ACTION_TYPE: _ClassVar[StepAction]
    STEP_ACTION_CHOOSE: _ClassVar[StepAction]
    STEP_ACTION_SCROLL: _ClassVar[StepAction]
    STEP_ACTION_LOOK: _ClassVar[StepAction]
    STEP_ACTION_WAIT: _ClassVar[StepAction]

class Level(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LEVEL_UNSPECIFIED: _ClassVar[Level]
    LEVEL_SIMPLER: _ClassVar[Level]
    LEVEL_STANDARD: _ClassVar[Level]
    LEVEL_EXPERT: _ClassVar[Level]

class LevelChoice(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    LEVEL_CHOICE_UNSPECIFIED: _ClassVar[LevelChoice]
    LEVEL_CHOICE_AUTO: _ClassVar[LevelChoice]
    LEVEL_CHOICE_SIMPLER: _ClassVar[LevelChoice]
    LEVEL_CHOICE_STANDARD: _ClassVar[LevelChoice]
    LEVEL_CHOICE_EXPERT: _ClassVar[LevelChoice]

class Involvement(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    INVOLVEMENT_UNSPECIFIED: _ClassVar[Involvement]
    INVOLVEMENT_OFF: _ClassVar[Involvement]
    INVOLVEMENT_ASK: _ClassVar[Involvement]
    INVOLVEMENT_SUGGEST: _ClassVar[Involvement]
    INVOLVEMENT_LEAD: _ClassVar[Involvement]
TASK_KIND_UNSPECIFIED: TaskKind
TASK_KIND_TASK: TaskKind
TASK_KIND_PLACE: TaskKind
TASK_KIND_FEATURE: TaskKind
SHOW_UNSPECIFIED: Show
SHOW_HIDDEN: Show
SHOW_ON_ASK: Show
SHOW_ROW: Show
SHOW_LEAD: Show
SIGNAL_UNSPECIFIED: Signal
SIGNAL_MOVED: Signal
SIGNAL_DONE: Signal
SIGNAL_STUCK: Signal
SIGNAL_BACK: Signal
SIGNAL_SKIP: Signal
SIGNAL_STOP: Signal
GUIDE_STATE_UNSPECIFIED: GuideState
GUIDE_STATE_THINKING: GuideState
GUIDE_STATE_WAITING: GuideState
GUIDE_STATE_DONE: GuideState
GUIDE_STATE_STOPPED: GuideState
GUIDE_STATE_LOST: GuideState
STEP_ACTION_UNSPECIFIED: StepAction
STEP_ACTION_TAP: StepAction
STEP_ACTION_TYPE: StepAction
STEP_ACTION_CHOOSE: StepAction
STEP_ACTION_SCROLL: StepAction
STEP_ACTION_LOOK: StepAction
STEP_ACTION_WAIT: StepAction
LEVEL_UNSPECIFIED: Level
LEVEL_SIMPLER: Level
LEVEL_STANDARD: Level
LEVEL_EXPERT: Level
LEVEL_CHOICE_UNSPECIFIED: LevelChoice
LEVEL_CHOICE_AUTO: LevelChoice
LEVEL_CHOICE_SIMPLER: LevelChoice
LEVEL_CHOICE_STANDARD: LevelChoice
LEVEL_CHOICE_EXPERT: LevelChoice
INVOLVEMENT_UNSPECIFIED: Involvement
INVOLVEMENT_OFF: Involvement
INVOLVEMENT_ASK: Involvement
INVOLVEMENT_SUGGEST: Involvement
INVOLVEMENT_LEAD: Involvement

class Surface(_message.Message):
    __slots__ = ("page_id", "embed")
    PAGE_ID_FIELD_NUMBER: _ClassVar[int]
    EMBED_FIELD_NUMBER: _ClassVar[int]
    page_id: str
    embed: Embed
    def __init__(self, page_id: _Optional[str] = ..., embed: _Optional[_Union[Embed, _Mapping]] = ...) -> None: ...

class Embed(_message.Message):
    __slots__ = ("app_id", "visitor", "outline")
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    VISITOR_FIELD_NUMBER: _ClassVar[int]
    OUTLINE_FIELD_NUMBER: _ClassVar[int]
    app_id: str
    visitor: str
    outline: Outline
    def __init__(self, app_id: _Optional[str] = ..., visitor: _Optional[str] = ..., outline: _Optional[_Union[Outline, _Mapping]] = ...) -> None: ...

class Outline(_message.Message):
    __slots__ = ("path", "title", "width", "height", "scroll_y", "elements", "headings")
    PATH_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    SCROLL_Y_FIELD_NUMBER: _ClassVar[int]
    ELEMENTS_FIELD_NUMBER: _ClassVar[int]
    HEADINGS_FIELD_NUMBER: _ClassVar[int]
    path: str
    title: str
    width: int
    height: int
    scroll_y: int
    elements: _containers.RepeatedCompositeFieldContainer[Element]
    headings: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, path: _Optional[str] = ..., title: _Optional[str] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., scroll_y: _Optional[int] = ..., elements: _Optional[_Iterable[_Union[Element, _Mapping]]] = ..., headings: _Optional[_Iterable[str]] = ...) -> None: ...

class Element(_message.Message):
    __slots__ = ("ref", "kind", "name", "href", "commits", "x", "y", "w", "h", "on_screen", "key")
    REF_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    HREF_FIELD_NUMBER: _ClassVar[int]
    COMMITS_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    ON_SCREEN_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    ref: int
    kind: str
    name: str
    href: str
    commits: bool
    x: float
    y: float
    w: float
    h: float
    on_screen: bool
    key: str
    def __init__(self, ref: _Optional[int] = ..., kind: _Optional[str] = ..., name: _Optional[str] = ..., href: _Optional[str] = ..., commits: bool = ..., x: _Optional[float] = ..., y: _Optional[float] = ..., w: _Optional[float] = ..., h: _Optional[float] = ..., on_screen: bool = ..., key: _Optional[str] = ...) -> None: ...

class Task(_message.Message):
    __slots__ = ("id", "title", "detail", "kind", "steps", "learned", "path")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    LEARNED_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    detail: str
    kind: TaskKind
    steps: int
    learned: bool
    path: str
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., detail: _Optional[str] = ..., kind: _Optional[_Union[TaskKind, str]] = ..., steps: _Optional[int] = ..., learned: bool = ..., path: _Optional[str] = ...) -> None: ...

class ListTasksRequest(_message.Message):
    __slots__ = ("surface", "limit", "workspace_id")
    SURFACE_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    surface: Surface
    limit: int
    workspace_id: str
    def __init__(self, surface: _Optional[_Union[Surface, _Mapping]] = ..., limit: _Optional[int] = ..., workspace_id: _Optional[str] = ...) -> None: ...

class ListTasksResponse(_message.Message):
    __slots__ = ("tasks", "reading", "unavailable", "show", "seen_before", "stall_seconds")
    TASKS_FIELD_NUMBER: _ClassVar[int]
    READING_FIELD_NUMBER: _ClassVar[int]
    UNAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    SHOW_FIELD_NUMBER: _ClassVar[int]
    SEEN_BEFORE_FIELD_NUMBER: _ClassVar[int]
    STALL_SECONDS_FIELD_NUMBER: _ClassVar[int]
    tasks: _containers.RepeatedCompositeFieldContainer[Task]
    reading: bool
    unavailable: str
    show: Show
    seen_before: bool
    stall_seconds: int
    def __init__(self, tasks: _Optional[_Iterable[_Union[Task, _Mapping]]] = ..., reading: bool = ..., unavailable: _Optional[str] = ..., show: _Optional[_Union[Show, str]] = ..., seen_before: bool = ..., stall_seconds: _Optional[int] = ...) -> None: ...

class MarkSeenRequest(_message.Message):
    __slots__ = ("surface",)
    SURFACE_FIELD_NUMBER: _ClassVar[int]
    surface: Surface
    def __init__(self, surface: _Optional[_Union[Surface, _Mapping]] = ...) -> None: ...

class MarkSeenResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StartGuideRequest(_message.Message):
    __slots__ = ("surface", "task_id", "ask", "drive")
    SURFACE_FIELD_NUMBER: _ClassVar[int]
    TASK_ID_FIELD_NUMBER: _ClassVar[int]
    ASK_FIELD_NUMBER: _ClassVar[int]
    DRIVE_FIELD_NUMBER: _ClassVar[int]
    surface: Surface
    task_id: str
    ask: str
    drive: bool
    def __init__(self, surface: _Optional[_Union[Surface, _Mapping]] = ..., task_id: _Optional[str] = ..., ask: _Optional[str] = ..., drive: bool = ...) -> None: ...

class StartGuideResponse(_message.Message):
    __slots__ = ("guide",)
    GUIDE_FIELD_NUMBER: _ClassVar[int]
    guide: Guide
    def __init__(self, guide: _Optional[_Union[Guide, _Mapping]] = ...) -> None: ...

class GetGuideRequest(_message.Message):
    __slots__ = ("surface",)
    SURFACE_FIELD_NUMBER: _ClassVar[int]
    surface: Surface
    def __init__(self, surface: _Optional[_Union[Surface, _Mapping]] = ...) -> None: ...

class GetGuideResponse(_message.Message):
    __slots__ = ("guide",)
    GUIDE_FIELD_NUMBER: _ClassVar[int]
    guide: Guide
    def __init__(self, guide: _Optional[_Union[Guide, _Mapping]] = ...) -> None: ...

class AdvanceRequest(_message.Message):
    __slots__ = ("guide_id", "signal", "outline", "say")
    GUIDE_ID_FIELD_NUMBER: _ClassVar[int]
    SIGNAL_FIELD_NUMBER: _ClassVar[int]
    OUTLINE_FIELD_NUMBER: _ClassVar[int]
    SAY_FIELD_NUMBER: _ClassVar[int]
    guide_id: str
    signal: Signal
    outline: Outline
    say: str
    def __init__(self, guide_id: _Optional[str] = ..., signal: _Optional[_Union[Signal, str]] = ..., outline: _Optional[_Union[Outline, _Mapping]] = ..., say: _Optional[str] = ...) -> None: ...

class AdvanceResponse(_message.Message):
    __slots__ = ("guide",)
    GUIDE_FIELD_NUMBER: _ClassVar[int]
    guide: Guide
    def __init__(self, guide: _Optional[_Union[Guide, _Mapping]] = ...) -> None: ...

class WatchGuideRequest(_message.Message):
    __slots__ = ("surface",)
    SURFACE_FIELD_NUMBER: _ClassVar[int]
    surface: Surface
    def __init__(self, surface: _Optional[_Union[Surface, _Mapping]] = ...) -> None: ...

class WatchGuideResponse(_message.Message):
    __slots__ = ("guide",)
    GUIDE_FIELD_NUMBER: _ClassVar[int]
    guide: Guide
    def __init__(self, guide: _Optional[_Union[Guide, _Mapping]] = ...) -> None: ...

class Guide(_message.Message):
    __slots__ = ("id", "task_id", "title", "state", "step", "done", "total", "level", "closing", "started_at", "page_id", "drive")
    ID_FIELD_NUMBER: _ClassVar[int]
    TASK_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STEP_FIELD_NUMBER: _ClassVar[int]
    DONE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    CLOSING_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    PAGE_ID_FIELD_NUMBER: _ClassVar[int]
    DRIVE_FIELD_NUMBER: _ClassVar[int]
    id: str
    task_id: str
    title: str
    state: GuideState
    step: Step
    done: int
    total: int
    level: Level
    closing: str
    started_at: _timestamp_pb2.Timestamp
    page_id: str
    drive: bool
    def __init__(self, id: _Optional[str] = ..., task_id: _Optional[str] = ..., title: _Optional[str] = ..., state: _Optional[_Union[GuideState, str]] = ..., step: _Optional[_Union[Step, _Mapping]] = ..., done: _Optional[int] = ..., total: _Optional[int] = ..., level: _Optional[_Union[Level, str]] = ..., closing: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., page_id: _Optional[str] = ..., drive: bool = ...) -> None: ...

class Step(_message.Message):
    __slots__ = ("index", "say", "label", "action", "target", "yours", "enter", "why", "hard")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    SAY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    TARGET_FIELD_NUMBER: _ClassVar[int]
    YOURS_FIELD_NUMBER: _ClassVar[int]
    ENTER_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    HARD_FIELD_NUMBER: _ClassVar[int]
    index: int
    say: str
    label: str
    action: StepAction
    target: Target
    yours: bool
    enter: str
    why: str
    hard: bool
    def __init__(self, index: _Optional[int] = ..., say: _Optional[str] = ..., label: _Optional[str] = ..., action: _Optional[_Union[StepAction, str]] = ..., target: _Optional[_Union[Target, _Mapping]] = ..., yours: bool = ..., enter: _Optional[str] = ..., why: _Optional[str] = ..., hard: bool = ...) -> None: ...

class Target(_message.Message):
    __slots__ = ("name", "kind", "x", "y", "w", "h", "on_screen", "ref", "key")
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    ON_SCREEN_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    name: str
    kind: str
    x: float
    y: float
    w: float
    h: float
    on_screen: bool
    ref: int
    key: str
    def __init__(self, name: _Optional[str] = ..., kind: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ..., w: _Optional[float] = ..., h: _Optional[float] = ..., on_screen: bool = ..., ref: _Optional[int] = ..., key: _Optional[str] = ...) -> None: ...

class GetLevelRequest(_message.Message):
    __slots__ = ("embed",)
    EMBED_FIELD_NUMBER: _ClassVar[int]
    embed: Embed
    def __init__(self, embed: _Optional[_Union[Embed, _Mapping]] = ...) -> None: ...

class GetLevelResponse(_message.Message):
    __slots__ = ("choice", "level", "finished")
    CHOICE_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    FINISHED_FIELD_NUMBER: _ClassVar[int]
    choice: LevelChoice
    level: Level
    finished: int
    def __init__(self, choice: _Optional[_Union[LevelChoice, str]] = ..., level: _Optional[_Union[Level, str]] = ..., finished: _Optional[int] = ...) -> None: ...

class SetLevelRequest(_message.Message):
    __slots__ = ("choice", "embed")
    CHOICE_FIELD_NUMBER: _ClassVar[int]
    EMBED_FIELD_NUMBER: _ClassVar[int]
    choice: LevelChoice
    embed: Embed
    def __init__(self, choice: _Optional[_Union[LevelChoice, str]] = ..., embed: _Optional[_Union[Embed, _Mapping]] = ...) -> None: ...

class SetLevelResponse(_message.Message):
    __slots__ = ("choice", "level")
    CHOICE_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    choice: LevelChoice
    level: Level
    def __init__(self, choice: _Optional[_Union[LevelChoice, str]] = ..., level: _Optional[_Union[Level, str]] = ...) -> None: ...

class Settings(_message.Message):
    __slots__ = ("involvement", "drive", "effective", "workspace_default", "workspace_off", "level_choice", "level")
    INVOLVEMENT_FIELD_NUMBER: _ClassVar[int]
    DRIVE_FIELD_NUMBER: _ClassVar[int]
    EFFECTIVE_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_OFF_FIELD_NUMBER: _ClassVar[int]
    LEVEL_CHOICE_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    involvement: Involvement
    drive: bool
    effective: Involvement
    workspace_default: Involvement
    workspace_off: bool
    level_choice: LevelChoice
    level: Level
    def __init__(self, involvement: _Optional[_Union[Involvement, str]] = ..., drive: bool = ..., effective: _Optional[_Union[Involvement, str]] = ..., workspace_default: _Optional[_Union[Involvement, str]] = ..., workspace_off: bool = ..., level_choice: _Optional[_Union[LevelChoice, str]] = ..., level: _Optional[_Union[Level, str]] = ...) -> None: ...

class GetSettingsRequest(_message.Message):
    __slots__ = ("workspace_id", "embed")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    EMBED_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    embed: Embed
    def __init__(self, workspace_id: _Optional[str] = ..., embed: _Optional[_Union[Embed, _Mapping]] = ...) -> None: ...

class GetSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: Settings
    def __init__(self, settings: _Optional[_Union[Settings, _Mapping]] = ...) -> None: ...

class SetSettingsRequest(_message.Message):
    __slots__ = ("workspace_id", "embed", "involvement", "drive")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    EMBED_FIELD_NUMBER: _ClassVar[int]
    INVOLVEMENT_FIELD_NUMBER: _ClassVar[int]
    DRIVE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    embed: Embed
    involvement: Involvement
    drive: bool
    def __init__(self, workspace_id: _Optional[str] = ..., embed: _Optional[_Union[Embed, _Mapping]] = ..., involvement: _Optional[_Union[Involvement, str]] = ..., drive: bool = ...) -> None: ...

class SetSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: Settings
    def __init__(self, settings: _Optional[_Union[Settings, _Mapping]] = ...) -> None: ...

class WorkspaceSettings(_message.Message):
    __slots__ = ("default_involvement", "off")
    DEFAULT_INVOLVEMENT_FIELD_NUMBER: _ClassVar[int]
    OFF_FIELD_NUMBER: _ClassVar[int]
    default_involvement: Involvement
    off: bool
    def __init__(self, default_involvement: _Optional[_Union[Involvement, str]] = ..., off: bool = ...) -> None: ...

class GetWorkspaceSettingsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetWorkspaceSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: WorkspaceSettings
    def __init__(self, settings: _Optional[_Union[WorkspaceSettings, _Mapping]] = ...) -> None: ...

class SetWorkspaceSettingsRequest(_message.Message):
    __slots__ = ("workspace_id", "default_involvement", "off")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_INVOLVEMENT_FIELD_NUMBER: _ClassVar[int]
    OFF_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    default_involvement: Involvement
    off: bool
    def __init__(self, workspace_id: _Optional[str] = ..., default_involvement: _Optional[_Union[Involvement, str]] = ..., off: bool = ...) -> None: ...

class SetWorkspaceSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: WorkspaceSettings
    def __init__(self, settings: _Optional[_Union[WorkspaceSettings, _Mapping]] = ...) -> None: ...

class GetMapRequest(_message.Message):
    __slots__ = ("host", "app_id")
    HOST_FIELD_NUMBER: _ClassVar[int]
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    host: str
    app_id: str
    def __init__(self, host: _Optional[str] = ..., app_id: _Optional[str] = ...) -> None: ...

class GetMapResponse(_message.Message):
    __slots__ = ("map",)
    MAP_FIELD_NUMBER: _ClassVar[int]
    map: GuideMap
    def __init__(self, map: _Optional[_Union[GuideMap, _Mapping]] = ...) -> None: ...

class GuideMap(_message.Message):
    __slots__ = ("host", "app_id", "tasks", "people", "finished", "updated_at")
    HOST_FIELD_NUMBER: _ClassVar[int]
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    PEOPLE_FIELD_NUMBER: _ClassVar[int]
    FINISHED_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    host: str
    app_id: str
    tasks: _containers.RepeatedCompositeFieldContainer[MapTask]
    people: int
    finished: int
    updated_at: _timestamp_pb2.Timestamp
    def __init__(self, host: _Optional[str] = ..., app_id: _Optional[str] = ..., tasks: _Optional[_Iterable[_Union[MapTask, _Mapping]]] = ..., people: _Optional[int] = ..., finished: _Optional[int] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class MapTask(_message.Message):
    __slots__ = ("task", "starts", "completions", "steps", "source")
    TASK_FIELD_NUMBER: _ClassVar[int]
    STARTS_FIELD_NUMBER: _ClassVar[int]
    COMPLETIONS_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    task: Task
    starts: int
    completions: int
    steps: _containers.RepeatedCompositeFieldContainer[MapStep]
    source: str
    def __init__(self, task: _Optional[_Union[Task, _Mapping]] = ..., starts: _Optional[int] = ..., completions: _Optional[int] = ..., steps: _Optional[_Iterable[_Union[MapStep, _Mapping]]] = ..., source: _Optional[str] = ...) -> None: ...

class MapStep(_message.Message):
    __slots__ = ("index", "path", "action", "target_name", "target_kind", "target_key", "yours", "reached", "finished", "stalls", "left")
    INDEX_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    TARGET_NAME_FIELD_NUMBER: _ClassVar[int]
    TARGET_KIND_FIELD_NUMBER: _ClassVar[int]
    TARGET_KEY_FIELD_NUMBER: _ClassVar[int]
    YOURS_FIELD_NUMBER: _ClassVar[int]
    REACHED_FIELD_NUMBER: _ClassVar[int]
    FINISHED_FIELD_NUMBER: _ClassVar[int]
    STALLS_FIELD_NUMBER: _ClassVar[int]
    LEFT_FIELD_NUMBER: _ClassVar[int]
    index: int
    path: str
    action: StepAction
    target_name: str
    target_kind: str
    target_key: str
    yours: bool
    reached: int
    finished: int
    stalls: int
    left: int
    def __init__(self, index: _Optional[int] = ..., path: _Optional[str] = ..., action: _Optional[_Union[StepAction, str]] = ..., target_name: _Optional[str] = ..., target_kind: _Optional[str] = ..., target_key: _Optional[str] = ..., yours: bool = ..., reached: _Optional[int] = ..., finished: _Optional[int] = ..., stalls: _Optional[int] = ..., left: _Optional[int] = ...) -> None: ...

class DescribeAppRequest(_message.Message):
    __slots__ = ("app_id", "screens", "tasks")
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    SCREENS_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    app_id: str
    screens: _containers.RepeatedCompositeFieldContainer[Screen]
    tasks: _containers.RepeatedCompositeFieldContainer[DeclaredTask]
    def __init__(self, app_id: _Optional[str] = ..., screens: _Optional[_Iterable[_Union[Screen, _Mapping]]] = ..., tasks: _Optional[_Iterable[_Union[DeclaredTask, _Mapping]]] = ...) -> None: ...

class Screen(_message.Message):
    __slots__ = ("path", "name", "about")
    PATH_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    path: str
    name: str
    about: str
    def __init__(self, path: _Optional[str] = ..., name: _Optional[str] = ..., about: _Optional[str] = ...) -> None: ...

class DeclaredTask(_message.Message):
    __slots__ = ("title", "detail", "path")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    title: str
    detail: str
    path: str
    def __init__(self, title: _Optional[str] = ..., detail: _Optional[str] = ..., path: _Optional[str] = ...) -> None: ...

class DescribeAppResponse(_message.Message):
    __slots__ = ("screens", "tasks")
    SCREENS_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    screens: int
    tasks: int
    def __init__(self, screens: _Optional[int] = ..., tasks: _Optional[int] = ...) -> None: ...
