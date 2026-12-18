from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class PeopleConsent(_message.Message):
    __slots__ = ("workspace_id", "user_id", "kind", "statement", "statement_version", "granted_at", "state", "error", "samples")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    STATEMENT_FIELD_NUMBER: _ClassVar[int]
    STATEMENT_VERSION_FIELD_NUMBER: _ClassVar[int]
    GRANTED_AT_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    SAMPLES_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    user_id: str
    kind: str
    statement: str
    statement_version: str
    granted_at: _timestamp_pb2.Timestamp
    state: str
    error: str
    samples: int
    def __init__(self, workspace_id: _Optional[str] = ..., user_id: _Optional[str] = ..., kind: _Optional[str] = ..., statement: _Optional[str] = ..., statement_version: _Optional[str] = ..., granted_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., state: _Optional[str] = ..., error: _Optional[str] = ..., samples: _Optional[int] = ...) -> None: ...

class GetMyConsentRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class GetMyConsentResponse(_message.Message):
    __slots__ = ("consents", "face_statement", "voice_statement", "statement_version")
    CONSENTS_FIELD_NUMBER: _ClassVar[int]
    FACE_STATEMENT_FIELD_NUMBER: _ClassVar[int]
    VOICE_STATEMENT_FIELD_NUMBER: _ClassVar[int]
    STATEMENT_VERSION_FIELD_NUMBER: _ClassVar[int]
    consents: _containers.RepeatedCompositeFieldContainer[PeopleConsent]
    face_statement: str
    voice_statement: str
    statement_version: str
    def __init__(self, consents: _Optional[_Iterable[_Union[PeopleConsent, _Mapping]]] = ..., face_statement: _Optional[str] = ..., voice_statement: _Optional[str] = ..., statement_version: _Optional[str] = ...) -> None: ...

class EnrollMyFaceRequest(_message.Message):
    __slots__ = ("workspace_id", "file_ids", "statement_version")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_IDS_FIELD_NUMBER: _ClassVar[int]
    STATEMENT_VERSION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    file_ids: _containers.RepeatedScalarFieldContainer[str]
    statement_version: str
    def __init__(self, workspace_id: _Optional[str] = ..., file_ids: _Optional[_Iterable[str]] = ..., statement_version: _Optional[str] = ...) -> None: ...

class EnrollMyFaceResponse(_message.Message):
    __slots__ = ("consent",)
    CONSENT_FIELD_NUMBER: _ClassVar[int]
    consent: PeopleConsent
    def __init__(self, consent: _Optional[_Union[PeopleConsent, _Mapping]] = ...) -> None: ...

class EnrollMyVoiceRequest(_message.Message):
    __slots__ = ("workspace_id", "file_id", "statement_version")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    STATEMENT_VERSION_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    file_id: str
    statement_version: str
    def __init__(self, workspace_id: _Optional[str] = ..., file_id: _Optional[str] = ..., statement_version: _Optional[str] = ...) -> None: ...

class EnrollMyVoiceResponse(_message.Message):
    __slots__ = ("consent",)
    CONSENT_FIELD_NUMBER: _ClassVar[int]
    consent: PeopleConsent
    def __init__(self, consent: _Optional[_Union[PeopleConsent, _Mapping]] = ...) -> None: ...

class WithdrawConsentRequest(_message.Message):
    __slots__ = ("workspace_id", "kind")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    kind: str
    def __init__(self, workspace_id: _Optional[str] = ..., kind: _Optional[str] = ...) -> None: ...

class WithdrawConsentResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListConsentingPeopleRequest(_message.Message):
    __slots__ = ("workspace_id", "kind")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    kind: str
    def __init__(self, workspace_id: _Optional[str] = ..., kind: _Optional[str] = ...) -> None: ...

class ConsentingPerson(_message.Message):
    __slots__ = ("user_id", "display_name", "avatar_url")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    AVATAR_URL_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    display_name: str
    avatar_url: str
    def __init__(self, user_id: _Optional[str] = ..., display_name: _Optional[str] = ..., avatar_url: _Optional[str] = ...) -> None: ...

class ListConsentingPeopleResponse(_message.Message):
    __slots__ = ("people",)
    PEOPLE_FIELD_NUMBER: _ClassVar[int]
    people: _containers.RepeatedCompositeFieldContainer[ConsentingPerson]
    def __init__(self, people: _Optional[_Iterable[_Union[ConsentingPerson, _Mapping]]] = ...) -> None: ...

