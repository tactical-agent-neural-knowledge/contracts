from tank.assets.v1 import assets_pb2 as _assets_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class CutChoice(_message.Message):
    __slots__ = ("clip", "reason", "text")
    CLIP_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    clip: _assets_pb2.CutClip
    reason: str
    text: str
    def __init__(self, clip: _Optional[_Union[_assets_pb2.CutClip, _Mapping]] = ..., reason: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class NeuralCut(_message.Message):
    __slots__ = ("audience", "title", "choices", "duration_ms")
    AUDIENCE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CHOICES_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    audience: str
    title: str
    choices: _containers.RepeatedCompositeFieldContainer[CutChoice]
    duration_ms: int
    def __init__(self, audience: _Optional[str] = ..., title: _Optional[str] = ..., choices: _Optional[_Iterable[_Union[CutChoice, _Mapping]]] = ..., duration_ms: _Optional[int] = ...) -> None: ...

class EnergyPoint(_message.Message):
    __slots__ = ("at_ms", "energy")
    AT_MS_FIELD_NUMBER: _ClassVar[int]
    ENERGY_FIELD_NUMBER: _ClassVar[int]
    at_ms: int
    energy: float
    def __init__(self, at_ms: _Optional[int] = ..., energy: _Optional[float] = ...) -> None: ...

class RoughCutRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "prompt", "target_seconds", "asset_ids", "style_asset_id", "curve", "audiences")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    TARGET_SECONDS_FIELD_NUMBER: _ClassVar[int]
    ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    STYLE_ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    CURVE_FIELD_NUMBER: _ClassVar[int]
    AUDIENCES_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    prompt: str
    target_seconds: int
    asset_ids: _containers.RepeatedScalarFieldContainer[str]
    style_asset_id: str
    curve: _containers.RepeatedCompositeFieldContainer[EnergyPoint]
    audiences: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., prompt: _Optional[str] = ..., target_seconds: _Optional[int] = ..., asset_ids: _Optional[_Iterable[str]] = ..., style_asset_id: _Optional[str] = ..., curve: _Optional[_Iterable[_Union[EnergyPoint, _Mapping]]] = ..., audiences: _Optional[_Iterable[str]] = ...) -> None: ...

class RoughCutResponse(_message.Message):
    __slots__ = ("cuts",)
    CUTS_FIELD_NUMBER: _ClassVar[int]
    cuts: _containers.RepeatedCompositeFieldContainer[NeuralCut]
    def __init__(self, cuts: _Optional[_Iterable[_Union[NeuralCut, _Mapping]]] = ...) -> None: ...

class SelectsRequest(_message.Message):
    __slots__ = ("asset_id", "count", "brief")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    BRIEF_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    count: int
    brief: str
    def __init__(self, asset_id: _Optional[str] = ..., count: _Optional[int] = ..., brief: _Optional[str] = ...) -> None: ...

class Select(_message.Message):
    __slots__ = ("choice", "kind")
    CHOICE_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    choice: CutChoice
    kind: str
    def __init__(self, choice: _Optional[_Union[CutChoice, _Mapping]] = ..., kind: _Optional[str] = ...) -> None: ...

class SelectsResponse(_message.Message):
    __slots__ = ("selects",)
    SELECTS_FIELD_NUMBER: _ClassVar[int]
    selects: _containers.RepeatedCompositeFieldContainer[Select]
    def __init__(self, selects: _Optional[_Iterable[_Union[Select, _Mapping]]] = ...) -> None: ...

class ReframeRequest(_message.Message):
    __slots__ = ("clips", "aspect")
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    ASPECT_FIELD_NUMBER: _ClassVar[int]
    clips: _containers.RepeatedCompositeFieldContainer[_assets_pb2.CutClip]
    aspect: str
    def __init__(self, clips: _Optional[_Iterable[_Union[_assets_pb2.CutClip, _Mapping]]] = ..., aspect: _Optional[str] = ...) -> None: ...

class ReframeResponse(_message.Message):
    __slots__ = ("clips",)
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    clips: _containers.RepeatedCompositeFieldContainer[_assets_pb2.CutClip]
    def __init__(self, clips: _Optional[_Iterable[_Union[_assets_pb2.CutClip, _Mapping]]] = ...) -> None: ...

class BeatsRequest(_message.Message):
    __slots__ = ("music_asset_id", "clips")
    MUSIC_ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    music_asset_id: str
    clips: _containers.RepeatedCompositeFieldContainer[_assets_pb2.CutClip]
    def __init__(self, music_asset_id: _Optional[str] = ..., clips: _Optional[_Iterable[_Union[_assets_pb2.CutClip, _Mapping]]] = ...) -> None: ...

