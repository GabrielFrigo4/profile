"""Desktop environment, D-Bus session, and color-scheme detection helpers."""

from __future__ import annotations

import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

DE_TOKENS: tuple[tuple[str, str], ...] = (
    ("cinnamon", "cinnamon"),
    ("budgie", "budgie"),
    ("pantheon", "pantheon"),
    ("mate", "mate"),
    ("xfce", "xfce"),
    ("lxqt", "lxqt"),
    ("lxde", "lxde"),
    ("cosmic", "cosmic"),
    ("deepin", "deepin"),
    ("dde", "deepin"),
    ("kde", "kde"),
    ("plasma", "kde"),
    ("gnome", "gnome"),
)

DE_PROCS: tuple[tuple[str, str], ...] = (
    ("plasmashell", "kde"),
    ("kwin_wayland", "kde"),
    ("gnome-shell", "gnome"),
    ("cosmic-comp", "cosmic"),
    ("cosmic-session", "cosmic"),
    ("xfce4-session", "xfce"),
    ("mate-session", "mate"),
    ("cinnamon", "cinnamon"),
    ("lxqt-session", "lxqt"),
    ("lxsession", "lxde"),
    ("budgie-wm", "budgie"),
    ("budgie-panel", "budgie"),
    ("gala", "pantheon"),
    ("wingpanel", "pantheon"),
    ("dde-desktop", "deepin"),
)


@dataclass(frozen=True)
class DesktopContext:
    """Resolved paths and flags for desktop synchronization."""

    profile_root: Path
    home: Path
    config_dir: Path
    data_dir: Path
    os_type: str
    mode: str
    dry_run: bool
    backup: bool
    timestamp: str


def run_out(cmd: list[str], timeout: float = 2.0) -> str:
    """Run CMD quietly and return stripped stdout, or empty string on error."""
    try:
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=timeout,
            check=False,
        )
        return proc.stdout.strip() if proc.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        return ""


def detect_env(home: Path | None = None, env: dict[str, str] | None = None) -> str:
    """Detect the active or installed desktop environment name."""
    e = env if env is not None else os.environ
    h = home or Path.home()
    raw = (
        e.get("XDG_CURRENT_DESKTOP")
        or e.get("XDG_SESSION_DESKTOP")
        or e.get("DESKTOP_SESSION")
        or ""
    ).lower()
    for needle, target in DE_TOKENS:
        if needle in raw:
            return target
    if shutil.which("pgrep"):
        for proc_name, target in DE_PROCS:
            if run_out(["pgrep", "-x", proc_name]):
                return target
    markers = (
        (h / ".config/plasmarc", "kde"),
        (h / ".config/kwinrc", "kde"),
        (Path("/usr/local/share/plasma"), "kde"),
        (Path("/usr/share/plasma"), "kde"),
        (h / ".config/dconf", "gnome"),
        (Path("/usr/share/gnome-shell"), "gnome"),
        (Path("/usr/local/share/gnome-shell"), "gnome"),
    )
    for path, target in markers:
        if path.exists():
            return target
    for key, target in (("mate", "mate"), ("cinnamon", "cinnamon"), ("xfce4", "xfce"), ("lxqt", "lxqt"), ("cosmic", "cosmic")):
        for base in (h / ".config", Path("/usr/share"), Path("/usr/local/share")):
            if (base / key).is_dir():
                return target
    return "gnome"


def has_dbus(env: dict[str, str] | None = None) -> bool:
    """Return True when a user D-Bus session socket or address is active."""
    e = env if env is not None else os.environ
    if e.get("DBUS_SESSION_BUS_ADDRESS"):
        return True
    rt = e.get("XDG_RUNTIME_DIR", "")
    return bool(rt and (Path(rt) / "bus").is_socket())


