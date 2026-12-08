from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.access.v1 import access_pb2 as _access_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ObjectKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    OBJECT_KIND_UNSPECIFIED: _ClassVar[ObjectKind]
    OBJECT_KIND_FRAME: _ClassVar[ObjectKind]
    OBJECT_KIND_RECT: _ClassVar[ObjectKind]
    OBJECT_KIND_ELLIPSE: _ClassVar[ObjectKind]
    OBJECT_KIND_LINE: _ClassVar[ObjectKind]
    OBJECT_KIND_ARROW: _ClassVar[ObjectKind]
    OBJECT_KIND_TEXT: _ClassVar[ObjectKind]
    OBJECT_KIND_STICKY: _ClassVar[ObjectKind]
    OBJECT_KIND_IMAGE: _ClassVar[ObjectKind]
    OBJECT_KIND_CONNECTOR: _ClassVar[ObjectKind]
    OBJECT_KIND_DRAW: _ClassVar[ObjectKind]
OBJECT_KIND_UNSPECIFIED: ObjectKind
OBJECT_KIND_FRAME: ObjectKind
OBJECT_KIND_RECT: ObjectKind
OBJECT_KIND_ELLIPSE: ObjectKind
OBJECT_KIND_LINE: ObjectKind
OBJECT_KIND_ARROW: ObjectKind
OBJECT_KIND_TEXT: ObjectKind
OBJECT_KIND_STICKY: ObjectKind
OBJECT_KIND_IMAGE: ObjectKind
OBJECT_KIND_CONNECTOR: ObjectKind
OBJECT_KIND_DRAW: ObjectKind

class Rect(_message.Message):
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

class Style(_message.Message):
    __slots__ = ("fill", "stroke", "stroke_width", "opacity", "corner_radius", "dash", "font_size", "font_weight", "align", "shadow", "blur")
    FILL_FIELD_NUMBER: _ClassVar[int]
    STROKE_FIELD_NUMBER: _ClassVar[int]
    STROKE_WIDTH_FIELD_NUMBER: _ClassVar[int]
    OPACITY_FIELD_NUMBER: _ClassVar[int]
    CORNER_RADIUS_FIELD_NUMBER: _ClassVar[int]
    DASH_FIELD_NUMBER: _ClassVar[int]
    FONT_SIZE_FIELD_NUMBER: _ClassVar[int]
    FONT_WEIGHT_FIELD_NUMBER: _ClassVar[int]
    ALIGN_FIELD_NUMBER: _ClassVar[int]
    SHADOW_FIELD_NUMBER: _ClassVar[int]
    BLUR_FIELD_NUMBER: _ClassVar[int]
    fill: str
    stroke: str
    stroke_width: float
    opacity: float
    corner_radius: float
    dash: str
    font_size: int
    font_weight: str
    align: str
    shadow: str
    blur: float
    def __init__(self, fill: _Optional[str] = ..., stroke: _Optional[str] = ..., stroke_width: _Optional[float] = ..., opacity: _Optional[float] = ..., corner_radius: _Optional[float] = ..., dash: _Optional[str] = ..., font_size: _Optional[int] = ..., font_weight: _Optional[str] = ..., align: _Optional[str] = ..., shadow: _Optional[str] = ..., blur: _Optional[float] = ...) -> None: ...

class AppFrame(_message.Message):
    __slots__ = ("repo", "ref", "path", "platform", "viewport_width", "viewport_height", "preview_url", "status", "note", "drawn_from_sha", "drawn_at", "moved_on", "moved_note", "environment", "screen", "change_id", "change_approved", "progress")
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    VIEWPORT_WIDTH_FIELD_NUMBER: _ClassVar[int]
    VIEWPORT_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_URL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    DRAWN_FROM_SHA_FIELD_NUMBER: _ClassVar[int]
    DRAWN_AT_FIELD_NUMBER: _ClassVar[int]
    MOVED_ON_FIELD_NUMBER: _ClassVar[int]
    MOVED_NOTE_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENT_FIELD_NUMBER: _ClassVar[int]
    SCREEN_FIELD_NUMBER: _ClassVar[int]
    CHANGE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANGE_APPROVED_FIELD_NUMBER: _ClassVar[int]
    PROGRESS_FIELD_NUMBER: _ClassVar[int]
    repo: str
    ref: str
    path: str
    platform: str
    viewport_width: int
    viewport_height: int
    preview_url: str
    status: str
    note: str
    drawn_from_sha: str
    drawn_at: _timestamp_pb2.Timestamp
    moved_on: bool
    moved_note: str
    environment: str
    screen: str
    change_id: str
    change_approved: bool
    progress: int
    def __init__(self, repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., platform: _Optional[str] = ..., viewport_width: _Optional[int] = ..., viewport_height: _Optional[int] = ..., preview_url: _Optional[str] = ..., status: _Optional[str] = ..., note: _Optional[str] = ..., drawn_from_sha: _Optional[str] = ..., drawn_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., moved_on: bool = ..., moved_note: _Optional[str] = ..., environment: _Optional[str] = ..., screen: _Optional[str] = ..., change_id: _Optional[str] = ..., change_approved: bool = ..., progress: _Optional[int] = ...) -> None: ...

