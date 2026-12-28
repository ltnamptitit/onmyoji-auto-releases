"""Which server's client a window runs, and that client's template pictures.

The Japanese client is the same game drawn the same way, with other lettering
on it. Pictures without words match on both; a button with words on it does
not. So a template is looked up in ``screenshots/jp`` first when the client is
the Japanese one, and falls back to the shared picture when there is no
Japanese version of it.

Tasks keep naming the shared path (``template("Duel", "ready.png")``) and never
ask which client they are on: :class:`game_control.GameControl` swaps the file
as it loads it.
"""
from __future__ import annotations

import os

import paths

GLOBAL = ""
JAPAN = "jp"

# The Android packages. Every other one (com.netease.onmyoji.gb) is treated as
# the global client, which is all the app knew before.
JAPAN_PACKAGE = "com.netease.onmyoji.na"


def of_package(package: str) -> str:
    """The client an Android package is."""
    return JAPAN if package == JAPAN_PACKAGE else GLOBAL


# A PC window has no package name to ask for, and both clients may carry the
# same title. What is left is where the game was installed. This is a guess -
# DMM lets the folder be changed - which is why the "PC game" setting
# (``tasks.pc_client``) can overrule it.
JAPAN_PATH_MARK = "dmm"


def of_program(path: str) -> str:
    """The client a PC game is, going by where it is installed."""
    return JAPAN if JAPAN_PATH_MARK in path.casefold() else GLOBAL


def localised(template_path: str, client: str) -> str:
    """This client's own version of a template, or the shared one.

    Works for a folder of pictures as well as for one picture.
    """
    if client == GLOBAL:
        return template_path
    relative = os.path.relpath(template_path, paths.SCREENSHOT_DIR)
    own = os.path.join(str(paths.SCREENSHOT_DIR), client, relative)
    return own if os.path.exists(own) else template_path
