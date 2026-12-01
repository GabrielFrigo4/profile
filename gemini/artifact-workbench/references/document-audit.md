# Cartucho — Auditoria de Documentos, Compilação LaTeX, `Makefile` e PDF

Especialização modular da `artifact-workbench` para auditar artefatos compilados e de build: logs LaTeX (`.log`), conformidade POSIX moderna de `Makefile`, integridade estrutural e geométrica de PDFs (páginas vazias/órfãs, referências `??`, margens) e varredura recursiva de entregas. Utiliza `AuditReport`, `audit_zip`, `audit_tar` e `is_tar_archive` definidos em `references/package-audit.md`.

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

## 7. Gotchas Específicos de Documentos e Build

- **Tratar `??` em documentação técnica como erro automático:** Operadores de coalescência nula (`??` em C#, TypeScript, PHP) aparecem no texto do PDF; confirme sempre no contexto ou no `.log` do LaTeX antes de reprovar.
- **Confundir `OK` programático com revisão visual ou de runtime:** Mesmo com zero `FAIL` e zero `WARN`, colisões sutis de figuras, quebras de tabela, contraste ou execução em interpretadores locais ausentes do sandbox só são confirmados no ambiente real — declare essa fronteira com clareza ao usuário.
