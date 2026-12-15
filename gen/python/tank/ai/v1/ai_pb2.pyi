from google.protobuf import timestamp_pb2 as _timestamp_pb2
from tank.apps.v1 import apps_pb2 as _apps_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Role(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    ROLE_UNSPECIFIED: _ClassVar[Role]
    ROLE_USER: _ClassVar[Role]
    ROLE_ASSISTANT: _ClassVar[Role]
ROLE_UNSPECIFIED: Role
ROLE_USER: Role
ROLE_ASSISTANT: Role

class Conversation(_message.Message):
    __slots__ = ("id", "title", "created_at", "updated_at", "preview", "pinned", "workspace_id", "apps", "overlays", "members", "pages", "last_text", "last_author_id", "last_author_name", "last_role", "last_at", "unread", "muted", "devices", "app_connections", "read_receipts", "last_message_id", "active_call")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_FIELD_NUMBER: _ClassVar[int]
    PINNED_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    APPS_FIELD_NUMBER: _ClassVar[int]
    OVERLAYS_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    PAGES_FIELD_NUMBER: _ClassVar[int]
    LAST_TEXT_FIELD_NUMBER: _ClassVar[int]
    LAST_AUTHOR_ID_FIELD_NUMBER: _ClassVar[int]
    LAST_AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    LAST_ROLE_FIELD_NUMBER: _ClassVar[int]
    LAST_AT_FIELD_NUMBER: _ClassVar[int]
    UNREAD_FIELD_NUMBER: _ClassVar[int]
    MUTED_FIELD_NUMBER: _ClassVar[int]
    DEVICES_FIELD_NUMBER: _ClassVar[int]
    APP_CONNECTIONS_FIELD_NUMBER: _ClassVar[int]
    READ_RECEIPTS_FIELD_NUMBER: _ClassVar[int]
    LAST_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_CALL_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    created_at: _timestamp_pb2.Timestamp
    updated_at: _timestamp_pb2.Timestamp
    preview: str
    pinned: bool
    workspace_id: str
    apps: _containers.RepeatedCompositeFieldContainer[_apps_pb2.App]
    overlays: _containers.RepeatedCompositeFieldContainer[Overlay]
    members: _containers.RepeatedCompositeFieldContainer[Member]
    pages: _containers.RepeatedCompositeFieldContainer[ConnectedPage]
    last_text: str
    last_author_id: str
    last_author_name: str
    last_role: str
    last_at: _timestamp_pb2.Timestamp
    unread: int
    muted: bool
    devices: _containers.RepeatedCompositeFieldContainer[ConnectedDevice]
    app_connections: _containers.RepeatedCompositeFieldContainer[AppConnection]
    read_receipts: bool
    last_message_id: str
    active_call: Call
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., updated_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., preview: _Optional[str] = ..., pinned: bool = ..., workspace_id: _Optional[str] = ..., apps: _Optional[_Iterable[_Union[_apps_pb2.App, _Mapping]]] = ..., overlays: _Optional[_Iterable[_Union[Overlay, _Mapping]]] = ..., members: _Optional[_Iterable[_Union[Member, _Mapping]]] = ..., pages: _Optional[_Iterable[_Union[ConnectedPage, _Mapping]]] = ..., last_text: _Optional[str] = ..., last_author_id: _Optional[str] = ..., last_author_name: _Optional[str] = ..., last_role: _Optional[str] = ..., last_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., unread: _Optional[int] = ..., muted: bool = ..., devices: _Optional[_Iterable[_Union[ConnectedDevice, _Mapping]]] = ..., app_connections: _Optional[_Iterable[_Union[AppConnection, _Mapping]]] = ..., read_receipts: bool = ..., last_message_id: _Optional[str] = ..., active_call: _Optional[_Union[Call, _Mapping]] = ...) -> None: ...

class AppConnection(_message.Message):
    __slots__ = ("app_id", "connected_by_id", "connected_by_name", "needs_login", "connection")
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    CONNECTED_BY_ID_FIELD_NUMBER: _ClassVar[int]
    CONNECTED_BY_NAME_FIELD_NUMBER: _ClassVar[int]
    NEEDS_LOGIN_FIELD_NUMBER: _ClassVar[int]
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    app_id: str
    connected_by_id: str
    connected_by_name: str
    needs_login: bool
    connection: str
    def __init__(self, app_id: _Optional[str] = ..., connected_by_id: _Optional[str] = ..., connected_by_name: _Optional[str] = ..., needs_login: bool = ..., connection: _Optional[str] = ...) -> None: ...

class ConnectedDevice(_message.Message):
    __slots__ = ("session_id", "name", "transport", "owner_id", "owner_name", "camera")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    TRANSPORT_FIELD_NUMBER: _ClassVar[int]
    OWNER_ID_FIELD_NUMBER: _ClassVar[int]
    OWNER_NAME_FIELD_NUMBER: _ClassVar[int]
    CAMERA_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    name: str
    transport: str
    owner_id: str
    owner_name: str
    camera: bool
    def __init__(self, session_id: _Optional[str] = ..., name: _Optional[str] = ..., transport: _Optional[str] = ..., owner_id: _Optional[str] = ..., owner_name: _Optional[str] = ..., camera: bool = ...) -> None: ...

class ConnectedPage(_message.Message):
    __slots__ = ("id", "url", "title", "owner_id", "owner_name")
    ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    OWNER_ID_FIELD_NUMBER: _ClassVar[int]
    OWNER_NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    url: str
    title: str
    owner_id: str
    owner_name: str
    def __init__(self, id: _Optional[str] = ..., url: _Optional[str] = ..., title: _Optional[str] = ..., owner_id: _Optional[str] = ..., owner_name: _Optional[str] = ...) -> None: ...

