from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.access.v1 import access_pb2 as _access_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class BlockKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    BLOCK_KIND_UNSPECIFIED: _ClassVar[BlockKind]
    BLOCK_KIND_HEADING: _ClassVar[BlockKind]
    BLOCK_KIND_TEXT: _ClassVar[BlockKind]
    BLOCK_KIND_BULLET: _ClassVar[BlockKind]
    BLOCK_KIND_NUMBER: _ClassVar[BlockKind]
    BLOCK_KIND_QUOTE: _ClassVar[BlockKind]
    BLOCK_KIND_CODE: _ClassVar[BlockKind]
    BLOCK_KIND_DIVIDER: _ClassVar[BlockKind]
    BLOCK_KIND_TODO: _ClassVar[BlockKind]
    BLOCK_KIND_DECISION: _ClassVar[BlockKind]
    BLOCK_KIND_LIVE: _ClassVar[BlockKind]
    BLOCK_KIND_MESSAGE: _ClassVar[BlockKind]
    BLOCK_KIND_IMAGE: _ClassVar[BlockKind]
    BLOCK_KIND_TABLE: _ClassVar[BlockKind]
    BLOCK_KIND_TASK: _ClassVar[BlockKind]

class TaskProposalStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    TASK_PROPOSAL_STATUS_UNSPECIFIED: _ClassVar[TaskProposalStatus]
    TASK_PROPOSAL_STATUS_PROPOSED: _ClassVar[TaskProposalStatus]
    TASK_PROPOSAL_STATUS_APPROVED: _ClassVar[TaskProposalStatus]
    TASK_PROPOSAL_STATUS_DECLINED: _ClassVar[TaskProposalStatus]
    TASK_PROPOSAL_STATUS_CREATED: _ClassVar[TaskProposalStatus]
BLOCK_KIND_UNSPECIFIED: BlockKind
BLOCK_KIND_HEADING: BlockKind
BLOCK_KIND_TEXT: BlockKind
BLOCK_KIND_BULLET: BlockKind
BLOCK_KIND_NUMBER: BlockKind
BLOCK_KIND_QUOTE: BlockKind
BLOCK_KIND_CODE: BlockKind
BLOCK_KIND_DIVIDER: BlockKind
BLOCK_KIND_TODO: BlockKind
BLOCK_KIND_DECISION: BlockKind
BLOCK_KIND_LIVE: BlockKind
BLOCK_KIND_MESSAGE: BlockKind
BLOCK_KIND_IMAGE: BlockKind
BLOCK_KIND_TABLE: BlockKind
BLOCK_KIND_TASK: BlockKind
TASK_PROPOSAL_STATUS_UNSPECIFIED: TaskProposalStatus
TASK_PROPOSAL_STATUS_PROPOSED: TaskProposalStatus
TASK_PROPOSAL_STATUS_APPROVED: TaskProposalStatus
TASK_PROPOSAL_STATUS_DECLINED: TaskProposalStatus
TASK_PROPOSAL_STATUS_CREATED: TaskProposalStatus

class TaskProposal(_message.Message):
    __slots__ = ("candidate_id", "title", "detail", "source_quote", "status", "decider_user_ids", "approved_by", "declined_by", "task_id")
    CANDIDATE_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    SOURCE_QUOTE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DECIDER_USER_IDS_FIELD_NUMBER: _ClassVar[int]
    APPROVED_BY_FIELD_NUMBER: _ClassVar[int]
    DECLINED_BY_FIELD_NUMBER: _ClassVar[int]
    TASK_ID_FIELD_NUMBER: _ClassVar[int]
    candidate_id: str
    title: str
    detail: str
    source_quote: str
    status: TaskProposalStatus
    decider_user_ids: _containers.RepeatedScalarFieldContainer[str]
    approved_by: _containers.RepeatedScalarFieldContainer[str]
    declined_by: _containers.RepeatedScalarFieldContainer[str]
    task_id: str
    def __init__(self, candidate_id: _Optional[str] = ..., title: _Optional[str] = ..., detail: _Optional[str] = ..., source_quote: _Optional[str] = ..., status: _Optional[_Union[TaskProposalStatus, str]] = ..., decider_user_ids: _Optional[_Iterable[str]] = ..., approved_by: _Optional[_Iterable[str]] = ..., declined_by: _Optional[_Iterable[str]] = ..., task_id: _Optional[str] = ...) -> None: ...

