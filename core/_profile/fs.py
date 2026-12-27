"""Filesystem primitives for linking, copy-mode isolation, pull, and junctions."""

from __future__ import annotations

import filecmp
import json
import os
import shutil
import subprocess
from pathlib import Path

from . import _compat, ui


def dirs_equal(a: Path, b: Path) -> bool:
    """Return True when directories A and B have identical recursive contents."""
    dcmp = filecmp.dircmp(a, b)
    if dcmp.left_only or dcmp.right_only or dcmp.diff_files or dcmp.funny_files:
        return False
    return all(dirs_equal(a / sub, b / sub) for sub in dcmp.common_dirs)


def normalize_pulled(path: Path) -> None:
    """Normalize CRLF to LF and run Prettier when available on JSON/YAML."""
    if path.suffix.lower() not in (".json", ".jsonc", ".yml", ".yaml") or not path.is_file():
        return
    raw = path.read_bytes()
    if b"\r" in raw:
        path.write_bytes(raw.replace(b"\r", b""))
    prettier = shutil.which("prettier")
    if not prettier:
        return
    if prettier.lower().endswith(".ps1") and shutil.which("pwsh"):
        subprocess.run(["pwsh", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", prettier, "--write", str(path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    else:
        subprocess.run([prettier, "--write", str(path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)


def _links_match(dst: Path, src: Path) -> bool:
    """Return True when symlink DST resolves to the same target as SRC."""
    try:
        raw = os.readlink(dst)
        if raw == str(src):
            return True
        if os.name == "nt":
            norm_raw = raw.removeprefix("\\\\?\\")
            norm_src = str(src).removeprefix("\\\\?\\")
            if os.path.normcase(os.path.normpath(norm_raw)) == os.path.normcase(os.path.normpath(norm_src)):
                return True
        return dst.resolve() == src.resolve()
    except OSError:
        return False


def _normalize_wt_settings(path: Path) -> dict[str, object] | None:
    """Parse Windows Terminal settings ignoring dynamic WSL profiles."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(data, dict):
        return None
    profiles = data.get("profiles")
    if isinstance(profiles, dict) and isinstance(profiles.get("list"), list):
        kept = [p for p in profiles["list"] if not (isinstance(p, dict) and p.get("source") == "Microsoft.WSL")]
        data = {**data, "profiles": {**profiles, "list": kept}}
    return data


def _files_match(src: Path, dst: Path, copy_only: bool) -> bool:
    """Return True when SRC and DST match, tolerating WT dynamic WSL JSON rewrites."""
    if not (src.is_file() and dst.is_file()):
        return False
    if filecmp.cmp(src, dst, shallow=False):
        return True
    if copy_only and src.name == "settings.json" and "windows-terminal" in src.parts:
        a, b = _normalize_wt_settings(src), _normalize_wt_settings(dst)
        return a is not None and b is not None and a == b
    return False


def sync_item(src: Path, dst: Path, mode: str = "sync", dry_run: bool = False, backup: bool = False, timestamp: str = "", copy_only: bool = False) -> None:
    """Synchronize, audit, or pull a single file or directory item."""
    if not src.exists():
        return
    if mode == "status":
        if not dst.exists() and not dst.is_symlink():
            ui.warn(f"[MISSING] {dst}")
            return
        if copy_only:
            if dst.is_symlink():
                ui.warn(f"[DRIFT-LINK] {dst}")
                return
        elif dst.is_symlink():
            ok_link = _links_match(dst, src)
            ui.ok(f"[IN-SYNC] {dst}") if ok_link else ui.warn(f"[DRIFT] {dst}")
            return
        if src.is_dir() and dst.is_dir():
            ui.ok(f"[IN-SYNC-DIR] {dst}") if dirs_equal(src, dst) else ui.warn(f"[DRIFT-DIR] {dst}")
            return
        ok_f = _files_match(src, dst, copy_only)
        ui.ok(f"[IN-SYNC] {dst}") if ok_f else ui.warn(f"[DRIFT] {dst}")
        return

    if mode == "pull":
        if not dst.exists() or dst.is_symlink():
            return
        if src.is_dir() and dst.is_dir() and not dirs_equal(src, dst):
            if dry_run:
                ui.sub(f"[DRY-RUN PULL] {dst} -> {src}")
            else:
                shutil.copytree(dst, src, dirs_exist_ok=True)
                ui.ok(f"[RECONCILED-DIR] {src} <- {dst}")
            return
        if src.is_file() and dst.is_file() and not filecmp.cmp(src, dst, shallow=False):
            if dry_run:
                ui.sub(f"[DRY-RUN PULL] {dst} -> {src}")
            else:
                shutil.copy2(dst, src)
                normalize_pulled(src)
                ui.ok(f"[RECONCILED] {src} <- {dst}")
        return

    if dry_run:
        ui.sub(f"[DRY-RUN COPY] {src} -> {dst}" if copy_only else f"[DRY-RUN] {src} -> {dst}")
        return

    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.is_symlink():
        if not copy_only and _links_match(dst, src):
            ui.sub(f"[OK] {dst}")
            return
        dst.unlink()
    elif dst.exists():
        if src.is_dir() and dst.is_dir() and dirs_equal(src, dst):
            ui.sub(f"[OK-DIR] {dst}")
            return
        if _files_match(src, dst, copy_only):
            ui.sub(f"[OK] {dst}")
            return
        if backup:
            bak = dst.with_name(f"{dst.name}.bak.{timestamp}")
            dst.rename(bak)
            ui.warn(f"[BACKUP] {bak}")
        elif dst.is_dir():
            shutil.rmtree(dst)
        else:
            dst.unlink()

    if copy_only:
        if src.is_dir():
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)
            try:
                dst.chmod(0o644)
            except OSError:
                pass
        ui.ok(f"[COPY] {dst}")
        return

    os.environ["MSYS"] = "winsymlinks:nativestrict"
    try:
        dst.symlink_to(src, target_is_directory=src.is_dir())
        ui.ok(f"[LINK] {dst}")
    except OSError:
        if src.is_dir():
            shutil.copytree(src, dst)
        else:
            shutil.copy2(src, dst)
        ui.warn(f"[COPY] {dst} (Modo de Desenvolvedor desativado)")


def win_vim_junction(src_dir: Path, dst_link: Path, mode: str, dry_run: bool) -> None:
    """Create or audit a Windows directory junction from DST_LINK to SRC_DIR."""
    if not src_dir.is_dir():
        return
    in_sync = False
    if dst_link.exists() or dst_link.is_symlink() or _compat.is_junction(dst_link):
        try:
            in_sync = dst_link.resolve() == src_dir.resolve()
        except OSError:
            in_sync = False
    if mode == "status":
        if not dst_link.exists() and not dst_link.is_symlink():
            ui.warn(f"[MISSING] {dst_link} -> {src_dir}")
        elif in_sync:
            ui.ok(f"[IN-SYNC-JUNCTION] {dst_link}")
        else:
            ui.warn(f"[DRIFT] {dst_link}")
        return
    if dry_run:
        ui.sub(f"[OK] {dst_link}" if in_sync else f"[DRY-RUN JUNCTION] {dst_link} -> {src_dir}")
        return
    if in_sync:
        ui.sub(f"[OK] {dst_link}")
        return
    dst_link.parent.mkdir(parents=True, exist_ok=True)
    if shutil.which("cmd.exe"):
        rc = subprocess.run(["cmd.exe", "/c", "mklink", "/J", str(dst_link), str(src_dir)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False).returncode
        ui.ok(f"[JUNCTION] {dst_link} -> {src_dir}") if rc == 0 else ui.warn(f"[JUNCTION] Falha ao criar junction {dst_link} -> {src_dir}")
    else:
        try:
            dst_link.symlink_to(src_dir, target_is_directory=True)
            ui.ok(f"[JUNCTION] {dst_link} -> {src_dir}")
        except OSError:
            ui.warn(f"[JUNCTION] Falha ao criar link {dst_link} -> {src_dir}")
