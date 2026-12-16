---
description: Diretrizes universais de tom técnico, economia de contexto, portabilidade shell e escapes ANSI.
globs: "**/*"
always_on: true
---

# Universal Tone & Platform Constraints

## 1. Tom Técnico e Densidade de Sinal

- Adote redação técnica, direta e objetiva (estilo RFC).
- Evite hipérboles, retórica dramática, termos marciais, metáforas teatrais ou maiúsculas emotivas.
- Estruture diretrizes declarando a regra, o anti-padrão a evitar e a alternativa recomendada.

## 2. Portabilidade Shell (Script vs. Interativo)

- **Scripts portáveis (`sh`):** em provisionamento, hooks, CI e utilitários multi-SO, use `#!/usr/bin/env sh`, `set -eu`, aspas em variáveis e redirecionamentos (`> "/dev/null" 2>&1`), `printf` para formatação ou escapes e **sem `local`** (compatível com `dash`, FreeBSD `sh`, NetBSD `sh` e illumos `ksh93`).
- **Shells interativos (Classe Ouro):** `zsh`, `bash`, FreeBSD `sh` e OpenBSD `/bin/ksh` aceitam `local` dentro de funções interativas para evitar vazamento de escopo.
- **Shells alternativos (paridade):** `fish`, `nushell`, `pwsh` e CMD+Clink (+ `aweshell`) mantêm paridade de comandos.

## 3. Escapes ANSI, Comentários e Documentação Formal

- **Escapes ANSI:** use `$'\e'` ou `\x1b` (em Makefiles: `$$'\e'`; em `sh` universal com `dash`/OpenBSD `ksh`: `awk 'BEGIN { printf "%c", 27 }'`). Reserve notação octal exclusivamente para permissões POSIX em 4 dígitos (`chmod 0755`, `0644`, `0700`, `0600`, `umask 022`).
- **Comentários e docstrings:** zero comentários narrativos em código, configs ou blocos de código Markdown. Preserve cabeçalhos de 64 hífens, réguas internas de 32 colunas (`### ================================` / `### --------------------------------`) e réguas de 64 `=` em `.gitignore`. Documentação formal de símbolos (docstrings e doc-comments) é documentação, não comentário, conforme `.agents/rules/clean-code.md` do repositório quando presente.
