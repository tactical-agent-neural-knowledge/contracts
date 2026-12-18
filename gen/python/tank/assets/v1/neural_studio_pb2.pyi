from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.assets.v1 import assets_pb2 as _assets_pb2
from tank.assets.v1 import neural_edit_pb2 as _neural_edit_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class BestFrameRequest(_message.Message):
    __slots__ = ("asset_id", "use_as_thumbnail")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    USE_AS_THUMBNAIL_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    use_as_thumbnail: bool
    def __init__(self, asset_id: _Optional[str] = ..., use_as_thumbnail: bool = ...) -> None: ...

class BestFrameResponse(_message.Message):
    __slots__ = ("at_ms", "reason", "thumbnail_url")
    AT_MS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_URL_FIELD_NUMBER: _ClassVar[int]
    at_ms: int
    reason: str
    thumbnail_url: str
    def __init__(self, at_ms: _Optional[int] = ..., reason: _Optional[str] = ..., thumbnail_url: _Optional[str] = ...) -> None: ...

class DayReelRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "day", "target_seconds", "render")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    DAY_FIELD_NUMBER: _ClassVar[int]
    TARGET_SECONDS_FIELD_NUMBER: _ClassVar[int]
    RENDER_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    day: str
    target_seconds: int
    render: bool
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., day: _Optional[str] = ..., target_seconds: _Optional[int] = ..., render: bool = ...) -> None: ...

class DayReelResponse(_message.Message):
    __slots__ = ("cut", "job")
    CUT_FIELD_NUMBER: _ClassVar[int]
    JOB_FIELD_NUMBER: _ClassVar[int]
    cut: _neural_edit_pb2.NeuralCut
    job: _assets_pb2.RenderJob
    def __init__(self, cut: _Optional[_Union[_neural_edit_pb2.NeuralCut, _Mapping]] = ..., job: _Optional[_Union[_assets_pb2.RenderJob, _Mapping]] = ...) -> None: ...

class PlanFromBriefRequest(_message.Message):
    __slots__ = ("channel_id", "brief")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    BRIEF_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    brief: str
    def __init__(self, channel_id: _Optional[str] = ..., brief: _Optional[str] = ...) -> None: ...

class PlanFromBriefResponse(_message.Message):
    __slots__ = ("shot_list", "script", "questions", "cut_prompt", "target_seconds")
    SHOT_LIST_FIELD_NUMBER: _ClassVar[int]
    SCRIPT_FIELD_NUMBER: _ClassVar[int]
    QUESTIONS_FIELD_NUMBER: _ClassVar[int]
    CUT_PROMPT_FIELD_NUMBER: _ClassVar[int]
    TARGET_SECONDS_FIELD_NUMBER: _ClassVar[int]
    shot_list: _containers.RepeatedScalarFieldContainer[str]
    script: str
    questions: _containers.RepeatedScalarFieldContainer[str]
    cut_prompt: str
    target_seconds: int
    def __init__(self, shot_list: _Optional[_Iterable[str]] = ..., script: _Optional[str] = ..., questions: _Optional[_Iterable[str]] = ..., cut_prompt: _Optional[str] = ..., target_seconds: _Optional[int] = ...) -> None: ...

class AssetRights(_message.Message):
    __slots__ = ("asset_id", "talent_release", "music_licence", "notes", "expires_at")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    TALENT_RELEASE_FIELD_NUMBER: _ClassVar[int]
    MUSIC_LICENCE_FIELD_NUMBER: _ClassVar[int]
    NOTES_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    talent_release: str
    music_licence: str
    notes: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, asset_id: _Optional[str] = ..., talent_release: _Optional[str] = ..., music_licence: _Optional[str] = ..., notes: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class GetRightsRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class GetRightsResponse(_message.Message):
    __slots__ = ("rights",)
    RIGHTS_FIELD_NUMBER: _ClassVar[int]
    rights: AssetRights
    def __init__(self, rights: _Optional[_Union[AssetRights, _Mapping]] = ...) -> None: ...

