# Módulo — Auditoria de Pacotes (ZIP e Família TAR)

Especialização modular da `artifact-workbench` para auditar programaticamente pacotes compactados (`.zip`, `.tar`, `.tar.gz`/`.tgz`, `.tar.bz2`/`.tbz2`, `.tar.xz`/`.txz`, `.tar.lzma`/`.tlz`, `.tar.br`, `.tar.zst`/`.tzst`, `.tar.lz4`): CRC, flag UTF-8 `0x800`, proteção contra _path traversal_ e links inseguros, intermediários de build, permissões Unix e preservação byte a byte dos intocados. Para `.log` LaTeX, `Makefile` POSIX e PDF, carregue `references/document-audit.md`.

## 1. Filosofia e Níveis de Severidade

Separe o diagnóstico em três níveis e distinga sempre **checagem programática** de **conferência visual ou de runtime externo**:

- **`[FAIL]` (bloqueante):** corrupção de ZIP (`testzip()`) ou stream/cabeçalho TAR inválido, caminho ou destino de symlink/hardlink inseguro (`..`, raiz absoluta ou letra de drive), arquivo vazio novo/truncado (0 bytes, poupando arquivos já vazios no original como `__init__.py` ou `.gitkeep`), nome não-ASCII sem flag UTF-8 em ZIP, arquivo original ausente ou alteração não solicitada de conteúdo/permissão fora de `expected_changed`, erro fatal (`! `) ou referência indefinida em `.log` LaTeX, extensão não-POSIX em `Makefile` ou página PDF totalmente vazia.
- **`[WARN]` (alerta para revisão):** intermediários de build no pacote, `Overfull \hbox` abaixo de `15pt` ou `Overfull \vbox`, ocorrência de `??` em PDF, página possivelmente órfã, dimensões de página mistas, ausência de `.POSIX:` no `Makefile` ou operadores POSIX modernos (`+=`, `?=`, `::=`, `!=`) em alvo legado/BusyBox.
- **`[OK]` (confirmado):** integridade estrutural verificada no recorte auditado, anotando quando acabamento visual ou runtime externo depende de conferência humana.

## 2. Higiene, Segurança de Caminhos/Symlinks e `AuditReport`

Define extensões/nomes temporários proibidos, validação de caminhos/symlinks e o acumulador `AuditReport`. Ao varrer pastas locais, passe sempre o caminho relativo (`file_path.relative_to(root_directory)`) para `is_junk_name`, evitando falsos positivos em diretórios-pai:

```python
import hashlib
import re
from pathlib import Path, PurePosixPath

BUILD_JUNK_EXTENSIONS = {
    ".aux", ".bbl", ".blg", ".fdb_latexmk", ".fls", ".idx", ".ilg",
    ".ind", ".log", ".nav", ".out", ".snm", ".synctex.gz", ".toc",
}
BUILD_JUNK_FILENAMES = {".DS_Store", "Thumbs.db"}
EMPTY_FILE_SHA256 = hashlib.sha256(b"").hexdigest()


class AuditReport:
    """Structured accumulator for validation failures, warnings, and confirmations."""

    def __init__(self) -> None:
        self.failures: list[str] = []
        self.warnings: list[str] = []
        self.infos: list[str] = []

    def add_failure(self, target: str, message: str) -> None:
        """Record a blocking validation failure."""
        self.failures.append(f"[FAIL] {target}: {message}")

    def add_warning(self, target: str, message: str) -> None:
        """Record a non-blocking validation warning."""
        self.warnings.append(f"[WARN] {target}: {message}")

    def add_info(self, target: str, message: str) -> None:
        """Record a verified structural confirmation."""
        self.infos.append(f"[OK]   {target}: {message}")


def is_junk_name(relative_path: str) -> bool:
    """Return True when a relative path matches temporary build artifacts or OS metadata."""
    candidate = Path(relative_path)
    if candidate.name in BUILD_JUNK_FILENAMES or "__pycache__" in candidate.parts:
        return True
    return relative_path.endswith(".synctex.gz") or candidate.suffix.lower() in BUILD_JUNK_EXTENSIONS


def is_unsafe_archive_path(member_name: str) -> bool:
    """Return True if a member path is absolute, drive-prefixed, or traverses above root."""
    normalized = member_name.replace("\\", "/")
    if normalized.startswith("/") or re.match(r"^[A-Za-z]:", normalized):
        return True
    return ".." in PurePosixPath(normalized).parts


def is_unsafe_symlink_target(member_name: str, link_target: str) -> bool:
    """Return True if a symlink target is empty, absolute, or escapes the archive root."""
    if not link_target:
        return True
    normalized = link_target.replace("\\", "/")
    if normalized.startswith("/") or re.match(r"^[A-Za-z]:", normalized):
        return True
    parent_parts = PurePosixPath(member_name.replace("\\", "/")).parent.parts
    if ".." in parent_parts:
        return True
    depth = sum(1 for part in parent_parts if part not in ("", "."))
    for segment in PurePosixPath(normalized).parts:
        if segment in ("", "."):
            continue
        depth += -1 if segment == ".." else 1
        if depth < 0:
            return True
    return False


def _flush_common_findings(
    report: AuditReport,
    label: str,
    kind: str,
    buckets: dict[str, list[str]],
    seen_files: set[str],
    changed_files: set[str],
    original_hashes: dict[str, str] | None,
    expected_changed: set[str] | None,
    expected_removed: set[str] | None,
) -> None:
    """Emit standardized archive findings and surgical diff checks into REPORT."""
    failure_labels = (
        ("unsafe_paths", f"caminhos inseguros no {kind}"),
        ("unsafe_links", f"links inseguros no {kind}"),
        ("non_utf8", f"nomes nao-ASCII sem flag UTF-8 no {kind}"),
        ("empty", f"arquivos vazios no {kind}"),
        ("mode_drifts", f"permissoes alteradas fora do escopo no {kind}"),
    )
    for key, text in failure_labels:
        items = buckets.get(key)
        if items:
            report.add_failure(label, f"{text}: {', '.join(items[:5])}")
    if buckets["junk"]:
        report.add_warning(label, f"intermediarios/lixo no {kind}: {', '.join(buckets['junk'][:5])}")
    if original_hashes is None:
        return
    missing = sorted(set(original_hashes) - seen_files - (expected_removed or set()))
    if missing:
        report.add_failure(label, f"arquivos originais ausentes no {kind}: {', '.join(missing[:5])}")
    if expected_changed is not None:
        unexpected = sorted(changed_files - expected_changed)
        if unexpected:
            report.add_failure(label, f"alteracoes fora do escopo no {kind}: {', '.join(unexpected[:5])}")


def _check_regular_member(
    name: str,
    raw_bytes: bytes,
    unix_mode: int,
    buckets: dict[str, list[str]],
    changed_files: set[str],
    original_hashes: dict[str, str] | None,
    original_modes: dict[str, int] | None,
    expected_changed: set[str] | None,
) -> None:
    """Validate emptiness, junk status, content hash, and Unix mode of a regular member."""
    if is_junk_name(name):
        buckets["junk"].append(name)
    if not raw_bytes and not (original_hashes and original_hashes.get(name) == EMPTY_FILE_SHA256):
        buckets["empty"].append(name)
    if original_hashes is not None and original_hashes.get(name) != hashlib.sha256(raw_bytes).hexdigest():
        changed_files.add(name)
    if original_modes is not None and name in original_modes:
        current, expected = unix_mode & 0o777, original_modes[name] & 0o777
        if current != expected and (expected_changed is None or name not in expected_changed):
            buckets["mode_drifts"].append(f"{name} ({oct(expected)} -> {oct(current)})")
```

## 3. Integridade de Pacotes (ZIP e Família TAR)

### Auditoria de ZIP (`audit_zip`)

Verifica CRC via `testzip()`, caminhos/symlinks inseguros (`S_IFLNK`, `..` ou absolutos), bit UTF-8 `0x800` em nomes não-ASCII, intermediários, arquivos vazios novos e, com `original_hashes`/`original_modes`, preserva conteúdo e permissões fora de `expected_changed` / `expected_removed`:

```python
import stat
import zipfile


def audit_zip(
    archive_path: Path,
    report: AuditReport,
    original_hashes: dict[str, str] | None = None,
    expected_changed: set[str] | None = None,
    expected_removed: set[str] | None = None,
    original_modes: dict[str, int] | None = None,
) -> None:
    """Validate ZIP CRC integrity, UTF-8 flags, path/symlink safety, and surgical diff bounds."""
    label = str(archive_path)
    try:
        with zipfile.ZipFile(archive_path, "r") as archive:
            corrupted = archive.testzip()
            if corrupted is not None:
                report.add_failure(label, f"CRC corrompido no ZIP: {corrupted}")
                return
            entries = archive.infolist()
            if not entries:
                report.add_warning(label, "ZIP vazio")
                return
            buckets: dict[str, list[str]] = {
                k: [] for k in ("unsafe_paths", "unsafe_links", "non_utf8", "junk", "empty", "mode_drifts")
            }
            seen_files: set[str] = set()
            changed_files: set[str] = set()
            symlink_count = 0
            for entry in entries:
                if is_unsafe_archive_path(entry.filename):
                    buckets["unsafe_paths"].append(entry.filename)
                if any(ord(ch) > 127 for ch in entry.filename) and not (entry.flag_bits & 0x800):
                    buckets["non_utf8"].append(entry.filename)
                if entry.is_dir():
                    continue
                unix_mode = (entry.external_attr >> 16) & 0xFFFF
                if stat.S_ISLNK(unix_mode):
                    symlink_count += 1
                    target = archive.read(entry.filename).decode("utf-8", errors="replace")
                    if is_unsafe_symlink_target(entry.filename, target):
                        buckets["unsafe_links"].append(f"{entry.filename} -> {target!r}")
                    continue
                seen_files.add(entry.filename)
                _check_regular_member(
                    entry.filename, archive.read(entry.filename), unix_mode, buckets,
                    changed_files, original_hashes, original_modes, expected_changed,
                )
            _flush_common_findings(
                report, label, "ZIP", buckets, seen_files, changed_files,
                original_hashes, expected_changed, expected_removed,
            )
            note = f", {symlink_count} symlinks" if symlink_count else ""
            report.add_info(label, f"ZIP integro ({len(seen_files)} arquivos{note})")
    except zipfile.BadZipFile:
        report.add_failure(label, "arquivo ZIP invalido")
```