class BoardObject(_message.Message):
    __slots__ = ("id", "kind", "at", "style", "text", "rotation", "z", "parent_id", "from_id", "to_id", "points", "file_id", "file_url", "app", "locked", "meta", "created_by", "rev", "derived", "code")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    STYLE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    ROTATION_FIELD_NUMBER: _ClassVar[int]
    Z_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_ID_FIELD_NUMBER: _ClassVar[int]
    TO_ID_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_URL_FIELD_NUMBER: _ClassVar[int]
    APP_FIELD_NUMBER: _ClassVar[int]
    LOCKED_FIELD_NUMBER: _ClassVar[int]
    META_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    REV_FIELD_NUMBER: _ClassVar[int]
    DERIVED_FIELD_NUMBER: _ClassVar[int]
    CODE_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: ObjectKind
    at: Rect
    style: Style
    text: str
    rotation: float
    z: int
    parent_id: str
    from_id: str
    to_id: str
    points: _containers.RepeatedScalarFieldContainer[float]
    file_id: str
    file_url: str
    app: AppFrame
    locked: bool
    meta: str
    created_by: str
    rev: int
    derived: Derivation
    code: CodeFrame
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[_Union[ObjectKind, str]] = ..., at: _Optional[_Union[Rect, _Mapping]] = ..., style: _Optional[_Union[Style, _Mapping]] = ..., text: _Optional[str] = ..., rotation: _Optional[float] = ..., z: _Optional[int] = ..., parent_id: _Optional[str] = ..., from_id: _Optional[str] = ..., to_id: _Optional[str] = ..., points: _Optional[_Iterable[float]] = ..., file_id: _Optional[str] = ..., file_url: _Optional[str] = ..., app: _Optional[_Union[AppFrame, _Mapping]] = ..., locked: bool = ..., meta: _Optional[str] = ..., created_by: _Optional[str] = ..., rev: _Optional[int] = ..., derived: _Optional[_Union[Derivation, _Mapping]] = ..., code: _Optional[_Union[CodeFrame, _Mapping]] = ...) -> None: ...

class CodeFrame(_message.Message):
    __slots__ = ("repo", "ref", "path", "start_line", "end_line", "content", "language", "sha", "status", "note")
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    repo: str
    ref: str
    path: str
    start_line: int
    end_line: int
    content: str
    language: str
    sha: str
    status: str
    note: str
    def __init__(self, repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., content: _Optional[str] = ..., language: _Optional[str] = ..., sha: _Optional[str] = ..., status: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class Board(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "title", "icon", "objects", "version", "created_by", "created_at", "updated_by", "updated_at", "staleness", "staleness_note", "thread_root_id", "my_role")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_BY_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    STALENESS_FIELD_NUMBER: _ClassVar[int]
    STALENESS_NOTE_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    MY_ROLE_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    title: str
    icon: str
    objects: _containers.RepeatedCompositeFieldContainer[BoardObject]
    version: int
    created_by: str
    created_at: _timestamp_pb2.Timestamp
    updated_by: str
    updated_at: _timestamp_pb2.Timestamp
    staleness: int
    staleness_note: str
    thread_root_id: str
    my_role: _access_pb2.Role
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., objects: _Optional[_Iterable[_Union[BoardObject, _Mapping]]] = ..., version: _Optional[int] = ..., created_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_by: _Optional[str] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., staleness: _Optional[int] = ..., staleness_note: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., my_role: _Optional[_Union[_access_pb2.Role, str]] = ...) -> None: ...

class BoardSummary(_message.Message):
    __slots__ = ("id", "title", "icon", "objects", "app_frames", "updated_at", "channel_id", "staleness", "staleness_note", "thread_root_id", "my_role")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    APP_FRAMES_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    STALENESS_FIELD_NUMBER: _ClassVar[int]
    STALENESS_NOTE_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    MY_ROLE_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    icon: str
    objects: int
    app_frames: int
    updated_at: _timestamp_pb2.Timestamp
    channel_id: str
    staleness: int
    staleness_note: str
    thread_root_id: str
    my_role: _access_pb2.Role
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., objects: _Optional[int] = ..., app_frames: _Optional[int] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., channel_id: _Optional[str] = ..., staleness: _Optional[int] = ..., staleness_note: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., my_role: _Optional[_Union[_access_pb2.Role, str]] = ...) -> None: ...

class ListBoardsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "limit", "stale_only", "thread_root_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    STALE_ONLY_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    limit: int
    stale_only: bool
    thread_root_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., limit: _Optional[int] = ..., stale_only: bool = ..., thread_root_id: _Optional[str] = ...) -> None: ...

class ListBoardsResponse(_message.Message):
    __slots__ = ("boards",)
    BOARDS_FIELD_NUMBER: _ClassVar[int]
    boards: _containers.RepeatedCompositeFieldContainer[BoardSummary]
    def __init__(self, boards: _Optional[_Iterable[_Union[BoardSummary, _Mapping]]] = ...) -> None: ...

class GetBoardRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class GetBoardResponse(_message.Message):
    __slots__ = ("board",)
    BOARD_FIELD_NUMBER: _ClassVar[int]
    board: Board
    def __init__(self, board: _Optional[_Union[Board, _Mapping]] = ...) -> None: ...

class CreateBoardRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "title", "icon", "objects", "template", "thread_root_id", "invites")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    INVITES_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    title: str
    icon: str
    objects: _containers.RepeatedCompositeFieldContainer[BoardObject]
    template: str
    thread_root_id: str
    invites: _containers.RepeatedCompositeFieldContainer[_access_pb2.Invite]
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., objects: _Optional[_Iterable[_Union[BoardObject, _Mapping]]] = ..., template: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., invites: _Optional[_Iterable[_Union[_access_pb2.Invite, _Mapping]]] = ...) -> None: ...

class CreateBoardResponse(_message.Message):
    __slots__ = ("board",)
    BOARD_FIELD_NUMBER: _ClassVar[int]
    board: Board
    def __init__(self, board: _Optional[_Union[Board, _Mapping]] = ...) -> None: ...

class UpdateBoardRequest(_message.Message):
    __slots__ = ("workspace_id", "id", "title", "icon", "channel_id", "set_channel")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SET_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    title: str
    icon: str
    channel_id: str
    set_channel: bool
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., channel_id: _Optional[str] = ..., set_channel: bool = ...) -> None: ...