class SetRightsRequest(_message.Message):
    __slots__ = ("rights",)
    RIGHTS_FIELD_NUMBER: _ClassVar[int]
    rights: AssetRights
    def __init__(self, rights: _Optional[_Union[AssetRights, _Mapping]] = ...) -> None: ...

class SetRightsResponse(_message.Message):
    __slots__ = ("rights",)
    RIGHTS_FIELD_NUMBER: _ClassVar[int]
    rights: AssetRights
    def __init__(self, rights: _Optional[_Union[AssetRights, _Mapping]] = ...) -> None: ...

class RightsAlert(_message.Message):
    __slots__ = ("rights", "title", "expired", "used_in_asset_ids", "review_link_ids", "replacements")
    RIGHTS_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    EXPIRED_FIELD_NUMBER: _ClassVar[int]
    USED_IN_ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    REVIEW_LINK_IDS_FIELD_NUMBER: _ClassVar[int]
    REPLACEMENTS_FIELD_NUMBER: _ClassVar[int]
    rights: AssetRights
    title: str
    expired: bool
    used_in_asset_ids: _containers.RepeatedScalarFieldContainer[str]
    review_link_ids: _containers.RepeatedScalarFieldContainer[str]
    replacements: _containers.RepeatedCompositeFieldContainer[_neural_edit_pb2.CutChoice]
    def __init__(self, rights: _Optional[_Union[AssetRights, _Mapping]] = ..., title: _Optional[str] = ..., expired: bool = ..., used_in_asset_ids: _Optional[_Iterable[str]] = ..., review_link_ids: _Optional[_Iterable[str]] = ..., replacements: _Optional[_Iterable[_Union[_neural_edit_pb2.CutChoice, _Mapping]]] = ...) -> None: ...

class ListRightsAlertsRequest(_message.Message):
    __slots__ = ("channel_id", "within_days")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    WITHIN_DAYS_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    within_days: int
    def __init__(self, channel_id: _Optional[str] = ..., within_days: _Optional[int] = ...) -> None: ...

class ListRightsAlertsResponse(_message.Message):
    __slots__ = ("alerts",)
    ALERTS_FIELD_NUMBER: _ClassVar[int]
    alerts: _containers.RepeatedCompositeFieldContainer[RightsAlert]
    def __init__(self, alerts: _Optional[_Iterable[_Union[RightsAlert, _Mapping]]] = ...) -> None: ...

class TimeMachineRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "place", "to", "clip_ms", "render")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    PLACE_FIELD_NUMBER: _ClassVar[int]
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    CLIP_MS_FIELD_NUMBER: _ClassVar[int]
    RENDER_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    place: str
    to: _timestamp_pb2.Timestamp
    clip_ms: int
    render: bool
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., place: _Optional[str] = ..., to: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., clip_ms: _Optional[int] = ..., render: bool = ..., **kwargs) -> None: ...

