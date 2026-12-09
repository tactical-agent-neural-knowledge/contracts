from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Citation(_message.Message):
    __slots__ = ("source_key", "title", "author", "license", "url", "locator", "attribution")
    SOURCE_KEY_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    LICENSE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    LOCATOR_FIELD_NUMBER: _ClassVar[int]
    ATTRIBUTION_FIELD_NUMBER: _ClassVar[int]
    source_key: str
    title: str
    author: str
    license: str
    url: str
    locator: str
    attribution: str
    def __init__(self, source_key: _Optional[str] = ..., title: _Optional[str] = ..., author: _Optional[str] = ..., license: _Optional[str] = ..., url: _Optional[str] = ..., locator: _Optional[str] = ..., attribution: _Optional[str] = ...) -> None: ...

class Image(_message.Message):
    __slots__ = ("id", "caption", "url", "context", "citation")
    ID_FIELD_NUMBER: _ClassVar[int]
    CAPTION_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    CONTEXT_FIELD_NUMBER: _ClassVar[int]
    CITATION_FIELD_NUMBER: _ClassVar[int]
    id: str
    caption: str
    url: str
    context: str
    citation: Citation
    def __init__(self, id: _Optional[str] = ..., caption: _Optional[str] = ..., url: _Optional[str] = ..., context: _Optional[str] = ..., citation: _Optional[_Union[Citation, _Mapping]] = ...) -> None: ...

class Passage(_message.Message):
    __slots__ = ("id", "heading", "text", "citation", "score", "images")
    ID_FIELD_NUMBER: _ClassVar[int]
    HEADING_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    CITATION_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    id: str
    heading: str
    text: str
    citation: Citation
    score: float
    images: _containers.RepeatedCompositeFieldContainer[Image]
    def __init__(self, id: _Optional[str] = ..., heading: _Optional[str] = ..., text: _Optional[str] = ..., citation: _Optional[_Union[Citation, _Mapping]] = ..., score: _Optional[float] = ..., images: _Optional[_Iterable[_Union[Image, _Mapping]]] = ...) -> None: ...

class Rule(_message.Message):
    __slots__ = ("id", "key", "title", "statement", "category", "check", "params_json", "severity", "status", "quote", "citation", "reviewed_by", "reviewed_at", "concepts")
    ID_FIELD_NUMBER: _ClassVar[int]
    KEY_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STATEMENT_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    CHECK_FIELD_NUMBER: _ClassVar[int]
    PARAMS_JSON_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    QUOTE_FIELD_NUMBER: _ClassVar[int]
    CITATION_FIELD_NUMBER: _ClassVar[int]
    REVIEWED_BY_FIELD_NUMBER: _ClassVar[int]
    REVIEWED_AT_FIELD_NUMBER: _ClassVar[int]
    CONCEPTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    key: str
    title: str
    statement: str
    category: str
    check: str
    params_json: str
    severity: str
    status: str
    quote: str
    citation: Citation
    reviewed_by: str
    reviewed_at: _timestamp_pb2.Timestamp
    concepts: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., key: _Optional[str] = ..., title: _Optional[str] = ..., statement: _Optional[str] = ..., category: _Optional[str] = ..., check: _Optional[str] = ..., params_json: _Optional[str] = ..., severity: _Optional[str] = ..., status: _Optional[str] = ..., quote: _Optional[str] = ..., citation: _Optional[_Union[Citation, _Mapping]] = ..., reviewed_by: _Optional[str] = ..., reviewed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., concepts: _Optional[_Iterable[str]] = ...) -> None: ...

class Finding(_message.Message):
    __slots__ = ("rule_key", "rule_title", "severity", "object_id", "message", "measured", "expected", "citation")
    RULE_KEY_FIELD_NUMBER: _ClassVar[int]
    RULE_TITLE_FIELD_NUMBER: _ClassVar[int]
    SEVERITY_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    MEASURED_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_FIELD_NUMBER: _ClassVar[int]
    CITATION_FIELD_NUMBER: _ClassVar[int]
    rule_key: str
    rule_title: str
    severity: str
    object_id: str
    message: str
    measured: str
    expected: str
    citation: Citation
    def __init__(self, rule_key: _Optional[str] = ..., rule_title: _Optional[str] = ..., severity: _Optional[str] = ..., object_id: _Optional[str] = ..., message: _Optional[str] = ..., measured: _Optional[str] = ..., expected: _Optional[str] = ..., citation: _Optional[_Union[Citation, _Mapping]] = ...) -> None: ...

class SearchRequest(_message.Message):
    __slots__ = ("query", "limit", "images", "categories")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    CATEGORIES_FIELD_NUMBER: _ClassVar[int]
    query: str
    limit: int
    images: bool
    categories: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, query: _Optional[str] = ..., limit: _Optional[int] = ..., images: bool = ..., categories: _Optional[_Iterable[str]] = ...) -> None: ...

class SearchResponse(_message.Message):
    __slots__ = ("passages", "images", "rules")
    PASSAGES_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    RULES_FIELD_NUMBER: _ClassVar[int]
    passages: _containers.RepeatedCompositeFieldContainer[Passage]
    images: _containers.RepeatedCompositeFieldContainer[Image]
    rules: _containers.RepeatedCompositeFieldContainer[Rule]
    def __init__(self, passages: _Optional[_Iterable[_Union[Passage, _Mapping]]] = ..., images: _Optional[_Iterable[_Union[Image, _Mapping]]] = ..., rules: _Optional[_Iterable[_Union[Rule, _Mapping]]] = ...) -> None: ...

class ListRulesRequest(_message.Message):
    __slots__ = ("category", "query")
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    category: str
    query: str
    def __init__(self, category: _Optional[str] = ..., query: _Optional[str] = ...) -> None: ...

class ListRulesResponse(_message.Message):
    __slots__ = ("rules",)
    RULES_FIELD_NUMBER: _ClassVar[int]
    rules: _containers.RepeatedCompositeFieldContainer[Rule]
    def __init__(self, rules: _Optional[_Iterable[_Union[Rule, _Mapping]]] = ...) -> None: ...

class CritiqueRequest(_message.Message):
    __slots__ = ("board_id", "frame_id")
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    FRAME_ID_FIELD_NUMBER: _ClassVar[int]
    board_id: str
    frame_id: str
    def __init__(self, board_id: _Optional[str] = ..., frame_id: _Optional[str] = ...) -> None: ...

class CritiqueResponse(_message.Message):
    __slots__ = ("findings", "objects_checked", "rules_applied")
    FINDINGS_FIELD_NUMBER: _ClassVar[int]
    OBJECTS_CHECKED_FIELD_NUMBER: _ClassVar[int]
    RULES_APPLIED_FIELD_NUMBER: _ClassVar[int]
    findings: _containers.RepeatedCompositeFieldContainer[Finding]
    objects_checked: int
    rules_applied: int
    def __init__(self, findings: _Optional[_Iterable[_Union[Finding, _Mapping]]] = ..., objects_checked: _Optional[int] = ..., rules_applied: _Optional[int] = ...) -> None: ...
