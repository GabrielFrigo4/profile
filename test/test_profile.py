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

from _profile import desktop, display, extensions, fs, sync


class TestProfileSync(unittest.TestCase):
    """Validate declarative sync, headless, dry-run, status, backup, and pull."""

    def test_headless_sync_skips_gui_and_links_cli(self) -> None:
        """Headless mode syncs CLI/linters/multiplexers/agents and omits GUI."""
        with tempfile.TemporaryDirectory() as tmp:
            env_keys = ("HOME", "XDG_CONFIG_HOME", "XDG_DATA_HOME", "USERPROFILE", "APPDATA", "LOCALAPPDATA", "PROFILE_HEADLESS")
            old_env = {k: os.environ.get(k) for k in env_keys}
            try:
                is_win = os.name == "nt" or os.environ.get("MSYSTEM", "") != ""
                os.environ["HOME"] = tmp
                os.environ["XDG_CONFIG_HOME"] = f"{tmp}/.config"
                os.environ["XDG_DATA_HOME"] = f"{tmp}/.local/share"
                os.environ["USERPROFILE"] = tmp
                os.environ["APPDATA"] = f"{tmp}/AppData/Roaming"
                os.environ["LOCALAPPDATA"] = f"{tmp}/AppData/Local"
                os.environ.pop("PROFILE_HEADLESS", None)
                rc = sync.run_sync(ROOT, ["--headless"])
                self.assertEqual(rc, 0)
                self.assertTrue((Path(tmp) / ".tmux.conf").is_symlink())
                self.assertTrue((Path(tmp) / ".clang-format").is_symlink())
                zellij_cfg = Path(tmp) / ("AppData/Roaming/zellij/config.kdl" if is_win else ".config/zellij/config.kdl")
                self.assertTrue(zellij_cfg.is_symlink())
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
        """Xauthority is created with strict 0600 permissions on POSIX."""
        with tempfile.TemporaryDirectory() as tmp:
            h = Path(tmp)
            display.ensure_xauthority(h, "sync", False)
            xa = h / ".Xauthority"
            self.assertTrue(xa.is_file())
            if os.name != "nt":
                self.assertEqual(stat.S_IMODE(xa.stat().st_mode), 0o600)

    def test_links_match_handles_equivalent_paths(self) -> None:
        """Symlink comparison succeeds when target resolves via an alias or alt path."""
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            real_dir = base / "real"
            real_dir.mkdir()
            target = real_dir / "item.txt"
            target.write_text("ok\n", encoding="utf-8")
            alias_dir = base / "alias"
            alias_dir.symlink_to(real_dir, target_is_directory=True)
            dst = base / "link.txt"
            dst.symlink_to(target)
            self.assertTrue(fs._links_match(dst, alias_dir / "item.txt"))
            other = base / "other.txt"
            other.write_text("no\n", encoding="utf-8")
            self.assertFalse(fs._links_match(dst, other))

    def test_windows_terminal_ignores_dynamic_wsl_only(self) -> None:
        """WT status ignores formatting and Microsoft.WSL entries, catching real drift."""
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            src = base / "windows-terminal" / "settings.json"
            dst = base / "LocalState" / "settings.json"
            src.parent.mkdir(parents=True)
            dst.parent.mkdir(parents=True)
            src.write_text('{\n\t"initialCols": 110,\n\t"profiles": {"list": [{"name": "PowerShell"}]}\n}\n', encoding="utf-8")
            dst.write_text(
                '{\n    "initialCols": 110,\n    "profiles": {\n        "list": [\n'
                '            {"name": "PowerShell"},\n'
                '            {"name": "podman-machine-default", "source": "Microsoft.WSL"}\n'
                "        ]\n    }\n}\n",
                encoding="utf-8",
            )
            self.assertTrue(fs._files_match(src, dst, copy_only=True))
            dst.write_text('{\n    "initialCols": 120,\n    "profiles": {"list": [{"name": "PowerShell"}]}\n}\n', encoding="utf-8")
            self.assertFalse(fs._files_match(src, dst, copy_only=True))

    def test_extensions_freebsd_mapping(self) -> None:
        """FreeBSD maps code/vscode binary to vscodium declarative target."""
        self.assertEqual(extensions.target_from_cli("code", os_name="FreeBSD"), "vscodium")
        self.assertEqual(extensions.target_from_cli("code", os_name="Linux"), "vscode")
        self.assertEqual(extensions.target_from_cli("antigravity", os_name="Linux"), "antigravity")


if __name__ == "__main__":
    unittest.main()
