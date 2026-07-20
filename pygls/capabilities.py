import logging
from typing import Any, Dict, List, Optional, Set, TypeVar, Union

from lsprotocol import types

from pygls.lsp._capabilities import get_capability as get_capability

logger = logging.getLogger(__name__)
T = TypeVar("T")

_SUPPORTED_ENCODINGS = frozenset(
    [
        types.PositionEncodingKind.Utf8,
        types.PositionEncodingKind.Utf16,
        types.PositionEncodingKind.Utf32,
    ]
)


class ServerCapabilitiesBuilder:

    def __init__(
        self,
        client_capabilities: types.ClientCapabilities,
        features: Set[str],
        feature_options: Dict[str, Any],
        commands: List[str],
        text_document_sync_kind: types.TextDocumentSyncKind,
        notebook_document_sync: Optional[types.NotebookDocumentSyncOptions] = None,
        position_encoding: Union[
            types.PositionEncodingKind, str
        ] = types.PositionEncodingKind.Utf16,
    ):
        self.client_capabilities = client_capabilities
        self.features = features
        self.feature_options = feature_options
        self.commands = commands
        self.text_document_sync_kind = text_document_sync_kind
        self.notebook_document_sync = notebook_document_sync

        self.server_cap = types.ServerCapabilities()
        self.server_cap.position_encoding = position_encoding

    def _provider_options(self, feature: str, default: T) -> Optional[Union[T, Any]]:
        pass

    @classmethod
    def choose_position_encoding(
        cls, client_capabilities: types.ClientCapabilities
    ) -> Union[types.PositionEncodingKind, str]:
        pass

    def _with_text_document_sync(self):
        pass

    def _with_notebook_document_sync(self):
        pass

    def _with_completion(self):
        pass

    def _with_hover(self):
        pass

    def _with_signature_help(self):
        pass

    def _with_declaration(self):
        pass

    def _with_definition(self):
        pass

    def _with_type_definition(self):
        pass

    def _with_inlay_hints(self):
        pass

    def _with_implementation(self):
        pass

    def _with_references(self):
        pass

    def _with_document_highlight(self):
        pass

    def _with_document_symbol(self):
        pass

    def _with_code_action(self):
        pass

    def _with_code_lens(self):
        pass

    def _with_document_link(self):
        pass

    def _with_color(self):
        pass

    def _with_document_formatting(self):
        pass

    def _with_document_range_formatting(self):
        pass

    def _with_document_on_type_formatting(self):
        pass

    def _with_rename(self):
        pass

    def _with_folding_range(self):
        pass

    def _with_execute_command(self):
        pass

    def _with_selection_range(self):
        pass

    def _with_call_hierarchy(self):
        pass

    def _with_type_hierarchy(self):
        pass

    def _with_semantic_tokens(self):
        pass

    def _with_linked_editing_range(self):
        pass

    def _with_moniker(self):
        pass

    def _with_workspace_symbol(self):
        pass

    def _with_workspace_capabilities(self):
        pass

    def _with_diagnostic_provider(self):
        pass

    def _with_inline_value_provider(self):
        pass

    def _with_inline_completion_provider(self):
        pass

    def _build(self):
        pass

    def build(self):
        pass
