#!/usr/bin/env sh
# ----------------------------------------------------------------
# Utility: [Nome do Utilitário / Ferramenta]
# ----------------------------------------------------------------
set -eu

_ESC=""
if [ "${TERM:-dumb}" != "dumb" ] && { [ -t 1 ] || [ -t 2 ]; }; then
	_ESC="$(awk 'BEGIN { printf "%c", 27 }')"
fi

_log_step() {
	if [ -n "${_ESC}" ] && [ -t 1 ]; then
		printf '%s[1;36m==>%s[0m %s\n' "${_ESC}" "${_ESC}" "$*"
	else
		printf '==> %s\n' "$*"
	fi
}

_log_ok() {
	if [ -n "${_ESC}" ] && [ -t 1 ]; then
		printf '%s[1;32m  OK%s[0m %s\n' "${_ESC}" "${_ESC}" "$*"
	else
		printf '  OK %s\n' "$*"
	fi
}

_log_err() {
	if [ -n "${_ESC}" ] && [ -t 2 ]; then
		printf '%s[1;31m  ERRO%s[0m %s\n' "${_ESC}" "${_ESC}" "$*" >&2
	else
		printf '  ERRO %s\n' "$*" >&2
	fi
}

_log_step "Verificando dependências do sistema..."
if command -v git > "/dev/null" 2>&1; then
	_log_ok "Dependência verificada com sucesso!"
else
	_log_err "Git não encontrado no PATH."
	exit 1
fi
