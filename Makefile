.POSIX:
.SILENT:
# template:sync

MAKEFLAGS += --no-print-directory -s

# template:sync:local:start header
# ----------------------------------------------------------------
# Makefile: Profile Dotfiles
# ----------------------------------------------------------------
# template:sync:local:end header

_PY_                 = python3
_PY_Windows_NT       = python
PYTHON              ?= $(_PY_$(OS))
PY                   = $(PYTHON) -B -X utf8
TASKS                = $(PY) .scripts/tasks
_MODE_WIN_           = PY
_MODE_WIN_UCRT64     = SH
_MODE_WIN_MSYS       = SH
_MODE_WIN_MINGW64    = SH
_MODE_WIN_MINGW32    = SH
_MODE_WIN_CLANG64    = SH
_MODE_WIN_CLANGARM64 = SH
_MODE_               = SH
_MODE_Windows_NT     = $(_MODE_WIN_$(MSYSTEM))
_MODE                = $(_MODE_$(OS))
_UI_SH               = sh .scripts/ui.sh
_UI_PY               = $(PY) .scripts/_ui.py
UI                  ?= $(_UI_$(_MODE))
_NL_SH               = printf '\n'
_NL_PY               = $(PY) -c "print()"
_NL                  = $(_NL_$(_MODE))
_DOC_SH              = if command -v $(PYTHON) > "/dev/null" 2>&1 && [ "$$($(TASKS) check-py 2> "/dev/null" || true)" = "ok" ]; then $(TASKS) doctest; else $(UI) info "Python 3.11+ ausente; pulando doctests."; fi
_DOC_PY              = $(PY) -c "import sys, subprocess; sys.exit(subprocess.call([sys.executable, '-B', '-X', 'utf8', '.scripts/tasks', 'doctest']) if sys.version_info >= (3, 11) else 0)"
DOCTEST_OPTIONAL     = $(_DOC_$(_MODE))

LOCAL_PHONY      =
ACTIONS_REPOS    = .
HOOKS_REPOS      = .
PRETTIER_REPOS   = .
CLEAN_ARGS       =
CLEAN_SUBDIRS    =
FORMAT_DEPS      =

# template:sync:local:start vars
CLEAN_ARGS       = --dir bin
LOCAL_PHONY      = audit sync sync-editors test fix-banners ci
# template:sync:local:end vars

.PHONY: help hooks format prettier lint lint-format doctest clean actions actions-audit actions-logs actions-logs-all actions-rerun actions-cancel $(LOCAL_PHONY)

### ================================
### HELP & DOCUMENTATION
### ================================
# template:sync:local:start help
help:
	. ./.scripts/ui.sh; \
	_ui_help_header "Universal Profile — Dotfiles Declarativos & Skills de IA"; \
	_ui_help_sec "Setup & Ganchos:"; \
	_ui_help_cmd "hooks"            "Configura e aplica permissões canônicas em .githooks"; \
	_ui_help_sec "Sincronização & Instalação:"; \
	_ui_help_cmd "sync"             "Sincroniza dotfiles, editores e skills no sistema"; \
	_ui_help_cmd "sync-editors"     "Gera settings.json de VS Code/VSCodium/Antigravity a partir de common/"; \
	_ui_help_sec "Qualidade & Auditoria:"; \
	_ui_help_cmd "test"             "Valida sintaxe POSIX dos scripts utilitários"; \
	_ui_help_cmd "doctest"          "Executa doctests Python filtrados via AST"; \
	_ui_help_cmd "audit"            "Executa auditoria estática completa (JSON/YAML/TOML/links)"; \
	_ui_help_cmd "format"           "Formata documentações Markdown com Prettier"; \
	_ui_help_cmd "prettier"         "Formata documentações Markdown com Prettier"; \
	_ui_help_cmd "fix-banners"      "Normaliza réguas de banners de cabeçalho e seções"; \
	_ui_help_cmd "clean"            "Remove artefatos temporários, caches e ambientes virtuais (.venv)"; \
	_ui_help_cmd "ci"               "Executa suíte completa de CI local"; \
	_ui_help_sec "CI/CD & GitHub Actions:"; \
	_ui_help_cmd "actions"          "Resumo enxuto dos últimos runs de CI/CD (via gh)"; \
	_ui_help_cmd "actions-audit"    "Auditoria estruturada de CI/CD (jobs, falhas e sinais)"; \
	_ui_help_cmd "actions-logs"     "Exibe logs de falha dos últimos runs (via gh)"; \
	_ui_help_cmd "actions-logs-all" "Exibe log completo de todos os últimos runs (via gh)"; \
	_ui_help_cmd "actions-rerun"    "Re-executa apenas jobs falhos/cancelados"; \
	_ui_help_cmd "actions-cancel"   "Cancela todos os runs ativos/travados"; \
	printf '\n'
# template:sync:local:end help

### ================================
### SHARED TASKS & HOOKS
### ================================
hooks:
	$(TASKS) hooks $(HOOKS_REPOS)

doctest:
	$(TASKS) doctest

