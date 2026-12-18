from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class MarkerFormat(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    MARKER_FORMAT_UNSPECIFIED: _ClassVar[MarkerFormat]
    MARKER_FORMAT_FCPXML: _ClassVar[MarkerFormat]
    MARKER_FORMAT_PREMIERE_XML: _ClassVar[MarkerFormat]
    MARKER_FORMAT_RESOLVE_EDL: _ClassVar[MarkerFormat]
    MARKER_FORMAT_CSV: _ClassVar[MarkerFormat]
MARKER_FORMAT_UNSPECIFIED: MarkerFormat
MARKER_FORMAT_FCPXML: MarkerFormat
MARKER_FORMAT_PREMIERE_XML: MarkerFormat
MARKER_FORMAT_RESOLVE_EDL: MarkerFormat
MARKER_FORMAT_CSV: MarkerFormat

class Stroke(_message.Message):
    __slots__ = ("tool", "color", "width", "points")
    TOOL_FIELD_NUMBER: _ClassVar[int]
    COLOR_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    POINTS_FIELD_NUMBER: _ClassVar[int]
    tool: str
    color: str
    width: float
    points: _containers.RepeatedScalarFieldContainer[float]
    def __init__(self, tool: _Optional[str] = ..., color: _Optional[str] = ..., width: _Optional[float] = ..., points: _Optional[_Iterable[float]] = ...) -> None: ...

class Comment(_message.Message):
    __slots__ = ("id", "asset_id", "parent_id", "body", "timecode_ms", "end_ms", "strokes", "author_id", "author_name", "guest", "resolved", "created_at", "updated_at", "version", "neural", "internal", "attachments")
    ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    TIMECODE_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    STROKES_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    GUEST_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    NEURAL_FIELD_NUMBER: _ClassVar[int]
    INTERNAL_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    asset_id: str
    parent_id: str
    body: str
    timecode_ms: int
    end_ms: int
    strokes: _containers.RepeatedCompositeFieldContainer[Stroke]
    author_id: str
    author_name: str
    guest: bool
    resolved: bool
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    version: int
    neural: bool
    internal: bool
    attachments: _containers.RepeatedCompositeFieldContainer[CommentAttachment]
    def __init__(self, id: _Optional[str] = ..., asset_id: _Optional[str] = ..., parent_id: _Optional[str] = ..., body: _Optional[str] = ..., timecode_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., strokes: _Optional[_Iterable[_Union[Stroke, _Mapping]]] = ..., author_id: _Optional[str] = ..., author_name: _Optional[str] = ..., guest: bool = ..., resolved: bool = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., version: _Optional[int] = ..., neural: bool = ..., internal: bool = ..., attachments: _Optional[_Iterable[_Union[CommentAttachment, _Mapping]]] = ...) -> None: ...

class CommentAttachment(_message.Message):
    __slots__ = ("file_id", "name", "content_type", "size_bytes")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_TYPE_FIELD_NUMBER: _ClassVar[int]
    SIZE_BYTES_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    name: str
    content_type: str
    size_bytes: int
    def __init__(self, file_id: _Optional[str] = ..., name: _Optional[str] = ..., content_type: _Optional[str] = ..., size_bytes: _Optional[int] = ...) -> None: ...

class Approval(_message.Message):
    __slots__ = ("asset_id", "status", "set_by", "set_by_name", "set_at")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    SET_BY_FIELD_NUMBER: _ClassVar[int]
    SET_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    SET_AT_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    status: str
    set_by: str
    set_by_name: str
    set_at: _timestamp_pb2.Timestamp
    def __init__(self, asset_id: _Optional[str] = ..., status: _Optional[str] = ..., set_by: _Optional[str] = ..., set_by_name: _Optional[str] = ..., set_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class Version(_message.Message):
    __slots__ = ("number", "asset_id", "title", "thumbnail_url", "duration_ms", "comment_count", "approval_status", "created_at", "created_by")
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_URL_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    COMMENT_COUNT_FIELD_NUMBER: _ClassVar[int]
    APPROVAL_STATUS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    number: int
    asset_id: str
    title: str
    thumbnail_url: str
    duration_ms: int
    comment_count: int
    approval_status: str
    created_at: _timestamp_pb2.Timestamp
    created_by: str
    def __init__(self, number: _Optional[int] = ..., asset_id: _Optional[str] = ..., title: _Optional[str] = ..., thumbnail_url: _Optional[str] = ..., duration_ms: _Optional[int] = ..., comment_count: _Optional[int] = ..., approval_status: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., created_by: _Optional[str] = ...) -> None: ...

class VersionStack(_message.Message):
    __slots__ = ("id", "versions")
    ID_FIELD_NUMBER: _ClassVar[int]
    VERSIONS_FIELD_NUMBER: _ClassVar[int]
    id: str
    versions: _containers.RepeatedCompositeFieldContainer[Version]
    def __init__(self, id: _Optional[str] = ..., versions: _Optional[_Iterable[_Union[Version, _Mapping]]] = ...) -> None: ...

class ShareLink(_message.Message):
    __slots__ = ("id", "workspace_id", "asset_ids", "collection_id", "name", "url", "has_password", "expires_at", "allow_comments", "allow_download", "watermark", "show_all_versions", "revoked", "view_count", "created_by", "created_at", "recipient_email", "last_viewed_at", "watermark_mode", "capture_deterrence")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    HAS_PASSWORD_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    ALLOW_COMMENTS_FIELD_NUMBER: _ClassVar[int]
    ALLOW_DOWNLOAD_FIELD_NUMBER: _ClassVar[int]
    WATERMARK_FIELD_NUMBER: _ClassVar[int]
    SHOW_ALL_VERSIONS_FIELD_NUMBER: _ClassVar[int]
    REVOKED_FIELD_NUMBER: _ClassVar[int]
    VIEW_COUNT_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    RECIPIENT_EMAIL_FIELD_NUMBER: _ClassVar[int]
    LAST_VIEWED_AT_FIELD_NUMBER: _ClassVar[int]
    WATERMARK_MODE_FIELD_NUMBER: _ClassVar[int]
    CAPTURE_DETERRENCE_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    asset_ids: _containers.RepeatedScalarFieldContainer[str]
    collection_id: str
    name: str
    url: str
    has_password: bool
    expires_at: _timestamp_pb2.Timestamp
    allow_comments: bool
    allow_download: bool
    watermark: bool
    show_all_versions: bool
    revoked: bool
    view_count: int
    created_by: str
    created_at: _timestamp_pb2.Timestamp
    recipient_email: str
    last_viewed_at: _timestamp_pb2.Timestamp
    watermark_mode: str
    capture_deterrence: bool
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., asset_ids: _Optional[_Iterable[str]] = ..., collection_id: _Optional[str] = ..., name: _Optional[str] = ..., url: _Optional[str] = ..., has_password: bool = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., allow_comments: bool = ..., allow_download: bool = ..., watermark: bool = ..., show_all_versions: bool = ..., revoked: bool = ..., view_count: _Optional[int] = ..., created_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., recipient_email: _Optional[str] = ..., last_viewed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., watermark_mode: _Optional[str] = ..., capture_deterrence: bool = ...) -> None: ...

class Guest(_message.Message):
    __slots__ = ("id", "collection_id", "email", "name", "role", "invited_by", "invited_at", "last_seen_at", "link_url")
    ID_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    INVITED_BY_FIELD_NUMBER: _ClassVar[int]
    INVITED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_SEEN_AT_FIELD_NUMBER: _ClassVar[int]
    LINK_URL_FIELD_NUMBER: _ClassVar[int]
    id: str
    collection_id: str
    email: str
    name: str
    role: str
    invited_by: str
    invited_at: _timestamp_pb2.Timestamp
    last_seen_at: _timestamp_pb2.Timestamp
    link_url: str
    def __init__(self, id: _Optional[str] = ..., collection_id: _Optional[str] = ..., email: _Optional[str] = ..., name: _Optional[str] = ..., role: _Optional[str] = ..., invited_by: _Optional[str] = ..., invited_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_seen_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., link_url: _Optional[str] = ...) -> None: ...

class TranscriptSegment(_message.Message):
    __slots__ = ("start_ms", "end_ms", "text", "speaker")
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_FIELD_NUMBER: _ClassVar[int]
    start_ms: int
    end_ms: int
    text: str
    speaker: str
    def __init__(self, start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., text: _Optional[str] = ..., speaker: _Optional[str] = ...) -> None: ...

class ListCommentsRequest(_message.Message):
    __slots__ = ("asset_id", "stack")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    STACK_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    stack: bool
    def __init__(self, asset_id: _Optional[str] = ..., stack: bool = ...) -> None: ...

class ListCommentsResponse(_message.Message):
    __slots__ = ("comments",)
    COMMENTS_FIELD_NUMBER: _ClassVar[int]
    comments: _containers.RepeatedCompositeFieldContainer[Comment]
    def __init__(self, comments: _Optional[_Iterable[_Union[Comment, _Mapping]]] = ...) -> None: ...

class AddCommentRequest(_message.Message):
    __slots__ = ("asset_id", "parent_id", "body", "timecode_ms", "end_ms", "strokes", "internal", "file_ids")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    TIMECODE_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    STROKES_FIELD_NUMBER: _ClassVar[int]
    INTERNAL_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    parent_id: str
    body: str
    timecode_ms: int
    end_ms: int
    strokes: _containers.RepeatedCompositeFieldContainer[Stroke]
    internal: bool
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, asset_id: _Optional[str] = ..., parent_id: _Optional[str] = ..., body: _Optional[str] = ..., timecode_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., strokes: _Optional[_Iterable[_Union[Stroke, _Mapping]]] = ..., internal: bool = ..., file_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class AddCommentResponse(_message.Message):
    __slots__ = ("comment",)
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    comment: Comment
    def __init__(self, comment: _Optional[_Union[Comment, _Mapping]] = ...) -> None: ...

class UpdateCommentRequest(_message.Message):
    __slots__ = ("comment_id", "body", "resolved", "update")
    COMMENT_ID_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    RESOLVED_FIELD_NUMBER: _ClassVar[int]
    UPDATE_FIELD_NUMBER: _ClassVar[int]
    comment_id: str
    body: str
    resolved: bool
    update: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, comment_id: _Optional[str] = ..., body: _Optional[str] = ..., resolved: bool = ..., update: _Optional[_Iterable[str]] = ...) -> None: ...