class UpdateBoardResponse(_message.Message):
    __slots__ = ("board",)
    BOARD_FIELD_NUMBER: _ClassVar[int]
    board: Board
    def __init__(self, board: _Optional[_Union[Board, _Mapping]] = ...) -> None: ...

class DeleteBoardRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class DeleteBoardResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class PutObjectsRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "objects", "delete_ids", "base_revs")
    class BaseRevsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    DELETE_IDS_FIELD_NUMBER: _ClassVar[int]
    BASE_REVS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    objects: _containers.RepeatedCompositeFieldContainer[BoardObject]
    delete_ids: _containers.RepeatedScalarFieldContainer[str]
    base_revs: _containers.ScalarMap[str, int]
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., objects: _Optional[_Iterable[_Union[BoardObject, _Mapping]]] = ..., delete_ids: _Optional[_Iterable[str]] = ..., base_revs: _Optional[_Mapping[str, int]] = ...) -> None: ...

class PutObjectsResponse(_message.Message):
    __slots__ = ("board", "conflicts", "conflict_note")
    BOARD_FIELD_NUMBER: _ClassVar[int]
    CONFLICTS_FIELD_NUMBER: _ClassVar[int]
    CONFLICT_NOTE_FIELD_NUMBER: _ClassVar[int]
    board: Board
    conflicts: _containers.RepeatedCompositeFieldContainer[BoardObject]
    conflict_note: str
    def __init__(self, board: _Optional[_Union[Board, _Mapping]] = ..., conflicts: _Optional[_Iterable[_Union[BoardObject, _Mapping]]] = ..., conflict_note: _Optional[str] = ...) -> None: ...

class Element(_message.Message):
    __slots__ = ("source", "tag", "text", "test_id", "at", "classes", "page", "selector")
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    TAG_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    TEST_ID_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    CLASSES_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    SELECTOR_FIELD_NUMBER: _ClassVar[int]
    source: str
    tag: str
    text: str
    test_id: str
    at: Rect
    classes: _containers.RepeatedScalarFieldContainer[str]
    page: str
    selector: str
    def __init__(self, source: _Optional[str] = ..., tag: _Optional[str] = ..., text: _Optional[str] = ..., test_id: _Optional[str] = ..., at: _Optional[_Union[Rect, _Mapping]] = ..., classes: _Optional[_Iterable[str]] = ..., page: _Optional[str] = ..., selector: _Optional[str] = ...) -> None: ...

class RequestChangeRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "object_id", "element", "ask", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    ELEMENT_FIELD_NUMBER: _ClassVar[int]
    ASK_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    object_id: str
    element: Element
    ask: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ..., element: _Optional[_Union[Element, _Mapping]] = ..., ask: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class RequestChangeResponse(_message.Message):
    __slots__ = ("thread_root_id", "channel_id", "prompt", "after_object_id")
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    AFTER_OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    thread_root_id: str
    channel_id: str
    prompt: str
    after_object_id: str
    def __init__(self, thread_root_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., prompt: _Optional[str] = ..., after_object_id: _Optional[str] = ...) -> None: ...

class ApproveChangeRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "object_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    object_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ...) -> None: ...

class ApproveChangeResponse(_message.Message):
    __slots__ = ("merged", "pull_request_url", "note")
    MERGED_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_URL_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    merged: bool
    pull_request_url: str
    note: str
    def __init__(self, merged: bool = ..., pull_request_url: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class BoardTemplate(_message.Message):
    __slots__ = ("name", "title", "icon", "about", "group", "objects", "viewbox", "thumbnail_svg", "custom", "created_by", "created_at")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    VIEWBOX_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_SVG_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    name: str
    title: str
    icon: str
    about: str
    group: str
    objects: _containers.RepeatedCompositeFieldContainer[BoardObject]
    viewbox: Rect
    thumbnail_svg: str
    custom: bool
    created_by: str
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, name: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., about: _Optional[str] = ..., group: _Optional[str] = ..., objects: _Optional[_Iterable[_Union[BoardObject, _Mapping]]] = ..., viewbox: _Optional[_Union[Rect, _Mapping]] = ..., thumbnail_svg: _Optional[str] = ..., custom: bool = ..., created_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListTemplatesRequest(_message.Message):
    __slots__ = ("workspace_id", "thumbnails")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    THUMBNAILS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    thumbnails: bool
    def __init__(self, workspace_id: _Optional[str] = ..., thumbnails: bool = ...) -> None: ...

class ListTemplatesResponse(_message.Message):
    __slots__ = ("templates",)
    TEMPLATES_FIELD_NUMBER: _ClassVar[int]
    templates: _containers.RepeatedCompositeFieldContainer[BoardTemplate]
    def __init__(self, templates: _Optional[_Iterable[_Union[BoardTemplate, _Mapping]]] = ...) -> None: ...

class SaveBoardTemplateRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "name", "title", "icon", "about", "group", "object_ids", "replace")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    GROUP_FIELD_NUMBER: _ClassVar[int]
    OBJECT_IDS_FIELD_NUMBER: _ClassVar[int]
    REPLACE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    name: str
    title: str
    icon: str
    about: str
    group: str
    object_ids: _containers.RepeatedScalarFieldContainer[str]
    replace: bool
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., name: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., about: _Optional[str] = ..., group: _Optional[str] = ..., object_ids: _Optional[_Iterable[str]] = ..., replace: bool = ...) -> None: ...

class SaveBoardTemplateResponse(_message.Message):
    __slots__ = ("template",)
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    template: BoardTemplate
    def __init__(self, template: _Optional[_Union[BoardTemplate, _Mapping]] = ...) -> None: ...

