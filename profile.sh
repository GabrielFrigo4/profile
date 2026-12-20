#!/usr/bin/env sh
# ----------------------------------------------------------------
# Interface: Universal Profile Component & Runtime Entrypoint
# ----------------------------------------------------------------
set -eu

### --------------------------------
### ACTIVE SHELL ELEVATION GUARD
### --------------------------------
if [ -z "${ZSH_VERSION:-}" ]; then
	# shellcheck disable=SC3003
	_esc_test=$'\e'
	if [ "${#_esc_test}" -ne 1 ] || ! (eval 'f-f() { :; }') 2> "/dev/null"; then
		unset _esc_test
		if command -v zsh > "/dev/null" 2>&1; then
			exec zsh "$0" "$@"
		elif command -v bash > "/dev/null" 2>&1; then
			exec bash "$0" "$@"
		fi
	fi
	unset _esc_test
fi

_script_src="${0:-}"
if [ -z "${_script_src}" ] || [ "${_script_src##*/}" != "profile.sh" ]; then
	[ -n "${BASH_SOURCE:-}" ] && _script_src="${BASH_SOURCE}"
fi
if [ -L "${_script_src}" ] && command -v readlink > "/dev/null" 2>&1; then
	_resolved_src="$(readlink -f "${_script_src}" 2> "/dev/null" || readlink "${_script_src}" 2> "/dev/null" || true)"
	[ -n "${_resolved_src}" ] && _script_src="${_resolved_src}"
	unset _resolved_src
fi
_script_dir=""
case "${_script_src}" in
	-*|"") ;;
	*/*) _script_dir="${_script_src%/*}" ;;
	profile.sh) _script_dir="." ;;
esac
if [ -n "${_script_dir}" ] && [ -d "${_script_dir}" ]; then
	_script_dir="$(CDPATH="" cd -P "${_script_dir}" 2> "/dev/null" && pwd -P || true)"
else
	_script_dir=""
fi

if [ -n "${PROFILE_DIR:-}" ] && [ -d "${PROFILE_DIR}" ]; then
	_PROFILE_ROOT="${PROFILE_DIR}"
elif [ -n "${_script_dir}" ] && [ -f "${_script_dir}/core/sync.sh" ]; then
	_PROFILE_ROOT="${_script_dir}"
elif [ -d "${HOME}/.local/share/profile" ]; then
	_PROFILE_ROOT="${HOME}/.local/share/profile"
elif [ -d "${HOME}/.config/profile" ]; then
	_PROFILE_ROOT="${HOME}/.config/profile"
elif [ -d "${HOME}/.profile" ]; then
	_PROFILE_ROOT="${HOME}/.profile"
else
	_PROFILE_ROOT="${PWD}"
fi
unset _script_src _script_dir
export PROFILE_DIR="${_PROFILE_ROOT}"

. "${_PROFILE_ROOT}/core/perms.sh"
_self_heal_perms
. "${_PROFILE_ROOT}/core/ui.sh"
. "${_PROFILE_ROOT}/core/sync.sh"
. "${_PROFILE_ROOT}/core/extensions.sh"

### ================================
### DETECCAO DE INVOCACAO
### ================================
_profile_is_sourced() {
	if [ -n "${ZSH_VERSION:-}" ]; then
		case "${ZSH_EVAL_CONTEXT:-}" in *:file*) return 0 ;; *) return 1 ;; esac
	fi
	if [ -n "${BASH_VERSION:-}" ]; then
		_bash_src=""
		eval '_bash_src="${BASH_SOURCE[0]:-}"'
		if [ -n "${_bash_src}" ] && [ "${_bash_src}" != "${0}" ]; then
			unset _bash_src
			return 0
		fi
		unset _bash_src
		return 1
	fi
	case "${0##*/}" in profile.sh) return 1 ;; *) return 0 ;; esac
}

