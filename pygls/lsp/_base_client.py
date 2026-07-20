
from __future__ import annotations

from lsprotocol import types
from pygls.client import JsonRPCClient
from pygls.protocol import LanguageServerProtocol
from pygls.protocol import default_converter
import typing

if typing.TYPE_CHECKING:
    import cattrs
    from concurrent.futures import Future
    from typing import Any
    from typing import Callable
    from typing import Optional
    from typing import Sequence
    from typing import Union


class BaseLanguageClient(JsonRPCClient):

    def __init__(
        self,
        name: str,
        version: str,
        protocol_cls: type[LanguageServerProtocol] = LanguageServerProtocol,
        converter_factory: Callable[[], cattrs.Converter] = default_converter,
    ):
        self.name = name
        self.version = version
        super().__init__(protocol_cls, converter_factory)

    def call_hierarchy_incoming_calls(
        self,
        params: types.CallHierarchyIncomingCallsParams,
        callback: Optional[Callable[[Optional[Sequence[types.CallHierarchyIncomingCall]]], None]] = None,
    ) -> Future[Optional[Sequence[types.CallHierarchyIncomingCall]]]:
        pass

    async def call_hierarchy_incoming_calls_async(
        self,
        params: types.CallHierarchyIncomingCallsParams,
    ) -> Optional[Sequence[types.CallHierarchyIncomingCall]]:
        pass

    def call_hierarchy_outgoing_calls(
        self,
        params: types.CallHierarchyOutgoingCallsParams,
        callback: Optional[Callable[[Optional[Sequence[types.CallHierarchyOutgoingCall]]], None]] = None,
    ) -> Future[Optional[Sequence[types.CallHierarchyOutgoingCall]]]:
        pass

    async def call_hierarchy_outgoing_calls_async(
        self,
        params: types.CallHierarchyOutgoingCallsParams,
    ) -> Optional[Sequence[types.CallHierarchyOutgoingCall]]:
        pass

    def code_action_resolve(
        self,
        params: types.CodeAction,
        callback: Optional[Callable[[types.CodeAction], None]] = None,
    ) -> Future[types.CodeAction]:
        pass

    async def code_action_resolve_async(
        self,
        params: types.CodeAction,
    ) -> types.CodeAction:
        pass

    def code_lens_resolve(
        self,
        params: types.CodeLens,
        callback: Optional[Callable[[types.CodeLens], None]] = None,
    ) -> Future[types.CodeLens]:
        pass

    async def code_lens_resolve_async(
        self,
        params: types.CodeLens,
    ) -> types.CodeLens:
        pass

    def completion_item_resolve(
        self,
        params: types.CompletionItem,
        callback: Optional[Callable[[types.CompletionItem], None]] = None,
    ) -> Future[types.CompletionItem]:
        pass

    async def completion_item_resolve_async(
        self,
        params: types.CompletionItem,
    ) -> types.CompletionItem:
        pass

    def document_link_resolve(
        self,
        params: types.DocumentLink,
        callback: Optional[Callable[[types.DocumentLink], None]] = None,
    ) -> Future[types.DocumentLink]:
        pass

    async def document_link_resolve_async(
        self,
        params: types.DocumentLink,
    ) -> types.DocumentLink:
        pass

    def initialize(
        self,
        params: types.InitializeParams,
        callback: Optional[Callable[[types.InitializeResult], None]] = None,
    ) -> Future[types.InitializeResult]:
        pass

    async def initialize_async(
        self,
        params: types.InitializeParams,
    ) -> types.InitializeResult:
        pass

    def inlay_hint_resolve(
        self,
        params: types.InlayHint,
        callback: Optional[Callable[[types.InlayHint], None]] = None,
    ) -> Future[types.InlayHint]:
        pass

    async def inlay_hint_resolve_async(
        self,
        params: types.InlayHint,
    ) -> types.InlayHint:
        pass

    def shutdown(
        self,
        params: None,
        callback: Optional[Callable[[None], None]] = None,
    ) -> Future[None]:
        pass

    async def shutdown_async(
        self,
        params: None,
    ) -> None:
        pass

    def text_document_code_action(
        self,
        params: types.CodeActionParams,
        callback: Optional[Callable[[Optional[Sequence[Union[types.Command, types.CodeAction]]]], None]] = None,
    ) -> Future[Optional[Sequence[Union[types.Command, types.CodeAction]]]]:
        pass

    async def text_document_code_action_async(
        self,
        params: types.CodeActionParams,
    ) -> Optional[Sequence[Union[types.Command, types.CodeAction]]]:
        pass

    def text_document_code_lens(
        self,
        params: types.CodeLensParams,
        callback: Optional[Callable[[Optional[Sequence[types.CodeLens]]], None]] = None,
    ) -> Future[Optional[Sequence[types.CodeLens]]]:
        pass

    async def text_document_code_lens_async(
        self,
        params: types.CodeLensParams,
    ) -> Optional[Sequence[types.CodeLens]]:
        pass

    def text_document_color_presentation(
        self,
        params: types.ColorPresentationParams,
        callback: Optional[Callable[[Sequence[types.ColorPresentation]], None]] = None,
    ) -> Future[Sequence[types.ColorPresentation]]:
        pass

    async def text_document_color_presentation_async(
        self,
        params: types.ColorPresentationParams,
    ) -> Sequence[types.ColorPresentation]:
        pass

    def text_document_completion(
        self,
        params: types.CompletionParams,
        callback: Optional[Callable[[Union[Sequence[types.CompletionItem], types.CompletionList, None]], None]] = None,
    ) -> Future[Union[Sequence[types.CompletionItem], types.CompletionList, None]]:
        pass

    async def text_document_completion_async(
        self,
        params: types.CompletionParams,
    ) -> Union[Sequence[types.CompletionItem], types.CompletionList, None]:
        pass

    def text_document_declaration(
        self,
        params: types.DeclarationParams,
        callback: Optional[Callable[[Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]], None]] = None,
    ) -> Future[Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]]:
        pass

    async def text_document_declaration_async(
        self,
        params: types.DeclarationParams,
    ) -> Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]:
        pass

    def text_document_definition(
        self,
        params: types.DefinitionParams,
        callback: Optional[Callable[[Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]], None]] = None,
    ) -> Future[Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]]:
        pass

    async def text_document_definition_async(
        self,
        params: types.DefinitionParams,
    ) -> Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]:
        pass

    def text_document_diagnostic(
        self,
        params: types.DocumentDiagnosticParams,
        callback: Optional[Callable[[Union[types.RelatedFullDocumentDiagnosticReport, types.RelatedUnchangedDocumentDiagnosticReport]], None]] = None,
    ) -> Future[Union[types.RelatedFullDocumentDiagnosticReport, types.RelatedUnchangedDocumentDiagnosticReport]]:
        pass

    async def text_document_diagnostic_async(
        self,
        params: types.DocumentDiagnosticParams,
    ) -> Union[types.RelatedFullDocumentDiagnosticReport, types.RelatedUnchangedDocumentDiagnosticReport]:
        pass

    def text_document_document_color(
        self,
        params: types.DocumentColorParams,
        callback: Optional[Callable[[Sequence[types.ColorInformation]], None]] = None,
    ) -> Future[Sequence[types.ColorInformation]]:
        pass

    async def text_document_document_color_async(
        self,
        params: types.DocumentColorParams,
    ) -> Sequence[types.ColorInformation]:
        pass

    def text_document_document_highlight(
        self,
        params: types.DocumentHighlightParams,
        callback: Optional[Callable[[Optional[Sequence[types.DocumentHighlight]]], None]] = None,
    ) -> Future[Optional[Sequence[types.DocumentHighlight]]]:
        pass

    async def text_document_document_highlight_async(
        self,
        params: types.DocumentHighlightParams,
    ) -> Optional[Sequence[types.DocumentHighlight]]:
        pass

    def text_document_document_link(
        self,
        params: types.DocumentLinkParams,
        callback: Optional[Callable[[Optional[Sequence[types.DocumentLink]]], None]] = None,
    ) -> Future[Optional[Sequence[types.DocumentLink]]]:
        pass

    async def text_document_document_link_async(
        self,
        params: types.DocumentLinkParams,
    ) -> Optional[Sequence[types.DocumentLink]]:
        pass

    def text_document_document_symbol(
        self,
        params: types.DocumentSymbolParams,
        callback: Optional[Callable[[Union[Sequence[types.SymbolInformation], Sequence[types.DocumentSymbol], None]], None]] = None,
    ) -> Future[Union[Sequence[types.SymbolInformation], Sequence[types.DocumentSymbol], None]]:
        pass

    async def text_document_document_symbol_async(
        self,
        params: types.DocumentSymbolParams,
    ) -> Union[Sequence[types.SymbolInformation], Sequence[types.DocumentSymbol], None]:
        pass

    def text_document_folding_range(
        self,
        params: types.FoldingRangeParams,
        callback: Optional[Callable[[Optional[Sequence[types.FoldingRange]]], None]] = None,
    ) -> Future[Optional[Sequence[types.FoldingRange]]]:
        pass

    async def text_document_folding_range_async(
        self,
        params: types.FoldingRangeParams,
    ) -> Optional[Sequence[types.FoldingRange]]:
        pass

    def text_document_formatting(
        self,
        params: types.DocumentFormattingParams,
        callback: Optional[Callable[[Optional[Sequence[types.TextEdit]]], None]] = None,
    ) -> Future[Optional[Sequence[types.TextEdit]]]:
        pass

    async def text_document_formatting_async(
        self,
        params: types.DocumentFormattingParams,
    ) -> Optional[Sequence[types.TextEdit]]:
        pass

    def text_document_hover(
        self,
        params: types.HoverParams,
        callback: Optional[Callable[[Optional[types.Hover]], None]] = None,
    ) -> Future[Optional[types.Hover]]:
        pass

    async def text_document_hover_async(
        self,
        params: types.HoverParams,
    ) -> Optional[types.Hover]:
        pass

    def text_document_implementation(
        self,
        params: types.ImplementationParams,
        callback: Optional[Callable[[Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]], None]] = None,
    ) -> Future[Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]]:
        pass

    async def text_document_implementation_async(
        self,
        params: types.ImplementationParams,
    ) -> Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]:
        pass

    def text_document_inlay_hint(
        self,
        params: types.InlayHintParams,
        callback: Optional[Callable[[Optional[Sequence[types.InlayHint]]], None]] = None,
    ) -> Future[Optional[Sequence[types.InlayHint]]]:
        pass

    async def text_document_inlay_hint_async(
        self,
        params: types.InlayHintParams,
    ) -> Optional[Sequence[types.InlayHint]]:
        pass

    def text_document_inline_completion(
        self,
        params: types.InlineCompletionParams,
        callback: Optional[Callable[[Union[types.InlineCompletionList, Sequence[types.InlineCompletionItem], None]], None]] = None,
    ) -> Future[Union[types.InlineCompletionList, Sequence[types.InlineCompletionItem], None]]:
        pass

    async def text_document_inline_completion_async(
        self,
        params: types.InlineCompletionParams,
    ) -> Union[types.InlineCompletionList, Sequence[types.InlineCompletionItem], None]:
        pass

    def text_document_inline_value(
        self,
        params: types.InlineValueParams,
        callback: Optional[Callable[[Optional[Sequence[Union[types.InlineValueText, types.InlineValueVariableLookup, types.InlineValueEvaluatableExpression]]]], None]] = None,
    ) -> Future[Optional[Sequence[Union[types.InlineValueText, types.InlineValueVariableLookup, types.InlineValueEvaluatableExpression]]]]:
        pass

    async def text_document_inline_value_async(
        self,
        params: types.InlineValueParams,
    ) -> Optional[Sequence[Union[types.InlineValueText, types.InlineValueVariableLookup, types.InlineValueEvaluatableExpression]]]:
        pass

    def text_document_linked_editing_range(
        self,
        params: types.LinkedEditingRangeParams,
        callback: Optional[Callable[[Optional[types.LinkedEditingRanges]], None]] = None,
    ) -> Future[Optional[types.LinkedEditingRanges]]:
        pass

    async def text_document_linked_editing_range_async(
        self,
        params: types.LinkedEditingRangeParams,
    ) -> Optional[types.LinkedEditingRanges]:
        pass

    def text_document_moniker(
        self,
        params: types.MonikerParams,
        callback: Optional[Callable[[Optional[Sequence[types.Moniker]]], None]] = None,
    ) -> Future[Optional[Sequence[types.Moniker]]]:
        pass

    async def text_document_moniker_async(
        self,
        params: types.MonikerParams,
    ) -> Optional[Sequence[types.Moniker]]:
        pass

    def text_document_on_type_formatting(
        self,
        params: types.DocumentOnTypeFormattingParams,
        callback: Optional[Callable[[Optional[Sequence[types.TextEdit]]], None]] = None,
    ) -> Future[Optional[Sequence[types.TextEdit]]]:
        pass

    async def text_document_on_type_formatting_async(
        self,
        params: types.DocumentOnTypeFormattingParams,
    ) -> Optional[Sequence[types.TextEdit]]:
        pass

    def text_document_prepare_call_hierarchy(
        self,
        params: types.CallHierarchyPrepareParams,
        callback: Optional[Callable[[Optional[Sequence[types.CallHierarchyItem]]], None]] = None,
    ) -> Future[Optional[Sequence[types.CallHierarchyItem]]]:
        pass

    async def text_document_prepare_call_hierarchy_async(
        self,
        params: types.CallHierarchyPrepareParams,
    ) -> Optional[Sequence[types.CallHierarchyItem]]:
        pass

    def text_document_prepare_rename(
        self,
        params: types.PrepareRenameParams,
        callback: Optional[Callable[[Union[types.Range, types.PrepareRenamePlaceholder, types.PrepareRenameDefaultBehavior, None]], None]] = None,
    ) -> Future[Union[types.Range, types.PrepareRenamePlaceholder, types.PrepareRenameDefaultBehavior, None]]:
        pass

    async def text_document_prepare_rename_async(
        self,
        params: types.PrepareRenameParams,
    ) -> Union[types.Range, types.PrepareRenamePlaceholder, types.PrepareRenameDefaultBehavior, None]:
        pass

    def text_document_prepare_type_hierarchy(
        self,
        params: types.TypeHierarchyPrepareParams,
        callback: Optional[Callable[[Optional[Sequence[types.TypeHierarchyItem]]], None]] = None,
    ) -> Future[Optional[Sequence[types.TypeHierarchyItem]]]:
        pass

    async def text_document_prepare_type_hierarchy_async(
        self,
        params: types.TypeHierarchyPrepareParams,
    ) -> Optional[Sequence[types.TypeHierarchyItem]]:
        pass

    def text_document_ranges_formatting(
        self,
        params: types.DocumentRangesFormattingParams,
        callback: Optional[Callable[[Optional[Sequence[types.TextEdit]]], None]] = None,
    ) -> Future[Optional[Sequence[types.TextEdit]]]:
        pass

    async def text_document_ranges_formatting_async(
        self,
        params: types.DocumentRangesFormattingParams,
    ) -> Optional[Sequence[types.TextEdit]]:
        pass

    def text_document_range_formatting(
        self,
        params: types.DocumentRangeFormattingParams,
        callback: Optional[Callable[[Optional[Sequence[types.TextEdit]]], None]] = None,
    ) -> Future[Optional[Sequence[types.TextEdit]]]:
        pass

    async def text_document_range_formatting_async(
        self,
        params: types.DocumentRangeFormattingParams,
    ) -> Optional[Sequence[types.TextEdit]]:
        pass

    def text_document_references(
        self,
        params: types.ReferenceParams,
        callback: Optional[Callable[[Optional[Sequence[types.Location]]], None]] = None,
    ) -> Future[Optional[Sequence[types.Location]]]:
        pass

    async def text_document_references_async(
        self,
        params: types.ReferenceParams,
    ) -> Optional[Sequence[types.Location]]:
        pass

    def text_document_rename(
        self,
        params: types.RenameParams,
        callback: Optional[Callable[[Optional[types.WorkspaceEdit]], None]] = None,
    ) -> Future[Optional[types.WorkspaceEdit]]:
        pass

    async def text_document_rename_async(
        self,
        params: types.RenameParams,
    ) -> Optional[types.WorkspaceEdit]:
        pass

    def text_document_selection_range(
        self,
        params: types.SelectionRangeParams,
        callback: Optional[Callable[[Optional[Sequence[types.SelectionRange]]], None]] = None,
    ) -> Future[Optional[Sequence[types.SelectionRange]]]:
        pass

    async def text_document_selection_range_async(
        self,
        params: types.SelectionRangeParams,
    ) -> Optional[Sequence[types.SelectionRange]]:
        pass

    def text_document_semantic_tokens_full(
        self,
        params: types.SemanticTokensParams,
        callback: Optional[Callable[[Optional[types.SemanticTokens]], None]] = None,
    ) -> Future[Optional[types.SemanticTokens]]:
        pass

    async def text_document_semantic_tokens_full_async(
        self,
        params: types.SemanticTokensParams,
    ) -> Optional[types.SemanticTokens]:
        pass

    def text_document_semantic_tokens_full_delta(
        self,
        params: types.SemanticTokensDeltaParams,
        callback: Optional[Callable[[Union[types.SemanticTokens, types.SemanticTokensDelta, None]], None]] = None,
    ) -> Future[Union[types.SemanticTokens, types.SemanticTokensDelta, None]]:
        pass

    async def text_document_semantic_tokens_full_delta_async(
        self,
        params: types.SemanticTokensDeltaParams,
    ) -> Union[types.SemanticTokens, types.SemanticTokensDelta, None]:
        pass

    def text_document_semantic_tokens_range(
        self,
        params: types.SemanticTokensRangeParams,
        callback: Optional[Callable[[Optional[types.SemanticTokens]], None]] = None,
    ) -> Future[Optional[types.SemanticTokens]]:
        pass

    async def text_document_semantic_tokens_range_async(
        self,
        params: types.SemanticTokensRangeParams,
    ) -> Optional[types.SemanticTokens]:
        pass

    def text_document_signature_help(
        self,
        params: types.SignatureHelpParams,
        callback: Optional[Callable[[Optional[types.SignatureHelp]], None]] = None,
    ) -> Future[Optional[types.SignatureHelp]]:
        pass

    async def text_document_signature_help_async(
        self,
        params: types.SignatureHelpParams,
    ) -> Optional[types.SignatureHelp]:
        pass

    def text_document_type_definition(
        self,
        params: types.TypeDefinitionParams,
        callback: Optional[Callable[[Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]], None]] = None,
    ) -> Future[Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]]:
        pass

    async def text_document_type_definition_async(
        self,
        params: types.TypeDefinitionParams,
    ) -> Union[types.Location, Sequence[types.Location], Sequence[types.LocationLink], None]:
        pass

    def text_document_will_save_wait_until(
        self,
        params: types.WillSaveTextDocumentParams,
        callback: Optional[Callable[[Optional[Sequence[types.TextEdit]]], None]] = None,
    ) -> Future[Optional[Sequence[types.TextEdit]]]:
        pass

    async def text_document_will_save_wait_until_async(
        self,
        params: types.WillSaveTextDocumentParams,
    ) -> Optional[Sequence[types.TextEdit]]:
        pass

    def type_hierarchy_subtypes(
        self,
        params: types.TypeHierarchySubtypesParams,
        callback: Optional[Callable[[Optional[Sequence[types.TypeHierarchyItem]]], None]] = None,
    ) -> Future[Optional[Sequence[types.TypeHierarchyItem]]]:
        pass

    async def type_hierarchy_subtypes_async(
        self,
        params: types.TypeHierarchySubtypesParams,
    ) -> Optional[Sequence[types.TypeHierarchyItem]]:
        pass

    def type_hierarchy_supertypes(
        self,
        params: types.TypeHierarchySupertypesParams,
        callback: Optional[Callable[[Optional[Sequence[types.TypeHierarchyItem]]], None]] = None,
    ) -> Future[Optional[Sequence[types.TypeHierarchyItem]]]:
        pass

    async def type_hierarchy_supertypes_async(
        self,
        params: types.TypeHierarchySupertypesParams,
    ) -> Optional[Sequence[types.TypeHierarchyItem]]:
        pass

    def workspace_diagnostic(
        self,
        params: types.WorkspaceDiagnosticParams,
        callback: Optional[Callable[[types.WorkspaceDiagnosticReport], None]] = None,
    ) -> Future[types.WorkspaceDiagnosticReport]:
        pass

    async def workspace_diagnostic_async(
        self,
        params: types.WorkspaceDiagnosticParams,
    ) -> types.WorkspaceDiagnosticReport:
        pass

    def workspace_execute_command(
        self,
        params: types.ExecuteCommandParams,
        callback: Optional[Callable[[Optional[Any]], None]] = None,
    ) -> Future[Optional[Any]]:
        pass

    async def workspace_execute_command_async(
        self,
        params: types.ExecuteCommandParams,
    ) -> Optional[Any]:
        pass

    def workspace_symbol(
        self,
        params: types.WorkspaceSymbolParams,
        callback: Optional[Callable[[Union[Sequence[types.SymbolInformation], Sequence[types.WorkspaceSymbol], None]], None]] = None,
    ) -> Future[Union[Sequence[types.SymbolInformation], Sequence[types.WorkspaceSymbol], None]]:
        pass

    async def workspace_symbol_async(
        self,
        params: types.WorkspaceSymbolParams,
    ) -> Union[Sequence[types.SymbolInformation], Sequence[types.WorkspaceSymbol], None]:
        pass

    def workspace_symbol_resolve(
        self,
        params: types.WorkspaceSymbol,
        callback: Optional[Callable[[types.WorkspaceSymbol], None]] = None,
    ) -> Future[types.WorkspaceSymbol]:
        pass

    async def workspace_symbol_resolve_async(
        self,
        params: types.WorkspaceSymbol,
    ) -> types.WorkspaceSymbol:
        pass

    def workspace_text_document_content(
        self,
        params: types.TextDocumentContentParams,
        callback: Optional[Callable[[types.TextDocumentContentResult], None]] = None,
    ) -> Future[types.TextDocumentContentResult]:
        pass

    async def workspace_text_document_content_async(
        self,
        params: types.TextDocumentContentParams,
    ) -> types.TextDocumentContentResult:
        pass

    def workspace_will_create_files(
        self,
        params: types.CreateFilesParams,
        callback: Optional[Callable[[Optional[types.WorkspaceEdit]], None]] = None,
    ) -> Future[Optional[types.WorkspaceEdit]]:
        pass

    async def workspace_will_create_files_async(
        self,
        params: types.CreateFilesParams,
    ) -> Optional[types.WorkspaceEdit]:
        pass

    def workspace_will_delete_files(
        self,
        params: types.DeleteFilesParams,
        callback: Optional[Callable[[Optional[types.WorkspaceEdit]], None]] = None,
    ) -> Future[Optional[types.WorkspaceEdit]]:
        pass

    async def workspace_will_delete_files_async(
        self,
        params: types.DeleteFilesParams,
    ) -> Optional[types.WorkspaceEdit]:
        pass

    def workspace_will_rename_files(
        self,
        params: types.RenameFilesParams,
        callback: Optional[Callable[[Optional[types.WorkspaceEdit]], None]] = None,
    ) -> Future[Optional[types.WorkspaceEdit]]:
        pass

    async def workspace_will_rename_files_async(
        self,
        params: types.RenameFilesParams,
    ) -> Optional[types.WorkspaceEdit]:
        pass

    def cancel_request(self, params: types.CancelParams) -> None:
        pass

    def exit(self, params: None) -> None:
        pass

    def initialized(self, params: types.InitializedParams) -> None:
        pass

    def notebook_document_did_change(self, params: types.DidChangeNotebookDocumentParams) -> None:
        pass

    def notebook_document_did_close(self, params: types.DidCloseNotebookDocumentParams) -> None:
        pass

    def notebook_document_did_open(self, params: types.DidOpenNotebookDocumentParams) -> None:
        pass

    def notebook_document_did_save(self, params: types.DidSaveNotebookDocumentParams) -> None:
        pass

    def progress(self, params: types.ProgressParams) -> None:
        pass

    def set_trace(self, params: types.SetTraceParams) -> None:
        pass

    def text_document_did_change(self, params: types.DidChangeTextDocumentParams) -> None:
        pass

    def text_document_did_close(self, params: types.DidCloseTextDocumentParams) -> None:
        pass

    def text_document_did_open(self, params: types.DidOpenTextDocumentParams) -> None:
        pass

    def text_document_did_save(self, params: types.DidSaveTextDocumentParams) -> None:
        pass

    def text_document_will_save(self, params: types.WillSaveTextDocumentParams) -> None:
        pass

    def window_work_done_progress_cancel(self, params: types.WorkDoneProgressCancelParams) -> None:
        pass

    def workspace_did_change_configuration(self, params: types.DidChangeConfigurationParams) -> None:
        pass

    def workspace_did_change_watched_files(self, params: types.DidChangeWatchedFilesParams) -> None:
        pass

    def workspace_did_change_workspace_folders(self, params: types.DidChangeWorkspaceFoldersParams) -> None:
        pass

    def workspace_did_create_files(self, params: types.CreateFilesParams) -> None:
        pass

    def workspace_did_delete_files(self, params: types.DeleteFilesParams) -> None:
        pass

    def workspace_did_rename_files(self, params: types.RenameFilesParams) -> None:
        pass