class UpdateCommentResponse(_message.Message):
    __slots__ = ("comment",)
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    comment: Comment
    def __init__(self, comment: _Optional[_Union[Comment, _Mapping]] = ...) -> None: ...

class DeleteCommentRequest(_message.Message):
    __slots__ = ("comment_id",)
    COMMENT_ID_FIELD_NUMBER: _ClassVar[int]
    comment_id: str
    def __init__(self, comment_id: _Optional[str] = ...) -> None: ...

class DeleteCommentResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetApprovalRequest(_message.Message):
    __slots__ = ("asset_id", "status")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    status: str
    def __init__(self, asset_id: _Optional[str] = ..., status: _Optional[str] = ...) -> None: ...

class SetApprovalResponse(_message.Message):
    __slots__ = ("approval",)
    APPROVAL_FIELD_NUMBER: _ClassVar[int]
    approval: Approval
    def __init__(self, approval: _Optional[_Union[Approval, _Mapping]] = ...) -> None: ...

class GetVersionStackRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class GetVersionStackResponse(_message.Message):
    __slots__ = ("stack",)
    STACK_FIELD_NUMBER: _ClassVar[int]
    stack: VersionStack
    def __init__(self, stack: _Optional[_Union[VersionStack, _Mapping]] = ...) -> None: ...

