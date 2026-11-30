from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.apps.v1 import apps_pb2 as _apps_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class SearchWebRequest(_message.Message):
    __slots__ = ("conversation_id", "query", "limit")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    query: str
    limit: int
    def __init__(self, conversation_id: _Optional[str] = ..., query: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class SearchWebResponse(_message.Message):
    __slots__ = ("results",)
    RESULTS_FIELD_NUMBER: _ClassVar[int]
    results: _containers.RepeatedCompositeFieldContainer[SearchResult]
    def __init__(self, results: _Optional[_Iterable[_Union[SearchResult, _Mapping]]] = ...) -> None: ...

class SearchResult(_message.Message):
    __slots__ = ("title", "url", "display_url", "snippet")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_URL_FIELD_NUMBER: _ClassVar[int]
    SNIPPET_FIELD_NUMBER: _ClassVar[int]
    title: str
    url: str
    display_url: str
    snippet: str
    def __init__(self, title: _Optional[str] = ..., url: _Optional[str] = ..., display_url: _Optional[str] = ..., snippet: _Optional[str] = ...) -> None: ...

class Page(_message.Message):
    __slots__ = ("id", "conversation_id", "url", "title", "owner_id", "owner_name", "opened_at", "state", "reason", "driver_id", "driver_name", "site_reading", "site_pages")
    ID_FIELD_NUMBER: _ClassVar[int]
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    OWNER_ID_FIELD_NUMBER: _ClassVar[int]
    OWNER_NAME_FIELD_NUMBER: _ClassVar[int]
    OPENED_AT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    DRIVER_ID_FIELD_NUMBER: _ClassVar[int]
    DRIVER_NAME_FIELD_NUMBER: _ClassVar[int]
    SITE_READING_FIELD_NUMBER: _ClassVar[int]
    SITE_PAGES_FIELD_NUMBER: _ClassVar[int]
    id: str
    conversation_id: str
    url: str
    title: str
    owner_id: str
    owner_name: str
    opened_at: _timestamp_pb2.Timestamp
    state: str
    reason: str
    driver_id: str
    driver_name: str
    site_reading: bool
    site_pages: int
    def __init__(self, id: _Optional[str] = ..., conversation_id: _Optional[str] = ..., url: _Optional[str] = ..., title: _Optional[str] = ..., owner_id: _Optional[str] = ..., owner_name: _Optional[str] = ..., opened_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., state: _Optional[str] = ..., reason: _Optional[str] = ..., driver_id: _Optional[str] = ..., driver_name: _Optional[str] = ..., site_reading: bool = ..., site_pages: _Optional[int] = ...) -> None: ...

class SetDriverRequest(_message.Message):
    __slots__ = ("page_id", "user_id")
    PAGE_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    page_id: str
    user_id: str
    def __init__(self, page_id: _Optional[str] = ..., user_id: _Optional[str] = ...) -> None: ...

class SetDriverResponse(_message.Message):
    __slots__ = ("page",)
    PAGE_FIELD_NUMBER: _ClassVar[int]
    page: Page
    def __init__(self, page: _Optional[_Union[Page, _Mapping]] = ...) -> None: ...

class OpenPageRequest(_message.Message):
    __slots__ = ("conversation_id", "url", "viewport_width", "viewport_height")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    VIEWPORT_WIDTH_FIELD_NUMBER: _ClassVar[int]
    VIEWPORT_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    url: str
    viewport_width: int
    viewport_height: int
    def __init__(self, conversation_id: _Optional[str] = ..., url: _Optional[str] = ..., viewport_width: _Optional[int] = ..., viewport_height: _Optional[int] = ...) -> None: ...

class OpenPageResponse(_message.Message):
    __slots__ = ("page",)
    PAGE_FIELD_NUMBER: _ClassVar[int]
    page: Page
    def __init__(self, page: _Optional[_Union[Page, _Mapping]] = ...) -> None: ...

class ClosePageRequest(_message.Message):
    __slots__ = ("page_id",)
    PAGE_ID_FIELD_NUMBER: _ClassVar[int]
    page_id: str
    def __init__(self, page_id: _Optional[str] = ...) -> None: ...

class ClosePageResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListPagesRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class ListPagesResponse(_message.Message):
    __slots__ = ("pages",)
    PAGES_FIELD_NUMBER: _ClassVar[int]
    pages: _containers.RepeatedCompositeFieldContainer[Page]
    def __init__(self, pages: _Optional[_Iterable[_Union[Page, _Mapping]]] = ...) -> None: ...

class ActRequest(_message.Message):
    __slots__ = ("page_id", "tap", "type", "key", "scroll", "back", "forward", "navigate", "reload", "tap_page", "scroll_to")
    PAGE_ID_FIELD_NUMBER: _ClassVar[int]
    TAP_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    SCROLL_FIELD_NUMBER: _ClassVar[int]
    BACK_FIELD_NUMBER: _ClassVar[int]
    FORWARD_FIELD_NUMBER: _ClassVar[int]
    NAVIGATE_FIELD_NUMBER: _ClassVar[int]
    RELOAD_FIELD_NUMBER: _ClassVar[int]
    TAP_PAGE_FIELD_NUMBER: _ClassVar[int]
    SCROLL_TO_FIELD_NUMBER: _ClassVar[int]
    page_id: str
    tap: Point
    type: str
    key: str
    scroll: int
    back: bool
    forward: bool
    navigate: str
    reload: bool
    tap_page: Point
    scroll_to: int
    def __init__(self, page_id: _Optional[str] = ..., tap: _Optional[_Union[Point, _Mapping]] = ..., type: _Optional[str] = ..., key: _Optional[str] = ..., scroll: _Optional[int] = ..., back: bool = ..., forward: bool = ..., navigate: _Optional[str] = ..., reload: bool = ..., tap_page: _Optional[_Union[Point, _Mapping]] = ..., scroll_to: _Optional[int] = ...) -> None: ...

class Point(_message.Message):
    __slots__ = ("x", "y")
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    x: float
    y: float
    def __init__(self, x: _Optional[float] = ..., y: _Optional[float] = ...) -> None: ...

class ActResponse(_message.Message):
    __slots__ = ("page",)
    PAGE_FIELD_NUMBER: _ClassVar[int]
    page: Page
    def __init__(self, page: _Optional[_Union[Page, _Mapping]] = ...) -> None: ...

class WatchPageRequest(_message.Message):
    __slots__ = ("page_id", "tiles")
    PAGE_ID_FIELD_NUMBER: _ClassVar[int]
    TILES_FIELD_NUMBER: _ClassVar[int]
    page_id: str
    tiles: bool
    def __init__(self, page_id: _Optional[str] = ..., tiles: bool = ...) -> None: ...

class WatchPageResponse(_message.Message):
    __slots__ = ("frame", "page", "capture", "tile")
    FRAME_FIELD_NUMBER: _ClassVar[int]
    PAGE_FIELD_NUMBER: _ClassVar[int]
    CAPTURE_FIELD_NUMBER: _ClassVar[int]
    TILE_FIELD_NUMBER: _ClassVar[int]
    frame: Frame
    page: Page
    capture: Capture
    tile: Tile
    def __init__(self, frame: _Optional[_Union[Frame, _Mapping]] = ..., page: _Optional[_Union[Page, _Mapping]] = ..., capture: _Optional[_Union[Capture, _Mapping]] = ..., tile: _Optional[_Union[Tile, _Mapping]] = ...) -> None: ...

class Capture(_message.Message):
    __slots__ = ("id", "url", "title", "at", "width", "viewport_height", "scroll_height", "captured_height", "scroll_y", "tiles", "targets", "sections", "ahead")
    ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    VIEWPORT_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    SCROLL_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    CAPTURED_HEIGHT_FIELD_NUMBER: _ClassVar[int]
    SCROLL_Y_FIELD_NUMBER: _ClassVar[int]
    TILES_FIELD_NUMBER: _ClassVar[int]
    TARGETS_FIELD_NUMBER: _ClassVar[int]
    SECTIONS_FIELD_NUMBER: _ClassVar[int]
    AHEAD_FIELD_NUMBER: _ClassVar[int]
    id: int
    url: str
    title: str
    at: _timestamp_pb2.Timestamp
    width: int
    viewport_height: int
    scroll_height: int
    captured_height: int
    scroll_y: int
    tiles: int
    targets: _containers.RepeatedCompositeFieldContainer[Target]
    sections: _containers.RepeatedCompositeFieldContainer[Section]
    ahead: bool
    def __init__(self, id: _Optional[int] = ..., url: _Optional[str] = ..., title: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., width: _Optional[int] = ..., viewport_height: _Optional[int] = ..., scroll_height: _Optional[int] = ..., captured_height: _Optional[int] = ..., scroll_y: _Optional[int] = ..., tiles: _Optional[int] = ..., targets: _Optional[_Iterable[_Union[Target, _Mapping]]] = ..., sections: _Optional[_Iterable[_Union[Section, _Mapping]]] = ..., ahead: bool = ...) -> None: ...

class Tile(_message.Message):
    __slots__ = ("capture_id", "index", "y", "height", "jpeg", "scale")
    CAPTURE_ID_FIELD_NUMBER: _ClassVar[int]
    INDEX_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    JPEG_FIELD_NUMBER: _ClassVar[int]
    SCALE_FIELD_NUMBER: _ClassVar[int]
    capture_id: int
    index: int
    y: int
    height: int
    jpeg: bytes
    scale: float
    def __init__(self, capture_id: _Optional[int] = ..., index: _Optional[int] = ..., y: _Optional[int] = ..., height: _Optional[int] = ..., jpeg: _Optional[bytes] = ..., scale: _Optional[float] = ...) -> None: ...

class Target(_message.Message):
    __slots__ = ("kind", "name", "href", "x", "y", "w", "h", "navigates")
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    HREF_FIELD_NUMBER: _ClassVar[int]
    X_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    W_FIELD_NUMBER: _ClassVar[int]
    H_FIELD_NUMBER: _ClassVar[int]
    NAVIGATES_FIELD_NUMBER: _ClassVar[int]
    kind: str
    name: str
    href: str
    x: float
    y: float
    w: float
    h: float
    navigates: bool
    def __init__(self, kind: _Optional[str] = ..., name: _Optional[str] = ..., href: _Optional[str] = ..., x: _Optional[float] = ..., y: _Optional[float] = ..., w: _Optional[float] = ..., h: _Optional[float] = ..., navigates: bool = ...) -> None: ...

class Section(_message.Message):
    __slots__ = ("name", "y", "level")
    NAME_FIELD_NUMBER: _ClassVar[int]
    Y_FIELD_NUMBER: _ClassVar[int]
    LEVEL_FIELD_NUMBER: _ClassVar[int]
    name: str
    y: int
    level: int
    def __init__(self, name: _Optional[str] = ..., y: _Optional[int] = ..., level: _Optional[int] = ...) -> None: ...

class Frame(_message.Message):
    __slots__ = ("jpeg", "width", "height", "url", "title", "at", "marks", "waiting_for_tap", "scroll_y", "capture_id")
    JPEG_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    MARKS_FIELD_NUMBER: _ClassVar[int]
    WAITING_FOR_TAP_FIELD_NUMBER: _ClassVar[int]
    SCROLL_Y_FIELD_NUMBER: _ClassVar[int]
    CAPTURE_ID_FIELD_NUMBER: _ClassVar[int]
    jpeg: bytes
    width: int
    height: int
    url: str
    title: str
    at: _timestamp_pb2.Timestamp
    marks: _containers.RepeatedCompositeFieldContainer[_apps_pb2.Mark]
    waiting_for_tap: str
    scroll_y: int
    capture_id: int
    def __init__(self, jpeg: _Optional[bytes] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., url: _Optional[str] = ..., title: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., marks: _Optional[_Iterable[_Union[_apps_pb2.Mark, _Mapping]]] = ..., waiting_for_tap: _Optional[str] = ..., scroll_y: _Optional[int] = ..., capture_id: _Optional[int] = ...) -> None: ...
