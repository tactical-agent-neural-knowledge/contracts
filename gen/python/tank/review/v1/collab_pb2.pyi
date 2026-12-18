from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class UploadLink(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "collection_id", "name", "message", "url", "has_password", "expires_at", "max_bytes_per_file", "max_files", "kinds", "revoked", "upload_count", "bytes_received", "created_by", "created_at", "last_upload_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    HAS_PASSWORD_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    MAX_BYTES_PER_FILE_FIELD_NUMBER: _ClassVar[int]
    MAX_FILES_FIELD_NUMBER: _ClassVar[int]
    KINDS_FIELD_NUMBER: _ClassVar[int]
    REVOKED_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_COUNT_FIELD_NUMBER: _ClassVar[int]
    BYTES_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_UPLOAD_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    collection_id: str
    name: str
    message: str
    url: str
    has_password: bool
    expires_at: _timestamp_pb2.Timestamp
    max_bytes_per_file: int
    max_files: int
    kinds: _containers.RepeatedScalarFieldContainer[str]
    revoked: bool
    upload_count: int
    bytes_received: int
    created_by: str
    created_at: _timestamp_pb2.Timestamp
    last_upload_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., collection_id: _Optional[str] = ..., name: _Optional[str] = ..., message: _Optional[str] = ..., url: _Optional[str] = ..., has_password: bool = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., max_bytes_per_file: _Optional[int] = ..., max_files: _Optional[int] = ..., kinds: _Optional[_Iterable[str]] = ..., revoked: bool = ..., upload_count: _Optional[int] = ..., bytes_received: _Optional[int] = ..., created_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_upload_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreateUploadLinkRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "collection_id", "name", "message", "password", "expires_at", "max_bytes_per_file", "max_files", "kinds")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    MAX_BYTES_PER_FILE_FIELD_NUMBER: _ClassVar[int]
    MAX_FILES_FIELD_NUMBER: _ClassVar[int]
    KINDS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    collection_id: str
    name: str
    message: str
    password: str
    expires_at: _timestamp_pb2.Timestamp
    max_bytes_per_file: int
    max_files: int
    kinds: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., collection_id: _Optional[str] = ..., name: _Optional[str] = ..., message: _Optional[str] = ..., password: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., max_bytes_per_file: _Optional[int] = ..., max_files: _Optional[int] = ..., kinds: _Optional[_Iterable[str]] = ...) -> None: ...

class CreateUploadLinkResponse(_message.Message):
    __slots__ = ("link",)
    LINK_FIELD_NUMBER: _ClassVar[int]
    link: UploadLink
    def __init__(self, link: _Optional[_Union[UploadLink, _Mapping]] = ...) -> None: ...

class ListUploadLinksRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class ListUploadLinksResponse(_message.Message):
    __slots__ = ("links",)
    LINKS_FIELD_NUMBER: _ClassVar[int]
    links: _containers.RepeatedCompositeFieldContainer[UploadLink]
    def __init__(self, links: _Optional[_Iterable[_Union[UploadLink, _Mapping]]] = ...) -> None: ...

class RevokeUploadLinkRequest(_message.Message):
    __slots__ = ("link_id",)
    LINK_ID_FIELD_NUMBER: _ClassVar[int]
    link_id: str
    def __init__(self, link_id: _Optional[str] = ...) -> None: ...

class RevokeUploadLinkResponse(_message.Message):
    __slots__ = ("link",)
    LINK_FIELD_NUMBER: _ClassVar[int]
    link: UploadLink
    def __init__(self, link: _Optional[_Union[UploadLink, _Mapping]] = ...) -> None: ...

class OpenUploadLinkRequest(_message.Message):
    __slots__ = ("token", "password", "sender_name", "sender_email")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    SENDER_NAME_FIELD_NUMBER: _ClassVar[int]
    SENDER_EMAIL_FIELD_NUMBER: _ClassVar[int]
    token: str
    password: str
    sender_name: str
    sender_email: str
    def __init__(self, token: _Optional[str] = ..., password: _Optional[str] = ..., sender_name: _Optional[str] = ..., sender_email: _Optional[str] = ...) -> None: ...

