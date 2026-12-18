from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.files.v1 import files_pb2 as _files_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class StorageTier(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    STORAGE_TIER_UNSPECIFIED: _ClassVar[StorageTier]
    STORAGE_TIER_STANDARD: _ClassVar[StorageTier]
    STORAGE_TIER_ARCHIVE: _ClassVar[StorageTier]
    STORAGE_TIER_PROXY: _ClassVar[StorageTier]
STORAGE_TIER_UNSPECIFIED: StorageTier
STORAGE_TIER_STANDARD: StorageTier
STORAGE_TIER_ARCHIVE: StorageTier
STORAGE_TIER_PROXY: StorageTier

class CreateMediaUploadRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "name", "mime", "size", "relative_path", "live_photo_of_file_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MIME_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    RELATIVE_PATH_FIELD_NUMBER: _ClassVar[int]
    LIVE_PHOTO_OF_FILE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    name: str
    mime: str
    size: int
    relative_path: str
    live_photo_of_file_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., name: _Optional[str] = ..., mime: _Optional[str] = ..., size: _Optional[int] = ..., relative_path: _Optional[str] = ..., live_photo_of_file_id: _Optional[str] = ...) -> None: ...

class CreateMediaUploadResponse(_message.Message):
    __slots__ = ("file", "upload_id", "part_size", "part_count")
    FILE_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_ID_FIELD_NUMBER: _ClassVar[int]
    PART_SIZE_FIELD_NUMBER: _ClassVar[int]
    PART_COUNT_FIELD_NUMBER: _ClassVar[int]
    file: _files_pb2.File
    upload_id: str
    part_size: int
    part_count: int
    def __init__(self, file: _Optional[_Union[_files_pb2.File, _Mapping]] = ..., upload_id: _Optional[str] = ..., part_size: _Optional[int] = ..., part_count: _Optional[int] = ...) -> None: ...

class SignMediaPartsRequest(_message.Message):
    __slots__ = ("file_id", "upload_id", "part_numbers")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_ID_FIELD_NUMBER: _ClassVar[int]
    PART_NUMBERS_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    upload_id: str
    part_numbers: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, file_id: _Optional[str] = ..., upload_id: _Optional[str] = ..., part_numbers: _Optional[_Iterable[int]] = ...) -> None: ...

class SignMediaPartsResponse(_message.Message):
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

class UploadedPart(_message.Message):
    __slots__ = ("part_number", "etag", "size")
    PART_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ETAG_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    part_number: int
    etag: str
    size: int
    def __init__(self, part_number: _Optional[int] = ..., etag: _Optional[str] = ..., size: _Optional[int] = ...) -> None: ...

class RecordMediaPartRequest(_message.Message):
    __slots__ = ("file_id", "upload_id", "part")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_ID_FIELD_NUMBER: _ClassVar[int]
    PART_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    upload_id: str
    part: UploadedPart
    def __init__(self, file_id: _Optional[str] = ..., upload_id: _Optional[str] = ..., part: _Optional[_Union[UploadedPart, _Mapping]] = ...) -> None: ...

class RecordMediaPartResponse(_message.Message):
    __slots__ = ("bytes_received",)
    BYTES_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    bytes_received: int
    def __init__(self, bytes_received: _Optional[int] = ...) -> None: ...

class GetMediaUploadRequest(_message.Message):
    __slots__ = ("file_id",)
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    def __init__(self, file_id: _Optional[str] = ...) -> None: ...

class GetMediaUploadResponse(_message.Message):
    __slots__ = ("file", "upload_id", "part_size", "part_count", "parts", "bytes_received")
    FILE_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_ID_FIELD_NUMBER: _ClassVar[int]
    PART_SIZE_FIELD_NUMBER: _ClassVar[int]
    PART_COUNT_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    BYTES_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    file: _files_pb2.File
    upload_id: str
    part_size: int
    part_count: int
    parts: _containers.RepeatedCompositeFieldContainer[UploadedPart]
    bytes_received: int
    def __init__(self, file: _Optional[_Union[_files_pb2.File, _Mapping]] = ..., upload_id: _Optional[str] = ..., part_size: _Optional[int] = ..., part_count: _Optional[int] = ..., parts: _Optional[_Iterable[_Union[UploadedPart, _Mapping]]] = ..., bytes_received: _Optional[int] = ...) -> None: ...

class ListMediaUploadsRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListMediaUploadsResponse(_message.Message):
    __slots__ = ("uploads",)
    UPLOADS_FIELD_NUMBER: _ClassVar[int]
    uploads: _containers.RepeatedCompositeFieldContainer[GetMediaUploadResponse]
    def __init__(self, uploads: _Optional[_Iterable[_Union[GetMediaUploadResponse, _Mapping]]] = ...) -> None: ...

class CompleteMediaUploadRequest(_message.Message):
    __slots__ = ("file_id", "upload_id")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_ID_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    upload_id: str
    def __init__(self, file_id: _Optional[str] = ..., upload_id: _Optional[str] = ...) -> None: ...

class CompleteMediaUploadResponse(_message.Message):
    __slots__ = ("file",)
    FILE_FIELD_NUMBER: _ClassVar[int]
    file: _files_pb2.File
    def __init__(self, file: _Optional[_Union[_files_pb2.File, _Mapping]] = ...) -> None: ...

class AbortMediaUploadRequest(_message.Message):
    __slots__ = ("file_id", "upload_id")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_ID_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    upload_id: str
    def __init__(self, file_id: _Optional[str] = ..., upload_id: _Optional[str] = ...) -> None: ...

class AbortMediaUploadResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RestoreMediaRequest(_message.Message):
    __slots__ = ("file_id", "days")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    DAYS_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    days: int
    def __init__(self, file_id: _Optional[str] = ..., days: _Optional[int] = ...) -> None: ...