class AddVersionRequest(_message.Message):
    __slots__ = ("asset_id", "new_asset_id")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    NEW_ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    new_asset_id: str
    def __init__(self, asset_id: _Optional[str] = ..., new_asset_id: _Optional[str] = ...) -> None: ...

class AddVersionResponse(_message.Message):
    __slots__ = ("stack",)
    STACK_FIELD_NUMBER: _ClassVar[int]
    stack: VersionStack
    def __init__(self, stack: _Optional[_Union[VersionStack, _Mapping]] = ...) -> None: ...

class RemoveVersionRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class RemoveVersionResponse(_message.Message):
    __slots__ = ("stack",)
    STACK_FIELD_NUMBER: _ClassVar[int]
    stack: VersionStack
    def __init__(self, stack: _Optional[_Union[VersionStack, _Mapping]] = ...) -> None: ...

class CreateShareLinkRequest(_message.Message):
    __slots__ = ("workspace_id", "asset_ids", "collection_id", "name", "password", "expires_at", "allow_comments", "allow_download", "watermark", "show_all_versions", "watermark_mode", "capture_deterrence")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    ALLOW_COMMENTS_FIELD_NUMBER: _ClassVar[int]
    ALLOW_DOWNLOAD_FIELD_NUMBER: _ClassVar[int]
    WATERMARK_FIELD_NUMBER: _ClassVar[int]
    SHOW_ALL_VERSIONS_FIELD_NUMBER: _ClassVar[int]
    WATERMARK_MODE_FIELD_NUMBER: _ClassVar[int]
    CAPTURE_DETERRENCE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    asset_ids: _containers.RepeatedScalarFieldContainer[str]
    collection_id: str
    name: str
    password: str
    expires_at: _timestamp_pb2.Timestamp
    allow_comments: bool
    allow_download: bool
    watermark: bool
    show_all_versions: bool
    watermark_mode: str
    capture_deterrence: bool
    def __init__(self, workspace_id: _Optional[str] = ..., asset_ids: _Optional[_Iterable[str]] = ..., collection_id: _Optional[str] = ..., name: _Optional[str] = ..., password: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., allow_comments: bool = ..., allow_download: bool = ..., watermark: bool = ..., show_all_versions: bool = ..., watermark_mode: _Optional[str] = ..., capture_deterrence: bool = ...) -> None: ...