class OpenUploadLinkResponse(_message.Message):
    __slots__ = ("needs_password", "needs_name", "session", "name", "message", "workspace_name", "max_bytes_per_file", "files_left", "kinds", "expires_at")
    NEEDS_PASSWORD_FIELD_NUMBER: _ClassVar[int]
    NEEDS_NAME_FIELD_NUMBER: _ClassVar[int]
    SESSION_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_NAME_FIELD_NUMBER: _ClassVar[int]
    MAX_BYTES_PER_FILE_FIELD_NUMBER: _ClassVar[int]
    FILES_LEFT_FIELD_NUMBER: _ClassVar[int]
    KINDS_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    needs_password: bool
    needs_name: bool
    session: str
    name: str
    message: str
    workspace_name: str
    max_bytes_per_file: int
    files_left: int
    kinds: _containers.RepeatedScalarFieldContainer[str]
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, needs_password: bool = ..., needs_name: bool = ..., session: _Optional[str] = ..., name: _Optional[str] = ..., message: _Optional[str] = ..., workspace_name: _Optional[str] = ..., max_bytes_per_file: _Optional[int] = ..., files_left: _Optional[int] = ..., kinds: _Optional[_Iterable[str]] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class StartLinkUploadRequest(_message.Message):
    __slots__ = ("session", "name", "mime", "size")
    SESSION_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MIME_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    session: str
    name: str
    mime: str
    size: int
    def __init__(self, session: _Optional[str] = ..., name: _Optional[str] = ..., mime: _Optional[str] = ..., size: _Optional[int] = ...) -> None: ...

class StartLinkUploadResponse(_message.Message):
    __slots__ = ("file_id", "upload_id", "part_size", "part_count")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_ID_FIELD_NUMBER: _ClassVar[int]
    PART_SIZE_FIELD_NUMBER: _ClassVar[int]
    PART_COUNT_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    upload_id: str
    part_size: int
    part_count: int
    def __init__(self, file_id: _Optional[str] = ..., upload_id: _Optional[str] = ..., part_size: _Optional[int] = ..., part_count: _Optional[int] = ...) -> None: ...

class SignLinkPartsRequest(_message.Message):
    __slots__ = ("session", "file_id", "upload_id", "part_numbers")
    SESSION_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_ID_FIELD_NUMBER: _ClassVar[int]
    PART_NUMBERS_FIELD_NUMBER: _ClassVar[int]
    session: str
    file_id: str
    upload_id: str
    part_numbers: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, session: _Optional[str] = ..., file_id: _Optional[str] = ..., upload_id: _Optional[str] = ..., part_numbers: _Optional[_Iterable[int]] = ...) -> None: ...

class SignLinkPartsResponse(_message.Message):
    __slots__ = ("part_urls", "expires_at")
    class PartUrlsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: int
        value: str
        def __init__(self, key: _Optional[int] = ..., value: _Optional[str] = ...) -> None: ...
    PART_URLS_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    part_urls: _containers.ScalarMap[int, str]
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, part_urls: _Optional[_Mapping[int, str]] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class LinkUploadedPart(_message.Message):
    __slots__ = ("part_number", "etag")
    PART_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ETAG_FIELD_NUMBER: _ClassVar[int]
    part_number: int
    etag: str
    def __init__(self, part_number: _Optional[int] = ..., etag: _Optional[str] = ...) -> None: ...

class FinishLinkUploadRequest(_message.Message):
    __slots__ = ("session", "file_id", "upload_id", "parts")
    SESSION_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_ID_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    session: str
    file_id: str
    upload_id: str
    parts: _containers.RepeatedCompositeFieldContainer[LinkUploadedPart]
    def __init__(self, session: _Optional[str] = ..., file_id: _Optional[str] = ..., upload_id: _Optional[str] = ..., parts: _Optional[_Iterable[_Union[LinkUploadedPart, _Mapping]]] = ...) -> None: ...