class DeleteBoardTemplateRequest(_message.Message):
    __slots__ = ("workspace_id", "name")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    name: str
    def __init__(self, workspace_id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class DeleteBoardTemplateResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class BoardSlice(_message.Message):
    __slots__ = ("name", "at", "object_id")
    NAME_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    name: str
    at: Rect
    object_id: str
    def __init__(self, name: _Optional[str] = ..., at: _Optional[_Union[Rect, _Mapping]] = ..., object_id: _Optional[str] = ...) -> None: ...

class ExportBoardRequest(_message.Message):
    __slots__ = ("workspace_id", "id", "format", "object_ids", "transparent", "scale", "slice", "quality")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    OBJECT_IDS_FIELD_NUMBER: _ClassVar[int]
    TRANSPARENT_FIELD_NUMBER: _ClassVar[int]
    SCALE_FIELD_NUMBER: _ClassVar[int]
    SLICE_FIELD_NUMBER: _ClassVar[int]
    QUALITY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    format: str
    object_ids: _containers.RepeatedScalarFieldContainer[str]
    transparent: bool
    scale: int
    slice: str
    quality: int
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ..., format: _Optional[str] = ..., object_ids: _Optional[_Iterable[str]] = ..., transparent: bool = ..., scale: _Optional[int] = ..., slice: _Optional[str] = ..., quality: _Optional[int] = ...) -> None: ...

class ExportBoardResponse(_message.Message):
    __slots__ = ("filename", "content_type", "body", "width", "height", "notes")
    FILENAME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    filename: str
    content_type: str
    body: bytes
    width: int
    height: int
    notes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, filename: _Optional[str] = ..., content_type: _Optional[str] = ..., body: _Optional[bytes] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., notes: _Optional[_Iterable[str]] = ...) -> None: ...

class ListBoardSlicesRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class ListBoardSlicesResponse(_message.Message):
    __slots__ = ("slices",)
    SLICES_FIELD_NUMBER: _ClassVar[int]
    slices: _containers.RepeatedCompositeFieldContainer[BoardSlice]
    def __init__(self, slices: _Optional[_Iterable[_Union[BoardSlice, _Mapping]]] = ...) -> None: ...

class BoardEmbedRequest(_message.Message):
    __slots__ = ("workspace_id", "id", "slice", "rotate", "revoke")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    SLICE_FIELD_NUMBER: _ClassVar[int]
    ROTATE_FIELD_NUMBER: _ClassVar[int]
    REVOKE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    slice: str
    rotate: bool
    revoke: bool
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ..., slice: _Optional[str] = ..., rotate: bool = ..., revoke: bool = ...) -> None: ...

class BoardEmbedResponse(_message.Message):
    __slots__ = ("page_url", "image_url", "embedded", "created_at", "created_by")
    PAGE_URL_FIELD_NUMBER: _ClassVar[int]
    IMAGE_URL_FIELD_NUMBER: _ClassVar[int]
    EMBEDDED_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    page_url: str
    image_url: str
    embedded: bool
    created_at: _timestamp_pb2.Timestamp
    created_by: str
    def __init__(self, page_url: _Optional[str] = ..., image_url: _Optional[str] = ..., embedded: bool = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., created_by: _Optional[str] = ...) -> None: ...

class FlowStep(_message.Message):
    __slots__ = ("element", "action", "value", "note")
    ELEMENT_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    element: Element
    action: str
    value: str
    note: str
    def __init__(self, element: _Optional[_Union[Element, _Mapping]] = ..., action: _Optional[str] = ..., value: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class GenerateTestRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "object_id", "name", "steps")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    STEPS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    object_id: str
    name: str
    steps: _containers.RepeatedCompositeFieldContainer[FlowStep]
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ..., name: _Optional[str] = ..., steps: _Optional[_Iterable[_Union[FlowStep, _Mapping]]] = ...) -> None: ...

class GenerateTestResponse(_message.Message):
    __slots__ = ("playwright_path", "playwright", "maestro_path", "maestro", "skipped")
    PLAYWRIGHT_PATH_FIELD_NUMBER: _ClassVar[int]
    PLAYWRIGHT_FIELD_NUMBER: _ClassVar[int]
    MAESTRO_PATH_FIELD_NUMBER: _ClassVar[int]
    MAESTRO_FIELD_NUMBER: _ClassVar[int]
    SKIPPED_FIELD_NUMBER: _ClassVar[int]
    playwright_path: str
    playwright: str
    maestro_path: str
    maestro: str
    skipped: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, playwright_path: _Optional[str] = ..., playwright: _Optional[str] = ..., maestro_path: _Optional[str] = ..., maestro: _Optional[str] = ..., skipped: _Optional[_Iterable[str]] = ...) -> None: ...

class ReportPreviewRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "ref", "sha", "url", "retain_days")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    RETAIN_DAYS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    ref: str
    sha: str
    url: str
    retain_days: int
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., sha: _Optional[str] = ..., url: _Optional[str] = ..., retain_days: _Optional[int] = ...) -> None: ...

class ReportPreviewResponse(_message.Message):
    __slots__ = ("repo", "ref", "sha", "url", "built_at", "expires_at")
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    BUILT_AT_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    repo: str
    ref: str
    sha: str
    url: str
    built_at: _timestamp_pb2.Timestamp
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, repo: _Optional[str] = ..., ref: _Optional[str] = ..., sha: _Optional[str] = ..., url: _Optional[str] = ..., built_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListPreviewsRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListPreviewsResponse(_message.Message):
    __slots__ = ("previews",)
    PREVIEWS_FIELD_NUMBER: _ClassVar[int]
    previews: _containers.RepeatedCompositeFieldContainer[ReportPreviewResponse]
    def __init__(self, previews: _Optional[_Iterable[_Union[ReportPreviewResponse, _Mapping]]] = ...) -> None: ...

class ForgetPreviewRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "ref")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    ref: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ...) -> None: ...

class ForgetPreviewResponse(_message.Message):
    __slots__ = ("forgotten",)
    FORGOTTEN_FIELD_NUMBER: _ClassVar[int]
    forgotten: int
    def __init__(self, forgotten: _Optional[int] = ...) -> None: ...

