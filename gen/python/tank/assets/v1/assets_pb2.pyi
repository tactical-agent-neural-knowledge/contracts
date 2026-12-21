from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class FieldValue(_message.Message):
    __slots__ = ("key", "value")
    KEY_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    key: str
    value: str
    def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...

class Asset(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "file_id", "kind", "title", "tags", "fields", "collection_ids", "created_by", "created_at", "updated_at", "size", "duration_ms", "width", "height", "mime", "thumbnail_url", "proxy_state", "suggested_tags", "source_asset_id", "match_snippet", "approval_status", "comment_count", "version_stack_id", "version", "version_count", "live_video_url", "description", "description_long", "shot_log", "neural_state", "match_start_ms", "match_kind", "similar_asset_ids", "reconstruction_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_IDS_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    MIME_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_URL_FIELD_NUMBER: _ClassVar[int]
    PROXY_STATE_FIELD_NUMBER: _ClassVar[int]
    SUGGESTED_TAGS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    MATCH_SNIPPET_FIELD_NUMBER: _ClassVar[int]
    APPROVAL_STATUS_FIELD_NUMBER: _ClassVar[int]
    COMMENT_COUNT_FIELD_NUMBER: _ClassVar[int]
    VERSION_STACK_ID_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    VERSION_COUNT_FIELD_NUMBER: _ClassVar[int]
    LIVE_VIDEO_URL_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_LONG_FIELD_NUMBER: _ClassVar[int]
    SHOT_LOG_FIELD_NUMBER: _ClassVar[int]
    NEURAL_STATE_FIELD_NUMBER: _ClassVar[int]
    MATCH_START_MS_FIELD_NUMBER: _ClassVar[int]
    MATCH_KIND_FIELD_NUMBER: _ClassVar[int]
    SIMILAR_ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    RECONSTRUCTION_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    file_id: str
    kind: str
    title: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    fields: _containers.RepeatedCompositeFieldContainer[FieldValue]
    collection_ids: _containers.RepeatedScalarFieldContainer[str]
    created_by: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    size: int
    duration_ms: int
    width: int
    height: int
    mime: str
    thumbnail_url: str
    proxy_state: str
    suggested_tags: _containers.RepeatedScalarFieldContainer[str]
    source_asset_id: str
    match_snippet: str
    approval_status: str
    comment_count: int
    version_stack_id: str
    version: int
    version_count: int
    live_video_url: str
    description: str
    description_long: str
    shot_log: _containers.RepeatedCompositeFieldContainer[ShotLogEntry]
    neural_state: str
    match_start_ms: int
    match_kind: str
    similar_asset_ids: _containers.RepeatedScalarFieldContainer[str]
    reconstruction_id: str
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., file_id: _Optional[str] = ..., kind: _Optional[str] = ..., title: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., fields: _Optional[_Iterable[_Union[FieldValue, _Mapping]]] = ..., collection_ids: _Optional[_Iterable[str]] = ..., created_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., size: _Optional[int] = ..., duration_ms: _Optional[int] = ..., width: _Optional[int] = ..., height: _Optional[int] = ..., mime: _Optional[str] = ..., thumbnail_url: _Optional[str] = ..., proxy_state: _Optional[str] = ..., suggested_tags: _Optional[_Iterable[str]] = ..., source_asset_id: _Optional[str] = ..., match_snippet: _Optional[str] = ..., approval_status: _Optional[str] = ..., comment_count: _Optional[int] = ..., version_stack_id: _Optional[str] = ..., version: _Optional[int] = ..., version_count: _Optional[int] = ..., live_video_url: _Optional[str] = ..., description: _Optional[str] = ..., description_long: _Optional[str] = ..., shot_log: _Optional[_Iterable[_Union[ShotLogEntry, _Mapping]]] = ..., neural_state: _Optional[str] = ..., match_start_ms: _Optional[int] = ..., match_kind: _Optional[str] = ..., similar_asset_ids: _Optional[_Iterable[str]] = ..., reconstruction_id: _Optional[str] = ...) -> None: ...

class ShotLogEntry(_message.Message):
    __slots__ = ("start_ms", "text")
    START_MS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    start_ms: int
    text: str
    def __init__(self, start_ms: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class FieldDef(_message.Message):
    __slots__ = ("key", "label", "type", "choices")
    KEY_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    CHOICES_FIELD_NUMBER: _ClassVar[int]
    key: str
    label: str
    type: str
    choices: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, key: _Optional[str] = ..., label: _Optional[str] = ..., type: _Optional[str] = ..., choices: _Optional[_Iterable[str]] = ...) -> None: ...

