#!/usr/bin/env sh
# ----------------------------------------------------------------
# Module: ANSI and Semantic UI Emission
# ----------------------------------------------------------------
set -eu

### ================================
### ANSI ESCAPE SEQUENCES
### ================================
_ui_escape=$'\e'
if [ "${#_ui_escape}" -ne 1 ]; then
	_ui_escape="$(printf '\x1b')"
fi
if [ "${#_ui_escape}" -ne 1 ]; then
	_ui_escape="$(awk 'BEGIN { printf "%c", 27 }')"
fi
_ui_color_reset="${_ui_escape}[0m"
_ui_color_bold="${_ui_escape}[1m"
_ui_color_cyan="${_ui_escape}[1;36m"
_ui_color_green="${_ui_escape}[1;32m"
_ui_color_yellow="${_ui_escape}[1;33m"
_ui_color_red="${_ui_escape}[1;31m"
_ui_color_blue="${_ui_escape}[1;34m"
_ui_color_magenta="${_ui_escape}[1;35m"
_ui_color_dim="${_ui_escape}[2m"

_ui_has_color() {
	[ -z "${NO_COLOR:-}" ] || return 1
	[ -t "${1:-1}" ] || return 1
	case "${TERM:-}" in
		dumb|"") return 1 ;;
		*) return 0 ;;
	esac
}

### ================================
### SEMANTIC UI EMISSION
### ================================
_ui_step() {
	if _ui_has_color; then
		printf "%s==>%s %s\n" "${_ui_color_cyan}" "${_ui_color_reset}" "$*"
	else
		printf "==> %s\n" "$*"
	fi
}

_ui_sub() {
	if _ui_has_color; then
		printf "%s  ↳%s %s\n" "${_ui_color_blue}" "${_ui_color_reset}" "$*"
	else
		printf "  -> %s\n" "$*"
	fi
}

_ui_ok() {
	if _ui_has_color; then
		printf "%s  ✅%s %s\n" "${_ui_color_green}" "${_ui_color_reset}" "$*"
	else
		printf "  OK %s\n" "$*"
	fi
}

_ui_warn() {
	if _ui_has_color; then
		printf "%s  ⚠️ %s %s\n" "${_ui_color_yellow}" "${_ui_color_reset}" "$*"
	else
		printf "  WARN %s\n" "$*"
	fi
}

_ui_err() {
	if _ui_has_color 2; then
		printf "%s  ❌%s %s\n" "${_ui_color_red}" "${_ui_color_reset}" "$*" >&2
	else
		printf "  FAIL %s\n" "$*" >&2
	fi
}

_ui_info() {
	if _ui_has_color; then
		printf "%s  ℹ️ %s %s\n" "${_ui_color_magenta}" "${_ui_color_reset}" "$*"
	else
		printf "  INFO %s\n" "$*"
	fi
}
