#!/usr/bin/env python3

from argparse import ArgumentParser

from i3ipc.aio import Connection
from i3ipc.aio.connection import asyncio


async def focused_windows():
    i3 = await Connection().connect()
    tree = await i3.get_tree()

    if focused := tree.find_focused():
        if workspace := focused.workspace():
            for window in workspace.nodes:
                if not window.focused:
                    await window.command("kill")


if __name__ == "__main__":
    parser = ArgumentParser(
            description="Close unfocused windows in the current workspace"
            )
    parser.parse_args()

    asyncio.run(focused_windows())
