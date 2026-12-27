---
name: clean-code-refactor
description: "ATIVE para auditar e refatorar código multi-linguagem, scripts POSIX e dotfiles aplicando Clean Code, docstrings/doc-comments formais, taxonomia tripartite de comentários, Clean-Break e Boy Scout Rule; para 22 princípios UNIX e antifragilidade, use unix-philosophy-auditor."
---

# Clean Code Refactor & Proactive Quality

Diretrizes para análise estática, padronização POSIX, remoção de resíduos legados (_Clean-Break_) e correção proativa de desvios adjacentes (_Boy Scout Rule_). Para tom RFC, matriz de shells, escapes ANSI e réguas 64/32, siga `rules/tone-and-economy.md` (já ativo globalmente).

## 1. Invariantes de Código e Portabilidade POSIX

1. **Shebang universal e modo defensivo:** use `#!/usr/bin/env sh` ou `#!/usr/bin/env python3`, `set -eu`, variáveis com aspas duplas (`"$var"`) e redirecionamentos com aspas (`> "/dev/null" 2>&1`).
2. **Orçamento de linhas:** scripts entre `8` e `256` linhas (meta `16` a `128`); `SKILL.md` entre `16` e `128` linhas (`<= 8.192` B).
3. **Taxonomia tripartite de comentários:**
    - _Sistema (permitido):_ shebangs, pragmas, diretivas de linter (`shellcheck`, `noqa`, `lexical-binding`) e `# template:sync`.
    - _Estrutural (permitido):_ cabeçalho de 64 hífens e réguas 32/64 conforme `rules/tone-and-economy.md`.
    - _Narrativo/freestyle (proibido):_ comentários explicativos, desalinhados ou narrativos em código, configs, engines, sites VPS, exploits (sem quebrar o exploit) ou blocos de código dentro de Markdown.
4. **Engenharia Orientada a Dados (Rule of Representation):** substitua cadeias `if/elif/switch` de configuração, rotas ou _dispatch_ por tabelas e estruturas declarativas (**Data-Driven / Table-Driven Design**); em C e _hot paths_, adote **Data-Oriented Design (DOD)** com memória contígua.
5. **Documentação formal de símbolos (agnóstica de linguagem):** em qualquer linguagem que separe comentários narrativos de documentação formal (Python, Lisp/Elisp, Rust `///`, Zig `///`, Elixir `@doc`, Julia, Go, JSDoc/TSDoc, Javadoc, Doxygen, C# XML, Ruby YARD), trate-a como documentação, nunca comentário. Permitida apenas no topo do módulo (uma curta), tipos e funções/métodos (sem _string literals_ soltas no corpo), com sintaxe idiomática, primeira frase no imperativo com ponto final e contrato de parâmetros, retorno, efeitos colaterais e erros. Em Python, priorize `stdlib`, `PYTHONDONTWRITEBYTECODE=1 python3 -B` e `PYTHONUTF8=1 PYTHONIOENCODING=utf-8` em _pipes_.
6. **Nomenclatura:** `kebab-case` público, `_snake_case` privado, `SNAKE_CASE` global.
7. **Elevação segura e shift protegido:** verifique `doas` apenas quando `doas.conf` existir antes de recair em `sudo`:

```sh
ELEVATE=""
if [ "$(id -u)" -ne 0 ]; then
	if command -v doas > "/dev/null" 2>&1 && { [ -f /etc/doas.conf ] || [ -f /usr/local/etc/doas.conf ] || [ -f /usr/pkg/etc/doas.conf ]; }; then
		ELEVATE="doas"
	elif command -v sudo > "/dev/null" 2>&1; then
		ELEVATE="sudo"
	fi
fi
[ "$#" -ge 1 ] && shift 1
```

8. **Permissões octais em 4 dígitos:** `0755` para executáveis/hooks/diretórios, `0644` para configs/docs, `0700`/`0600` para cofres/chaves, `0440` para `sudoers.d`.

## 2. Refatoração Clean-Break (Zero-Cruft)

Em repositórios sob controle direto, não mantenha shims transitórios, aliases de compatibilidade (`alias antigo=novo`) ou fallbacks encadeados (`${VAR_NOVA:-${VAR_ANTIGA}}`):

- Substitua símbolos, variáveis e caminhos atomicamente em todos os consumidores.
- Use exclusivamente `${VAR_NOVA:-default}` sem comentários históricos no código (`git log` preserva o histórico).
- Valide ausência de menções antigas com `rg` e rode as auditorias do projeto.

## 3. Custódia Proativa (Boy Scout Rule)

Ao inspecionar ou editar qualquer módulo, corrija desvios objetivos adjacentes e relate brevemente:

| Dimensão             | Ação Corretiva Imediata                                        |
| :------------------- | :------------------------------------------------------------- |
| **Formatação e EOL** | Rodar formatadores canônicos (`prettier`, `stylua`) e fixar LF |
| **Documentação**     | Garantir `README.md` tabular em pastas e validar links         |
| **Permissões**       | Aplicar `chmod 0755` / `0644` no disco e no Git Index          |
| **Comentários**      | Remover comentários narrativos e ajustar réguas 64/32          |
| **Segurança**        | Remover caminhos pessoais fixos, IPs ou segredos expostos      |

## 4. Templates Base (`resources/templates/`)

| Tipo                | Arquivo                                                                              |
| :------------------ | :----------------------------------------------------------------------------------- |
| **POSIX Recipe**    | [`resources/templates/recipe.sh`](resources/templates/recipe.sh)                     |
| **POSIX CLI Util**  | [`resources/templates/utility.sh`](resources/templates/utility.sh)                   |
| **PowerShell**      | [`resources/templates/recipe.ps1`](resources/templates/recipe.ps1)                   |
| **Batch (CMD)**     | [`resources/templates/recipe.cmd`](resources/templates/recipe.cmd)                   |
| **README Raiz**     | [`resources/templates/readme-root.md`](resources/templates/readme-root.md)           |
| **README Subpasta** | [`resources/templates/readme-subfolder.md`](resources/templates/readme-subfolder.md) |