class Collection(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "name", "asset_count", "created_at", "smart_query")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ASSET_COUNT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    SMART_QUERY_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    name: str
    asset_count: int
    created_at: _timestamp_pb2.Timestamp
    smart_query: str
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., name: _Optional[str] = ..., asset_count: _Optional[int] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., smart_query: _Optional[str] = ...) -> None: ...

class AssetFilter(_message.Message):
    __slots__ = ("query", "tags", "kind", "channel_id", "collection_id", "fields")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    query: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    kind: str
    channel_id: str
    collection_id: str
    fields: _containers.RepeatedCompositeFieldContainer[FieldValue]
    def __init__(self, query: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., kind: _Optional[str] = ..., channel_id: _Optional[str] = ..., collection_id: _Optional[str] = ..., fields: _Optional[_Iterable[_Union[FieldValue, _Mapping]]] = ...) -> None: ...

class SavedView(_message.Message):
    __slots__ = ("id", "workspace_id", "name", "filter", "created_by")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    name: str
    filter: AssetFilter
    created_by: str
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., filter: _Optional[_Union[AssetFilter, _Mapping]] = ..., created_by: _Optional[str] = ...) -> None: ...

class CreateAssetRequest(_message.Message):
    __slots__ = ("file_id", "channel_id", "title", "tags", "fields", "collection_id")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    channel_id: str
    title: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    fields: _containers.RepeatedCompositeFieldContainer[FieldValue]
    collection_id: str
    def __init__(self, file_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., fields: _Optional[_Iterable[_Union[FieldValue, _Mapping]]] = ..., collection_id: _Optional[str] = ...) -> None: ...

class CreateAssetResponse(_message.Message):
    __slots__ = ("asset",)
    ASSET_FIELD_NUMBER: _ClassVar[int]
    asset: Asset
    def __init__(self, asset: _Optional[_Union[Asset, _Mapping]] = ...) -> None: ...

class GetAssetRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class GetAssetResponse(_message.Message):
    __slots__ = ("asset",)
    ASSET_FIELD_NUMBER: _ClassVar[int]
    asset: Asset
    def __init__(self, asset: _Optional[_Union[Asset, _Mapping]] = ...) -> None: ...

class SearchAssetsRequest(_message.Message):
    __slots__ = ("workspace_id", "filter", "cursor", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    filter: AssetFilter
    cursor: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., filter: _Optional[_Union[AssetFilter, _Mapping]] = ..., cursor: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class SearchAssetsResponse(_message.Message):
    __slots__ = ("assets", "next_cursor", "tag_counts", "total")
    class TagCountsEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: int
        def __init__(self, key: _Optional[str] = ..., value: _Optional[int] = ...) -> None: ...
    ASSETS_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    TAG_COUNTS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    assets: _containers.RepeatedCompositeFieldContainer[Asset]
    next_cursor: str
    tag_counts: _containers.ScalarMap[str, int]
    total: int
    def __init__(self, assets: _Optional[_Iterable[_Union[Asset, _Mapping]]] = ..., next_cursor: _Optional[str] = ..., tag_counts: _Optional[_Mapping[str, int]] = ..., total: _Optional[int] = ...) -> None: ...

class UpdateAssetRequest(_message.Message):
    __slots__ = ("asset_id", "title", "fields", "update", "description", "description_long")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    UPDATE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_LONG_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    title: str
    fields: _containers.RepeatedCompositeFieldContainer[FieldValue]
    update: _containers.RepeatedScalarFieldContainer[str]
    description: str
    description_long: str
    def __init__(self, asset_id: _Optional[str] = ..., title: _Optional[str] = ..., fields: _Optional[_Iterable[_Union[FieldValue, _Mapping]]] = ..., update: _Optional[_Iterable[str]] = ..., description: _Optional[str] = ..., description_long: _Optional[str] = ...) -> None: ...

class UpdateAssetResponse(_message.Message):
    __slots__ = ("asset",)
    ASSET_FIELD_NUMBER: _ClassVar[int]
    asset: Asset
    def __init__(self, asset: _Optional[_Union[Asset, _Mapping]] = ...) -> None: ...

class TagAssetsRequest(_message.Message):
    __slots__ = ("asset_ids", "add", "remove", "dismiss_suggested")
    ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    ADD_FIELD_NUMBER: _ClassVar[int]
    REMOVE_FIELD_NUMBER: _ClassVar[int]
    DISMISS_SUGGESTED_FIELD_NUMBER: _ClassVar[int]
    asset_ids: _containers.RepeatedScalarFieldContainer[str]
    add: _containers.RepeatedScalarFieldContainer[str]
    remove: _containers.RepeatedScalarFieldContainer[str]
    dismiss_suggested: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, asset_ids: _Optional[_Iterable[str]] = ..., add: _Optional[_Iterable[str]] = ..., remove: _Optional[_Iterable[str]] = ..., dismiss_suggested: _Optional[_Iterable[str]] = ...) -> None: ...