class FinishLinkUploadResponse(_message.Message):
    __slots__ = ("asset_id", "files_left")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    FILES_LEFT_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    files_left: int
    def __init__(self, asset_id: _Optional[str] = ..., files_left: _Optional[int] = ...) -> None: ...

class PresentationBrand(_message.Message):
    __slots__ = ("logo_file_id", "accent_color", "background_color", "header", "description", "layout", "dark")
    LOGO_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    ACCENT_COLOR_FIELD_NUMBER: _ClassVar[int]
    BACKGROUND_COLOR_FIELD_NUMBER: _ClassVar[int]
    HEADER_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    LAYOUT_FIELD_NUMBER: _ClassVar[int]
    DARK_FIELD_NUMBER: _ClassVar[int]
    logo_file_id: str
    accent_color: str
    background_color: str
    header: str
    description: str
    layout: str
    dark: bool
    def __init__(self, logo_file_id: _Optional[str] = ..., accent_color: _Optional[str] = ..., background_color: _Optional[str] = ..., header: _Optional[str] = ..., description: _Optional[str] = ..., layout: _Optional[str] = ..., dark: bool = ...) -> None: ...

class Presentation(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "title", "asset_ids", "brand", "url", "has_password", "expires_at", "allow_download", "revoked", "view_count", "created_by", "created_at", "updated_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    BRAND_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    HAS_PASSWORD_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    ALLOW_DOWNLOAD_FIELD_NUMBER: _ClassVar[int]
    REVOKED_FIELD_NUMBER: _ClassVar[int]
    VIEW_COUNT_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    title: str
    asset_ids: _containers.RepeatedScalarFieldContainer[str]
    brand: PresentationBrand
    url: str
    has_password: bool
    expires_at: _timestamp_pb2.Timestamp
    allow_download: bool
    revoked: bool
    view_count: int
    created_by: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., asset_ids: _Optional[_Iterable[str]] = ..., brand: _Optional[_Union[PresentationBrand, _Mapping]] = ..., url: _Optional[str] = ..., has_password: bool = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., allow_download: bool = ..., revoked: bool = ..., view_count: _Optional[int] = ..., created_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class CreatePresentationRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "title", "asset_ids", "brand", "password", "expires_at", "allow_download")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    BRAND_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    ALLOW_DOWNLOAD_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    title: str
    asset_ids: _containers.RepeatedScalarFieldContainer[str]
    brand: PresentationBrand
    password: str
    expires_at: _timestamp_pb2.Timestamp
    allow_download: bool
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., asset_ids: _Optional[_Iterable[str]] = ..., brand: _Optional[_Union[PresentationBrand, _Mapping]] = ..., password: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., allow_download: bool = ...) -> None: ...

class CreatePresentationResponse(_message.Message):
    __slots__ = ("presentation",)
    PRESENTATION_FIELD_NUMBER: _ClassVar[int]
    presentation: Presentation
    def __init__(self, presentation: _Optional[_Union[Presentation, _Mapping]] = ...) -> None: ...

class UpdatePresentationRequest(_message.Message):
    __slots__ = ("presentation_id", "title", "asset_ids", "brand", "password", "expires_at", "allow_download", "revoked", "update")
    PRESENTATION_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    BRAND_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    ALLOW_DOWNLOAD_FIELD_NUMBER: _ClassVar[int]
    REVOKED_FIELD_NUMBER: _ClassVar[int]
    UPDATE_FIELD_NUMBER: _ClassVar[int]
    presentation_id: str
    title: str
    asset_ids: _containers.RepeatedScalarFieldContainer[str]
    brand: PresentationBrand
    password: str
    expires_at: _timestamp_pb2.Timestamp
    allow_download: bool
    revoked: bool
    update: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, presentation_id: _Optional[str] = ..., title: _Optional[str] = ..., asset_ids: _Optional[_Iterable[str]] = ..., brand: _Optional[_Union[PresentationBrand, _Mapping]] = ..., password: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., allow_download: bool = ..., revoked: bool = ..., update: _Optional[_Iterable[str]] = ...) -> None: ...

