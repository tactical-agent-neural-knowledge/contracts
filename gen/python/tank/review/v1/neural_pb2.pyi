from tank.review.v1 import review_pb2 as _review_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class TimedNote(_message.Message):
    __slots__ = ("start_ms", "end_ms", "text")
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    start_ms: int
    end_ms: int
    text: str
    def __init__(self, start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class FirstReviewRequest(_message.Message):
    __slots__ = ("asset_id", "brief")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    BRIEF_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    brief: str
    def __init__(self, asset_id: _Optional[str] = ..., brief: _Optional[str] = ...) -> None: ...

class FirstReviewResponse(_message.Message):
    __slots__ = ("comments",)
    COMMENTS_FIELD_NUMBER: _ClassVar[int]
    comments: _containers.RepeatedCompositeFieldContainer[_review_pb2.Comment]
    def __init__(self, comments: _Optional[_Iterable[_Union[_review_pb2.Comment, _Mapping]]] = ...) -> None: ...

class SplitNotesRequest(_message.Message):
    __slots__ = ("asset_id", "text", "at_ms", "save")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    AT_MS_FIELD_NUMBER: _ClassVar[int]
    SAVE_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    text: str
    at_ms: int
    save: bool
    def __init__(self, asset_id: _Optional[str] = ..., text: _Optional[str] = ..., at_ms: _Optional[int] = ..., save: bool = ...) -> None: ...

class SplitNotesResponse(_message.Message):
    __slots__ = ("comments",)
    COMMENTS_FIELD_NUMBER: _ClassVar[int]
    comments: _containers.RepeatedCompositeFieldContainer[_review_pb2.Comment]
    def __init__(self, comments: _Optional[_Iterable[_Union[_review_pb2.Comment, _Mapping]]] = ...) -> None: ...

class RollUpCommentsRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class ChangeItem(_message.Message):
    __slots__ = ("text", "comment_ids")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    COMMENT_IDS_FIELD_NUMBER: _ClassVar[int]
    text: str
    comment_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, text: _Optional[str] = ..., comment_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class ChangeGroup(_message.Message):
    __slots__ = ("kind", "items")
    KIND_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    kind: str
    items: _containers.RepeatedCompositeFieldContainer[ChangeItem]
    def __init__(self, kind: _Optional[str] = ..., items: _Optional[_Iterable[_Union[ChangeItem, _Mapping]]] = ...) -> None: ...

class RollUpCommentsResponse(_message.Message):
    __slots__ = ("groups", "conflicts")
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    CONFLICTS_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[ChangeGroup]
    conflicts: _containers.RepeatedCompositeFieldContainer[ChangeItem]
    def __init__(self, groups: _Optional[_Iterable[_Union[ChangeGroup, _Mapping]]] = ..., conflicts: _Optional[_Iterable[_Union[ChangeItem, _Mapping]]] = ...) -> None: ...

class CheckFixesRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class FixCheck(_message.Message):
    __slots__ = ("comment_id", "looks_fixed", "why")
    COMMENT_ID_FIELD_NUMBER: _ClassVar[int]
    LOOKS_FIXED_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    comment_id: str
    looks_fixed: bool
    why: str
    def __init__(self, comment_id: _Optional[str] = ..., looks_fixed: bool = ..., why: _Optional[str] = ...) -> None: ...

class CheckFixesResponse(_message.Message):
    __slots__ = ("checks", "from_version", "to_version")
    CHECKS_FIELD_NUMBER: _ClassVar[int]
    FROM_VERSION_FIELD_NUMBER: _ClassVar[int]
    TO_VERSION_FIELD_NUMBER: _ClassVar[int]
    checks: _containers.RepeatedCompositeFieldContainer[FixCheck]
    from_version: int
    to_version: int
    def __init__(self, checks: _Optional[_Iterable[_Union[FixCheck, _Mapping]]] = ..., from_version: _Optional[int] = ..., to_version: _Optional[int] = ...) -> None: ...

class SubtitlesRequest(_message.Message):
    __slots__ = ("asset_id", "format", "language")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    format: str
    language: str
    def __init__(self, asset_id: _Optional[str] = ..., format: _Optional[str] = ..., language: _Optional[str] = ...) -> None: ...

class SubtitlesResponse(_message.Message):
    __slots__ = ("text", "filename", "language")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    FILENAME_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    text: str
    filename: str
    language: str
    def __init__(self, text: _Optional[str] = ..., filename: _Optional[str] = ..., language: _Optional[str] = ...) -> None: ...

class PracticeAudienceRequest(_message.Message):
    __slots__ = ("asset_id", "personas")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    PERSONAS_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    personas: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, asset_id: _Optional[str] = ..., personas: _Optional[_Iterable[str]] = ...) -> None: ...

class PersonaWatch(_message.Message):
    __slots__ = ("persona", "leaves_at_ms", "why", "moments")
    PERSONA_FIELD_NUMBER: _ClassVar[int]
    LEAVES_AT_MS_FIELD_NUMBER: _ClassVar[int]
    WHY_FIELD_NUMBER: _ClassVar[int]
    MOMENTS_FIELD_NUMBER: _ClassVar[int]
    persona: str
    leaves_at_ms: int
    why: str
    moments: _containers.RepeatedCompositeFieldContainer[TimedNote]
    def __init__(self, persona: _Optional[str] = ..., leaves_at_ms: _Optional[int] = ..., why: _Optional[str] = ..., moments: _Optional[_Iterable[_Union[TimedNote, _Mapping]]] = ...) -> None: ...

class PracticeAudienceResponse(_message.Message):
    __slots__ = ("watches",)
    WATCHES_FIELD_NUMBER: _ClassVar[int]
    watches: _containers.RepeatedCompositeFieldContainer[PersonaWatch]
    def __init__(self, watches: _Optional[_Iterable[_Union[PersonaWatch, _Mapping]]] = ...) -> None: ...

class AskVideoRequest(_message.Message):
    __slots__ = ("asset_id", "question")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    question: str
    def __init__(self, asset_id: _Optional[str] = ..., question: _Optional[str] = ...) -> None: ...

class AskVideoResponse(_message.Message):
    __slots__ = ("answer", "moments")
    ANSWER_FIELD_NUMBER: _ClassVar[int]
    MOMENTS_FIELD_NUMBER: _ClassVar[int]
    answer: str
    moments: _containers.RepeatedCompositeFieldContainer[TimedNote]
    def __init__(self, answer: _Optional[str] = ..., moments: _Optional[_Iterable[_Union[TimedNote, _Mapping]]] = ...) -> None: ...

class AskReviewVideoRequest(_message.Message):
    __slots__ = ("session", "asset_id", "question")
    SESSION_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    session: str
    asset_id: str
    question: str
    def __init__(self, session: _Optional[str] = ..., asset_id: _Optional[str] = ..., question: _Optional[str] = ...) -> None: ...

class AskReviewVideoResponse(_message.Message):
    __slots__ = ("answer", "moments")
    ANSWER_FIELD_NUMBER: _ClassVar[int]
    MOMENTS_FIELD_NUMBER: _ClassVar[int]
    answer: str
    moments: _containers.RepeatedCompositeFieldContainer[TimedNote]
    def __init__(self, answer: _Optional[str] = ..., moments: _Optional[_Iterable[_Union[TimedNote, _Mapping]]] = ...) -> None: ...
