---
name: posix-shell-standards
description: "ATIVE para escrever, revisar ou portar scripts em shell POSIX (sh portável e shells interativos) e Makefiles universais (.POSIX: .SILENT:) compatíveis com bmake, gmake, pdpmake e BusyBox, evitando bashismos e escapes octais."
---

# Padrões de Shell POSIX e Makefiles Universais

Diretrizes para escrita, revisão e refatoração de scripts POSIX e Makefiles portáteis entre `bmake`, `gmake`, `pdpmake` e BusyBox. Regras gerais de tom, escapes e réguas 64/32 vivem em `rules/tone-and-economy.md` e `.agents/rules/clean-code.md`.

## Separação de Escopo: Script Portável vs. Shell Interativo

- **Scripts portáveis (`sh`):** em `Setup`, hooks, CI e utilitários multi-SO, use `#!/usr/bin/env sh`, `set -eu`, `printf` para formatação ou escapes e **sem `local`** (compatível com `dash`, FreeBSD `sh`, NetBSD `sh` e illumos `ksh93`).
- **Shells interativos (Classe Ouro):** `zsh`, `bash`, FreeBSD `sh` e OpenBSD `/bin/ksh` aceitam `local` dentro de funções interativas para evitar vazamento de escopo.
- **Shells alternativos (paridade):** `fish`, `nushell`, `pwsh` e CMD+Clink (+ `aweshell`).

## Pilares de Portabilidade

1. **Shebang e modo defensivo:** inicie scripts com `#!/usr/bin/env sh` e `set -eu` (exceto bibliotecas internas `0644` carregadas via `.` ou interpretador explícito).
2. **Emissão limpa:** em scripts portáveis, use `printf` para texto sem quebra, entradas arbitrárias e escapes (evitando `echo -n`); em contextos interativos Classe Ouro, `echo "$msg"` serve para texto simples sem hífen inicial.
3. **Escapes ANSI sem octal:** use `$'\e'` ou `\x1b` onde suportado (e `awk 'BEGIN { printf "%c", 27 }'` em `sh` universal incluindo `dash` e OpenBSD `ksh`). Reserve notação octal para permissões POSIX (`0755`, `0644`, `0700`, `0600`, `umask 022`).
4. **Quoting rigoroso:** proteja variáveis (`"$var"`) e redirecionamentos (`> "/dev/null" 2>&1`). Use `"${var}"` em concatenações contíguas (`"${prefix}_suffix"`) ou expansões de parâmetros (`"${var:-default}"`).
5. **Elevação segura:** verifique `doas` apenas quando `doas.conf` existir (`/etc/doas.conf`, `/usr/local/etc/doas.conf` ou `/usr/pkg/etc/doas.conf`); caso contrário, use `sudo`.
6. **Resolução em cascata de aplicativos:** `Binário Nativo` → `Flatpak` → `Snap` → `AppImage` → `/opt` → `Compat Layer (Linuxulator/Bhyve/macOS/MSYS2)`.
7. **Makefiles silenciosos:** cabeçalho `.POSIX:`, `.SILENT:`, `MAKEFLAGS += --no-print-directory -s`, subshell `(cd subdir && $(MAKE) target)` (sem `-C`) e `!=` em vez de `$(shell ...)`.

## Módulos de Referência (`references/`)

| Objetivo                                                                                | Módulo                                                                 |
| :-------------------------------------------------------------------------------------- | :--------------------------------------------------------------------- |
| Bashismos vs. equivalentes POSIX (`[[ ]]`, arrays, `source`, `&>`, herestring)          | [`references/bashisms-traps.md`](references/bashisms-traps.md)         |
| Sequências ANSI, `printf` no FreeBSD `sh`, OpenBSD `ksh` (`\x01`) e emissão             | [`references/ansi-sequences.md`](references/ansi-sequences.md)         |
| Traps, `mktemp`, sanitização de caminhos, subshells em pipelines e `command -v`         | [`references/defensive-runtime.md`](references/defensive-runtime.md)   |
| Makefiles POSIX completos (`.POSIX:`, `.SILENT:`, `!=`, `?=`, validação `make`/`bmake`) | [`references/makefile-standards.md`](references/makefile-standards.md) |

## Ordem Canônica em Benchmarks e Testes Interativos

1. **`zsh`** (ergonomia interativa e autocompletion).
2. **`bash`** (compatibilidade ampla).
3. **`sh`** (FreeBSD `sh`) ou **`ksh`** (OpenBSD `/bin/ksh`).

## Referências Oficiais

- [POSIX.1-2024 Shell Command Language (IEEE 1003.1)](https://pubs.opengroup.org/onlinepubs/9699919799/utilities/sh.html)
- [FreeBSD sh(1) Manual Page](https://man.freebsd.org/sh)
- [ShellCheck Static Analysis Engine](https://www.shellcheck.net/)