class BeatsResponse(_message.Message):
    __slots__ = ("beat_ms", "bpm", "clips")
    BEAT_MS_FIELD_NUMBER: _ClassVar[int]
    BPM_FIELD_NUMBER: _ClassVar[int]
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    beat_ms: _containers.RepeatedScalarFieldContainer[int]
    bpm: float
    clips: _containers.RepeatedCompositeFieldContainer[_assets_pb2.CutClip]
    def __init__(self, beat_ms: _Optional[_Iterable[int]] = ..., bpm: _Optional[float] = ..., clips: _Optional[_Iterable[_Union[_assets_pb2.CutClip, _Mapping]]] = ...) -> None: ...

class BRollRequest(_message.Message):
    __slots__ = ("asset_id", "in_ms", "out_ms", "limit")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    IN_MS_FIELD_NUMBER: _ClassVar[int]
    OUT_MS_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    in_ms: int
    out_ms: int
    limit: int
    def __init__(self, asset_id: _Optional[str] = ..., in_ms: _Optional[int] = ..., out_ms: _Optional[int] = ..., limit: _Optional[int] = ...) -> None: ...

class BRollResponse(_message.Message):
    __slots__ = ("said", "choices")
    SAID_FIELD_NUMBER: _ClassVar[int]
    CHOICES_FIELD_NUMBER: _ClassVar[int]
    said: str
    choices: _containers.RepeatedCompositeFieldContainer[CutChoice]
    def __init__(self, said: _Optional[str] = ..., choices: _Optional[_Iterable[_Union[CutChoice, _Mapping]]] = ...) -> None: ...

class StoryCheckRequest(_message.Message):
    __slots__ = ("clips",)
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    clips: _containers.RepeatedCompositeFieldContainer[_assets_pb2.CutClip]
    def __init__(self, clips: _Optional[_Iterable[_Union[_assets_pb2.CutClip, _Mapping]]] = ...) -> None: ...

class StoryNote(_message.Message):
    __slots__ = ("at_ms", "text")
    AT_MS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    at_ms: int
    text: str
    def __init__(self, at_ms: _Optional[int] = ..., text: _Optional[str] = ...) -> None: ...

class StoryCheckResponse(_message.Message):
    __slots__ = ("notes", "hook_ms")
    NOTES_FIELD_NUMBER: _ClassVar[int]
    HOOK_MS_FIELD_NUMBER: _ClassVar[int]
    notes: _containers.RepeatedCompositeFieldContainer[StoryNote]
    hook_ms: int
    def __init__(self, notes: _Optional[_Iterable[_Union[StoryNote, _Mapping]]] = ..., hook_ms: _Optional[int] = ...) -> None: ...

class EditCutRequest(_message.Message):
    __slots__ = ("clips", "instruction")
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    INSTRUCTION_FIELD_NUMBER: _ClassVar[int]
    clips: _containers.RepeatedCompositeFieldContainer[_assets_pb2.CutClip]
    instruction: str
    def __init__(self, clips: _Optional[_Iterable[_Union[_assets_pb2.CutClip, _Mapping]]] = ..., instruction: _Optional[str] = ...) -> None: ...

class EditCutResponse(_message.Message):
    __slots__ = ("clips", "summary")
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    clips: _containers.RepeatedCompositeFieldContainer[_assets_pb2.CutClip]
    summary: str
    def __init__(self, clips: _Optional[_Iterable[_Union[_assets_pb2.CutClip, _Mapping]]] = ..., summary: _Optional[str] = ...) -> None: ...

class ExplainCutRequest(_message.Message):
    __slots__ = ("clips", "index", "question")
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    INDEX_FIELD_NUMBER: _ClassVar[int]
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    clips: _containers.RepeatedCompositeFieldContainer[_assets_pb2.CutClip]
    index: int
    question: str
    def __init__(self, clips: _Optional[_Iterable[_Union[_assets_pb2.CutClip, _Mapping]]] = ..., index: _Optional[int] = ..., question: _Optional[str] = ...) -> None: ...

class ExplainCutResponse(_message.Message):
    __slots__ = ("answer", "alternatives")
    ANSWER_FIELD_NUMBER: _ClassVar[int]
    ALTERNATIVES_FIELD_NUMBER: _ClassVar[int]
    answer: str
    alternatives: _containers.RepeatedCompositeFieldContainer[CutChoice]
    def __init__(self, answer: _Optional[str] = ..., alternatives: _Optional[_Iterable[_Union[CutChoice, _Mapping]]] = ...) -> None: ...

class TitleLabRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class ThumbnailPick(_message.Message):
    __slots__ = ("at_ms", "text", "reason")
    AT_MS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    at_ms: int
    text: str
    reason: str
    def __init__(self, at_ms: _Optional[int] = ..., text: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class TitleLabResponse(_message.Message):
    __slots__ = ("titles", "thumbnails")
    TITLES_FIELD_NUMBER: _ClassVar[int]
    THUMBNAILS_FIELD_NUMBER: _ClassVar[int]
    titles: _containers.RepeatedScalarFieldContainer[str]
    thumbnails: _containers.RepeatedCompositeFieldContainer[ThumbnailPick]
    def __init__(self, titles: _Optional[_Iterable[str]] = ..., thumbnails: _Optional[_Iterable[_Union[ThumbnailPick, _Mapping]]] = ...) -> None: ...

class ChaptersRequest(_message.Message):
    __slots__ = ("asset_id",)
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    def __init__(self, asset_id: _Optional[str] = ...) -> None: ...

class Chapter(_message.Message):
    __slots__ = ("start_ms", "title")
    START_MS_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    start_ms: int
    title: str
    def __init__(self, start_ms: _Optional[int] = ..., title: _Optional[str] = ...) -> None: ...

class ChaptersResponse(_message.Message):
    __slots__ = ("chapters", "text")
    CHAPTERS_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    chapters: _containers.RepeatedCompositeFieldContainer[Chapter]
    text: str
    def __init__(self, chapters: _Optional[_Iterable[_Union[Chapter, _Mapping]]] = ..., text: _Optional[str] = ...) -> None: ...

class TimeRange(_message.Message):
    __slots__ = ("start_ms", "end_ms")
    START_MS_FIELD_NUMBER: _ClassVar[int]
    END_MS_FIELD_NUMBER: _ClassVar[int]
    start_ms: int
    end_ms: int
    def __init__(self, start_ms: _Optional[int] = ..., end_ms: _Optional[int] = ...) -> None: ...

class CutFromTranscriptRequest(_message.Message):
    __slots__ = ("asset_id", "removed")
    ASSET_ID_FIELD_NUMBER: _ClassVar[int]
    REMOVED_FIELD_NUMBER: _ClassVar[int]
    asset_id: str
    removed: _containers.RepeatedCompositeFieldContainer[TimeRange]
    def __init__(self, asset_id: _Optional[str] = ..., removed: _Optional[_Iterable[_Union[TimeRange, _Mapping]]] = ...) -> None: ...

class CutFromTranscriptResponse(_message.Message):
    __slots__ = ("clips",)
    CLIPS_FIELD_NUMBER: _ClassVar[int]
    clips: _containers.RepeatedCompositeFieldContainer[_assets_pb2.CutClip]
    def __init__(self, clips: _Optional[_Iterable[_Union[_assets_pb2.CutClip, _Mapping]]] = ...) -> None: ...

class TasteNote(_message.Message):
    __slots__ = ("text", "evidence")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    EVIDENCE_FIELD_NUMBER: _ClassVar[int]
    text: str
    evidence: int
    def __init__(self, text: _Optional[str] = ..., evidence: _Optional[int] = ...) -> None: ...

class GetTasteRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class GetTasteResponse(_message.Message):
    __slots__ = ("notes",)
    NOTES_FIELD_NUMBER: _ClassVar[int]
    notes: _containers.RepeatedCompositeFieldContainer[TasteNote]
    def __init__(self, notes: _Optional[_Iterable[_Union[TasteNote, _Mapping]]] = ...) -> None: ...

class OrderCutRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "prompt", "target_seconds", "aspect")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    PROMPT_FIELD_NUMBER: _ClassVar[int]
    TARGET_SECONDS_FIELD_NUMBER: _ClassVar[int]
    ASPECT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    prompt: str
    target_seconds: int
    aspect: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., prompt: _Optional[str] = ..., target_seconds: _Optional[int] = ..., aspect: _Optional[str] = ...) -> None: ...

class OrderCutResponse(_message.Message):
    __slots__ = ("cut", "job")
    CUT_FIELD_NUMBER: _ClassVar[int]
    JOB_FIELD_NUMBER: _ClassVar[int]
    cut: NeuralCut
    job: _assets_pb2.RenderJob
    def __init__(self, cut: _Optional[_Union[NeuralCut, _Mapping]] = ..., job: _Optional[_Union[_assets_pb2.RenderJob, _Mapping]] = ...) -> None: ...

class RepurposeRequest(_message.Message):
    __slots__ = ("asset_ids",)
    ASSET_IDS_FIELD_NUMBER: _ClassVar[int]
    asset_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, asset_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class RepurposeResponse(_message.Message):
    __slots__ = ("quotes", "blog_post", "social_posts", "stills", "press_kit")
    QUOTES_FIELD_NUMBER: _ClassVar[int]
    BLOG_POST_FIELD_NUMBER: _ClassVar[int]
    SOCIAL_POSTS_FIELD_NUMBER: _ClassVar[int]
    STILLS_FIELD_NUMBER: _ClassVar[int]
    PRESS_KIT_FIELD_NUMBER: _ClassVar[int]
    quotes: _containers.RepeatedCompositeFieldContainer[CutChoice]
    blog_post: str
    social_posts: _containers.RepeatedScalarFieldContainer[str]
    stills: _containers.RepeatedCompositeFieldContainer[ThumbnailPick]
    press_kit: str
    def __init__(self, quotes: _Optional[_Iterable[_Union[CutChoice, _Mapping]]] = ..., blog_post: _Optional[str] = ..., social_posts: _Optional[_Iterable[str]] = ..., stills: _Optional[_Iterable[_Union[ThumbnailPick, _Mapping]]] = ..., press_kit: _Optional[str] = ...) -> None: ...
