from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class DeviceKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    DEVICE_KIND_UNSPECIFIED: _ClassVar[DeviceKind]
    DEVICE_KIND_CAMERA: _ClassVar[DeviceKind]
    DEVICE_KIND_RECORDER: _ClassVar[DeviceKind]
    DEVICE_KIND_PHONE: _ClassVar[DeviceKind]
    DEVICE_KIND_AUDIO: _ClassVar[DeviceKind]
    DEVICE_KIND_EDITOR: _ClassVar[DeviceKind]

class PairingState(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    PAIRING_STATE_UNSPECIFIED: _ClassVar[PairingState]
    PAIRING_STATE_PENDING: _ClassVar[PairingState]
    PAIRING_STATE_APPROVED: _ClassVar[PairingState]
    PAIRING_STATE_DENIED: _ClassVar[PairingState]
    PAIRING_STATE_EXPIRED: _ClassVar[PairingState]

class ClipQuality(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CLIP_QUALITY_UNSPECIFIED: _ClassVar[ClipQuality]
    CLIP_QUALITY_PROXY: _ClassVar[ClipQuality]
    CLIP_QUALITY_ORIGINAL: _ClassVar[ClipQuality]
    CLIP_QUALITY_AUDIO: _ClassVar[ClipQuality]
DEVICE_KIND_UNSPECIFIED: DeviceKind
DEVICE_KIND_CAMERA: DeviceKind
DEVICE_KIND_RECORDER: DeviceKind
DEVICE_KIND_PHONE: DeviceKind
DEVICE_KIND_AUDIO: DeviceKind
DEVICE_KIND_EDITOR: DeviceKind
PAIRING_STATE_UNSPECIFIED: PairingState
PAIRING_STATE_PENDING: PairingState
PAIRING_STATE_APPROVED: PairingState
PAIRING_STATE_DENIED: PairingState
PAIRING_STATE_EXPIRED: PairingState
CLIP_QUALITY_UNSPECIFIED: ClipQuality
CLIP_QUALITY_PROXY: ClipQuality
CLIP_QUALITY_ORIGINAL: ClipQuality
CLIP_QUALITY_AUDIO: ClipQuality

class CaptureDevice(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "collection_id", "name", "kind", "make", "model", "serial", "editor", "approved_by", "created_at", "last_seen_at", "paused", "revoked_at", "clip_count", "bytes_uploaded", "status")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    MAKE_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    SERIAL_FIELD_NUMBER: _ClassVar[int]
    EDITOR_FIELD_NUMBER: _ClassVar[int]
    APPROVED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    LAST_SEEN_AT_FIELD_NUMBER: _ClassVar[int]
    PAUSED_FIELD_NUMBER: _ClassVar[int]
    REVOKED_AT_FIELD_NUMBER: _ClassVar[int]
    CLIP_COUNT_FIELD_NUMBER: _ClassVar[int]
    BYTES_UPLOADED_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    collection_id: str
    name: str
    kind: DeviceKind
    make: str
    model: str
    serial: str
    editor: str
    approved_by: str
    created_at: _timestamp_pb2.Timestamp
    last_seen_at: _timestamp_pb2.Timestamp
    paused: bool
    revoked_at: _timestamp_pb2.Timestamp
    clip_count: int
    bytes_uploaded: int
    status: DeviceStatus
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., collection_id: _Optional[str] = ..., name: _Optional[str] = ..., kind: _Optional[_Union[DeviceKind, str]] = ..., make: _Optional[str] = ..., model: _Optional[str] = ..., serial: _Optional[str] = ..., editor: _Optional[str] = ..., approved_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., last_seen_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., paused: bool = ..., revoked_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., clip_count: _Optional[int] = ..., bytes_uploaded: _Optional[int] = ..., status: _Optional[_Union[DeviceStatus, _Mapping]] = ...) -> None: ...

class DeviceStatus(_message.Message):
    __slots__ = ("recording", "battery_percent", "media_free_bytes", "queued_clips", "firmware", "reported_at")
    RECORDING_FIELD_NUMBER: _ClassVar[int]
    BATTERY_PERCENT_FIELD_NUMBER: _ClassVar[int]
    MEDIA_FREE_BYTES_FIELD_NUMBER: _ClassVar[int]
    QUEUED_CLIPS_FIELD_NUMBER: _ClassVar[int]
    FIRMWARE_FIELD_NUMBER: _ClassVar[int]
    REPORTED_AT_FIELD_NUMBER: _ClassVar[int]
    recording: bool
    battery_percent: int
    media_free_bytes: int
    queued_clips: int
    firmware: str
    reported_at: _timestamp_pb2.Timestamp
    def __init__(self, recording: bool = ..., battery_percent: _Optional[int] = ..., media_free_bytes: _Optional[int] = ..., queued_clips: _Optional[int] = ..., firmware: _Optional[str] = ..., reported_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ClipMetadata(_message.Message):
    __slots__ = ("reel", "scene", "take", "camera_label", "start_timecode", "fps_num", "fps_den", "codec", "lens", "recorded_at", "extra")
    class ExtraEntry(_message.Message):
        __slots__ = ("key", "value")
        KEY_FIELD_NUMBER: _ClassVar[int]
        VALUE_FIELD_NUMBER: _ClassVar[int]
        key: str
        value: str
        def __init__(self, key: _Optional[str] = ..., value: _Optional[str] = ...) -> None: ...
    REEL_FIELD_NUMBER: _ClassVar[int]
    SCENE_FIELD_NUMBER: _ClassVar[int]
    TAKE_FIELD_NUMBER: _ClassVar[int]
    CAMERA_LABEL_FIELD_NUMBER: _ClassVar[int]
    START_TIMECODE_FIELD_NUMBER: _ClassVar[int]
    FPS_NUM_FIELD_NUMBER: _ClassVar[int]
    FPS_DEN_FIELD_NUMBER: _ClassVar[int]
    CODEC_FIELD_NUMBER: _ClassVar[int]
    LENS_FIELD_NUMBER: _ClassVar[int]
    RECORDED_AT_FIELD_NUMBER: _ClassVar[int]
    EXTRA_FIELD_NUMBER: _ClassVar[int]
    reel: str
    scene: str
    take: str
    camera_label: str
    start_timecode: str
    fps_num: int
    fps_den: int
    codec: str
    lens: str
    recorded_at: _timestamp_pb2.Timestamp
    extra: _containers.ScalarMap[str, str]
    def __init__(self, reel: _Optional[str] = ..., scene: _Optional[str] = ..., take: _Optional[str] = ..., camera_label: _Optional[str] = ..., start_timecode: _Optional[str] = ..., fps_num: _Optional[int] = ..., fps_den: _Optional[int] = ..., codec: _Optional[str] = ..., lens: _Optional[str] = ..., recorded_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., extra: _Optional[_Mapping[str, str]] = ...) -> None: ...

class CaptureClip(_message.Message):
    __slots__ = ("id", "device_id", "asset_id", "file_id", "quality", "name", "size", "metadata", "state", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    QUALITY_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    METADATA_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    device_id: str
    asset_id: str
    file_id: str
    quality: ClipQuality
    name: str
    size: int
    metadata: ClipMetadata
    state: str
    created_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., device_id: _Optional[str] = ..., asset_id: _Optional[str] = ..., file_id: _Optional[str] = ..., quality: _Optional[_Union[ClipQuality, str]] = ..., name: _Optional[str] = ..., size: _Optional[int] = ..., metadata: _Optional[_Union[ClipMetadata, _Mapping]] = ..., state: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class StartPairingRequest(_message.Message):
    __slots__ = ("kind", "name", "make", "model", "serial", "editor")
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MAKE_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    SERIAL_FIELD_NUMBER: _ClassVar[int]
    EDITOR_FIELD_NUMBER: _ClassVar[int]
    kind: DeviceKind
    name: str
    make: str
    model: str
    serial: str
    editor: str
    def __init__(self, kind: _Optional[_Union[DeviceKind, str]] = ..., name: _Optional[str] = ..., make: _Optional[str] = ..., model: _Optional[str] = ..., serial: _Optional[str] = ..., editor: _Optional[str] = ...) -> None: ...

class StartPairingResponse(_message.Message):
    __slots__ = ("pairing_id", "user_code", "poll_secret", "verification_url", "expires_at", "poll_interval_seconds")
    PAIRING_ID_FIELD_NUMBER: _ClassVar[int]
    USER_CODE_FIELD_NUMBER: _ClassVar[int]
    POLL_SECRET_FIELD_NUMBER: _ClassVar[int]
    VERIFICATION_URL_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    POLL_INTERVAL_SECONDS_FIELD_NUMBER: _ClassVar[int]
    pairing_id: str
    user_code: str
    poll_secret: str
    verification_url: str
    expires_at: _timestamp_pb2.Timestamp
    poll_interval_seconds: int
    def __init__(self, pairing_id: _Optional[str] = ..., user_code: _Optional[str] = ..., poll_secret: _Optional[str] = ..., verification_url: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., poll_interval_seconds: _Optional[int] = ...) -> None: ...

class PollPairingRequest(_message.Message):
    __slots__ = ("pairing_id", "poll_secret")
    PAIRING_ID_FIELD_NUMBER: _ClassVar[int]
    POLL_SECRET_FIELD_NUMBER: _ClassVar[int]
    pairing_id: str
    poll_secret: str
    def __init__(self, pairing_id: _Optional[str] = ..., poll_secret: _Optional[str] = ...) -> None: ...

class PollPairingResponse(_message.Message):
    __slots__ = ("state", "device_token", "device")
    STATE_FIELD_NUMBER: _ClassVar[int]
    DEVICE_TOKEN_FIELD_NUMBER: _ClassVar[int]
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    state: PairingState
    device_token: str
    device: CaptureDevice
    def __init__(self, state: _Optional[_Union[PairingState, str]] = ..., device_token: _Optional[str] = ..., device: _Optional[_Union[CaptureDevice, _Mapping]] = ...) -> None: ...

class ReportStatusRequest(_message.Message):
    __slots__ = ("status",)
    STATUS_FIELD_NUMBER: _ClassVar[int]
    status: DeviceStatus
    def __init__(self, status: _Optional[_Union[DeviceStatus, _Mapping]] = ...) -> None: ...

class ReportStatusResponse(_message.Message):
    __slots__ = ("device",)
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    device: CaptureDevice
    def __init__(self, device: _Optional[_Union[CaptureDevice, _Mapping]] = ...) -> None: ...

class CreateClipUploadRequest(_message.Message):
    __slots__ = ("name", "mime", "size", "quality", "metadata", "proxy_clip_id")
    NAME_FIELD_NUMBER: _ClassVar[int]
    MIME_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    QUALITY_FIELD_NUMBER: _ClassVar[int]
    METADATA_FIELD_NUMBER: _ClassVar[int]
    PROXY_CLIP_ID_FIELD_NUMBER: _ClassVar[int]
    name: str
    mime: str
    size: int
    quality: ClipQuality
    metadata: ClipMetadata
    proxy_clip_id: str
    def __init__(self, name: _Optional[str] = ..., mime: _Optional[str] = ..., size: _Optional[int] = ..., quality: _Optional[_Union[ClipQuality, str]] = ..., metadata: _Optional[_Union[ClipMetadata, _Mapping]] = ..., proxy_clip_id: _Optional[str] = ...) -> None: ...

class CreateClipUploadResponse(_message.Message):
    __slots__ = ("clip", "upload_id", "part_size", "part_count")
    CLIP_FIELD_NUMBER: _ClassVar[int]
    UPLOAD_ID_FIELD_NUMBER: _ClassVar[int]
    PART_SIZE_FIELD_NUMBER: _ClassVar[int]
    PART_COUNT_FIELD_NUMBER: _ClassVar[int]
    clip: CaptureClip
    upload_id: str
    part_size: int
    part_count: int
    def __init__(self, clip: _Optional[_Union[CaptureClip, _Mapping]] = ..., upload_id: _Optional[str] = ..., part_size: _Optional[int] = ..., part_count: _Optional[int] = ...) -> None: ...

class SignClipPartsRequest(_message.Message):
    __slots__ = ("clip_id", "part_numbers")
    CLIP_ID_FIELD_NUMBER: _ClassVar[int]
    PART_NUMBERS_FIELD_NUMBER: _ClassVar[int]
    clip_id: str
    part_numbers: _containers.RepeatedScalarFieldContainer[int]
    def __init__(self, clip_id: _Optional[str] = ..., part_numbers: _Optional[_Iterable[int]] = ...) -> None: ...

class SignClipPartsResponse(_message.Message):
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

class ClipPart(_message.Message):
    __slots__ = ("part_number", "etag", "size")
    PART_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ETAG_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    part_number: int
    etag: str
    size: int
    def __init__(self, part_number: _Optional[int] = ..., etag: _Optional[str] = ..., size: _Optional[int] = ...) -> None: ...

class CompleteClipUploadRequest(_message.Message):
    __slots__ = ("clip_id", "parts")
    CLIP_ID_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    clip_id: str
    parts: _containers.RepeatedCompositeFieldContainer[ClipPart]
    def __init__(self, clip_id: _Optional[str] = ..., parts: _Optional[_Iterable[_Union[ClipPart, _Mapping]]] = ...) -> None: ...

class CompleteClipUploadResponse(_message.Message):
    __slots__ = ("clip",)
    CLIP_FIELD_NUMBER: _ClassVar[int]
    clip: CaptureClip
    def __init__(self, clip: _Optional[_Union[CaptureClip, _Mapping]] = ...) -> None: ...

class LookupPairingRequest(_message.Message):
    __slots__ = ("user_code",)
    USER_CODE_FIELD_NUMBER: _ClassVar[int]
    user_code: str
    def __init__(self, user_code: _Optional[str] = ...) -> None: ...

class LookupPairingResponse(_message.Message):
    __slots__ = ("kind", "name", "make", "model", "editor", "expires_at")
    KIND_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MAKE_FIELD_NUMBER: _ClassVar[int]
    MODEL_FIELD_NUMBER: _ClassVar[int]
    EDITOR_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    kind: DeviceKind
    name: str
    make: str
    model: str
    editor: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, kind: _Optional[_Union[DeviceKind, str]] = ..., name: _Optional[str] = ..., make: _Optional[str] = ..., model: _Optional[str] = ..., editor: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ApprovePairingRequest(_message.Message):
    __slots__ = ("user_code", "workspace_id", "channel_id", "collection_id", "name")
    USER_CODE_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    user_code: str
    workspace_id: str
    channel_id: str
    collection_id: str
    name: str
    def __init__(self, user_code: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., collection_id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class ApprovePairingResponse(_message.Message):
    __slots__ = ("device",)
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    device: CaptureDevice
    def __init__(self, device: _Optional[_Union[CaptureDevice, _Mapping]] = ...) -> None: ...

class DenyPairingRequest(_message.Message):
    __slots__ = ("user_code",)
    USER_CODE_FIELD_NUMBER: _ClassVar[int]
    user_code: str
    def __init__(self, user_code: _Optional[str] = ...) -> None: ...

class DenyPairingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListDevicesRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "include_revoked")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_REVOKED_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    include_revoked: bool
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., include_revoked: bool = ...) -> None: ...

class ListDevicesResponse(_message.Message):
    __slots__ = ("devices",)
    DEVICES_FIELD_NUMBER: _ClassVar[int]
    devices: _containers.RepeatedCompositeFieldContainer[CaptureDevice]
    def __init__(self, devices: _Optional[_Iterable[_Union[CaptureDevice, _Mapping]]] = ...) -> None: ...

class UpdateDeviceRequest(_message.Message):
    __slots__ = ("device_id", "name", "channel_id", "collection_id", "paused")
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    PAUSED_FIELD_NUMBER: _ClassVar[int]
    device_id: str
    name: str
    channel_id: str
    collection_id: str
    paused: bool
    def __init__(self, device_id: _Optional[str] = ..., name: _Optional[str] = ..., channel_id: _Optional[str] = ..., collection_id: _Optional[str] = ..., paused: bool = ...) -> None: ...

class UpdateDeviceResponse(_message.Message):
    __slots__ = ("device",)
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    device: CaptureDevice
    def __init__(self, device: _Optional[_Union[CaptureDevice, _Mapping]] = ...) -> None: ...

class RevokeDeviceRequest(_message.Message):
    __slots__ = ("device_id",)
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    device_id: str
    def __init__(self, device_id: _Optional[str] = ...) -> None: ...

class RevokeDeviceResponse(_message.Message):
    __slots__ = ("device",)
    DEVICE_FIELD_NUMBER: _ClassVar[int]
    device: CaptureDevice
    def __init__(self, device: _Optional[_Union[CaptureDevice, _Mapping]] = ...) -> None: ...

class ListClipsRequest(_message.Message):
    __slots__ = ("device_id", "limit", "cursor")
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    device_id: str
    limit: int
    cursor: str
    def __init__(self, device_id: _Optional[str] = ..., limit: _Optional[int] = ..., cursor: _Optional[str] = ...) -> None: ...

class ListClipsResponse(_message.Message):
    __slots__ = ("clips", "next_cursor")
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    clips: _containers.RepeatedCompositeFieldContainer[CaptureClip]
    next_cursor: str
    def __init__(self, clips: _Optional[_Iterable[_Union[CaptureClip, _Mapping]]] = ..., next_cursor: _Optional[str] = ...) -> None: ...