class TimeMachineMoment(_message.Message):
    __slots__ = ("choice", "shot_at")
    CHOICE_FIELD_NUMBER: _ClassVar[int]
    SHOT_AT_FIELD_NUMBER: _ClassVar[int]
    choice: _neural_edit_pb2.CutChoice
    shot_at: _timestamp_pb2.Timestamp
    def __init__(self, choice: _Optional[_Union[_neural_edit_pb2.CutChoice, _Mapping]] = ..., shot_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class TimeMachineResponse(_message.Message):
    __slots__ = ("moments", "cut", "job")
    MOMENTS_FIELD_NUMBER: _ClassVar[int]
    CUT_FIELD_NUMBER: _ClassVar[int]
    JOB_FIELD_NUMBER: _ClassVar[int]
    moments: _containers.RepeatedCompositeFieldContainer[TimeMachineMoment]
    cut: _neural_edit_pb2.NeuralCut
    job: _assets_pb2.RenderJob
    def __init__(self, moments: _Optional[_Iterable[_Union[TimeMachineMoment, _Mapping]]] = ..., cut: _Optional[_Union[_neural_edit_pb2.NeuralCut, _Mapping]] = ..., job: _Optional[_Union[_assets_pb2.RenderJob, _Mapping]] = ...) -> None: ...

class LivingCut(_message.Message):
    __slots__ = ("id", "channel_id", "asset_id", "prompt", "target_seconds", "aspect", "paused", "last_recut_at", "versions")
    ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    TARGET_SECONDS_FIELD_NUMBER: _ClassVar[int]
    ASPECT_FIELD_NUMBER: _ClassVar[int]
    PAUSED_FIELD_NUMBER: _ClassVar[int]
    LAST_RECUT_AT_FIELD_NUMBER: _ClassVar[int]
    VERSIONS_FIELD_NUMBER: _ClassVar[int]
    id: str
    channel_id: str
    asset_id: str
    prompt: str
    target_seconds: int
    aspect: str
    paused: bool
    last_recut_at: _timestamp_pb2.Timestamp
    versions: int
    def __init__(self, id: _Optional[str] = ..., channel_id: _Optional[str] = ..., asset_id: _Optional[str] = ..., prompt: _Optional[str] = ..., target_seconds: _Optional[int] = ..., aspect: _Optional[str] = ..., paused: bool = ..., last_recut_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., versions: _Optional[int] = ...) -> None: ...

class SetLivingCutRequest(_message.Message):
    __slots__ = ("living",)
    LIVING_FIELD_NUMBER: _ClassVar[int]
    living: LivingCut
    def __init__(self, living: _Optional[_Union[LivingCut, _Mapping]] = ...) -> None: ...

class SetLivingCutResponse(_message.Message):
    __slots__ = ("living",)
    LIVING_FIELD_NUMBER: _ClassVar[int]
    living: LivingCut
    def __init__(self, living: _Optional[_Union[LivingCut, _Mapping]] = ...) -> None: ...

class ListLivingCutsRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class ListLivingCutsResponse(_message.Message):
    __slots__ = ("living",)
    LIVING_FIELD_NUMBER: _ClassVar[int]
    living: _containers.RepeatedCompositeFieldContainer[LivingCut]
    def __init__(self, living: _Optional[_Iterable[_Union[LivingCut, _Mapping]]] = ...) -> None: ...

class RecutNowRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class RecutNowResponse(_message.Message):
    __slots__ = ("job",)
    JOB_FIELD_NUMBER: _ClassVar[int]
    job: _assets_pb2.RenderJob
    def __init__(self, job: _Optional[_Union[_assets_pb2.RenderJob, _Mapping]] = ...) -> None: ...

class MorningReportItem(_message.Message):
    __slots__ = ("choice", "kind")
    CHOICE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    choice: _neural_edit_pb2.CutChoice
    kind: str
    def __init__(self, choice: _Optional[_Union[_neural_edit_pb2.CutChoice, _Mapping]] = ..., kind: _Optional[str] = ...) -> None: ...

class MorningReport(_message.Message):
    __slots__ = ("channel_id", "since", "new_assets", "best", "unused", "missing", "summary")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SINCE_FIELD_NUMBER: _ClassVar[int]
    NEW_ASSETS_FIELD_NUMBER: _ClassVar[int]
    BEST_FIELD_NUMBER: _ClassVar[int]
    UNUSED_FIELD_NUMBER: _ClassVar[int]
    MISSING_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    since: _timestamp_pb2.Timestamp
    new_assets: int
    best: _containers.RepeatedCompositeFieldContainer[MorningReportItem]
    unused: _containers.RepeatedCompositeFieldContainer[MorningReportItem]
    missing: _containers.RepeatedScalarFieldContainer[str]
    summary: str
    def __init__(self, channel_id: _Optional[str] = ..., since: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., new_assets: _Optional[int] = ..., best: _Optional[_Iterable[_Union[MorningReportItem, _Mapping]]] = ..., unused: _Optional[_Iterable[_Union[MorningReportItem, _Mapping]]] = ..., missing: _Optional[_Iterable[str]] = ..., summary: _Optional[str] = ...) -> None: ...

class MorningReportRequest(_message.Message):
    __slots__ = ("channel_id", "post")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    POST_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    post: bool
    def __init__(self, channel_id: _Optional[str] = ..., post: bool = ...) -> None: ...

class MorningReportResponse(_message.Message):
    __slots__ = ("report",)
    REPORT_FIELD_NUMBER: _ClassVar[int]
    report: MorningReport
    def __init__(self, report: _Optional[_Union[MorningReport, _Mapping]] = ...) -> None: ...

class RiskFlag(_message.Message):
    __slots__ = ("at_ms", "kind", "text")
    AT_MS_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    at_ms: int
    kind: str
    text: str
    def __init__(self, at_ms: _Optional[int] = ..., kind: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class CheckRisksRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class CheckRisksResponse(_message.Message):
    __slots__ = ("flags", "safe_to_share")
    FLAGS_FIELD_NUMBER: _ClassVar[int]
    SAFE_TO_SHARE_FIELD_NUMBER: _ClassVar[int]
    flags: _containers.RepeatedCompositeFieldContainer[RiskFlag]
    safe_to_share: bool
    def __init__(self, flags: _Optional[_Iterable[_Union[RiskFlag, _Mapping]]] = ..., safe_to_share: bool = ...) -> None: ...

class DuplicateGroup(_message.Message):
    __slots__ = ("asset_ids", "keep_asset_id", "reason", "bytes_saved")
    ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    KEEP_ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    BYTES_SAVED_FIELD_NUMBER: _ClassVar[int]
    asset_ids: _containers.RepeatedScalarFieldContainer[str]
    keep_asset_id: str
    reason: str
    bytes_saved: int
    def __init__(self, asset_ids: _Optional[_Iterable[str]] = ..., keep_asset_id: _Optional[str] = ..., reason: _Optional[str] = ..., bytes_saved: _Optional[int] = ...) -> None: ...

class FindDuplicatesRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class FindDuplicatesResponse(_message.Message):
    __slots__ = ("groups",)
    GROUPS_FIELD_NUMBER: _ClassVar[int]
    groups: _containers.RepeatedCompositeFieldContainer[DuplicateGroup]
    def __init__(self, groups: _Optional[_Iterable[_Union[DuplicateGroup, _Mapping]]] = ...) -> None: ...

class AskLibraryRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "question", "collection_name")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_NAME_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    question: str
    collection_name: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., question: _Optional[str] = ..., collection_name: _Optional[str] = ...) -> None: ...

