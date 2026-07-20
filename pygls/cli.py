from __future__ import annotations

import argparse
import typing

if typing.TYPE_CHECKING:
    from pygls.server import JsonRPCServer


def start_server(server: JsonRPCServer, args: list[str] | None = None):
    pass
