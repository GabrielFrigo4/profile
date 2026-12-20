"""X11 and Wayland display server configuration and cursor theme sync."""

from __future__ import annotations

import os
import re
import stat
from pathlib import Path
from typing import Callable

from . import desktop, ui


def ensure_xauthority(home: Path, mode: str, dry_run: bool) -> None:
    """Ensure ~/.Xauthority exists as a regular 0600 file."""
    xauth = home / ".Xauthority"
    if mode == "status":
        if xauth.is_symlink():
            ui.warn(f"[DRIFT] {xauth}")
        elif xauth.is_file():
            perm = stat.S_IMODE(xauth.stat().st_mode)
            if perm == 0o600:
                ui.ok(f"[IN-SYNC] {xauth}")
            else:
                ui.warn(f"[DRIFT] {xauth} (esperado: 0600)")
        else:
            ui.warn(f"[MISSING] {xauth}")
        return
    if mode == "pull":
        return
    if dry_run:
        ui.sub(f"[OK] {xauth}" if xauth.is_file() else f"[DRY-RUN] {xauth} (0600)")
        return
    if not xauth.exists() and not xauth.is_symlink():
        fd = os.open(xauth, os.O_CREAT | os.O_WRONLY, 0o600)
        os.close(fd)
        ui.ok(f"[XAUTH] {xauth}")
    elif xauth.is_file() and not xauth.is_symlink():
        try:
            xauth.chmod(0o600)
        except OSError:
            pass


def sync_all(ctx: desktop.DesktopContext, sync_item: Callable[..., None]) -> None:
    """Synchronize Xorg, Wayland portals, cursor theme, and Xauthority."""
    if ctx.os_type == "Darwin":
        return
    ui.step("Display Server (Xorg, Wayland & Cursor Padrão)...")
    sync_item(ctx.profile_root / "desktop/xorg/xserverrc", ctx.home / ".xserverrc")

    src_cur = ctx.profile_root / "desktop/xorg/cursor.theme"
    if src_cur.is_file():
        de = desktop.detect_env(ctx.home)
        cursor = "breeze_cursors" if de in ("kde", "lxqt") else "Adwaita"
        rendered = re.sub(r"^Inherits=.*", f"Inherits={cursor}", src_cur.read_text(encoding="utf-8"), flags=re.MULTILINE)
        desktop.install_generated(rendered, ctx.home / ".icons/default/index.theme", ctx, tag=cursor)
        desktop.install_generated(rendered, ctx.data_dir / "icons/default/index.theme", ctx, tag=cursor)

    sync_item(ctx.profile_root / "desktop/wayland/display.conf", ctx.config_dir / "environment.d/00-display.conf")
    if ctx.mode == "sync" and not ctx.dry_run:
        legacy = (
            (ctx.config_dir / "xdg-desktop-portal/portals.conf", ctx.profile_root / "desktop/wayland/portals.conf"),
            (ctx.config_dir / "autostart-scripts/pipewire-portal-init.sh", ctx.profile_root / "desktop/wayland/pipewire-portal-init.sh"),
        )
        for l_dst, l_src in legacy:
            if l_dst.is_symlink() and os.readlink(l_dst) == str(l_src):
                l_dst.unlink(missing_ok=True)
    sync_item(ctx.profile_root / "desktop/wayland/portals.conf", ctx.config_dir / "xdg-desktop-portal/kde-portals.conf")
    sync_item(ctx.profile_root / "desktop/wayland/plasma-env.sh", ctx.config_dir / "plasma-workspace/env/00-wayland-portal.sh")
    sync_item(ctx.profile_root / "desktop/wayland/pipewire-portal-init.sh", ctx.home / ".local/bin/fix-wayland-screenshare.sh")
    sync_item(ctx.profile_root / "desktop/wayland/pipewire-portal.desktop", ctx.config_dir / "autostart/pipewire-portal.desktop")
    ensure_xauthority(ctx.home, ctx.mode, ctx.dry_run)