class AskLibraryResponse(_message.Message):
    __slots__ = ("answer", "clips", "collection_id")
    ANSWER_FIELD_NUMBER: _ClassVar[int]
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    COLLECTION_ID_FIELD_NUMBER: _ClassVar[int]
    answer: str
    clips: _containers.RepeatedCompositeFieldContainer[_neural_edit_pb2.CutChoice]
    collection_id: str
    def __init__(self, answer: _Optional[str] = ..., clips: _Optional[_Iterable[_Union[_neural_edit_pb2.CutChoice, _Mapping]]] = ..., collection_id: _Optional[str] = ...) -> None: ...

class ClipUse(_message.Message):
    __slots__ = ("cut_asset_id", "living_cut_id", "title", "reason", "choice")
    CUT_ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    LIVING_CUT_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    CHOICE_FIELD_NUMBER: _ClassVar[int]
    cut_asset_id: str
    living_cut_id: str
    title: str
    reason: str
    choice: _neural_edit_pb2.CutChoice
    def __init__(self, cut_asset_id: _Optional[str] = ..., living_cut_id: _Optional[str] = ..., title: _Optional[str] = ..., reason: _Optional[str] = ..., choice: _Optional[_Union[_neural_edit_pb2.CutChoice, _Mapping]] = ...) -> None: ...

class FindUsesRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class FindUsesResponse(_message.Message):
    __slots__ = ("uses",)
    USES_FIELD_NUMBER: _ClassVar[int]
    uses: _containers.RepeatedCompositeFieldContainer[ClipUse]
    def __init__(self, uses: _Optional[_Iterable[_Union[ClipUse, _Mapping]]] = ...) -> None: ...
