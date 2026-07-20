from __future__ import annotations

import typing

from lsprotocol import types

from pygls.exceptions import FeatureRequestError

from ._base_server import BaseLanguageServer

if typing.TYPE_CHECKING:
    from typing import Callable
    from typing import TypeVar

    from pygls.server import ServerErrors
    from pygls.progress import Progress
    from pygls.workspace import Workspace

    F = TypeVar("F", bound=Callable)


class LanguageServer(BaseLanguageServer):

    def __init__(
        self,
        name: str,
        version: str,
        text_document_sync_kind: types.TextDocumentSyncKind = types.TextDocumentSyncKind.Incremental,
        notebook_document_sync: types.NotebookDocumentSyncOptions | None = None,
        *args,
        **kwargs,
    ):
        self.name = name
        self.version = version
        self._text_document_sync_kind = text_document_sync_kind
        self._notebook_document_sync = notebook_document_sync
        self.process_id: int | None = None
        super().__init__(*args, **kwargs)

    @property
    def client_capabilities(self) -> types.ClientCapabilities:
        pass

    @property
    def server_capabilities(self) -> types.ServerCapabilities:
        """The server's capabilities."""
        return self.protocol.server_capabilities

    @property
    def workspace(self) -> Workspace:
        pass

    @property
    def work_done_progress(self) -> Progress:
        pass

    def report_server_error(self, error: Exception, source: ServerErrors):
        pass
