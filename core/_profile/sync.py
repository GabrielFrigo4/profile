"""Core declarative dotfile synchronization orchestrator."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

from . import desktop, display, extensions, ui
from .fs import normalize_pulled, sync_item, win_vim_junction

__all__ = ["normalize_pulled", "run_sync", "sync_item"]


def run_sync(profile_root: Path, argv: list[str]) -> int:
    """Execute the full declarative Profile synchronization pass."""
    dry_run, backup, mode = False, False, "sync"
    with_ext = False
    headless = os.environ.get("PROFILE_HEADLESS", "0") == "1"
    for arg in argv:
        if arg in ("--dry-run", "-n"):
            dry_run = True
        elif arg in ("--backup", "-b"):
            backup = True
        elif arg in ("--status", "-s"):
            mode = "status"
        elif arg == "--pull":
            mode = "pull"
        elif arg in ("--extensions", "-e"):
            with_ext = True
        elif arg == "--headless":
            headless = True

    os_type = platform.system()
    is_win = os_type == "Windows" or os.environ.get("MSYSTEM", "") != ""
    home = Path(os.environ.get("HOME") or str(Path.home()))
    config_dir = Path(os.environ.get("XDG_CONFIG_HOME") or str(home / ".config"))
    data_dir = Path(os.environ.get("XDG_DATA_HOME") or str(home / ".local/share"))
    win_home = Path(os.environ.get("USERPROFILE") or str(home))
    win_appdata = Path(os.environ.get("APPDATA") or str(win_home / "AppData/Roaming"))
    win_local = Path(os.environ.get("LOCALAPPDATA") or str(win_home / "AppData/Local"))
    stamp = datetime.now().strftime("%Y%m%d%H%M%S")

    def _s(rel: str, dst: Path) -> None:
        sync_item(profile_root / rel, dst, mode, dry_run, backup, stamp, False)

    def _sc(rel: str, dst: Path) -> None:
        sync_item(profile_root / rel, dst, mode, dry_run, backup, stamp, True)

    hl_tag = " headless" if headless else ""
    ui.step(f"Sincronizando ecossistema ({os_type} - {mode}{hl_tag}) a partir de: {profile_root}")
    if dry_run:
        ui.warn("Modo DRY-RUN ativado (nenhum arquivo sera modificado).")

    ui.step("Formatadores globais e linters...")
    for tf in (".clang-format", ".prettierrc", ".stylua.toml", ".editorconfig"):
        _s(f"tools/{tf}", home / tf)
        if is_win and win_home != home:
            _s(f"tools/{tf}", win_home / tf)
    _s("tools/mermaid-puppeteer.json", home / ".mermaid-puppeteer-config.json")
    _s("tools/mermaid-theme.json", home / ".mermaid-theme-config.json")
    if is_win and win_home != home:
        _s("tools/mermaid-puppeteer.json", win_home / ".mermaid-puppeteer-config.json")
        _s("tools/mermaid-theme.json", win_home / ".mermaid-theme-config.json")
    clangd_dst = (win_local if is_win else config_dir) / "clangd/config.yaml"
    ruff_dst = (win_appdata if is_win else config_dir) / "ruff/ruff.toml"
    pandoc_dst = (win_appdata if is_win else data_dir) / "pandoc/filters/mermaid.lua"
    _s("tools/clangd.yaml", clangd_dst)
    _s("tools/ruff.toml", ruff_dst)
    _s("tools/mermaid.lua", pandoc_dst)

    if not headless:
        ui.step("Editores modernos (Zed, VSCode, VSCodium, Antigravity IDE)...")
        ed_dir = win_appdata if is_win else (home / "Library/Application Support" if os_type == "Darwin" else config_dir)
        _sc("editors/zed/settings.json", (ed_dir / "Zed/settings.json") if is_win else (config_dir / "zed/settings.json"))
        _sc("editors/vscode/settings.json", ed_dir / "Code/User/settings.json")
        if os_type != "Darwin" and not is_win:
            _sc("editors/vscode/settings.json", config_dir / "Code - OSS/User/settings.json")
        _sc("editors/vscodium/settings.json", ed_dir / "VSCodium/User/settings.json")
        _sc("editors/antigravity/settings.json", ed_dir / "Antigravity/User/settings.json")
        agy_alt = ed_dir / "Antigravity IDE/User"
        if agy_alt.is_dir() or (agy_alt / "settings.json").is_symlink():
            _sc("editors/antigravity/settings.json", agy_alt / "settings.json")
        if is_win and mode != "pull":
            vf = (win_home / "vimfiles") if (win_home / "vimfiles").is_dir() else ((home / "vimfiles") if (home / "vimfiles").is_dir() else None)
            if vf:
                win_vim_junction(vf, win_home / ".vim", mode, dry_run)
                if home != win_home:
                    win_vim_junction(vf, home / ".vim", mode, dry_run)

    ui.step("Emuladores de terminal e multiplexadores...")
    _s("terminals/tmux/tmux.conf", config_dir / "tmux/tmux.conf")
    _s("terminals/tmux/tmux.conf", home / ".tmux.conf")
    if is_win:
        if not headless:
            _sc("terminals/windows-terminal/settings.json", win_local / "Packages/Microsoft.WindowsTerminal_8wekyb3d8bbwe/LocalState/settings.json")
        _s("terminals/zellij/config.kdl", win_appdata / "zellij/config.kdl")
    else:
        _s("terminals/zellij/config.kdl", config_dir / "zellij/config.kdl")
        if os_type != "Darwin":
            ti = profile_root / "terminals/terminfo/linux.terminfo"
            if ti.is_file() and shutil.which("tic") and mode == "sync" and not dry_run:
                subprocess.run(["tic", "-o", str(home / ".terminfo"), str(ti)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
            if not headless:
                _s("terminals/foot/foot.ini", config_dir / "foot/foot.ini")
                for xr in (".Xresources", ".Xdefaults"):
                    _s("terminals/xterm/Xresources", home / xr)
                for kp in ("Bash", "Shell", "Zsh"):
                    _sc(f"terminals/konsole/{kp}.profile", data_dir / f"konsole/{kp}.profile")
                if os.environ.get("DISPLAY") and (home / ".Xresources").is_file() and shutil.which("xrdb") and mode == "sync" and not dry_run:
                    subprocess.run(["xrdb", "-merge", str(home / ".Xresources")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
                dctx = desktop.DesktopContext(profile_root, home, config_dir, data_dir, os_type, mode, dry_run, backup, stamp)
                display.sync_all(dctx, lambda a, b: sync_item(a, b, mode, dry_run, backup, stamp, False))
                desktop.sync_all(dctx, lambda a, b: sync_item(a, b, mode, dry_run, backup, stamp, False))

    ui.step("Agentes de IA (Skills & Rules para Antigravity & Gemini)...")
    _s("agents/skills", home / ".gemini/config/skills")
    _s("agents/rules", home / ".gemini/config/rules")
    if is_win and win_home != home:
        _s("agents/skills", win_home / ".gemini/config/skills")
        _s("agents/rules", win_home / ".gemini/config/rules")

    if not headless and with_ext:
        ext_args = ["status"] if mode == "status" else (["install", "--dry-run"] if dry_run else ["install"])
        extensions.run_extensions(profile_root, ext_args)

    ui.ok(f"Operacao ({mode}) concluida com sucesso!")
    return 0