class CreateShareLinkResponse(_message.Message):
    __slots__ = ("link",)
    LINK_FIELD_NUMBER: _ClassVar[int]
    link: ShareLink
    def __init__(self, link: _Optional[_Union[ShareLink, _Mapping]] = ...) -> None: ...

class ListShareLinksRequest(_message.Message):
    __slots__ = ("workspace_id", "asset_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    asset_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., asset_id: _Optional[str] = ...) -> None: ...

class ListShareLinksResponse(_message.Message):
    __slots__ = ("links",)
    LINKS_FIELD_NUMBER: _ClassVar[int]
    links: _containers.RepeatedCompositeFieldContainer[ShareLink]
    def __init__(self, links: _Optional[_Iterable[_Union[ShareLink, _Mapping]]] = ...) -> None: ...

class UpdateShareLinkRequest(_message.Message):
    __slots__ = ("link_id", "name", "password", "expires_at", "allow_comments", "allow_download", "watermark", "revoked", "update", "watermark_mode", "capture_deterrence")
    LINK_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    ALLOW_COMMENTS_FIELD_NUMBER: _ClassVar[int]
    ALLOW_DOWNLOAD_FIELD_NUMBER: _ClassVar[int]
    WATERMARK_FIELD_NUMBER: _ClassVar[int]
    REVOKED_FIELD_NUMBER: _ClassVar[int]
    UPDATE_FIELD_NUMBER: _ClassVar[int]
    WATERMARK_MODE_FIELD_NUMBER: _ClassVar[int]
    CAPTURE_DETERRENCE_FIELD_NUMBER: _ClassVar[int]
    link_id: str
    name: str
    password: str
    expires_at: _timestamp_pb2.Timestamp
    allow_comments: bool
    allow_download: bool
    watermark: bool
    revoked: bool
    update: _containers.RepeatedScalarFieldContainer[str]
    watermark_mode: str
    capture_deterrence: bool
    def __init__(self, link_id: _Optional[str] = ..., name: _Optional[str] = ..., password: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., allow_comments: bool = ..., allow_download: bool = ..., watermark: bool = ..., revoked: bool = ..., update: _Optional[_Iterable[str]] = ..., watermark_mode: _Optional[str] = ..., capture_deterrence: bool = ...) -> None: ...

class UpdateShareLinkResponse(_message.Message):
    __slots__ = ("link",)
    LINK_FIELD_NUMBER: _ClassVar[int]
    link: ShareLink
    def __init__(self, link: _Optional[_Union[ShareLink, _Mapping]] = ...) -> None: ...

class InviteGuestRequest(_message.Message):
    __slots__ = ("collection_id", "email", "name", "role", "message")
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    collection_id: str
    email: str
    name: str
    role: str
    message: str
    def __init__(self, collection_id: _Optional[str] = ..., email: _Optional[str] = ..., name: _Optional[str] = ..., role: _Optional[str] = ..., message: _Optional[str] = ...) -> None: ...

class InviteGuestResponse(_message.Message):
    __slots__ = ("guest",)
    GUEST_FIELD_NUMBER: _ClassVar[int]
    guest: Guest
    def __init__(self, guest: _Optional[_Union[Guest, _Mapping]] = ...) -> None: ...

class ListGuestsRequest(_message.Message):
    __slots__ = ("collection_id",)
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    collection_id: str
    def __init__(self, collection_id: _Optional[str] = ...) -> None: ...

class ListGuestsResponse(_message.Message):
    __slots__ = ("guests",)
    GUESTS_FIELD_NUMBER: _ClassVar[int]
    guests: _containers.RepeatedCompositeFieldContainer[Guest]
    def __init__(self, guests: _Optional[_Iterable[_Union[Guest, _Mapping]]] = ...) -> None: ...

class UpdateGuestRequest(_message.Message):
    __slots__ = ("guest_id", "role")
    GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    guest_id: str
    role: str
    def __init__(self, guest_id: _Optional[str] = ..., role: _Optional[str] = ...) -> None: ...

class UpdateGuestResponse(_message.Message):
    __slots__ = ("guest",)
    GUEST_FIELD_NUMBER: _ClassVar[int]
    guest: Guest
    def __init__(self, guest: _Optional[_Union[Guest, _Mapping]] = ...) -> None: ...

class RemoveGuestRequest(_message.Message):
    __slots__ = ("guest_id",)
    GUEST_ID_FIELD_NUMBER: _ClassVar[int]
    guest_id: str
    def __init__(self, guest_id: _Optional[str] = ...) -> None: ...

class RemoveGuestResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetTranscriptRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class GetTranscriptResponse(_message.Message):
    __slots__ = ("segments", "language", "state")
    SEGMENTS_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    segments: _containers.RepeatedCompositeFieldContainer[TranscriptSegment]
    language: str
    state: str
    def __init__(self, segments: _Optional[_Iterable[_Union[TranscriptSegment, _Mapping]]] = ..., language: _Optional[str] = ..., state: _Optional[str] = ...) -> None: ...

class ExportMarkersRequest(_message.Message):
    __slots__ = ("asset_id", "format", "include_resolved", "fps_num", "fps_den", "start_timecode")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_RESOLVED_FIELD_NUMBER: _ClassVar[int]
    FPS_NUM_FIELD_NUMBER: _ClassVar[int]
    FPS_DEN_FIELD_NUMBER: _ClassVar[int]
    START_TIMECODE_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    format: MarkerFormat
    include_resolved: bool
    fps_num: int
    fps_den: int
    start_timecode: str
    def __init__(self, asset_id: _Optional[str] = ..., format: _Optional[_Union[MarkerFormat, str]] = ..., include_resolved: bool = ..., fps_num: _Optional[int] = ..., fps_den: _Optional[int] = ..., start_timecode: _Optional[str] = ...) -> None: ...

class ExportMarkersResponse(_message.Message):
    __slots__ = ("filename", "mime", "content", "marker_count")
    FILENAME_FIELD_NUMBER: _ClassVar[int]
    MIME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    MARKER_COUNT_FIELD_NUMBER: _ClassVar[int]
    filename: str
    mime: str
    content: bytes
    marker_count: int
    def __init__(self, filename: _Optional[str] = ..., mime: _Optional[str] = ..., content: _Optional[bytes] = ..., marker_count: _Optional[int] = ...) -> None: ...

class ImportMarkersRequest(_message.Message):
    __slots__ = ("asset_id", "format", "content", "skip_duplicates")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    FORMAT_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    SKIP_DUPLICATES_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    format: MarkerFormat
    content: bytes
    skip_duplicates: bool
    def __init__(self, asset_id: _Optional[str] = ..., format: _Optional[_Union[MarkerFormat, str]] = ..., content: _Optional[bytes] = ..., skip_duplicates: bool = ...) -> None: ...

class ImportMarkersResponse(_message.Message):
    __slots__ = ("comments", "skipped")
    COMMENTS_FIELD_NUMBER: _ClassVar[int]
    SKIPPED_FIELD_NUMBER: _ClassVar[int]
    comments: _containers.RepeatedCompositeFieldContainer[Comment]
    skipped: int
    def __init__(self, comments: _Optional[_Iterable[_Union[Comment, _Mapping]]] = ..., skipped: _Optional[int] = ...) -> None: ...

class ReviewAsset(_message.Message):
    __slots__ = ("id", "title", "kind", "duration_ms", "width", "height", "thumbnail_url", "playback_url", "download_url", "approval_status", "versions", "version")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_URL_FIELD_NUMBER: _ClassVar[int]
    PLAYBACK_URL_FIELD_NUMBER: _ClassVar[int]
    DOWNLOAD_URL_FIELD_NUMBER: _ClassVar[int]
    APPROVAL_STATUS_FIELD_NUMBER: _ClassVar[int]
    VERSIONS_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    kind: str
    duration_ms: int
    width: int
    height: int
    thumbnail_url: str
    playback_url: str
    download_url: str
    approval_status: str
    versions: _containers.RepeatedCompositeFieldContainer[Version]
    version: int
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., kind: _Optional[str] = ..., duration_ms: _Optional[int] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., thumbnail_url: _Optional[str] = ..., playback_url: _Optional[str] = ..., download_url: _Optional[str] = ..., approval_status: _Optional[str] = ..., versions: _Optional[_Iterable[_Union[Version, _Mapping]]] = ..., version: _Optional[int] = ...) -> None: ...