class TableRow(_message.Message):
    __slots__ = ("cells",)
    CELLS_FIELD_NUMBER: _ClassVar[int]
    cells: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, cells: _Optional[_Iterable[str]] = ...) -> None: ...

class Table(_message.Message):
    __slots__ = ("headers", "rows")
    HEADERS_FIELD_NUMBER: _ClassVar[int]
    ROWS_FIELD_NUMBER: _ClassVar[int]
    headers: _containers.RepeatedScalarFieldContainer[str]
    rows: _containers.RepeatedCompositeFieldContainer[TableRow]
    def __init__(self, headers: _Optional[_Iterable[str]] = ..., rows: _Optional[_Iterable[_Union[TableRow, _Mapping]]] = ...) -> None: ...

class Decision(_message.Message):
    __slots__ = ("what", "decided_by", "decided_at", "because", "supersedes_block_id", "thread_root_id", "needs_revisiting", "revisit_note")
    WHAT_FIELD_NUMBER: _ClassVar[int]
    DECIDED_BY_FIELD_NUMBER: _ClassVar[int]
    DECIDED_AT_FIELD_NUMBER: _ClassVar[int]
    BECAUSE_FIELD_NUMBER: _ClassVar[int]
    SUPERSEDES_BLOCK_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    NEEDS_REVISITING_FIELD_NUMBER: _ClassVar[int]
    REVISIT_NOTE_FIELD_NUMBER: _ClassVar[int]
    what: str
    decided_by: _containers.RepeatedScalarFieldContainer[str]
    decided_at: _timestamp_pb2.Timestamp
    because: str
    supersedes_block_id: str
    thread_root_id: str
    needs_revisiting: bool
    revisit_note: str
    def __init__(self, what: _Optional[str] = ..., decided_by: _Optional[_Iterable[str]] = ..., decided_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., because: _Optional[str] = ..., supersedes_block_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., needs_revisiting: bool = ..., revisit_note: _Optional[str] = ...) -> None: ...

class Live(_message.Message):
    __slots__ = ("kind", "ref", "label", "value", "detail", "as_of", "error")
    KIND_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    DETAIL_FIELD_NUMBER: _ClassVar[int]
    AS_OF_FIELD_NUMBER: _ClassVar[int]
    ERROR_FIELD_NUMBER: _ClassVar[int]
    kind: str
    ref: str
    label: str
    value: str
    detail: str
    as_of: _timestamp_pb2.Timestamp
    error: str
    def __init__(self, kind: _Optional[str] = ..., ref: _Optional[str] = ..., label: _Optional[str] = ..., value: _Optional[str] = ..., detail: _Optional[str] = ..., as_of: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., error: _Optional[str] = ...) -> None: ...

class Block(_message.Message):
    __slots__ = ("id", "kind", "text", "depth", "checked", "lang", "decision", "live", "message_id", "file_id", "table", "file_url", "rev", "mentions", "task")
    ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    DEPTH_FIELD_NUMBER: _ClassVar[int]
    CHECKED_FIELD_NUMBER: _ClassVar[int]
    LANG_FIELD_NUMBER: _ClassVar[int]
    DECISION_FIELD_NUMBER: _ClassVar[int]
    LIVE_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    TABLE_FIELD_NUMBER: _ClassVar[int]
    FILE_URL_FIELD_NUMBER: _ClassVar[int]
    REV_FIELD_NUMBER: _ClassVar[int]
    MENTIONS_FIELD_NUMBER: _ClassVar[int]
    TASK_FIELD_NUMBER: _ClassVar[int]
    id: str
    kind: BlockKind
    text: str
    depth: int
    checked: bool
    lang: str
    decision: Decision
    live: Live
    message_id: str
    file_id: str
    table: Table
    file_url: str
    rev: int
    mentions: _containers.RepeatedCompositeFieldContainer[BlockMention]
    task: TaskProposal
    def __init__(self, id: _Optional[str] = ..., kind: _Optional[_Union[BlockKind, str]] = ..., text: _Optional[str] = ..., depth: _Optional[int] = ..., checked: bool = ..., lang: _Optional[str] = ..., decision: _Optional[_Union[Decision, _Mapping]] = ..., live: _Optional[_Union[Live, _Mapping]] = ..., message_id: _Optional[str] = ..., file_id: _Optional[str] = ..., table: _Optional[_Union[Table, _Mapping]] = ..., file_url: _Optional[str] = ..., rev: _Optional[int] = ..., mentions: _Optional[_Iterable[_Union[BlockMention, _Mapping]]] = ..., task: _Optional[_Union[TaskProposal, _Mapping]] = ...) -> None: ...

