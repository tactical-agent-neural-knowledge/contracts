from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ReviewVerdict(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    REVIEW_VERDICT_UNSPECIFIED: _ClassVar[ReviewVerdict]
    REVIEW_VERDICT_COMMENT: _ClassVar[ReviewVerdict]
    REVIEW_VERDICT_APPROVE: _ClassVar[ReviewVerdict]
    REVIEW_VERDICT_REQUEST_CHANGES: _ClassVar[ReviewVerdict]
REVIEW_VERDICT_UNSPECIFIED: ReviewVerdict
REVIEW_VERDICT_COMMENT: ReviewVerdict
REVIEW_VERDICT_APPROVE: ReviewVerdict
REVIEW_VERDICT_REQUEST_CHANGES: ReviewVerdict

class EditorSettings(_message.Message):
    __slots__ = ("settings_json", "keybindings_json", "version", "updated_at", "updated_by_device")
    SETTINGS_JSON_FIELD_NUMBER: _ClassVar[int]
    KEYBINDINGS_JSON_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_BY_DEVICE_FIELD_NUMBER: _ClassVar[int]
    settings_json: str
    keybindings_json: str
    version: int
    updated_at: _timestamp_pb2.Timestamp
    updated_by_device: str
    def __init__(self, settings_json: _Optional[str] = ..., keybindings_json: _Optional[str] = ..., version: _Optional[int] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_by_device: _Optional[str] = ...) -> None: ...

class GetEditorSettingsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetEditorSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: EditorSettings
    def __init__(self, settings: _Optional[_Union[EditorSettings, _Mapping]] = ...) -> None: ...

class SaveEditorSettingsRequest(_message.Message):
    __slots__ = ("settings_json", "keybindings_json", "expected_version", "device")
    SETTINGS_JSON_FIELD_NUMBER: _ClassVar[int]
    KEYBINDINGS_JSON_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_VERSION_FIELD_NUMBER: _ClassVar[int]
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    settings_json: str
    keybindings_json: str
    expected_version: int
    device: str
    def __init__(self, settings_json: _Optional[str] = ..., keybindings_json: _Optional[str] = ..., expected_version: _Optional[int] = ..., device: _Optional[str] = ...) -> None: ...

class SaveEditorSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: EditorSettings
    def __init__(self, settings: _Optional[_Union[EditorSettings, _Mapping]] = ...) -> None: ...

class Extension(_message.Message):
    __slots__ = ("id", "display_name", "description", "version", "publisher", "icon_url", "downloads", "contributes", "verified")
    ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    PUBLISHER_FIELD_NUMBER: _ClassVar[int]
    ICON_URL_FIELD_NUMBER: _ClassVar[int]
    DOWNLOADS_FIELD_NUMBER: _ClassVar[int]
    CONTRIBUTES_FIELD_NUMBER: _ClassVar[int]
    VERIFIED_FIELD_NUMBER: _ClassVar[int]
    id: str
    display_name: str
    description: str
    version: str
    publisher: str
    icon_url: str
    downloads: int
    contributes: _containers.RepeatedScalarFieldContainer[str]
    verified: bool
    def __init__(self, id: _Optional[str] = ..., display_name: _Optional[str] = ..., description: _Optional[str] = ..., version: _Optional[str] = ..., publisher: _Optional[str] = ..., icon_url: _Optional[str] = ..., downloads: _Optional[int] = ..., contributes: _Optional[_Iterable[str]] = ..., verified: bool = ...) -> None: ...

class InstalledExtension(_message.Message):
    __slots__ = ("extension", "installed_at", "enabled")
    EXTENSION_FIELD_NUMBER: _ClassVar[int]
    INSTALLED_AT_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    extension: Extension
    installed_at: _timestamp_pb2.Timestamp
    enabled: bool
    def __init__(self, extension: _Optional[_Union[Extension, _Mapping]] = ..., installed_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., enabled: bool = ...) -> None: ...

class SearchExtensionsRequest(_message.Message):
    __slots__ = ("query", "contributes", "limit")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    CONTRIBUTES_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    query: str
    contributes: str
    limit: int
    def __init__(self, query: _Optional[str] = ..., contributes: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class SearchExtensionsResponse(_message.Message):
    __slots__ = ("extensions", "total", "status", "reason")
    EXTENSIONS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    extensions: _containers.RepeatedCompositeFieldContainer[Extension]
    total: int
    status: str
    reason: str
    def __init__(self, extensions: _Optional[_Iterable[_Union[Extension, _Mapping]]] = ..., total: _Optional[int] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class ListInstalledExtensionsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListInstalledExtensionsResponse(_message.Message):
    __slots__ = ("extensions",)
    EXTENSIONS_FIELD_NUMBER: _ClassVar[int]
    extensions: _containers.RepeatedCompositeFieldContainer[InstalledExtension]
    def __init__(self, extensions: _Optional[_Iterable[_Union[InstalledExtension, _Mapping]]] = ...) -> None: ...

class InstallExtensionRequest(_message.Message):
    __slots__ = ("id", "version", "enabled")
    ID_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    ENABLED_FIELD_NUMBER: _ClassVar[int]
    id: str
    version: str
    enabled: bool
    def __init__(self, id: _Optional[str] = ..., version: _Optional[str] = ..., enabled: bool = ...) -> None: ...

class InstallExtensionResponse(_message.Message):
    __slots__ = ("extension", "skipped")
    EXTENSION_FIELD_NUMBER: _ClassVar[int]
    SKIPPED_FIELD_NUMBER: _ClassVar[int]
    extension: InstalledExtension
    skipped: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, extension: _Optional[_Union[InstalledExtension, _Mapping]] = ..., skipped: _Optional[_Iterable[str]] = ...) -> None: ...

class UninstallExtensionRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class UninstallExtensionResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ExtensionContribution(_message.Message):
    __slots__ = ("kind", "label", "language_id", "scope_name", "ui_theme", "content", "path")
    KIND_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_ID_FIELD_NUMBER: _ClassVar[int]
    SCOPE_NAME_FIELD_NUMBER: _ClassVar[int]
    UI_THEME_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    kind: str
    label: str
    language_id: str
    scope_name: str
    ui_theme: str
    content: bytes
    path: str
    def __init__(self, kind: _Optional[str] = ..., label: _Optional[str] = ..., language_id: _Optional[str] = ..., scope_name: _Optional[str] = ..., ui_theme: _Optional[str] = ..., content: _Optional[bytes] = ..., path: _Optional[str] = ...) -> None: ...

class GetExtensionContributionsRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class GetExtensionContributionsResponse(_message.Message):
    __slots__ = ("contributions", "version")
    CONTRIBUTIONS_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    contributions: _containers.RepeatedCompositeFieldContainer[ExtensionContribution]
    version: str
    def __init__(self, contributions: _Optional[_Iterable[_Union[ExtensionContribution, _Mapping]]] = ..., version: _Optional[str] = ...) -> None: ...

class ReviewComment(_message.Message):
    __slots__ = ("id", "path", "line", "old", "body", "audio_file_id", "author", "created_at", "posted")
    ID_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    OLD_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    AUDIO_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    POSTED_FIELD_NUMBER: _ClassVar[int]
    id: str
    path: str
    line: int
    old: bool
    body: str
    audio_file_id: str
    author: str
    created_at: _timestamp_pb2.Timestamp
    posted: bool
    def __init__(self, id: _Optional[str] = ..., path: _Optional[str] = ..., line: _Optional[int] = ..., old: bool = ..., body: _Optional[str] = ..., audio_file_id: _Optional[str] = ..., author: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., posted: bool = ...) -> None: ...

class ReviewHunk(_message.Message):
    __slots__ = ("id", "path", "header", "patch", "old_start", "new_start", "mark", "comments")
    ID_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    HEADER_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    OLD_START_FIELD_NUMBER: _ClassVar[int]
    NEW_START_FIELD_NUMBER: _ClassVar[int]
    MARK_FIELD_NUMBER: _ClassVar[int]
    COMMENTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    path: str
    header: str
    patch: str
    old_start: int
    new_start: int
    mark: str
    comments: _containers.RepeatedCompositeFieldContainer[ReviewComment]
    def __init__(self, id: _Optional[str] = ..., path: _Optional[str] = ..., header: _Optional[str] = ..., patch: _Optional[str] = ..., old_start: _Optional[int] = ..., new_start: _Optional[int] = ..., mark: _Optional[str] = ..., comments: _Optional[_Iterable[_Union[ReviewComment, _Mapping]]] = ...) -> None: ...

class ListReviewHunksRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "pull_request")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    pull_request: int
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., pull_request: _Optional[int] = ...) -> None: ...