class TagAssetsResponse(_message.Message):
    __slots__ = ("assets",)
    ASSETS_FIELD_NUMBER: _ClassVar[int]
    assets: _containers.RepeatedCompositeFieldContainer[Asset]
    def __init__(self, assets: _Optional[_Iterable[_Union[Asset, _Mapping]]] = ...) -> None: ...

class DeleteAssetRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class DeleteAssetResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListFieldDefsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListFieldDefsResponse(_message.Message):
    __slots__ = ("fields",)
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    fields: _containers.RepeatedCompositeFieldContainer[FieldDef]
    def __init__(self, fields: _Optional[_Iterable[_Union[FieldDef, _Mapping]]] = ...) -> None: ...

class SetFieldDefsRequest(_message.Message):
    __slots__ = ("workspace_id", "fields")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    fields: _containers.RepeatedCompositeFieldContainer[FieldDef]
    def __init__(self, workspace_id: _Optional[str] = ..., fields: _Optional[_Iterable[_Union[FieldDef, _Mapping]]] = ...) -> None: ...

class SetFieldDefsResponse(_message.Message):
    __slots__ = ("fields",)
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    fields: _containers.RepeatedCompositeFieldContainer[FieldDef]
    def __init__(self, fields: _Optional[_Iterable[_Union[FieldDef, _Mapping]]] = ...) -> None: ...

class CreateCollectionRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "name", "smart_query")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SMART_QUERY_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    name: str
    smart_query: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., name: _Optional[str] = ..., smart_query: _Optional[str] = ...) -> None: ...

class CreateCollectionResponse(_message.Message):
    __slots__ = ("collection",)
    COLLECTION_FIELD_NUMBER: _ClassVar[int]
    collection: Collection
    def __init__(self, collection: _Optional[_Union[Collection, _Mapping]] = ...) -> None: ...

class ListCollectionsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class ListCollectionsResponse(_message.Message):
    __slots__ = ("collections",)
    COLLECTIONS_FIELD_NUMBER: _ClassVar[int]
    collections: _containers.RepeatedCompositeFieldContainer[Collection]
    def __init__(self, collections: _Optional[_Iterable[_Union[Collection, _Mapping]]] = ...) -> None: ...

class SetCollectionAssetsRequest(_message.Message):
    __slots__ = ("collection_id", "add", "remove")
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    ADD_FIELD_NUMBER: _ClassVar[int]
    REMOVE_FIELD_NUMBER: _ClassVar[int]
    collection_id: str
    add: _containers.RepeatedScalarFieldContainer[str]
    remove: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, collection_id: _Optional[str] = ..., add: _Optional[_Iterable[str]] = ..., remove: _Optional[_Iterable[str]] = ...) -> None: ...

class SetCollectionAssetsResponse(_message.Message):
    __slots__ = ("collection",)
    COLLECTION_FIELD_NUMBER: _ClassVar[int]
    collection: Collection
    def __init__(self, collection: _Optional[_Union[Collection, _Mapping]] = ...) -> None: ...

class DeleteCollectionRequest(_message.Message):
    __slots__ = ("collection_id",)
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    collection_id: str
    def __init__(self, collection_id: _Optional[str] = ...) -> None: ...

class DeleteCollectionResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SaveViewRequest(_message.Message):
    __slots__ = ("workspace_id", "name", "filter")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    FILTER_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    name: str
    filter: AssetFilter
    def __init__(self, workspace_id: _Optional[str] = ..., name: _Optional[str] = ..., filter: _Optional[_Union[AssetFilter, _Mapping]] = ...) -> None: ...

class SaveViewResponse(_message.Message):
    __slots__ = ("view",)
    VIEW_FIELD_NUMBER: _ClassVar[int]
    view: SavedView
    def __init__(self, view: _Optional[_Union[SavedView, _Mapping]] = ...) -> None: ...

class ListViewsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListViewsResponse(_message.Message):
    __slots__ = ("views",)
    VIEWS_FIELD_NUMBER: _ClassVar[int]
    views: _containers.RepeatedCompositeFieldContainer[SavedView]
    def __init__(self, views: _Optional[_Iterable[_Union[SavedView, _Mapping]]] = ...) -> None: ...

