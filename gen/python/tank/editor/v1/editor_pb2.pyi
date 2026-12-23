from google.protobuf import timestamp_pb2 as _timestamp_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from typing import ClassVar as _ClassVar, Iterable as _Iterable, Mapping as _Mapping, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class Repo(_message.Message):
    __slots__ = ("name", "default_branch", "bound")
    NAME_FIELD_NUMBER: _ClassVar[int]
    DEFAULT_BRANCH_FIELD_NUMBER: _ClassVar[int]
    BOUND_FIELD_NUMBER: _ClassVar[int]
    name: str
    default_branch: str
    bound: bool
    def __init__(self, name: _Optional[str] = ..., default_branch: _Optional[str] = ..., bound: bool = ...) -> None: ...

class ListReposRequest(_message.Message):
    __slots__ = ("channel_id",)
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    def __init__(self, channel_id: _Optional[str] = ...) -> None: ...

class ListReposResponse(_message.Message):
    __slots__ = ("repos", "connected")
    REPOS_FIELD_NUMBER: _ClassVar[int]
    CONNECTED_FIELD_NUMBER: _ClassVar[int]
    repos: _containers.RepeatedCompositeFieldContainer[Repo]
    connected: bool
    def __init__(self, repos: _Optional[_Iterable[_Union[Repo, _Mapping]]] = ..., connected: bool = ...) -> None: ...

class Branch(_message.Message):
    __slots__ = ("name", "sha", "is_default")
    NAME_FIELD_NUMBER: _ClassVar[int]
    SHA_FIELD_NUMBER: _ClassVar[int]
    IS_DEFAULT_FIELD_NUMBER: _ClassVar[int]
    name: str
    sha: str
    is_default: bool
    def __init__(self, name: _Optional[str] = ..., sha: _Optional[str] = ..., is_default: bool = ...) -> None: ...

class ListBranchesRequest(_message.Message):
    __slots__ = ("channel_id", "repo")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ...) -> None: ...

class ListBranchesResponse(_message.Message):
    __slots__ = ("branches", "status", "reason")
    BRANCHES_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    branches: _containers.RepeatedCompositeFieldContainer[Branch]
    status: str
    reason: str
    def __init__(self, branches: _Optional[_Iterable[_Union[Branch, _Mapping]]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class ListFilesRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ...) -> None: ...

class ListFilesResponse(_message.Message):
    __slots__ = ("sha", "paths", "truncated", "status", "reason")
    SHA_FIELD_NUMBER: _ClassVar[int]
    PATHS_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    sha: str
    paths: _containers.RepeatedScalarFieldContainer[str]
    truncated: bool
    status: str
    reason: str
    def __init__(self, sha: _Optional[str] = ..., paths: _Optional[_Iterable[str]] = ..., truncated: bool = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class ReadFileRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ...) -> None: ...

class ReadFileResponse(_message.Message):
    __slots__ = ("sha", "content", "truncated", "status", "reason")
    SHA_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    TRUNCATED_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    sha: str
    content: bytes
    truncated: bool
    status: str
    reason: str
    def __init__(self, sha: _Optional[str] = ..., content: _Optional[bytes] = ..., truncated: bool = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class SearchCodeRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "query")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    QUERY_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    query: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., query: _Optional[str] = ...) -> None: ...

class SearchHit(_message.Message):
    __slots__ = ("path", "fragments")
    PATH_FIELD_NUMBER: _ClassVar[int]
    FRAGMENTS_FIELD_NUMBER: _ClassVar[int]
    path: str
    fragments: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, path: _Optional[str] = ..., fragments: _Optional[_Iterable[str]] = ...) -> None: ...