class PersonAppearance(_message.Message):
    __slots__ = ("asset_id", "user_id", "display_name", "start_ms", "end_ms", "confidence", "asset_title", "poster_url")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_NAME_FIELD_NUMBER: _ClassVar[int]
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    ASSET_TITLE_FIELD_NUMBER: _ClassVar[int]
    POSTER_URL_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    user_id: str
    display_name: str
    start_ms: int
    end_ms: int
    confidence: float
    asset_title: str
    poster_url: str
    def __init__(self, asset_id: _Optional[str] = ..., user_id: _Optional[str] = ..., display_name: _Optional[str] = ..., start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., confidence: _Optional[float] = ..., asset_title: _Optional[str] = ..., poster_url: _Optional[str] = ...) -> None: ...

class ScanAssetForPeopleRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class ScanAssetForPeopleResponse(_message.Message):
    __slots__ = ("state",)
    STATE_FIELD_NUMBER: _ClassVar[int]
    state: str
    def __init__(self, state: _Optional[str] = ...) -> None: ...

class ListPeopleInAssetRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class ListPeopleInAssetResponse(_message.Message):
    __slots__ = ("scan_state", "scan_error", "appearances")
    SCAN_STATE_FIELD_NUMBER: _ClassVar[int]
    SCAN_ERROR_FIELD_NUMBER: _ClassVar[int]
    APPEARANCES_FIELD_NUMBER: _ClassVar[int]
    scan_state: str
    scan_error: str
    appearances: _containers.RepeatedCompositeFieldContainer[PersonAppearance]
    def __init__(self, scan_state: _Optional[str] = ..., scan_error: _Optional[str] = ..., appearances: _Optional[_Iterable[_Union[PersonAppearance, _Mapping]]] = ...) -> None: ...

class FindPersonRequest(_message.Message):
    __slots__ = ("workspace_id", "user_id", "channel_id", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    user_id: str
    channel_id: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., user_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class FindPersonResponse(_message.Message):
    __slots__ = ("appearances",)
    APPEARANCES_FIELD_NUMBER: _ClassVar[int]
    appearances: _containers.RepeatedCompositeFieldContainer[PersonAppearance]
    def __init__(self, appearances: _Optional[_Iterable[_Union[PersonAppearance, _Mapping]]] = ...) -> None: ...

class Voice(_message.Message):
    __slots__ = ("id", "name", "kind", "language", "gender", "user_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    GENDER_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    kind: str
    language: str
    gender: str
    user_id: str
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., kind: _Optional[str] = ..., language: _Optional[str] = ..., gender: _Optional[str] = ..., user_id: _Optional[str] = ...) -> None: ...

class ListVoicesRequest(_message.Message):
    __slots__ = ("workspace_id",)
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    def __init__(self, workspace_id: _Optional[str] = ...) -> None: ...

class ListVoicesResponse(_message.Message):
    __slots__ = ("voices", "person_voices_unavailable")
    VOICES_FIELD_NUMBER: _ClassVar[int]
    PERSON_VOICES_UNAVAILABLE_FIELD_NUMBER: _ClassVar[int]
    voices: _containers.RepeatedCompositeFieldContainer[Voice]
    person_voices_unavailable: str
    def __init__(self, voices: _Optional[_Iterable[_Union[Voice, _Mapping]]] = ..., person_voices_unavailable: _Optional[str] = ...) -> None: ...

class NarrateRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "text", "voice_id", "title")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    VOICE_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    text: str
    voice_id: str
    title: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., text: _Optional[str] = ..., voice_id: _Optional[str] = ..., title: _Optional[str] = ...) -> None: ...

class NarrateResponse(_message.Message):
    __slots__ = ("asset_id", "duration_ms")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    duration_ms: int
    def __init__(self, asset_id: _Optional[str] = ..., duration_ms: _Optional[int] = ...) -> None: ...

class FixWordsRequest(_message.Message):
    __slots__ = ("asset_id", "start_ms", "end_ms", "text", "speaker_user_id")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    SPEAKER_USER_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    start_ms: int
    end_ms: int
    text: str
    speaker_user_id: str
    def __init__(self, asset_id: _Optional[str] = ..., start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ..., text: _Optional[str] = ..., speaker_user_id: _Optional[str] = ...) -> None: ...

class FixWordsResponse(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...
