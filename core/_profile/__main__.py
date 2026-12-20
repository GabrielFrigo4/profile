"""Executable entrypoint for python3 -B Profile/core/_profile."""

from __future__ import annotations

import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from _profile.cli import main
else:
    from .cli import main

raise SystemExit(main())