class BlockMention(_message.Message):
    __slots__ = ("user_id", "label")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    label: str
    def __init__(self, user_id: _Optional[str] = ..., label: _Optional[str] = ...) -> None: ...

class Source(_message.Message):
    __slots__ = ("kind", "ref", "label", "seen_at", "changed", "changed_note")
    KIND_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    SEEN_AT_FIELD_NUMBER: _ClassVar[int]
    CHANGED_FIELD_NUMBER: _ClassVar[int]
    CHANGED_NOTE_FIELD_NUMBER: _ClassVar[int]
    kind: str
    ref: str
    label: str
    seen_at: _timestamp_pb2.Timestamp
    changed: bool
    changed_note: str
    def __init__(self, kind: _Optional[str] = ..., ref: _Optional[str] = ..., label: _Optional[str] = ..., seen_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., changed: bool = ..., changed_note: _Optional[str] = ...) -> None: ...

class Canvas(_message.Message):
    __slots__ = ("id", "workspace_id", "channel_id", "title", "icon", "blocks", "sources", "staleness", "staleness_note", "created_by", "created_at", "updated_by", "updated_at", "version", "written_by_agent", "summary", "parent_id", "children", "my_role")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    BLOCKS_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    STALENESS_FIELD_NUMBER: _ClassVar[int]
    STALENESS_NOTE_FIELD_NUMBER: _ClassVar[int]
    CREATED_BY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_BY_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    WRITTEN_BY_AGENT_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    CHILDREN_FIELD_NUMBER: _ClassVar[int]
    MY_ROLE_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    channel_id: str
    title: str
    icon: str
    blocks: _containers.RepeatedCompositeFieldContainer[Block]
    sources: _containers.RepeatedCompositeFieldContainer[Source]
    staleness: int
    staleness_note: str
    created_by: str
    created_at: _timestamp_pb2.Timestamp
    updated_by: str
    updated_at: _timestamp_pb2.Timestamp
    version: int
    written_by_agent: bool
    summary: str
    parent_id: str
    children: _containers.RepeatedCompositeFieldContainer[CanvasSummary]
    my_role: _access_pb2.Role
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., blocks: _Optional[_Iterable[_Union[Block, _Mapping]]] = ..., sources: _Optional[_Iterable[_Union[Source, _Mapping]]] = ..., staleness: _Optional[int] = ..., staleness_note: _Optional[str] = ..., created_by: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_by: _Optional[str] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., version: _Optional[int] = ..., written_by_agent: bool = ..., summary: _Optional[str] = ..., parent_id: _Optional[str] = ..., children: _Optional[_Iterable[_Union[CanvasSummary, _Mapping]]] = ..., my_role: _Optional[_Union[_access_pb2.Role, str]] = ...) -> None: ...

class CanvasSummary(_message.Message):
    __slots__ = ("id", "title", "icon", "channel_id", "summary", "staleness", "staleness_note", "updated_at", "updated_by", "written_by_agent", "decisions", "parent_id", "child_count", "my_role")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    STALENESS_FIELD_NUMBER: _ClassVar[int]
    STALENESS_NOTE_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_BY_FIELD_NUMBER: _ClassVar[int]
    WRITTEN_BY_AGENT_FIELD_NUMBER: _ClassVar[int]
    DECISIONS_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    CHILD_COUNT_FIELD_NUMBER: _ClassVar[int]
    MY_ROLE_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    icon: str
    channel_id: str
    summary: str
    staleness: int
    staleness_note: str
    updated_at: _timestamp_pb2.Timestamp
    updated_by: str
    written_by_agent: bool
    decisions: int
    parent_id: str
    child_count: int
    my_role: _access_pb2.Role
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., channel_id: _Optional[str] = ..., summary: _Optional[str] = ..., staleness: _Optional[int] = ..., staleness_note: _Optional[str] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_by: _Optional[str] = ..., written_by_agent: bool = ..., decisions: _Optional[int] = ..., parent_id: _Optional[str] = ..., child_count: _Optional[int] = ..., my_role: _Optional[_Union[_access_pb2.Role, str]] = ...) -> None: ...

class ListCanvasesRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "stale_only", "parent_id", "top_level")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    STALE_ONLY_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    TOP_LEVEL_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    stale_only: bool
    parent_id: str
    top_level: bool
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., stale_only: bool = ..., parent_id: _Optional[str] = ..., top_level: bool = ...) -> None: ...

class ListCanvasesResponse(_message.Message):
    __slots__ = ("canvases",)
    CANVASES_FIELD_NUMBER: _ClassVar[int]
    canvases: _containers.RepeatedCompositeFieldContainer[CanvasSummary]
    def __init__(self, canvases: _Optional[_Iterable[_Union[CanvasSummary, _Mapping]]] = ...) -> None: ...

class GetCanvasRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class GetCanvasResponse(_message.Message):
    __slots__ = ("canvas",)
    CANVAS_FIELD_NUMBER: _ClassVar[int]
    canvas: Canvas
    def __init__(self, canvas: _Optional[_Union[Canvas, _Mapping]] = ...) -> None: ...

class CreateCanvasFromFileRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "file_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    file_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., file_id: _Optional[str] = ...) -> None: ...

class CreateCanvasFromFileResponse(_message.Message):
    __slots__ = ("canvas",)
    CANVAS_FIELD_NUMBER: _ClassVar[int]
    canvas: Canvas
    def __init__(self, canvas: _Optional[_Union[Canvas, _Mapping]] = ...) -> None: ...

class CreateCanvasRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id", "title", "icon", "blocks", "sources", "parent_id", "template", "invites", "markdown")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    BLOCKS_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    PARENT_ID_FIELD_NUMBER: _ClassVar[int]
    TEMPLATE_FIELD_NUMBER: _ClassVar[int]
    INVITES_FIELD_NUMBER: _ClassVar[int]
    MARKDOWN_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    title: str
    icon: str
    blocks: _containers.RepeatedCompositeFieldContainer[Block]
    sources: _containers.RepeatedCompositeFieldContainer[Source]
    parent_id: str
    template: str
    invites: _containers.RepeatedCompositeFieldContainer[_access_pb2.Invite]
    markdown: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., blocks: _Optional[_Iterable[_Union[Block, _Mapping]]] = ..., sources: _Optional[_Iterable[_Union[Source, _Mapping]]] = ..., parent_id: _Optional[str] = ..., template: _Optional[str] = ..., invites: _Optional[_Iterable[_Union[_access_pb2.Invite, _Mapping]]] = ..., markdown: _Optional[str] = ...) -> None: ...

class CreateCanvasResponse(_message.Message):
    __slots__ = ("canvas",)
    CANVAS_FIELD_NUMBER: _ClassVar[int]
    canvas: Canvas
    def __init__(self, canvas: _Optional[_Union[Canvas, _Mapping]] = ...) -> None: ...

class UpdateCanvasRequest(_message.Message):
    __slots__ = ("workspace_id", "id", "title", "icon", "blocks", "set_blocks", "sources", "set_sources", "base_version", "channel_id", "set_channel")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    BLOCKS_FIELD_NUMBER: _ClassVar[int]
    SET_BLOCKS_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    SET_SOURCES_FIELD_NUMBER: _ClassVar[int]
    BASE_VERSION_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SET_CHANNEL_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    title: str
    icon: str
    blocks: _containers.RepeatedCompositeFieldContainer[Block]
    set_blocks: bool
    sources: _containers.RepeatedCompositeFieldContainer[Source]
    set_sources: bool
    base_version: int
    channel_id: str
    set_channel: bool
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., blocks: _Optional[_Iterable[_Union[Block, _Mapping]]] = ..., set_blocks: bool = ..., sources: _Optional[_Iterable[_Union[Source, _Mapping]]] = ..., set_sources: bool = ..., base_version: _Optional[int] = ..., channel_id: _Optional[str] = ..., set_channel: bool = ...) -> None: ...