class SchemaColumn(_message.Message):
    __slots__ = ("name", "type", "primary_key", "nullable", "references")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    PRIMARY_KEY_FIELD_NUMBER: _ClassVar[int]
    NULLABLE_FIELD_NUMBER: _ClassVar[int]
    REFERENCES_FIELD_NUMBER: _ClassVar[int]
    name: str
    type: str
    primary_key: bool
    nullable: bool
    references: str
    def __init__(self, name: _Optional[str] = ..., type: _Optional[str] = ..., primary_key: bool = ..., nullable: bool = ..., references: _Optional[str] = ...) -> None: ...

class SchemaTable(_message.Message):
    __slots__ = ("name", "schema", "columns")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SCHEMA_FIELD_NUMBER: _ClassVar[int]
    COLUMNS_FIELD_NUMBER: _ClassVar[int]
    name: str
    schema: str
    columns: _containers.RepeatedCompositeFieldContainer[SchemaColumn]
    def __init__(self, name: _Optional[str] = ..., schema: _Optional[str] = ..., columns: _Optional[_Iterable[_Union[SchemaColumn, _Mapping]]] = ...) -> None: ...

class InfraFile(_message.Message):
    __slots__ = ("path", "body")
    PATH_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    path: str
    body: str
    def __init__(self, path: _Optional[str] = ..., body: _Optional[str] = ...) -> None: ...

class ReportBoardSourceRequest(_message.Message):
    __slots__ = ("workspace_id", "kind", "name", "ref", "sha", "tables", "files", "retain_days")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    TABLES_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    RETAIN_DAYS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    kind: str
    name: str
    ref: str
    sha: str
    tables: _containers.RepeatedCompositeFieldContainer[SchemaTable]
    files: _containers.RepeatedCompositeFieldContainer[InfraFile]
    retain_days: int
    def __init__(self, workspace_id: _Optional[str] = ..., kind: _Optional[str] = ..., name: _Optional[str] = ..., ref: _Optional[str] = ..., sha: _Optional[str] = ..., tables: _Optional[_Iterable[_Union[SchemaTable, _Mapping]]] = ..., files: _Optional[_Iterable[_Union[InfraFile, _Mapping]]] = ..., retain_days: _Optional[int] = ...) -> None: ...

class BoardSource(_message.Message):
    __slots__ = ("kind", "name", "ref", "sha", "items", "reported_at", "expires_at")
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    REPORTED_AT_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    kind: str
    name: str
    ref: str
    sha: str
    items: int
    reported_at: _timestamp_pb2.Timestamp
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, kind: _Optional[str] = ..., name: _Optional[str] = ..., ref: _Optional[str] = ..., sha: _Optional[str] = ..., items: _Optional[int] = ..., reported_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ReportBoardSourceResponse(_message.Message):
    __slots__ = ("source",)
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    source: BoardSource
    def __init__(self, source: _Optional[_Union[BoardSource, _Mapping]] = ...) -> None: ...

class ListBoardSourcesRequest(_message.Message):
    __slots__ = ("workspace_id", "kind")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    kind: str
    def __init__(self, workspace_id: _Optional[str] = ..., kind: _Optional[str] = ...) -> None: ...

class ListBoardSourcesResponse(_message.Message):
    __slots__ = ("sources",)
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    sources: _containers.RepeatedCompositeFieldContainer[BoardSource]
    def __init__(self, sources: _Optional[_Iterable[_Union[BoardSource, _Mapping]]] = ...) -> None: ...

class Derivation(_message.Message):
    __slots__ = ("kind", "source", "ref", "sha", "derived_at", "moved_on", "moved_note", "moved_to_sha", "from_repo")
    KIND_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    DERIVED_AT_FIELD_NUMBER: _ClassVar[int]
    MOVED_ON_FIELD_NUMBER: _ClassVar[int]
    MOVED_NOTE_FIELD_NUMBER: _ClassVar[int]
    MOVED_TO_SHA_FIELD_NUMBER: _ClassVar[int]
    FROM_REPO_FIELD_NUMBER: _ClassVar[int]
    kind: str
    source: str
    ref: str
    sha: str
    derived_at: _timestamp_pb2.Timestamp
    moved_on: bool
    moved_note: str
    moved_to_sha: str
    from_repo: bool
    def __init__(self, kind: _Optional[str] = ..., source: _Optional[str] = ..., ref: _Optional[str] = ..., sha: _Optional[str] = ..., derived_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., moved_on: bool = ..., moved_note: _Optional[str] = ..., moved_to_sha: _Optional[str] = ..., from_repo: bool = ...) -> None: ...

class DeriveDiagramFromRepoRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "kind", "repo", "ref", "frame_id", "x", "y")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    kind: str
    repo: str
    ref: str
    frame_id: str
    x: float
    y: float
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., kind: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., frame_id: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ...) -> None: ...

class DeriveDiagramFromRepoResponse(_message.Message):
    __slots__ = ("frame_id", "board", "derivation", "notes", "kind")
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_FIELD_NUMBER: _ClassVar[int]
    DERIVATION_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    frame_id: str
    board: Board
    derivation: Derivation
    notes: _containers.RepeatedScalarFieldContainer[str]
    kind: str
    def __init__(self, frame_id: _Optional[str] = ..., board: _Optional[_Union[Board, _Mapping]] = ..., derivation: _Optional[_Union[Derivation, _Mapping]] = ..., notes: _Optional[_Iterable[str]] = ..., kind: _Optional[str] = ...) -> None: ...

class DeriveDiagramRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "kind", "source", "ref", "frame_id", "x", "y")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    kind: str
    source: str
    ref: str
    frame_id: str
    x: float
    y: float
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., kind: _Optional[str] = ..., source: _Optional[str] = ..., ref: _Optional[str] = ..., frame_id: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ...) -> None: ...