format: $(FORMAT_DEPS) prettier

prettier:
	$(TASKS) prettier $(PRETTIER_REPOS)

lint:
	$(TASKS) prettier --check $(PRETTIER_REPOS)

lint-format: lint

clean:
	$(PY) -c "from pathlib import Path; import subprocess; [subprocess.run([r'$(MAKE)', 'clean'], cwd=d, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for d in '$(CLEAN_SUBDIRS)'.split() if (Path(d) / 'Makefile').exists()]"
	$(TASKS) clean $(CLEAN_ARGS)

### ================================
### GITHUB ACTIONS CLI
### ================================
actions:
	$(TASKS) actions summary $(ACTIONS_REPOS)

actions-audit:
	$(TASKS) actions audit $(ACTIONS_REPOS)

actions-logs:
	$(TASKS) actions logs-failed $(ACTIONS_REPOS)

actions-logs-all:
	$(TASKS) actions logs-all $(ACTIONS_REPOS)

actions-rerun:
	$(TASKS) actions rerun $(ACTIONS_REPOS)

actions-cancel:
	$(TASKS) actions cancel $(ACTIONS_REPOS)

# template:sync:local:start local
### ================================
### ACTIONS & AUDITING
### ================================
audit:
	$(TASKS) audit

sync:
	sh profile.sh sync

sync-editors:
	$(PY) editors/sync-settings.py
	$(UI) ok "Editores sincronizados a partir de editors/common/settings.json"

test:
	$(UI) step "Validando sintaxe POSIX dos scripts..."
	find . -name "*.sh" ! -path "*/.git/*" -exec sh -c 'for _f in "$$@"; do sh -n "$${_f}" || exit 1; done' sh {} +
	$(UI) sub "Verificando paridade de editors/*/settings.json com editors/common/settings.json..."
	$(PY) editors/sync-settings.py --check
	$(UI) sub "Verificando conformidade GTK 3/4 e limpeza de temas legados..."
	test ! -e desktop/themes/Emacs-Doom-Dark
	test ! -f editors/emacs/emacs.desktop
	test ! -f editors/emacs/emacsclient.desktop
	test ! -f terminals/xterm/xterm.desktop
	! grep -q "$$(printf '\0431e1e1e')" desktop/gtk-3.0/gtk.css
	! grep -q "$$(printf '\0431e1e1e')" desktop/gtk-4.0/gtk.css
	! grep -Eq "^[[:space:]]*decoration([[:space:],{]|$$)" desktop/gtk-3.0/gtk.css
	! grep -Eq "^[[:space:]]*decoration([[:space:],{]|$$)" desktop/gtk-4.0/gtk.css
	grep -q "window.popup > decoration" desktop/gtk-3.0/gtk.css
	grep -q "window.popup > decoration" desktop/gtk-4.0/gtk.css
	$(UI) sub "Validando atalhos XDG em desktop/applications/..."
	for f in emacs emacsclient xterm emacs-mail emacsclient-mail; do \
		test -f "desktop/applications/$${f}.desktop" || exit 1; \
	done
	if command -v desktop-file-validate > "/dev/null" 2>&1; then \
		for f in desktop/applications/*.desktop; do \
			desktop-file-validate "$$f" || exit 1; \
		done; \
	fi
	$(DOCTEST_OPTIONAL)
	$(UI) sub "Verificando ausência de __pycache__ e *.py[cod] no Profile..."
	$(TASKS) check-bytecode
	$(UI) sub "Validando isolamento de cópias gerenciadas (_profile_item)..."
	_tmp_sync=$$(mktemp -d); \
	trap 'rm -rf "$$_tmp_sync"' EXIT; \
	printf '{"a":1}\n' > "$${_tmp_sync}/src.json"; \
	ln -s "$${_tmp_sync}/src.json" "$${_tmp_sync}/dst.json"; \
	_PROFILE_ROOT="." sh -c '_s="$$1" _d="$$2" _l="$$3"; set --; . ./core/ui.sh; . ./core/sync.sh; _profile_item "$${_s}" "$${_d}" sync 0 0 "" 1; printf "{\"b\":2}\n" > "$${_d}"; grep -q "\"a\":1" "$${_s}" && test -f "$${_d}" && test ! -L "$${_d}" && _profile_item "$${_s}" "$${_l}" sync 0 0 "" 0 && test -L "$${_l}"' _ "$${_tmp_sync}/src.json" "$${_tmp_sync}/dst.json" "$${_tmp_sync}/link.json"; \
	rm -rf "$${_tmp_sync}"
	$(UI) sub "Executando testes unitarios do motor Python (test_profile.py)..."
	$(PY) -m unittest discover -s test -p "test_*.py"
	$(UI) ok "Todos os testes do Profile aprovados"

fix-banners:
	$(UI) step "Normalizando réguas de banners de cabeçalho e seções..."
	$(PY) .scripts/audit/banners.py --fix
	$(UI) ok "Réguas de banners normalizadas"

ci: test audit
	$(UI) ok "Profile 100% aprovado no CI local"
# template:sync:local:end local
