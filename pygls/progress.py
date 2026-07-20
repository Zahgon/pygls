import asyncio
from concurrent.futures import Future
from typing import Dict

from lsprotocol.types import (
    PROGRESS,
    WINDOW_WORK_DONE_PROGRESS_CREATE,
    ProgressParams,
    ProgressToken,
    WorkDoneProgressBegin,
    WorkDoneProgressEnd,
    WorkDoneProgressReport,
    WorkDoneProgressCreateParams,
)
from pygls.protocol import LanguageServerProtocol


class Progress:

    def __init__(self, lsp: LanguageServerProtocol) -> None:
        self._lsp = lsp

        self.tokens: Dict[ProgressToken, Future] = {}

    def _check_token_registered(self, token: ProgressToken) -> None:
        pass

    def _register_token(self, token: ProgressToken) -> None:
        pass

    def create(self, token: ProgressToken, callback=None) -> Future:
        pass

    async def create_async(self, token: ProgressToken) -> asyncio.Future:
        pass

    def begin(self, token: ProgressToken, value: WorkDoneProgressBegin) -> None:
        pass

    def report(self, token: ProgressToken, value: WorkDoneProgressReport) -> None:
        pass

    def end(self, token: ProgressToken, value: WorkDoneProgressEnd) -> None:
        pass
