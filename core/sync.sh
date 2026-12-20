#!/usr/bin/env sh
# ----------------------------------------------------------------
# Module: Dotfiles Sync Wrapper (Python 3.11+ Stdlib Core)
# ----------------------------------------------------------------
set -eu

_profile_py() {
	_ppy_root="${_PROFILE_ROOT:-.}"
	if ! command -v python3 > "/dev/null" 2>&1; then
		_ui_err "python3 (>= 3.11) obrigatório para o motor do Profile."
		return 1
	fi
	PROFILE_DIR="${_ppy_root}" PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1 PYTHONIOENCODING=utf-8 PYTHON_LAZY_IMPORTS=all 		python3 -B "${_ppy_root}/core/_profile" "$@"
}

_profile_item() {
	_profile_py item "$@"
}

_profile_sync() {
	for _arg in "$@"; do
		case "${_arg}" in
			--help|-h) _profile_help; return 0 ;;
		esac
	done
	_profile_py sync "$@"
}
