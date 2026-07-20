
from __future__ import annotations

from lsprotocol import types
from pygls.protocol import LanguageServerProtocol
from pygls.protocol import default_converter
from pygls.server import JsonRPCServer
import typing

if typing.TYPE_CHECKING:
    from cattrs import Converter
    from concurrent.futures import Future
    from typing import Any
    from typing import Callable
    from typing import Optional
    from typing import Sequence


class BaseLanguageServer(JsonRPCServer):

    protocol: LanguageServerProtocol

    def __init__(
        self,
        protocol_cls: type[LanguageServerProtocol] = LanguageServerProtocol,
        converter_factory: Callable[[], Converter] = default_converter,
        max_workers: int | None = None,
    ):
        super().__init__(protocol_cls, converter_factory, max_workers)

    def client_register_capability(
        self,
        params: types.RegistrationParams,
        callback: Optional[Callable[[None], None]] = None,
    ) -> Future[None]:
        pass

    async def client_register_capability_async(
        self,
        params: types.RegistrationParams,
    ) -> None:
        pass

    def client_unregister_capability(
        self,
        params: types.UnregistrationParams,
        callback: Optional[Callable[[None], None]] = None,
    ) -> Future[None]:
        pass

    async def client_unregister_capability_async(
        self,
        params: types.UnregistrationParams,
    ) -> None:
        pass

    def window_show_document(
        self,
        params: types.ShowDocumentParams,
        callback: Optional[Callable[[types.ShowDocumentResult], None]] = None,
    ) -> Future[types.ShowDocumentResult]:
        pass

    async def window_show_document_async(
        self,
        params: types.ShowDocumentParams,
    ) -> types.ShowDocumentResult:
        pass

    def window_show_message_request(
        self,
        params: types.ShowMessageRequestParams,
        callback: Optional[Callable[[Optional[types.MessageActionItem]], None]] = None,
    ) -> Future[Optional[types.MessageActionItem]]:
        pass

    async def window_show_message_request_async(
        self,
        params: types.ShowMessageRequestParams,
    ) -> Optional[types.MessageActionItem]:
        pass

    def window_work_done_progress_create(
        self,
        params: types.WorkDoneProgressCreateParams,
        callback: Optional[Callable[[None], None]] = None,
    ) -> Future[None]:
        pass

    async def window_work_done_progress_create_async(
        self,
        params: types.WorkDoneProgressCreateParams,
    ) -> None:
        pass

    def workspace_apply_edit(
        self,
        params: types.ApplyWorkspaceEditParams,
        callback: Optional[Callable[[types.ApplyWorkspaceEditResult], None]] = None,
    ) -> Future[types.ApplyWorkspaceEditResult]:
        pass

    async def workspace_apply_edit_async(
        self,
        params: types.ApplyWorkspaceEditParams,
    ) -> types.ApplyWorkspaceEditResult:
        pass

    def workspace_code_lens_refresh(
        self,
        params: None,
        callback: Optional[Callable[[None], None]] = None,
    ) -> Future[None]:
        pass

    async def workspace_code_lens_refresh_async(
        self,
        params: None,
    ) -> None:
        pass

    def workspace_configuration(
        self,
        params: types.ConfigurationParams,
        callback: Optional[Callable[[Sequence[Optional[Any]]], None]] = None,
    ) -> Future[Sequence[Optional[Any]]]:
        pass

    async def workspace_configuration_async(
        self,
        params: types.ConfigurationParams,
    ) -> Sequence[Optional[Any]]:
        pass

    def workspace_diagnostic_refresh(
        self,
        params: None,
        callback: Optional[Callable[[None], None]] = None,
    ) -> Future[None]:
        pass

    async def workspace_diagnostic_refresh_async(
        self,
        params: None,
    ) -> None:
        pass

    def workspace_folding_range_refresh(
        self,
        params: None,
        callback: Optional[Callable[[None], None]] = None,
    ) -> Future[None]:
        pass

    async def workspace_folding_range_refresh_async(
        self,
        params: None,
    ) -> None:
        pass

    def workspace_inlay_hint_refresh(
        self,
        params: None,
        callback: Optional[Callable[[None], None]] = None,
    ) -> Future[None]:
        pass

    async def workspace_inlay_hint_refresh_async(
        self,
        params: None,
    ) -> None:
        pass

    def workspace_inline_value_refresh(
        self,
        params: None,
        callback: Optional[Callable[[None], None]] = None,
    ) -> Future[None]:
        pass

    async def workspace_inline_value_refresh_async(
        self,
        params: None,
    ) -> None:
        pass

    def workspace_semantic_tokens_refresh(
        self,
        params: None,
        callback: Optional[Callable[[None], None]] = None,
    ) -> Future[None]:
        pass

    async def workspace_semantic_tokens_refresh_async(
        self,
        params: None,
    ) -> None:
        pass

    def workspace_text_document_content_refresh(
        self,
        params: types.TextDocumentContentRefreshParams,
        callback: Optional[Callable[[None], None]] = None,
    ) -> Future[None]:
        pass

    async def workspace_text_document_content_refresh_async(
        self,
        params: types.TextDocumentContentRefreshParams,
    ) -> None:
        pass

    def workspace_workspace_folders(
        self,
        params: None,
        callback: Optional[Callable[[Optional[Sequence[types.WorkspaceFolder]]], None]] = None,
    ) -> Future[Optional[Sequence[types.WorkspaceFolder]]]:
        pass

    async def workspace_workspace_folders_async(
        self,
        params: None,
    ) -> Optional[Sequence[types.WorkspaceFolder]]:
        pass

    def cancel_request(self, params: types.CancelParams) -> None:
        pass

    def log_trace(self, params: types.LogTraceParams) -> None:
        pass

    def progress(self, params: types.ProgressParams) -> None:
        pass

    def telemetry_event(self, params: typing.Optional[typing.Any]) -> None:
        pass

    def text_document_publish_diagnostics(self, params: types.PublishDiagnosticsParams) -> None:
        pass

    def window_log_message(self, params: types.LogMessageParams) -> None:
        pass

    def window_show_message(self, params: types.ShowMessageParams) -> None:
        pass
