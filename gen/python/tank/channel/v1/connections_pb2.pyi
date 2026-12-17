from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class ConnectionRole(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONNECTION_ROLE_UNSPECIFIED: _ClassVar[ConnectionRole]
    CONNECTION_ROLE_VIEW: _ClassVar[ConnectionRole]
    CONNECTION_ROLE_CONTRIBUTE: _ClassVar[ConnectionRole]
    CONNECTION_ROLE_MANAGE: _ClassVar[ConnectionRole]

class ConnectionStatus(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    CONNECTION_STATUS_UNSPECIFIED: _ClassVar[ConnectionStatus]
    CONNECTION_STATUS_PENDING: _ClassVar[ConnectionStatus]
    CONNECTION_STATUS_ACTIVE: _ClassVar[ConnectionStatus]
    CONNECTION_STATUS_REVOKED: _ClassVar[ConnectionStatus]
    CONNECTION_STATUS_DECLINED: _ClassVar[ConnectionStatus]
CONNECTION_ROLE_UNSPECIFIED: ConnectionRole
CONNECTION_ROLE_VIEW: ConnectionRole
CONNECTION_ROLE_CONTRIBUTE: ConnectionRole
CONNECTION_ROLE_MANAGE: ConnectionRole
CONNECTION_STATUS_UNSPECIFIED: ConnectionStatus
CONNECTION_STATUS_PENDING: ConnectionStatus
CONNECTION_STATUS_ACTIVE: ConnectionStatus
CONNECTION_STATUS_REVOKED: ConnectionStatus
CONNECTION_STATUS_DECLINED: ConnectionStatus

class ChannelConnection(_message.Message):
    __slots__ = ("id", "channel_id", "channel_name", "host_workspace_id", "host_workspace_name", "guest_workspace_id", "guest_workspace_name", "role", "status", "invited_by", "invited_email", "all_members", "member_ids", "created_at", "accepted_at", "revoked_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_NAME_FIELD_NUMBER: _ClassVar[int]
    HOST_WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    HOST_WORKSPACE_NAME_FIELD_NUMBER: _ClassVar[int]
    GUEST_WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_WORKSPACE_NAME_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    INVITED_BY_FIELD_NUMBER: _ClassVar[int]
    INVITED_EMAIL_FIELD_NUMBER: _ClassVar[int]
    ALL_MEMBERS_FIELD_NUMBER: _ClassVar[int]
    MEMBER_IDS_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    ACCEPTED_AT_FIELD_NUMBER: _ClassVar[int]
    REVOKED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    channel_id: str
    channel_name: str
    host_workspace_id: str
    host_workspace_name: str
    guest_workspace_id: str
    guest_workspace_name: str
    role: ConnectionRole
    status: ConnectionStatus
    invited_by: str
    invited_email: str
    all_members: bool
    member_ids: _containers.RepeatedScalarFieldContainer[str]
    created_at: _timestamp_pb2.Timestamp
    accepted_at: _timestamp_pb2.Timestamp
    revoked_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., channel_id: _Optional[str] = ..., channel_name: _Optional[str] = ..., host_workspace_id: _Optional[str] = ..., host_workspace_name: _Optional[str] = ..., guest_workspace_id: _Optional[str] = ..., guest_workspace_name: _Optional[str] = ..., role: _Optional[_Union[ConnectionRole, str]] = ..., status: _Optional[_Union[ConnectionStatus, str]] = ..., invited_by: _Optional[str] = ..., invited_email: _Optional[str] = ..., all_members: bool = ..., member_ids: _Optional[_Iterable[str]] = ..., created_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., accepted_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., revoked_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ConnectWorkspaceRequest(_message.Message):
    __slots__ = ("channel_id", "guest_workspace_id", "email", "role")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    GUEST_WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    guest_workspace_id: str
    email: str
    role: ConnectionRole
    def __init__(self, channel_id: _Optional[str] = ..., guest_workspace_id: _Optional[str] = ..., email: _Optional[str] = ..., role: _Optional[_Union[ConnectionRole, str]] = ...) -> None: ...

class ConnectWorkspaceResponse(_message.Message):
    __slots__ = ("connection",)
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    connection: ChannelConnection
    def __init__(self, connection: _Optional[_Union[ChannelConnection, _Mapping]] = ...) -> None: ...

class AcceptConnectionRequest(_message.Message):
    __slots__ = ("connection_id", "all_members", "member_ids")
    CONNECTION_ID_FIELD_NUMBER: _ClassVar[int]
    ALL_MEMBERS_FIELD_NUMBER: _ClassVar[int]
    MEMBER_IDS_FIELD_NUMBER: _ClassVar[int]
    connection_id: str
    all_members: bool
    member_ids: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, connection_id: _Optional[str] = ..., all_members: bool = ..., member_ids: _Optional[_Iterable[str]] = ...) -> None: ...

class AcceptConnectionResponse(_message.Message):
    __slots__ = ("connection",)
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    connection: ChannelConnection
    def __init__(self, connection: _Optional[_Union[ChannelConnection, _Mapping]] = ...) -> None: ...

class DeclineConnectionRequest(_message.Message):
    __slots__ = ("connection_id",)
    CONNECTION_ID_FIELD_NUMBER: _ClassVar[int]
    connection_id: str
    def __init__(self, connection_id: _Optional[str] = ...) -> None: ...

class DeclineConnectionResponse(_message.Message):
    __slots__ = ("connection",)
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    connection: ChannelConnection
    def __init__(self, connection: _Optional[_Union[ChannelConnection, _Mapping]] = ...) -> None: ...

class UpdateConnectionRequest(_message.Message):
    __slots__ = ("connection_id", "role", "all_members", "member_ids", "fields")
    CONNECTION_ID_FIELD_NUMBER: _ClassVar[int]
    ROLE_FIELD_NUMBER: _ClassVar[int]
    ALL_MEMBERS_FIELD_NUMBER: _ClassVar[int]
    MEMBER_IDS_FIELD_NUMBER: _ClassVar[int]
    FIELDS_FIELD_NUMBER: _ClassVar[int]
    connection_id: str
    role: ConnectionRole
    all_members: bool
    member_ids: _containers.RepeatedScalarFieldContainer[str]
    fields: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, connection_id: _Optional[str] = ..., role: _Optional[_Union[ConnectionRole, str]] = ..., all_members: bool = ..., member_ids: _Optional[_Iterable[str]] = ..., fields: _Optional[_Iterable[str]] = ...) -> None: ...

class UpdateConnectionResponse(_message.Message):
    __slots__ = ("connection",)
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    connection: ChannelConnection
    def __init__(self, connection: _Optional[_Union[ChannelConnection, _Mapping]] = ...) -> None: ...

class RevokeConnectionRequest(_message.Message):
    __slots__ = ("connection_id",)
    CONNECTION_ID_FIELD_NUMBER: _ClassVar[int]
    connection_id: str
    def __init__(self, connection_id: _Optional[str] = ...) -> None: ...

class RevokeConnectionResponse(_message.Message):
    __slots__ = ("connection",)
    CONNECTION_FIELD_NUMBER: _ClassVar[int]
    connection: ChannelConnection
    def __init__(self, connection: _Optional[_Union[ChannelConnection, _Mapping]] = ...) -> None: ...

class ListConnectionsRequest(_message.Message):
    __slots__ = ("workspace_id", "channel_id")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    channel_id: str
    def __init__(self, workspace_id: _Optional[str] = ..., channel_id: _Optional[str] = ...) -> None: ...

class ListConnectionsResponse(_message.Message):
    __slots__ = ("hosted", "guest_of")
    HOSTED_FIELD_NUMBER: _ClassVar[int]
    GUEST_OF_FIELD_NUMBER: _ClassVar[int]
    hosted: _containers.RepeatedCompositeFieldContainer[ChannelConnection]
    guest_of: _containers.RepeatedCompositeFieldContainer[ChannelConnection]
    def __init__(self, hosted: _Optional[_Iterable[_Union[ChannelConnection, _Mapping]]] = ..., guest_of: _Optional[_Iterable[_Union[ChannelConnection, _Mapping]]] = ...) -> None: ...