class DeriveDiagramResponse(_message.Message):
    __slots__ = ("frame_id", "board", "derivation", "notes")
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_FIELD_NUMBER: _ClassVar[int]
    DERIVATION_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    frame_id: str
    board: Board
    derivation: Derivation
    notes: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, frame_id: _Optional[str] = ..., board: _Optional[_Union[Board, _Mapping]] = ..., derivation: _Optional[_Union[Derivation, _Mapping]] = ..., notes: _Optional[_Iterable[str]] = ...) -> None: ...

class RepoEnvironment(_message.Message):
    __slots__ = ("id", "workspace_id", "repo", "name", "url", "platform", "verify_token", "verified", "verified_at", "embed", "embed_note", "checked_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    VERIFY_TOKEN_FIELD_NUMBER: _ClassVar[int]
    VERIFIED_FIELD_NUMBER: _ClassVar[int]
    VERIFIED_AT_FIELD_NUMBER: _ClassVar[int]
    EMBED_FIELD_NUMBER: _ClassVar[int]
    EMBED_NOTE_FIELD_NUMBER: _ClassVar[int]
    CHECKED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    repo: str
    name: str
    url: str
    platform: str
    verify_token: str
    verified: bool
    verified_at: _timestamp_pb2.Timestamp
    embed: str
    embed_note: str
    checked_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., name: _Optional[str] = ..., url: _Optional[str] = ..., platform: _Optional[str] = ..., verify_token: _Optional[str] = ..., verified: bool = ..., verified_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., embed: _Optional[str] = ..., embed_note: _Optional[str] = ..., checked_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListRepoEnvironmentsRequest(_message.Message):
    __slots__ = ("workspace_id", "repo")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ...) -> None: ...

class ListRepoEnvironmentsResponse(_message.Message):
    __slots__ = ("environments",)
    ENVIRONMENTS_FIELD_NUMBER: _ClassVar[int]
    environments: _containers.RepeatedCompositeFieldContainer[RepoEnvironment]
    def __init__(self, environments: _Optional[_Iterable[_Union[RepoEnvironment, _Mapping]]] = ...) -> None: ...

class SetRepoEnvironmentRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "name", "url", "platform")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    name: str
    url: str
    platform: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., name: _Optional[str] = ..., url: _Optional[str] = ..., platform: _Optional[str] = ...) -> None: ...

class SetRepoEnvironmentResponse(_message.Message):
    __slots__ = ("environment",)
    ENVIRONMENT_FIELD_NUMBER: _ClassVar[int]
    environment: RepoEnvironment
    def __init__(self, environment: _Optional[_Union[RepoEnvironment, _Mapping]] = ...) -> None: ...

class VerifyRepoEnvironmentRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class VerifyRepoEnvironmentResponse(_message.Message):
    __slots__ = ("environment",)
    ENVIRONMENT_FIELD_NUMBER: _ClassVar[int]
    environment: RepoEnvironment
    def __init__(self, environment: _Optional[_Union[RepoEnvironment, _Mapping]] = ...) -> None: ...

class DeleteRepoEnvironmentRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class DeleteRepoEnvironmentResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListRepoRoutesRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "ref")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    ref: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ...) -> None: ...

class RepoRoute(_message.Message):
    __slots__ = ("path", "file", "platform", "dynamic")
    PATH_FIELD_NUMBER: _ClassVar[int]
    FILE_FIELD_NUMBER: _ClassVar[int]
    PLATFORM_FIELD_NUMBER: _ClassVar[int]
    DYNAMIC_FIELD_NUMBER: _ClassVar[int]
    path: str
    file: str
    platform: str
    dynamic: bool
    def __init__(self, path: _Optional[str] = ..., file: _Optional[str] = ..., platform: _Optional[str] = ..., dynamic: bool = ...) -> None: ...

class ListRepoRoutesResponse(_message.Message):
    __slots__ = ("routes", "framework", "note")
    ROUTES_FIELD_NUMBER: _ClassVar[int]
    FRAMEWORK_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    routes: _containers.RepeatedCompositeFieldContainer[RepoRoute]
    framework: str
    note: str
    def __init__(self, routes: _Optional[_Iterable[_Union[RepoRoute, _Mapping]]] = ..., framework: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class RemoteView(_message.Message):
    __slots__ = ("id", "board_id", "object_id", "repo", "ref", "url", "created_at", "expires_at", "created_by", "stopped")
    ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    STOPPED_FIELD_NUMBER: _ClassVar[int]
    id: str
    board_id: str
    object_id: str
    repo: str
    ref: str
    url: str
    created_at: _timestamp_pb2.Timestamp
    expires_at: _timestamp_pb2.Timestamp
    created_by: str
    stopped: bool
    def __init__(self, id: _Optional[str] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., url: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., created_by: _Optional[str] = ..., stopped: bool = ...) -> None: ...

class CreateRemoteViewRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "object_id", "hours")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    HOURS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    object_id: str
    hours: int
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ..., hours: _Optional[int] = ...) -> None: ...

class CreateRemoteViewResponse(_message.Message):
    __slots__ = ("view",)
    VIEW_FIELD_NUMBER: _ClassVar[int]
    view: RemoteView
    def __init__(self, view: _Optional[_Union[RemoteView, _Mapping]] = ...) -> None: ...

class ListRemoteViewsRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ...) -> None: ...

class ListRemoteViewsResponse(_message.Message):
    __slots__ = ("views",)
    VIEWS_FIELD_NUMBER: _ClassVar[int]
    views: _containers.RepeatedCompositeFieldContainer[RemoteView]
    def __init__(self, views: _Optional[_Iterable[_Union[RemoteView, _Mapping]]] = ...) -> None: ...

class StopRemoteViewsRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "object_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    object_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ...) -> None: ...