class DeleteViewRequest(_message.Message):
    __slots__ = ("view_id",)
    VIEW_ID_FIELD_NUMBER: _ClassVar[int]
    view_id: str
    def __init__(self, view_id: _Optional[str] = ...) -> None: ...

class DeleteViewResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class CutClip(_message.Message):
    __slots__ = ("asset_id", "in_ms", "out_ms", "focus_x", "focus_y")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    IN_MS_FIELD_NUMBER: _ClassVar[int]
    OUT_MS_FIELD_NUMBER: _ClassVar[int]
    FOCUS_X_FIELD_NUMBER: _ClassVar[int]
    FOCUS_Y_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    in_ms: int
    out_ms: int
    focus_x: float
    focus_y: float
    def __init__(self, asset_id: _Optional[str] = ..., in_ms: _Optional[int] = ..., out_ms: _Optional[int] = ..., focus_x: _Optional[float] = ..., focus_y: _Optional[float] = ...) -> None: ...

class RenderCutRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "title", "clips", "board_id", "object_id", "version_of_asset_id", "aspect")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    BOARD_ID_FIELD_NUMBER: _ClassVar[int]
    OBJECT_ID_FIELD_NUMBER: _ClassVar[int]
    VERSION_OF_ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    ASPECT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    title: str
    clips: _containers.RepeatedCompositeFieldContainer[CutClip]
    board_id: str
    object_id: str
    version_of_asset_id: str
    aspect: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., clips: _Optional[_Iterable[_Union[CutClip, _Mapping]]] = ..., board_id: _Optional[str] = ..., object_id: _Optional[str] = ..., version_of_asset_id: _Optional[str] = ..., aspect: _Optional[str] = ...) -> None: ...

class RenderCutResponse(_message.Message):
    __slots__ = ("job",)
    JOB_FIELD_NUMBER: _ClassVar[int]
    job: RenderJob
    def __init__(self, job: _Optional[_Union[RenderJob, _Mapping]] = ...) -> None: ...

class RenderJob(_message.Message):
    __slots__ = ("id", "state", "percent", "asset_id", "error", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    PERCENT_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    state: str
    percent: int
    asset_id: str
    error: str
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., state: _Optional[str] = ..., percent: _Optional[int] = ..., asset_id: _Optional[str] = ..., error: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetRenderJobRequest(_message.Message):
    __slots__ = ("job_id",)
    JOB_ID_FIELD_NUMBER: _ClassVar[int]
    job_id: str
    def __init__(self, job_id: _Optional[str] = ...) -> None: ...

class GetRenderJobResponse(_message.Message):
    __slots__ = ("job",)
    JOB_FIELD_NUMBER: _ClassVar[int]
    job: RenderJob
    def __init__(self, job: _Optional[_Union[RenderJob, _Mapping]] = ...) -> None: ...

class VocabularyTerm(_message.Message):
    __slots__ = ("term", "source", "uses")
    TERM_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    USES_FIELD_NUMBER: _ClassVar[int]
    term: str
    source: str
    uses: int
    def __init__(self, term: _Optional[str] = ..., source: _Optional[str] = ..., uses: _Optional[int] = ...) -> None: ...

class GetVocabularyRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetVocabularyResponse(_message.Message):
    __slots__ = ("terms",)
    TERMS_FIELD_NUMBER: _ClassVar[int]
    terms: _containers.RepeatedCompositeFieldContainer[VocabularyTerm]
    def __init__(self, terms: _Optional[_Iterable[_Union[VocabularyTerm, _Mapping]]] = ...) -> None: ...

class SetVocabularyRequest(_message.Message):
    __slots__ = ("workspace_id", "terms")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TERMS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    terms: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, workspace_id: _Optional[str] = ..., terms: _Optional[_Iterable[str]] = ...) -> None: ...

class SetVocabularyResponse(_message.Message):
    __slots__ = ("terms",)
    TERMS_FIELD_NUMBER: _ClassVar[int]
    terms: _containers.RepeatedCompositeFieldContainer[VocabularyTerm]
    def __init__(self, terms: _Optional[_Iterable[_Union[VocabularyTerm, _Mapping]]] = ...) -> None: ...

class AnalyzeAssetRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class AnalyzeAssetResponse(_message.Message):
    __slots__ = ("asset",)
    ASSET_FIELD_NUMBER: _ClassVar[int]
    asset: Asset
    def __init__(self, asset: _Optional[_Union[Asset, _Mapping]] = ...) -> None: ...