class UpdateCanvasResponse(_message.Message):
    __slots__ = ("canvas", "mentions")
    CANVAS_FIELD_NUMBER: _ClassVar[int]
    MENTIONS_FIELD_NUMBER: _ClassVar[int]
    canvas: Canvas
    mentions: MentionOutcome
    def __init__(self, canvas: _Optional[_Union[Canvas, _Mapping]] = ..., mentions: _Optional[_Union[MentionOutcome, _Mapping]] = ...) -> None: ...

class WriteMarkdownRequest(_message.Message):
    __slots__ = ("workspace_id", "canvas_id", "markdown", "after_block_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    MARKDOWN_FIELD_NUMBER: _ClassVar[int]
    AFTER_BLOCK_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    canvas_id: str
    markdown: str
    after_block_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., canvas_id: _Optional[str] = ..., markdown: _Optional[str] = ..., after_block_id: _Optional[str] = ...) -> None: ...

class WriteMarkdownResponse(_message.Message):
    __slots__ = ("canvas", "written")
    CANVAS_FIELD_NUMBER: _ClassVar[int]
    WRITTEN_FIELD_NUMBER: _ClassVar[int]
    canvas: Canvas
    written: int
    def __init__(self, canvas: _Optional[_Union[Canvas, _Mapping]] = ..., written: _Optional[int] = ...) -> None: ...

class MentionOutcome(_message.Message):
    __slots__ = ("cannot_open", "asked_in_channel_id", "ask_needs_tread")
    CANNOT_OPEN_FIELD_NUMBER: _ClassVar[int]
    ASKED_IN_CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    ASK_NEEDS_TREAD_FIELD_NUMBER: _ClassVar[int]
    cannot_open: _containers.RepeatedCompositeFieldContainer[BlockMention]
    asked_in_channel_id: str
    ask_needs_tread: bool
    def __init__(self, cannot_open: _Optional[_Iterable[_Union[BlockMention, _Mapping]]] = ..., asked_in_channel_id: _Optional[str] = ..., ask_needs_tread: bool = ...) -> None: ...

