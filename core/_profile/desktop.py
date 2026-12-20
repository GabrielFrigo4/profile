"""GTK 3/4 settings rendering, legacy cleanup, and XDG desktop sync."""

from __future__ import annotations

import os
import shutil
from pathlib import Path
from typing import Callable

from . import ui
from .desktop_detect import (
    DesktopContext,
    detect_env,
    detect_scheme,
    has_dbus,
    pick_theme,
    run_out,
)

__all__ = [
    "DesktopContext",
    "detect_env",
    "detect_scheme",
    "has_dbus",
    "install_generated",
    "pick_theme",
    "render_gtk_ini",
    "sync_all",
]


def render_gtk_ini(src_text: str, version: str, icon: str, cursor: str, blink: str, mod: str, snd: str, theme: str, dark: str) -> str:
    """Render an adapted GTK settings.ini payload for the detected DE."""
    out: list[str] = []
    for line in src_text.splitlines():
        if line.startswith("gtk-icon-theme-name="):
            out.append(f"gtk-icon-theme-name={icon}")
        elif line.startswith("gtk-cursor-theme-name="):
            out.append(f"gtk-cursor-theme-name={cursor}")
        elif line.startswith("gtk-cursor-blink-time="):
            out.append(f"gtk-cursor-blink-time={blink}")
        elif line.startswith("gtk-theme-name="):
            out.append(f"gtk-theme-name={theme}")
        elif line.startswith("gtk-application-prefer-dark-theme="):
            out.append(f"gtk-application-prefer-dark-theme={dark}")
        elif line.startswith(("gtk-modules=", "gtk-sound-theme-name=")):
            continue
        elif line.startswith("gtk-menu-images="):
            out.append(line)
            if version == "3.0" and mod:
                out.append(f"gtk-modules={mod}")
        elif line.startswith("gtk-primary-button-warps-slider="):
            out.append(line)
            if snd:
                out.append(f"gtk-sound-theme-name={snd}")
        else:
            out.append(line)
    return "\n".join(out) + "\n"


def install_generated(content: str, dst: Path, ctx: DesktopContext, tag: str = "") -> None:
    """Materialize generated text CONTENT into DST with mode 0644."""
    if ctx.mode == "pull":
        return
    if ctx.mode == "status":
        ok_sync = dst.is_file() and not dst.is_symlink() and dst.read_text(encoding="utf-8", errors="ignore") == content
        label = f"{dst} ({tag})" if tag else str(dst)
        ui.ok(f"[IN-SYNC] {label}") if ok_sync else ui.warn(f"[DRIFT] {dst}")
        return
    if ctx.dry_run:
        label = f"{dst} ({tag})" if tag else str(dst)
        ui.sub(f"[DRY-RUN] {label}")
        return
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.is_symlink():
        dst.unlink()
    elif dst.is_file() and dst.read_text(encoding="utf-8", errors="ignore") == content:
        ui.sub(f"[OK] {dst}")
        return
    elif dst.exists():
        if ctx.backup:
            bak = dst.with_name(f"{dst.name}.bak.{ctx.timestamp}")
            dst.rename(bak)
            ui.warn(f"[BACKUP] {bak}")
        elif dst.is_dir():
            shutil.rmtree(dst)
    dst.write_text(content, encoding="utf-8")
    try:
        dst.chmod(0o644)
    except OSError:
        pass
    ui.ok(f"[COPY] {dst} ({tag})" if tag else f"[COPY] {dst}")


