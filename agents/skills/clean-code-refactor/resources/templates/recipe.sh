#!/usr/bin/env sh
# ----------------------------------------------------------------
# Recipe: [Nome do Software / Funcionalidade]
# ----------------------------------------------------------------
set -eu

printf '%s\n' "[Nome]: Iniciando configuração..."

ELEVATE=""
if [ "$(id -u)" -ne 0 ]; then
	if command -v doas > "/dev/null" 2>&1 && { [ -f /etc/doas.conf ] || [ -f /usr/local/etc/doas.conf ] || [ -f /usr/pkg/etc/doas.conf ]; }; then
		ELEVATE="doas"
	elif command -v sudo > "/dev/null" 2>&1; then
		ELEVATE="sudo"
	fi
fi

if [ -n "${ELEVATE}" ]; then
	printf '%s\n' "[Nome]: Elevação configurada via ${ELEVATE}."
fi

printf '%s\n' "[Nome]: Configurado com sucesso!"
