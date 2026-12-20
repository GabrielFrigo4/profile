"""Command-line dispatcher for Profile/core/_profile."""

from __future__ import annotations

import os
import sys
from pathlib import Path

from . import extensions, sync


def main(argv: list[str] | None = None) -> int:
    """Dispatch sync, item, or extensions subcommands."""
    args = list(sys.argv[1:] if argv is None else argv)
    root = Path(os.environ.get("PROFILE_DIR") or Path(__file__).resolve().parents[2])
    if not args:
        return sync.run_sync(root, [])
    cmd, rest = args[0], args[1:]
    if cmd == "sync":
        return sync.run_sync(root, rest)
    if cmd == "extensions":
        return extensions.run_extensions(root, rest)
    if cmd == "item":
        if len(rest) < 2:
            return 2
        src = Path(rest[0])
        dst = Path(rest[1])
        mode = rest[2] if len(rest) > 2 else "sync"
        dry_run = (rest[3] if len(rest) > 3 else "0") == "1"
        backup = (rest[4] if len(rest) > 4 else "0") == "1"
        stamp = rest[5] if len(rest) > 5 else ""
        copy_only = (rest[6] if len(rest) > 6 else "0") == "1"
        sync.sync_item(src, dst, mode, dry_run, backup, stamp, copy_only)
        return 0
    return 2