class SearchCodeResponse(_message.Message):
    __slots__ = ("hits", "total", "status", "reason")
    HITS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    hits: _containers.RepeatedCompositeFieldContainer[SearchHit]
    total: int
    status: str
    reason: str
    def __init__(self, hits: _Optional[_Iterable[_Union[SearchHit, _Mapping]]] = ..., total: _Optional[int] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class FileChange(_message.Message):
    __slots__ = ("path", "content", "delete")
    PATH_FIELD_NUMBER: _ClassVar[int]
    CONTENT_FIELD_NUMBER: _ClassVar[int]
    DELETE_FIELD_NUMBER: _ClassVar[int]
    path: str
    content: bytes
    delete: bool
    def __init__(self, path: _Optional[str] = ..., content: _Optional[bytes] = ..., delete: bool = ...) -> None: ...

class SaveFilesRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "branch", "message", "files", "expected_sha")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    FILES_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_SHA_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    branch: str
    message: str
    files: _containers.RepeatedCompositeFieldContainer[FileChange]
    expected_sha: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ..., message: _Optional[str] = ..., files: _Optional[_Iterable[_Union[FileChange, _Mapping]]] = ..., expected_sha: _Optional[str] = ...) -> None: ...

class SaveFilesResponse(_message.Message):
    __slots__ = ("sha", "branch", "base_branch")
    SHA_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    BASE_BRANCH_FIELD_NUMBER: _ClassVar[int]
    sha: str
    branch: str
    base_branch: str
    def __init__(self, sha: _Optional[str] = ..., branch: _Optional[str] = ..., base_branch: _Optional[str] = ...) -> None: ...

class ChangedFile(_message.Message):
    __slots__ = ("path", "status", "additions", "deletions", "patch", "previous_path")
    PATH_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    ADDITIONS_FIELD_NUMBER: _ClassVar[int]
    DELETIONS_FIELD_NUMBER: _ClassVar[int]
    PATCH_FIELD_NUMBER: _ClassVar[int]
    PREVIOUS_PATH_FIELD_NUMBER: _ClassVar[int]
    path: str
    status: str
    additions: int
    deletions: int
    patch: str
    previous_path: str
    def __init__(self, path: _Optional[str] = ..., status: _Optional[str] = ..., additions: _Optional[int] = ..., deletions: _Optional[int] = ..., patch: _Optional[str] = ..., previous_path: _Optional[str] = ...) -> None: ...

class CompareRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "head", "base")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    HEAD_FIELD_NUMBER: _ClassVar[int]
    BASE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    head: str
    base: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., head: _Optional[str] = ..., base: _Optional[str] = ...) -> None: ...

