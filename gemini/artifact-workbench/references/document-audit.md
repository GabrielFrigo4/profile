# Módulo — Auditoria de Documentos, Compilação LaTeX, `Makefile`, HTML e PDF

Especialização modular da `artifact-workbench` para auditar artefatos compilados e de build nos 3 Regimes: logs LaTeX (`.log`), conformidade POSIX de `Makefile`, integridade estrutural/geométrica de PDFs, auditoria visual em PNG no Regime 3 (VM), checagens específicas de HTML/Chromium e heurística de ruído de extrator PDF/OCR no Regime 1.

## 1. Protocolo Dual-Mode por Regime

- **Regime 1 (Chat sem execução — auditoria inline):** ao revisar PDFs apenas pela extração textual da interface, trate anomalias típicas de extrator/OCR (`R\$`, operadores `-`/`=`/`-=`, intervalos numéricos quebrados, fórmulas inline e células de tabela deslocadas) como **suspeita de extrator (validar no fonte/PNG)** e não como defeito confirmado. Ao entregar PDF gerado neste regime (sem renderização PNG), declare explicitamente que paginação e diagramação dependem de conferência visual humana.
- **Regime 2 (Sandbox Python restrito):** rode todas as checagens programáticas abaixo (`.log`, `Makefile`, `pypdf`/`PyMuPDF`) e declare explicitamente que layout visual fino depende de conferência humana.
- **Regime 3 (Work / VM completa):** além das checagens programáticas, **renderize e inspecione visualmente em PNG** todas as páginas críticas via `pdftoppm` + folha de contato (`PIL`) — inclusive **após cada rodada de polimento visual**, nunca encerrando uma rodada de design confiando apenas no `exit 0` do compilador. Quando o documento exceder 12–15 páginas, nunca confie apenas em prévia truncada das 15 primeiras páginas: cubra obrigatoriamente **capa, sumário, todas as páginas com diagramas/SVGs/TikZ/tabelas densas, primeira ocorrência de cada caixa nova e a última página**.

## 2. Logs LaTeX, `probe-first` de Pacotes e Conformidade POSIX de `Makefile`

### Sondagem `probe-first` antes de compilar LaTeX com TikZ

Antes de acionar `lualatex` em templates que utilizam `tikz` ou `pgf`, verifique explicitamente `kpsewhich tikz.sty` junto dos demais pacotes (`fc-list` para fontes e `kpsewhich` para pacotes). No Regime 3, se `tikz.sty` estiver ausente em um TeX Live mínimo, instale `texlive-pictures` antes da primeira compilação.

### Auditoria de `.log` (Compilação `lualatex` / LaTeX)

Inspeciona o log no diretório temporário de build buscando erros fatais (`! `), referências/citações indefinidas e `Overfull \hbox` (`>= 15pt` → `[FAIL]`; menores → `[WARN]`).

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

    overfull_horizontal = [float(match) for match in re.findall(r"Overfull \hbox \(([0-9.]+)pt too wide\)", log_text)]
    if overfull_horizontal:
        worst_overflow = max(overfull_horizontal)
        msg = f"{len(overfull_horizontal)} Overfull \hbox (pior={worst_overflow:.1f}pt)"
        if worst_overflow >= 15.0:
            report.add_failure(log_label, msg)
        else:
            report.add_warning(log_label, msg)

    if not fatal_errors and not undefined_references and not undefined_citations:
        report.add_info(log_label, "log LaTeX sem erros fatais nem referencias quebradas")
```

### Auditoria Estática de `Makefile` (POSIX Moderno)

Confirma `.POSIX:` no topo, rejeita (`[FAIL]`) extensões GNU (`$(shell ...)`, `ifeq`/`ifdef`, `define`, `:=`, `%`) e escapes octais (`\033`/`\001`) em receitas, e alerta (`[WARN]`) sobre operadores POSIX modernos (`+=`, `?=`, `::=`, `!=`) apenas quando compatibilidade com BusyBox `make` for requisito explícito.

```python
NON_POSIX_MAKE_PATTERNS = [
    (r"\$\(\s*shell\b", "$(shell ...)"),
    (r"^\s*(ifeq|ifneq|ifdef|ifndef)\b", "condicional GNU (ifeq/ifdef)"),
    (r"^\s*define\s+", "bloco define GNU"),
    (r"^\s*[A-Za-z0-9_.-]+\s*:=", "atribuicao := nao-POSIX"),
    (r"^[^#\t]*%[^#\t]*:", "pattern rule (%) nao-POSIX"),
    (r"--no-print-directory", "flag GNU --no-print-directory (quebra em bmake)"),
]


def audit_makefile(makefile_path: Path, report: AuditReport) -> None:
    """Statically verify .POSIX header and reject GNU extensions or octal ANSI escapes."""
    makefile_label = str(makefile_path)
    lines = makefile_path.read_text(encoding="utf-8", errors="replace").splitlines()
    if not any(line.strip() == ".POSIX:" for line in lines[:10]):
        report.add_warning(makefile_label, "falta diretiva .POSIX: no topo do Makefile")

    issues = []
    for idx, line in enumerate(lines, start=1):
        if line.lstrip().startswith("#"):
            continue
        for pattern, desc in NON_POSIX_MAKE_PATTERNS:
            if re.search(pattern, line):
                issues.append(f"L{idx}: {desc}")
        if ("\\0" + "33") in line or ("\\0" + "01") in line:
            issues.append(f"L{idx}: escape octal ANSI proibido (use $$'\e' ou \x1b)")

    if issues:
        report.add_failure(makefile_label, "; ".join(issues[:5]))
    else:
        report.add_info(makefile_label, "Makefile POSIX valido na checagem estatica")