def _read_kde_val(config_dir: Path, group: str, key: str) -> str:
    """Read a key from kdeglobals using kreadconfig6/5 or INI fallback."""
    for tool in ("kreadconfig6", "kreadconfig5"):
        if shutil.which(tool):
            return run_out([tool, "--file", "kdeglobals", "--group", group, "--key", key])
    ini = config_dir / "kdeglobals"
    if not ini.is_file():
        return ""
    section = ""
    target = f"[{group}]"
    for line in ini.read_text(encoding="utf-8", errors="ignore").splitlines():
        if line.startswith("["):
            section = line.strip()
        elif section == target and "=" in line:
            k, v = line.split("=", 1)
            if k.strip() == key:
                return v.strip()
    return ""


def detect_scheme(de: str, config_dir: Path, os_type: str = "Linux") -> str:
    """Detect preferred color scheme ('dark' or 'light') for DE."""
    if os_type == "Darwin" and shutil.which("defaults"):
        out = run_out(["defaults", "read", "-g", "AppleInterfaceStyle"]).lower()
        return "dark" if "dark" in out else "light"
    if de in ("gnome", "budgie", "pantheon") and shutil.which("gsettings"):
        out = run_out(["gsettings", "get", "org.gnome.desktop.interface", "color-scheme"])
        if "prefer-dark" in out:
            return "dark"
        if "prefer-light" in out or "default" in out:
            return "light"
    elif de in ("kde", "lxqt"):
        cs = _read_kde_val(config_dir, "General", "ColorScheme").lower()
        if any(k in cs for k in ("dark", "night", "black", "obsidian")):
            return "dark"
        if any(k in cs for k in ("light", "breeze")):
            return "light"
        laf = _read_kde_val(config_dir, "KDE", "LookAndFeelPackage").lower()
        if "dark" in laf:
            return "dark"
        if "breeze.desktop" in laf:
            return "light"
        bg = _read_kde_val(config_dir, "Colors:Window", "BackgroundNormal")
        parts = [p.strip() for p in bg.split(",")]
        if len(parts) >= 3 and all(p.isdigit() for p in parts[:3]):
            r, g, b = int(parts[0]), int(parts[1]), int(parts[2])
            return "dark" if (r * 299 + g * 587 + b * 114) / 1000 < 128 else "light"
    elif de == "xfce" and shutil.which("xfconf-query"):
        out = run_out(["xfconf-query", "-c", "xsettings", "-p", "/Net/ThemeName"])
        if out and out != "''":
            return "dark" if "dark" in out.lower() else "light"
    elif de in ("cinnamon", "mate") and shutil.which("gsettings"):
        schema = "org.mate.interface" if de == "mate" else "org.cinnamon.desktop.interface"
        out = run_out(["gsettings", "get", schema, "gtk-theme"]).lower()
        if out and out != "''":
            return "dark" if ("dark" in out or "black" in out) else "light"
    elif de == "cosmic":
        f = config_dir / "cosmic/com.system76.CosmicTheme.Mode/v1/is_dark"
        if f.is_file():
            return "dark" if "true" in f.read_text(encoding="utf-8", errors="ignore").lower() else "light"
    if has_dbus() and shutil.which("gdbus"):
        out = run_out([
            "gdbus", "call", "--session",
            "--dest", "org.freedesktop.portal.Desktop",
            "--object-path", "/org/freedesktop/portal/desktop",
            "--method", "org.freedesktop.portal.Settings.Read",
            "org.freedesktop.appearance", "color-scheme",
        ])
        if "uint32 1" in out:
            return "dark"
        if "uint32 2" in out:
            return "light"
    return "dark"


def pick_theme(candidates: tuple[str, ...], data_dir: Path, home: Path) -> str:
    """Return the first theme directory present on disk, or first candidate."""
    bases = (Path("/usr/share/themes"), Path("/usr/local/share/themes"), data_dir / "themes", home / ".themes")
    for cand in candidates:
        if any((b / cand).is_dir() for b in bases):
            return cand
    return candidates[0]
