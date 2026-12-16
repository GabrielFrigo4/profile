# Módulo — Clean Code Integral, Taxonomia de Comentários, Pseudocódigo e POSIX

Especialização modular da `code-craft` com o padrão completo de legibilidade, taxonomia tripartite de comentários, pseudocódigo didático limpo, docstrings por linguagem, precedência de repositórios e portabilidade POSIX moderna (`sh`, CLI, `Makefile` e C).

## 1. Clean Code Integral e Taxonomia Tripartite de Comentários

Todo código produzido ou revisado deve ser compreensível em uma leitura rápida:

- **Nomes descritivos, zero abreviações crípticas:** use identificadores que revelem intenção real (`target_directory`, `line_count`, `compressed_data`) em vez de siglas opacas (`dir`, `cnt`, `buf`, `fh`, `tmp1`).
- **Funções coesas e tratamento explícito de erro:** prefira retornos antecipados, evite aninhamento profundo e nunca silencie erros de I/O, argumentos ou syscalls.
- **Taxonomia tripartite de comentários (alinhada a projetos canônicos):**
    1. _Sistema (permitido):_ shebangs (`#!/bin/sh`, `#!/usr/libexec/flua`), pragmas, cabeçalhos de linter e diretivas de runtime (`;;; -*- lexical-binding: t; -*-`, `;;;###autoload`).
    2. _Estrutural (permitido quando a baseline adotar):_ separadores de seção padronizados (ex.: réguas de 64 `-` ou `### ===` em `Makefile` e `.gitignore`).
    3. _Explicativo/narrativo (proibido):_ comentários `#`, `//`, `--` ou `/* ... */` narrando linha a linha o que o código já expressa — proibidos em código-fonte, configs e blocos de código dentro de Markdown/LaTeX.
- **Docstrings idiomáticas de contrato:** em linguagens que integram docstrings ao runtime (**Python** `__doc__`, **Emacs Lisp** `C-h f`/`checkdoc`, família **Lisp**), docstrings são documentação formal — não comentários. Para **Python**, aplique integralmente a seção 2 abaixo.

## 2. Contrato de Docstrings e Runtime Python (Elisp/PEP 257)

Em Python, `"""..."""` é documentação de contrato ligada ao runtime (`__doc__`, `help()`, `inspect`), enquanto comentários `#` explicativos/narrativos permanecem proibidos:

- **Locais permitidos (lista fechada):** (1) no máximo uma docstring curta de módulo logo abaixo do `#!` (ou cabeçalho estrutural de 64 hífens), (2) toda classe e (3) toda função ou método (incluindo helpers privados). Nunca deixe _string literals_ soltas no meio de corpos de função, blocos ou entre variáveis.
- **Padrão de rigor (Elisp/`checkdoc` + PEP 257):** primeira linha no imperativo terminando com ponto final, linha em branco e contrato objetivo de argumentos (`Args:`), retorno (`Returns:`), efeitos colaterais (`stdout`/`stderr`, I/O, mutação de estado) e exceções relevantes (`Raises:`). Mantenha a docstring sincronizada com a assinatura real.
- **Runtime e higiene:** prefira `stdlib` do Python 3 (sem dependências externas em utilitários de sistema), execute com `PYTHONDONTWRITEBYTECODE=1 python3 -B` (zero `__pycache__` e `*.py[cod]`) e configure `PYTHONUTF8=1` + `PYTHONIOENCODING=utf-8` (além de `stream.reconfigure(encoding="utf-8", errors="replace")` quando disponível) ao emitir UTF-8 em _pipes_ (essencial em Windows/MSYS2/Nushell).

```python
"""Resolve o caminho canônico de um perfil local sem gerar bytecode."""

from pathlib import Path


def resolve_profile_path(base_directory: Path, profile_name: str) -> Path:
    """Return the validated `.env` path for PROFILE_NAME inside BASE_DIRECTORY.

    Args:
        base_directory: Existing root directory holding profile files.
        profile_name: Non-empty profile identifier without path separators.

    Returns:
        Resolved path pointing to `<profile_name>.env` within BASE_DIRECTORY.

    Raises:
        ValueError: When PROFILE_NAME is empty or contains path separators.
    """
    if not profile_name or "/" in profile_name or "\\" in profile_name:
        raise ValueError(f"Nome de perfil inválido: {profile_name!r}")
    return (base_directory / f"{profile_name}.env").resolve()
```