### ================================
### SUBCOMANDOS DE LINHA
### ================================
_profile_help() {
	cat <<- EOF
		Universal Profile — Interface Unificada de Componente

		Uso:
		  profile.sh [sync|update|extensions|test|audit|help] [opcoes]
		  . profile.sh              # Sourceia e exporta variaveis de ambiente

		Opcoes de Sincronizacao:
		  --dry-run, -n             Simula operacoes sem alterar arquivos
		  --backup, -b              Cria backup (.bak) antes de substituir
		  --status, -s              Audita e compara divergencias (drift)
		  --pull                    Reconcilia alteracoes do sistema para o Git
		  --extensions, -e          Sincroniza extensoes declaradas de IDE
		  --headless                Sincroniza apenas CLI, linters, multiplexadores e agentes
	EOF
}

_profile_update() {
	_ui_step "Atualizando repositorio em: ${_PROFILE_ROOT}"
	command git -C "${_PROFILE_ROOT}" diff --numstat 2> "/dev/null" | while IFS="$(printf '\t')" read -r _add _del _f; do
		if [ "${_add}" = "0" ] && [ "${_del}" = "0" ] && [ -n "${_f}" ]; then
			command git -C "${_PROFILE_ROOT}" checkout -- "${_f}" < "/dev/null" > "/dev/null" 2>&1 || true
		fi
	done
	_status="$(command git -C "${_PROFILE_ROOT}" status --porcelain 2> "/dev/null" || true)"
	_has_dirty=0
	if [ -n "${_status}" ]; then
		_stash_before="$(command git -C "${_PROFILE_ROOT}" rev-parse -q --verify refs/stash 2> "/dev/null" || true)"
		_ui_warn "Alteracoes locais detectadas em ${_PROFILE_ROOT} (criando auto-stash)..."
		command git -C "${_PROFILE_ROOT}" stash push -u -m "autostash-before-update-$(date +%s)" > "/dev/null" 2>&1 || true
		_stash_after="$(command git -C "${_PROFILE_ROOT}" rev-parse -q --verify refs/stash 2> "/dev/null" || true)"
		if [ -n "${_stash_after}" ] && [ "${_stash_before}" != "${_stash_after}" ]; then
			_has_dirty=1
		fi
	fi
	command git -C "${_PROFILE_ROOT}" pull --ff-only 2> "/dev/null" || command git -C "${_PROFILE_ROOT}" pull --rebase 2> "/dev/null" || command git -C "${_PROFILE_ROOT}" pull
	if [ "${_has_dirty}" -eq 1 ]; then
		_ui_warn "Alteracoes anomalas em producao isoladas em 'git stash list' (Zero-Dirty preservado)."
	fi
	if [ -d "${_PROFILE_ROOT}/.githooks" ]; then
		chmod 0755 "${_PROFILE_ROOT}/.githooks/"* 2> "/dev/null" || true
	fi
	_profile_sync "$@"
}

_profile_test() {
	_ui_step "Validando sintaxe POSIX dos scripts..."
	find "${_PROFILE_ROOT}" -name "*.sh" -not -path "*/.git/*" -exec sh -n {} +
	_ui_ok "Todos os scripts estao sintaticamente corretos!"
}

_profile_audit() {
	_ui_step "Executando auditoria estatica..."
	if command -v python3 > "/dev/null" 2>&1 && [ -f "${_PROFILE_ROOT}/.scripts/audit/all.py" ]; then
		PYTHONPYCACHEPREFIX="${PYTHONPYCACHEPREFIX:-${HOME}/.cache/pycache}" PYTHONDONTWRITEBYTECODE=1 python3 -B "${_PROFILE_ROOT}/.scripts/audit/all.py"
	else
		_ui_info "Python3 ou .scripts/audit/all.py ausente; executando apenas teste sintatico."
		_profile_test
	fi
}

### ================================
### EXECUCAO PRINCIPAL
### ================================
if _profile_is_sourced; then
	return 0 2> "/dev/null" || exit 0
fi

_cmd="${1:-help}"
[ "$#" -ge 1 ] && shift

case "${_cmd}" in
	sync)       _profile_sync "$@" ;;
	update)     _profile_update "$@" ;;
	extensions) _profile_extensions "$@" ;;
	test)       _profile_test ;;
	audit)      _profile_audit ;;
	help|-h|--help) _profile_help ;;
	*)
		_ui_err "Comando desconhecido: ${_cmd}"
		_profile_help >&2
		exit 1
		;;
esac