class StopRemoteViewsResponse(_message.Message):
    __slots__ = ("stopped",)
    STOPPED_FIELD_NUMBER: _ClassVar[int]
    stopped: int
    def __init__(self, stopped: _Optional[int] = ...) -> None: ...

class ReadElementRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "object_id", "x", "y")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    object_id: str
    x: float
    y: float
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ...) -> None: ...

class ReadElementResponse(_message.Message):
    __slots__ = ("element", "note")
    ELEMENT_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    element: Element
    note: str
    def __init__(self, element: _Optional[_Union[Element, _Mapping]] = ..., note: _Optional[str] = ...) -> None: ...

class AppSetup(_message.Message):
    __slots__ = ("repo", "hosting", "framework", "environments", "bridge", "pull_request_url", "pull_request_state", "note")
    REPO_FIELD_NUMBER: _ClassVar[int]
    HOSTING_FIELD_NUMBER: _ClassVar[int]
    FRAMEWORK_FIELD_NUMBER: _ClassVar[int]
    ENVIRONMENTS_FIELD_NUMBER: _ClassVar[int]
    BRIDGE_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_URL_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_STATE_FIELD_NUMBER: _ClassVar[int]
    NOTE_FIELD_NUMBER: _ClassVar[int]
    repo: str
    hosting: str
    framework: str
    environments: _containers.RepeatedCompositeFieldContainer[RepoEnvironment]
    bridge: str
    pull_request_url: str
    pull_request_state: str
    note: str
    def __init__(self, repo: _Optional[str] = ..., hosting: _Optional[str] = ..., framework: _Optional[str] = ..., environments: _Optional[_Iterable[_Union[RepoEnvironment, _Mapping]]] = ..., bridge: _Optional[str] = ..., pull_request_url: _Optional[str] = ..., pull_request_state: _Optional[str] = ..., note: _Optional[str] = ...) -> None: ...

class GetAppSetupRequest(_message.Message):
    __slots__ = ("workspace_id", "repo")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ...) -> None: ...

class GetAppSetupResponse(_message.Message):
    __slots__ = ("setup",)
    SETUP_FIELD_NUMBER: _ClassVar[int]
    setup: AppSetup
    def __init__(self, setup: _Optional[_Union[AppSetup, _Mapping]] = ...) -> None: ...

class ConnectAppRequest(_message.Message):
    __slots__ = ("workspace_id", "repo", "url", "name", "open_pull_request")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    OPEN_PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    repo: str
    url: str
    name: str
    open_pull_request: bool
    def __init__(self, workspace_id: _Optional[str] = ..., repo: _Optional[str] = ..., url: _Optional[str] = ..., name: _Optional[str] = ..., open_pull_request: bool = ...) -> None: ...

class ConnectAppResponse(_message.Message):
    __slots__ = ("setup",)
    SETUP_FIELD_NUMBER: _ClassVar[int]
    setup: AppSetup
    def __init__(self, setup: _Optional[_Union[AppSetup, _Mapping]] = ...) -> None: ...

class LibraryItem(_message.Message):
    __slots__ = ("id", "name", "about", "credit", "tags", "objects", "viewbox", "thumbnail_svg", "published_by", "publisher_name", "published_at", "updated_at", "uses", "version", "mine")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    CREDIT_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    VIEWBOX_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_SVG_FIELD_NUMBER: _ClassVar[int]
    PUBLISHED_BY_FIELD_NUMBER: _ClassVar[int]
    PUBLISHER_NAME_FIELD_NUMBER: _ClassVar[int]
    PUBLISHED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    USES_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    MINE_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    about: str
    credit: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    objects: _containers.RepeatedCompositeFieldContainer[BoardObject]
    viewbox: Rect
    thumbnail_svg: str
    published_by: str
    publisher_name: str
    published_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    uses: int
    version: int
    mine: bool
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., about: _Optional[str] = ..., credit: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., objects: _Optional[_Iterable[_Union[BoardObject, _Mapping]]] = ..., viewbox: _Optional[_Union[Rect, _Mapping]] = ..., thumbnail_svg: _Optional[str] = ..., published_by: _Optional[str] = ..., publisher_name: _Optional[str] = ..., published_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., uses: _Optional[int] = ..., version: _Optional[int] = ..., mine: bool = ...) -> None: ...

class PublishLibraryItemRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "object_ids", "name", "about", "credit", "tags", "replace_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_IDS_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    CREDIT_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    REPLACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    object_ids: _containers.RepeatedScalarFieldContainer[str]
    name: str
    about: str
    credit: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    replace_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., object_ids: _Optional[_Iterable[str]] = ..., name: _Optional[str] = ..., about: _Optional[str] = ..., credit: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., replace_id: _Optional[str] = ...) -> None: ...

class PublishLibraryItemResponse(_message.Message):
    __slots__ = ("item",)
    ITEM_FIELD_NUMBER: _ClassVar[int]
    item: LibraryItem
    def __init__(self, item: _Optional[_Union[LibraryItem, _Mapping]] = ...) -> None: ...

class ListLibraryItemsRequest(_message.Message):
    __slots__ = ("workspace_id", "query", "tag", "sort", "mine", "thumbnails", "limit", "cursor")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    TAG_FIELD_NUMBER: _ClassVar[int]
    SORT_FIELD_NUMBER: _ClassVar[int]
    MINE_FIELD_NUMBER: _ClassVar[int]
    THUMBNAILS_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    query: str
    tag: str
    sort: str
    mine: bool
    thumbnails: bool
    limit: int
    cursor: str
    def __init__(self, workspace_id: _Optional[str] = ..., query: _Optional[str] = ..., tag: _Optional[str] = ..., sort: _Optional[str] = ..., mine: bool = ..., thumbnails: bool = ..., limit: _Optional[int] = ..., cursor: _Optional[str] = ...) -> None: ...

