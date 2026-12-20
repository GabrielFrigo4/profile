"""IDE declarative extensions installation, export, and status audit."""

from __future__ import annotations

import platform
import shutil
import subprocess
from pathlib import Path

from . import ui

HELP_TEXT = """Uso: profile.sh extensions [ação] [editor] [opções]

Ações:
  install (padrão)    Instala extensões listadas no manifesto declarativo
  export, dump        Exporta extensões instaladas para o manifesto
  status              Audita e compara extensões instaladas com o manifesto

Editores:
  auto (padrão), vscode, vscodium, antigravity

Opções:
  -n, --dry-run       Simula a ação sem modificar nada
  -h, --help          Exibe esta ajuda
"""


def find_ide_cli(target: str = "auto", os_name: str | None = None) -> str:
    """Resolve the installed IDE CLI binary for TARGET on OS_NAME."""
    is_freebsd = (os_name or platform.system()) == "FreeBSD"
    order: dict[str, tuple[str, ...]] = {
        "antigravity": ("antigravity", "antigravity-ide"),
        "vscodium": ("codium", "vscodium", "code-oss") + (("code", "vscode") if is_freebsd else ()),
        "vscode": () if is_freebsd else ("code", "vscode"),
        "auto": ("antigravity", "antigravity-ide", "codium", "vscodium", "code-oss", "code", "vscode"),
    }
    for binary in order.get(target, order["auto"]):
        if shutil.which(binary):
            return binary
    return ""


def target_from_cli(cli_name: str, os_name: str | None = None) -> str:
    """Map an IDE CLI binary name to its declarative editor folder name."""
    if cli_name in ("antigravity", "antigravity-ide"):
        return "antigravity"
    if cli_name in ("codium", "vscodium", "code-oss"):
        return "vscodium"
    if cli_name in ("code", "vscode"):
        return "vscodium" if (os_name or platform.system()) == "FreeBSD" else "vscode"
    return "vscode"


def run_extensions(profile_root: Path, argv: list[str], os_name: str | None = None) -> int:
    """Execute extensions subcommand (install, export/dump, or status)."""
    action, target, dry_run = "install", "auto", False
    for arg in argv:
        if arg in ("--help", "-h"):
            print(HELP_TEXT, end="")
            return 0
        if arg in ("install", "export", "dump", "status"):
            action = arg
        elif arg in ("antigravity", "vscode", "vscodium"):
            target = arg
        elif arg in ("--dry-run", "-n"):
            dry_run = True

    cli = find_ide_cli(target, os_name=os_name)
    if not cli:
        ui.warn("Nenhuma CLI de editor encontrada (antigravity, code, vscode, code-oss, codium).")
        return 0
    if target == "auto":
        target = target_from_cli(cli, os_name=os_name)
    ext_file = profile_root / "editors" / target / "extensions.txt"

    if action in ("export", "dump"):
        ui.step(f"Exportando extensões de {cli} para {ext_file}...")
        ext_file.parent.mkdir(parents=True, exist_ok=True)
        out = subprocess.check_output([cli, "--list-extensions"], text=True)
        lines = sorted({ln.strip() for ln in out.splitlines() if ln.strip()})
        ext_file.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
        ui.ok("Extensões exportadas com sucesso!")
        return 0

    if not ext_file.is_file():
        ui.info(f"Manifesto não encontrado: {ext_file}")
        return 0

    installed: set[str] = set()
    if action == "status":
        ui.step(f"Auditando extensões declaradas de {target} ({cli})...")
        proc = subprocess.run([cli, "--list-extensions"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, check=False)
        installed = {ln.strip().lower() for ln in proc.stdout.splitlines() if ln.strip()}
    else:
        ui.step(f"Sincronizando extensões de {target} ({cli})...")

    for raw in ext_file.read_text(encoding="utf-8").splitlines():
        line = raw.replace("\r", "").strip()
        if not line or line.startswith("#"):
            continue
        if action == "status":
            ui.ok(f"[INSTALLED] {line}") if line.lower() in installed else ui.warn(f"[MISSING] {line}")
        elif dry_run:
            ui.sub(f"[DRY-RUN EXT] {cli} --install-extension {line}")
        else:
            subprocess.run([cli, "--install-extension", line, "--force"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
            ui.ok(f"[EXT] {line}")

    ui.ok("Auditoria de extensões concluída!" if action == "status" else "Sincronização de extensões concluída!")
    return 0
