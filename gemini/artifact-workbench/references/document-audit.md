# Módulo — Auditoria de Documentos, Compilação LaTeX, `Makefile`, HTML e PDF

Especialização modular da `artifact-workbench` para auditar artefatos compilados e de build nos 3 Regimes: logs LaTeX (`.log`), conformidade POSIX de `Makefile`, integridade estrutural/geométrica de PDFs, auditoria visual em PNG no Regime 3 (VM), checagens específicas de HTML/Chromium e heurística de ruído de extrator PDF/OCR no Regime 1.

## 1. Protocolo Dual-Mode por Regime

- **Regime 1 (Chat sem execução — auditoria inline):** ao revisar PDFs apenas pela extração textual da interface, trate anomalias típicas de extrator/OCR (`R\$`, operadores `-`/`=`/`-=`, intervalos numéricos quebrados, fórmulas inline e células de tabela deslocadas) como **suspeita de extrator (validar no fonte/PNG)** e não como defeito confirmado. Ao entregar PDF gerado neste regime (sem renderização PNG), declare explicitamente que paginação e diagramação dependem de conferência visual humana.
- **Regime 2 (Sandbox Python restrito):** rode todas as checagens programáticas abaixo (`.log`, `Makefile`, `PyMuPDF`/`pypdf`) e declare explicitamente que layout visual fino depende de conferência humana.
- **Regime 3 (Work / VM completa):** além das checagens programáticas, **renderize e inspecione visualmente em PNG** todas as páginas críticas via `pdftoppm` / `PyMuPDF` (240 DPI para recortes de precisão ou 125–140 DPI em contact sheets) — inclusive **após cada rodada de polimento visual**, nunca encerrando uma rodada de design confiando apenas no `exit 0` do compilador. Quando o documento exceder 12–15 páginas, nunca confie apenas em prévia truncada das 15 primeiras páginas: cubra obrigatoriamente **capa, sumário, todas as páginas com diagramas/SVGs/TikZ/tabelas densas, primeira ocorrência de cada caixa nova e a última página**.

## 2. Logs LaTeX, `probe-first` de Pacotes e Conformidade POSIX de `Makefile`

### Sondagem `probe-first` antes de compilar LaTeX com TikZ

Antes de acionar `lualatex` em templates que utilizam `tikz`, `pgfplots`, `circuitikz` ou `lua-widow-control`, verifique explicitamente via `kpsewhich` (`tikz.sty`, `lua-widow-control.sty`, `Inter-Regular.otf`) junto dos demais pacotes e fontes (`fc-list`). No Regime 3, se faltar algum pacote em um TeX Live mínimo, instale a coleção correspondente antes da primeira compilação.

### Auditoria de `.log` (Compilação `lualatex` / LaTeX)

Inspeciona o log no diretório temporário de build buscando erros fatais (`! `), referências/citações indefinidas, alertas `[SYNTH-QA]` de escala de diagramas e `Overfull \hbox` (`>= 15pt` → `[FAIL]`; menores → `[WARN]`).

```python
def audit_latex_log(log_path: Path, report: AuditReport) -> None:
    """Inspect a LaTeX build log for fatal errors, undefined references, scale alerts, and margin overflows."""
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
    if overfull_horizontal:
        worst_overflow = max(overfull_horizontal)
        msg = f"{len(overfull_horizontal)} Overfull \\hbox (pior={worst_overflow:.1f}pt)"
        if worst_overflow >= 15.0:
            report.add_failure(log_label, msg)
        else:
            report.add_warning(log_label, msg)

    for fig_id, scale_str in re.findall(r"\[SYNTH-QA\]\s+fig=([^\s]+)\s+scale=([0-9.]+)", log_text):
        if float(scale_str) < 0.72:
            report.add_failure(log_label, f"diagrama {fig_id} encolhido em excesso (scale={scale_str} < 0.72)")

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
            issues.append(f"L{idx}: escape octal ANSI proibido (use $$'\\e' ou \\x1b)")

    if issues:
        report.add_failure(makefile_label, "; ".join(issues[:5]))
    else:
        report.add_info(makefile_label, "Makefile POSIX valido na checagem estatica")
```

## 3. Checagem Estrutural de PDF, HTML/Chromium e Lint Editorial

Ao auditar o PDF final (`PyMuPDF` / `fitz`):