class Member(_message.Message):
    __slots__ = ("user_id", "name", "avatar_url", "role", "joined_at", "read_message_id", "read_at")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    AVATAR_URL_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    JOINED_AT_FIELD_NUMBER: _ClassVar[int]
    READ_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    READ_AT_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    name: str
    avatar_url: str
    role: str
    joined_at: _timestamp_pb2.Timestamp
    read_message_id: str
    read_at: _timestamp_pb2.Timestamp
    def __init__(self, user_id: _Optional[str] = ..., name: _Optional[str] = ..., avatar_url: _Optional[str] = ..., role: _Optional[str] = ..., joined_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., read_message_id: _Optional[str] = ..., read_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class Overlay(_message.Message):
    __slots__ = ("id", "title", "source", "marks", "as_of", "offer_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    MARKS_FIELD_NUMBER: _ClassVar[int]
    AS_OF_FIELD_NUMBER: _ClassVar[int]
    OFFER_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    source: str
    marks: _containers.RepeatedCompositeFieldContainer[_apps_pb2.Mark]
    as_of: _timestamp_pb2.Timestamp
    offer_id: str
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., source: _Optional[str] = ..., marks: _Optional[_Iterable[_Union[_apps_pb2.Mark, _Mapping]]] = ..., as_of: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., offer_id: _Optional[str] = ...) -> None: ...

class Offer(_message.Message):
    __slots__ = ("id", "text", "action", "app_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    ACTION_FIELD_NUMBER: _ClassVar[int]
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    text: str
    action: str
    app_id: str
    def __init__(self, id: _Optional[str] = ..., text: _Optional[str] = ..., action: _Optional[str] = ..., app_id: _Optional[str] = ...) -> None: ...

class Attachment(_message.Message):
    __slots__ = ("id", "name", "mime", "data", "size", "file_id", "thumb")
    ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MIME_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    FILE_ID_FIELD_NUMBER: _ClassVar[int]
    THUMB_FIELD_NUMBER: _ClassVar[int]
    id: str
    name: str
    mime: str
    data: bytes
    size: int
    file_id: str
    thumb: bytes
    def __init__(self, id: _Optional[str] = ..., name: _Optional[str] = ..., mime: _Optional[str] = ..., data: _Optional[bytes] = ..., size: _Optional[int] = ..., file_id: _Optional[str] = ..., thumb: _Optional[bytes] = ...) -> None: ...

class Message(_message.Message):
    __slots__ = ("id", "conversation_id", "role", "text", "attachments", "created_at", "stop_reason", "input_tokens", "output_tokens", "rating", "as_of", "suggestions", "offers", "author_id", "author_name", "author_avatar_url", "reactions", "receipts", "parts")
    ID_FIELD_NUMBER: _ClassVar[int]
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    STOP_REASON_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    RATING_FIELD_NUMBER: _ClassVar[int]
    AS_OF_FIELD_NUMBER: _ClassVar[int]
    SUGGESTIONS_FIELD_NUMBER: _ClassVar[int]
    OFFERS_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_NAME_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_AVATAR_URL_FIELD_NUMBER: _ClassVar[int]
    REACTIONS_FIELD_NUMBER: _ClassVar[int]
    RECEIPTS_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    conversation_id: str
    role: Role
    text: str
    attachments: _containers.RepeatedCompositeFieldContainer[Attachment]
    created_at: _timestamp_pb2.Timestamp
    stop_reason: str
    input_tokens: int
    output_tokens: int
    rating: int
    as_of: str
    suggestions: _containers.RepeatedScalarFieldContainer[str]
    offers: _containers.RepeatedCompositeFieldContainer[Offer]
    author_id: str
    author_name: str
    author_avatar_url: str
    reactions: _containers.RepeatedCompositeFieldContainer[Reaction]
    receipts: Receipts
    parts: _containers.RepeatedCompositeFieldContainer[MessagePart]
    def __init__(self, id: _Optional[str] = ..., conversation_id: _Optional[str] = ..., role: _Optional[_Union[Role, str]] = ..., text: _Optional[str] = ..., attachments: _Optional[_Iterable[_Union[Attachment, _Mapping]]] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., stop_reason: _Optional[str] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., rating: _Optional[int] = ..., as_of: _Optional[str] = ..., suggestions: _Optional[_Iterable[str]] = ..., offers: _Optional[_Iterable[_Union[Offer, _Mapping]]] = ..., author_id: _Optional[str] = ..., author_name: _Optional[str] = ..., author_avatar_url: _Optional[str] = ..., reactions: _Optional[_Iterable[_Union[Reaction, _Mapping]]] = ..., receipts: _Optional[_Union[Receipts, _Mapping]] = ..., parts: _Optional[_Iterable[_Union[MessagePart, _Mapping]]] = ...) -> None: ...

class MessagePart(_message.Message):
    __slots__ = ("app_id", "app_name", "app_logo_url", "part")
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    APP_NAME_FIELD_NUMBER: _ClassVar[int]
    APP_LOGO_URL_FIELD_NUMBER: _ClassVar[int]
    PART_FIELD_NUMBER: _ClassVar[int]
    app_id: str
    app_name: str
    app_logo_url: str
    part: _apps_pb2.Part
    def __init__(self, app_id: _Optional[str] = ..., app_name: _Optional[str] = ..., app_logo_url: _Optional[str] = ..., part: _Optional[_Union[_apps_pb2.Part, _Mapping]] = ...) -> None: ...

class Receipts(_message.Message):
    __slots__ = ("state", "members")
    STATE_FIELD_NUMBER: _ClassVar[int]
    MEMBERS_FIELD_NUMBER: _ClassVar[int]
    state: str
    members: _containers.RepeatedCompositeFieldContainer[MemberReceipt]
    def __init__(self, state: _Optional[str] = ..., members: _Optional[_Iterable[_Union[MemberReceipt, _Mapping]]] = ...) -> None: ...

class MemberReceipt(_message.Message):
    __slots__ = ("user_id", "name", "avatar_url", "delivered_at", "read_at")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    AVATAR_URL_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_AT_FIELD_NUMBER: _ClassVar[int]
    READ_AT_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    name: str
    avatar_url: str
    delivered_at: _timestamp_pb2.Timestamp
    read_at: _timestamp_pb2.Timestamp
    def __init__(self, user_id: _Optional[str] = ..., name: _Optional[str] = ..., avatar_url: _Optional[str] = ..., delivered_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., read_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class MessageReceipts(_message.Message):
    __slots__ = ("message_id", "receipts")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    RECEIPTS_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    receipts: Receipts
    def __init__(self, message_id: _Optional[str] = ..., receipts: _Optional[_Union[Receipts, _Mapping]] = ...) -> None: ...

class ReceiptsChanged(_message.Message):
    __slots__ = ("messages",)
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    messages: _containers.RepeatedCompositeFieldContainer[MessageReceipts]
    def __init__(self, messages: _Optional[_Iterable[_Union[MessageReceipts, _Mapping]]] = ...) -> None: ...

class Reaction(_message.Message):
    __slots__ = ("emoji", "count", "mine", "user_ids")
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    COUNT_FIELD_NUMBER: _ClassVar[int]
    MINE_FIELD_NUMBER: _ClassVar[int]
    USER_IDS_FIELD_NUMBER: _ClassVar[int]
    emoji: str
    count: int
    mine: bool
    user_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, emoji: _Optional[str] = ..., count: _Optional[int] = ..., mine: bool = ..., user_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class MessageReactions(_message.Message):
    __slots__ = ("message_id", "reactions")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    REACTIONS_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    reactions: _containers.RepeatedCompositeFieldContainer[Reaction]
    def __init__(self, message_id: _Optional[str] = ..., reactions: _Optional[_Iterable[_Union[Reaction, _Mapping]]] = ...) -> None: ...

class ListConversationsRequest(_message.Message):
    __slots__ = ("query", "limit", "workspace_id", "cursor")
    QUERY_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    query: str
    limit: int
    workspace_id: str
    cursor: str
    def __init__(self, query: _Optional[str] = ..., limit: _Optional[int] = ..., workspace_id: _Optional[str] = ..., cursor: _Optional[str] = ...) -> None: ...

class ListConversationsResponse(_message.Message):
    __slots__ = ("conversations", "next_cursor")
    CONVERSATIONS_FIELD_NUMBER: _ClassVar[int]
    NEXT_CURSOR_FIELD_NUMBER: _ClassVar[int]
    conversations: _containers.RepeatedCompositeFieldContainer[Conversation]
    next_cursor: str
    def __init__(self, conversations: _Optional[_Iterable[_Union[Conversation, _Mapping]]] = ..., next_cursor: _Optional[str] = ...) -> None: ...

class GetConversationRequest(_message.Message):
    __slots__ = ("id", "message_limit", "light")
    ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_LIMIT_FIELD_NUMBER: _ClassVar[int]
    LIGHT_FIELD_NUMBER: _ClassVar[int]
    id: str
    message_limit: int
    light: bool
    def __init__(self, id: _Optional[str] = ..., message_limit: _Optional[int] = ..., light: bool = ...) -> None: ...

class GetConversationResponse(_message.Message):
    __slots__ = ("conversation", "messages", "atlas_pages", "has_older")
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    ATLAS_PAGES_FIELD_NUMBER: _ClassVar[int]
    HAS_OLDER_FIELD_NUMBER: _ClassVar[int]
    conversation: Conversation
    messages: _containers.RepeatedCompositeFieldContainer[Message]
    atlas_pages: _containers.RepeatedCompositeFieldContainer[AtlasPage]
    has_older: bool
    def __init__(self, conversation: _Optional[_Union[Conversation, _Mapping]] = ..., messages: _Optional[_Iterable[_Union[Message, _Mapping]]] = ..., atlas_pages: _Optional[_Iterable[_Union[AtlasPage, _Mapping]]] = ..., has_older: bool = ...) -> None: ...

class ListMessagesRequest(_message.Message):
    __slots__ = ("conversation_id", "before_message_id", "limit", "light")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    BEFORE_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    LIGHT_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    before_message_id: str
    limit: int
    light: bool
    def __init__(self, conversation_id: _Optional[str] = ..., before_message_id: _Optional[str] = ..., limit: _Optional[int] = ..., light: bool = ...) -> None: ...

class GetAttachmentRequest(_message.Message):
    __slots__ = ("conversation_id", "attachment_id")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENT_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    attachment_id: str
    def __init__(self, conversation_id: _Optional[str] = ..., attachment_id: _Optional[str] = ...) -> None: ...

class GetAttachmentResponse(_message.Message):
    __slots__ = ("attachment",)
    ATTACHMENT_FIELD_NUMBER: _ClassVar[int]
    attachment: Attachment
    def __init__(self, attachment: _Optional[_Union[Attachment, _Mapping]] = ...) -> None: ...

class ListMessagesResponse(_message.Message):
    __slots__ = ("messages", "has_older")
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    HAS_OLDER_FIELD_NUMBER: _ClassVar[int]
    messages: _containers.RepeatedCompositeFieldContainer[Message]
    has_older: bool
    def __init__(self, messages: _Optional[_Iterable[_Union[Message, _Mapping]]] = ..., has_older: bool = ...) -> None: ...

class AtlasPage(_message.Message):
    __slots__ = ("name", "canvas_id", "markdown", "added_at")
    NAME_FIELD_NUMBER: _ClassVar[int]
    CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    MARKDOWN_FIELD_NUMBER: _ClassVar[int]
    ADDED_AT_FIELD_NUMBER: _ClassVar[int]
    name: str
    canvas_id: str
    markdown: str
    added_at: _timestamp_pb2.Timestamp
    def __init__(self, name: _Optional[str] = ..., canvas_id: _Optional[str] = ..., markdown: _Optional[str] = ..., added_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class AddToAtlasRequest(_message.Message):
    __slots__ = ("conversation_id", "name", "markdown", "replace_canvas_id")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    MARKDOWN_FIELD_NUMBER: _ClassVar[int]
    REPLACE_CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    name: str
    markdown: str
    replace_canvas_id: str
    def __init__(self, conversation_id: _Optional[str] = ..., name: _Optional[str] = ..., markdown: _Optional[str] = ..., replace_canvas_id: _Optional[str] = ...) -> None: ...

class AddToAtlasResponse(_message.Message):
    __slots__ = ("page",)
    PAGE_FIELD_NUMBER: _ClassVar[int]
    page: AtlasPage
    def __init__(self, page: _Optional[_Union[AtlasPage, _Mapping]] = ...) -> None: ...

class CreateConversationRequest(_message.Message):
    __slots__ = ("workspace_id", "member_ids")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    MEMBER_IDS_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    member_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, workspace_id: _Optional[str] = ..., member_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class CreateConversationResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: Conversation
    def __init__(self, conversation: _Optional[_Union[Conversation, _Mapping]] = ...) -> None: ...

class UpdateConversationRequest(_message.Message):
    __slots__ = ("id", "title", "set_title", "pinned", "set_pinned")
    ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    SET_TITLE_FIELD_NUMBER: _ClassVar[int]
    PINNED_FIELD_NUMBER: _ClassVar[int]
    SET_PINNED_FIELD_NUMBER: _ClassVar[int]
    id: str
    title: str
    set_title: bool
    pinned: bool
    set_pinned: bool
    def __init__(self, id: _Optional[str] = ..., title: _Optional[str] = ..., set_title: bool = ..., pinned: bool = ..., set_pinned: bool = ...) -> None: ...

class UpdateConversationResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: Conversation
    def __init__(self, conversation: _Optional[_Union[Conversation, _Mapping]] = ...) -> None: ...

class DeleteConversationRequest(_message.Message):
    __slots__ = ("id",)
    ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    def __init__(self, id: _Optional[str] = ...) -> None: ...

class DeleteConversationResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SendMessageRequest(_message.Message):
    __slots__ = ("conversation_id", "text", "attachments", "regenerate_message_id", "replace_message_id", "workspace_id", "offer_id")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    REGENERATE_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    REPLACE_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    OFFER_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    text: str
    attachments: _containers.RepeatedCompositeFieldContainer[Attachment]
    regenerate_message_id: str
    replace_message_id: str
    workspace_id: str
    offer_id: str
    def __init__(self, conversation_id: _Optional[str] = ..., text: _Optional[str] = ..., attachments: _Optional[_Iterable[_Union[Attachment, _Mapping]]] = ..., regenerate_message_id: _Optional[str] = ..., replace_message_id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., offer_id: _Optional[str] = ...) -> None: ...

class SendMessageResponse(_message.Message):
    __slots__ = ("started", "delta", "done", "title", "warming", "stage", "suggestions", "overlay", "conversation")
    STARTED_FIELD_NUMBER: _ClassVar[int]
    DELTA_FIELD_NUMBER: _ClassVar[int]
    DONE_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    WARMING_FIELD_NUMBER: _ClassVar[int]
    STAGE_FIELD_NUMBER: _ClassVar[int]
    SUGGESTIONS_FIELD_NUMBER: _ClassVar[int]
    OVERLAY_FIELD_NUMBER: _ClassVar[int]
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    started: Started
    delta: str
    done: Message
    title: str
    warming: str
    stage: Stage
    suggestions: Suggestions
    overlay: Overlay
    conversation: Conversation
    def __init__(self, started: _Optional[_Union[Started, _Mapping]] = ..., delta: _Optional[str] = ..., done: _Optional[_Union[Message, _Mapping]] = ..., title: _Optional[str] = ..., warming: _Optional[str] = ..., stage: _Optional[_Union[Stage, _Mapping]] = ..., suggestions: _Optional[_Union[Suggestions, _Mapping]] = ..., overlay: _Optional[_Union[Overlay, _Mapping]] = ..., conversation: _Optional[_Union[Conversation, _Mapping]] = ...) -> None: ...

class Suggestions(_message.Message):
    __slots__ = ("message_id", "items", "offers")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    ITEMS_FIELD_NUMBER: _ClassVar[int]
    OFFERS_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    items: _containers.RepeatedScalarFieldContainer[str]
    offers: _containers.RepeatedCompositeFieldContainer[Offer]
    def __init__(self, message_id: _Optional[str] = ..., items: _Optional[_Iterable[str]] = ..., offers: _Optional[_Iterable[_Union[Offer, _Mapping]]] = ...) -> None: ...

class Stage(_message.Message):
    __slots__ = ("kind", "text", "sources", "outline")
    KIND_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    SOURCES_FIELD_NUMBER: _ClassVar[int]
    OUTLINE_FIELD_NUMBER: _ClassVar[int]
    kind: str
    text: str
    sources: _containers.RepeatedCompositeFieldContainer[StageSource]
    outline: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, kind: _Optional[str] = ..., text: _Optional[str] = ..., sources: _Optional[_Iterable[_Union[StageSource, _Mapping]]] = ..., outline: _Optional[_Iterable[str]] = ...) -> None: ...

class StageSource(_message.Message):
    __slots__ = ("title", "host", "url")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    HOST_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    title: str
    host: str
    url: str
    def __init__(self, title: _Optional[str] = ..., host: _Optional[str] = ..., url: _Optional[str] = ...) -> None: ...

class Started(_message.Message):
    __slots__ = ("conversation", "user_message", "assistant_message_id")
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    USER_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    ASSISTANT_MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    conversation: Conversation
    user_message: Message
    assistant_message_id: str
    def __init__(self, conversation: _Optional[_Union[Conversation, _Mapping]] = ..., user_message: _Optional[_Union[Message, _Mapping]] = ..., assistant_message_id: _Optional[str] = ...) -> None: ...

class RateMessageRequest(_message.Message):
    __slots__ = ("message_id", "rating")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    RATING_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    rating: int
    def __init__(self, message_id: _Optional[str] = ..., rating: _Optional[int] = ...) -> None: ...

class RateMessageResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class StopReplyRequest(_message.Message):
    __slots__ = ("message_id",)
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    def __init__(self, message_id: _Optional[str] = ...) -> None: ...

class StopReplyResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetSettingsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: Settings
    def __init__(self, settings: _Optional[_Union[Settings, _Mapping]] = ...) -> None: ...

class Settings(_message.Message):
    __slots__ = ("instructions", "model_label", "available", "launch_at", "defaults", "training")
    INSTRUCTIONS_FIELD_NUMBER: _ClassVar[int]
    MODEL_LABEL_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    LAUNCH_AT_FIELD_NUMBER: _ClassVar[int]
    DEFAULTS_FIELD_NUMBER: _ClassVar[int]
    TRAINING_FIELD_NUMBER: _ClassVar[int]
    instructions: str
    model_label: str
    available: bool
    launch_at: _timestamp_pb2.Timestamp
    defaults: Defaults
    training: bool
    def __init__(self, instructions: _Optional[str] = ..., model_label: _Optional[str] = ..., available: bool = ..., launch_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., defaults: _Optional[_Union[Defaults, _Mapping]] = ..., training: bool = ...) -> None: ...

class Defaults(_message.Message):
    __slots__ = ("app_ids", "devices", "page_urls")
    APP_IDS_FIELD_NUMBER: _ClassVar[int]
    DEVICES_FIELD_NUMBER: _ClassVar[int]
    PAGE_URLS_FIELD_NUMBER: _ClassVar[int]
    app_ids: _containers.RepeatedScalarFieldContainer[str]
    devices: _containers.RepeatedCompositeFieldContainer[DefaultDevice]
    page_urls: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, app_ids: _Optional[_Iterable[str]] = ..., devices: _Optional[_Iterable[_Union[DefaultDevice, _Mapping]]] = ..., page_urls: _Optional[_Iterable[str]] = ...) -> None: ...

class DefaultDevice(_message.Message):
    __slots__ = ("kind", "sensors", "bluetooth_id", "name")
    KIND_FIELD_NUMBER: _ClassVar[int]
    SENSORS_FIELD_NUMBER: _ClassVar[int]
    BLUETOOTH_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    kind: str
    sensors: _containers.RepeatedScalarFieldContainer[str]
    bluetooth_id: str
    name: str
    def __init__(self, kind: _Optional[str] = ..., sensors: _Optional[_Iterable[str]] = ..., bluetooth_id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class UpdateSettingsRequest(_message.Message):
    __slots__ = ("instructions", "defaults", "set_defaults", "training")
    INSTRUCTIONS_FIELD_NUMBER: _ClassVar[int]
    DEFAULTS_FIELD_NUMBER: _ClassVar[int]
    SET_DEFAULTS_FIELD_NUMBER: _ClassVar[int]
    TRAINING_FIELD_NUMBER: _ClassVar[int]
    instructions: str
    defaults: Defaults
    set_defaults: bool
    training: bool
    def __init__(self, instructions: _Optional[str] = ..., defaults: _Optional[_Union[Defaults, _Mapping]] = ..., set_defaults: bool = ..., training: bool = ...) -> None: ...

class UpdateSettingsResponse(_message.Message):
    __slots__ = ("settings",)
    SETTINGS_FIELD_NUMBER: _ClassVar[int]
    settings: Settings
    def __init__(self, settings: _Optional[_Union[Settings, _Mapping]] = ...) -> None: ...

class GetUsageRequest(_message.Message):
    __slots__ = ("days",)
    DAYS_FIELD_NUMBER: _ClassVar[int]
    days: int
    def __init__(self, days: _Optional[int] = ...) -> None: ...

class UsageDay(_message.Message):
    __slots__ = ("date", "messages", "input_tokens", "output_tokens", "cost_micro_usd")
    DATE_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    COST_MICRO_USD_FIELD_NUMBER: _ClassVar[int]
    date: str
    messages: int
    input_tokens: int
    output_tokens: int
    cost_micro_usd: int
    def __init__(self, date: _Optional[str] = ..., messages: _Optional[int] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., cost_micro_usd: _Optional[int] = ...) -> None: ...

class ConversationUsage(_message.Message):
    __slots__ = ("conversation_id", "title", "messages", "input_tokens", "output_tokens", "cost_micro_usd")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    COST_MICRO_USD_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    title: str
    messages: int
    input_tokens: int
    output_tokens: int
    cost_micro_usd: int
    def __init__(self, conversation_id: _Optional[str] = ..., title: _Optional[str] = ..., messages: _Optional[int] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., cost_micro_usd: _Optional[int] = ...) -> None: ...

class GetUsageResponse(_message.Message):
    __slots__ = ("days", "messages", "input_tokens", "output_tokens", "cost_micro_usd", "today_messages", "month_cost_micro_usd", "all_time_messages", "conversations", "model_label")
    DAYS_FIELD_NUMBER: _ClassVar[int]
    MESSAGES_FIELD_NUMBER: _ClassVar[int]
    INPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    OUTPUT_TOKENS_FIELD_NUMBER: _ClassVar[int]
    COST_MICRO_USD_FIELD_NUMBER: _ClassVar[int]
    TODAY_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    MONTH_COST_MICRO_USD_FIELD_NUMBER: _ClassVar[int]
    ALL_TIME_MESSAGES_FIELD_NUMBER: _ClassVar[int]
    CONVERSATIONS_FIELD_NUMBER: _ClassVar[int]
    MODEL_LABEL_FIELD_NUMBER: _ClassVar[int]
    days: _containers.RepeatedCompositeFieldContainer[UsageDay]
    messages: int
    input_tokens: int
    output_tokens: int
    cost_micro_usd: int
    today_messages: int
    month_cost_micro_usd: int
    all_time_messages: int
    conversations: _containers.RepeatedCompositeFieldContainer[ConversationUsage]
    model_label: str
    def __init__(self, days: _Optional[_Iterable[_Union[UsageDay, _Mapping]]] = ..., messages: _Optional[int] = ..., input_tokens: _Optional[int] = ..., output_tokens: _Optional[int] = ..., cost_micro_usd: _Optional[int] = ..., today_messages: _Optional[int] = ..., month_cost_micro_usd: _Optional[int] = ..., all_time_messages: _Optional[int] = ..., conversations: _Optional[_Iterable[_Union[ConversationUsage, _Mapping]]] = ..., model_label: _Optional[str] = ...) -> None: ...

class Call(_message.Message):
    __slots__ = ("id", "conversation_id", "started_by", "started_at", "ended_at", "participants", "audio_only")
    ID_FIELD_NUMBER: _ClassVar[int]
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    STARTED_BY_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    ENDED_AT_FIELD_NUMBER: _ClassVar[int]
    PARTICIPANTS_FIELD_NUMBER: _ClassVar[int]
    AUDIO_ONLY_FIELD_NUMBER: _ClassVar[int]
    id: str
    conversation_id: str
    started_by: str
    started_at: _timestamp_pb2.Timestamp
    ended_at: _timestamp_pb2.Timestamp
    participants: _containers.RepeatedCompositeFieldContainer[CallParticipant]
    audio_only: bool
    def __init__(self, id: _Optional[str] = ..., conversation_id: _Optional[str] = ..., started_by: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ended_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., participants: _Optional[_Iterable[_Union[CallParticipant, _Mapping]]] = ..., audio_only: bool = ...) -> None: ...

class CallParticipant(_message.Message):
    __slots__ = ("user_id", "name", "avatar_url", "joined_at", "muted")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    AVATAR_URL_FIELD_NUMBER: _ClassVar[int]
    JOINED_AT_FIELD_NUMBER: _ClassVar[int]
    MUTED_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    name: str
    avatar_url: str
    joined_at: _timestamp_pb2.Timestamp
    muted: bool
    def __init__(self, user_id: _Optional[str] = ..., name: _Optional[str] = ..., avatar_url: _Optional[str] = ..., joined_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., muted: bool = ...) -> None: ...

class StartCallRequest(_message.Message):
    __slots__ = ("conversation_id", "audio_only")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    AUDIO_ONLY_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    audio_only: bool
    def __init__(self, conversation_id: _Optional[str] = ..., audio_only: bool = ...) -> None: ...

class StartCallResponse(_message.Message):
    __slots__ = ("call", "started", "url", "token", "room_name", "expires_at")
    CALL_FIELD_NUMBER: _ClassVar[int]
    STARTED_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    ROOM_NAME_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    call: Call
    started: bool
    url: str
    token: str
    room_name: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, call: _Optional[_Union[Call, _Mapping]] = ..., started: bool = ..., url: _Optional[str] = ..., token: _Optional[str] = ..., room_name: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class JoinCallRequest(_message.Message):
    __slots__ = ("conversation_id", "audio_only")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    AUDIO_ONLY_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    audio_only: bool
    def __init__(self, conversation_id: _Optional[str] = ..., audio_only: bool = ...) -> None: ...

class JoinCallResponse(_message.Message):
    __slots__ = ("call", "url", "token", "room_name", "expires_at")
    CALL_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    ROOM_NAME_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    call: Call
    url: str
    token: str
    room_name: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, call: _Optional[_Union[Call, _Mapping]] = ..., url: _Optional[str] = ..., token: _Optional[str] = ..., room_name: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class LeaveCallRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class LeaveCallResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class EndCallRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class EndCallResponse(_message.Message):
    __slots__ = ("call",)
    CALL_FIELD_NUMBER: _ClassVar[int]
    call: Call
    def __init__(self, call: _Optional[_Union[Call, _Mapping]] = ...) -> None: ...

class ListCallsRequest(_message.Message):
    __slots__ = ("conversation_id", "limit")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    limit: int
    def __init__(self, conversation_id: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListCallsResponse(_message.Message):
    __slots__ = ("calls",)
    CALLS_FIELD_NUMBER: _ClassVar[int]
    calls: _containers.RepeatedCompositeFieldContainer[Call]
    def __init__(self, calls: _Optional[_Iterable[_Union[Call, _Mapping]]] = ...) -> None: ...

class PrepareRequest(_message.Message):
    __slots__ = ("conversation_id", "workspace_id", "text")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    workspace_id: str
    text: str
    def __init__(self, conversation_id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class PrepareResponse(_message.Message):
    __slots__ = ("awake",)
    AWAKE_FIELD_NUMBER: _ClassVar[int]
    awake: bool
    def __init__(self, awake: bool = ...) -> None: ...

class RecordAnswerSignalRequest(_message.Message):
    __slots__ = ("message_id", "kind")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    kind: str
    def __init__(self, message_id: _Optional[str] = ..., kind: _Optional[str] = ...) -> None: ...

class RecordAnswerSignalResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetReadReceiptsRequest(_message.Message):
    __slots__ = ("conversation_id", "on")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    ON_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    on: bool
    def __init__(self, conversation_id: _Optional[str] = ..., on: bool = ...) -> None: ...

class SetReadReceiptsResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: Conversation
    def __init__(self, conversation: _Optional[_Union[Conversation, _Mapping]] = ...) -> None: ...

class MarkDeliveredRequest(_message.Message):
    __slots__ = ("delivered",)
    DELIVERED_FIELD_NUMBER: _ClassVar[int]
    delivered: _containers.RepeatedCompositeFieldContainer[Delivered]
    def __init__(self, delivered: _Optional[_Iterable[_Union[Delivered, _Mapping]]] = ...) -> None: ...

class Delivered(_message.Message):
    __slots__ = ("conversation_id", "message_id")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    message_id: str
    def __init__(self, conversation_id: _Optional[str] = ..., message_id: _Optional[str] = ...) -> None: ...

class MarkDeliveredResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class AddReactionRequest(_message.Message):
    __slots__ = ("message_id", "emoji")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    emoji: str
    def __init__(self, message_id: _Optional[str] = ..., emoji: _Optional[str] = ...) -> None: ...

class AddReactionResponse(_message.Message):
    __slots__ = ("reactions",)
    REACTIONS_FIELD_NUMBER: _ClassVar[int]
    reactions: _containers.RepeatedCompositeFieldContainer[Reaction]
    def __init__(self, reactions: _Optional[_Iterable[_Union[Reaction, _Mapping]]] = ...) -> None: ...

class RemoveReactionRequest(_message.Message):
    __slots__ = ("message_id", "emoji")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    EMOJI_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    emoji: str
    def __init__(self, message_id: _Optional[str] = ..., emoji: _Optional[str] = ...) -> None: ...

class RemoveReactionResponse(_message.Message):
    __slots__ = ("reactions",)
    REACTIONS_FIELD_NUMBER: _ClassVar[int]
    reactions: _containers.RepeatedCompositeFieldContainer[Reaction]
    def __init__(self, reactions: _Optional[_Iterable[_Union[Reaction, _Mapping]]] = ...) -> None: ...

class TranscribeRequest(_message.Message):
    __slots__ = ("audio", "mime_type", "language")
    AUDIO_FIELD_NUMBER: _ClassVar[int]
    MIME_TYPE_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    audio: bytes
    mime_type: str
    language: str
    def __init__(self, audio: _Optional[bytes] = ..., mime_type: _Optional[str] = ..., language: _Optional[str] = ...) -> None: ...

class TranscribeResponse(_message.Message):
    __slots__ = ("text", "duration_ms", "words", "transcript_id", "tasks")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    DURATION_MS_FIELD_NUMBER: _ClassVar[int]
    WORDS_FIELD_NUMBER: _ClassVar[int]
    TRANSCRIPT_ID_FIELD_NUMBER: _ClassVar[int]
    TASKS_FIELD_NUMBER: _ClassVar[int]
    text: str
    duration_ms: int
    words: _containers.RepeatedCompositeFieldContainer[TranscribedWord]
    transcript_id: str
    tasks: _containers.RepeatedCompositeFieldContainer[DictatedTask]
    def __init__(self, text: _Optional[str] = ..., duration_ms: _Optional[int] = ..., words: _Optional[_Iterable[_Union[TranscribedWord, _Mapping]]] = ..., transcript_id: _Optional[str] = ..., tasks: _Optional[_Iterable[_Union[DictatedTask, _Mapping]]] = ...) -> None: ...

class DictatedTask(_message.Message):
    __slots__ = ("title", "assignee_name")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    ASSIGNEE_NAME_FIELD_NUMBER: _ClassVar[int]
    title: str
    assignee_name: str
    def __init__(self, title: _Optional[str] = ..., assignee_name: _Optional[str] = ...) -> None: ...

class TranscribedWord(_message.Message):
    __slots__ = ("text", "confidence", "unsure")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    CONFIDENCE_FIELD_NUMBER: _ClassVar[int]
    UNSURE_FIELD_NUMBER: _ClassVar[int]
    text: str
    confidence: float
    unsure: bool
    def __init__(self, text: _Optional[str] = ..., confidence: _Optional[float] = ..., unsure: bool = ...) -> None: ...

class RecordTranscriptFixRequest(_message.Message):
    __slots__ = ("transcript_id", "fixed")
    TRANSCRIPT_ID_FIELD_NUMBER: _ClassVar[int]
    FIXED_FIELD_NUMBER: _ClassVar[int]
    transcript_id: str
    fixed: str
    def __init__(self, transcript_id: _Optional[str] = ..., fixed: _Optional[str] = ...) -> None: ...

class RecordTranscriptFixResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListAppsRequest(_message.Message):
    __slots__ = ("query",)
    QUERY_FIELD_NUMBER: _ClassVar[int]
    query: str
    def __init__(self, query: _Optional[str] = ...) -> None: ...

class ListAppsResponse(_message.Message):
    __slots__ = ("apps",)
    APPS_FIELD_NUMBER: _ClassVar[int]
    apps: _containers.RepeatedCompositeFieldContainer[_apps_pb2.App]
    def __init__(self, apps: _Optional[_Iterable[_Union[_apps_pb2.App, _Mapping]]] = ...) -> None: ...

class ConnectAppRequest(_message.Message):
    __slots__ = ("conversation_id", "app_id", "connection")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    app_id: str
    connection: str
    def __init__(self, conversation_id: _Optional[str] = ..., app_id: _Optional[str] = ..., connection: _Optional[str] = ...) -> None: ...

class CallAppPartToolRequest(_message.Message):
    __slots__ = ("conversation_id", "message_id", "part_index", "tool", "arguments_json")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    PART_INDEX_FIELD_NUMBER: _ClassVar[int]
    TOOL_FIELD_NUMBER: _ClassVar[int]
    ARGUMENTS_JSON_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    message_id: str
    part_index: int
    tool: str
    arguments_json: str
    def __init__(self, conversation_id: _Optional[str] = ..., message_id: _Optional[str] = ..., part_index: _Optional[int] = ..., tool: _Optional[str] = ..., arguments_json: _Optional[str] = ...) -> None: ...

class CallAppPartToolResponse(_message.Message):
    __slots__ = ("text", "is_error", "parts")
    TEXT_FIELD_NUMBER: _ClassVar[int]
    IS_ERROR_FIELD_NUMBER: _ClassVar[int]
    PARTS_FIELD_NUMBER: _ClassVar[int]
    text: str
    is_error: bool
    parts: _containers.RepeatedCompositeFieldContainer[_apps_pb2.Part]
    def __init__(self, text: _Optional[str] = ..., is_error: bool = ..., parts: _Optional[_Iterable[_Union[_apps_pb2.Part, _Mapping]]] = ...) -> None: ...

class ConnectAppResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: Conversation
    def __init__(self, conversation: _Optional[_Union[Conversation, _Mapping]] = ...) -> None: ...

class DisconnectAppRequest(_message.Message):
    __slots__ = ("conversation_id", "app_id")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    app_id: str
    def __init__(self, conversation_id: _Optional[str] = ..., app_id: _Optional[str] = ...) -> None: ...

class DisconnectAppResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: Conversation
    def __init__(self, conversation: _Optional[_Union[Conversation, _Mapping]] = ...) -> None: ...

class ClearOverlayRequest(_message.Message):
    __slots__ = ("conversation_id", "overlay_id")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    OVERLAY_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    overlay_id: str
    def __init__(self, conversation_id: _Optional[str] = ..., overlay_id: _Optional[str] = ...) -> None: ...

class ClearOverlayResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: Conversation
    def __init__(self, conversation: _Optional[_Union[Conversation, _Mapping]] = ...) -> None: ...

class RefreshOverlaysRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class RefreshOverlaysResponse(_message.Message):
    __slots__ = ("overlays",)
    OVERLAYS_FIELD_NUMBER: _ClassVar[int]
    overlays: _containers.RepeatedCompositeFieldContainer[Overlay]
    def __init__(self, overlays: _Optional[_Iterable[_Union[Overlay, _Mapping]]] = ...) -> None: ...

class CreateInviteRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class CreateInviteResponse(_message.Message):
    __slots__ = ("url", "expires_at")
    URL_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    url: str
    expires_at: _timestamp_pb2.Timestamp
    def __init__(self, url: _Optional[str] = ..., expires_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class PreviewInviteRequest(_message.Message):
    __slots__ = ("token",)
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    token: str
    def __init__(self, token: _Optional[str] = ...) -> None: ...

class PreviewInviteResponse(_message.Message):
    __slots__ = ("conversation_title", "inviter_name", "member_count", "conversation_id")
    CONVERSATION_TITLE_FIELD_NUMBER: _ClassVar[int]
    INVITER_NAME_FIELD_NUMBER: _ClassVar[int]
    MEMBER_COUNT_FIELD_NUMBER: _ClassVar[int]
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_title: str
    inviter_name: str
    member_count: int
    conversation_id: str
    def __init__(self, conversation_title: _Optional[str] = ..., inviter_name: _Optional[str] = ..., member_count: _Optional[int] = ..., conversation_id: _Optional[str] = ...) -> None: ...

class JoinConversationRequest(_message.Message):
    __slots__ = ("token",)
    TOKEN_FIELD_NUMBER: _ClassVar[int]
    token: str
    def __init__(self, token: _Optional[str] = ...) -> None: ...

class JoinConversationResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: Conversation
    def __init__(self, conversation: _Optional[_Union[Conversation, _Mapping]] = ...) -> None: ...

class LeaveConversationRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class LeaveConversationResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class RemoveMemberRequest(_message.Message):
    __slots__ = ("conversation_id", "user_id")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    user_id: str
    def __init__(self, conversation_id: _Optional[str] = ..., user_id: _Optional[str] = ...) -> None: ...

class RemoveMemberResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: Conversation
    def __init__(self, conversation: _Optional[_Union[Conversation, _Mapping]] = ...) -> None: ...

class WatchRequest(_message.Message):
    __slots__ = ("conversation_id", "light")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    LIGHT_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    light: bool
    def __init__(self, conversation_id: _Optional[str] = ..., light: bool = ...) -> None: ...

class WatchResponse(_message.Message):
    __slots__ = ("message", "reply_started", "reply_delta", "conversation", "typing", "suggestions", "devices_changed", "pages_changed", "device_updated", "reactions", "receipts", "call")
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    REPLY_STARTED_FIELD_NUMBER: _ClassVar[int]
    REPLY_DELTA_FIELD_NUMBER: _ClassVar[int]
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    TYPING_FIELD_NUMBER: _ClassVar[int]
    SUGGESTIONS_FIELD_NUMBER: _ClassVar[int]
    DEVICES_CHANGED_FIELD_NUMBER: _ClassVar[int]
    PAGES_CHANGED_FIELD_NUMBER: _ClassVar[int]
    DEVICE_UPDATED_FIELD_NUMBER: _ClassVar[int]
    REACTIONS_FIELD_NUMBER: _ClassVar[int]
    RECEIPTS_FIELD_NUMBER: _ClassVar[int]
    CALL_FIELD_NUMBER: _ClassVar[int]
    message: Message
    reply_started: ReplyStarted
    reply_delta: ReplyDelta
    conversation: Conversation
    typing: Typing
    suggestions: Suggestions
    devices_changed: str
    pages_changed: str
    device_updated: str
    reactions: MessageReactions
    receipts: ReceiptsChanged
    call: Call
    def __init__(self, message: _Optional[_Union[Message, _Mapping]] = ..., reply_started: _Optional[_Union[ReplyStarted, _Mapping]] = ..., reply_delta: _Optional[_Union[ReplyDelta, _Mapping]] = ..., conversation: _Optional[_Union[Conversation, _Mapping]] = ..., typing: _Optional[_Union[Typing, _Mapping]] = ..., suggestions: _Optional[_Union[Suggestions, _Mapping]] = ..., devices_changed: _Optional[str] = ..., pages_changed: _Optional[str] = ..., device_updated: _Optional[str] = ..., reactions: _Optional[_Union[MessageReactions, _Mapping]] = ..., receipts: _Optional[_Union[ReceiptsChanged, _Mapping]] = ..., call: _Optional[_Union[Call, _Mapping]] = ...) -> None: ...

class ReplyStarted(_message.Message):
    __slots__ = ("message_id", "asked_by")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    ASKED_BY_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    asked_by: str
    def __init__(self, message_id: _Optional[str] = ..., asked_by: _Optional[str] = ...) -> None: ...

class ReplyDelta(_message.Message):
    __slots__ = ("message_id", "text")
    MESSAGE_ID_FIELD_NUMBER: _ClassVar[int]
    TEXT_FIELD_NUMBER: _ClassVar[int]
    message_id: str
    text: str
    def __init__(self, message_id: _Optional[str] = ..., text: _Optional[str] = ...) -> None: ...

class Typing(_message.Message):
    __slots__ = ("user_id", "name")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    name: str
    def __init__(self, user_id: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class SetTypingRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class SetTypingResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class MarkReadRequest(_message.Message):
    __slots__ = ("conversation_id",)
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    def __init__(self, conversation_id: _Optional[str] = ...) -> None: ...

class MarkReadResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SetMutedRequest(_message.Message):
    __slots__ = ("conversation_id", "muted")
    CONVERSATION_ID_FIELD_NUMBER: _ClassVar[int]
    MUTED_FIELD_NUMBER: _ClassVar[int]
    conversation_id: str
    muted: bool
    def __init__(self, conversation_id: _Optional[str] = ..., muted: bool = ...) -> None: ...

class SetMutedResponse(_message.Message):
    __slots__ = ("conversation",)
    CONVERSATION_FIELD_NUMBER: _ClassVar[int]
    conversation: Conversation
    def __init__(self, conversation: _Optional[_Union[Conversation, _Mapping]] = ...) -> None: ...

class StartAppLoginRequest(_message.Message):
    __slots__ = ("app_id", "return_to")
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    RETURN_TO_FIELD_NUMBER: _ClassVar[int]
    app_id: str
    return_to: str
    def __init__(self, app_id: _Optional[str] = ..., return_to: _Optional[str] = ...) -> None: ...

class StartAppLoginResponse(_message.Message):
    __slots__ = ("url",)
    URL_FIELD_NUMBER: _ClassVar[int]
    url: str
    def __init__(self, url: _Optional[str] = ...) -> None: ...

class ListAppAccountsRequest(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class ListAppAccountsResponse(_message.Message):
    __slots__ = ("accounts",)
    ACCOUNTS_FIELD_NUMBER: _ClassVar[int]
    accounts: _containers.RepeatedCompositeFieldContainer[_apps_pb2.AppAccount]
    def __init__(self, accounts: _Optional[_Iterable[_Union[_apps_pb2.AppAccount, _Mapping]]] = ...) -> None: ...

class SignOutOfAppRequest(_message.Message):
    __slots__ = ("app_id",)
    APP_ID_FIELD_NUMBER: _ClassVar[int]
    app_id: str
    def __init__(self, app_id: _Optional[str] = ...) -> None: ...

class SignOutOfAppResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