class OpenReviewRequest(_message.Message):
    __slots__ = ("token", "password", "name", "email")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    token: str
    password: str
    name: str
    email: str
    def __init__(self, token: _Optional[str] = ..., password: _Optional[str] = ..., name: _Optional[str] = ..., email: _Optional[str] = ...) -> None: ...

class OpenReviewResponse(_message.Message):
    __slots__ = ("needs_password", "needs_name", "session", "name", "workspace_name", "assets", "allow_comments", "allow_download", "watermark", "can_approve", "expires_at", "watermark_mode", "capture_deterrence", "viewer_mark")
    NEEDS_PASSWORD_FIELD_NUMBER: _ClassVar[int]
    NEEDS_NAME_FIELD_NUMBER: _ClassVar[int]
    SESSION_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_NAME_FIELD_NUMBER: _ClassVar[int]
    ASSETS_FIELD_NUMBER: _ClassVar[int]
    ALLOW_COMMENTS_FIELD_NUMBER: _ClassVar[int]
    ALLOW_DOWNLOAD_FIELD_NUMBER: _ClassVar[int]
    WATERMARK_FIELD_NUMBER: _ClassVar[int]
    CAN_APPROVE_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    WATERMARK_MODE_FIELD_NUMBER: _ClassVar[int]
    CAPTURE_DETERRENCE_FIELD_NUMBER: _ClassVar[int]
    VIEWER_MARK_FIELD_NUMBER: _ClassVar[int]
    needs_password: bool
    needs_name: bool
    session: str
    name: str
    workspace_name: str
    assets: _containers.RepeatedCompositeFieldContainer[ReviewAsset]
    allow_comments: bool
    allow_download: bool
    watermark: str
    can_approve: bool
    expires_at: _timestamp_pb2.Timestamp
    watermark_mode: str
    capture_deterrence: bool
    viewer_mark: str
    def __init__(self, needs_password: bool = ..., needs_name: bool = ..., session: _Optional[str] = ..., name: _Optional[str] = ..., workspace_name: _Optional[str] = ..., assets: _Optional[_Iterable[_Union[ReviewAsset, _Mapping]]] = ..., allow_comments: bool = ..., allow_download: bool = ..., watermark: _Optional[str] = ..., can_approve: bool = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., watermark_mode: _Optional[str] = ..., capture_deterrence: bool = ..., viewer_mark: _Optional[str] = ...) -> None: ...

