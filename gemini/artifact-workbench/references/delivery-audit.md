# Cartucho — Auditoria Determinística de Entrega

Especialização modular da `artifact-workbench` para auditar programaticamente artefatos e pacotes antes da entrega final — detectando corrupção em ZIP ou família TAR, caminhos ou symlinks/hardlinks inseguros (`..`/absolutos), arquivos apagados acidentalmente ou truncados para 0 bytes, lixo de build vazado, nomes não-ASCII quebrados em ZIP, alterações de conteúdo ou permissões fora do escopo em reempacotamentos cirúrgicos, construções não-POSIX em `Makefile`, erros em logs LaTeX e anomalias geométricas em PDF sem despejar conteúdo bruto no `stdout`. Assume os princípios universais do `SKILL.md` já ativos.

## 1. Filosofia e Níveis de Severidade

"Compilou sem erro" ou "empacotou sem exceção" não prova que a entrega está íntegra. A auditoria separa o diagnóstico em três níveis claros e distingue sempre **checagem programática** de **conferência visual ou de runtime no ambiente alvo**:

- **`[FAIL]` (bloqueante):** corrupção de ZIP (`testzip()`) ou stream/cabeçalho inválido na família TAR, caminho ou destino de symlink/hardlink inseguro (`..`, raiz absoluta ou letra de drive), arquivo vazio novo ou truncado (0 bytes, poupando arquivos legítimos já vazios no original como `__init__.py` ou `.gitkeep`), nomes não-ASCII sem flag UTF-8 em ZIP, arquivo original desaparecido ou divergência não solicitada de conteúdo/permissão fora do escopo durante reempacotamento cirúrgico, erro fatal (`! `) ou referência indefinida em log LaTeX, extensão não-POSIX em `Makefile` (`$(shell ...)`, `ifeq`, `define`, `:=`, _pattern rule_ `%`) ou página totalmente vazia em PDF.
- **`[WARN]` (alerta para revisão):** lixo/intermediários de build presentes em pasta ou pacote, `Overfull \hbox` abaixo de `15pt` ou `Overfull \vbox`, ocorrência de `??` no texto extraído do PDF (pode ser referência quebrada ou operador legítimo de linguagens como C#/JS), página possivelmente órfã (pouco texto e sem imagens), dimensões de página mistas, ausência de `.POSIX:` no topo do `Makefile` ou uso de operadores POSIX modernos (`+=`, `?=`, `::=`, `!=`) que podem falhar em `make` legado/BusyBox.
- **`[OK]` (confirmado):** integridade estrutural verificada no recorte auditado, sempre anotando quando o acabamento visual do PDF ou a execução em runtime externo ainda depende de conferência humana.

Execute as verificações pertinentes em um script temporário no workspace isolado (removido antes do empacotamento), combinando apenas os módulos aplicáveis aos formatos da entrega.

## 2. Higiene de Intermediários, Segurança de Caminhos/Symlinks e Relatório

Define as extensões e nomes temporários que nunca devem vazar para a entrega final (incluindo `.synctex.gz`, `.DS_Store`, `Thumbs.db` e diretórios `__pycache__`), a validação de caminhos e destinos de symlinks seguros dentro de pacotes e o acumulador estruturado `AuditReport`. Ao varrer pastas locais, passe sempre o caminho relativo (`file_path.relative_to(root_directory)`) para `is_junk_name` — assim `__pycache__` dentro da entrega é flagrado sem risco de falso positivo vindo de diretórios-pai.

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
    """Structured accumulator for delivery validation failures, warnings, and confirmations."""

    def __init__(self) -> None:
        self.failures: list[str] = []
        self.warnings: list[str] = []
        self.infos: list[str] = []

    def add_failure(self, target: str, message: str) -> None:
        self.failures.append(f"[FAIL] {target}: {message}")

    def add_warning(self, target: str, message: str) -> None:
        self.warnings.append(f"[WARN] {target}: {message}")

    def add_info(self, target: str, message: str) -> None:
        self.infos.append(f"[OK]   {target}: {message}")


def is_junk_name(relative_path: str) -> bool:
    """Return True when a relative path matches temporary build artifacts or OS metadata."""
    candidate_path = Path(relative_path)
    if candidate_path.name in BUILD_JUNK_FILENAMES or "__pycache__" in candidate_path.parts:
        return True
    if relative_path.endswith(".synctex.gz"):
        return True
    return candidate_path.suffix.lower() in BUILD_JUNK_EXTENSIONS


def is_unsafe_archive_path(member_name: str) -> bool:
    """Return True if an archive member path is absolute, drive-prefixed, or traverses above root."""
    normalized_path = member_name.replace("\\", "/")
    if normalized_path.startswith("/") or re.match(r"^[A-Za-z]:", normalized_path):
        return True
    return ".." in PurePosixPath(normalized_path).parts


def is_unsafe_symlink_target(member_name: str, link_target: str) -> bool:
    """Return True if a symlink target is empty, absolute, or escapes the archive root."""
    if not link_target:
        return True
    normalized_target = link_target.replace("\\", "/")
    if normalized_target.startswith("/") or re.match(r"^[A-Za-z]:", normalized_target):
        return True
    parent_parts = PurePosixPath(member_name.replace("\\", "/")).parent.parts
    if ".." in parent_parts:
        return True
    depth = sum(1 for part in parent_parts if part not in ("", "."))
    for segment in PurePosixPath(normalized_target).parts:
        if segment in ("", "."):
            continue
        if segment == "..":
            depth -= 1
            if depth < 0:
                return True
        else:
            depth += 1
    return False
```

## 3. Integridade de Pacotes (ZIP e Família TAR)

### Auditoria de ZIP, Flag UTF-8, Symlinks e Permissões

Verifica o CRC de cada entrada via `testzip()`, acusa caminhos e destinos de symlinks (`S_IFLNK`) inseguros (`..` ou absolutos), garante que qualquer nome com caracteres não-ASCII tenha o bit 11 (`0x800`, flag UTF-8) ligado para não corromper na extração multiplataforma, denuncia intermediários de build e arquivos vazios novos/truncados (preservando arquivos que já tinham 0 bytes no pacote original) e — quando fornecidos `original_hashes` e/ou `original_modes` — valida ausência de alterações de conteúdo ou permissão Unix fora de `expected_changed` e ausência de arquivos originais sumidos fora de `expected_removed`.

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
    archive_label = str(archive_path)
    try:
        with zipfile.ZipFile(archive_path, "r") as zip_archive:
            corrupted_member = zip_archive.testzip()
            if corrupted_member is not None:
                report.add_failure(archive_label, f"CRC corrompido no ZIP: {corrupted_member}")
                return
            entries = zip_archive.infolist()
            if not entries:
                report.add_warning(archive_label, "ZIP vazio")
                return
            non_utf8_names: list[str] = []
            unsafe_paths: list[str] = []
            unsafe_symlinks: list[str] = []
            junk_files: list[str] = []
            empty_files: list[str] = []
            mode_drifts: list[str] = []
            seen_files: set[str] = set()
            changed_files: set[str] = set()
            symlink_count = 0
            for entry in entries:
                if is_unsafe_archive_path(entry.filename):
                    unsafe_paths.append(entry.filename)
                has_non_ascii = any(ord(character) > 127 for character in entry.filename)
                if has_non_ascii and not (entry.flag_bits & 0x800):
                    non_utf8_names.append(entry.filename)
                if entry.is_dir():
                    continue
                unix_mode = (entry.external_attr >> 16) & 0xFFFF
                if stat.S_ISLNK(unix_mode):
                    symlink_count += 1
                    link_target = zip_archive.read(entry.filename).decode("utf-8", errors="replace")
                    if is_unsafe_symlink_target(entry.filename, link_target):
                        unsafe_symlinks.append(f"{entry.filename} -> {link_target!r}")
                    continue
                seen_files.add(entry.filename)
                if is_junk_name(entry.filename):
                    junk_files.append(entry.filename)
                raw_bytes = zip_archive.read(entry.filename)
                if len(raw_bytes) == 0:
                    was_already_empty = (
                        original_hashes is not None
                        and original_hashes.get(entry.filename) == EMPTY_FILE_SHA256
                    )
                    if not was_already_empty:
                        empty_files.append(entry.filename)
                if original_hashes is not None:
                    content_hash = hashlib.sha256(raw_bytes).hexdigest()
                    if original_hashes.get(entry.filename) != content_hash:
                        changed_files.add(entry.filename)
                if original_modes is not None and entry.filename in original_modes:
                    current_permission = unix_mode & 0o777
                    expected_permission = original_modes[entry.filename] & 0o777
                    if current_permission != expected_permission and (
                        expected_changed is None or entry.filename not in expected_changed
                    ):
                        mode_drifts.append(
                            f"{entry.filename} ({oct(expected_permission)} -> {oct(current_permission)})"
                        )
            if unsafe_paths:
                report.add_failure(archive_label, f"caminhos inseguros no ZIP: {', '.join(unsafe_paths[:5])}")
            if unsafe_symlinks:
                report.add_failure(archive_label, f"symlinks inseguros no ZIP: {', '.join(unsafe_symlinks[:5])}")
            if non_utf8_names:
                report.add_failure(archive_label, f"nomes nao-ASCII sem flag UTF-8: {', '.join(non_utf8_names[:5])}")
            if empty_files:
                report.add_failure(archive_label, f"arquivos vazios no ZIP: {', '.join(empty_files[:5])}")
            if mode_drifts:
                report.add_failure(
                    archive_label,
                    f"permissoes alteradas fora do escopo no ZIP: {', '.join(mode_drifts[:5])}",
                )
            if junk_files:
                report.add_warning(archive_label, f"intermediarios/lixo no ZIP: {', '.join(junk_files[:5])}")
            if original_hashes is not None:
                missing_files = sorted(set(original_hashes.keys()) - seen_files - (expected_removed or set()))
                if missing_files:
                    report.add_failure(
                        archive_label,
                        f"arquivos originais ausentes no ZIP: {', '.join(missing_files[:5])}",
                    )
                if expected_changed is not None:
                    unexpected_changes = sorted(changed_files - expected_changed)
                    if unexpected_changes:
                        report.add_failure(
                            archive_label,
                            f"alteracoes fora do escopo no ZIP: {', '.join(unexpected_changes[:5])}",
                        )
            symlink_note = f", {symlink_count} symlinks" if symlink_count else ""
            report.add_info(archive_label, f"ZIP integro ({len(seen_files)} arquivos{symlink_note})")
    except zipfile.BadZipFile:
        report.add_failure(archive_label, "arquivo ZIP invalido")
```

### Auditoria da Família TAR (`.tar`, `.tar.gz`/`.tgz`, `.tar.bz2`/`.tbz2`, `.tar.xz`/`.txz`, `.tar.lzma`/`.tlz`, `.tar.br`, `.tar.zst`/`.tzst`, `.tar.lz4`)

Abre o pacote pela camada real de descompressão — passando **`opener=open_tar_any`** de `references/archive-io.md` para cobrir toda a família, ou usando o fallback embutido abaixo para `.tar`, `.tar.gz`, `.tar.bz2`, `.tar.xz`, `.tar.lzma`/`.tlz` e `.tar.br` (alertando explicitamente caso `.tar.zst`/`.tar.lz4` seja auditado sem `opener=open_tar_any`). Lê integralmente cada arquivo regular para provar que o stream não está truncado, distingue a semântica de symlinks (relativos ao diretório-pai do membro) de hardlinks (sempre relativos à raiz do arquivo TAR), detecta arquivos vazios novos/truncados, lixo vazado, arquivos desaparecidos (`expected_removed`) e preservação byte a byte e de permissões dos demais itens (`original_hashes`, `original_modes` e `expected_changed`).

```python
import io
import lzma
import tarfile

TAR_ARCHIVE_SUFFIXES = (
    ".tar", ".tar.gz", ".tgz", ".tar.bz2", ".tbz2",
    ".tar.xz", ".txz", ".tar.lzma", ".tlz", ".tar.br",
    ".tar.zst", ".tzst", ".tar.lz4",
)


def is_tar_archive(archive_path: Path) -> bool:
    """Return True if a filename ends with a supported plain or compressed TAR extension."""
    lowercase_name = archive_path.name.lower()
    return any(lowercase_name.endswith(suffix) for suffix in TAR_ARCHIVE_SUFFIXES)


def _open_tar_default(archive_path: Path) -> tarfile.TarFile:
    lowercase_name = archive_path.name.lower()
    if lowercase_name.endswith((".tar.lzma", ".tlz")):
        decompressed_bytes = lzma.decompress(archive_path.read_bytes(), format=lzma.FORMAT_AUTO)
        return tarfile.open(fileobj=io.BytesIO(decompressed_bytes), mode="r:")
    if lowercase_name.endswith(".tar.br"):
        import brotli

        decompressed_bytes = brotli.decompress(archive_path.read_bytes())
        return tarfile.open(fileobj=io.BytesIO(decompressed_bytes), mode="r:")
    if lowercase_name.endswith((".tar.zst", ".tzst", ".tar.lz4")):
        raise ValueError("passe opener=open_tar_any (de references/archive-io.md) para auditar .tar.zst/.tar.lz4")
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
    archive_label = str(archive_path)
    try:
        tar_archive = opener(archive_path) if opener is not None else _open_tar_default(archive_path)
        with tar_archive:
            members = tar_archive.getmembers()
            if not members:
                report.add_warning(archive_label, "arquivo TAR vazio")
                return
            unsafe_paths: list[str] = []
            unsafe_links: list[str] = []
            junk_files: list[str] = []
            empty_files: list[str] = []
            mode_drifts: list[str] = []
            seen_files: set[str] = set()
            changed_files: set[str] = set()
            link_count = 0
            for member in members:
                if is_unsafe_archive_path(member.name):
                    unsafe_paths.append(member.name)
                if member.issym():
                    link_count += 1
                    if is_unsafe_symlink_target(member.name, member.linkname):
                        unsafe_links.append(f"{member.name} -> {member.linkname!r}")
                    continue
                if member.islnk():
                    link_count += 1
                    if not member.linkname or is_unsafe_archive_path(member.linkname):
                        unsafe_links.append(f"{member.name} -> {member.linkname!r}")
                    continue
                if not member.isfile():
                    continue
                seen_files.add(member.name)
                if is_junk_name(member.name):
                    junk_files.append(member.name)
                extracted_stream = tar_archive.extractfile(member)
                raw_bytes = extracted_stream.read() if extracted_stream is not None else b""
                if len(raw_bytes) == 0:
                    was_already_empty = (
                        original_hashes is not None
                        and original_hashes.get(member.name) == EMPTY_FILE_SHA256
                    )
                    if not was_already_empty:
                        empty_files.append(member.name)
                if original_hashes is not None:
                    content_hash = hashlib.sha256(raw_bytes).hexdigest()
                    if original_hashes.get(member.name) != content_hash:
                        changed_files.add(member.name)
                if original_modes is not None and member.name in original_modes:
                    current_permission = member.mode & 0o777
                    expected_permission = original_modes[member.name] & 0o777
                    if current_permission != expected_permission and (
                        expected_changed is None or member.name not in expected_changed
                    ):
                        mode_drifts.append(
                            f"{member.name} ({oct(expected_permission)} -> {oct(current_permission)})"
                        )
            if unsafe_paths:
                report.add_failure(archive_label, f"caminhos inseguros no TAR: {', '.join(unsafe_paths[:5])}")
            if unsafe_links:
                report.add_failure(archive_label, f"links inseguros no TAR: {', '.join(unsafe_links[:5])}")
            if empty_files:
                report.add_failure(archive_label, f"arquivos vazios no TAR: {', '.join(empty_files[:5])}")
            if mode_drifts:
                report.add_failure(
                    archive_label,
                    f"permissoes alteradas fora do escopo no TAR: {', '.join(mode_drifts[:5])}",
                )
            if junk_files:
                report.add_warning(archive_label, f"intermediarios/lixo no TAR: {', '.join(junk_files[:5])}")
            if original_hashes is not None:
                missing_files = sorted(set(original_hashes.keys()) - seen_files - (expected_removed or set()))
                if missing_files:
                    report.add_failure(
                        archive_label,
                        f"arquivos originais ausentes no TAR: {', '.join(missing_files[:5])}",
                    )
                if expected_changed is not None:
                    unexpected_changes = sorted(changed_files - expected_changed)
                    if unexpected_changes:
                        report.add_failure(
                            archive_label,
                            f"alteracoes fora do escopo no TAR: {', '.join(unexpected_changes[:5])}",
                        )
            link_note = f", {link_count} links" if link_count else ""
            report.add_info(
                archive_label,
                f"TAR integro ({len(members)} entradas, {len(seen_files)} arquivos{link_note})",
            )
    except Exception as error:
        report.add_failure(archive_label, f"falha ao validar TAR: {error}")
```

## 4. Logs LaTeX e Conformidade POSIX de `Makefile`

### Auditoria de `.log` (Compilação LaTeX)

Inspeciona o log gerado no diretório temporário de build (antes de descartá-lo) procurando erros fatais (`! `), referências ou citações indefinidas e estouros de margem (`Overfull \hbox`/`\vbox`). Estouros horizontais de `15pt` ou mais costumam invadir visivelmente a margem e sobem para `[FAIL]`; menores ficam como `[WARN]`.

```python
def audit_latex_log(log_path: Path, report: AuditReport) -> None:
    """Inspect a LaTeX build log for fatal errors, undefined references, and margin overflows."""
    log_label = str(log_path)
    log_text = log_path.read_text(encoding="utf-8", errors="replace")
    fatal_errors = [line.strip() for line in log_text.splitlines() if line.startswith("! ")]
    if fatal_errors:
        report.add_failure(log_label, f"{len(fatal_errors)} erro(s) LaTeX (ex.: {fatal_errors[0][:80]})")

    undefined_references = len(
        re.findall(r"Reference `[^']+' on page .* undefined|There were undefined references", log_text)
    )
    undefined_citations = len(re.findall(r"Citation `[^']+' on page .* undefined", log_text))
    if undefined_references or undefined_citations:
        report.add_failure(
            log_label,
            f"referencias/citacoes indefinidas (refs={undefined_references}, cites={undefined_citations})",
        )

    overfull_horizontal = [float(match) for match in re.findall(r"Overfull \\hbox \(([0-9.]+)pt too wide\)", log_text)]
    overfull_vertical = [float(match) for match in re.findall(r"Overfull \\vbox \(([0-9.]+)pt too high\)", log_text)]
    if overfull_horizontal:
        worst_overflow = max(overfull_horizontal)
        overflow_message = f"{len(overfull_horizontal)} Overfull \\hbox (pior={worst_overflow:.1f}pt)"
        if worst_overflow >= 15.0:
            report.add_failure(log_label, overflow_message)
        else:
            report.add_warning(log_label, overflow_message)
    if overfull_vertical:
        report.add_warning(log_label, f"{len(overfull_vertical)} Overfull \\vbox (pior={max(overfull_vertical):.1f}pt)")

    if not fatal_errors and not undefined_references and not undefined_citations:
        report.add_info(log_label, "log LaTeX sem erros fatais nem referencias quebradas")
```

### Auditoria Estática de `Makefile` (POSIX Moderno e Portável)

Confirma a diretiva `.POSIX:` no topo, rejeita (`[FAIL]`) construções fora do padrão POSIX (`$(shell ...)`, condicionais `ifeq`/`ifdef`, blocos `define`, atribuição `:=` e _pattern rules_ com `%`) e alerta (`[WARN]`) sobre operadores do POSIX moderno (`+=`, `?=`, `::=`, `!=`) que, embora padronizados nas revisões recentes do POSIX, podem falhar em implementações legadas ou minimalistas como BusyBox `make`. Complementa a validação rodando uma passagem real de build + `clean` no workspace isolado.

```python
NON_POSIX_MAKE_PATTERNS = [
    (r"\$\(\s*shell\b", "$(shell ...)"),
    (r"^\s*(ifeq|ifneq|ifdef|ifndef)\b", "condicional GNU (ifeq/ifdef)"),
    (r"^\s*define\s+", "bloco define GNU"),
    (r"^\s*[A-Za-z0-9_.-]+\s*:=", "atribuicao := nao-POSIX (use = ou ::=)"),
    (r"^[^#\t]*%[^#\t]*:", "pattern rule (%) nao-POSIX"),
]

LEGACY_MAKE_COMPATIBILITY_PATTERNS = [
    (
        r"^\s*[A-Za-z0-9_.-]+\s*(\+=|\?=|::=|!=)",
        "operador POSIX moderno (+=, ?=, ::=, !=) pode falhar em make legado/BusyBox",
    ),
]


def audit_makefile(makefile_path: Path, report: AuditReport) -> None:
    """Statically verify .POSIX header, non-POSIX extensions, and legacy make operator usage."""
    makefile_label = str(makefile_path)
    lines = makefile_path.read_text(encoding="utf-8", errors="replace").splitlines()
    if not any(line.strip() == ".POSIX:" for line in lines[:10]):
        report.add_warning(makefile_label, "falta diretiva .POSIX: no topo do Makefile")

    non_posix_extensions: list[str] = []
    legacy_warnings: list[str] = []
    for line_number, line in enumerate(lines, start=1):
        if line.lstrip().startswith("#"):
            continue
        for pattern, description in NON_POSIX_MAKE_PATTERNS:
            if re.search(pattern, line):
                non_posix_extensions.append(f"L{line_number}: {description}")
        for pattern, description in LEGACY_MAKE_COMPATIBILITY_PATTERNS:
            if re.search(pattern, line):
                legacy_warnings.append(f"L{line_number}: {description}")

    if legacy_warnings:
        report.add_warning(
            makefile_label,
            f"compatibilidade com make legado ({'; '.join(legacy_warnings[:5])})",
        )
    if non_posix_extensions:
        report.add_failure(
            makefile_label,
            f"extensoes nao-POSIX detectadas ({'; '.join(non_posix_extensions[:5])})",
        )
    else:
        report.add_info(makefile_label, "Makefile compativel com POSIX portavel (checagem estatica)")
```

## 5. Checagem Estrutural e Geométrica de PDF

Usa `PyMuPDF` (`fitz`) quando disponível ou cai automaticamente para `pypdf`. Confere páginas completamente vazias (zero texto e zero imagem → `[FAIL]`), páginas possivelmente órfãs com texto abaixo de `minimum_characters` sem imagens (`[WARN]`), dimensões de página mistas (`[WARN]`) e ocorrências de `??` (`[WARN]` contextual, para diferenciar referências quebradas de operadores de código).

```python
def audit_pdf(pdf_path: Path, report: AuditReport, minimum_characters: int = 120) -> None:
    """Inspect a PDF for blank pages, orphan low-text pages, mixed page sizes, and '??' markers."""
    pdf_label = str(pdf_path)
    pages_summary: list[tuple[int, int, int, tuple[int, int], bool]] = []
    reader_backend = None

    try:
        import fitz

        reader_backend = "PyMuPDF"
        with fitz.open(pdf_path) as document:
            for page_number, page in enumerate(document, start=1):
                page_text = page.get_text("text") or ""
                compact_length = len(re.sub(r"\s+", "", page_text))
                image_count = len(page.get_images(full=False))
                page_dimensions = (round(page.rect.width), round(page.rect.height))
                pages_summary.append((page_number, compact_length, image_count, page_dimensions, "??" in page_text))
    except ImportError:
        try:
            from pypdf import PdfReader

            reader_backend = "pypdf"
            pdf_reader = PdfReader(str(pdf_path))
            for page_number, page in enumerate(pdf_reader.pages, start=1):
                page_text = page.extract_text() or ""
                compact_length = len(re.sub(r"\s+", "", page_text))
                image_count = len(getattr(page, "images", []))
                media_box = page.mediabox
                page_dimensions = (round(float(media_box.width)), round(float(media_box.height)))
                pages_summary.append((page_number, compact_length, image_count, page_dimensions, "??" in page_text))
        except ImportError:
            report.add_warning(pdf_label, "nem PyMuPDF nem pypdf disponiveis; checagem de PDF pulada")
            return
    except Exception as error:
        report.add_failure(pdf_label, f"falha ao abrir PDF: {error}")
        return

    if not pages_summary:
        report.add_failure(pdf_label, "PDF sem paginas")
        return

    question_mark_pages = [
        page_number
        for page_number, _, _, _, has_question_marks in pages_summary
        if has_question_marks
    ]
    if question_mark_pages:
        report.add_warning(
            pdf_label,
            f"ocorrencia de '??' nas paginas {question_mark_pages} (confira se e referencia quebrada ou codigo)",
        )

    empty_pages = [
        page_number
        for page_number, compact_length, image_count, _, _ in pages_summary
        if compact_length == 0 and image_count == 0
    ]
    if empty_pages:
        report.add_failure(pdf_label, f"pagina(s) totalmente vazia(s): {empty_pages}")

    orphan_pages = [
        page_number
        for page_number, compact_length, image_count, _, _ in pages_summary
        if 0 < compact_length < minimum_characters and image_count == 0 and len(pages_summary) > 1
    ]
    if orphan_pages:
        report.add_warning(
            pdf_label,
            f"pagina(s) com pouquissimo texto (<{minimum_characters} chars, possivel orfa): {orphan_pages}",
        )

    unique_dimensions = {page_dimensions for _, _, _, page_dimensions, _ in pages_summary}
    if len(unique_dimensions) > 1:
        report.add_warning(pdf_label, f"dimensoes de pagina mistas (pt): {sorted(unique_dimensions)}")

    report.add_info(
        pdf_label,
        f"PDF valido ({len(pages_summary)} paginas via {reader_backend}; layout visual requer conferencia humana)",
    )
```

## 6. Varredura Recursiva de Entregas

Percorre arquivos soltos ou diretórios prontos para empacotamento, validando tamanho não nulo, alertando sobre `.log` ou intermediários vazados no diretório e despachando cada arquivo para o auditor correspondente (ZIP, família TAR, PDF, log LaTeX ou `Makefile`).

```python
import os


def audit_path(target_path: Path, report: AuditReport, minimum_characters: int = 120, tar_opener=None) -> None:
    """Recursively audit a file or staging directory and dispatch to format-specific auditors."""
    if not target_path.exists():
        report.add_failure(str(target_path), "caminho nao encontrado")
        return

    if target_path.is_dir():
        for current_root, _, file_names in os.walk(target_path):
            for file_name in sorted(file_names):
                file_path = Path(current_root) / file_name
                relative_path = file_path.relative_to(target_path)
                if is_junk_name(str(relative_path)):
                    if file_path.suffix.lower() == ".log":
                        report.add_warning(
                            str(file_path),
                            "arquivo .log de build na pasta (remova antes de empacotar)",
                        )
                        audit_latex_log(file_path, report)
                    else:
                        report.add_warning(str(file_path), "arquivo intermediario/temporario na pasta")
                else:
                    audit_path(file_path, report, minimum_characters, tar_opener)
        return

    if target_path.stat().st_size == 0:
        report.add_failure(str(target_path), "arquivo vazio (0 bytes)")
        return

    file_suffix = target_path.suffix.lower()
    if file_suffix == ".zip":
        audit_zip(target_path, report)
    elif is_tar_archive(target_path):
        audit_tar(target_path, report, opener=tar_opener)
    elif file_suffix == ".pdf":
        audit_pdf(target_path, report, minimum_characters)
    elif file_suffix == ".log":
        audit_latex_log(target_path, report)
    elif target_path.name.lower() == "makefile":
        audit_makefile(target_path, report)
    else:
        report.add_info(str(target_path), f"arquivo presente ({target_path.stat().st_size} bytes)")
```

## 7. Gotchas Específicos

- **Auditar só os arquivos temporários e esquecer o exportado final:** Rode a auditoria sobre o artefato efetivamente entregue (inclusive o `.zip` ou `.tar.*` final já fechado), confirmando nomes exatos, ausência de arquivos perdidos ou extras e preservação byte a byte, de permissões e de symlinks dos arquivos intocados.
- **Esquecer `opener=open_tar_any` em `.tar.zst`/`.tar.lz4`:** Quando auditar pacotes Zstd ou LZ4, importe `open_tar_any` de `references/archive-io.md` e passe-o via `opener=` em `audit_tar()` ou `tar_opener=` em `audit_path()`.
- **Vazar o próprio script de auditoria no pacote:** Se montar um script temporário em Python no workspace para rodar essas checagens, mantenha-o fora da pasta empacotada para entrega.
- **Tratar `??` em documentação técnica como erro automático:** Operadores de coalescência nula (`??` em C#, TypeScript, PHP) aparecem no texto do PDF; confirme sempre no contexto ou no `.log` do LaTeX antes de reprovar.
- **Confundir `OK` programático com revisão visual ou de runtime:** Mesmo com zero `FAIL` e zero `WARN`, colisões sutis de figuras, quebras de tabela, contraste ou execução em interpretadores locais ausentes do sandbox só são confirmados no ambiente real — declare essa fronteira com clareza ao usuário.
