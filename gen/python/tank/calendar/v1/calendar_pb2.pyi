from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf.internal import enum_type_wrapper as _enum_type_wrapper
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class EventKind(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    EVENT_KIND_UNSPECIFIED: _ClassVar[EventKind]
    EVENT_KIND_APPOINTMENT: _ClassVar[EventKind]
    EVENT_KIND_OUT_OF_OFFICE: _ClassVar[EventKind]
    EVENT_KIND_REMINDER: _ClassVar[EventKind]
    EVENT_KIND_MEETING: _ClassVar[EventKind]

class Availability(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AVAILABILITY_UNSPECIFIED: _ClassVar[Availability]
    AVAILABILITY_BUSY: _ClassVar[Availability]
    AVAILABILITY_FREE: _ClassVar[Availability]
    AVAILABILITY_TENTATIVE: _ClassVar[Availability]
    AVAILABILITY_OUT_OF_OFFICE: _ClassVar[Availability]

class Audience(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    AUDIENCE_UNSPECIFIED: _ClassVar[Audience]
    AUDIENCE_NONE: _ClassVar[Audience]
    AUDIENCE_CHANNEL: _ClassVar[Audience]
    AUDIENCE_PEOPLE: _ClassVar[Audience]

class Response(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    RESPONSE_UNSPECIFIED: _ClassVar[Response]
    RESPONSE_ACCEPTED: _ClassVar[Response]
    RESPONSE_TENTATIVE: _ClassVar[Response]
    RESPONSE_DECLINED: _ClassVar[Response]

class Frequency(int, metaclass=_enum_type_wrapper.EnumTypeWrapper):
    __slots__ = ()
    FREQUENCY_UNSPECIFIED: _ClassVar[Frequency]
    FREQUENCY_DAILY: _ClassVar[Frequency]
    FREQUENCY_WEEKLY: _ClassVar[Frequency]
    FREQUENCY_MONTHLY: _ClassVar[Frequency]
    FREQUENCY_YEARLY: _ClassVar[Frequency]
    FREQUENCY_WEEKDAYS: _ClassVar[Frequency]
EVENT_KIND_UNSPECIFIED: EventKind
EVENT_KIND_APPOINTMENT: EventKind
EVENT_KIND_OUT_OF_OFFICE: EventKind
EVENT_KIND_REMINDER: EventKind
EVENT_KIND_MEETING: EventKind
AVAILABILITY_UNSPECIFIED: Availability
AVAILABILITY_BUSY: Availability
AVAILABILITY_FREE: Availability
AVAILABILITY_TENTATIVE: Availability
AVAILABILITY_OUT_OF_OFFICE: Availability
AUDIENCE_UNSPECIFIED: Audience
AUDIENCE_NONE: Audience
AUDIENCE_CHANNEL: Audience
AUDIENCE_PEOPLE: Audience
RESPONSE_UNSPECIFIED: Response
RESPONSE_ACCEPTED: Response
RESPONSE_TENTATIVE: Response
RESPONSE_DECLINED: Response
FREQUENCY_UNSPECIFIED: Frequency
FREQUENCY_DAILY: Frequency
FREQUENCY_WEEKLY: Frequency
FREQUENCY_MONTHLY: Frequency
FREQUENCY_YEARLY: Frequency
FREQUENCY_WEEKDAYS: Frequency

class Recurrence(_message.Message):
    __slots__ = ("frequency", "interval", "until")
    FREQUENCY_FIELD_NUMBER: _ClassVar[int]
    INTERVAL_FIELD_NUMBER: _ClassVar[int]
    UNTIL_FIELD_NUMBER: _ClassVar[int]
    frequency: Frequency
    interval: int
    until: _timestamp_pb2.Timestamp
    def __init__(self, frequency: _Optional[_Union[Frequency, str]] = ..., interval: _Optional[int] = ..., until: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class Attendee(_message.Message):
    __slots__ = ("user_id", "response")
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    user_id: str
    response: Response
    def __init__(self, user_id: _Optional[str] = ..., response: _Optional[_Union[Response, str]] = ...) -> None: ...

class Guest(_message.Message):
    __slots__ = ("id", "email", "name")
    ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    email: str
    name: str
    def __init__(self, id: _Optional[str] = ..., email: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class GuestInvite(_message.Message):
    __slots__ = ("email", "name")
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    email: str
    name: str
    def __init__(self, email: _Optional[str] = ..., name: _Optional[str] = ...) -> None: ...

class CalendarEvent(_message.Message):
    __slots__ = ("id", "workspace_id", "organizer_id", "kind", "title", "description", "location", "starts_at", "ends_at", "all_day", "availability", "audience", "channel_id", "attendees", "think_tank", "scheduled_id", "think_tank_id", "neural_enabled", "recurrence", "my_response", "occurrence_start", "time_zone", "cancelled", "reminder_minutes", "guests", "notes_canvas_id", "agenda")
    ID_FIELD_NUMBER: _ClassVar[int]
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    ORGANIZER_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    STARTS_AT_FIELD_NUMBER: _ClassVar[int]
    ENDS_AT_FIELD_NUMBER: _ClassVar[int]
    ALL_DAY_FIELD_NUMBER: _ClassVar[int]
    AVAILABILITY_FIELD_NUMBER: _ClassVar[int]
    AUDIENCE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    ATTENDEES_FIELD_NUMBER: _ClassVar[int]
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    SCHEDULED_ID_FIELD_NUMBER: _ClassVar[int]
    THINK_TANK_ID_FIELD_NUMBER: _ClassVar[int]
    NEURAL_ENABLED_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_FIELD_NUMBER: _ClassVar[int]
    MY_RESPONSE_FIELD_NUMBER: _ClassVar[int]
    OCCURRENCE_START_FIELD_NUMBER: _ClassVar[int]
    TIME_ZONE_FIELD_NUMBER: _ClassVar[int]
    CANCELLED_FIELD_NUMBER: _ClassVar[int]
    REMINDER_MINUTES_FIELD_NUMBER: _ClassVar[int]
    GUESTS_FIELD_NUMBER: _ClassVar[int]
    NOTES_CANVAS_ID_FIELD_NUMBER: _ClassVar[int]
    AGENDA_FIELD_NUMBER: _ClassVar[int]
    id: str
    workspace_id: str
    organizer_id: str
    kind: EventKind
    title: str
    description: str
    location: str
    starts_at: _timestamp_pb2.Timestamp
    ends_at: _timestamp_pb2.Timestamp
    all_day: bool
    availability: Availability
    audience: Audience
    channel_id: str
    attendees: _containers.RepeatedCompositeFieldContainer[Attendee]
    think_tank: bool
    scheduled_id: str
    think_tank_id: str
    neural_enabled: bool
    recurrence: Recurrence
    my_response: Response
    occurrence_start: _timestamp_pb2.Timestamp
    time_zone: str
    cancelled: bool
    reminder_minutes: _containers.RepeatedScalarFieldContainer[int]
    guests: _containers.RepeatedCompositeFieldContainer[Guest]
    notes_canvas_id: str
    agenda: _containers.RepeatedCompositeFieldContainer[AgendaEntry]
    def __init__(self, id: _Optional[str] = ..., workspace_id: _Optional[str] = ..., organizer_id: _Optional[str] = ..., kind: _Optional[_Union[EventKind, str]] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., location: _Optional[str] = ..., starts_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ends_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., all_day: bool = ..., availability: _Optional[_Union[Availability, str]] = ..., audience: _Optional[_Union[Audience, str]] = ..., channel_id: _Optional[str] = ..., attendees: _Optional[_Iterable[_Union[Attendee, _Mapping]]] = ..., think_tank: bool = ..., scheduled_id: _Optional[str] = ..., think_tank_id: _Optional[str] = ..., neural_enabled: bool = ..., recurrence: _Optional[_Union[Recurrence, _Mapping]] = ..., my_response: _Optional[_Union[Response, str]] = ..., occurrence_start: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., time_zone: _Optional[str] = ..., cancelled: bool = ..., reminder_minutes: _Optional[_Iterable[int]] = ..., guests: _Optional[_Iterable[_Union[Guest, _Mapping]]] = ..., notes_canvas_id: _Optional[str] = ..., agenda: _Optional[_Iterable[_Union[AgendaEntry, _Mapping]]] = ...) -> None: ...

class AgendaEntry(_message.Message):
    __slots__ = ("title", "minutes")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    MINUTES_FIELD_NUMBER: _ClassVar[int]
    title: str
    minutes: int
    def __init__(self, title: _Optional[str] = ..., minutes: _Optional[int] = ...) -> None: ...

class CreateEventRequest(_message.Message):
    __slots__ = ("workspace_id", "kind", "title", "description", "location", "starts_at", "ends_at", "all_day", "availability", "audience", "channel_id", "attendee_ids", "think_tank", "neural_enabled", "recurrence", "time_zone", "reminder_minutes", "guests", "agenda")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    STARTS_AT_FIELD_NUMBER: _ClassVar[int]
    ENDS_AT_FIELD_NUMBER: _ClassVar[int]
    ALL_DAY_FIELD_NUMBER: _ClassVar[int]
    AVAILABILITY_FIELD_NUMBER: _ClassVar[int]
    AUDIENCE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    ATTENDEE_IDS_FIELD_NUMBER: _ClassVar[int]
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    NEURAL_ENABLED_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_FIELD_NUMBER: _ClassVar[int]
    TIME_ZONE_FIELD_NUMBER: _ClassVar[int]
    REMINDER_MINUTES_FIELD_NUMBER: _ClassVar[int]
    GUESTS_FIELD_NUMBER: _ClassVar[int]
    AGENDA_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    kind: EventKind
    title: str
    description: str
    location: str
    starts_at: _timestamp_pb2.Timestamp
    ends_at: _timestamp_pb2.Timestamp
    all_day: bool
    availability: Availability
    audience: Audience
    channel_id: str
    attendee_ids: _containers.RepeatedScalarFieldContainer[str]
    think_tank: bool
    neural_enabled: bool
    recurrence: Recurrence
    time_zone: str
    reminder_minutes: _containers.RepeatedScalarFieldContainer[int]
    guests: _containers.RepeatedCompositeFieldContainer[GuestInvite]
    agenda: _containers.RepeatedCompositeFieldContainer[AgendaEntry]
    def __init__(self, workspace_id: _Optional[str] = ..., kind: _Optional[_Union[EventKind, str]] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., location: _Optional[str] = ..., starts_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ends_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., all_day: bool = ..., availability: _Optional[_Union[Availability, str]] = ..., audience: _Optional[_Union[Audience, str]] = ..., channel_id: _Optional[str] = ..., attendee_ids: _Optional[_Iterable[str]] = ..., think_tank: bool = ..., neural_enabled: bool = ..., recurrence: _Optional[_Union[Recurrence, _Mapping]] = ..., time_zone: _Optional[str] = ..., reminder_minutes: _Optional[_Iterable[int]] = ..., guests: _Optional[_Iterable[_Union[GuestInvite, _Mapping]]] = ..., agenda: _Optional[_Iterable[_Union[AgendaEntry, _Mapping]]] = ...) -> None: ...

class CreateEventResponse(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: CalendarEvent
    def __init__(self, event: _Optional[_Union[CalendarEvent, _Mapping]] = ...) -> None: ...

class UpdateEventRequest(_message.Message):
    __slots__ = ("event_id", "kind", "title", "description", "location", "starts_at", "ends_at", "all_day", "availability", "audience", "channel_id", "attendee_ids", "think_tank", "neural_enabled", "recurrence", "time_zone", "reminder_minutes", "guests", "agenda")
    EVENT_ID_FIELD_NUMBER: _ClassVar[int]
    KIND_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    STARTS_AT_FIELD_NUMBER: _ClassVar[int]
    ENDS_AT_FIELD_NUMBER: _ClassVar[int]
    ALL_DAY_FIELD_NUMBER: _ClassVar[int]
    AVAILABILITY_FIELD_NUMBER: _ClassVar[int]
    AUDIENCE_FIELD_NUMBER: _ClassVar[int]
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    ATTENDEE_IDS_FIELD_NUMBER: _ClassVar[int]
    THINK_TANK_FIELD_NUMBER: _ClassVar[int]
    NEURAL_ENABLED_FIELD_NUMBER: _ClassVar[int]
    RECURRENCE_FIELD_NUMBER: _ClassVar[int]
    TIME_ZONE_FIELD_NUMBER: _ClassVar[int]
    REMINDER_MINUTES_FIELD_NUMBER: _ClassVar[int]
    GUESTS_FIELD_NUMBER: _ClassVar[int]
    AGENDA_FIELD_NUMBER: _ClassVar[int]
    event_id: str
    kind: EventKind
    title: str
    description: str
    location: str
    starts_at: _timestamp_pb2.Timestamp
    ends_at: _timestamp_pb2.Timestamp
    all_day: bool
    availability: Availability
    audience: Audience
    channel_id: str
    attendee_ids: _containers.RepeatedScalarFieldContainer[str]
    think_tank: bool
    neural_enabled: bool
    recurrence: Recurrence
    time_zone: str
    reminder_minutes: _containers.RepeatedScalarFieldContainer[int]
    guests: _containers.RepeatedCompositeFieldContainer[GuestInvite]
    agenda: _containers.RepeatedCompositeFieldContainer[AgendaEntry]
    def __init__(self, event_id: _Optional[str] = ..., kind: _Optional[_Union[EventKind, str]] = ..., title: _Optional[str] = ..., description: _Optional[str] = ..., location: _Optional[str] = ..., starts_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., ends_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., all_day: bool = ..., availability: _Optional[_Union[Availability, str]] = ..., audience: _Optional[_Union[Audience, str]] = ..., channel_id: _Optional[str] = ..., attendee_ids: _Optional[_Iterable[str]] = ..., think_tank: bool = ..., neural_enabled: bool = ..., recurrence: _Optional[_Union[Recurrence, _Mapping]] = ..., time_zone: _Optional[str] = ..., reminder_minutes: _Optional[_Iterable[int]] = ..., guests: _Optional[_Iterable[_Union[GuestInvite, _Mapping]]] = ..., agenda: _Optional[_Iterable[_Union[AgendaEntry, _Mapping]]] = ...) -> None: ...

class UpdateEventResponse(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: CalendarEvent
    def __init__(self, event: _Optional[_Union[CalendarEvent, _Mapping]] = ...) -> None: ...

class CancelEventRequest(_message.Message):
    __slots__ = ("event_id",)
    EVENT_ID_FIELD_NUMBER: _ClassVar[int]
    event_id: str
    def __init__(self, event_id: _Optional[str] = ...) -> None: ...

class CancelEventResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class GetEventRequest(_message.Message):
    __slots__ = ("event_id",)
    EVENT_ID_FIELD_NUMBER: _ClassVar[int]
    event_id: str
    def __init__(self, event_id: _Optional[str] = ...) -> None: ...

class GetEventResponse(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: CalendarEvent
    def __init__(self, event: _Optional[_Union[CalendarEvent, _Mapping]] = ...) -> None: ...

class ListEventsRequest(_message.Message):
    __slots__ = ("workspace_id", "to")
    WORKSPACE_ID_FIELD_NUMBER: _ClassVar[int]
    FROM_FIELD_NUMBER: _ClassVar[int]
    TO_FIELD_NUMBER: _ClassVar[int]
    workspace_id: str
    to: _timestamp_pb2.Timestamp
    def __init__(self, workspace_id: _Optional[str] = ..., to: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ..., **kwargs) -> None: ...

class ListEventsResponse(_message.Message):
    __slots__ = ("events",)
    EVENTS_FIELD_NUMBER: _ClassVar[int]
    events: _containers.RepeatedCompositeFieldContainer[CalendarEvent]
    def __init__(self, events: _Optional[_Iterable[_Union[CalendarEvent, _Mapping]]] = ...) -> None: ...

class RespondToEventRequest(_message.Message):
    __slots__ = ("event_id", "response")
    EVENT_ID_FIELD_NUMBER: _ClassVar[int]
    RESPONSE_FIELD_NUMBER: _ClassVar[int]
    event_id: str
    response: Response
    def __init__(self, event_id: _Optional[str] = ..., response: _Optional[_Union[Response, str]] = ...) -> None: ...

class RespondToEventResponse(_message.Message):
    __slots__ = ("event",)
    EVENT_FIELD_NUMBER: _ClassVar[int]
    event: CalendarEvent
    def __init__(self, event: _Optional[_Union[CalendarEvent, _Mapping]] = ...) -> None: ...