class ListReviewCommentsRequest(_message.Message):
    __slots__ = ("session", "asset_id")
    SESSION_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    session: str
    asset_id: str
    def __init__(self, session: _Optional[str] = ..., asset_id: _Optional[str] = ...) -> None: ...

class ListReviewCommentsResponse(_message.Message):
    __slots__ = ("comments",)
    COMMENTS_FIELD_NUMBER: _ClassVar[int]
    comments: _containers.RepeatedCompositeFieldContainer[Comment]
    def __init__(self, comments: _Optional[_Iterable[_Union[Comment, _Mapping]]] = ...) -> None: ...

class AddReviewCommentRequest(_message.Message):
    __slots__ = ("session", "asset_id", "parent_id", "body", "timecode_ms", "end_ms", "strokes")
    SESSION_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    TIMECODE_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    STROKES_FIELD_NUMBER: _ClassVar[int]
    session: str
    asset_id: str
    parent_id: str
    body: str
    timecode_ms: int
    end_ms: int
    strokes: _containers.RepeatedCompositeFieldContainer[Stroke]
    def __init__(self, session: _Optional[str] = ..., asset_id: _Optional[str] = ..., parent_id: _Optional[str] = ..., body: _Optional[str] = ..., timecode_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., strokes: _Optional[_Iterable[_Union[Stroke, _Mapping]]] = ...) -> None: ...

