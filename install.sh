#!/usr/bin/env sh
# ----------------------------------------------------------------
# Utility: Universal Profile Installer
# ----------------------------------------------------------------
set -eu

_repo_root="$(CDPATH="" cd -P "$(dirname "$0")" && pwd -P)"

### ================================
### ANSI & SEMANTIC UI EMISSION
### ================================
# shellcheck source=core/ui.sh disable=SC1091
. "${_repo_root}/core/ui.sh"

_ui_step "Instalando e sincronizando ecossistema declarativo..."
_ui_sub "Origem: ${_repo_root}"

### ================================
### SINCRONIZACAO DE DOTFILES
### ================================
PROFILE_DIR="${_repo_root}" sh "${_repo_root}/profile.sh" sync "$@"

_ui_ok "Instalação e sincronização concluídas com sucesso!"
exit 0