class RestoreMediaResponse(_message.Message):
    __slots__ = ("ready_at",)
    READY_AT_FIELD_NUMBER: _ClassVar[int]
    ready_at: _timestamp_pb2.Timestamp
    def __init__(self, ready_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ArchiveMediaRequest(_message.Message):
    __slots__ = ("file_id",)
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    def __init__(self, file_id: _Optional[str] = ...) -> None: ...

class ArchiveMediaResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StorageTierUsage(_message.Message):
    __slots__ = ("tier", "bytes")
    TIER_FIELD_NUMBER: _ClassVar[int]
    BYTES_FIELD_NUMBER: _ClassVar[int]
    tier: StorageTier
    bytes: int
    def __init__(self, tier: _Optional[_Union[StorageTier, str]] = ..., bytes: _Optional[int] = ...) -> None: ...

class GetStorageUsageRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetStorageUsageResponse(_message.Message):
    __slots__ = ("tiers", "bytes_total", "quota_bytes", "egress_bytes_month", "as_of", "overage_bytes", "neural_video")
    TIERS_FIELD_NUMBER: _ClassVar[int]
    BYTES_TOTAL_FIELD_NUMBER: _ClassVar[int]
    QUOTA_BYTES_FIELD_NUMBER: _ClassVar[int]
    EGRESS_BYTES_MONTH_FIELD_NUMBER: _ClassVar[int]
    AS_OF_FIELD_NUMBER: _ClassVar[int]
    OVERAGE_BYTES_FIELD_NUMBER: _ClassVar[int]
    NEURAL_VIDEO_FIELD_NUMBER: _ClassVar[int]
    tiers: _containers.RepeatedCompositeFieldContainer[StorageTierUsage]
    bytes_total: int
    quota_bytes: int
    egress_bytes_month: int
    as_of: _timestamp_pb2.Timestamp
    overage_bytes: int
    neural_video: NeuralVideoUsage
    def __init__(self, tiers: _Optional[_Iterable[_Union[StorageTierUsage, _Mapping]]] = ..., bytes_total: _Optional[int] = ..., quota_bytes: _Optional[int] = ..., egress_bytes_month: _Optional[int] = ..., as_of: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., overage_bytes: _Optional[int] = ..., neural_video: _Optional[_Union[NeuralVideoUsage, _Mapping]] = ...) -> None: ...

class NeuralVideoUsage(_message.Message):
    __slots__ = ("footage_ms", "included_footage_ms", "render_ms", "included_render_ms", "ordered_cuts", "included_ordered_cuts", "charged_cents", "cap_cents", "can_set_cap")
    FOOTAGE_MS_FIELD_NUMBER: _ClassVar[int]
    INCLUDED_FOOTAGE_MS_FIELD_NUMBER: _ClassVar[int]
    RENDER_MS_FIELD_NUMBER: _ClassVar[int]
    INCLUDED_RENDER_MS_FIELD_NUMBER: _ClassVar[int]
    ORDERED_CUTS_FIELD_NUMBER: _ClassVar[int]
    INCLUDED_ORDERED_CUTS_FIELD_NUMBER: _ClassVar[int]
    CHARGED_CENTS_FIELD_NUMBER: _ClassVar[int]
    CAP_CENTS_FIELD_NUMBER: _ClassVar[int]
    CAN_SET_CAP_FIELD_NUMBER: _ClassVar[int]
    footage_ms: int
    included_footage_ms: int
    render_ms: int
    included_render_ms: int
    ordered_cuts: int
    included_ordered_cuts: int
    charged_cents: int
    cap_cents: int
    can_set_cap: bool
    def __init__(self, footage_ms: _Optional[int] = ..., included_footage_ms: _Optional[int] = ..., render_ms: _Optional[int] = ..., included_render_ms: _Optional[int] = ..., ordered_cuts: _Optional[int] = ..., included_ordered_cuts: _Optional[int] = ..., charged_cents: _Optional[int] = ..., cap_cents: _Optional[int] = ..., can_set_cap: bool = ...) -> None: ...

class SetNeuralVideoCapRequest(_message.Message):
    __slots__ = ("workspace_id", "cap_cents")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CAP_CENTS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    cap_cents: int
    def __init__(self, workspace_id: _Optional[str] = ..., cap_cents: _Optional[int] = ...) -> None: ...

class SetNeuralVideoCapResponse(_message.Message):
    __slots__ = ("neural_video",)
    NEURAL_VIDEO_FIELD_NUMBER: _ClassVar[int]
    neural_video: NeuralVideoUsage
    def __init__(self, neural_video: _Optional[_Union[NeuralVideoUsage, _Mapping]] = ...) -> None: ...

class GetPlaybackRequest(_message.Message):
    __slots__ = ("file_id", "rendition")
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    RENDITION_FIELD_NUMBER: _ClassVar[int]
    file_id: str
    rendition: str
    def __init__(self, file_id: _Optional[str] = ..., rendition: _Optional[str] = ...) -> None: ...

class GetPlaybackResponse(_message.Message):
    __slots__ = ("url", "poster_url", "thumbnail_strip_url", "strip_frames", "strip_interval_ms", "expires_at", "state")
    URL_FIELD_NUMBER: _ClassVar[int]
    POSTER_URL_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_STRIP_URL_FIELD_NUMBER: _ClassVar[int]
    STRIP_FRAMES_FIELD_NUMBER: _ClassVar[int]
    STRIP_INTERVAL_MS_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    url: str
    poster_url: str
    thumbnail_strip_url: str
    strip_frames: int
    strip_interval_ms: int
    expires_at: _timestamp_pb2.Timestamp
    state: str
    def __init__(self, url: _Optional[str] = ..., poster_url: _Optional[str] = ..., thumbnail_strip_url: _Optional[str] = ..., strip_frames: _Optional[int] = ..., strip_interval_ms: _Optional[int] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., state: _Optional[str] = ...) -> None: ...
