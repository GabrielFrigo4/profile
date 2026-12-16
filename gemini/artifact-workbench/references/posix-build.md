# Guia de Build Portável — Makefile POSIX Moderno (`lualatex` Padrão)

Módulo de referência da `artifact-workbench` para projetar e montar arquivos `Makefile` limpos, portáveis, determinísticos e auto-documentados em pacotes mantíveis, coleções LaTeX e repositórios de projeto. No pacote final entregue, o arquivo deve chamar-se exatamente **`Makefile`** (sem extensão).

## 1. Contrato de Portabilidade POSIX e Motor LaTeX Padrão

- **Motor LaTeX padrão obrigatório:** utilize **`lualatex`** como compilador padrão (suporte nativo a PDF 2.0, Unicode via `fontspec` e blocos `\directlua{}`). Adote `pdflatex` somente sob solicitação explícita do usuário ou ausência irrecuperável de `lualatex`.
- **Invariantes POSIX obrigatórios:** inicie com `.POSIX:`, itere lotes via `for` em `/bin/sh` portável (`dash`, FreeBSD `sh`, NetBSD `sh`), use `set -e`, dobre cifrões (`$$var`) em variáveis de shell e utilize **TAB real** em todas as receitas.
- **Proibido (extensões GNU):** `$(shell ...)`, `MAKEFLAGS += --no-print-directory` (flag exclusiva do GNU `make` que quebra no FreeBSD `bmake`; `.SILENT:` já silencia receitas de forma portável), condicionais `ifeq`/`ifneq`/`ifdef`/`ifndef`, blocos `define`, atribuição `:=` e _pattern rules_ com `%`.
- **Proibido em receitas coloridas:** escapes octais (`\033`, `\001`); utilize sempre `_e=$$(awk 'BEGIN{printf "%c",27}')` ou sequência hexadecimal `\x1b` em `printf` para compatibilidade com auditores estáticos.
- **Portabilidade universal de operadores:** utilize `.POSIX:`, `.SILENT:` e atribuição simples (`=`) por padrão para compatibilidade simultânea com FreeBSD `bmake`, NetBSD `make`, GNU `make` e BusyBox `make` (evitando `+=`, `?=` e `!=` quando `=` resolve limpo).

## 2. Anatomia Modular do `Makefile` em Blocos Combináveis

Combine apenas os blocos necessários ao projeto real (evitando alvos mortos que não fazem nada).

### Bloco A — Cabeçalho, Variáveis e `.PHONY`

Define a diretiva `.POSIX:`, silenciamento de eco, metadados do projeto, motor `lualatex`, pastas isoladas de intermediários (`.build` ou `build`) e destino dos PDFs prontos (`.` ou `dist`).

```makefile
.POSIX:
.SILENT:

# ----------------------------------------------------------------
# Makefile: {{PROJECT_NAME}}
# ----------------------------------------------------------------

.PHONY: help all build build-latex unit check audit clean distclean

APP         = {{APP_NAME}}
VERSION     = 1.0.0
SRC_DIR     = src
STYLE_DIR   = style
BUILD_DIR   = build
OUT_DIR     = .
LUA_ENGINE  = lualatex
LUA_FLAGS   = -interaction=nonstopmode -halt-on-error
DOCUMENTS   = main
```

### Bloco B — Catálogo `help` Estruturado e Colorido (Sem Escapes Octais)

Documenta todos os comandos reais do projeto agrupados por seção semântica. As funções auxiliares `cmd()` e `sec()` vivem no subshell da receita usando `_e=$$(awk 'BEGIN{printf "%c",27}')`.

```makefile
### ================================
### HELP & DOCUMENTATION
### ================================
help:
	_e=$$(awk 'BEGIN{printf "%c",27}'); \
	cmd() { printf "    $${_e}[36mmake %-22s$${_e}[0m %s\n" "$$1" "$$2"; }; \
	sec() { printf "\n  $${_e}[1;33m%s$${_e}[0m\n" "$$1"; }; \
	printf "\n  $${_e}[1;37m%s — Catalogo de Comandos$${_e}[0m (v%s)\n" "$(APP)" "$(VERSION)"; \
	printf "  ============================================================\n"; \
	sec "Compilacao:"; \
	cmd "all"            "Compila todos os documentos via lualatex em $(OUT_DIR)/"; \
	cmd "build-latex"    "Compila PDFs finais em dist/ para integracao CI"; \
	cmd "unit N=main"    "Compila apenas um documento especifico (ex.: make unit N=cap01)"; \
	sec "Qualidade & Diagnostico:"; \
	cmd "check"          "Valida toolchain (lualatex), logs sem erros/refs quebradas e PDFs"; \
	sec "Manutencao & Limpeza:"; \
	cmd "clean"          "Remove intermediarios de compilacao ($(BUILD_DIR)/)"; \
	cmd "distclean"      "Remove $(BUILD_DIR)/ e todos os PDFs gerados"; \
	echo ""
```

### Bloco C — Compilação Isolada em Dupla Passagem (`all`, `build`, `build-latex` e `unit`)

Verifica a presença de `lualatex`, isola intermediários em `$(BUILD_DIR)` e executa **duas passagens** (para estabilizar sumário, `\ref` e contagem total de páginas). Note o `:` final obrigatório em `TEXINPUTS` para preservar os caminhos padrão do TeX Live.

