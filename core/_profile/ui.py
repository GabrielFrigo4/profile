"""Semantic 3-level terminal UI emitter matching Profile/core/ui.sh."""

from __future__ import annotations

import os
import sys


def _is_tty() -> bool:
    """Return True when stdout is an interactive terminal."""
    return sys.stdout.isatty()


def _has_color() -> bool:
    """Return True when ANSI colors should be emitted."""
    if os.environ.get("NO_COLOR") is not None:
        return False
    if os.environ.get("TERM", "") == "dumb":
        return False
    return _is_tty()


def _has_icons() -> bool:
    """Return True when Unicode/Nerd Font glyphs are safe to emit."""
    if os.environ.get("RAW_TTY") == "1" or not _is_tty():
        return False
    term = os.environ.get("TERM", "")
    return term not in ("", "dumb", "linux", "cons25", "vt100")


def _fmt(color: str, glyph: str, ascii_tag: str, msg: str, stream=None) -> None:
    """Write a formatted semantic line to STREAM."""
    out = stream or sys.stdout
    tag = glyph if _has_icons() else ascii_tag
    if _has_color():
        out.write(f"\x1b[{color}m{tag}\x1b[0m {msg}\n")
    else:
        out.write(f"{tag} {msg}\n")
    out.flush()


def step(msg: str) -> None:
    """Emit a primary section step header."""
    _fmt("1;36", "==>", "==>", msg)


def sub(msg: str) -> None:
    """Emit an indented sub-step line."""
    _fmt("2", "  ↳", "  ->", msg)


def ok(msg: str) -> None:
    """Emit a success status line."""
    _fmt("1;32", "  ✔", "  OK", msg)


def warn(msg: str) -> None:
    """Emit a warning status line."""
    _fmt("1;33", "  ▲", "  WARN", msg)


def err(msg: str) -> None:
    """Emit an error status line to stderr."""
    _fmt("1;31", "  ✘", "  FAIL", msg, stream=sys.stderr)


def info(msg: str) -> None:
    """Emit an informational status line."""
    _fmt("1;34", "  •", "  INFO", msg)
