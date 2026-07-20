import io
import logging
import os
import pathlib
import re
from typing import Optional, Pattern, Sequence

from lsprotocol import types

from pygls.uris import urlparse, to_fs_path
from .position_codec import PositionCodec, ServerTextPosition, ServerTextRange

RE_END_WORD = re.compile("^[A-Za-z_0-9]*")
RE_START_WORD = re.compile("[A-Za-z_0-9]*$")

logger = logging.getLogger(__name__)


class TextDocument(object):
    def __init__(
        self,
        uri: str,
        source: Optional[str] = None,
        version: Optional[int] = None,
        language_id: Optional[str] = None,
        local: bool = True,
        sync_kind: types.TextDocumentSyncKind = types.TextDocumentSyncKind.Incremental,
        position_codec: Optional[PositionCodec] = None,
    ):
        self.uri = uri
        self.version = version

        if (path := to_fs_path(uri)) is None:
            _, _, path, *_ = urlparse(uri)

        self.path = path
        self.language_id = language_id
        self.filename: Optional[str] = os.path.basename(self.path)

        self._local = local
        self._source = source

        self._is_sync_kind_full = sync_kind == types.TextDocumentSyncKind.Full
        self._is_sync_kind_incremental = (
            sync_kind == types.TextDocumentSyncKind.Incremental
        )
        self._is_sync_kind_none = sync_kind == types.TextDocumentSyncKind.None_

        self._position_codec = position_codec if position_codec else PositionCodec()

    def __str__(self):
        return str(self.uri)

    @property
    def position_codec(self) -> PositionCodec:
        pass

    def _apply_incremental_change(
        self, change: types.TextDocumentContentChangePartial
    ) -> None:
        pass

    def _apply_full_change(self, change: types.TextDocumentContentChangeEvent) -> None:
        pass

    def _apply_none_change(self, _: types.TextDocumentContentChangeEvent) -> None:
        """Apply a ``None`` text change to the document

        Currently does nothing, provided for consistency.
        """
        pass

    def apply_change(self, change: types.TextDocumentContentChangeEvent) -> None:
        pass

    @property
    def lines(self) -> Sequence[str]:
        pass

    def offset_at_server_position(self, server_position: ServerTextPosition) -> int:
        pass

    def offset_at_position(self, client_position: types.Position) -> int:
        pass

    def server_position_at_offset(self, offset: int) -> ServerTextPosition:
        pass

    def client_position_at_offset(self, offset: int) -> types.Position:
        pass

    def range_from_client_units(self, range: types.Range) -> ServerTextRange:
        pass

    def position_from_client_units(
        self, position: types.Position
    ) -> ServerTextPosition:
        pass

    def range_to_client_units(self, range: ServerTextRange) -> types.Range:
        pass

    def position_to_client_units(self, position: ServerTextPosition) -> types.Position:
        pass

    def text_in_client_range(self, range: types.Range) -> str:
        pass

    def text_in_server_range(self, range: ServerTextRange) -> str:
        pass

    @property
    def source(self) -> str:
        pass

    def word_at_position(
        self,
        client_position: types.Position,
        re_start_word: Pattern[str] = RE_START_WORD,
        re_end_word: Pattern[str] = RE_END_WORD,
    ) -> str:
        pass