class UpdatePresentationResponse(_message.Message):
    __slots__ = ("presentation",)
    PRESENTATION_FIELD_NUMBER: _ClassVar[int]
    presentation: Presentation
    def __init__(self, presentation: _Optional[_Union[Presentation, _Mapping]] = ...) -> None: ...

class ListPresentationsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class ListPresentationsResponse(_message.Message):
    __slots__ = ("presentations",)
    PRESENTATIONS_FIELD_NUMBER: _ClassVar[int]
    presentations: _containers.RepeatedCompositeFieldContainer[Presentation]
    def __init__(self, presentations: _Optional[_Iterable[_Union[Presentation, _Mapping]]] = ...) -> None: ...

class DeletePresentationRequest(_message.Message):
    __slots__ = ("presentation_id",)
    PRESENTATION_ID_FIELD_NUMBER: _ClassVar[int]
    presentation_id: str
    def __init__(self, presentation_id: _Optional[str] = ...) -> None: ...

class DeletePresentationResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OpenPresentationRequest(_message.Message):
    __slots__ = ("token", "password")
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    PASSWORD_FIELD_NUMBER: _ClassVar[int]
    token: str
    password: str
    def __init__(self, token: _Optional[str] = ..., password: _Optional[str] = ...) -> None: ...

class PresentationItem(_message.Message):
    __slots__ = ("asset_id", "title", "description", "kind", "duration_ms", "poster_url", "play_url", "download_url")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    POSTER_URL_FIELD_NUMBER: _ClassVar[int]
    PLAY_URL_FIELD_NUMBER: _ClassVar[int]
    DOWNLOAD_URL_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    title: str
    description: str
    kind: str
    duration_ms: int
    poster_url: str
    play_url: str
    download_url: str
    def __init__(self, asset_id: _Optional[str] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., kind: _Optional[str] = ..., duration_ms: _Optional[int] = ..., poster_url: _Optional[str] = ..., play_url: _Optional[str] = ..., download_url: _Optional[str] = ...) -> None: ...

class OpenPresentationResponse(_message.Message):
    __slots__ = ("needs_password", "title", "workspace_name", "brand", "logo_url", "items")
    NEEDS_PASSWORD_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_NAME_FIELD_NUMBER: _ClassVar[int]
    BRAND_FIELD_NUMBER: _ClassVar[int]
    LOGO_URL_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    needs_password: bool
    title: str
    workspace_name: str
    brand: PresentationBrand
    logo_url: str
    items: _containers.RepeatedCompositeFieldContainer[PresentationItem]
    def __init__(self, needs_password: bool = ..., title: _Optional[str] = ..., workspace_name: _Optional[str] = ..., brand: _Optional[_Union[PresentationBrand, _Mapping]] = ..., logo_url: _Optional[str] = ..., items: _Optional[_Iterable[_Union[PresentationItem, _Mapping]]] = ...) -> None: ...

