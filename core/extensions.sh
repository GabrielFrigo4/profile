#!/usr/bin/env sh
# ----------------------------------------------------------------
# Module: IDE Declarative Extensions Synchronization Engine
# ----------------------------------------------------------------
set -eu

_profile_find_ide_cli() {
	_p_target="${1:-auto}"
	_is_freebsd=0
	if [ "$(uname -s 2> "/dev/null")" = "FreeBSD" ]; then
		_is_freebsd=1
	fi
	case "${_p_target}" in
		antigravity)
			if command -v antigravity > "/dev/null" 2>&1; then echo "antigravity"; return 0;
			elif command -v antigravity-ide > "/dev/null" 2>&1; then echo "antigravity-ide"; return 0; fi
			;;
		vscodium)
			if command -v codium > "/dev/null" 2>&1; then echo "codium"; return 0;
			elif command -v vscodium > "/dev/null" 2>&1; then echo "vscodium"; return 0;
			elif command -v code-oss > "/dev/null" 2>&1; then echo "code-oss"; return 0;
			elif [ "${_is_freebsd}" -eq 1 ]; then
				if command -v code > "/dev/null" 2>&1; then echo "code"; return 0;
				elif command -v vscode > "/dev/null" 2>&1; then echo "vscode"; return 0; fi
			fi
			;;
		vscode)
			if [ "${_is_freebsd}" -eq 0 ]; then
				if command -v code > "/dev/null" 2>&1; then echo "code"; return 0;
				elif command -v vscode > "/dev/null" 2>&1; then echo "vscode"; return 0; fi
			fi
			;;
		auto|*)
			if command -v antigravity > "/dev/null" 2>&1; then echo "antigravity"; return 0;
			elif command -v antigravity-ide > "/dev/null" 2>&1; then echo "antigravity-ide"; return 0;
			elif command -v codium > "/dev/null" 2>&1; then echo "codium"; return 0;
			elif command -v vscodium > "/dev/null" 2>&1; then echo "vscodium"; return 0;
			elif command -v code-oss > "/dev/null" 2>&1; then echo "code-oss"; return 0;
			elif command -v code > "/dev/null" 2>&1; then echo "code"; return 0;
			elif command -v vscode > "/dev/null" 2>&1; then echo "vscode"; return 0; fi
			;;
	esac
	return 1
}

_profile_target_from_cli() {
	case "$1" in
		antigravity|antigravity-ide) echo "antigravity" ;;
		codium|vscodium|code-oss) echo "vscodium" ;;
		code|vscode)
			if [ "$(uname -s 2> "/dev/null")" = "FreeBSD" ]; then
				echo "vscodium"
			else
				echo "vscode"
			fi
			;;
		*) echo "vscode" ;;
	esac
}

_profile_extensions() {
	_ext_act="install" _ext_target="auto" _ext_dry=0
	for _arg in "$@"; do
		case "${_arg}" in
			--help|-h)
				cat <<- 'EOF'
				Uso: profile.sh extensions [ação] [editor] [opções]

				Ações:
				  install (padrão)    Instala extensões listadas no manifesto declarativo
				  export, dump        Exporta extensões instaladas para o manifesto
				  status              Audita e compara extensões instaladas com o manifesto

				Editores:
				  auto (padrão), vscode, vscodium, antigravity

				Opções:
				  -n, --dry-run       Simula a ação sem modificar nada
				  -h, --help          Exibe esta ajuda
				EOF
				return 0
				;;
			install|export|dump|status) _ext_act="${_arg}" ;;
			antigravity|vscode|vscodium) _ext_target="${_arg}" ;;
			--dry-run|-n) _ext_dry=1 ;;
		esac
	done

	_ext_cli="$(_profile_find_ide_cli "${_ext_target}" 2> "/dev/null" || true)"
	if [ -z "${_ext_cli}" ]; then
		_ui_warn "Nenhuma CLI de editor encontrada (antigravity, code, vscode, code-oss, codium)."
		return 0
	fi

	[ "${_ext_target}" = "auto" ] && _ext_target="$(_profile_target_from_cli "${_ext_cli}")"
	_ext_file="${_PROFILE_ROOT}/editors/${_ext_target}/extensions.txt"

	if [ "${_ext_act}" = "export" ] || [ "${_ext_act}" = "dump" ]; then
		_ui_step "Exportando extensões de ${_ext_cli} para ${_ext_file}..."
		mkdir -p "$(dirname "${_ext_file}")"
		"${_ext_cli}" --list-extensions | sort > "${_ext_file}"
		_ui_ok "Extensões exportadas com sucesso!"
		return 0
	fi

	if [ ! -f "${_ext_file}" ]; then
		_ui_info "Manifesto não encontrado: ${_ext_file}"
		return 0
	fi

	_installed_exts=""
	if [ "${_ext_act}" = "status" ]; then
		_ui_step "Auditando extensões declaradas de ${_ext_target} (${_ext_cli})..."
		_installed_exts="$("${_ext_cli}" --list-extensions 2> "/dev/null" | tr '[:upper:]' '[:lower:]' || true)"
	else
		_ui_step "Sincronizando extensões de ${_ext_target} (${_ext_cli})..."
	fi
	while IFS= read -r _line || [ -n "${_line}" ]; do
		_line="$(echo "${_line}" | tr -d '\r' | sed -e 's/^[[:space:]]*//' -e 's/[[:space:]]*$//')"
		case "${_line}" in \#*|"") continue ;; esac

		if [ "${_ext_act}" = "status" ]; then
			_line_low="$(printf '%s\n' "${_line}" | tr '[:upper:]' '[:lower:]')"
			if printf '%s\n' "${_installed_exts}" | grep -Fqx "${_line_low}"; then
				_ui_ok "[INSTALLED] ${_line}"
			else
				_ui_warn "[MISSING] ${_line}"
			fi
		elif [ "${_ext_dry}" -eq 1 ]; then
			_ui_sub "[DRY-RUN EXT] ${_ext_cli} --install-extension ${_line}"
		else
			"${_ext_cli}" --install-extension "${_line}" --force > "/dev/null" 2>&1 || true
			_ui_ok "[EXT] ${_line}"
		fi
	done < "${_ext_file}"
	if [ "${_ext_act}" = "status" ]; then
		_ui_ok "Auditoria de extensões concluída!"
	else
		_ui_ok "Sincronização de extensões concluída!"
	fi
}