class ListReviewHunksResponse(_message.Message):
    __slots__ = ("hunks", "head_sha", "title", "status", "reason")
    HUNKS_FIELD_NUMBER: _ClassVar[int]
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    hunks: _containers.RepeatedCompositeFieldContainer[ReviewHunk]
    head_sha: str
    title: str
    status: str
    reason: str
    def __init__(self, hunks: _Optional[_Iterable[_Union[ReviewHunk, _Mapping]]] = ..., head_sha: _Optional[str] = ..., title: _Optional[str] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class MarkHunkRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "pull_request", "hunk_id", "mark")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    HUNK_ID_FIELD_NUMBER: _ClassVar[int]
    MARK_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    pull_request: int
    hunk_id: str
    mark: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., pull_request: _Optional[int] = ..., hunk_id: _Optional[str] = ..., mark: _Optional[str] = ...) -> None: ...

class MarkHunkResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AddReviewCommentRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "pull_request", "hunk_id", "line", "old", "body", "audio_file_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    HUNK_ID_FIELD_NUMBER: _ClassVar[int]
    LINE_FIELD_NUMBER: _ClassVar[int]
    OLD_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    AUDIO_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    pull_request: int
    hunk_id: str
    line: int
    old: bool
    body: str
    audio_file_id: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., pull_request: _Optional[int] = ..., hunk_id: _Optional[str] = ..., line: _Optional[int] = ..., old: bool = ..., body: _Optional[str] = ..., audio_file_id: _Optional[str] = ...) -> None: ...

class AddReviewCommentResponse(_message.Message):
    __slots__ = ("comment",)
    COMMENT_FIELD_NUMBER: _ClassVar[int]
    comment: ReviewComment
    def __init__(self, comment: _Optional[_Union[ReviewComment, _Mapping]] = ...) -> None: ...

class SubmitReviewRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "pull_request", "verdict", "body", "head_sha")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    PULL_REQUEST_FIELD_NUMBER: _ClassVar[int]
    VERDICT_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    HEAD_SHA_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    pull_request: int
    verdict: ReviewVerdict
    body: str
    head_sha: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., pull_request: _Optional[int] = ..., verdict: _Optional[_Union[ReviewVerdict, str]] = ..., body: _Optional[str] = ..., head_sha: _Optional[str] = ...) -> None: ...

class SubmitReviewResponse(_message.Message):
    __slots__ = ("url", "comments_posted")
    URL_FIELD_NUMBER: _ClassVar[int]
    COMMENTS_POSTED_FIELD_NUMBER: _ClassVar[int]
    url: str
    comments_posted: int
    def __init__(self, url: _Optional[str] = ..., comments_posted: _Optional[int] = ...) -> None: ...