class ListLibraryItemsResponse(_message.Message):
    __slots__ = ("items", "next_cursor", "tags")
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    items: _containers.RepeatedCompositeFieldContainer[LibraryItem]
    next_cursor: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, items: _Optional[_Iterable[_Union[LibraryItem, _Mapping]]] = ..., next_cursor: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ...) -> None: ...

class UseLibraryItemRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class UseLibraryItemResponse(_message.Message):
    __slots__ = ("item",)
    ITEM_FIELD_NUMBER: _ClassVar[int]
    item: LibraryItem
    def __init__(self, item: _Optional[_Union[LibraryItem, _Mapping]] = ...) -> None: ...

class UnpublishLibraryItemRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class UnpublishLibraryItemResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListBoardAccessRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ...) -> None: ...

class ListBoardAccessResponse(_message.Message):
    __slots__ = ("grants", "channel_id")
    GRANTS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    grants: _containers.RepeatedCompositeFieldContainer[_access_pb2.Grant]
    channel_id: str
    def __init__(self, grants: _Optional[_Iterable[_Union[_access_pb2.Grant, _Mapping]]] = ..., channel_id: _Optional[str] = ...) -> None: ...

class SetBoardAccessRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "user_id", "role")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    user_id: str
    role: _access_pb2.Role
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., user_id: _Optional[str] = ..., role: _Optional[_Union[_access_pb2.Role, str]] = ...) -> None: ...

class SetBoardAccessResponse(_message.Message):
    __slots__ = ("grants",)
    GRANTS_FIELD_NUMBER: _ClassVar[int]
    grants: _containers.RepeatedCompositeFieldContainer[_access_pb2.Grant]
    def __init__(self, grants: _Optional[_Iterable[_Union[_access_pb2.Grant, _Mapping]]] = ...) -> None: ...

class RemoveBoardAccessRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "user_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    user_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., user_id: _Optional[str] = ...) -> None: ...

class RemoveBoardAccessResponse(_message.Message):
    __slots__ = ("grants",)
    GRANTS_FIELD_NUMBER: _ClassVar[int]
    grants: _containers.RepeatedCompositeFieldContainer[_access_pb2.Grant]
    def __init__(self, grants: _Optional[_Iterable[_Union[_access_pb2.Grant, _Mapping]]] = ...) -> None: ...

class ReplayFrame(_message.Message):
    __slots__ = ("at", "objects", "delete_ids", "live", "state")
    AT_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_FIELD_NUMBER: _ClassVar[int]
    DELETE_IDS_FIELD_NUMBER: _ClassVar[int]
    LIVE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    at: _timestamp_pb2.Timestamp
    objects: _containers.RepeatedCompositeFieldContainer[BoardObject]
    delete_ids: _containers.RepeatedScalarFieldContainer[str]
    live: str
    state: str
    def __init__(self, at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., objects: _Optional[_Iterable[_Union[BoardObject, _Mapping]]] = ..., delete_ids: _Optional[_Iterable[str]] = ..., live: _Optional[str] = ..., state: _Optional[str] = ...) -> None: ...

class RunReplay(_message.Message):
    __slots__ = ("run_id", "title", "started_at", "ended_at", "state", "frames", "board_id", "runs")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    ENDED_AT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    FRAMES_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    RUNS_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    title: str
    started_at: _timestamp_pb2.Timestamp
    ended_at: _timestamp_pb2.Timestamp
    state: str
    frames: _containers.RepeatedCompositeFieldContainer[ReplayFrame]
    board_id: str
    runs: _containers.RepeatedCompositeFieldContainer[RunReplaySummary]
    def __init__(self, run_id: _Optional[str] = ..., title: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ended_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., state: _Optional[str] = ..., frames: _Optional[_Iterable[_Union[ReplayFrame, _Mapping]]] = ..., board_id: _Optional[str] = ..., runs: _Optional[_Iterable[_Union[RunReplaySummary, _Mapping]]] = ...) -> None: ...

class RunReplaySummary(_message.Message):
    __slots__ = ("run_id", "title", "started_at", "state")
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    run_id: str
    title: str
    started_at: _timestamp_pb2.Timestamp
    state: str
    def __init__(self, run_id: _Optional[str] = ..., title: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., state: _Optional[str] = ...) -> None: ...

class GetRunReplayRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "run_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    run_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., run_id: _Optional[str] = ...) -> None: ...

class GetRunReplayResponse(_message.Message):
    __slots__ = ("replay",)
    REPLAY_FIELD_NUMBER: _ClassVar[int]
    replay: RunReplay
    def __init__(self, replay: _Optional[_Union[RunReplay, _Mapping]] = ...) -> None: ...

class ShareRunReplayRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id", "run_id", "hours")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    RUN_ID_FIELD_NUMBER: _ClassVar[int]
    HOURS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    run_id: str
    hours: int
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ..., run_id: _Optional[str] = ..., hours: _Optional[int] = ...) -> None: ...

class ShareRunReplayResponse(_message.Message):
    __slots__ = ("url", "expires_at")
    URL_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    url: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, url: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class StopRunReplaySharesRequest(_message.Message):
    __slots__ = ("workspace_id", "board_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    board_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., board_id: _Optional[str] = ...) -> None: ...

class StopRunReplaySharesResponse(_message.Message):
    __slots__ = ("stopped",)
    STOPPED_FIELD_NUMBER: _ClassVar[int]
    stopped: int
    def __init__(self, stopped: _Optional[int] = ...) -> None: ...

class GetSharedRunReplayRequest(_message.Message):
    __slots__ = ("token",)
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    token: str
    def __init__(self, token: _Optional[str] = ...) -> None: ...

class GetSharedRunReplayResponse(_message.Message):
    __slots__ = ("replay",)
    REPLAY_FIELD_NUMBER: _ClassVar[int]
    replay: RunReplay
    def __init__(self, replay: _Optional[_Union[RunReplay, _Mapping]] = ...) -> None: ...
