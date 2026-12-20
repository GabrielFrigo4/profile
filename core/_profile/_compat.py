"""Minimal Python 3.11+ cross-platform compatibility helpers for Profile."""

from __future__ import annotations

import os
from pathlib import Path


def is_junction(path: Path) -> bool:
    """Return True when PATH is a Windows directory junction."""
    fn = getattr(os.path, "isjunction", None)
    if callable(fn):
        try:
            return bool(fn(path))
        except OSError:
            return False
    return False
