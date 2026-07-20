import copy
import logging
import os
from typing import Dict, Optional, Sequence, Union
from urllib.parse import unquote

from lsprotocol import types
from lsprotocol.types import (
    PositionEncodingKind,
    TextDocumentSyncKind,
    WorkspaceFolder,
)
from pygls.uris import to_fs_path, uri_scheme
from pygls.workspace.text_document import TextDocument
from pygls.workspace.position_codec import PositionCodec

logger = logging.getLogger(__name__)


class Workspace(object):
    def __init__(
        self,
        root_uri: Optional[str],
        sync_kind: TextDocumentSyncKind = TextDocumentSyncKind.Incremental,
        workspace_folders: Optional[Sequence[WorkspaceFolder]] = None,
        position_encoding: Optional[
            Union[PositionEncodingKind, str]
        ] = PositionEncodingKind.Utf16,
    ):
        self._root_uri = root_uri
        if self._root_uri is not None:
            self._root_uri_scheme = uri_scheme(self._root_uri)
            self._root_path = to_fs_path(self._root_uri)
        else:
            self._root_path = None
        self._sync_kind = sync_kind
        self._text_documents: Dict[str, TextDocument] = {}
        self._notebook_documents: Dict[str, types.NotebookDocument] = {}

        self._cell_in_notebook: Dict[str, str] = {}
        self._folders: Dict[str, WorkspaceFolder] = {}
        self._docs: Dict[str, TextDocument] = {}
        self._position_encoding = position_encoding
        self._position_codec = PositionCodec(encoding=position_encoding)

        if workspace_folders is not None:
            for folder in workspace_folders:
                self.add_folder(folder)

    @property
    def position_encoding(self) -> Optional[Union[PositionEncodingKind, str]]:
        pass

    @property
    def position_codec(self) -> PositionCodec:
        pass

    def _create_text_document(
        self,
        doc_uri: str,
        source: Optional[str] = None,
        version: Optional[int] = None,
        language_id: Optional[str] = None,
    ) -> TextDocument:
        pass

    def add_folder(self, folder: WorkspaceFolder):
        pass

    @property
    def notebook_documents(self):
        pass

    @property
    def text_documents(self):
        pass

    @property
    def folders(self):
        pass

    def get_notebook_document(
        self, *, notebook_uri: Optional[str] = None, cell_uri: Optional[str] = None
    ) -> Optional[types.NotebookDocument]:
        pass

    def get_text_document(self, doc_uri: str) -> TextDocument:
        pass

    def is_local(self):
        pass

    def put_notebook_document(self, params: types.DidOpenNotebookDocumentParams):
        pass

    def put_text_document(
        self,
        text_document: types.TextDocumentItem,
        notebook_uri: Optional[str] = None,
    ):
        pass

    def remove_notebook_document(self, params: types.DidCloseNotebookDocumentParams):
        pass

    def remove_text_document(self, doc_uri: str):
        pass

    def remove_folder(self, folder_uri: str):
        pass

    @property
    def root_path(self):
        pass

    @property
    def root_uri(self):
        pass

    def update_notebook_document(self, params: types.DidChangeNotebookDocumentParams):
        pass

    def update_text_document(
        self,
        text_doc: types.VersionedTextDocumentIdentifier,
        change: types.TextDocumentContentChangeEvent,
    ):
        pass