class AddReviewCommentResponse(_message.Message):
    __slots__ = ("comment",)
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    comment: Comment
    def __init__(self, comment: _Optional[_Union[Comment, _Mapping]] = ...) -> None: ...

class SetReviewApprovalRequest(_message.Message):
    __slots__ = ("session", "asset_id", "status")
    SESSION_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    session: str
    asset_id: str
    status: str
    def __init__(self, session: _Optional[str] = ..., asset_id: _Optional[str] = ..., status: _Optional[str] = ...) -> None: ...

class SetReviewApprovalResponse(_message.Message):
    __slots__ = ("approval",)
    APPROVAL_FIELD_NUMBER: _ClassVar[int]
    approval: Approval
    def __init__(self, approval: _Optional[_Union[Approval, _Mapping]] = ...) -> None: ...

class GetReviewTranscriptRequest(_message.Message):
    __slots__ = ("session", "asset_id")
    SESSION_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    session: str
    asset_id: str
    def __init__(self, session: _Optional[str] = ..., asset_id: _Optional[str] = ...) -> None: ...

class GetReviewTranscriptResponse(_message.Message):
    __slots__ = ("segments",)
    SEGMENTS_FIELD_NUMBER: _ClassVar[int]
    segments: _containers.RepeatedCompositeFieldContainer[TranscriptSegment]
    def __init__(self, segments: _Optional[_Iterable[_Union[TranscriptSegment, _Mapping]]] = ...) -> None: ...