### Auditoria da Família TAR (`audit_tar`)

Passe **`opener=open_tar_any`** (de `references/archive-core.md`, com `references/archive-codecs.md` para `.zst`/`.lz4`) para cobrir toda a família, ou use o fallback embutido (`.tar`, `.gz`, `.bz2`, `.xz`, `.lzma`, `.br`). Lê cada arquivo regular para detectar stream truncado e distingue symlinks (relativos ao diretório-pai) de hardlinks (relativos à raiz TAR):

```python
import io
import lzma
import tarfile

TAR_ARCHIVE_SUFFIXES = (
    ".tar", ".tar.gz", ".tgz", ".tar.bz2", ".tbz2", ".tar.xz", ".txz",
    ".tar.lzma", ".tlz", ".tar.br", ".tar.zst", ".tzst", ".tar.lz4",
)


def is_tar_archive(archive_path: Path) -> bool:
    """Return True if a filename ends with a supported plain or compressed TAR extension."""
    return archive_path.name.lower().endswith(TAR_ARCHIVE_SUFFIXES)


def _open_tar_default(archive_path: Path) -> tarfile.TarFile:
    """Open plain or stdlib/brotli-compressed TAR archives without external codec hooks."""
    lower_name = archive_path.name.lower()
    if lower_name.endswith((".tar.lzma", ".tlz")):
        return tarfile.open(fileobj=io.BytesIO(lzma.decompress(archive_path.read_bytes(), format=lzma.FORMAT_AUTO)), mode="r:")
    if lower_name.endswith(".tar.br"):
        import brotli

        return tarfile.open(fileobj=io.BytesIO(brotli.decompress(archive_path.read_bytes())), mode="r:")
    if lower_name.endswith((".tar.zst", ".tzst", ".tar.lz4")):
        raise ValueError("passe opener=open_tar_any (references/archive-core.md + archive-codecs.md)")
    return tarfile.open(archive_path, "r:*")


def audit_tar(
    archive_path: Path,
    report: AuditReport,
    opener=None,
    original_hashes: dict[str, str] | None = None,
    expected_changed: set[str] | None = None,
    expected_removed: set[str] | None = None,
    original_modes: dict[str, int] | None = None,
) -> None:
    """Validate TAR stream integrity, member/link safety, and surgical diff bounds."""
    label = str(archive_path)
    try:
        tar_archive = opener(archive_path) if opener is not None else _open_tar_default(archive_path)
        with tar_archive:
            members = tar_archive.getmembers()
            if not members:
                report.add_warning(label, "arquivo TAR vazio")
                return
            buckets: dict[str, list[str]] = {
                k: [] for k in ("unsafe_paths", "unsafe_links", "junk", "empty", "mode_drifts")
            }
            seen_files: set[str] = set()
            changed_files: set[str] = set()
            link_count = 0
            for member in members:
                if is_unsafe_archive_path(member.name):
                    buckets["unsafe_paths"].append(member.name)
                if member.issym():
                    link_count += 1
                    if is_unsafe_symlink_target(member.name, member.linkname):
                        buckets["unsafe_links"].append(f"{member.name} -> {member.linkname!r}")
                    continue
                if member.islnk():
                    link_count += 1
                    if not member.linkname or is_unsafe_archive_path(member.linkname):
                        buckets["unsafe_links"].append(f"{member.name} -> {member.linkname!r}")
                    continue
                if not member.isfile():
                    continue
                seen_files.add(member.name)
                stream = tar_archive.extractfile(member)
                raw_bytes = stream.read() if stream is not None else b""
                _check_regular_member(
                    member.name, raw_bytes, member.mode, buckets,
                    changed_files, original_hashes, original_modes, expected_changed,
                )
            _flush_common_findings(
                report, label, "TAR", buckets, seen_files, changed_files,
                original_hashes, expected_changed, expected_removed,
            )
            note = f", {link_count} links" if link_count else ""
            report.add_info(label, f"TAR integro ({len(members)} entradas, {len(seen_files)} arquivos{note})")
    except Exception as error:
        report.add_failure(label, f"falha ao validar TAR: {error}")
```

## 4. Gotchas Específicos de Pacotes

- **Auditar só temporários e esquecer o exportado final:** rode a auditoria sobre o `.zip` ou `.tar.*` já fechado, confirmando nomes, ausência de extras/ausentes e preservação byte a byte de intocados.
- **Esquecer `opener=open_tar_any` em `.tar.zst`/`.tar.lz4`:** passe `opener=open_tar_any` (de `references/archive-core.md` + `references/archive-codecs.md`) ao auditar Zstd ou LZ4.
- **Vazar o próprio script de auditoria:** mantenha o script temporário fora da pasta empacotada para entrega.