class CompareResponse(_message.Message):
    __slots__ = ("files", "ahead_by", "behind_by", "status", "reason")
    FILES_FIELD_NUMBER: _ClassVar[int]
    AHEAD_BY_FIELD_NUMBER: _ClassVar[int]
    BEHIND_BY_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    files: _containers.RepeatedCompositeFieldContainer[ChangedFile]
    ahead_by: int
    behind_by: int
    status: str
    reason: str
    def __init__(self, files: _Optional[_Iterable[_Union[ChangedFile, _Mapping]]] = ..., ahead_by: _Optional[int] = ..., behind_by: _Optional[int] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class Commit(_message.Message):
    __slots__ = ("sha", "message", "author", "at")
    SHA_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    AUTHOR_FIELD_NUMBER: _ClassVar[int]
    AT_FIELD_NUMBER: _ClassVar[int]
    sha: str
    message: str
    author: str
    at: _timestamp_pb2.Timestamp
    def __init__(self, sha: _Optional[str] = ..., message: _Optional[str] = ..., author: _Optional[str] = ..., at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class ListCommitsRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path", "limit")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    LIMIT_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    limit: int
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ..., limit: _Optional[int] = ...) -> None: ...

class ListCommitsResponse(_message.Message):
    __slots__ = ("commits", "status", "reason")
    COMMITS_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    commits: _containers.RepeatedCompositeFieldContainer[Commit]
    status: str
    reason: str
    def __init__(self, commits: _Optional[_Iterable[_Union[Commit, _Mapping]]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class BlameRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "ref", "path")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    REF_FIELD_NUMBER: _ClassVar[int]
    PATH_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    ref: str
    path: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., ref: _Optional[str] = ..., path: _Optional[str] = ...) -> None: ...

class BlameRange(_message.Message):
    __slots__ = ("start_line", "end_line", "commit", "age")
    START_LINE_FIELD_NUMBER: _ClassVar[int]
    END_LINE_FIELD_NUMBER: _ClassVar[int]
    COMMIT_FIELD_NUMBER: _ClassVar[int]
    AGE_FIELD_NUMBER: _ClassVar[int]
    start_line: int
    end_line: int
    commit: Commit
    age: int
    def __init__(self, start_line: _Optional[int] = ..., end_line: _Optional[int] = ..., commit: _Optional[_Union[Commit, _Mapping]] = ..., age: _Optional[int] = ...) -> None: ...

class BlameResponse(_message.Message):
    __slots__ = ("ranges", "status", "reason")
    RANGES_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    ranges: _containers.RepeatedCompositeFieldContainer[BlameRange]
    status: str
    reason: str
    def __init__(self, ranges: _Optional[_Iterable[_Union[BlameRange, _Mapping]]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class OpenPullRequestRequest(_message.Message):
    __slots__ = ("channel_id", "repo", "branch", "title", "body")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    TITLE_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    repo: str
    branch: str
    title: str
    body: str
    def __init__(self, channel_id: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ..., title: _Optional[str] = ..., body: _Optional[str] = ...) -> None: ...

class OpenPullRequestResponse(_message.Message):
    __slots__ = ("number", "url", "existed")
    NUMBER_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    EXISTED_FIELD_NUMBER: _ClassVar[int]
    number: int
    url: str
    existed: bool
    def __init__(self, number: _Optional[int] = ..., url: _Optional[str] = ..., existed: bool = ...) -> None: ...

class Sandbox(_message.Message):
    __slots__ = ("id", "repo", "branch", "state", "reason", "preview_url", "setup", "started_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    PREVIEW_URL_FIELD_NUMBER: _ClassVar[int]
    SETUP_FIELD_NUMBER: _ClassVar[int]
    STARTED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    repo: str
    branch: str
    state: str
    reason: str
    preview_url: str
    setup: str
    started_at: _timestamp_pb2.Timestamp
    def __init__(self, id: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ..., state: _Optional[str] = ..., reason: _Optional[str] = ..., preview_url: _Optional[str] = ..., setup: _Optional[str] = ..., started_at: _Optional[_Union[_timestamp_pb2.Timestamp, _Mapping]] = ...) -> None: ...

class OpenSandboxRequest(_message.Message):
    __slots__ = ("channel_id", "thread_root_id", "repo", "branch")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    THREAD_ROOT_ID_FIELD_NUMBER: _ClassVar[int]
    REPO_FIELD_NUMBER: _ClassVar[int]
    BRANCH_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    thread_root_id: str
    repo: str
    branch: str
    def __init__(self, channel_id: _Optional[str] = ..., thread_root_id: _Optional[str] = ..., repo: _Optional[str] = ..., branch: _Optional[str] = ...) -> None: ...

class OpenSandboxResponse(_message.Message):
    __slots__ = ("sandbox", "status", "reason")
    SANDBOX_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    sandbox: Sandbox
    status: str
    reason: str
    def __init__(self, sandbox: _Optional[_Union[Sandbox, _Mapping]] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ...) -> None: ...

class GetSandboxRequest(_message.Message):
    __slots__ = ("channel_id", "sandbox_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    sandbox_id: str
    def __init__(self, channel_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ...) -> None: ...

class GetSandboxResponse(_message.Message):
    __slots__ = ("sandbox",)
    SANDBOX_FIELD_NUMBER: _ClassVar[int]
    sandbox: Sandbox
    def __init__(self, sandbox: _Optional[_Union[Sandbox, _Mapping]] = ...) -> None: ...

class StopSandboxRequest(_message.Message):
    __slots__ = ("channel_id", "sandbox_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    sandbox_id: str
    def __init__(self, channel_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ...) -> None: ...

class StopSandboxResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class OpenTerminalRequest(_message.Message):
    __slots__ = ("channel_id", "sandbox_id", "cols", "rows", "terminal_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    COLS_FIELD_NUMBER: _ClassVar[int]
    ROWS_FIELD_NUMBER: _ClassVar[int]
    TERMINAL_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    sandbox_id: str
    cols: int
    rows: int
    terminal_id: str
    def __init__(self, channel_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., cols: _Optional[int] = ..., rows: _Optional[int] = ..., terminal_id: _Optional[str] = ...) -> None: ...

class OpenTerminalResponse(_message.Message):
    __slots__ = ("terminal_id", "data", "exited", "exit_code")
    TERMINAL_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    EXITED_FIELD_NUMBER: _ClassVar[int]
    EXIT_CODE_FIELD_NUMBER: _ClassVar[int]
    terminal_id: str
    data: bytes
    exited: bool
    exit_code: int
    def __init__(self, terminal_id: _Optional[str] = ..., data: _Optional[bytes] = ..., exited: bool = ..., exit_code: _Optional[int] = ...) -> None: ...

class WriteTerminalRequest(_message.Message):
    __slots__ = ("channel_id", "sandbox_id", "terminal_id", "data", "cols", "rows")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    TERMINAL_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    COLS_FIELD_NUMBER: _ClassVar[int]
    ROWS_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    sandbox_id: str
    terminal_id: str
    data: bytes
    cols: int
    rows: int
    def __init__(self, channel_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., terminal_id: _Optional[str] = ..., data: _Optional[bytes] = ..., cols: _Optional[int] = ..., rows: _Optional[int] = ...) -> None: ...

class WriteTerminalResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...

class SandboxTool(_message.Message):
    __slots__ = ("protocol", "language", "command", "languages")
    PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    COMMAND_FIELD_NUMBER: _ClassVar[int]
    LANGUAGES_FIELD_NUMBER: _ClassVar[int]
    protocol: str
    language: str
    command: str
    languages: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, protocol: _Optional[str] = ..., language: _Optional[str] = ..., command: _Optional[str] = ..., languages: _Optional[_Iterable[str]] = ...) -> None: ...

class ListSandboxToolsRequest(_message.Message):
    __slots__ = ("channel_id", "sandbox_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    sandbox_id: str
    def __init__(self, channel_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ...) -> None: ...

class ListSandboxToolsResponse(_message.Message):
    __slots__ = ("tools", "root_uri")
    TOOLS_FIELD_NUMBER: _ClassVar[int]
    ROOT_URI_FIELD_NUMBER: _ClassVar[int]
    tools: _containers.RepeatedCompositeFieldContainer[SandboxTool]
    root_uri: str
    def __init__(self, tools: _Optional[_Iterable[_Union[SandboxTool, _Mapping]]] = ..., root_uri: _Optional[str] = ...) -> None: ...

class OpenToolSessionRequest(_message.Message):
    __slots__ = ("channel_id", "sandbox_id", "protocol", "language", "session_id")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    PROTOCOL_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    sandbox_id: str
    protocol: str
    language: str
    session_id: str
    def __init__(self, channel_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., protocol: _Optional[str] = ..., language: _Optional[str] = ..., session_id: _Optional[str] = ...) -> None: ...

class OpenToolSessionResponse(_message.Message):
    __slots__ = ("session_id", "message", "status", "reason", "root_uri")
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    ROOT_URI_FIELD_NUMBER: _ClassVar[int]
    session_id: str
    message: str
    status: str
    reason: str
    root_uri: str
    def __init__(self, session_id: _Optional[str] = ..., message: _Optional[str] = ..., status: _Optional[str] = ..., reason: _Optional[str] = ..., root_uri: _Optional[str] = ...) -> None: ...

class SendToolMessageRequest(_message.Message):
    __slots__ = ("channel_id", "sandbox_id", "session_id", "message")
    CHANNEL_ID_FIELD_NUMBER: _ClassVar[int]
    SANDBOX_ID_FIELD_NUMBER: _ClassVar[int]
    SESSION_ID_FIELD_NUMBER: _ClassVar[int]
    MESSAGE_FIELD_NUMBER: _ClassVar[int]
    channel_id: str
    sandbox_id: str
    session_id: str
    message: str
    def __init__(self, channel_id: _Optional[str] = ..., sandbox_id: _Optional[str] = ..., session_id: _Optional[str] = ..., message: _Optional[str] = ...) -> None: ...

class SendToolMessageResponse(_message.Message):
    __slots__ = ()
    def __init__(self) -> None: ...
