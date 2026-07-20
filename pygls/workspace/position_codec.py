import logging
from dataclasses import dataclass
from typing import Optional, Union, Sequence, Any

from lsprotocol import types

log = logging.getLogger(__name__)


@dataclass(order=True)
class ServerTextPosition:
    line: int
    character: int

    def __repr__(self) -> str:
        return f"{self.line}:{self.character}"


@dataclass
class ServerTextRange:
    start: ServerTextPosition
    end: ServerTextPosition

    def __repr__(self):
        return f"{self.start}-{self.end}"

    def __contains__(self, position: Any) -> bool:
        if not isinstance(position, ServerTextPosition):
            raise TypeError("ServerTextRanges can only contain ServerTextPositions.")
        return self.start <= position <= self.end

    def includes(self, inner: "ServerTextRange") -> bool:
        pass

    def overlaps(self, other: "ServerTextRange") -> bool:
        pass


class UnitCounter:
    def code_units_for_char(self, char: str) -> int:
        """
        Get the number of code units used to encode the given single character.
        """
        raise NotImplementedError

    def num_units(self, chars: str) -> int:
        pass

    def column_from_utf32(self, line: str, column: int) -> int:
        pass


class Utf32(UnitCounter):
    def code_units_for_char(self, char: str) -> int:
        pass

    def num_units(self, chars: str) -> int:
        pass

    def column_from_utf32(self, line: str, column: int) -> int:
        pass


def is_beyond_basic_multilingual_plane(char: str) -> bool:
    pass


class Utf16(UnitCounter):
    def code_units_for_char(self, char: str) -> int:
        pass


class Utf8(UnitCounter):
    def code_units_for_char(self, char: str) -> int:
        pass


impls: dict["str | types.PositionEncodingKind | None", UnitCounter] = {
    types.PositionEncodingKind.Utf8: Utf8(),
    types.PositionEncodingKind.Utf16: Utf16(),
    types.PositionEncodingKind.Utf32: Utf32(),
}


class PositionCodec:
    def __init__(
        self,
        encoding: Optional[
            Union[types.PositionEncodingKind, str]
        ] = types.PositionEncodingKind.Utf16,
    ):
        self.encoding = encoding
        self.impl = impls.get(encoding, Utf16())

    def __repr__(self):
        return f"<{self.__class__.__name__}, encoding {self.encoding}>"

    def client_num_units(self, string: str):
        pass

    def position_from_client_units(
        self, lines: Sequence[str], position: types.Position
    ) -> ServerTextPosition:
        pass

    def position_to_client_units(
        self, lines: Sequence[str], position: "ServerTextPosition | types.Position"
    ) -> types.Position:
        pass

    def range_from_client_units(
        self, lines: Sequence[str], range: types.Range
    ) -> ServerTextRange:
        pass

    def range_to_client_units(
        self, lines: Sequence[str], range: "ServerTextRange | types.Range"
    ) -> types.Range:
        pass
