"""Antifragile unit tests for Profile/core/_profile."""

from __future__ import annotations

import os
import stat
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "core"))

from _profile import desktop, display, extensions, sync


class TestProfileSync(unittest.TestCase):
    """Validate declarative sync, headless, dry-run, status, backup, and pull."""

    def test_headless_sync_skips_gui_and_links_cli(self) -> None:
        """Headless mode syncs CLI/linters/multiplexers/agents and omits GUI."""
        with tempfile.TemporaryDirectory() as tmp:
            old_env = {k: os.environ.get(k) for k in ("HOME", "XDG_CONFIG_HOME", "XDG_DATA_HOME", "PROFILE_HEADLESS")}
            try:
                os.environ["HOME"] = tmp
                os.environ["XDG_CONFIG_HOME"] = f"{tmp}/.config"
                os.environ["XDG_DATA_HOME"] = f"{tmp}/.local/share"
                os.environ.pop("PROFILE_HEADLESS", None)
                rc = sync.run_sync(ROOT, ["--headless"])
                self.assertEqual(rc, 0)
                self.assertTrue((Path(tmp) / ".tmux.conf").is_symlink())
                self.assertTrue((Path(tmp) / ".clang-format").is_symlink())
                self.assertTrue((Path(tmp) / ".config/zellij/config.kdl").is_symlink())
                self.assertTrue((Path(tmp) / ".gemini/config/skills").is_symlink())
                for gui in (".config/zed", ".config/Code", ".config/gtk-3.0", ".Xresources", ".xserverrc"):
                    self.assertFalse((Path(tmp) / gui).exists(), f"Unexpected GUI path: {gui}")
            finally:
                for k, v in old_env.items():
                    if v is None:
                        os.environ.pop(k, None)
                    else:
                        os.environ[k] = v

    def test_copy_backup_and_pull_crlf_normalization(self) -> None:
        """Copy mode backs up existing files and pull normalizes CRLF to LF."""
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            src = base / "src.json"
            dst = base / "dst.json"
            src.write_text('{"a": 1}\n', encoding="utf-8")
            dst.write_text('{"old": 0}\n', encoding="utf-8")
            sync.sync_item(src, dst, mode="sync", backup=True, timestamp="20261220", copy_only=True)
            self.assertTrue((base / "dst.json.bak.20261220").is_file())
            self.assertFalse(dst.is_symlink())
            self.assertEqual(dst.read_text(encoding="utf-8"), '{"a": 1}\n')
            dst.write_bytes(b'{"a": 2}\r\n')
            sync.sync_item(src, dst, mode="pull", copy_only=True)
            self.assertNotIn(b"\r", src.read_bytes())
            self.assertIn(b'"a": 2', src.read_bytes())

    def test_dry_run_makes_zero_mutations(self) -> None:
        """Dry-run mode leaves target directory untouched."""
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            src = base / "a.txt"
            dst = base / "nested/b.txt"
            src.write_text("hello\n", encoding="utf-8")
            sync.sync_item(src, dst, mode="sync", dry_run=True)
            self.assertFalse(dst.exists())
            self.assertFalse(dst.parent.exists())

    def test_gtk_ini_render_kde_dark(self) -> None:
        """GTK 3.0 settings.ini renders KDE dark theme, cursor, and colorreload."""
        sample = (
            "[Settings]\n"
            "gtk-icon-theme-name=Adwaita\n"
            "gtk-cursor-theme-name=Adwaita\n"
            "gtk-cursor-blink-time=1200\n"
            "gtk-theme-name=Adwaita\n"
            "gtk-application-prefer-dark-theme=false\n"
            "gtk-menu-images=1\n"
            "gtk-primary-button-warps-slider=true\n"
        )
        out = desktop.render_gtk_ini(sample, "3.0", "breeze-dark", "breeze_cursors", "1000", "colorreload-gtk-module", "ocean", "Breeze-Dark", "true")
        self.assertIn("gtk-theme-name=Breeze-Dark", out)
        self.assertIn("gtk-modules=colorreload-gtk-module", out)
        self.assertIn("gtk-sound-theme-name=ocean", out)

    def test_xauthority_permissions(self) -> None:
        """Xauthority is created with strict 0600 permissions."""
        with tempfile.TemporaryDirectory() as tmp:
            h = Path(tmp)
            display.ensure_xauthority(h, "sync", False)
            xa = h / ".Xauthority"
            self.assertTrue(xa.is_file())
            self.assertEqual(stat.S_IMODE(xa.stat().st_mode), 0o600)

    def test_extensions_freebsd_mapping(self) -> None:
        """FreeBSD maps code/vscode binary to vscodium declarative target."""
        self.assertEqual(extensions.target_from_cli("code", os_name="FreeBSD"), "vscodium")
        self.assertEqual(extensions.target_from_cli("code", os_name="Linux"), "vscode")
        self.assertEqual(extensions.target_from_cli("antigravity", os_name="Linux"), "antigravity")


if __name__ == "__main__":
    unittest.main()