```makefile
### ================================
### BUILD ORCHESTRATION
### ================================
all:
	set -e; \
	if ! command -v $(LUA_ENGINE) > "/dev/null" 2>&1; then \
		printf 'Erro: %s nao encontrado no PATH.\n' "$(LUA_ENGINE)" >&2; \
		exit 1; \
	fi; \
	mkdir -p "$(BUILD_DIR)" "$(OUT_DIR)"; \
	for document in $(DOCUMENTS); do \
		printf '[build] %s.tex -> %s/%s.pdf\n' "$$document" "$(OUT_DIR)" "$$document"; \
		mkdir -p "$(BUILD_DIR)/$$document"; \
		TEXINPUTS=".:$(SRC_DIR):$(STYLE_DIR):$${TEXINPUTS:-}" \
			$(LUA_ENGINE) $(LUA_FLAGS) -output-directory="$(BUILD_DIR)/$$document" "$$document.tex" > "$(BUILD_DIR)/$$document/build.log" 2>&1; \
		TEXINPUTS=".:$(SRC_DIR):$(STYLE_DIR):$${TEXINPUTS:-}" \
			$(LUA_ENGINE) $(LUA_FLAGS) -output-directory="$(BUILD_DIR)/$$document" "$$document.tex" >> "$(BUILD_DIR)/$$document/build.log" 2>&1; \
		cp "$(BUILD_DIR)/$$document/$$document.pdf" "$(OUT_DIR)/$$document.pdf"; \
	done

build: all

build-latex:
	$(MAKE) all OUT_DIR=dist

unit:
	set -e; \
	if [ -z "$${N}" ]; then \
		printf 'Uso: make unit N=<nome_base>\n' >&2; \
		exit 1; \
	fi; \
	$(MAKE) all DOCUMENTS="$${N}"
```

### Bloco D — Diagnóstico e Auditoria (`check`, `audit`, `ci`)

Valida a toolchain disponível e varre os logs de compilação em busca de erros fatais (`! `), referências indefinidas (`undefined references`) ou PDFs ausentes. Em repositórios com `.scripts/audit/all.py`, acrescente o alvo `audit` com `PYTHONDONTWRITEBYTECODE=1`.

```makefile
### ================================
### QUALITY & VERIFICATION
### ================================
check:
	set -e; \
	command -v $(LUA_ENGINE) > "/dev/null" 2>&1 || { printf 'Erro: %s ausente.\n' "$(LUA_ENGINE)" >&2; exit 1; }; \
	for document in $(DOCUMENTS); do \
		if [ ! -s "$(OUT_DIR)/$$document.pdf" ]; then \
			printf 'Ausente ou vazio: %s/%s.pdf\n' "$(OUT_DIR)" "$$document" >&2; \
			exit 1; \
		fi; \
		if [ -f "$(BUILD_DIR)/$$document/$$document.log" ] && grep -E '^(![ ]|LaTeX Warning: There were undefined references)' "$(BUILD_DIR)/$$document/$$document.log" > "/dev/null" 2>&1; then \
			printf 'Falha detectada no log de %s\n' "$$document" >&2; \
			exit 1; \
		fi; \
	done; \
	printf '[ok] Verificacao concluida sem erros.\n'
```

### Bloco E — Higiene em Dois Níveis (`clean` e `distclean`)

Separa a remoção de intermediários (`clean`, preservando os PDFs prontos) da limpeza total (`distclean`, devolvendo o diretório ao estado puro de fontes).

```makefile
### ================================
### CLEANUP
### ================================
clean:
	rm -rf "$(BUILD_DIR)"

distclean: clean
	set -e; \
	for document in $(DOCUMENTS); do \
		rm -f "$(OUT_DIR)/$$document.pdf" "dist/$$document.pdf"; \
	done; \
	rm -rf dist
```

## 3. Adaptações para Outros Motores (Chromium / WeasyPrint / Pandoc)

- **HTML/CSS para PDF:** substitua `LUA_ENGINE` por `chromium --headless --disable-gpu --print-to-pdf=...` ou `weasyprint` em passagem única, mantendo `all`, `help`, `check`, `clean` e `distclean` simétricos.
- **Pandoc (Org/Markdown):** centralize `PANDOC_FLAGS` (incluindo `--pdf-engine=lualatex` quando gerar PDF via LaTeX) e preserve o isolamento em `$(BUILD_DIR)`.

## 4. Gotchas Específicos

- **Esquecer os dois pontos finais em `TEXINPUTS`:** escrever `TEXINPUTS=".:$(STYLE_DIR)"` sem `:$${TEXINPUTS:-}` bloqueia a resolução dos pacotes instalados no sistema.
- **Espaços no lugar de TAB:** qualquer linha de receita indentada com espaços gera `missing separator` em `make`.
- **Escapes octais em cores ANSI:** nunca use `\033` ou `\001`; utilize `_e=$$(awk 'BEGIN{printf "%c",27}')` ou `\x1b`.
- **Usar `MAKEFLAGS += --no-print-directory` ou `?=`/`!=` sem necessidade:** `--no-print-directory` é flag exclusiva do GNU `make` e quebra no FreeBSD `bmake`; `.SILENT:` + `=` puro resolve de forma 100% portável.
- **Compilar com `pdflatex` por padrão:** quebre a inércia legada e use sempre `lualatex`, validando `make && make check && make clean` antes de empacotar.
- **Compilar sem sondar pacotes e fontes antes (`probe-first`):** antes de rodar `make all`, leia o `Makefile` e o preâmbulo/estilo (`.sty`/`Template.tex`), valide todos os `\usepackage` com `kpsewhich` e as fontes com `fc-list` em um único passo, e nunca execute `lualatex` avulso na raiz quando houver `Makefile` no projeto.
