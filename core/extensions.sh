#!/usr/bin/env sh
# ----------------------------------------------------------------
# Module: IDE Extensions Wrapper (Python 3.11+ Stdlib Core)
# ----------------------------------------------------------------
set -eu

_profile_extensions() {
	_pe_root="${_PROFILE_ROOT:-.}"
	if ! command -v python3 > "/dev/null" 2>&1; then
		_ui_err "python3 (>= 3.11) obrigatório para extensões do Profile."
		return 1
	fi
	PROFILE_DIR="${_pe_root}" PYTHONDONTWRITEBYTECODE=1 PYTHONUTF8=1 PYTHONIOENCODING=utf-8 PYTHON_LAZY_IMPORTS=all 		python3 -B "${_pe_root}/core/_profile" extensions "$@"
}