class AssetTask(_message.Message):
    __slots__ = ("id", "asset_id", "title", "assignee_id", "assignee_name", "due_at", "done", "comment_id", "created_by", "created_at", "done_at", "asset_title")
    ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ASSIGNEE_ID_FIELD_NUMBER: _ClassVar[int]
    ASSIGNEE_NAME_FIELD_NUMBER: _ClassVar[int]
    DUE_AT_FIELD_NUMBER: _ClassVar[int]
    DONE_FIELD_NUMBER: _ClassVar[int]
    COMMENT_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    DONE_AT_FIELD_NUMBER: _ClassVar[int]
    ASSET_TITLE_FIELD_NUMBER: _ClassVar[int]
    id: str
    asset_id: str
    title: str
    assignee_id: str
    assignee_name: str
    due_at: _timestamp_pb2.Timestamp
    done: bool
    comment_id: str
    created_by: str
    created_at: _timestamp_pb2.Timestamp
    done_at: _timestamp_pb2.Timestamp
    asset_title: str
    def __init__(self, id: _Optional[str] = ..., asset_id: _Optional[str] = ..., title: _Optional[str] = ..., assignee_id: _Optional[str] = ..., assignee_name: _Optional[str] = ..., due_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., done: bool = ..., comment_id: _Optional[str] = ..., created_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., done_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., asset_title: _Optional[str] = ...) -> None: ...

class ListAssetTasksRequest(_message.Message):
    __slots__ = ("workspace_id", "asset_id", "assignee_id", "include_done")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    ASSIGNEE_ID_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_DONE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    asset_id: str
    assignee_id: str
    include_done: bool
    def __init__(self, workspace_id: _Optional[str] = ..., asset_id: _Optional[str] = ..., assignee_id: _Optional[str] = ..., include_done: bool = ...) -> None: ...

class ListAssetTasksResponse(_message.Message):
    __slots__ = ("tasks",)
    TASKS_FIELD_NUMBER: _ClassVar[int]
    tasks: _containers.RepeatedCompositeFieldContainer[AssetTask]
    def __init__(self, tasks: _Optional[_Iterable[_Union[AssetTask, _Mapping]]] = ...) -> None: ...

class AddAssetTaskRequest(_message.Message):
    __slots__ = ("asset_id", "title", "assignee_id", "due_at", "comment_id")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ASSIGNEE_ID_FIELD_NUMBER: _ClassVar[int]
    DUE_AT_FIELD_NUMBER: _ClassVar[int]
    COMMENT_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    title: str
    assignee_id: str
    due_at: _timestamp_pb2.Timestamp
    comment_id: str
    def __init__(self, asset_id: _Optional[str] = ..., title: _Optional[str] = ..., assignee_id: _Optional[str] = ..., due_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., comment_id: _Optional[str] = ...) -> None: ...

class AddAssetTaskResponse(_message.Message):
    __slots__ = ("task",)
    TASK_FIELD_NUMBER: _ClassVar[int]
    task: AssetTask
    def __init__(self, task: _Optional[_Union[AssetTask, _Mapping]] = ...) -> None: ...

class UpdateAssetTaskRequest(_message.Message):
    __slots__ = ("task_id", "title", "assignee_id", "due_at", "done", "update")
    TASK_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ASSIGNEE_ID_FIELD_NUMBER: _ClassVar[int]
    DUE_AT_FIELD_NUMBER: _ClassVar[int]
    DONE_FIELD_NUMBER: _ClassVar[int]
    UPDATE_FIELD_NUMBER: _ClassVar[int]
    task_id: str
    title: str
    assignee_id: str
    due_at: _timestamp_pb2.Timestamp
    done: bool
    update: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, task_id: _Optional[str] = ..., title: _Optional[str] = ..., assignee_id: _Optional[str] = ..., due_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., done: bool = ..., update: _Optional[_Iterable[str]] = ...) -> None: ...

class UpdateAssetTaskResponse(_message.Message):
    __slots__ = ("task",)
    TASK_FIELD_NUMBER: _ClassVar[int]
    task: AssetTask
    def __init__(self, task: _Optional[_Union[AssetTask, _Mapping]] = ...) -> None: ...

class DeleteAssetTaskRequest(_message.Message):
    __slots__ = ("task_id",)
    TASK_ID_FIELD_NUMBER: _ClassVar[int]
    task_id: str
    def __init__(self, task_id: _Optional[str] = ...) -> None: ...

class DeleteAssetTaskResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RetentionPolicy(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "days", "from_last_change", "action", "kinds", "keep_statuses", "enabled", "updated_by", "updated_at", "due_count", "next_run_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    FROM_LAST_CHANGE_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    KINDS_FIELD_NUMBER: _ClassVar[int]
    KEEP_STATUSES_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    UPDATED_BY_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    DUE_COUNT_FIELD_NUMBER: _ClassVar[int]
    NEXT_RUN_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    days: int
    from_last_change: bool
    action: str
    kinds: _containers.RepeatedScalarFieldContainer[str]
    keep_statuses: _containers.RepeatedScalarFieldContainer[str]
    enabled: bool
    updated_by: str
    updated_at: _timestamp_pb2.Timestamp
    due_count: int
    next_run_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., days: _Optional[int] = ..., from_last_change: bool = ..., action: _Optional[str] = ..., kinds: _Optional[_Iterable[str]] = ..., keep_statuses: _Optional[_Iterable[str]] = ..., enabled: bool = ..., updated_by: _Optional[str] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., due_count: _Optional[int] = ..., next_run_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListRetentionPoliciesRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListRetentionPoliciesResponse(_message.Message):
    __slots__ = ("policies",)
    POLICIES_FIELD_NUMBER: _ClassVar[int]
    policies: _containers.RepeatedCompositeFieldContainer[RetentionPolicy]
    def __init__(self, policies: _Optional[_Iterable[_Union[RetentionPolicy, _Mapping]]] = ...) -> None: ...

class SetRetentionPolicyRequest(_message.Message):
    __slots__ = ("policy",)
    POLICY_FIELD_NUMBER: _ClassVar[int]
    policy: RetentionPolicy
    def __init__(self, policy: _Optional[_Union[RetentionPolicy, _Mapping]] = ...) -> None: ...

class SetRetentionPolicyResponse(_message.Message):
    __slots__ = ("policy",)
    POLICY_FIELD_NUMBER: _ClassVar[int]
    policy: RetentionPolicy
    def __init__(self, policy: _Optional[_Union[RetentionPolicy, _Mapping]] = ...) -> None: ...

class DeleteRetentionPolicyRequest(_message.Message):
    __slots__ = ("policy_id",)
    POLICY_ID_FIELD_NUMBER: _ClassVar[int]
    policy_id: str
    def __init__(self, policy_id: _Optional[str] = ...) -> None: ...

class DeleteRetentionPolicyResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetLegalHoldRequest(_message.Message):
    __slots__ = ("asset_id", "hold")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    HOLD_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    hold: bool
    def __init__(self, asset_id: _Optional[str] = ..., hold: bool = ...) -> None: ...

class SetLegalHoldResponse(_message.Message):
    __slots__ = ("hold",)
    HOLD_FIELD_NUMBER: _ClassVar[int]
    hold: bool
    def __init__(self, hold: bool = ...) -> None: ...

class StorageTarget(_message.Message):
    __slots__ = ("workspace_id", "provider", "bucket", "region", "prefix", "role_arn", "external_id", "state", "error", "verified_at", "enabled", "trust_policy_json", "bucket_policy_json")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    PROVIDER_FIELD_NUMBER: _ClassVar[int]
    BUCKET_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    PREFIX_FIELD_NUMBER: _ClassVar[int]
    ROLE_ARN_FIELD_NUMBER: _ClassVar[int]
    EXTERNAL_ID_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    VERIFIED_AT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    TRUST_POLICY_JSON_FIELD_NUMBER: _ClassVar[int]
    BUCKET_POLICY_JSON_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    provider: str
    bucket: str
    region: str
    prefix: str
    role_arn: str
    external_id: str
    state: str
    error: str
    verified_at: _timestamp_pb2.Timestamp
    enabled: bool
    trust_policy_json: str
    bucket_policy_json: str
    def __init__(self, workspace_id: _Optional[str] = ..., provider: _Optional[str] = ..., bucket: _Optional[str] = ..., region: _Optional[str] = ..., prefix: _Optional[str] = ..., role_arn: _Optional[str] = ..., external_id: _Optional[str] = ..., state: _Optional[str] = ..., error: _Optional[str] = ..., verified_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., enabled: bool = ..., trust_policy_json: _Optional[str] = ..., bucket_policy_json: _Optional[str] = ...) -> None: ...

class GetStorageTargetRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetStorageTargetResponse(_message.Message):
    __slots__ = ("target",)
    TARGET_FIELD_NUMBER: _ClassVar[int]
    target: StorageTarget
    def __init__(self, target: _Optional[_Union[StorageTarget, _Mapping]] = ...) -> None: ...

class SetStorageTargetRequest(_message.Message):
    __slots__ = ("workspace_id", "bucket", "region", "prefix", "role_arn", "enabled")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    BUCKET_FIELD_NUMBER: _ClassVar[int]
    REGION_FIELD_NUMBER: _ClassVar[int]
    PREFIX_FIELD_NUMBER: _ClassVar[int]
    ROLE_ARN_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    bucket: str
    region: str
    prefix: str
    role_arn: str
    enabled: bool
    def __init__(self, workspace_id: _Optional[str] = ..., bucket: _Optional[str] = ..., region: _Optional[str] = ..., prefix: _Optional[str] = ..., role_arn: _Optional[str] = ..., enabled: bool = ...) -> None: ...

class SetStorageTargetResponse(_message.Message):
    __slots__ = ("target",)
    TARGET_FIELD_NUMBER: _ClassVar[int]
    target: StorageTarget
    def __init__(self, target: _Optional[_Union[StorageTarget, _Mapping]] = ...) -> None: ...

class VerifyStorageTargetRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class VerifyStorageTargetResponse(_message.Message):
    __slots__ = ("target",)
    TARGET_FIELD_NUMBER: _ClassVar[int]
    target: StorageTarget
    def __init__(self, target: _Optional[_Union[StorageTarget, _Mapping]] = ...) -> None: ...

class RemoveStorageTargetRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class RemoveStorageTargetResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class DriveAccess(_message.Message):
    __slots__ = ("drive_url", "username", "token", "token_id", "created_at", "last_used_at", "mode")
    DRIVE_URL_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    TOKEN_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_USED_AT_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    drive_url: str
    username: str
    token: str
    token_id: str
    created_at: _timestamp_pb2.Timestamp
    last_used_at: _timestamp_pb2.Timestamp
    mode: str
    def __init__(self, drive_url: _Optional[str] = ..., username: _Optional[str] = ..., token: _Optional[str] = ..., token_id: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_used_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., mode: _Optional[str] = ...) -> None: ...

class CreateDriveAccessRequest(_message.Message):
    __slots__ = ("workspace_id", "mode", "device_name")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    MODE_FIELD_NUMBER: _ClassVar[int]
    DEVICE_NAME_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    mode: str
    device_name: str
    def __init__(self, workspace_id: _Optional[str] = ..., mode: _Optional[str] = ..., device_name: _Optional[str] = ...) -> None: ...

class CreateDriveAccessResponse(_message.Message):
    __slots__ = ("access",)
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    access: DriveAccess
    def __init__(self, access: _Optional[_Union[DriveAccess, _Mapping]] = ...) -> None: ...

class ListDriveAccessRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListDriveAccessResponse(_message.Message):
    __slots__ = ("access",)
    ACCESS_FIELD_NUMBER: _ClassVar[int]
    access: _containers.RepeatedCompositeFieldContainer[DriveAccess]
    def __init__(self, access: _Optional[_Iterable[_Union[DriveAccess, _Mapping]]] = ...) -> None: ...

class RevokeDriveAccessRequest(_message.Message):
    __slots__ = ("workspace_id", "token_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TOKEN_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    token_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., token_id: _Optional[str] = ...) -> None: ...

class RevokeDriveAccessResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