1. **Versão PDF 2.0, vazamentos `(cid:\d+)` e páginas vazias (`[FAIL]`):** confirme cabeçalho `%PDF-2.0` em builds LuaLaTeX canônicos, bloqueie qualquer vazamento `(cid:\d+)` no texto extraído e rejeite páginas sem texto nem desenho vetorial.
2. **Gate de preenchimento de página intermediária (`<= 28%` de branco no rodapé):** meça via bounding boxes de texto + desenhos vetoriais (excluindo cabeçalho e rodapé) o vazio inferior em toda página intermediária que não precede `\part` nem encerra o volume; exceder `28%` da mancha útil reprova no QA geométrico.
3. **Colisões geométricas de texto/caixas:** detecte sobreposição significativa entre bounding boxes de spans distintos na mesma página (excluindo sub/sobrescritos e símbolos matemáticos adjacentes) e envie recortes a 240 DPI para conferência visual.
4. **Marcadores residuais, termos aposentados e concordância pós-refatoração:** verifique `??`, `R\$` literal, marcadores `[TBD]`/`[XX]` e (quando o estilo pedir português natural sem travessões) ocorrência de `—` em prosa. Após qualquer refatoração global de terminologia, rode varredura _case-insensitive_ para termos aposentados e checagem de concordância residual (`\b(da\s+nosso|do\s+nossa|na\s+novo|no\s+nova|pela\s+novo|pelo\s+nova|uma\s+novo|um\s+nova)\b`).
5. **Acoplamento volátil (opcional, para Livros Matriz):** em obra viva desacoplada (`reference-compendium.md`), varra ocorrências indevidas de extensões voláteis (`.py`, `.kt`, `.ts`, `.db`, `.json`) no corpo principal.
6. **Paginação HTML→PDF unificada (anti-dessincronização `1/1, 1/2, 2/3, 2/4`):** em HTML/CSS → PDF, defina uma única regra global `@page` com `content: "Página " counter(page) " de " counter(pages)`, sem `counter-reset: page` em `@page :first` (use apenas `content: none` na capa).
7. **Protocolo Empírico de Inspeção Visual em PNG (Regime 3 — VM):**
    - Salve os PNGs em subpasta dedicada de prévias no workspace persistente e passe sempre **caminho absoluto completo** ao leitor de imagem.
    - **Separação estrita de turnos:** nunca abra um PNG no mesmo turno do comando shell que o criou. Feche o turno de build + renderização (`240 DPI` para recortes / `125–140 DPI` em contact sheets `2×2` ou `4×2` até `< 2,5 MB`), confirme os arquivos no `stdout` e abra os PNGs apenas no turno seguinte.
    - Se o leitor visual falhar, nunca simule inspeção: declare validação apenas programática e liste as páginas pendentes.

## 4. Gotchas Específicos

- **Confiar apenas no `exit 0`, pular revisão após polimento ou truncar na página 15:** erros visuais graves (faixas cobrindo texto, colisões em capa/SVG, contraste ruim em cartões escuros, páginas intermediárias pela metade) passam com `exit 0`; no Regime 3, re-renderize e audite após a última alteração visual.
- **Tratar `??` em documentação técnica como erro automático:** confirme no `.log` se é referência quebrada ou operador de linguagem.

## 5. Adendo Empírico — LuaLaTeX (`fontspec` / `Inter`), Cobertura Total e Slides Beamer

1. **Armadilha de UPM da fonte `Inter` no `PyMuPDF` (micro-fonte falsa):** fontes OpenType com `unitsPerEm` distinto de `1000` (como `Inter` sob LuaHBTeX) fazem `span["size"]` no `PyMuPDF` reportar valores reduzidos (~`3.3pt` no corpo de texto), gerando dezenas de milhares de falsos positivos sob limiares fixos como `< 6.2pt`. **Regra obrigatória:** meça encolhimento de diagramas na origem via Lua/log (`[SYNTH-QA] fig=... scale=... < 0.72`) e, no `PyMuPDF`, normalize `bbox_h` em relação à **mediana de `bbox_h` do corpo do próprio PDF** (sinalizando spans legíveis com `bbox_h < 0.55 * median_body_h`, ignorando sub/sobrescritos de 1–2 chars).
2. **Proibição de busca textual cega em PDFs LuaLaTeX (`fontspec`):** `pypdf` e `pdftotext` frequentemente falham com ligaduras OpenType; extraia o mapa de capítulos/páginas diretamente de `build/*.toc` e `build/*.aux`, meça páginas-toco por ocupação geométrica (`PyMuPDF` ou pixels não-brancos) e falhe alto se âncoras esperadas vierem vazias.
3. **Cobertura visual de 100% até ~50 páginas (Regime 3):** renderize 100% das páginas em folhas de contato `4×2`; acima de ~50 páginas, cubra `{capa} ∪ {sumário} ∪ {todas as páginas com diagramas/alertas geométricos} ∪ {1–2 páginas de prosa por parte} ∪ {última página}`.
4. **Desduplicação de overlays em slides Beamer (PDF):** agrupe páginas consecutivas com o mesmo título mantendo apenas o quadro mais completo antes da destilação.