class DeleteCanvasRequest(_message.Message):
    __slots__ = ("workspace_id", "id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    id: str
    def __init__(self, workspace_id: _Optional[str] = ..., id: _Optional[str] = ...) -> None: ...

class DeleteCanvasResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class UpdateBlockRequest(_message.Message):
    __slots__ = ("workspace_id", "canvas_id", "block", "delete", "after_block_id", "base_rev")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    BLOCK_FIELD_NUMBER: _ClassVar[int]
    DELETE_FIELD_NUMBER: _ClassVar[int]
    AFTER_BLOCK_ID_FIELD_NUMBER: _ClassVar[int]
    BASE_REV_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    canvas_id: str
    block: Block
    delete: bool
    after_block_id: str
    base_rev: int
    def __init__(self, workspace_id: _Optional[str] = ..., canvas_id: _Optional[str] = ..., block: _Optional[_Union[Block, _Mapping]] = ..., delete: bool = ..., after_block_id: _Optional[str] = ..., base_rev: _Optional[int] = ...) -> None: ...

class UpdateBlockResponse(_message.Message):
    __slots__ = ("canvas", "conflict", "theirs", "conflict_note", "mentions")
    CANVAS_FIELD_NUMBER: _ClassVar[int]
    CONFLICT_FIELD_NUMBER: _ClassVar[int]
    THEIRS_FIELD_NUMBER: _ClassVar[int]
    CONFLICT_NOTE_FIELD_NUMBER: _ClassVar[int]
    MENTIONS_FIELD_NUMBER: _ClassVar[int]
    canvas: Canvas
    conflict: bool
    theirs: Block
    conflict_note: str
    mentions: MentionOutcome
    def __init__(self, canvas: _Optional[_Union[Canvas, _Mapping]] = ..., conflict: bool = ..., theirs: _Optional[_Union[Block, _Mapping]] = ..., conflict_note: _Optional[str] = ..., mentions: _Optional[_Union[MentionOutcome, _Mapping]] = ...) -> None: ...

class DecisionRecord(_message.Message):
    __slots__ = ("block_id", "canvas_id", "canvas_title", "canvas_icon", "what", "decided_by", "decided_at", "because", "supersedes_block_id", "thread_root_id", "needs_revisiting", "revisit_note", "superseded", "superseded_by_block_id", "superseded_by_what", "superseded_at")
    BLOCK_ID_FIELD_NUMBER: _ClassVar[int]
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    CANVAS_TITLE_FIELD_NUMBER: _ClassVar[int]
    CANVAS_ICON_FIELD_NUMBER: _ClassVar[int]
    WHAT_FIELD_NUMBER: _ClassVar[int]
    DECIDED_BY_FIELD_NUMBER: _ClassVar[int]
    DECIDED_AT_FIELD_NUMBER: _ClassVar[int]
    BECAUSE_FIELD_NUMBER: _ClassVar[int]
    SUPERSEDES_BLOCK_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    NEEDS_REVISITING_FIELD_NUMBER: _ClassVar[int]
    REVISIT_NOTE_FIELD_NUMBER: _ClassVar[int]
    SUPERSEDED_FIELD_NUMBER: _ClassVar[int]
    SUPERSEDED_BY_BLOCK_ID_FIELD_NUMBER: _ClassVar[int]
    SUPERSEDED_BY_WHAT_FIELD_NUMBER: _ClassVar[int]
    SUPERSEDED_AT_FIELD_NUMBER: _ClassVar[int]
    block_id: str
    canvas_id: str
    canvas_title: str
    canvas_icon: str
    what: str
    decided_by: _containers.RepeatedScalarFieldContainer[str]
    decided_at: _timestamp_pb2.Timestamp
    because: str
    supersedes_block_id: str
    thread_root_id: str
    needs_revisiting: bool
    revisit_note: str
    superseded: bool
    superseded_by_block_id: str
    superseded_by_what: str
    superseded_at: _timestamp_pb2.Timestamp
    def __init__(self, block_id: _Optional[str] = ..., canvas_id: _Optional[str] = ..., canvas_title: _Optional[str] = ..., canvas_icon: _Optional[str] = ..., what: _Optional[str] = ..., decided_by: _Optional[_Iterable[str]] = ..., decided_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., because: _Optional[str] = ..., supersedes_block_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., needs_revisiting: bool = ..., revisit_note: _Optional[str] = ..., superseded: bool = ..., superseded_by_block_id: _Optional[str] = ..., superseded_by_what: _Optional[str] = ..., superseded_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListDecisionsRequest(_message.Message):
    __slots__ = ("workspace_id", "query", "include_superseded", "canvas_id", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    INCLUDE_SUPERSEDED_FIELD_NUMBER: _ClassVar[int]
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    query: str
    include_superseded: bool
    canvas_id: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., query: _Optional[str] = ..., include_superseded: bool = ..., canvas_id: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListDecisionsResponse(_message.Message):
    __slots__ = ("decisions",)
    DECISIONS_FIELD_NUMBER: _ClassVar[int]
    decisions: _containers.RepeatedCompositeFieldContainer[DecisionRecord]
    def __init__(self, decisions: _Optional[_Iterable[_Union[DecisionRecord, _Mapping]]] = ...) -> None: ...

class Template(_message.Message):
    __slots__ = ("name", "title", "icon", "about")
    NAME_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    ABOUT_FIELD_NUMBER: _ClassVar[int]
    name: str
    title: str
    icon: str
    about: str
    def __init__(self, name: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., about: _Optional[str] = ...) -> None: ...

class ListTemplatesRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListTemplatesResponse(_message.Message):
    __slots__ = ("templates",)
    TEMPLATES_FIELD_NUMBER: _ClassVar[int]
    templates: _containers.RepeatedCompositeFieldContainer[Template]
    def __init__(self, templates: _Optional[_Iterable[_Union[Template, _Mapping]]] = ...) -> None: ...

class WriteFromThreadRequest(_message.Message):
    __slots__ = ("workspace_id", "thread_root_id", "title")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    thread_root_id: str
    title: str
    def __init__(self, workspace_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., title: _Optional[str] = ...) -> None: ...

class WriteFromThreadResponse(_message.Message):
    __slots__ = ("canvas",)
    CANVAS_FIELD_NUMBER: _ClassVar[int]
    canvas: Canvas
    def __init__(self, canvas: _Optional[_Union[Canvas, _Mapping]] = ...) -> None: ...

class AskRequest(_message.Message):
    __slots__ = ("workspace_id", "question", "limit")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    QUESTION_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    question: str
    limit: int
    def __init__(self, workspace_id: _Optional[str] = ..., question: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class Answer(_message.Message):
    __slots__ = ("canvas_id", "title", "icon", "passage", "block_id", "score", "matched")
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ICON_FIELD_NUMBER: _ClassVar[int]
    PASSAGE_FIELD_NUMBER: _ClassVar[int]
    BLOCK_ID_FIELD_NUMBER: _ClassVar[int]
    SCORE_FIELD_NUMBER: _ClassVar[int]
    MATCHED_FIELD_NUMBER: _ClassVar[int]
    canvas_id: str
    title: str
    icon: str
    passage: str
    block_id: str
    score: float
    matched: str
    def __init__(self, canvas_id: _Optional[str] = ..., title: _Optional[str] = ..., icon: _Optional[str] = ..., passage: _Optional[str] = ..., block_id: _Optional[str] = ..., score: _Optional[float] = ..., matched: _Optional[str] = ...) -> None: ...

class AskResponse(_message.Message):
    __slots__ = ("answers", "summary", "semantic")
    ANSWERS_FIELD_NUMBER: _ClassVar[int]
    SUMMARY_FIELD_NUMBER: _ClassVar[int]
    SEMANTIC_FIELD_NUMBER: _ClassVar[int]
    answers: _containers.RepeatedCompositeFieldContainer[Answer]
    summary: str
    semantic: bool
    def __init__(self, answers: _Optional[_Iterable[_Union[Answer, _Mapping]]] = ..., summary: _Optional[str] = ..., semantic: bool = ...) -> None: ...

class ListCanvasAccessRequest(_message.Message):
    __slots__ = ("workspace_id", "canvas_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    canvas_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., canvas_id: _Optional[str] = ...) -> None: ...

class ListCanvasAccessResponse(_message.Message):
    __slots__ = ("grants", "channel_id")
    GRANTS_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    grants: _containers.RepeatedCompositeFieldContainer[_access_pb2.Grant]
    channel_id: str
    def __init__(self, grants: _Optional[_Iterable[_Union[_access_pb2.Grant, _Mapping]]] = ..., channel_id: _Optional[str] = ...) -> None: ...

class SetCanvasAccessRequest(_message.Message):
    __slots__ = ("workspace_id", "canvas_id", "user_id", "role")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    canvas_id: str
    user_id: str
    role: _access_pb2.Role
    def __init__(self, workspace_id: _Optional[str] = ..., canvas_id: _Optional[str] = ..., user_id: _Optional[str] = ..., role: _Optional[_Union[_access_pb2.Role, str]] = ...) -> None: ...

class SetCanvasAccessResponse(_message.Message):
    __slots__ = ("grants",)
    GRANTS_FIELD_NUMBER: _ClassVar[int]
    grants: _containers.RepeatedCompositeFieldContainer[_access_pb2.Grant]
    def __init__(self, grants: _Optional[_Iterable[_Union[_access_pb2.Grant, _Mapping]]] = ...) -> None: ...

class RemoveCanvasAccessRequest(_message.Message):
    __slots__ = ("workspace_id", "canvas_id", "user_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    canvas_id: str
    user_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., canvas_id: _Optional[str] = ..., user_id: _Optional[str] = ...) -> None: ...

class RemoveCanvasAccessResponse(_message.Message):
    __slots__ = ("grants",)
    GRANTS_FIELD_NUMBER: _ClassVar[int]
    grants: _containers.RepeatedCompositeFieldContainer[_access_pb2.Grant]
    def __init__(self, grants: _Optional[_Iterable[_Union[_access_pb2.Grant, _Mapping]]] = ...) -> None: ...
