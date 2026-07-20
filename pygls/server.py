from __future__ import annotations

import asyncio
import logging
import sys
import typing
from concurrent.futures import ThreadPoolExecutor
from threading import Event

import cattrs

from pygls import IS_WASM
from pygls.exceptions import JsonRpcException, PyglsError
from pygls.io_ import StdinAsyncReader, StdoutWriter, run, run_async, run_websocket
from pygls.protocol import JsonRPCProtocol

if typing.TYPE_CHECKING:
    from typing import Any, BinaryIO, Callable, Optional, Type, TypeVar, Union

    from websockets.asyncio.server import Server as WSServer
    from websockets.asyncio.server import ServerConnection

    F = TypeVar("F", bound=Callable)
    ServerErrors = Union[type[PyglsError], type[JsonRpcException]]


logger = logging.getLogger(__name__)


class JsonRPCServer:

    protocol: JsonRPCProtocol

    def __init__(
        self,
        protocol_cls: Type[JsonRPCProtocol],
        converter_factory: Callable[[], cattrs.Converter],
        max_workers: int | None = None,
    ):
        self._max_workers = max_workers
        self._server: asyncio.Server | WSServer | None = None
        self._stop_event: Event | None = None
        self._thread_pool: ThreadPoolExecutor | None = None

        self.protocol = protocol_cls(self, converter_factory())

    def shutdown(self):
        pass

    def _report_server_error(
        self,
        error: Exception,
        source: ServerErrors,
    ):
        pass

    def report_server_error(self, error: Exception, source: ServerErrors):
        pass

    def start_io(
        self, stdin: Optional[BinaryIO] = None, stdout: Optional[BinaryIO] = None
    ):
        pass

    def _start_io_async(
        self, stdin: Optional[BinaryIO] = None, stdout: Optional[BinaryIO] = None
    ):
        pass

    def _start_io_sync(
        self, stdin: Optional[BinaryIO] = None, stdout: Optional[BinaryIO] = None
    ):
        pass

    def start_tcp(self, host: str, port: int) -> None:
        pass

    def start_ws(self, host: str, port: int) -> None:
        pass

    def command(self, command_name: str) -> Callable[[F], F]:
        pass

    def thread(self) -> Callable[[F], F]:
        pass

    def feature(
        self,
        feature_name: str,
        options: Any | None = None,
    ) -> Callable[[F], F]:
        """Decorator used to register LSP features.

        Example
        -------
        ::

           @ls.feature('textDocument/completion', CompletionOptions(trigger_characters=['.']))
           def completions(ls, params: CompletionParams):
               return CompletionList(is_incomplete=False, items=[CompletionItem("Completion 1")])
        """
        return self.protocol.fm.feature(feature_name, options)

    @property
    def thread_pool(self) -> ThreadPoolExecutor:
        pass