## 3. Pseudocódigo Didático Limpo (Documentos, Livros e Apêndices)

Ao produzir ou revisar listagens conceituais em livros técnicos e artigos (em _pipe_ com `material-studio`):

- Mova toda motivação, invariante ou explicação para o parágrafo introdutório antes do bloco, mantendo o bloco de pseudocódigo **100% livre de comentários internos**.
- Desacople o pseudocódigo de imports, SDKs, caminhos de disco ou classes voláteis de frameworks, usando identificadores de domínio legíveis.

## 4. Precedência de Baseline e Portabilidade POSIX Moderna

- **Precedência:** convenções explícitas em `AGENTS.md`, `.editorconfig`, `.gitattributes`, linters e hooks sempre prevalecem no repositório existente.
- **Shell (`sh`) e CLI portáveis:** compatíveis simultaneamente com `dash`, FreeBSD `sh` e NetBSD `sh`. Evite `[[ ]]`, arrays, `source`, `echo -e`, `<(...)`, `grep -P`, `sed -i` sem sufixo portável e `find -printf`. Prefira `#!/bin/sh`, `set -eu`, `printf`, `command -v`, `$(...)` e aspas consistentes.
- **Exceção limpa (`Portável ↔ Nativo de SO`):** saia do POSIX deliberadamente apenas para recursos nativos (`flua`, jails, `kqueue`, Emacs Lisp, `io_uring`, Win32/PowerShell) ou exigência explícita da baseline.

## 5. Portabilidade Multi-BSD/illumos, Submódulos e Caches

Ao escrever shell POSIX (`sh`) para ambientes heterogêneos (FreeBSD, OpenBSD, NetBSD, illumos/OmniOS, Linux `dash`/`ash`, macOS):

- **Atribuição temporária `VAR=val fn` sem exportação:** no FreeBSD `/bin/sh` e em `ksh` AT&T, `VAR=val funcao` altera `VAR` no escopo da função sem exportá-la a subprocessos externos (`env ... python3`). Em pontes shell → subprocesso, encaminhe explicitamente cada variável definida com `${VAR+"VAR=${VAR}"}` (preservando valores vazios e omitindo variáveis não definidas).
- **Sem `local` em funções `fn()`:** `local` não é POSIX e falha em `ksh93` (illumos/OmniOS). Use prefixo de escopo (`_mod_var`) ou padrão _out-parameter_ com `eval` para retornar valores sem criar _subshell forks_ `$(...)`.
- **Expansões e escapes portáveis:** evite `${var,,}` e `$'...'` sem fallback. Para escape ANSI (`_ui_escape`), preceda `_ui_escape=$'\e'` com `# shellcheck disable=SC3003` e mantenha fallback em `printf '\x1b'` e `awk 'BEGIN { printf "%c", 27 }'`.
- **Menos processos e receitas `Makefile` limpas:** prefira `case` com _glob_ no lugar de `| tr`; evite `#` literal dentro de receitas `Makefile` (interpretado como comentário em implementações BSD/POSIX).
- **Submódulos Git:** em submódulos, `.git` é um arquivo (`gitdir: ...`), nunca diretório; teste sempre `[ -e "${repo_dir}/.git" ]` em vez de `[ -d ]`.
- **Caches auto-invalidáveis:** aceite cache apenas quando houver invalidação determinística por timestamp/hash (`-nt` / `.stamp`); evite cache frágil de `$PATH` ou estado volátil de ambiente.

## 6. Paridade Multi-Shell, Helps e Completions (Filosofia OpenBSD)

Sempre que adicionar ou alterar uma flag, perfil, comando ou distribuição em ecossistemas multi-shell, atualize na mesma entrega:

- `--help` e mensagens de erro de todos os comandos afetados.
- `completions-spec.json` (`flag_values` nos 7 shells + geradores de completion), `ushell-complete-vm` no Nushell, wrappers/helps de PowerShell (preservando `CRLF`) e Fish.
- Documentação operacional (`README.md`, `ENVIRONMENT.md`, `docs/`) e testes correspondentes.

## 7. Gotchas Específicos

- **Deixar comentários inline escaparem em apêndices LaTeX/Markdown:** trate listagens documentais com o mesmo rigor de Clean Code do código de produção.
- **Usar escapes octais (`\033`) em scripts ou Makefiles:** prefira `$$'\e'` ou `\x1b` em `printf`.