def sync_all(ctx: DesktopContext, sync_item: Callable[..., None]) -> None:
    """Synchronize XDG desktop shortcuts, Openbox config, and GTK 3/4 themes."""
    ui.step("Atalhos XDG de desktop, WMs e toolkits gráficos (GTK 3/4)...")
    apps_dir = ctx.profile_root / "desktop/applications"
    if apps_dir.is_dir():
        for app in sorted(apps_dir.glob("*.desktop")):
            dst = ctx.data_dir / "applications" / app.name
            sync_item(app, dst)
            if ctx.mode == "sync" and not ctx.dry_run and dst.is_file() and not dst.is_symlink():
                try:
                    dst.chmod(0o644)
                except OSError:
                    pass
        if ctx.mode == "sync" and shutil.which("update-desktop-database"):
            if ctx.dry_run:
                ui.sub(f"[DRY-RUN] update-desktop-database {ctx.data_dir / 'applications'}")
            elif (ctx.data_dir / "applications").is_dir():
                run_out(["update-desktop-database", str(ctx.data_dir / "applications")])

    if ctx.os_type != "Darwin":
        sync_item(ctx.profile_root / "desktop/openbox/rc.xml", ctx.config_dir / "openbox/rc.xml")

    de = detect_env(ctx.home)
    scheme = detect_scheme(de, ctx.config_dir, ctx.os_type)
    dark = "true" if scheme == "dark" else "false"
    icon, cursor, blink, mod, snd = "Adwaita", "Adwaita", "1200", "", ""
    if de in ("kde", "lxqt"):
        cursor = "breeze_cursors"
        icon, theme = ("breeze-dark", "Breeze-Dark") if scheme == "dark" else ("breeze", "Breeze")
        if de == "kde":
            blink, mod, snd = "1000", "colorreload-gtk-module", "ocean"
    elif de == "cinnamon":
        theme = "Mint-Y-Dark" if scheme == "dark" else "Mint-Y"
    elif de == "mate":
        theme = pick_theme(("Yaru-MATE-dark", "BlackMATE") if scheme == "dark" else ("Yaru-MATE", "MATE"), ctx.data_dir, ctx.home)
    elif de == "xfce":
        theme = "Greybird-dark" if scheme == "dark" else "Greybird"
    elif de == "cosmic":
        theme = "cosmic-dark" if scheme == "dark" else "cosmic"
        if Path("/usr/share/icons/Cosmic").is_dir() or Path("/usr/local/share/icons/Cosmic").is_dir():
            icon = "Cosmic"
    else:
        cands = ("adw-gtk3-dark", "Yaru-dark", "Adwaita-dark") if scheme == "dark" else ("adw-gtk3", "Yaru", "Adwaita")
        theme = pick_theme(cands, ctx.data_dir, ctx.home)

    if icon == "Adwaita" and not any((p / "Adwaita").is_dir() for p in (Path("/usr/share/icons"), Path("/usr/local/share/icons"), ctx.data_dir / "icons", ctx.home / ".icons")):
        icon = "breeze-dark" if scheme == "dark" else "breeze"

    for ver in ("3.0", "4.0"):
        src_css = ctx.profile_root / f"desktop/gtk-{ver}/gtk.css"
        if src_css.is_file():
            css = src_css.read_text(encoding="utf-8")
            if (de == "kde" or (ctx.config_dir / f"gtk-{ver}/colors.css").is_file()) and "colors.css" not in css:
                if css and not css.endswith("\n"):
                    css += "\n"
                css += "@import 'colors.css';\n"
            install_generated(css, ctx.config_dir / f"gtk-{ver}/gtk.css", ctx)

    for stale in (
        ctx.data_dir / "themes/Emacs-Doom-Dark",
        ctx.data_dir / "themes/Emacs-Kanagawa-Dark",
        ctx.home / ".themes/Emacs-Doom-Dark",
        ctx.home / ".themes/Emacs-Kanagawa-Dark",
        ctx.data_dir / "themes/Adwaita-dark",
    ):
        if not stale.is_symlink():
            continue
        if stale.name == "Adwaita-dark":
            target_s = os.readlink(stale)
            if "adw-gtk3" not in target_s and "Emacs-" not in target_s and stale.exists():
                continue
        if ctx.mode == "status":
            ui.warn(f"[LEGACY-LINK] {stale}")
        elif ctx.mode == "sync" and ctx.dry_run:
            ui.sub(f"[DRY-RUN CLEAN] {stale}")
        elif ctx.mode == "sync":
            stale.unlink(missing_ok=True)
            ui.ok(f"[CLEAN] {stale}")

    for ver in ("3.0", "4.0"):
        src_ini = ctx.profile_root / f"desktop/gtk-{ver}/settings.ini"
        if src_ini.is_file():
            rendered = render_gtk_ini(src_ini.read_text(encoding="utf-8"), ver, icon, cursor, blink, mod, snd, theme, dark)
            install_generated(rendered, ctx.config_dir / f"gtk-{ver}/settings.ini", ctx, tag=theme)

    if ctx.mode == "sync" and de == "gnome" and has_dbus() and shutil.which("gsettings"):
        for gkey, gval in (("gtk-theme", theme), ("icon-theme", icon), ("cursor-theme", cursor)):
            cur = run_out(["gsettings", "get", "org.gnome.desktop.interface", gkey])
            if cur and cur != f"'{gval}'":
                if ctx.dry_run:
                    ui.sub(f"[DRY-RUN] gsettings org.gnome.desktop.interface {gkey}={gval}")
                else:
                    run_out(["gsettings", "set", "org.gnome.desktop.interface", gkey, gval])
                    ui.ok(f"[GSETTINGS] {gkey} -> {gval}")