```

## 3. Checagem Estrutural de PDF, HTML/Chromium e Lint Editorial

Ao auditar o PDF final (`PyMuPDF` ou `pypdf`):

1. **Páginas vazias (`[FAIL]`) e páginas-toco (`[WARN]`):** detecte páginas sem texto/imagem e páginas com preenchimento muito baixo (`< 120` caracteres sem figura, ou `< 25%` de ocupação vertical em builds HTML/Chromium).
2. **Marcadores residuais, termos aposentados e concordância pós-refatoração:** verifique `??`, `R\$` literal, marcadores `[TBD]`/`[XX]` e (quando o estilo pedir português natural sem travessões) ocorrência de `—` em prosa. Após qualquer refatoração global de terminologia ou substituição em lote nos fontes (`.tex`/`.md`/`.html`), execute varredura _case-insensitive_ para termos aposentados combinados na rodada e checagem de concordância residual em português (`\b(da\s+nosso|do\s+nossa|na\s+novo|no\s+nova|pela\s+novo|pelo\s+nova|uma\s+novo|um\s+nova)\b`).
3. **Acoplamento volátil (opcional, para Livros Matriz):** quando o documento for obra viva desacoplada (`reference-compendium.md`), varra ocorrências indevidas de extensões voláteis (`.py`, `.kt`, `.ts`, `.db`, `.json`) no corpo principal.
4. **Paginação HTML→PDF unificada (anti-dessincronização `1/1, 1/2, 2/3, 2/4`):** em documentos HTML/CSS convertidos para PDF, defina uma única regra global `@page` com `content: "Página " counter(page) " de " counter(pages)` (ou equivalente sequencial único). É proibido aplicar `counter-reset: page` em `@page :first`, páginas nomeadas ou containers de capa/seção; para suprimir numeração na capa, use exclusivamente `content: none` em `@page :first`.
5. **Protocolo Empírico de Inspeção Visual em PNG (Regime 3 — VM):**
    - **Onde salvar e caminho:** salve os PNGs em subpasta dedicada de prévias no workspace persistente e passe sempre **caminho absoluto completo** ao leitor de imagem (caminhos relativos são rejeitados).
    - **Separação estrita de turnos (obrigatória):** **nunca** abra um PNG no mesmo turno do comando shell que o criou (gera condição de corrida `path does not exist`). Feche o turno de build + `pdftoppm` (`125–140 DPI`) + montagem do contact sheet (`2×2` ou `4×2`, até ~`2700×2000 px` e `< 2,5 MB`), confirme os arquivos no `stdout` e abra os PNGs apenas no **turno seguinte** (usando página avulsa para texto miúdo/equações).
    - **Cobertura e fallback honesto:** cubra capa, sumário, todas as páginas com diagramas/SVGs/TikZ e a última página (contornando cortes de 15 páginas). Se o leitor visual falhar mesmo no padrão canônico, nunca simule inspeção visual: declare explicitamente que a validação foi apenas programática e liste as páginas pendentes.

## 4. Gotchas Específicos

- **Confiar apenas no `exit 0`, pular revisão após polimento ou truncar na página 15:** erros visuais graves (faixas cobrindo texto, colisões em capa/SVG, contraste ruim em cartões escuros, páginas-toco finais) passam com `exit 0`; no Regime 3, re-renderize e audite a folha de contato após a última alteração visual.
- **Tratar `??` em documentação técnica como erro automático:** confirme no `.log` se é referência quebrada ou operador de linguagem.

## 5. Adendo Empírico — LuaLaTeX (`fontspec`), Cobertura Total e Slides Beamer

1. **Proibição de busca textual cega em PDFs LuaLaTeX (`fontspec`):** tanto `pypdf` quanto `pdftotext` frequentemente falham na extração de palavras com ligaduras ou fontes OpenType (ex.: `Inter`) no LuaLaTeX, gerando âncoras vazias (`[]`) e falsos negativos de páginas-toco. Em builds LaTeX:
    - Extraia o mapa exato de capítulos/seções e números de página diretamente de `build/*.toc` e `build/*.aux`.
    - Detecte páginas-toco medindo a **ocupação vertical real de pixels não-brancos** nos PNGs renderizados (ou bounding box via `PyMuPDF`), nunca confiando apenas em `len(text) < 350`.
    - Sempre faça o script de auditoria falhar alto (_fail-loud_) se qualquer âncora esperada retornar vazia.
2. **Cobertura visual de 100% em livros até ~50 páginas (Regime 3):** em vez de amostrar subconjuntos manuais (que deixam escapar figuras flutuantes e títulos órfãos), renderize **100% das páginas** em folhas de contato `4×2` (38–40 páginas cabem em apenas 5 PNGs leves). Para obras maiores que ~50 páginas, monte a lista programaticamente como `{capa} ∪ {sumário} ∪ {páginas alteradas via .toc/.aux} ∪ {última página}` — nunca estime números de página à mão.
3. **Desduplicação de overlays em slides Beamer (PDF):** apresentações compiladas com `\pause`/`\onslide` duplicam 40%–60% das páginas. Antes de extrair texto para destilação ou auditoria, agrupe páginas consecutivas com o mesmo título mantendo apenas o quadro mais completo (maior comprimento de texto), economizando contexto sem perder fórmulas.
